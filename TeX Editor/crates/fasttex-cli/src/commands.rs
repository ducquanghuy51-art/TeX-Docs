use crate::SynctexCommands;
use fasttex_daemon::{
    CompilationMode, CompileOptions, LiveWatcher, TeXEngine, TeXLiveRunner,
};
use fasttex_synctex::SyncIndex;
use serde::Serialize;
use std::path::{Path, PathBuf};
use std::str::FromStr;
use tracing_subscriber::{layer::SubscriberExt, util::SubscriberInitExt};

#[derive(Serialize)]
struct JsonBuildOutput {
    success: bool,
    pdf_path: Option<String>,
    duration_ms: u64,
    passes: usize,
    used_fmt: bool,
    diagnostics: fasttex_diagnostics::DiagnosticReport,
}

pub fn init_tracing(is_json: bool) {
    if !is_json {
        let _ = tracing_subscriber::registry()
            .with(tracing_subscriber::EnvFilter::new(
                std::env::var("RUST_LOG").unwrap_or_else(|_| "info".into()),
            ))
            .with(tracing_subscriber::fmt::layer())
            .try_init();
    }
}

pub async fn run_build(
    file: PathBuf,
    engine: String,
    no_synctex: bool,
    no_fmt: bool,
    passes: usize,
    json: bool,
) -> Result<(), Box<dyn std::error::Error>> {
    init_tracing(json);
    let te = TeXEngine::from_str(&engine)?;
    let project_dir = file.parent().unwrap_or_else(|| Path::new("."));
    let shadow_dir = project_dir.join(".fasttex").join("shadow");

    let runner = TeXLiveRunner::new(project_dir, shadow_dir);
    let mode = if no_fmt {
        CompilationMode::Standard
    } else {
        CompilationMode::Full
    };

    let options = CompileOptions {
        engine: te,
        mode,
        synctex: !no_synctex,
        max_passes: passes,
        export_pdf: true,
    };

    let result = runner.compile(&file, &options).await?;

    if json {
        let out = JsonBuildOutput {
            success: !result.diagnostics.has_errors() && result.pdf_path.is_some(),
            pdf_path: result.pdf_path.map(|p| p.to_string_lossy().to_string()),
            duration_ms: result.duration_ms,
            passes: result.passes_run,
            used_fmt: result.used_fmt,
            diagnostics: result.diagnostics,
        };
        println!("{}", serde_json::to_string_pretty(&out)?);
    } else {
        println!(
            "Compilation finished in {}ms (passes: {}, cached fmt: {})",
            result.duration_ms, result.passes_run, result.used_fmt
        );
        if let Some(pdf) = result.pdf_path {
            println!("Output PDF: \x1b[32m{}\x1b[0m", pdf.display());
        }
        print!("{}", result.diagnostics.format_pretty());
    }
    Ok(())
}

pub async fn run_focus(
    file: PathBuf,
    line: usize,
    engine: String,
    json: bool,
) -> Result<(), Box<dyn std::error::Error>> {
    init_tracing(json);
    let te = TeXEngine::from_str(&engine)?;
    let project_dir = file.parent().unwrap_or_else(|| Path::new("."));
    let shadow_dir = project_dir.join(".fasttex").join("shadow");

    let runner = TeXLiveRunner::new(project_dir, shadow_dir);
    let options = CompileOptions {
        engine: te,
        mode: CompilationMode::Focus { cursor_line: line },
        synctex: true,
        max_passes: 1,
        export_pdf: false,
    };

    let result = runner.compile(&file, &options).await?;

    if json {
        let out = JsonBuildOutput {
            success: !result.diagnostics.has_errors() && result.pdf_path.is_some(),
            pdf_path: result.pdf_path.map(|p| p.to_string_lossy().to_string()),
            duration_ms: result.duration_ms,
            passes: result.passes_run,
            used_fmt: result.used_fmt,
            diagnostics: result.diagnostics,
        };
        println!("{}", serde_json::to_string_pretty(&out)?);
    } else {
        println!(
            "Instant Focus Mode: {}ms (cached fmt: {})",
            result.duration_ms, result.used_fmt
        );
        if let Some(block) = result.active_block {
            println!(
                "Active Block: lines {}-{} (kind: {:?}, label: {:?})",
                block.start_line, block.end_line, block.kind, block.label
            );
        }
        if let Some(pdf) = result.pdf_path {
            println!("Focus Preview PDF: \x1b[32m{}\x1b[0m", pdf.display());
        }
        print!("{}", result.diagnostics.format_pretty());
    }
    Ok(())
}

pub async fn run_watch(file: PathBuf, engine: String) -> Result<(), Box<dyn std::error::Error>> {
    init_tracing(false);
    let te = TeXEngine::from_str(&engine)?;
    let project_dir = file.parent().unwrap_or_else(|| Path::new("."));
    let shadow_dir = project_dir.join(".fasttex").join("shadow");

    let runner = TeXLiveRunner::new(project_dir, shadow_dir);
    let options = CompileOptions {
        engine: te,
        mode: CompilationMode::Full,
        synctex: true,
        max_passes: 2,
        export_pdf: true,
    };

    let (tx, mut rx) = tokio::sync::mpsc::channel(16);
    let watcher = LiveWatcher::new(runner, &file, options);

    tokio::spawn(async move {
        if let Err(e) = watcher.run_watch_loop(tx).await {
            eprintln!("Watcher error: {}", e);
        }
    });

    println!("FastTeX Live Watcher running on {}. Press Ctrl+C to stop.", file.display());
    while let Some(res) = rx.recv().await {
        println!(
            "==> Recompiled in {}ms (passes: {})",
            res.duration_ms, res.passes_run
        );
        if let Some(pdf) = res.pdf_path {
            println!("    PDF updated: {}", pdf.display());
        }
        if res.diagnostics.has_errors() {
            eprint!("{}", res.diagnostics.format_pretty());
        }
    }
    Ok(())
}

pub fn run_synctex(sub: SynctexCommands) -> Result<(), Box<dyn std::error::Error>> {
    match sub {
        SynctexCommands::Forward {
            file,
            line,
            col,
            synctex_file,
        } => {
            let synctex_path = resolve_synctex_path(&file, synctex_file)?;
            let index = SyncIndex::from_file(&synctex_path)?;

            if let Some(pt) = index.forward_search(&file, line, col) {
                println!(
                    "Page: {} | Box: (x: {:.2}, y: {:.2}, w: {:.2}, h: {:.2})",
                    pt.page, pt.x, pt.y, pt.width, pt.height
                );
            } else {
                eprintln!("No SyncTeX match found for {}:{}", file.display(), line);
            }
        }

        SynctexCommands::Inverse {
            page,
            x,
            y,
            synctex_file,
        } => {
            let index = SyncIndex::from_file(&synctex_file)?;
            if let Some(loc) = index.inverse_search(page, x, y) {
                println!(
                    "Source: {}:{}:{}",
                    loc.file.display(),
                    loc.line,
                    loc.column.unwrap_or(1)
                );
            } else {
                eprintln!("No source match found for page {} at ({:.2}, {:.2})", page, x, y);
            }
        }
    }
    Ok(())
}

pub fn run_check_engines() {
    println!("Detecting installed TeX Live engines...");
    let available = TeXEngine::detect_available();
    if available.is_empty() {
        println!("\x1b[31mNo TeX Live engines detected on PATH!\x1b[0m");
    } else {
        for eng in available {
            println!(
                "  \x1b[32m✔\x1b[0m {} (executable: {})",
                eng,
                eng.binary_name()
            );
        }
    }
}

fn resolve_synctex_path(source_file: &Path, explicit: Option<PathBuf>) -> Result<PathBuf, String> {
    if let Some(p) = explicit {
        if p.is_file() {
            return Ok(p);
        }
    }

    let project_dir = source_file.parent().unwrap_or_else(|| Path::new("."));
    let stem = source_file.file_stem().and_then(|s| s.to_str()).unwrap_or("document");

    let candidates = [
        project_dir.join(".fasttex").join("shadow").join(format!("{}.synctex.gz", stem)),
        project_dir.join(".fasttex").join("shadow").join(format!("{}.synctex", stem)),
        project_dir.join(format!("{}.synctex.gz", stem)),
        project_dir.join(format!("{}.synctex", stem)),
    ];

    for c in candidates {
        if c.is_file() {
            return Ok(c);
        }
    }

    Err(format!(
        "Could not find .synctex.gz for '{}'. Please compile with --synctex first.",
        source_file.display()
    ))
}
