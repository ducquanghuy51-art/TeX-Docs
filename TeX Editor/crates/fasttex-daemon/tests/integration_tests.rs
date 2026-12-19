use fasttex_daemon::{
    BlockKind, BlockScanner, CompilationMode, CompileOptions, TeXEngine, TeXLiveRunner,
};
use tempfile::tempdir;

#[test]
fn test_block_scanner_environments() {
    let doc = r#"\documentclass{article}
\usepackage{tikz}
\begin{document}
Intro text here.

\begin{equation}
\label{eq:test}
E = mc^2
\end{equation}

More text.

\begin{tikzpicture}
\draw (0,0) -- (10,10);
\end{tikzpicture}

\end{document}
"#;

    // Line 7: inside equation
    let block = BlockScanner::scan_active_block(doc, 7);
    assert_eq!(block.kind, BlockKind::Environment);
    assert_eq!(block.label.as_deref(), Some("equation"));
    assert!(block.content.contains("E = mc^2"));

    // Line 14: inside tikzpicture
    let block2 = BlockScanner::scan_active_block(doc, 14);
    assert_eq!(block2.kind, BlockKind::Environment);
    assert_eq!(block2.label.as_deref(), Some("tikzpicture"));
    assert!(block2.content.contains(r"\draw (0,0) -- (10,10);"));

    let focus_doc = BlockScanner::build_focus_document(&block2);
    assert!(focus_doc.starts_with(r"\begin{document}"));
    assert!(focus_doc.ends_with("\\end{document}\n"));
}

#[tokio::test]
async fn test_end_to_end_fasttex_compilation() {
    let tmp = tempdir().expect("failed to create temp dir");
    let project_dir = tmp.path().to_path_buf();
    let shadow_dir = project_dir.join(".fasttex").join("shadow");

    let doc_content = r#"\documentclass{article}
\usepackage{amsmath}
\begin{document}
Hello FastTeX Integration Test!
\begin{equation}
a^2 + b^2 = c^2
\end{equation}
\end{document}
"#;

    let doc_file = project_dir.join("test_doc.tex");
    std::fs::write(&doc_file, doc_content).expect("failed to write test file");

    let runner = TeXLiveRunner::new(&project_dir, &shadow_dir);

    // Verify engines detected
    let engines = TeXEngine::detect_available();
    if !engines.contains(&TeXEngine::PdfLatex) {
        eprintln!("Skipping live execution: pdflatex not on PATH in this environment");
        return;
    }

    // 1. Run Full compilation with format dumping
    let options = CompileOptions {
        engine: TeXEngine::PdfLatex,
        mode: CompilationMode::Full,
        synctex: true,
        max_passes: 2,
        export_pdf: true,
    };

    let result = runner
        .compile(&doc_file, &options)
        .await
        .expect("full compile failed");
    assert!(result.pdf_path.is_some());
    assert!(!result.diagnostics.has_errors());
    assert!(result.used_fmt);

    // 2. Verify shadow directory isolation
    assert!(
        shadow_dir.join("test_doc.pdf").is_file() || project_dir.join("test_doc.pdf").is_file()
    );
    // Ensure root directory has no .aux or .log files
    assert!(!project_dir.join("test_doc.aux").exists());
    assert!(!project_dir.join("test_doc.log").exists());

    // 3. Run Focus Mode on line 6 (equation block)
    let focus_options = CompileOptions {
        engine: TeXEngine::PdfLatex,
        mode: CompilationMode::Focus { cursor_line: 6 },
        synctex: false,
        max_passes: 1,
        export_pdf: false,
    };

    let focus_res = runner
        .compile(&doc_file, &focus_options)
        .await
        .expect("focus compile failed");
    assert!(focus_res.pdf_path.is_some());
    assert!(focus_res.used_fmt);
    assert_eq!(
        focus_res.active_block.as_ref().unwrap().kind,
        BlockKind::Environment
    );
}

/// TeX prints absolute `c:/...` paths on Windows; errors there must not be reported as success.
#[tokio::test]
async fn test_errors_are_reported_for_long_paths_with_spaces() {
    let tmp = tempdir().expect("failed to create temp dir");
    let project_dir = tmp.path().join("Thư mục có dấu cách và tên dài để vượt quá 79 ký tự của log");
    std::fs::create_dir_all(&project_dir).unwrap();
    let shadow_dir = project_dir.join(".fasttex").join("shadow");
    let doc_file = project_dir.join("bài kiểm tra.tex");
    std::fs::write(&doc_file, "\\documentclass{article}\n\\begin{document}\nA\n\\undefinedcommand\n\\end{document}\n").unwrap();

    if !TeXEngine::detect_available().contains(&TeXEngine::PdfLatex) {
        eprintln!("Skipping live execution: pdflatex not on PATH in this environment");
        return;
    }

    let runner = TeXLiveRunner::new(&project_dir, &shadow_dir);
    let options = CompileOptions { engine: TeXEngine::PdfLatex, mode: CompilationMode::Standard, synctex: false, max_passes: 1, export_pdf: false };
    let result = runner.compile(&doc_file, &options).await.expect("compile failed to run");

    assert!(result.diagnostics.has_errors(), "error not detected: {:?}", result.diagnostics.diagnostics);
    let err = result.diagnostics.errors().next().unwrap();
    assert_eq!(err.line, Some(4));
    assert!(err.file.as_ref().unwrap().to_string_lossy().ends_with("bài kiểm tra.tex"), "{:?}", err.file);
}

#[tokio::test]
async fn test_multi_file_full_document_compilation() {
    let tmp = tempdir().expect("failed to create temp dir");
    let project_dir = tmp.path().to_path_buf();
    let shadow_dir = project_dir.join(".fasttex").join("shadow");

    let doc_content = r#"\documentclass{report}
\usepackage[utf8]{inputenc}
\usepackage[utf8]{vietnam}
\usepackage{amsmath}
\title{Multi-file Test}
\author{Architect}
\begin{document}
\maketitle
\tableofcontents
\include{sub1}
\include{sub2}
\end{document}
"#;
    let sub1_content = r#"\chapter{Chương 1 Tổng Quan}
Nội dung chương 1 với tiếng Việt: thử nghiệm kiểm tra toàn bộ document.
\begin{equation}
E = mc^2
\end{equation}
"#;
    let sub2_content = r#"\chapter{Chương 2 Đồ Họa}
Nội dung chương 2 với tiếng Việt hoàn chỉnh.
"#;

    std::fs::write(project_dir.join("document.tex"), doc_content).unwrap();
    std::fs::write(project_dir.join("sub1.tex"), sub1_content).unwrap();
    std::fs::write(project_dir.join("sub2.tex"), sub2_content).unwrap();

    let runner = TeXLiveRunner::new(&project_dir, &shadow_dir);
    let engines = TeXEngine::detect_available();
    if !engines.contains(&TeXEngine::PdfLatex) {
        return;
    }

    let options = CompileOptions {
        engine: TeXEngine::PdfLatex,
        mode: CompilationMode::Full,
        synctex: true,
        max_passes: 3,
        export_pdf: true,
    };

    let result = runner
        .compile(&project_dir.join("document.tex"), &options)
        .await
        .expect("multi-file full compile failed");

    assert!(result.pdf_path.is_some());
    assert!(!result.diagnostics.has_errors());
    let page_count = result.diagnostics.page_count.unwrap_or(0);
    assert!(page_count >= 3, "Expected at least 3 pages, got {}", page_count);
}

/// Windows short paths (`INTELP~1`) put a `~` in the input path, which TeX reads as an active character.
#[tokio::test]
async fn test_compile_in_a_folder_with_a_tilde() {
    let tmp = tempdir().expect("failed to create temp dir");
    let project_dir = tmp.path().join("THUMUC~1 có dấu cách");
    std::fs::create_dir_all(&project_dir).unwrap();
    let shadow_dir = project_dir.join(".fasttex").join("shadow");
    let doc_file = project_dir.join("bai~1.tex");
    std::fs::write(&doc_file, "\\documentclass{article}\n\\begin{document}\nA\n\\end{document}\n").unwrap();

    let engines = TeXEngine::detect_available();
    let runner = TeXLiveRunner::new(&project_dir, &shadow_dir);
    // latexmk itself rejects a folder really named with a `~`; its short-name case is tested below.
    for engine in [TeXEngine::PdfLatex, TeXEngine::XeLatex, TeXEngine::LuaLatex] {
        if !engines.contains(&engine) {
            continue;
        }
        for mode in [CompilationMode::Standard, CompilationMode::Full] {
            let _ = std::fs::remove_dir_all(&shadow_dir);
            let options = CompileOptions { engine, mode, synctex: true, max_passes: 2, export_pdf: false };
            let result = runner.compile(&doc_file, &options).await.expect("compile failed to run");
            assert!(!result.diagnostics.has_errors(), "{engine} {mode:?}: {:?}", result.diagnostics.diagnostics);
            assert!(result.pdf_path.is_some(), "{engine} {mode:?}: no PDF");
        }
    }
}

/// latexmk rejects `~`, so a short 8.3 folder name must reach it spelled out.
#[cfg(windows)]
#[tokio::test]
async fn test_latexmk_in_a_short_named_folder() {
    let tmp = tempdir().expect("failed to create temp dir");
    let long = tmp.path().join("a folder with a long name");
    std::fs::create_dir_all(&long).unwrap();
    std::fs::write(long.join("a.tex"), "\\documentclass{article}\n\\begin{document}\nA\n\\end{document}\n").unwrap();
    // 8.3 names can be switched off per volume; then there is nothing to test.
    let out = std::process::Command::new("cmd")
        .args(["/c", "for %I in (.) do @echo %~sI"])
        .current_dir(&long)
        .output()
        .expect("cmd failed");
    let short = std::path::PathBuf::from(String::from_utf8_lossy(&out.stdout).trim());
    if !short.to_string_lossy().contains('~') || !TeXEngine::detect_available().contains(&TeXEngine::Latexmk) {
        return;
    }

    let runner = TeXLiveRunner::new(&short, short.join(".fasttex").join("shadow"));
    let options = CompileOptions { engine: TeXEngine::Latexmk, mode: CompilationMode::Standard, synctex: true, max_passes: 1, export_pdf: false };
    let result = runner.compile(&short.join("a.tex"), &options).await.expect("compile failed to run");
    assert!(result.pdf_path.is_some(), "{:?}", result.diagnostics.diagnostics);
}
