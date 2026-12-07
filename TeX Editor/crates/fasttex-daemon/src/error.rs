//! Error types for fasttex-daemon.

use std::path::PathBuf;
use thiserror::Error;
use crate::engine::TeXEngine;

#[derive(Error, Debug)]
pub enum DaemonError {
    #[error("I/O error: {0}")]
    Io(#[from] std::io::Error),

    #[error("Failed to dump preamble format with engine {engine} (hash: {hash:016x}): {log}")]
    FormatDumpFailed {
        engine: TeXEngine,
        hash: u64,
        log: String,
    },

    #[error("Compilation failed with engine {engine} (exit code: {status_code:?}):\n{log}")]
    CompilationFailed {
        engine: TeXEngine,
        status_code: Option<i32>,
        log: String,
    },

    #[error("{engine} không phản hồi sau {secs} giây nên đã bị dừng (tài liệu có thể bị lặp vô hạn).")]
    Timeout { engine: TeXEngine, secs: u64 },

    #[error("SyncTeX error: {0}")]
    SyncTex(#[from] fasttex_synctex::SyncTexError),

    #[error("Expected output file not found: {0}")]
    OutputFileNotFound(PathBuf),

    #[error("TeX engine executable not found on system PATH: {0}")]
    EngineNotFound(String),

    #[error("Daemon internal error: {0}")]
    Internal(String),
}
