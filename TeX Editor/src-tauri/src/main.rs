#![cfg_attr(not(debug_assertions), windows_subsystem = "windows")]

mod commands;
mod project_db;
mod recent;
mod session;
mod transfer;
mod tex_deps;
mod workspace;

use commands::{default_session, AppState};
use session::Session;
use std::path::Path;
use std::sync::Mutex;

fn main() {
    let restored = session::load_recent().into_iter().find_map(|r| {
        let p = Path::new(&r.path);
        if r.kind == "project" {
            Session::open_project(p).ok()
        } else {
            Session::open_external_file(p).ok()
        }
    });
    let initial = match restored {
        Some(s) => s,
        None => default_session().expect("Không khởi tạo được thư mục làm việc mặc định"),
    };

    let app_state = AppState {
        session: Mutex::new(initial),
        last_synctex: Mutex::new(None),
        compile_lock: tokio::sync::Mutex::new(()),
    };

    tauri::Builder::default()
        .manage(app_state)
        .invoke_handler(tauri::generate_handler![
            commands::compile::compile_document,
            commands::compile::synctex_forward,
            commands::compile::synctex_inverse,
            commands::compile::purge_cache,
            commands::compile::export_pdf,
            commands::packages::list_builtin_packages,
            commands::packages::read_package_content,
            commands::packages::save_builtin_package,
            commands::packages::delete_builtin_package,
            commands::packages::open_packages_directory,
            commands::dialogs::choose_project_directory,
            commands::dialogs::choose_tex_file,
            commands::dialogs::choose_files,
            commands::dialogs::choose_project_file,
            commands::dialogs::choose_new_project_path,
            commands::dialogs::suggest_project_path,
            commands::session::session_current,
            commands::session::recent_sessions,
            commands::session::open_external_file,
            commands::session::open_external_folder,
            commands::session::create_project,
            commands::session::open_project_file,
            commands::session::open_recent,
            commands::session::import_to_project,
            commands::session::export_project,
            commands::session::add_files,
            commands::session::rename_file,
            commands::session::remove_file,
            commands::session::set_root_file,
            commands::session::save_file,
            commands::session::save_all_files
        ])
        .run(tauri::generate_context!())
        .expect("error while running TeX Live Turbo Studio");
}
