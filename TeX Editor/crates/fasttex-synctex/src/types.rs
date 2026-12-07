//! High-speed native Rust `.synctex.gz` and `.synctex` decompressor and bidirectional coordinate indexer.
//!
//! Provides Forward Search `(file, line, col) -> (page, x, y, width, height)` and
//! Inverse Search `(page, x, y) -> (file, line, col)` with sub-millisecond lookup latency.

use serde::{Deserialize, Serialize};
use std::path::PathBuf;
use thiserror::Error;

#[derive(Error, Debug)]
pub enum SyncTexError {
    #[error("I/O error: {0}")]
    Io(#[from] std::io::Error),
    #[error("Decompression failed: {0}")]
    Decompress(String),
    #[error("Malformed SyncTeX format: {0}")]
    Malformed(String),
}

/// A target location in the rendered PDF in standard PDF points (1/72 inch).
#[derive(Debug, Clone, Copy, PartialEq, Serialize, Deserialize)]
pub struct SyncPoint {
    pub page: u32,
    pub x: f64,
    pub y: f64,
    pub width: f64,
    pub height: f64,
}

/// Source coordinate in a LaTeX source file.
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct SourceLocation {
    pub file: PathBuf,
    pub line: usize,
    pub column: Option<usize>,
}

/// An internal record extracted from the SyncTeX stream.
#[derive(Debug, Clone, Copy)]
pub struct SyncRecord {
    pub tag: u32,
    pub line: usize,
    pub column: Option<usize>,
    pub page: u32,
    pub x: f64,
    pub y: f64,
    pub width: f64,
    pub height: f64,
}

impl SyncRecord {
    /// Checks if a given point (x, y) is inside the bounding box.
    pub fn contains(&self, px: f64, py: f64) -> bool {
        let min_x = self.x;
        let max_x = self.x + self.width.max(1.0);
        let min_y = self.y - self.height.max(1.0);
        let max_y = self.y + 1.0;
        px >= min_x && px <= max_x && py >= min_y && py <= max_y
    }

    /// Squared Euclidean distance to point (px, py).
    pub fn distance_squared(&self, px: f64, py: f64) -> f64 {
        let center_x = self.x + (self.width / 2.0);
        let center_y = self.y - (self.height / 2.0);
        let dx = px - center_x;
        let dy = py - center_y;
        (dx * dx) + (dy * dy)
    }
}
