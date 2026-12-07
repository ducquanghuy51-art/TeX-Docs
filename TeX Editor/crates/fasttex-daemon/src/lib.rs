//! FastTeX Daemon: Core TeX Live process pool, .fmt preamble cache manager,
//! .aux hash diffing, active-block focus mode, and shadow directory orchestrator.

pub mod block_scanner;
pub mod compile_types;
pub mod engine;
pub mod error;
pub mod preamble;
pub mod process;
pub mod runner;
pub mod shadow;
pub mod watcher;

pub use block_scanner::{ActiveBlock, BlockKind, BlockScanner};
pub use engine::TeXEngine;
pub use error::DaemonError;
pub use preamble::{split_document, DocumentSplit, PreambleCache};
pub use runner::{CompilationMode, CompileOptions, CompileResult, TeXLiveRunner};
pub use shadow::{
    ensure_builtin_packages, global_packages_dir, local_packages_dir, ShadowWorkspace,
    DEFAULT_FASTCOLORS_STY,
};
pub use watcher::LiveWatcher;
