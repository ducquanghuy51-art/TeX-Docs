//! FastTeX SyncTeX: Native Rust parser and spatial index for `.synctex` / `.synctex.gz`.

pub mod index;
pub mod parser;
pub mod types;

pub use index::SyncIndex;
pub use types::{SourceLocation, SyncPoint, SyncRecord, SyncTexError};
