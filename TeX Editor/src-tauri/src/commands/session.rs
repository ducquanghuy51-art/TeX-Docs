use super::{activate, current_info, lock_session, AppState, SessionWithReport, SimpleResponse};
use crate::session::{self, RecentEntry, Session, SessionInfo, TransferReport};
use crate::workspace::get_template_files;
use std::collections::HashMap;
use std::path::{Path, PathBuf};
use tauri::State;

#[tauri::command]
pub async fn session_current(state: State<'_, AppState>) -> Result<SessionInfo, String> {
    current_info(&state)
}

#[tauri::command]
pub async fn recent_sessions() -> Result<Vec<RecentEntry>, String> {
    Ok(session::load_recent())
}

#[tauri::command]
pub async fn open_external_file(state: State<'_, AppState>, path: String) -> Result<SessionInfo, String> {
    activate(&state, Session::open_external_file(Path::new(&path))?)
}

#[tauri::command]
pub async fn open_external_folder(state: State<'_, AppState>, path: String) -> Result<SessionInfo, String> {
    activate(&state, Session::open_external_folder(Path::new(&path), || get_template_files("article", "Dự án mới").0)?)
}

#[tauri::command]
pub async fn create_project(
    state: State<'_, AppState>,
    path: String,
    name: String,
    engine: Option<String>,
    files: Option<HashMap<String, String>>,
    root_file: Option<String>,
) -> Result<SessionInfo, String> {
    let (files, root) = match files.filter(|f| !f.is_empty()) {
        Some(f) => {
            let root = root_file.filter(|r| f.contains_key(r)).or_else(|| f.keys().find(|k| k.ends_with(".tex")).cloned());
            (f, root.unwrap_or_else(|| "main.tex".to_string()))
        }
        None => get_template_files("article", &name),
    };
    let engine = engine.unwrap_or_else(|| "pdflatex".to_string());
    activate(&state, Session::create_project(Path::new(&path), &name, &engine, &files, &root)?)
}

#[tauri::command]
pub async fn open_project_file(state: State<'_, AppState>, path: String) -> Result<SessionInfo, String> {
    activate(&state, Session::open_project(Path::new(&path))?)
}

#[tauri::command]
pub async fn open_recent(state: State<'_, AppState>, kind: String, path: String) -> Result<SessionInfo, String> {
    let p = Path::new(&path);
    let session = if kind == "project" { Session::open_project(p)? } else { Session::open_external_file(p)? };
    activate(&state, session)
}

#[tauri::command]
pub async fn import_to_project(
    state: State<'_, AppState>,
    source: String,
    dest: String,
    name: String,
    engine: Option<String>,
) -> Result<SessionWithReport, String> {
    let engine = engine.unwrap_or_else(|| "pdflatex".to_string());
    let report = session::import_into_project(Path::new(&source), Path::new(&dest), &name, &engine)?;
    let info = activate(&state, Session::open_project(Path::new(&dest))?)?;
    Ok(SessionWithReport { session: info, report })
}

#[tauri::command]
pub async fn export_project(state: State<'_, AppState>, dest_dir: String, overwrite: bool) -> Result<TransferReport, String> {
    match &*lock_session(&state)? {
        Session::Project(p) => session::export_project(&p.db, Path::new(&dest_dir), overwrite),
        Session::External(_) => Err("Chỉ xuất được khi đang mở một dự án (.ftproj)".to_string()),
    }
}

#[tauri::command]
pub async fn add_files(
    state: State<'_, AppState>,
    paths: Vec<String>,
    target_dir: Option<String>,
) -> Result<SessionWithReport, String> {
    let mut session = lock_session(&state)?;
    let paths: Vec<PathBuf> = paths.into_iter().map(PathBuf::from).collect();
    let report = session.add_files(&paths, target_dir.as_deref())?;
    Ok(SessionWithReport { session: session.info()?, report })
}

#[tauri::command]
pub async fn rename_file(state: State<'_, AppState>, from: String, to: String) -> Result<SessionInfo, String> {
    let mut session = lock_session(&state)?;
    session.rename_file(&from, &to)?;
    session.info()
}

#[tauri::command]
pub async fn remove_file(state: State<'_, AppState>, rel_path: String) -> Result<SessionInfo, String> {
    let mut session = lock_session(&state)?;
    session.remove_file(&rel_path)?;
    session.info()
}

#[tauri::command]
pub async fn set_root_file(state: State<'_, AppState>, rel_path: String) -> Result<SessionInfo, String> {
    let mut session = lock_session(&state)?;
    session.set_root_file(&rel_path)?;
    session.info()
}

#[tauri::command]
pub async fn save_file(state: State<'_, AppState>, rel_path: String, content: String) -> Result<SimpleResponse, String> {
    lock_session(&state)?.save_files(&HashMap::from([(rel_path.clone(), content)]))?;
    Ok(SimpleResponse { success: true, message: format!("Đã lưu {}", rel_path) })
}

#[tauri::command]
pub async fn save_all_files(state: State<'_, AppState>, files: HashMap<String, String>) -> Result<SimpleResponse, String> {
    lock_session(&state)?.save_files(&files)?;
    Ok(SimpleResponse { success: true, message: format!("Đã lưu {} tệp", files.len()) })
}
