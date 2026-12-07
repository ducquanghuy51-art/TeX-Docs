//! High-speed stream and log parser for TeX Live diagnostics.
//!
//! Parses `-file-line-error` output and detailed `.log` files to extract
//! structured errors, warnings, box overfull/underfull alerts, and missing package hints.

use std::path::PathBuf;
use serde::{Deserialize, Serialize};

/// Severity of a parsed TeX diagnostic.
#[derive(Debug, Clone, Copy, PartialEq, Eq, PartialOrd, Ord, Serialize, Deserialize)]
#[serde(rename_all = "lowercase")]
pub enum DiagnosticSeverity {
    Info,
    Warning,
    Error,
}

/// Category of the diagnostic.
#[derive(Debug, Clone, Copy, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "snake_case")]
pub enum DiagnosticCategory {
    SyntaxError,
    UndefinedReference,
    UndefinedCitation,
    MissingPackage,
    BoxWarning,
    FontWarning,
    RerunNotice,
    Generic,
}

/// A structured LaTeX diagnostic message.
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct LatexDiagnostic {
    pub file: Option<PathBuf>,
    pub line: Option<usize>,
    pub column: Option<usize>,
    pub severity: DiagnosticSeverity,
    pub category: DiagnosticCategory,
    pub message: String,
    pub context_snippet: Option<String>,
    pub help: Option<String>,
}

impl LatexDiagnostic {
    pub fn new(severity: DiagnosticSeverity, category: DiagnosticCategory, message: impl Into<String>) -> Self {
        Self {
            file: None,
            line: None,
            column: None,
            severity,
            category,
            message: message.into(),
            context_snippet: None,
            help: None,
        }
    }

    pub fn with_location(mut self, file: Option<PathBuf>, line: Option<usize>) -> Self {
        self.file = file;
        self.line = line;
        self
    }

    pub fn with_snippet(mut self, snippet: impl Into<String>) -> Self {
        self.context_snippet = Some(snippet.into());
        self
    }

    pub fn with_help(mut self, help: impl Into<String>) -> Self {
        self.help = Some(help.into());
        self
    }
}

/// Comprehensive report of parsed diagnostics.
#[derive(Debug, Clone, Default, Serialize, Deserialize)]
pub struct DiagnosticReport {
    pub diagnostics: Vec<LatexDiagnostic>,
    pub needs_rerun: bool,
    pub page_count: Option<usize>,
    pub output_file: Option<String>,
}

impl DiagnosticReport {
    pub fn has_errors(&self) -> bool {
        self.diagnostics.iter().any(|d| d.severity == DiagnosticSeverity::Error)
    }

    pub fn errors(&self) -> impl Iterator<Item = &LatexDiagnostic> {
        self.diagnostics.iter().filter(|d| d.severity == DiagnosticSeverity::Error)
    }

    pub fn warnings(&self) -> impl Iterator<Item = &LatexDiagnostic> {
        self.diagnostics.iter().filter(|d| d.severity == DiagnosticSeverity::Warning)
    }

    /// Formats report in human-readable compiler style.
    pub fn format_pretty(&self) -> String {
        let mut out = String::new();
        for d in &self.diagnostics {
            let sev_str = match d.severity {
                DiagnosticSeverity::Error => "\x1b[31merror\x1b[0m",
                DiagnosticSeverity::Warning => "\x1b[33mwarning\x1b[0m",
                DiagnosticSeverity::Info => "\x1b[36minfo\x1b[0m",
            };
            let loc_str = match (&d.file, d.line) {
                (Some(f), Some(l)) => format!("{}:{}: ", f.display(), l),
                (Some(f), None) => format!("{}: ", f.display()),
                _ => String::new(),
            };

            out.push_str(&format!("{}{}: {}\n", loc_str, sev_str, d.message));
            if let Some(snippet) = &d.context_snippet {
                out.push_str(&format!("    | {}\n", snippet));
            }
            if let Some(help) = &d.help {
                out.push_str(&format!("    = note: {}\n", help));
            }
        }

        if self.needs_rerun {
            out.push_str("\x1b[35mnote\x1b[0m: Cross-references or citations mutated; rerun required.\n");
        }

        out
    }
}
