//! Automatic Preamble Format Dumping (.fmt caching) and body splitting.
//!
//! Splits `.tex` documents at `\begin{document}`, generates a 64-bit hash of the preamble,
//! and orchestrates `<engine> -ini ... \dump` to produce precompiled memory images.

use std::fs;
use std::path::{Path, PathBuf};
use tokio::process::Command;
use tracing::{debug, info, warn};
use twox_hash::XxHash64;
use std::hash::Hasher;

use crate::engine::TeXEngine;
use crate::error::DaemonError;
use crate::process::{run_tex, PASS_TIMEOUT};
use crate::shadow::build_texinputs_env;

/// Result of splitting a TeX document into preamble and body.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct DocumentSplit {
    pub preamble: String,
    pub body: String,
    pub preamble_hash: u64,
}

/// Splits TeX source code into preamble and body, skipping commented lines.
pub fn split_document(content: &str, engine: TeXEngine) -> DocumentSplit {
    let mut preamble_lines = Vec::new();
    let mut body_lines = Vec::new();
    let mut found_begin_doc = false;

    for line in content.lines() {
        if found_begin_doc {
            body_lines.push(line);
            continue;
        }

        // Check if line contains \begin{document} without being preceded by a comment
        if let Some(clean_line) = strip_comment(line) {
            if clean_line.contains(r"\begin{document}") {
                found_begin_doc = true;
                body_lines.push(line);
                continue;
            }
        }

        preamble_lines.push(line);
    }

    let preamble = preamble_lines.join("\n");
    let body = body_lines.join("\n");

    let mut hasher = XxHash64::with_seed(0);
    hasher.write(engine.to_string().as_bytes());
    hasher.write(b":");
    // Normalize preamble whitespace for consistent hashing
    for line in preamble.lines() {
        let trimmed = line.trim();
        if !trimmed.is_empty() && !trimmed.starts_with('%') {
            hasher.write(trimmed.as_bytes());
            hasher.write(b"\n");
        }
    }
    let preamble_hash = hasher.finish();

    DocumentSplit {
        preamble,
        body,
        preamble_hash,
    }
}

/// Helper to strip TeX % comment from line while preserving escaped \%.
fn strip_comment(line: &str) -> Option<&str> {
    let mut escaped = false;
    for (i, c) in line.char_indices() {
        if c == '\\' {
            escaped = !escaped;
        } else if c == '%' && !escaped {
            return Some(&line[..i]);
        } else {
            escaped = false;
        }
    }
    Some(line)
}

/// Manager for compiled `.fmt` preamble format images.
#[derive(Debug, Clone)]
pub struct PreambleCache {
    pub cache_dir: PathBuf,
}

impl PreambleCache {
    pub fn new(cache_dir: impl AsRef<Path>) -> Self {
        let c = cache_dir.as_ref();
        let cache_dir = if c.is_absolute() {
            c.to_path_buf()
        } else {
            std::env::current_dir().unwrap_or_default().join(c)
        };
        Self {
            cache_dir,
        }
    }

    /// Gets the path to the `.fmt` file for this hash and engine.
    pub fn fmt_path(&self, engine: TeXEngine, hash: u64) -> PathBuf {
        self.cache_dir.join(format!("{}_{:016x}.fmt", engine, hash))
    }

    /// Checks if a valid `.fmt` already exists on disk.
    pub fn has_fmt(&self, engine: TeXEngine, hash: u64) -> bool {
        let path = self.fmt_path(engine, hash);
        path.is_file() && fs::metadata(&path).map(|m| m.len() > 0).unwrap_or(false)
    }

    /// Marker recording that this preamble cannot be dumped (e.g. XeTeX native fonts).
    pub fn nodump_marker_path(&self, engine: TeXEngine, hash: u64) -> PathBuf {
        self.cache_dir.join(format!("{}_{:016x}.nodump", engine, hash))
    }

    /// Retrieves an existing `.fmt` or triggers precompilation dump if missing.
    pub async fn get_or_dump_fmt(
        &self,
        engine: TeXEngine,
        preamble: &str,
        hash: u64,
        project_dir: &Path,
    ) -> Result<PathBuf, DaemonError> {
        let target_fmt = self.fmt_path(engine, hash);
        if self.has_fmt(engine, hash) {
            debug!(
                "Preamble format cache HIT: {:016x} ({})",
                hash,
                target_fmt.display()
            );
            return Ok(target_fmt);
        }

        let marker = self.nodump_marker_path(engine, hash);
        if marker.is_file() {
            return Err(DaemonError::FormatDumpFailed {
                engine,
                hash,
                log: format!("Preamble previously failed to dump (marker {})", marker.display()),
            });
        }

        info!(
            "Preamble format cache MISS: {:016x}. Dumping format with {}...",
            hash, engine
        );
        fs::create_dir_all(&self.cache_dir).map_err(DaemonError::Io)?;

        let jobname = format!("{}_{:016x}", engine, hash);
        let preamble_file_name = format!("{}.tex", jobname);
        let preamble_tex_path = self.cache_dir.join(&preamble_file_name);

        // Inject \dump at end of preamble
        let mut preamble_content = preamble.to_string();
        if !preamble_content.contains(r"\dump") {
            preamble_content.push_str("\n\\dump\n");
        }

        fs::write(&preamble_tex_path, &preamble_content).map_err(DaemonError::Io)?;

        let args = engine.build_fmt_dump_args(&jobname, &preamble_file_name);
        let texinputs = build_texinputs_env(project_dir, &self.cache_dir);

        let binary = engine.binary_name();
        let mut cmd = Command::new(binary);
        cmd.args(&args).current_dir(&self.cache_dir).env("TEXINPUTS", &texinputs);

        let output = match run_tex(cmd, engine, PASS_TIMEOUT).await {
            Ok(output) => output,
            Err(e @ DaemonError::Timeout { .. }) => {
                // A preamble that loops would otherwise stall every later compile again.
                let _ = fs::remove_file(&target_fmt);
                let _ = fs::write(&marker, b"");
                return Err(e);
            }
            Err(e) => return Err(e),
        };

        if !output.status.success() || !target_fmt.is_file() {
            // XeTeX still writes a partial .fmt after "Can't \dump a format with native
            // fonts"; has_fmt() would accept it next time and every compile would abort.
            let _ = fs::remove_file(&target_fmt);
            let _ = fs::write(&marker, b"");
            let log_text = String::from_utf8_lossy(&output.stdout);
            let err_text = String::from_utf8_lossy(&output.stderr);
            warn!(
                "Format dump failed for engine {}. Exit code: {:?}\nStdout: {}\nStderr: {}",
                engine,
                output.status.code(),
                log_text,
                err_text
            );
            return Err(DaemonError::FormatDumpFailed {
                engine,
                hash,
                log: format!("{}\n{}", log_text, err_text),
            });
        }

        info!(
            "Successfully precompiled and dumped .fmt: {}",
            target_fmt.display()
        );
        Ok(target_fmt)
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_split_preamble() {
        let src = r#"\documentclass{article}
\usepackage{amsmath}
% comment before begin
\begin{document}
Hello World!
\end{document}
"#;
        let split = split_document(src, TeXEngine::PdfLatex);
        assert!(split.preamble.contains(r"\usepackage{amsmath}"));
        assert!(!split.preamble.contains("Hello World"));
        assert!(split.body.starts_with(r"\begin{document}"));
        assert!(split.body.contains("Hello World!"));
        assert_ne!(split.preamble_hash, 0);
    }
}
