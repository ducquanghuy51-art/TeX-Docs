pub mod compile;
pub mod dialogs;
pub mod packages;
pub mod session;

use crate::session::{push_recent, Session, SessionInfo, TransferReport};
use crate::workspace::{get_default_workspace_dir, get_template_files};
use fasttex_synctex::SyncIndex;
use serde::Serialize;
use std::sync::Mutex;

pub struct AppState {
    pub session: Mutex<Session>,
    pub last_synctex: Mutex<Option<SyncIndex>>,
    /// TeX runs share aux/PDF files in one shadow folder; overlapping runs corrupt the PDF.
    pub compile_lock: tokio::sync::Mutex<()>,
}

#[derive(Serialize)]
#[serde(rename_all = "camelCase")]
pub struct SimpleResponse {
    pub success: bool,
    pub message: String,
}

#[derive(Serialize)]
#[serde(rename_all = "camelCase")]
pub struct SessionWithReport {
    pub session: SessionInfo,
    pub report: TransferReport,
}


pub(crate) fn default_session() -> Result<Session, String> {
    Session::open_external_folder(&get_default_workspace_dir("default"), || {
        get_template_files("article", "Dự án mới").0
    })
}

pub(crate) fn lock_session<'a>(state: &'a AppState) -> Result<std::sync::MutexGuard<'a, Session>, String> {
    state
        .session
        .lock()
        .map_err(|_| "Trạng thái phiên làm việc bị lỗi khoá (poisoned mutex)".to_string())
}

pub(crate) fn lock_synctex<'a>(
    state: &'a AppState,
) -> Result<std::sync::MutexGuard<'a, Option<SyncIndex>>, String> {
    state
        .last_synctex
        .lock()
        .map_err(|_| "Trạng thái SyncTeX bị lỗi khoá (poisoned mutex)".to_string())
}

/// Replaces the active session and records it in the recent list.
pub(crate) fn activate(state: &AppState, session: Session) -> Result<SessionInfo, String> {
    let info = session.info()?;
    push_recent(session.recent_entry());
    *lock_session(state)? = session;
    *lock_synctex(state)? = None;
    Ok(info)
}

pub(crate) fn current_info(state: &AppState) -> Result<SessionInfo, String> {
    lock_session(state)?.info()
}

// =========================================================================
// HỘP THOẠI CHỌN TỆP
// =========================================================================

