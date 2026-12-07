//! FastTeX CLI and IPC Interface.
//!
//! Ultra-fast, local-first TeX Live compiler wrapper, precompilation orchestrator, and studio backend.

mod commands;

use clap::{Parser, Subcommand};
use std::path::PathBuf;

#[derive(Parser)]
#[command(name = "fasttex")]
#[command(about = "Ultra-fast TeX Live Precompilation Wrapper & Studio Backend in Rust", long_about = None)]
#[command(version)]
struct Cli {
    #[command(subcommand)]
    command: Commands,
}

#[derive(Subcommand)]
enum Commands {
    /// Compiles a LaTeX document with automatic .fmt caching and aux diffing
    Build {
        /// Source .tex file path
        file: PathBuf,

        /// TeX engine (pdflatex, xelatex, lualatex, latexmk)
        #[arg(short, long, default_value = "pdflatex")]
        engine: String,

        /// Disable SyncTeX generation
        #[arg(long)]
        no_synctex: bool,

        /// Disable .fmt preamble format caching
        #[arg(long)]
        no_fmt: bool,

        /// Maximum compilation passes for aux reference convergence
        #[arg(short, long, default_value = "3")]
        passes: usize,

        /// Output results as JSON for IDE/Tauri consumption
        #[arg(long)]
        json: bool,
    },

    /// Instant single-block focus mode compilation under cursor (< 40ms)
    Focus {
        /// Source .tex file path
        file: PathBuf,

        /// Cursor line number (1-indexed)
        #[arg(short, long)]
        line: usize,

        /// TeX engine (pdflatex, xelatex, lualatex)
        #[arg(short, long, default_value = "pdflatex")]
        engine: String,

        /// Output results as JSON
        #[arg(long)]
        json: bool,
    },

    /// Watch mode: automatically recompile on file change
    Watch {
        /// Source .tex file path
        file: PathBuf,

        /// TeX engine
        #[arg(short, long, default_value = "pdflatex")]
        engine: String,
    },

    /// Bidirectional SyncTeX lookup (Forward & Inverse Search)
    Synctex {
        #[command(subcommand)]
        sub: SynctexCommands,
    },

    /// Check and list detected TeX Live engines on system PATH
    CheckEngines,
}

#[derive(Subcommand)]
pub(crate) enum SynctexCommands {
    /// Forward Search: source (file, line) -> PDF (page, x, y, width, height)
    Forward {
        /// Source file path
        file: PathBuf,

        /// Line number
        line: usize,

        /// Column number
        #[arg(short, long)]
        col: Option<usize>,

        /// Path to .synctex.gz or .synctex file (defaults to .fasttex/shadow/<stem>.synctex.gz)
        #[arg(short, long)]
        synctex_file: Option<PathBuf>,
    },

    /// Inverse Search: PDF (page, x, y) -> source (file, line, col)
    Inverse {
        /// Target page number
        page: u32,

        /// X coordinate in PDF points
        x: f64,

        /// Y coordinate in PDF points
        y: f64,

        /// Path to .synctex.gz or .synctex file
        #[arg(short, long)]
        synctex_file: PathBuf,
    },
}

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let cli = Cli::parse();

    match cli.command {
        Commands::Build {
            file,
            engine,
            no_synctex,
            no_fmt,
            passes,
            json,
        } => commands::run_build(file, engine, no_synctex, no_fmt, passes, json).await?,

        Commands::Focus {
            file,
            line,
            engine,
            json,
        } => commands::run_focus(file, line, engine, json).await?,

        Commands::Watch { file, engine } => commands::run_watch(file, engine).await?,

        Commands::Synctex { sub } => commands::run_synctex(sub)?,

        Commands::CheckEngines => commands::run_check_engines(),
    }

    Ok(())
}
