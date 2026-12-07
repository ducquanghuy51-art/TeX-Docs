//! Workspace shadowing and zero-auxiliary clutter directory manager.
//!
//! Directs all TeX Live intermediate files (.aux, .log, .toc, .synctex.gz, .fls) into a hidden
//! shadow directory while transparently resolving user includes, images, and packages via `TEXINPUTS`.

use std::fs;
use std::path::{Path, PathBuf};
use tracing::debug;

use crate::error::DaemonError;

/// Returns the global FastTeX builtin packages directory: ~/.fasttex/packages
pub fn global_packages_dir() -> PathBuf {
    if let Some(userprofile) = std::env::var_os("USERPROFILE") {
        PathBuf::from(userprofile).join(".fasttex").join("packages")
    } else if let Some(home) = std::env::var_os("HOME") {
        PathBuf::from(home).join(".fasttex").join("packages")
    } else {
        std::env::current_dir().unwrap_or_default().join(".fasttex").join("packages")
    }
}

/// Returns the local workspace/app builtin packages directory.
pub fn local_packages_dir() -> PathBuf {
    if let Ok(cwd) = std::env::current_dir() {
        for ancestor in cwd.ancestors() {
            let candidate = ancestor.join("builtin_packages");
            if candidate.is_dir() {
                return candidate;
            }
        }
    }

    if let Some(exe_pkg) = std::env::current_exe()
        .ok()
        .and_then(|p| p.parent().map(|d| d.join("builtin_packages")))
    {
        if exe_pkg.is_dir() {
            return exe_pkg;
        }
    }

    let manifest_pkg = PathBuf::from(env!("CARGO_MANIFEST_DIR")).join("../../builtin_packages");
    if manifest_pkg.is_dir() {
        return manifest_pkg.canonicalize().unwrap_or(manifest_pkg);
    }

    std::env::current_dir().unwrap_or_default().join("builtin_packages")
}

pub const DEFAULT_FASTCOLORS_STY: &str =
    include_str!("../../../builtin_packages/fastcolors.sty");

pub const DEFAULT_FASTSPACING_STY: &str =
    include_str!("../../../builtin_packages/fastspacing.sty");

pub const DEFAULT_FASTTYPOGRAPHY_STY: &str =
    include_str!("../../../builtin_packages/fasttypography.sty");

/// Ensures default builtin packages exist in ~/.fasttex/packages
pub fn ensure_builtin_packages() -> Result<(), DaemonError> {
    let global_dir = global_packages_dir();
    if !global_dir.exists() {
        let _ = fs::create_dir_all(&global_dir);
    }
    let global_colors = global_dir.join("fastcolors.sty");
    if !global_colors.exists() {
        let _ = fs::write(&global_colors, DEFAULT_FASTCOLORS_STY);
        debug!("Provisioned default fastcolors.sty at {}", global_colors.display());
    }
    let global_spacing = global_dir.join("fastspacing.sty");
    if !global_spacing.exists() {
        let _ = fs::write(&global_spacing, DEFAULT_FASTSPACING_STY);
        debug!("Provisioned default fastspacing.sty at {}", global_spacing.display());
    }
    let global_typography = global_dir.join("fasttypography.sty");
    if !global_typography.exists() {
        let _ = fs::write(&global_typography, DEFAULT_FASTTYPOGRAPHY_STY);
        debug!("Provisioned default fasttypography.sty at {}", global_typography.display());
    }

    Ok(())
}

/// Builds the cross-platform `TEXINPUTS` environment variable value.
///
/// Ensures user project directory is searched first, followed by shadow directory,
/// format cache, global builtin packages (~/.fasttex/packages), local packages,
/// and finally standard TeX Live system tree (designated by trailing delimiter `::` or `;;`).
pub fn build_texinputs_env(project_dir: &Path, shadow_dir: &Path) -> String {
    let _ = ensure_builtin_packages();

    let p_str = project_dir.to_string_lossy().replace('\\', "/");
    let s_str = shadow_dir.to_string_lossy().replace('\\', "/");
    let fmt_str = shadow_dir.join("fmt_cache").to_string_lossy().replace('\\', "/");
    let g_pkg = global_packages_dir().to_string_lossy().replace('\\', "/");
    let l_pkg = local_packages_dir().to_string_lossy().replace('\\', "/");

    if cfg!(windows) {
        // On Windows, delimiter is ';'
        // Double semicolon at the end tells kpathsea to append default system search paths
        return format!("{};{};{};{};{};;", p_str, s_str, fmt_str, g_pkg, l_pkg);
    } else {
        // On Unix, delimiter is ':'
        // Double colon at the end tells kpathsea to append default system search paths
        return format!("{}:{}:{}:{}:{}:", p_str, s_str, fmt_str, g_pkg, l_pkg);
    }
}

/// Shadow workspace manager for zero clutter.
#[derive(Debug, Clone)]
pub struct ShadowWorkspace {
    pub project_dir: PathBuf,
    pub shadow_dir: PathBuf,
}

impl ShadowWorkspace {
    pub fn new(project_dir: impl AsRef<Path>, shadow_dir: impl AsRef<Path>) -> Self {
        let p = project_dir.as_ref();
        let s = shadow_dir.as_ref();
        let project_dir = if p.is_absolute() {
            p.to_path_buf()
        } else {
            std::env::current_dir().unwrap_or_default().join(p)
        };
        let shadow_dir = if s.is_absolute() {
            s.to_path_buf()
        } else {
            std::env::current_dir().unwrap_or_default().join(s)
        };
        Self {
            project_dir,
            shadow_dir,
        }
    }

    /// Initializes shadow directory structure.
    pub fn init(&self) -> Result<(), DaemonError> {
        if !self.shadow_dir.exists() {
            fs::create_dir_all(&self.shadow_dir).map_err(DaemonError::Io)?;
            debug!("Created shadow workspace at {}", self.shadow_dir.display());
        }
        self.mirror_source_dirs(&self.project_dir.clone(), 0);
        Ok(())
    }

    /// `\include{chapters/a}` makes TeX write `chapters/a.aux` into the output directory, and TeX
    /// cannot create directories itself — so every source sub-folder must already exist there.
    fn mirror_source_dirs(&self, dir: &Path, depth: usize) {
        if depth > 6 {
            return;
        }
        let Ok(entries) = fs::read_dir(dir) else { return };
        for entry in entries.flatten() {
            let path = entry.path();
            let name = entry.file_name().to_string_lossy().to_string();
            if !path.is_dir() || name.starts_with('.') || matches!(name.as_str(), "node_modules" | "target") {
                continue;
            }
            if let Ok(rel) = path.strip_prefix(&self.project_dir) {
                let _ = fs::create_dir_all(self.shadow_dir.join(rel));
            }
            self.mirror_source_dirs(&path, depth + 1);
        }
    }

    /// Generates `TEXINPUTS` environment value for this workspace.
    pub fn texinputs(&self) -> String {
        build_texinputs_env(&self.project_dir, &self.shadow_dir)
    }

    /// Path to generated PDF in shadow directory.
    pub fn pdf_path(&self, jobname: &str) -> PathBuf {
        self.shadow_dir.join(format!("{}.pdf", jobname))
    }

    /// Path to SyncTeX output in shadow directory (.synctex.gz or .synctex).
    pub fn synctex_path(&self, jobname: &str) -> Option<PathBuf> {
        let gz = self.shadow_dir.join(format!("{}.synctex.gz", jobname));
        if gz.is_file() {
            return Some(gz);
        }
        let raw = self.shadow_dir.join(format!("{}.synctex", jobname));
        if raw.is_file() {
            return Some(raw);
        }
        None
    }

    /// Path to output `.log` file in shadow directory.
    pub fn log_path(&self, jobname: &str) -> PathBuf {
        self.shadow_dir.join(format!("{}.log", jobname))
    }

    /// Path to output `.aux` file in shadow directory.
    pub fn aux_path(&self, jobname: &str) -> PathBuf {
        self.shadow_dir.join(format!("{}.aux", jobname))
    }

    /// Copies compiled PDF to destination (e.g. project root) if desired.
    pub fn export_pdf(&self, jobname: &str, dest: &Path) -> Result<(), DaemonError> {
        let src = self.pdf_path(jobname);
        if !src.is_file() {
            return Err(DaemonError::OutputFileNotFound(src));
        }
        fs::copy(&src, dest).map_err(DaemonError::Io)?;
        Ok(())
    }
}
