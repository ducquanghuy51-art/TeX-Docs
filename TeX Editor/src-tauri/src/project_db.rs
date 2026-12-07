//! Self-contained project storage: one SQLite file (`.ftproj`) per project.
//!
//! Every file of the project lives inside the database (text as TEXT, everything else as BLOB),
//! so a project can be copied, mailed or backed up as a single file.

use rusqlite::{params, Connection, OptionalExtension};
use serde::Serialize;
use std::collections::HashMap;
use std::fs;
use std::path::{Component, Path, PathBuf};
use std::time::{Duration, SystemTime, UNIX_EPOCH};

pub const PROJECT_EXT: &str = "ftproj";
const APP_ID: &str = "fasttex-project";
/// Stored in `PRAGMA user_version`. Files written before it was used have 0 and the v1 layout.
const SCHEMA_VERSION: i64 = 1;

const TEXT_EXTS: &[&str] = &[
    "tex", "ltx", "sty", "cls", "clo", "def", "cfg", "dtx", "ins", "bib", "bst", "bbx", "cbx", "lbx",
    "tikz", "pgf", "txt", "md", "csv", "dat", "lua", "py",
];

#[derive(Debug, Clone, Serialize, PartialEq, Eq)]
#[serde(rename_all = "camelCase")]
pub struct FileEntry {
    pub path: String,
    pub is_binary: bool,
    pub size: u64,
}

pub struct ProjectDb {
    conn: Connection,
    path: PathBuf,
}

fn err<E: std::fmt::Display>(e: E) -> String {
    e.to_string()
}

fn now_millis() -> i64 {
    SystemTime::now().duration_since(UNIX_EPOCH).unwrap_or_default().as_millis() as i64
}

pub fn is_text_path(path: &str) -> bool {
    let ext = Path::new(path).extension().map(|e| e.to_string_lossy().to_lowercase()).unwrap_or_default();
    TEXT_EXTS.contains(&ext.as_str())
}

/// Project paths are relative, `/`-separated and may not escape the project.
pub fn normalize_rel(path: &str) -> Result<String, String> {
    let unified = path.replace('\\', "/");
    let mut parts = Vec::new();
    for comp in Path::new(&unified).components() {
        match comp {
            Component::Normal(p) => parts.push(p.to_string_lossy().to_string()),
            Component::CurDir => {}
            _ => return Err(format!("Đường dẫn không hợp lệ trong dự án: {}", path)),
        }
    }
    if parts.is_empty() {
        return Err("Đường dẫn tệp rỗng".to_string());
    }
    Ok(parts.join("/"))
}

/// Keys read back from a project file: a hand-made or damaged file may hold `../x` or `C:/x`.
fn is_safe_key(path: &str) -> bool {
    normalize_rel(path).is_ok_and(|n| n == path)
}

impl ProjectDb {
    fn configure(conn: &Connection) -> Result<(), String> {
        // Another FastTeX window writing the same project holds the lock only briefly.
        conn.busy_timeout(Duration::from_secs(3)).map_err(err)?;
        // DELETE journal keeps the project a single file (no -wal / -shm sidecars).
        conn.execute_batch(
            r#"
            PRAGMA journal_mode = DELETE;
            PRAGMA synchronous = FULL;
            CREATE TABLE IF NOT EXISTS meta (
                key   TEXT PRIMARY KEY,
                value TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS files (
                path       TEXT PRIMARY KEY,
                is_binary  INTEGER NOT NULL DEFAULT 0,
                text       TEXT,
                data       BLOB,
                updated_at INTEGER NOT NULL
            );
            "#,
        )
        .map_err(err)
    }

    /// Creates a new project file and lets `fill` add its files, all in one transaction.
    /// The project is built in `<path>.tmp` and only appears at `path` once complete, so a
    /// failure (unreadable source file, full disk) leaves nothing behind. Fails if `path` exists.
    pub fn create_with(
        path: &Path,
        name: &str,
        engine: &str,
        root_file: &str,
        fill: impl FnOnce(&mut ProjectDb) -> Result<(), String>,
    ) -> Result<(), String> {
        if path.exists() {
            return Err(format!("Tệp dự án đã tồn tại: {}", path.display()));
        }
        if let Some(parent) = path.parent() {
            fs::create_dir_all(parent).map_err(err)?;
        }
        let mut tmp = path.as_os_str().to_owned();
        tmp.push(".tmp");
        let tmp = PathBuf::from(tmp);
        let _ = fs::remove_file(&tmp);

        let built = (|| {
            let conn = Connection::open(&tmp).map_err(err)?;
            Self::configure(&conn)?;
            let mut db = Self { conn, path: path.to_path_buf() };
            db.conn.execute_batch("BEGIN IMMEDIATE").map_err(err)?;
            db.conn.pragma_update(None, "user_version", SCHEMA_VERSION).map_err(err)?;
            db.set_meta("app", APP_ID)?;
            db.set_meta("schema_version", &SCHEMA_VERSION.to_string())?;
            db.set_meta("name", name)?;
            db.set_meta("engine", engine)?;
            db.set_meta("root_file", &normalize_rel(root_file)?)?;
            db.set_meta("created_at", &now_millis().to_string())?;
            fill(&mut db)?;
            db.conn.execute_batch("COMMIT").map_err(err)
        })();

        let placed = built.and_then(|()| {
            if path.exists() {
                return Err(format!("Tệp dự án đã tồn tại: {}", path.display()));
            }
            fs::rename(&tmp, path).map_err(|e| format!("Không lưu được {}: {}", path.display(), e))
        });
        if placed.is_err() {
            let _ = fs::remove_file(&tmp);
        }
        placed
    }

    /// Opens an existing project file: checks that it is a FastTeX project of a known schema
    /// version and that it can be written, so edits never fail silently later.
    pub fn open(path: &Path) -> Result<Self, String> {
        if !path.is_file() {
            return Err(format!("Không tìm thấy tệp dự án: {}", path.display()));
        }
        let conn = Connection::open(path).map_err(err)?;
        let app: Option<String> = conn
            .query_row("SELECT value FROM meta WHERE key = 'app'", [], |r| r.get(0))
            .optional()
            .map_err(|_| format!("{} không phải tệp dự án FastTeX", path.display()))?;
        if app.as_deref() != Some(APP_ID) {
            return Err(format!("{} không phải tệp dự án FastTeX", path.display()));
        }
        let version: i64 = conn.pragma_query_value(None, "user_version", |r| r.get(0)).map_err(err)?;
        if version > SCHEMA_VERSION {
            return Err(format!(
                "{} được tạo bằng phiên bản FastTeX mới hơn (định dạng {}). Hãy cập nhật ứng dụng để mở.",
                path.display(),
                version
            ));
        }
        Self::configure(&conn)?;
        let not_writable = |reason: String| {
            format!(
                "Không ghi được vào {} ({}). Hãy sao chép tệp ra thư mục khác rồi mở bản sao.",
                path.display(),
                reason
            )
        };
        // SQLite silently falls back to read-only for a read-only file; edits would then fail on save.
        if conn.is_readonly(rusqlite::DatabaseName::Main).map_err(err)? {
            return Err(not_writable("tệp chỉ đọc".into()));
        }
        conn.execute_batch("BEGIN IMMEDIATE; ROLLBACK;").map_err(|e| not_writable(e.to_string()))?;
        if version < SCHEMA_VERSION {
            conn.pragma_update(None, "user_version", SCHEMA_VERSION).map_err(err)?;
        }
        Ok(Self { conn, path: path.to_path_buf() })
    }

    pub fn path(&self) -> &Path {
        &self.path
    }

    pub fn get_meta(&self, key: &str) -> Option<String> {
        self.conn
            .query_row("SELECT value FROM meta WHERE key = ?1", params![key], |r| r.get(0))
            .optional()
            .ok()
            .flatten()
    }

    pub fn set_meta(&self, key: &str, value: &str) -> Result<(), String> {
        self.conn
            .execute(
                "INSERT INTO meta (key, value) VALUES (?1, ?2) ON CONFLICT(key) DO UPDATE SET value = excluded.value",
                params![key, value],
            )
            .map(|_| ())
            .map_err(err)
    }

    pub fn name(&self) -> String {
        self.get_meta("name").unwrap_or_else(|| {
            self.path.file_stem().unwrap_or_default().to_string_lossy().to_string()
        })
    }

    pub fn engine(&self) -> String {
        self.get_meta("engine").unwrap_or_else(|| "pdflatex".to_string())
    }

    pub fn root_file(&self) -> String {
        self.get_meta("root_file").filter(|r| is_safe_key(r)).unwrap_or_else(|| "main.tex".to_string())
    }

    pub fn put_text(&self, path: &str, content: &str) -> Result<(), String> {
        let key = normalize_rel(path)?;
        self.conn
            .execute(
                r#"INSERT INTO files (path, is_binary, text, data, updated_at) VALUES (?1, 0, ?2, NULL, ?3)
                   ON CONFLICT(path) DO UPDATE SET is_binary = 0, text = excluded.text, data = NULL,
                       updated_at = excluded.updated_at
                   WHERE files.is_binary = 1 OR files.text IS NOT excluded.text"#,
                params![key, content, now_millis()],
            )
            .map(|_| ())
            .map_err(err)
    }

    pub fn put_binary(&self, path: &str, bytes: &[u8]) -> Result<(), String> {
        let key = normalize_rel(path)?;
        self.conn
            .execute(
                r#"INSERT INTO files (path, is_binary, text, data, updated_at) VALUES (?1, 1, NULL, ?2, ?3)
                   ON CONFLICT(path) DO UPDATE SET is_binary = 1, text = NULL, data = excluded.data,
                       updated_at = excluded.updated_at"#,
                params![key, bytes, now_millis()],
            )
            .map(|_| ())
            .map_err(err)
    }

    /// Stores a file read from disk: text extensions with valid UTF-8 as TEXT, anything else as BLOB.
    pub fn put_from_disk(&self, rel: &str, source: &Path) -> Result<FileEntry, String> {
        let bytes = fs::read(source).map_err(|e| format!("Không đọc được {}: {}", source.display(), e))?;
        let size = bytes.len() as u64;
        let key = normalize_rel(rel)?;
        if is_text_path(&key) {
            if let Ok(text) = String::from_utf8(bytes.clone()) {
                self.put_text(&key, &text)?;
                return Ok(FileEntry { path: key, is_binary: false, size });
            }
        }
        self.put_binary(&key, &bytes)?;
        Ok(FileEntry { path: key, is_binary: true, size })
    }

    pub fn put_text_many(&mut self, files: &HashMap<String, String>) -> Result<(), String> {
        let tx = self.conn.savepoint().map_err(err)?;
        let now = now_millis();
        for (path, content) in files {
            let key = normalize_rel(path)?;
            tx.execute(
                r#"INSERT INTO files (path, is_binary, text, data, updated_at) VALUES (?1, 0, ?2, NULL, ?3)
                   ON CONFLICT(path) DO UPDATE SET is_binary = 0, text = excluded.text, data = NULL,
                       updated_at = excluded.updated_at
                   WHERE files.is_binary = 1 OR files.text IS NOT excluded.text"#,
                params![key, content, now],
            )
            .map_err(err)?;
        }
        tx.commit().map_err(err)
    }

    /// Renames / moves a stored file. Fails if `to` already exists; keeps `root_file` in sync.
    pub fn rename(&self, from: &str, to: &str) -> Result<(), String> {
        let (from, to) = (normalize_rel(from)?, normalize_rel(to)?);
        if from == to {
            return Ok(());
        }
        let exists: bool = self
            .conn
            .query_row("SELECT EXISTS(SELECT 1 FROM files WHERE path = ?1)", params![to], |r| r.get(0))
            .map_err(err)?;
        if exists {
            return Err(format!("Đã có tệp {} trong dự án", to));
        }
        let changed = self
            .conn
            .execute(
                "UPDATE files SET path = ?1, updated_at = ?2 WHERE path = ?3",
                params![to, now_millis(), from],
            )
            .map_err(err)?;
        if changed == 0 {
            return Err(format!("Không tìm thấy {} trong dự án", from));
        }
        if self.root_file() == from {
            self.set_meta("root_file", &to)?;
        }
        Ok(())
    }

    pub fn delete(&self, path: &str) -> Result<bool, String> {
        let key = normalize_rel(path)?;
        self.conn
            .execute("DELETE FROM files WHERE path = ?1", params![key])
            .map(|n| n > 0)
            .map_err(err)
    }

    pub fn list(&self) -> Result<Vec<FileEntry>, String> {
        let mut stmt = self
            .conn
            .prepare(
                "SELECT path, is_binary, COALESCE(length(CAST(text AS BLOB)), length(data), 0) FROM files ORDER BY path",
            )
            .map_err(err)?;
        let rows = stmt
            .query_map([], |r| {
                Ok(FileEntry { path: r.get(0)?, is_binary: r.get::<_, i64>(1)? != 0, size: r.get::<_, i64>(2)? as u64 })
            })
            .map_err(err)?;
        let entries = rows.collect::<Result<Vec<_>, _>>().map_err(err)?;
        Ok(entries.into_iter().filter(|e| is_safe_key(&e.path)).collect())
    }

    pub fn text_files(&self) -> Result<HashMap<String, String>, String> {
        let mut stmt = self.conn.prepare("SELECT path, text FROM files WHERE is_binary = 0").map_err(err)?;
        let rows = stmt
            .query_map([], |r| Ok((r.get::<_, String>(0)?, r.get::<_, Option<String>>(1)?.unwrap_or_default())))
            .map_err(err)?;
        let entries = rows.collect::<Result<Vec<_>, _>>().map_err(err)?;
        Ok(entries.into_iter().filter(|(p, _)| is_safe_key(p)).collect())
    }

    /// Writes every stored file (text and binary) below `dir`. Returns the number of files written.
    pub fn materialize(&self, dir: &Path, overwrite: bool) -> Result<usize, String> {
        let mut stmt = self.conn.prepare("SELECT path, is_binary, text, data FROM files").map_err(err)?;
        let rows = stmt
            .query_map([], |r| {
                Ok((
                    r.get::<_, String>(0)?,
                    r.get::<_, i64>(1)? != 0,
                    r.get::<_, Option<String>>(2)?,
                    r.get::<_, Option<Vec<u8>>>(3)?,
                ))
            })
            .map_err(err)?;
        let mut entries = rows.collect::<Result<Vec<_>, _>>().map_err(err)?;
        entries.retain(|(p, ..)| is_safe_key(p));

        if !overwrite {
            let clashes: Vec<&str> =
                entries.iter().filter(|(p, ..)| dir.join(p).exists()).map(|(p, ..)| p.as_str()).collect();
            if !clashes.is_empty() {
                return Err(format!("EXISTS:{}", clashes.join(", ")));
            }
        }

        for (path, is_binary, text, data) in &entries {
            let dest = dir.join(path);
            if let Some(parent) = dest.parent() {
                fs::create_dir_all(parent).map_err(err)?;
            }
            let bytes: &[u8] = if *is_binary {
                data.as_deref().unwrap_or_default()
            } else {
                text.as_deref().unwrap_or_default().as_bytes()
            };
            fs::write(&dest, bytes).map_err(|e| format!("Không ghi được {}: {}", dest.display(), e))?;
        }
        Ok(entries.len())
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    fn new_project(dir: &Path) -> PathBuf {
        let path = dir.join("p.ftproj");
        ProjectDb::create_with(&path, "P", "pdflatex", "main.tex", |db| db.put_text("main.tex", "x")).unwrap();
        path
    }

    fn user_version(path: &Path) -> i64 {
        Connection::open(path).unwrap().pragma_query_value(None, "user_version", |r| r.get(0)).unwrap()
    }

    #[test]
    fn unsafe_paths_stored_in_the_file_are_never_written_out() {
        let dir = tempfile::tempdir().unwrap();
        let path = new_project(dir.path());
        let abs = dir.path().join("abs.tex");
        {
            let conn = Connection::open(&path).unwrap();
            for p in ["../escape.tex", &abs.to_string_lossy().replace('\\', "/"), "a/../../escape.tex", "./main2.tex"] {
                conn.execute("INSERT INTO files (path, is_binary, text, updated_at) VALUES (?1, 0, 'pwned', 0)", params![p])
                    .unwrap();
            }
            conn.execute("UPDATE meta SET value = '../escape.tex' WHERE key = 'root_file'", []).unwrap();
        }

        let db = ProjectDb::open(&path).unwrap();
        let out = dir.path().join("build").join("p");
        assert_eq!(db.materialize(&out, true).unwrap(), 1);
        assert!(!dir.path().join("build").join("escape.tex").exists());
        assert!(!dir.path().join("escape.tex").exists());
        assert!(!abs.exists());
        assert_eq!(db.list().unwrap().len(), 1);
        assert_eq!(db.text_files().unwrap().keys().collect::<Vec<_>>(), ["main.tex"]);
        assert_eq!(db.root_file(), "main.tex");
    }

    #[test]
    fn a_failed_create_leaves_nothing_and_can_be_retried() {
        let dir = tempfile::tempdir().unwrap();
        let path = dir.path().join("new.ftproj");
        let missing = dir.path().join("missing.png");
        let e = ProjectDb::create_with(&path, "N", "pdflatex", "main.tex", |db| {
            db.put_text("main.tex", "x")?;
            db.put_from_disk("figures/missing.png", &missing).map(|_| ())
        })
        .unwrap_err();
        assert!(e.contains("missing.png"), "{e}");
        assert_eq!(fs::read_dir(dir.path()).unwrap().count(), 0, "no partial project or temp file");

        ProjectDb::create_with(&path, "N", "pdflatex", "main.tex", |db| db.put_text("main.tex", "x")).unwrap();
        assert_eq!(ProjectDb::open(&path).unwrap().text_files().unwrap()["main.tex"], "x");
    }

    #[test]
    fn schema_version_is_recorded_upgraded_and_enforced() {
        let dir = tempfile::tempdir().unwrap();
        let path = new_project(dir.path());
        assert_eq!(user_version(&path), SCHEMA_VERSION);

        // Projects written before user_version was used.
        Connection::open(&path).unwrap().pragma_update(None, "user_version", 0).unwrap();
        drop(ProjectDb::open(&path).unwrap());
        assert_eq!(user_version(&path), SCHEMA_VERSION);

        Connection::open(&path).unwrap().pragma_update(None, "user_version", SCHEMA_VERSION + 1).unwrap();
        let e = ProjectDb::open(&path).err().expect("a newer project must not open");
        assert!(e.contains("phiên bản FastTeX mới hơn"), "{e}");
    }

    #[test]
    #[allow(clippy::permissions_set_readonly_false)]
    fn read_only_projects_are_refused_on_open() {
        let dir = tempfile::tempdir().unwrap();
        let path = new_project(dir.path());
        let mut perms = fs::metadata(&path).unwrap().permissions();
        perms.set_readonly(true);
        fs::set_permissions(&path, perms.clone()).unwrap();
        let result = ProjectDb::open(&path);
        perms.set_readonly(false);
        fs::set_permissions(&path, perms).unwrap();

        let e = result.err().expect("a read-only project must not open for editing");
        assert!(e.contains("Không ghi được"), "{e}");
    }
}
