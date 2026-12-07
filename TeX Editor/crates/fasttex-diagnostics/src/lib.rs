//! FastTeX Diagnostics: High-performance TeX Live log parser and error/warning extractor.

pub mod parser;
pub mod types;

pub use parser::LogParser;
pub use types::{DiagnosticCategory, DiagnosticReport, DiagnosticSeverity, LatexDiagnostic};
