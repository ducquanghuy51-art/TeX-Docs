use super::SimpleResponse;
use serde::{Deserialize, Serialize};
use std::fs;
use std::path::{Path, PathBuf};

#[derive(Serialize, Deserialize, Clone)]
#[serde(rename_all = "camelCase")]
pub struct BuiltinPackageInfo {
    pub name: String,
    pub file_name: String,
    pub path: String,
    pub is_builtin: bool,
    pub description: String,
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub group: Option<String>,
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub package_name: Option<String>,
}

#[derive(Deserialize)]
#[serde(rename_all = "camelCase")]
struct SyncedManifest {
    #[serde(default)]
    packages: Vec<SyncedManifestPackage>,
}

#[derive(Deserialize)]
#[serde(rename_all = "camelCase")]
struct SyncedManifestPackage {
    name: String,
    group: String,
    #[serde(default)]
    files: Vec<String>,
}

fn load_manifest_groups(global_dir: &Path) -> std::collections::HashMap<String, (String, String)> {
    let mut map = std::collections::HashMap::new();
    let manifest_path = global_dir.join("manifest.json");
    let Ok(raw) = fs::read_to_string(&manifest_path) else {
        return map;
    };
    let Ok(manifest) = serde_json::from_str::<SyncedManifest>(&raw) else {
        return map;
    };
    for pkg in manifest.packages {
        for file in pkg.files {
            map.insert(file, (pkg.group.clone(), pkg.name.clone()));
        }
    }
    map
}

#[tauri::command]
pub async fn list_builtin_packages() -> Result<Vec<BuiltinPackageInfo>, String> {
    fasttex_daemon::ensure_builtin_packages().map_err(|e| e.to_string())?;

    let mut result = Vec::new();
    let global_dir = fasttex_daemon::global_packages_dir();
    let local_dir = fasttex_daemon::local_packages_dir();
    let manifest_groups = load_manifest_groups(&global_dir);

    let mut seen = std::collections::HashSet::new();

    for dir in &[&global_dir, &local_dir] {
        if let Ok(entries) = fs::read_dir(dir) {
            for entry in entries.flatten() {
                let p = entry.path();
                if p.extension().map(|e| e == "sty").unwrap_or(false) {
                    let file_name = p.file_name().unwrap_or_default().to_string_lossy().to_string();
                    let name = p.file_stem().unwrap_or_default().to_string_lossy().to_string();
                    if seen.insert(name.clone()) {
                        let is_builtin = local_dir.join(&file_name).is_file();
                        let desc = fs::read_to_string(&p)
                            .ok()
                            .and_then(|text| provides_description(&text))
                            .unwrap_or_else(|| "Gói .sty".to_string());
                        let (group, package_name) = manifest_groups
                            .get(&file_name)
                            .map(|(g, pn)| (Some(g.clone()), Some(pn.clone())))
                            .unwrap_or((None, None));
                        result.push(BuiltinPackageInfo {
                            name,
                            file_name,
                            path: p.to_string_lossy().to_string(),
                            is_builtin,
                            description: desc,
                            group,
                            package_name,
                        });
                    }
                }
            }
        }
    }

    Ok(result)
}

#[tauri::command]
pub async fn read_package_content(file_name: String) -> Result<String, String> {
    let _ = fasttex_daemon::ensure_builtin_packages();
    let direct = PathBuf::from(&file_name);
    let target = if direct.is_absolute() && direct.is_file() {
        direct
    } else {
        // Same lookup order as TEXINPUTS: ~/.fasttex/packages, then ./builtin_packages
        [
            fasttex_daemon::global_packages_dir().join(&file_name),
            fasttex_daemon::local_packages_dir().join(&file_name),
        ]
        .into_iter()
        .find(|p| p.is_file())
        .ok_or_else(|| format!("Không tìm thấy gói {} trong kho gói", file_name))?
    };
    fs::read_to_string(&target).map_err(|e| format!("Không thể đọc file {}: {}", target.display(), e))
}

/// Text after the date and version in `\ProvidesPackage{name}[2026/10/26 v1.2 Description]`.
fn provides_description(sty: &str) -> Option<String> {
    let start = sty.find("\\ProvidesPackage{")?;
    let rest = &sty[start..];
    let open = rest.find("}[")? + 2;
    let close = rest[open..].find(']')? + open;
    let mut words: Vec<&str> = rest[open..close].split_whitespace().collect();
    if words.first().is_some_and(|w| w.contains('/')) {
        words.remove(0);
    }
    if words.first().is_some_and(|w| w.starts_with('v')) {
        words.remove(0);
    }
    (!words.is_empty()).then(|| words.join(" "))
}

/// `foo.sty` / `foo` -> `foo` when it is a safe TeX package name.
fn package_stem(file_name: &str) -> Result<String, String> {
    let stem = file_name.trim().trim_end_matches(".sty");
    let valid = stem.chars().next().is_some_and(|c| c.is_ascii_alphabetic())
        && stem.chars().all(|c| c.is_ascii_alphanumeric() || c == '_' || c == '-');
    if valid {
        Ok(stem.to_string())
    } else {
        Err("Tên gói chỉ gồm chữ không dấu, số, \"_\" hoặc \"-\", bắt đầu bằng chữ".to_string())
    }
}

fn save_package_in(user_dir: &Path, file_name: &str, content: &str) -> Result<PathBuf, String> {
    let stem = package_stem(file_name)?;
    fs::create_dir_all(user_dir).map_err(|e| e.to_string())?;
    let target = user_dir.join(format!("{}.sty", stem));
    fs::write(&target, content).map_err(|e| format!("Lỗi khi lưu {}.sty: {}", stem, e))?;
    Ok(target)
}

fn delete_package_in(user_dir: &Path, bundled_dir: &Path, file_name: &str) -> Result<String, String> {
    let name = format!("{}.sty", package_stem(file_name)?);
    if bundled_dir.join(&name).is_file() {
        return Err(format!("{} đi kèm ứng dụng nên không xoá được", name));
    }
    let target = user_dir.join(&name);
    if !target.is_file() {
        return Err(format!("Không tìm thấy {}", target.display()));
    }
    fs::remove_file(&target).map_err(|e| format!("Lỗi khi xoá {}: {}", name, e))?;
    Ok(name)
}

/// Writes into ~/.fasttex/packages: TEXINPUTS searches it before the bundled packages, so the edit takes effect.
#[tauri::command]
pub async fn save_builtin_package(file_name: String, content: String) -> Result<SimpleResponse, String> {
    let target = save_package_in(&fasttex_daemon::global_packages_dir(), &file_name, &content)?;
    Ok(SimpleResponse { success: true, message: format!("Đã lưu {}", target.display()) })
}

/// Removes a user package from ~/.fasttex/packages; packages bundled with the app are kept.
#[tauri::command]
pub async fn delete_builtin_package(file_name: String) -> Result<SimpleResponse, String> {
    let name = delete_package_in(
        &fasttex_daemon::global_packages_dir(),
        &fasttex_daemon::local_packages_dir(),
        &file_name,
    )?;
    Ok(SimpleResponse { success: true, message: format!("Đã xoá {}", name) })
}

#[tauri::command]
pub async fn open_packages_directory() -> Result<SimpleResponse, String> {
    let dir = fasttex_daemon::global_packages_dir();
    let _ = fs::create_dir_all(&dir);

    #[cfg(windows)]
    {
        let _ = std::process::Command::new("explorer")
            .arg(&dir)
            .spawn();
    }

    #[cfg(not(windows))]
    {
        let _ = std::process::Command::new("xdg-open")
            .arg(&dir)
            .spawn();
    }

    Ok(SimpleResponse {
        success: true,
        message: dir.to_string_lossy().to_string(),
    })
}


#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn provides_description_skips_date_and_version() {
        let sty = "\\ProvidesPackage{fastcolors}[2026/10/26 v1.2 Modern Color System]\n";
        assert_eq!(provides_description(sty).as_deref(), Some("Modern Color System"));
        assert_eq!(provides_description("\\ProvidesPackage{x}[2026/01/01]"), None);
        assert_eq!(provides_description("% no header"), None);
    }

    #[test]
    fn package_stem_rejects_unsafe_names() {
        assert_eq!(package_stem("my-pkg_2.sty").unwrap(), "my-pkg_2");
        assert!(package_stem("../evil").is_err());
        assert!(package_stem("2abc").is_err());
        assert!(package_stem("gói").is_err());
    }

    #[test]
    fn user_packages_are_saved_and_deleted_but_bundled_ones_are_kept() {
        let root = std::env::temp_dir().join(format!("fasttex-pkg-test-{}", std::process::id()));
        let (user, bundled) = (root.join("user"), root.join("bundled"));
        fs::create_dir_all(&bundled).unwrap();
        fs::write(bundled.join("fastcolors.sty"), "% bundled").unwrap();

        let saved = save_package_in(&user, "mypkg.sty", "% mine").unwrap();
        assert_eq!(saved, user.join("mypkg.sty"));
        assert_eq!(fs::read_to_string(&saved).unwrap(), "% mine");

        save_package_in(&user, "fastcolors", "% edited").unwrap();
        assert!(delete_package_in(&user, &bundled, "fastcolors.sty").is_err());
        assert!(user.join("fastcolors.sty").is_file());

        assert_eq!(delete_package_in(&user, &bundled, "mypkg").unwrap(), "mypkg.sty");
        assert!(!saved.exists());
        assert!(delete_package_in(&user, &bundled, "mypkg").is_err());
        let _ = fs::remove_dir_all(&root);
    }

    #[test]
    fn manifest_groups_maps_synced_files() {
        let root = std::env::temp_dir().join(format!("fasttex-manifest-test-{}", std::process::id()));
        fs::create_dir_all(&root).unwrap();
        let manifest = r#"{
            "packages": [
                { "name": "FuncCompute", "group": "tex-compute", "files": ["fastcalc.sty"] },
                { "name": "book-05", "group": "tex-style", "files": ["olympiadbook.sty"] }
            ]
        }"#;
        fs::write(root.join("manifest.json"), manifest).unwrap();
        let groups = load_manifest_groups(&root);
        assert_eq!(groups.get("fastcalc.sty"), Some(&("tex-compute".to_string(), "FuncCompute".to_string())));
        assert_eq!(groups.get("olympiadbook.sty"), Some(&("tex-style".to_string(), "book-05".to_string())));
        let _ = fs::remove_dir_all(&root);
    }
}
