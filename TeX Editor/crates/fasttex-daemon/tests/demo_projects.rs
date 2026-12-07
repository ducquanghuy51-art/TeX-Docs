//! Compiles every bundled demo project (`demos/<style-id>/`) the way the app does, with the
//! style packages copied into the project. Needs TeX Live, so it only runs on request:
//!
//!     cargo test -p fasttex-daemon --test demo_projects -- --ignored --nocapture
//!
//! `DEMO=<style-id>` limits the run to one demo; `DEMO_PDF_DIR=<dir>` keeps the PDFs.

use fasttex_daemon::{CompilationMode, CompileOptions, TeXEngine, TeXLiveRunner};
use serde::Deserialize;
use std::fs;
use std::path::{Path, PathBuf};
use std::str::FromStr;

#[derive(Deserialize)]
struct Demo {
    engine: String,
    root: String,
    pages: [usize; 2],
    packages: Vec<String>,
    /// Set for a package guide: every name the package declares must appear in the guide.
    #[serde(default)]
    package: Option<String>,
}

/// Public names a package declares: commands, colours, lengths, environments and options.
/// Internal names containing `@` are skipped.
fn declared_names(sty: &str) -> Vec<String> {
    let code: String = sty
        .lines()
        .map(|line| {
            let bytes = line.as_bytes();
            let cut = (0..bytes.len()).find(|&i| bytes[i] == b'%' && (i == 0 || bytes[i - 1] != b'\\'));
            &line[..cut.unwrap_or(line.len())]
        })
        .collect::<Vec<_>>()
        .join("\n");
    let prefixes = [
        "\\newcommand", "\\renewcommand", "\\definecolor", "\\providecolor", "\\newdimen", "\\def", "\\let",
        "\\newtcolorbox", "\\newenvironment", "\\DeclareStringOption", "\\DeclareBoolOption",
    ];
    let mut names = Vec::new();
    for prefix in prefixes {
        for (start, _) in code.match_indices(prefix) {
            let mut rest = &code[start + prefix.len()..];
            if rest.starts_with(|c: char| c.is_ascii_alphabetic()) {
                continue; // a longer control word, e.g. \definecolorset
            }
            if let Some(after_default) = rest.strip_prefix('[').and_then(|r| r.find(']').map(|i| &r[i + 1..])) {
                rest = after_default;
            }
            let rest = rest.trim_start().trim_start_matches('{').trim_start_matches('\\');
            let name: String = rest.chars().take_while(|c| c.is_ascii_alphabetic() || *c == '@').collect();
            if !name.is_empty() && !name.contains('@') && !names.contains(&name) {
                names.push(name);
            }
        }
    }
    names
}

/// `name` occurs in `text` as a whole word (not inside a longer identifier).
fn mentions(text: &str, name: &str) -> bool {
    text.match_indices(name).any(|(i, _)| {
        let before = text[..i].chars().next_back();
        let after = text[i + name.len()..].chars().next();
        !before.is_some_and(|c| c.is_ascii_alphabetic()) && !after.is_some_and(|c| c.is_ascii_alphabetic())
    })
}

fn tex_sources(dir: &Path, out: &mut String) {
    for entry in fs::read_dir(dir).unwrap() {
        let path = entry.unwrap().path();
        if path.is_dir() {
            tex_sources(&path, out);
        } else if path.extension().is_some_and(|e| e == "tex") {
            out.push_str(&fs::read_to_string(&path).unwrap());
        }
    }
}

#[test]
fn declared_names_cover_the_usual_forms() {
    let sty = "\\newcommand{\\fastA}[1]{}\n\\newcommand\\fastB{}\n\\definecolor{fastRed}{HTML}{FF0000}\n\
               \\newdimen\\fastLen \\fastLen=1pt\n\\def\\fastVal{1pt}\n\\let\\fastAlias=\\fastA\n\
               \\newtcolorbox{fastbox}[2]{}\n\\DeclareStringOption[book]{type}\n\\def\\x@internal{}\n% \\newcommand{\\commented}{}\n";
    assert_eq!(declared_names(sty), ["fastA", "fastB", "fastRed", "fastLen", "fastVal", "fastAlias", "fastbox", "type"]);
    assert!(mentions("dùng \\fastgapXS ở đây", "fastgapXS"));
    assert!(!mentions("dùng \\fastgapXS ở đây", "fastgapX"));
}

fn repo_root() -> PathBuf {
    Path::new(env!("CARGO_MANIFEST_DIR")).join("..").join("..").canonicalize().unwrap()
}

fn copy_tree(src: &Path, dst: &Path) {
    fs::create_dir_all(dst).unwrap();
    for entry in fs::read_dir(src).unwrap() {
        let path = entry.unwrap().path();
        let target = dst.join(path.file_name().unwrap());
        if path.is_dir() {
            copy_tree(&path, &target);
        } else if path.file_name().unwrap() != "demo.json" {
            fs::copy(&path, &target).unwrap();
        }
    }
}

#[tokio::test]
#[ignore = "needs TeX Live; compiles every demo project"]
async fn every_demo_project_compiles_cleanly() {
    let root = repo_root();
    let only = std::env::var("DEMO").ok();
    let pdf_dir = std::env::var("DEMO_PDF_DIR").ok().map(PathBuf::from);
    let mut ids: Vec<String> = fs::read_dir(root.join("demos"))
        .unwrap()
        .map(|e| e.unwrap().file_name().to_string_lossy().to_string())
        .filter(|id| only.as_deref().is_none_or(|o| o == id))
        .collect();
    ids.sort();
    assert!(!ids.is_empty(), "no demo matched");

    let mut failures = Vec::new();
    for id in &ids {
        let dir = root.join("demos").join(id);
        let demo: Demo = serde_json::from_str(&fs::read_to_string(dir.join("demo.json")).unwrap())
            .unwrap_or_else(|e| panic!("{id}/demo.json: {e}"));
        if let Some(pkg) = &demo.package {
            let declared = declared_names(&fs::read_to_string(root.join("builtin_packages").join(pkg)).unwrap());
            let mut guide = String::new();
            tex_sources(&dir, &mut guide);
            let missing: Vec<_> = declared.iter().filter(|n| !mentions(&guide, n)).collect();
            println!("{id:<18} {} tên khai báo trong {pkg}, thiếu {}", declared.len(), missing.len());
            if !missing.is_empty() {
                failures.push(format!("{id}: guide does not mention {missing:?}"));
            }
        }

        let engine = TeXEngine::from_str(&demo.engine).unwrap();
        if !TeXEngine::detect_available().contains(&engine) {
            failures.push(format!("{id}: {} is not installed", demo.engine));
            continue;
        }

        let tmp = tempfile::tempdir().unwrap();
        // Like the app's build folder (~/.fasttex/builds/<hash>): ASCII, here with a space.
        let project = tmp.path().join("du an mau");
        copy_tree(&dir, &project);
        for pkg in &demo.packages {
            fs::copy(root.join("builtin_packages").join(pkg), project.join(pkg))
                .unwrap_or_else(|e| panic!("{id}: package {pkg}: {e}"));
        }

        let runner = TeXLiveRunner::new(&project, project.join(".fasttex").join("shadow"));
        let options = CompileOptions { engine, mode: CompilationMode::Full, synctex: true, max_passes: 3, export_pdf: true };
        let result = match runner.compile(&project.join(&demo.root), &options).await {
            Ok(r) => r,
            Err(e) => {
                failures.push(format!("{id}: {e}"));
                continue;
            }
        };

        let report = &result.diagnostics;
        let pages = report.page_count.unwrap_or(0);
        let warnings = report.warnings().count();
        println!("{id:<18} {pages:>3} trang  {warnings:>3} cảnh báo  {} ms", result.duration_ms);
        for w in report.warnings() {
            let file = w.file.as_deref().and_then(|f| f.file_name()).map(|f| f.to_string_lossy().to_string()).unwrap_or_default();
            println!("    {} ({}:{})", w.message, file, w.line.unwrap_or(0));
        }
        for d in report.errors() {
            failures.push(format!("{id}: {}:{} {}", d.file.as_deref().map(|f| f.display().to_string()).unwrap_or_default(), d.line.unwrap_or(0), d.message));
        }
        match &result.pdf_path {
            Some(pdf) => {
                if let Some(out) = &pdf_dir {
                    fs::create_dir_all(out).unwrap();
                    fs::copy(pdf, out.join(format!("{id}.pdf"))).unwrap();
                }
            }
            None => failures.push(format!("{id}: no PDF")),
        }
        if pages < demo.pages[0] || pages > demo.pages[1] {
            failures.push(format!("{id}: {pages} pages, expected {}-{}", demo.pages[0], demo.pages[1]));
        }
    }
    assert!(failures.is_empty(), "\n{}", failures.join("\n"));
}
