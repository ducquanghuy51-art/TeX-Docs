use crate::block_scanner::ActiveBlock;
use crate::engine::TeXEngine;
use fasttex_diagnostics::DiagnosticReport;
use fasttex_synctex::SyncIndex;
use std::path::PathBuf;

/// Compilation mode selection.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum CompilationMode {
    /// Compiles complete document using precompiled format + smart multi-pass.
    Full,
    /// Instant single-block focus mode under cursor (< 40ms).
    Focus { cursor_line: usize },
    /// Standard direct compilation without format dumping.
    Standard,
}

/// Compilation options for TeX Live execution.
#[derive(Debug, Clone)]
pub struct CompileOptions {
    pub engine: TeXEngine,
    pub mode: CompilationMode,
    pub synctex: bool,
    pub max_passes: usize,
    pub export_pdf: bool,
}

impl Default for CompileOptions {
    fn default() -> Self {
        Self {
            engine: TeXEngine::PdfLatex,
            mode: CompilationMode::Full,
            synctex: true,
            max_passes: 3,
            export_pdf: true,
        }
    }
}

/// Structured result of a compilation run.
#[derive(Debug, Clone)]
pub struct CompileResult {
    pub pdf_path: Option<PathBuf>,
    pub synctex_index: Option<SyncIndex>,
    pub diagnostics: DiagnosticReport,
    pub duration_ms: u64,
    pub passes_run: usize,
    pub mode: CompilationMode,
    pub used_fmt: bool,
    pub active_block: Option<ActiveBlock>,
}
