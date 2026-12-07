use super::{lock_session, AppState, SimpleResponse};
use crate::session::{self, Session};
use fasttex_daemon::{CompilationMode, CompileOptions, TeXEngine, TeXLiveRunner};
use fasttex_diagnostics::LatexDiagnostic;
use fasttex_synctex::{SourceLocation, SyncPoint};
use serde::{Deserialize, Serialize};
use std::collections::HashMap;
use std::fs;
use std::path::{Path, PathBuf};
use std::str::FromStr;
use tauri::State;

#[derive(Serialize, Deserialize)]
#[serde(rename_all = "camelCase")]
pub struct IpcCompileResult {
    success: bool,
    pdf_path: Option<String>,
    pdf_base64: Option<String>,
    duration_ms: u64,
    passes: usize,
    used_fmt: bool,
    diagnostics: Vec<LatexDiagnostic>,
    needs_rerun: bool,
    page_count: Option<usize>,
}

#[derive(Serialize)]
#[serde(rename_all = "camelCase")]
pub struct ExportResponse {
    success: bool,
    export_path: String,
}

/// Error prefix for a compile whose session was replaced before it ran; the UI drops it silently.
const STALE_COMPILE: &str = "STALE: phiên làm việc đã đổi trước khi biên dịch xong";

/// TeX reports absolute paths (`c:/.../shadow/main.tex`); the editor keys files relative to the project.
fn project_relative(file: &Path, roots: &[&Path]) -> PathBuf {
    let f = file.to_string_lossy().replace('\\', "/");
    for root in roots {
        let r = root.to_string_lossy().replace('\\', "/");
        let r = r.trim_end_matches('/');
        let rest = f.get(r.len()..).and_then(|rest| rest.strip_prefix('/'));
        if let (Some(head), Some(rest)) = (f.get(..r.len()), rest) {
            if head.eq_ignore_ascii_case(r) {
                return PathBuf::from(rest);
            }
        }
    }
    PathBuf::from(f.trim_start_matches("./"))
}

/// `active_file` names the root document to compile; `source` is only used as the synthetic
/// document of focus mode and is never written over a user file. `session_dir` is the
/// `workDir` of the session the request was made for.
#[tauri::command]
#[allow(clippy::too_many_arguments)]
pub async fn compile_document(
    state: State<'_, AppState>,
    source: String,
    engine: String,
    scope: String,
    cursor_line: usize,
    files: Option<HashMap<String, String>>,
    active_file: Option<String>,
    session_dir: Option<String>,
) -> Result<IpcCompileResult, String> {
    let te = TeXEngine::from_str(&engine).map_err(|e| e.to_string())?;

    // Save before waiting for the compile lock: a queued request must not write its snapshot
    // over edits, renames or another project made while an earlier TeX run was going.
    let (work_dir, root_file) = {
        let mut session = lock_session(&state)?;
        if session_dir.as_deref().is_some_and(|d| Path::new(d) != session.work_dir()) {
            return Err(STALE_COMPILE.into());
        }
        if let Some(f) = &files {
            session.save_files(f)?;
        }
        (session.work_dir(), active_file.unwrap_or_else(|| session.root_file()))
    };
    let still_current = || state.session.lock().map(|s| s.work_dir() == work_dir).unwrap_or(false);

    let _compiling = state.compile_lock.lock().await;
    if !still_current() {
        return Err(STALE_COMPILE.into());
    }
    let shadow_dir = session::shadow_of(&work_dir);
    fs::create_dir_all(&shadow_dir).map_err(|e| e.to_string())?;

    let (doc_path, mode) = if scope == "focus" {
        let focus_src = shadow_dir.join("__fasttex_focus_source.tex");
        fs::write(&focus_src, &source).map_err(|e| e.to_string())?;
        (focus_src, CompilationMode::Focus { cursor_line })
    } else {
        let root = work_dir.join(&root_file);
        if !root.is_file() {
            return Err(format!("Không tìm thấy tệp gốc {}", root.display()));
        }
        (root, CompilationMode::Full)
    };

    let options = CompileOptions { engine: te, mode, synctex: true, max_passes: 3, export_pdf: true };
    let runner = TeXLiveRunner::new(&work_dir, &shadow_dir);
    let mut result = runner.compile(&doc_path, &options).await.map_err(|e| e.to_string())?;
    if !still_current() {
        return Err(STALE_COMPILE.into());
    }
    for d in &mut result.diagnostics.diagnostics {
        if let Some(file) = &d.file {
            d.file = Some(project_relative(file, &[&shadow_dir, &work_dir]));
        }
    }

    if let Some(index) = result.synctex_index.clone() {
        if let Ok(mut lock) = state.last_synctex.lock() {
            *lock = Some(index);
        }
    }

    let pdf_base64 = result.pdf_path.as_ref().and_then(|p| fs::read(p).ok()).map(|bytes| {
        use base64::Engine;
        base64::engine::general_purpose::STANDARD.encode(&bytes)
    });
    let is_success = !result.diagnostics.has_errors() && result.pdf_path.is_some();

    Ok(IpcCompileResult {
        success: is_success,
        pdf_path: result.pdf_path.map(|p| p.to_string_lossy().to_string()),
        pdf_base64,
        duration_ms: result.duration_ms,
        passes: result.passes_run,
        used_fmt: result.used_fmt,
        diagnostics: result.diagnostics.diagnostics,
        needs_rerun: result.diagnostics.needs_rerun,
        page_count: result.diagnostics.page_count,
    })
}

#[tauri::command]
pub async fn synctex_forward(
    state: State<'_, AppState>,
    file: String,
    line: usize,
    col: Option<usize>,
) -> Result<Option<SyncPoint>, String> {
    let lock = state.last_synctex.lock().map_err(|_| "Failed to lock synctex mutex".to_string())?;
    if let Some(index) = &*lock {
        Ok(index.forward_search(Path::new(&file), line, col))
    } else {
        Ok(None)
    }
}

#[tauri::command]
pub async fn synctex_inverse(
    state: State<'_, AppState>,
    page: u32,
    x: f64,
    y: f64,
) -> Result<Option<SourceLocation>, String> {
    let lock = state.last_synctex.lock().map_err(|_| "Failed to lock synctex mutex".to_string())?;
    if let Some(index) = &*lock {
        Ok(index.inverse_search(page, x, y))
    } else {
        Ok(None)
    }
}

#[tauri::command]
pub async fn purge_cache(state: State<'_, AppState>) -> Result<SimpleResponse, String> {
    let shadow = session::shadow_of(&lock_session(&state)?.work_dir());
    if shadow.exists() {
        let _ = fs::remove_dir_all(&shadow);
    }
    fs::create_dir_all(&shadow).map_err(|e| e.to_string())?;
    Ok(SimpleResponse { success: true, message: "Đã làm sạch bộ nhớ cache thành công".to_string() })
}

/// External: the PDF already sits next to the root file. Project: copy it next to the `.ftproj`.
#[tauri::command]
pub async fn export_pdf(state: State<'_, AppState>) -> Result<ExportResponse, String> {
    let session = lock_session(&state)?;
    let work_dir = session.work_dir();
    let built = work_dir.join(Path::new(&session.root_file()).with_extension("pdf"));
    let dest = match &*session {
        Session::External(_) => built.clone(),
        Session::Project(p) => p.db.path().with_extension("pdf"),
    };
    if !built.is_file() {
        return Err("Chưa có PDF — hãy biên dịch trước".to_string());
    }
    if dest != built {
        fs::copy(&built, &dest).map_err(|e| e.to_string())?;
    }
    Ok(ExportResponse { success: true, export_path: dest.to_string_lossy().to_string() })
}


#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn diagnostic_paths_become_project_relative() {
        let work = Path::new(r"C:\Users\me\.fasttex\builds\ab12");
        let shadow = work.join(".fasttex").join("shadow");
        let roots = [shadow.as_path(), work];
        let rel = |s: &str| project_relative(Path::new(s), &roots);
        assert_eq!(rel("c:/Users/me/.fasttex/builds/ab12/.fasttex/shadow/main.tex"), PathBuf::from("main.tex"));
        assert_eq!(rel("c:/users/me/.fasttex/builds/ab12/chapters/bài 1.tex"), PathBuf::from("chapters/bài 1.tex"));
        assert_eq!(rel("./chapters/x.tex"), PathBuf::from("chapters/x.tex"));
        assert_eq!(rel("c:/Users/me/.fasttex/builds/ab123/x.tex"), PathBuf::from("c:/Users/me/.fasttex/builds/ab123/x.tex"));
    }
}
