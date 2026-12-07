use crate::session::fasttex_home;
use serde::{Deserialize, Serialize};
use std::fs;
use std::path::PathBuf;

#[derive(Serialize, Deserialize, Clone, Debug)]
#[serde(rename_all = "camelCase")]
pub struct RecentEntry {
    pub kind: String,
    pub path: String,
    pub name: String,
    pub opened_at: i64,
}

fn recent_path() -> PathBuf {
    fasttex_home().join("recent.json")
}

pub fn load_recent() -> Vec<RecentEntry> {
    fs::read_to_string(recent_path()).ok().and_then(|s| serde_json::from_str(&s).ok()).unwrap_or_default()
}

pub fn push_recent(entry: RecentEntry) {
    let mut list = load_recent();
    list.retain(|e| !e.path.eq_ignore_ascii_case(&entry.path));
    list.insert(0, entry);
    list.truncate(15);
    if let Some(parent) = recent_path().parent() {
        let _ = fs::create_dir_all(parent);
    }
    if let Ok(json) = serde_json::to_string_pretty(&list) {
        let _ = fs::write(recent_path(), json);
    }
}
