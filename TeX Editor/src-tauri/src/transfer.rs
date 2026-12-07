use crate::project_db::{ProjectDb, PROJECT_EXT};
use crate::session::{err, fasttex_home, rel_key};
use crate::tex_deps::{collect_dependencies, scan_folder_for_import, scan_folder_sources};
use serde::Serialize;
use std::fs;
use std::path::{Path, PathBuf};

#[derive(Serialize, Clone, Debug, Default)]
#[serde(rename_all = "camelCase")]
pub struct TransferReport {
    pub count: usize,
    pub skipped: Vec<String>,
    pub path: String,
}

pub fn import_into_project(source: &Path, dest: &Path, name: &str, engine: &str) -> Result<TransferReport, String> {
    let (base, candidates, root) = if source.is_file() {
        let base = source.parent().ok_or("Tệp không có thư mục cha")?.to_path_buf();
        let mut list = vec![source.to_path_buf()];
        list.extend(collect_dependencies(source, true));
        (base, list, rel_key(source.parent().unwrap(), source))
    } else if source.is_dir() {
        let (_, root) = scan_folder_sources(source);
        let root = root.ok_or("Thư mục không có tệp .tex nào chứa \\documentclass")?;
        (source.to_path_buf(), scan_folder_for_import(source), root)
    } else {
        return Err(format!("Không tìm thấy: {}", source.display()));
    };

    let mut report = TransferReport { path: dest.to_string_lossy().to_string(), ..Default::default() };
    ProjectDb::create_with(dest, name, engine, &root, |db| {
        for file in candidates {
            match file.strip_prefix(&base) {
                Ok(rel) => {
                    db.put_from_disk(&rel.to_string_lossy(), &file)?;
                    report.count += 1;
                }
                // Outside the root folder: a self-contained project cannot reference it.
                Err(_) => report.skipped.push(file.to_string_lossy().to_string()),
            }
        }
        Ok(())
    })?;
    Ok(report)
}

pub fn export_project(db: &ProjectDb, dest_dir: &Path, overwrite: bool) -> Result<TransferReport, String> {
    fs::create_dir_all(dest_dir).map_err(err)?;
    let count = db.materialize(dest_dir, overwrite)?;
    Ok(TransferReport { count, skipped: Vec::new(), path: dest_dir.join(db.root_file()).to_string_lossy().to_string() })
}

pub fn default_project_path(name: &str) -> PathBuf {
    let safe: String = name
        .chars()
        .map(|c| if c.is_alphanumeric() || c == '-' || c == '_' { c } else { '_' })
        .collect();
    let safe = safe.trim_matches('_');
    let safe = if safe.is_empty() { "du_an" } else { safe };
    fasttex_home().join("projects").join(format!("{}.{}", safe, PROJECT_EXT))
}

/// `default_project_path` with a `_2`, `_3`, … suffix when that file already exists.
pub fn unique_project_path(name: &str) -> PathBuf {
    let base = default_project_path(name);
    if !base.exists() {
        return base;
    }
    let stem = base.file_stem().unwrap_or_default().to_string_lossy().to_string();
    (2..)
        .map(|i| base.with_file_name(format!("{}_{}.{}", stem, i, PROJECT_EXT)))
        .find(|p| !p.exists())
        .unwrap()
}

// ---------------------------------------------------------------------------
// Recent sessions (a small JSON file, not a database)
// ---------------------------------------------------------------------------
