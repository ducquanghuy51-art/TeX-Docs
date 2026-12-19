//! TeX Live Runner: Process pool orchestration, multi-pass aux diffing, and focus mode execution.

use std::fs;
use std::hash::Hasher;
use std::path::{Path, PathBuf};
use std::time::Instant;
use tokio::process::Command;
use tracing::{debug, info, warn};
use twox_hash::XxHash64;

use fasttex_diagnostics::{DiagnosticReport, LogParser};
use fasttex_synctex::SyncIndex;

use crate::block_scanner::BlockScanner;
use crate::engine::{required_engine, TeXEngine};
use crate::error::DaemonError;
use crate::preamble::{split_document, PreambleCache};
use crate::process::{run_tex, PASS_TIMEOUT};
use crate::shadow::ShadowWorkspace;

pub use crate::compile_types::{CompilationMode, CompileOptions, CompileResult};

/// Main orchestration runner.
pub struct TeXLiveRunner {
    pub shadow: ShadowWorkspace,
    pub preamble_cache: PreambleCache,
    pub log_parser: LogParser,
}

impl TeXLiveRunner {
    pub fn new(project_dir: impl AsRef<Path>, shadow_dir: impl AsRef<Path>) -> Self {
        let p_dir = project_dir.as_ref().to_path_buf();
        let s_dir = shadow_dir.as_ref().to_path_buf();
        let fmt_dir = s_dir.join("fmt_cache");

        Self {
            shadow: ShadowWorkspace::new(p_dir, s_dir),
            preamble_cache: PreambleCache::new(fmt_dir),
            log_parser: LogParser::new(),
        }
    }

    /// Compiles a document according to options.
    pub async fn compile(
        &self,
        source_path: &Path,
        options: &CompileOptions,
    ) -> Result<CompileResult, DaemonError> {
        let start_time = Instant::now();
        self.shadow.init()?;

        let source_content = fs::read_to_string(source_path).map_err(DaemonError::Io)?;
        let jobname = source_path
            .file_stem()
            .and_then(|s| s.to_str())
            .unwrap_or("document");

        // A class that needs one engine overrides the chosen one. Its preamble loads fonts and Lua
        // code, which LuaLaTeX cannot dump into a format, so no `.fmt` is tried.
        let required = required_engine(&source_content);
        let mut options = options.clone();
        if let Some(engine) = required {
            options.engine = engine;
        }
        let options = &options;
        let dump = required.is_none() && options.engine.supports_format_dump();

        match options.mode {
            CompilationMode::Focus { cursor_line } => {
                self.compile_focus_internal(
                    source_path,
                    &source_content,
                    cursor_line,
                    options,
                    dump,
                    start_time,
                )
                .await
            }
            CompilationMode::Full => {
                self.compile_full_internal(source_path, &source_content, jobname, options, dump, start_time)
                    .await
            }
            CompilationMode::Standard => {
                self.compile_standard_internal(source_path, jobname, options, start_time)
                    .await
            }
        }
    }

    /// Pillar 2: Instant Focus Mode (< 40ms single-block compile).
    async fn compile_focus_internal(
        &self,
        _source_path: &Path,
        content: &str,
        cursor_line: usize,
        options: &CompileOptions,
        dump: bool,
        start_time: Instant,
    ) -> Result<CompileResult, DaemonError> {
        let active_block = BlockScanner::scan_active_block(content, cursor_line);
        let focus_body = BlockScanner::build_focus_document(&active_block);

        let split = split_document(content, options.engine);

        // Precompile or fetch format dump for preamble
        let fmt_path = if dump {
            match self
                .preamble_cache
                .get_or_dump_fmt(
                    options.engine,
                    &split.preamble,
                    split.preamble_hash,
                    &self.shadow.project_dir,
                )
                .await
            {
                Ok(path) => Some(path),
                Err(e) => {
                    warn!("Format dumping failed in focus mode: {}. Falling back to full preamble.", e);
                    None
                }
            }
        } else {
            None
        };

        let focus_jobname = "fasttex_focus";
        let focus_file = self.shadow.shadow_dir.join(format!("{}.tex", focus_jobname));

        if fmt_path.is_some() {
            // Write only body
            fs::write(&focus_file, &focus_body).map_err(DaemonError::Io)?;
        } else {
            // Write full preamble + focus body
            let full_doc = format!("{}\n{}", split.preamble, focus_body);
            fs::write(&focus_file, &full_doc).map_err(DaemonError::Io)?;
        }

        let (diag_report, _) = self
            .run_engine_pass(options.engine, &focus_file, fmt_path.as_deref(), options.synctex)
            .await?;

        let pdf = self.shadow.pdf_path(focus_jobname);
        let pdf_path = if pdf.is_file() { Some(pdf) } else { None };

        let synctex_index = if options.synctex {
            self.load_synctex(focus_jobname)
        } else {
            None
        };

        let duration_ms = start_time.elapsed().as_millis() as u64;
        debug!("Instant Focus compilation finished in {}ms", duration_ms);

        Ok(CompileResult {
            pdf_path,
            synctex_index,
            diagnostics: diag_report,
            duration_ms,
            passes_run: 1,
            mode: options.mode,
            used_fmt: fmt_path.is_some(),
            active_block: Some(active_block),
        })
    }

    /// Pillar 1 & 3: Full Document Mode with cached .fmt and .aux diffing.
    async fn compile_full_internal(
        &self,
        source_path: &Path,
        content: &str,
        jobname: &str,
        options: &CompileOptions,
        dump: bool,
        start_time: Instant,
    ) -> Result<CompileResult, DaemonError> {
        let split = split_document(content, options.engine);

        let fmt_path = if dump {
            match self
                .preamble_cache
                .get_or_dump_fmt(
                    options.engine,
                    &split.preamble,
                    split.preamble_hash,
                    &self.shadow.project_dir,
                )
                .await
            {
                Ok(path) => Some(path),
                Err(e) => {
                    warn!("Format dumping failed; falling back to direct compile: {}", e);
                    None
                }
            }
        } else {
            None
        };

        // If we have a .fmt, we compile sanitized body. Otherwise compile original source.
        let target_input = if fmt_path.is_some() {
            let body_file = self.shadow.shadow_dir.join(format!("{}.tex", jobname));
            fs::write(&body_file, &split.body).map_err(DaemonError::Io)?;
            body_file
        } else {
            source_path.to_path_buf()
        };

        let mut passes = 0;
        let mut last_report = DiagnosticReport::default();

        while passes < options.max_passes {
            let aux_hash_before = hash_all_aux_files(&self.shadow.shadow_dir);

            let (report, _) = self
                .run_engine_pass(options.engine, &target_input, fmt_path.as_deref(), options.synctex)
                .await?;

            passes += 1;
            last_report = report;

            if last_report.has_errors() && !self.shadow.pdf_path(jobname).is_file() {
                // Stop immediately if fatal error prevented PDF generation
                break;
            }

            let aux_hash_after = hash_all_aux_files(&self.shadow.shadow_dir);

            // Check if another pass is required
            let aux_mutated = aux_hash_before != aux_hash_after;
            let rerun_flagged = last_report.needs_rerun;

            if !aux_mutated && !rerun_flagged {
                debug!("Auxiliary references converged in {} pass(es).", passes);
                break;
            }

            debug!(
                "Pass {} finished: aux_mutated={}, needs_rerun={}. Re-running...",
                passes, aux_mutated, rerun_flagged
            );
        }

        let shadow_pdf = self.shadow.pdf_path(jobname);
        let pdf_path = if shadow_pdf.is_file() {
            if options.export_pdf {
                let dest = self.shadow.project_dir.join(format!("{}.pdf", jobname));
                let _ = fs::copy(&shadow_pdf, &dest);
                Some(dest)
            } else {
                Some(shadow_pdf)
            }
        } else {
            None
        };

        let synctex_index = if options.synctex {
            self.load_synctex(jobname)
        } else {
            None
        };

        let duration_ms = start_time.elapsed().as_millis() as u64;
        info!(
            "Full compilation completed in {}ms across {} pass(es)",
            duration_ms, passes
        );

        Ok(CompileResult {
            pdf_path,
            synctex_index,
            diagnostics: last_report,
            duration_ms,
            passes_run: passes,
            mode: options.mode,
            used_fmt: fmt_path.is_some(),
            active_block: None,
        })
    }

    /// Standard single/multi-pass compile without format dumping.
    async fn compile_standard_internal(
        &self,
        source_path: &Path,
        jobname: &str,
        options: &CompileOptions,
        start_time: Instant,
    ) -> Result<CompileResult, DaemonError> {
        let mut passes = 0;
        let mut last_report = DiagnosticReport::default();

        while passes < options.max_passes {
            let aux_hash_before = hash_all_aux_files(&self.shadow.shadow_dir);

            let (report, _) = self
                .run_engine_pass(options.engine, source_path, None, options.synctex)
                .await?;

            passes += 1;
            last_report = report;

            if last_report.has_errors() && !self.shadow.pdf_path(jobname).is_file() {
                break;
            }

            let aux_hash_after = hash_all_aux_files(&self.shadow.shadow_dir);
            if aux_hash_before == aux_hash_after && !last_report.needs_rerun {
                break;
            }
        }

        let shadow_pdf = self.shadow.pdf_path(jobname);
        let pdf_path = if shadow_pdf.is_file() {
            if options.export_pdf {
                let dest = self.shadow.project_dir.join(format!("{}.pdf", jobname));
                let _ = fs::copy(&shadow_pdf, &dest);
                Some(dest)
            } else {
                Some(shadow_pdf)
            }
        } else {
            None
        };

        let synctex_index = if options.synctex {
            self.load_synctex(jobname)
        } else {
            None
        };

        let duration_ms = start_time.elapsed().as_millis() as u64;

        Ok(CompileResult {
            pdf_path,
            synctex_index,
            diagnostics: last_report,
            duration_ms,
            passes_run: passes,
            mode: options.mode,
            used_fmt: false,
            active_block: None,
        })
    }

    /// Executes a single child process engine pass and parses output logs.
    async fn run_engine_pass(
        &self,
        engine: TeXEngine,
        input_file: &Path,
        fmt_path: Option<&Path>,
        synctex: bool,
    ) -> Result<(DiagnosticReport, String), DaemonError> {
        let input_clean = if input_file.is_absolute() {
            input_file.to_path_buf()
        } else {
            std::env::current_dir()
                .unwrap_or_default()
                .join(input_file)
        };

        let args = engine.build_compile_args(
            &input_clean,
            &self.shadow.shadow_dir,
            fmt_path,
            synctex,
        );

        let binary = engine.binary_name();
        let texinputs = self.shadow.texinputs();

        let mut cmd = Command::new(binary);
        // LuaLaTeX finds a package's Lua modules through LUAINPUTS, not TEXINPUTS.
        cmd.args(&args)
            .current_dir(&self.shadow.shadow_dir)
            .env("TEXINPUTS", &texinputs)
            .env("LUAINPUTS", &texinputs);

        let output = run_tex(cmd, engine, PASS_TIMEOUT).await?;
        let stdout_str = String::from_utf8_lossy(&output.stdout).to_string();

        let jobname = input_file.file_stem().and_then(|s| s.to_str()).unwrap_or("document");
        let log_file = self.shadow.log_path(jobname);
        let log_content = if log_file.is_file() {
            fs::read_to_string(&log_file).unwrap_or_else(|_| stdout_str.clone())
        } else {
            stdout_str.clone()
        };

        let report = self.log_parser.parse_str(&log_content);

        Ok((report, stdout_str))
    }

    /// Loads SyncTeX spatial index from shadow directory.
    fn load_synctex(&self, jobname: &str) -> Option<SyncIndex> {
        if let Some(synctex_path) = self.shadow.synctex_path(jobname) {
            match SyncIndex::from_file(&synctex_path) {
                Ok(index) => Some(index),
                Err(e) => {
                    warn!("Failed to parse SyncTeX output: {}", e);
                    None
                }
            }
        } else {
            None
        }
    }
}

fn hash_all_aux_files(shadow_dir: &Path) -> u64 {
    let mut hasher = XxHash64::with_seed(0);
    if let Ok(entries) = fs::read_dir(shadow_dir) {
        let mut paths: Vec<PathBuf> = entries
            .flatten()
            .map(|e| e.path())
            .filter(|p| {
                p.extension()
                    .and_then(|s| s.to_str())
                    .map_or(false, |ext| matches!(ext, "aux" | "toc" | "lof" | "lot" | "out" | "bbl"))
            })
            .collect();
        paths.sort();
        for p in paths {
            if let Ok(bytes) = fs::read(&p) {
                hasher.write(p.file_name().unwrap_or_default().to_string_lossy().as_bytes());
                hasher.write(&bytes);
            }
        }
    }
    hasher.finish()
}
