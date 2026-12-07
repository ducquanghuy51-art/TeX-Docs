use crate::{project_db, session};
use std::fs;

#[tauri::command]
pub async fn choose_project_directory() -> Result<Option<String>, String> {
    let folder = rfd::AsyncFileDialog::new().set_title("Chọn thư mục").pick_folder().await;
    Ok(folder.map(|f| f.path().to_string_lossy().to_string()))
}

#[tauri::command]
pub async fn choose_tex_file() -> Result<Option<String>, String> {
    let file = rfd::AsyncFileDialog::new()
        .set_title("Mở tệp LaTeX")
        .add_filter("LaTeX", &["tex", "ltx"])
        .pick_file()
        .await;
    Ok(file.map(|f| f.path().to_string_lossy().to_string()))
}

#[tauri::command]
pub async fn choose_files() -> Result<Vec<String>, String> {
    let files = rfd::AsyncFileDialog::new().set_title("Chọn tệp cần thêm").pick_files().await;
    Ok(files.unwrap_or_default().iter().map(|f| f.path().to_string_lossy().to_string()).collect())
}

#[tauri::command]
pub async fn choose_project_file() -> Result<Option<String>, String> {
    let file = rfd::AsyncFileDialog::new()
        .set_title("Mở dự án FastTeX")
        .add_filter("Dự án FastTeX", &[project_db::PROJECT_EXT])
        .pick_file()
        .await;
    Ok(file.map(|f| f.path().to_string_lossy().to_string()))
}

/// Free path under ~/.fasttex/projects for a new project (no dialog needed).
#[tauri::command]
pub async fn suggest_project_path(name: String) -> Result<String, String> {
    Ok(session::unique_project_path(&name).to_string_lossy().to_string())
}

#[tauri::command]
pub async fn choose_new_project_path(name: String) -> Result<Option<String>, String> {
    let suggested = session::default_project_path(&name);
    if let Some(parent) = suggested.parent() {
        let _ = fs::create_dir_all(parent);
    }
    let mut dialog = rfd::AsyncFileDialog::new()
        .set_title("Lưu dự án mới")
        .add_filter("Dự án FastTeX", &[project_db::PROJECT_EXT])
        .set_file_name(suggested.file_name().unwrap_or_default().to_string_lossy());
    if let Some(parent) = suggested.parent() {
        dialog = dialog.set_directory(parent);
    }
    let file = dialog.save_file().await;
    Ok(file.map(|f| {
        let p = f.path().to_path_buf();
        if p.extension().is_some_and(|e| e == project_db::PROJECT_EXT) {
            p
        } else {
            p.with_extension(project_db::PROJECT_EXT)
        }
        .to_string_lossy()
        .to_string()
    }))
}

// =========================================================================
// PHIÊN LÀM VIỆC: CHẾ ĐỘ TỆP NGOÀI & CHẾ ĐỘ DỰ ÁN
// =========================================================================

