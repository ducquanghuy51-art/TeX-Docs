//! The two working modes of FastTeX Studio.
//!
//! * External: plain `.tex` files on disk, compiled in place (like TeXstudio). Auxiliary files go to
//!   `<dir>/.fasttex/shadow`, the PDF is exported next to the root file.
//! * Project: every file lives in one `.ftproj` SQLite file. Files are materialized into a private
//!   build folder under `~/.fasttex/builds/` only so TeX can read them.

use crate::project_db::{is_text_path, normalize_rel, FileEntry, ProjectDb};
use crate::tex_deps::{collect_dependencies, scan_folder_sources};
use serde::Serialize;
use std::collections::{BTreeSet, HashMap};
use std::fs;
use std::hash::Hasher;
use std::path::{Path, PathBuf};
use std::time::{SystemTime, UNIX_EPOCH};


pub struct ExternalSession {
    pub root_dir: PathBuf,
    pub root_file: String,
    /// Keys relative to `root_dir` (`/`-separated; may start with `../` or be absolute).
    pub files: BTreeSet<String>,
}

pub struct ProjectSession {
    pub db: ProjectDb,
    pub build_dir: PathBuf,
}

pub enum Session {
    External(ExternalSession),
    Project(ProjectSession),
}

#[derive(Serialize, Clone, Debug)]
#[serde(rename_all = "camelCase")]
pub struct SessionInfo {
    pub mode: &'static str,
    pub name: String,
    /// Root `.tex` file (external) or `.ftproj` file (project).
    pub location: String,
    pub work_dir: String,
    pub root_file: String,
    pub engine: Option<String>,
    pub files: HashMap<String, String>,
    /// Binary files stored in the project (always empty in external mode).
    pub assets: Vec<FileEntry>,
}

pub use crate::recent::{load_recent, push_recent, RecentEntry};
pub use crate::transfer::{default_project_path, export_project, import_into_project, unique_project_path, TransferReport};

pub(crate) fn err<E: std::fmt::Display>(e: E) -> String {
    e.to_string()
}

pub(crate) fn fasttex_home() -> PathBuf {
    std::env::var_os("USERPROFILE")
        .or_else(|| std::env::var_os("HOME"))
        .map(PathBuf::from)
        .unwrap_or_else(|| std::env::current_dir().unwrap_or_default())
        .join(".fasttex")
}

pub fn shadow_of(work_dir: &Path) -> PathBuf {
    work_dir.join(".fasttex").join("shadow")
}

/// Private folder where a project's files are written for TeX; stable per `.ftproj` location.
pub fn build_dir_for(db_path: &Path) -> PathBuf {
    let canon = fs::canonicalize(db_path).unwrap_or_else(|_| db_path.to_path_buf());
    let mut h = twox_hash::XxHash64::with_seed(0);
    h.write(canon.to_string_lossy().to_lowercase().as_bytes());
    fasttex_home().join("builds").join(format!("{:016x}", h.finish()))
}

/// Key for `file` as seen from `root_dir`: relative when possible, `../` when nearby, absolute otherwise.
pub fn rel_key(root_dir: &Path, file: &Path) -> String {
    if let Ok(rel) = file.strip_prefix(root_dir) {
        return rel.to_string_lossy().replace('\\', "/");
    }
    let (mut base, mut ups) = (root_dir.to_path_buf(), String::new());
    for _ in 0..3 {
        if !base.pop() {
            break;
        }
        ups.push_str("../");
        if let Ok(rel) = file.strip_prefix(&base) {
            return format!("{}{}", ups, rel.to_string_lossy().replace('\\', "/"));
        }
    }
    file.to_string_lossy().replace('\\', "/")
}

// ---------------------------------------------------------------------------
// ---------------------------------------------------------------------------
// Session constructors
// ---------------------------------------------------------------------------

impl Session {
    pub fn open_external_file(path: &Path) -> Result<Self, String> {
        if !path.is_file() {
            return Err(format!("Không tìm thấy tệp: {}", path.display()));
        }
        let root_dir = path.parent().ok_or("Tệp không có thư mục cha")?.to_path_buf();
        let root_file = rel_key(&root_dir, path);
        let mut files = BTreeSet::from([root_file.clone()]);
        for dep in collect_dependencies(path, false) {
            if is_text_path(&dep.to_string_lossy()) {
                files.insert(rel_key(&root_dir, &dep));
            }
        }
        fs::create_dir_all(shadow_of(&root_dir)).map_err(err)?;
        Ok(Session::External(ExternalSession { root_dir, root_file, files }))
    }

    pub fn open_external_folder(dir: &Path, seed: impl FnOnce() -> HashMap<String, String>) -> Result<Self, String> {
        fs::create_dir_all(dir).map_err(err)?;
        let (mut files, mut root) = scan_folder_sources(dir);
        if root.is_none() {
            for (rel, content) in seed() {
                let dest = dir.join(&rel);
                if !dest.exists() {
                    fs::write(&dest, content).map_err(err)?;
                }
                if rel.ends_with(".tex") && root.is_none() {
                    root = Some(rel.clone());
                }
                files.insert(rel);
            }
        }
        fs::create_dir_all(shadow_of(dir)).map_err(err)?;
        let root_file = root.unwrap_or_else(|| "main.tex".to_string());
        Ok(Session::External(ExternalSession { root_dir: dir.to_path_buf(), root_file, files }))
    }

    pub fn open_project(path: &Path) -> Result<Self, String> {
        let db = ProjectDb::open(path)?;
        let build_dir = build_dir_for(path);
        fs::create_dir_all(shadow_of(&build_dir)).map_err(err)?;
        db.materialize(&build_dir, true)?;
        Ok(Session::Project(ProjectSession { db, build_dir }))
    }

    pub fn create_project(
        path: &Path,
        name: &str,
        engine: &str,
        files: &HashMap<String, String>,
        root_file: &str,
    ) -> Result<Self, String> {
        ProjectDb::create_with(path, name, engine, root_file, |db| db.put_text_many(files))?;
        Self::open_project(path)
    }

    pub fn work_dir(&self) -> PathBuf {
        match self {
            Session::External(s) => s.root_dir.clone(),
            Session::Project(p) => p.build_dir.clone(),
        }
    }

    pub fn root_file(&self) -> String {
        match self {
            Session::External(s) => s.root_file.clone(),
            Session::Project(p) => p.db.root_file(),
        }
    }

    pub fn info(&self) -> Result<SessionInfo, String> {
        match self {
            Session::External(s) => {
                let mut files = HashMap::new();
                for key in &s.files {
                    if let Ok(text) = fs::read_to_string(s.root_dir.join(key)) {
                        files.insert(key.clone(), text);
                    }
                }
                Ok(SessionInfo {
                    mode: "external",
                    name: Path::new(&s.root_file).file_name().unwrap_or_default().to_string_lossy().to_string(),
                    location: s.root_dir.join(&s.root_file).to_string_lossy().to_string(),
                    work_dir: s.root_dir.to_string_lossy().to_string(),
                    root_file: s.root_file.clone(),
                    engine: None,
                    files,
                    assets: Vec::new(),
                })
            }
            Session::Project(p) => Ok(SessionInfo {
                mode: "project",
                name: p.db.name(),
                location: p.db.path().to_string_lossy().to_string(),
                work_dir: p.build_dir.to_string_lossy().to_string(),
                root_file: p.db.root_file(),
                engine: Some(p.db.engine()),
                files: p.db.text_files()?,
                assets: p.db.list()?.into_iter().filter(|f| f.is_binary).collect(),
            }),
        }
    }

    /// Persists editor contents: to disk in external mode, into the project file in project mode.
    pub fn save_files(&mut self, files: &HashMap<String, String>) -> Result<(), String> {
        match self {
            Session::External(s) => {
                for (key, content) in files {
                    let dest = s.root_dir.join(key);
                    if fs::read_to_string(&dest).ok().as_deref() == Some(content.as_str()) {
                        continue;
                    }
                    if let Some(parent) = dest.parent() {
                        fs::create_dir_all(parent).map_err(err)?;
                    }
                    fs::write(&dest, content).map_err(|e| format!("Không lưu được {}: {}", dest.display(), e))?;
                    s.files.insert(key.clone());
                }
                Ok(())
            }
            Session::Project(p) => {
                p.db.put_text_many(files)?;
                for (key, content) in files {
                    let dest = p.build_dir.join(normalize_rel(key)?);
                    if let Some(parent) = dest.parent() {
                        fs::create_dir_all(parent).map_err(err)?;
                    }
                    fs::write(&dest, content).map_err(err)?;
                }
                Ok(())
            }
        }
    }

    /// Adds files from anywhere on disk. External: text files join the session (they stay where
    /// they are). Project: files are copied into the project file, under `target_dir` if given.
    pub fn add_files(&mut self, paths: &[PathBuf], target_dir: Option<&str>) -> Result<TransferReport, String> {
        let mut report = TransferReport::default();
        match self {
            Session::External(s) => {
                for path in paths {
                    let key = rel_key(&s.root_dir, path);
                    if path.is_file() && is_text_path(&key) {
                        s.files.insert(key);
                        report.count += 1;
                    } else {
                        report.skipped.push(path.to_string_lossy().to_string());
                    }
                }
            }
            Session::Project(p) => {
                let prefix = match target_dir.map(str::trim).filter(|d| !d.is_empty()) {
                    Some(d) => format!("{}/", normalize_rel(d)?),
                    None => String::new(),
                };
                for path in paths {
                    let name = path.file_name().unwrap_or_default().to_string_lossy();
                    let entry = p.db.put_from_disk(&format!("{}{}", prefix, name), path)?;
                    let dest = p.build_dir.join(&entry.path);
                    if let Some(parent) = dest.parent() {
                        fs::create_dir_all(parent).map_err(err)?;
                    }
                    fs::copy(path, &dest).map_err(err)?;
                    report.count += 1;
                }
            }
        }
        Ok(report)
    }

    /// External: forget the file (disk untouched). Project: delete it from the project file.
    pub fn remove_file(&mut self, key: &str) -> Result<(), String> {
        match self {
            Session::External(s) => {
                s.files.remove(key);
                Ok(())
            }
            Session::Project(p) => {
                p.db.delete(key)?;
                let _ = fs::remove_file(p.build_dir.join(normalize_rel(key)?));
                Ok(())
            }
        }
    }

    /// Project: rename inside the project file (and the build copy). External: rename on disk.
    pub fn rename_file(&mut self, from: &str, to: &str) -> Result<(), String> {
        match self {
            Session::External(s) => {
                let (src, dst) = (s.root_dir.join(from), s.root_dir.join(to));
                if dst.exists() {
                    return Err(format!("Đã có tệp {}", dst.display()));
                }
                if let Some(parent) = dst.parent() {
                    fs::create_dir_all(parent).map_err(err)?;
                }
                fs::rename(&src, &dst).map_err(|e| format!("Không đổi tên được {}: {}", from, e))?;
                s.files.remove(from);
                s.files.insert(to.to_string());
                if s.root_file == from {
                    s.root_file = to.to_string();
                }
                Ok(())
            }
            Session::Project(p) => {
                p.db.rename(from, to)?;
                let (src, dst) = (p.build_dir.join(normalize_rel(from)?), p.build_dir.join(normalize_rel(to)?));
                if let Some(parent) = dst.parent() {
                    fs::create_dir_all(parent).map_err(err)?;
                }
                if fs::rename(&src, &dst).is_err() {
                    let _ = fs::remove_file(&src);
                    p.db.materialize(&p.build_dir, true)?;
                }
                Ok(())
            }
        }
    }

    pub fn set_root_file(&mut self, key: &str) -> Result<(), String> {
        match self {
            Session::External(s) => {
                if !s.files.contains(key) {
                    return Err(format!("{} không thuộc phiên làm việc", key));
                }
                s.root_file = key.to_string();
                Ok(())
            }
            Session::Project(p) => p.db.set_meta("root_file", &normalize_rel(key)?),
        }
    }

    pub fn recent_entry(&self) -> RecentEntry {
        let info_name = match self {
            Session::External(s) => s.root_file.clone(),
            Session::Project(p) => p.db.name(),
        };
        let (kind, path) = match self {
            Session::External(s) => ("external", s.root_dir.join(&s.root_file)),
            Session::Project(p) => ("project", p.db.path().to_path_buf()),
        };
        RecentEntry { kind: kind.to_string(), path: path.to_string_lossy().to_string(), name: info_name, opened_at: now() }
    }
}

fn now() -> i64 {
    SystemTime::now().duration_since(UNIX_EPOCH).unwrap_or_default().as_millis() as i64
}

// ---------------------------------------------------------------------------
// Import / export
// ---------------------------------------------------------------------------

/// Creates `dest` (.ftproj) from an external root `.tex` (with its dependencies) or a whole folder.
#[cfg(test)]
mod tests {
    use super::*;

    const PNG: &[u8] = &[0x89, b'P', b'N', b'G', 0x0D, 0x0A, 0x1A, 0x0A, 0, 0, 0, 0, 0xFF, 0x00];

    fn write(dir: &Path, rel: &str, bytes: &[u8]) {
        let p = dir.join(rel);
        fs::create_dir_all(p.parent().unwrap()).unwrap();
        fs::write(p, bytes).unwrap();
    }

    /// main.tex with chapters, local package, bibliography, graphics and a commented-out input.
    fn sample_tree(dir: &Path) {
        write(
            dir,
            "main.tex",
            br"\documentclass{book}
\usepackage{amsmath,mystyle}
\graphicspath{{figs/}}
\begin{document}
\input{chapters/ch1}
\include{ch2}
% \input{ghost}
\includegraphics[width=3cm]{logo}
\bibliography{refs}
\end{document}",
        );
        write(dir, "chapters/ch1.tex", b"Ch\xC6\xB0\xC6\xA1ng 1");
        write(dir, "ch2.tex", b"Chapter 2");
        write(dir, "ghost.tex", b"never referenced");
        write(dir, "mystyle.sty", br"\ProvidesPackage{mystyle}");
        write(dir, "refs.bib", b"@book{a, title={A}}");
        write(dir, "figs/logo.png", PNG);
        write(dir, "main.pdf", b"%PDF-1.5 output");
        write(dir, "main.aux", b"\\relax");
    }

    fn rels(base: &Path, files: &[PathBuf]) -> BTreeSet<String> {
        files.iter().map(|f| rel_key(base, f)).collect()
    }

    #[test]
    fn project_file_roundtrip_with_blob_and_single_file() {
        let dir = tempfile::tempdir().unwrap();
        let path = dir.path().join("Sach.ftproj");
        ProjectDb::create_with(&path, "Sách", "xelatex", "main.tex", |db| {
            db.put_text_many(&HashMap::from([("main.tex".into(), "Tiếng Việt".into())]))?;
            db.put_binary("figs/a.png", PNG)?;
            assert!(db.put_text("../escape.tex", "x").is_err());
            Ok(())
        })
        .unwrap();
        assert!(ProjectDb::create_with(&path, "dup", "pdflatex", "main.tex", |_| Ok(())).is_err());
        let names: Vec<_> = fs::read_dir(dir.path()).unwrap().map(|e| e.unwrap().file_name()).collect();
        assert_eq!(names.len(), 1, "a closed project must be a single file: {:?}", names);

        let db = ProjectDb::open(&path).unwrap();
        assert_eq!((db.name(), db.engine(), db.root_file()), ("Sách".into(), "xelatex".into(), "main.tex".into()));
        assert_eq!(db.text_files().unwrap()["main.tex"], "Tiếng Việt");
        let list = db.list().unwrap();
        assert_eq!(list[0], FileEntry { path: "figs/a.png".into(), is_binary: true, size: PNG.len() as u64 });
        assert_eq!(list[1].size, "Tiếng Việt".len() as u64);

        let out = dir.path().join("out");
        assert_eq!(db.materialize(&out, false).unwrap(), 2);
        assert_eq!(fs::read(out.join("figs/a.png")).unwrap(), PNG);
        let clash = db.materialize(&out, false).unwrap_err();
        assert!(clash.starts_with("EXISTS:"), "{}", clash);

        let plain = dir.path().join("other.db");
        rusqlite::Connection::open(&plain).unwrap().execute_batch("CREATE TABLE t(x)").unwrap();
        assert!(ProjectDb::open(&plain).is_err());
    }

    #[test]
    fn dependency_resolver_follows_tex_like_texstudio() {
        let dir = tempfile::tempdir().unwrap();
        sample_tree(dir.path());
        let root = dir.path().join("main.tex");

        let sources = rels(dir.path(), &collect_dependencies(&root, false));
        assert_eq!(
            sources,
            BTreeSet::from(["chapters/ch1.tex", "ch2.tex", "mystyle.sty", "refs.bib"].map(String::from))
        );
        let with_graphics = rels(dir.path(), &collect_dependencies(&root, true));
        assert!(with_graphics.contains("figs/logo.png"));
        assert!(!with_graphics.contains("ghost.tex"));
    }

    #[test]
    fn external_session_saves_in_place() {
        let dir = tempfile::tempdir().unwrap();
        sample_tree(dir.path());
        let mut s = Session::open_external_file(&dir.path().join("main.tex")).unwrap();
        let info = s.info().unwrap();
        assert_eq!(info.mode, "external");
        assert_eq!(info.root_file, "main.tex");
        assert!(info.files.contains_key("chapters/ch1.tex") && !info.files.contains_key("ghost.tex"));

        s.save_files(&HashMap::from([("ch2.tex".into(), "Edited".into())])).unwrap();
        assert_eq!(fs::read_to_string(dir.path().join("ch2.tex")).unwrap(), "Edited");
        assert!(shadow_of(dir.path()).is_dir());

        let elsewhere = tempfile::tempdir().unwrap();
        write(elsewhere.path(), "extra.sty", b"x");
        let rep = s.add_files(&[elsewhere.path().join("extra.sty")], None).unwrap();
        assert_eq!(rep.count, 1);
        assert!(s.info().unwrap().files.len() >= 6);
    }

    #[test]
    fn import_file_and_folder_then_export() {
        let src = tempfile::tempdir().unwrap();
        sample_tree(src.path());
        let out = tempfile::tempdir().unwrap();

        let from_file = out.path().join("a.ftproj");
        let rep = import_into_project(&src.path().join("main.tex"), &from_file, "A", "pdflatex").unwrap();
        assert_eq!(rep.count, 6, "main + ch1 + ch2 + sty + bib + logo");
        let db = ProjectDb::open(&from_file).unwrap();
        let paths: BTreeSet<_> = db.list().unwrap().into_iter().map(|f| f.path).collect();
        assert!(paths.contains("figs/logo.png") && !paths.contains("ghost.tex") && !paths.contains("main.pdf"));

        let from_dir = out.path().join("b.ftproj");
        import_into_project(src.path(), &from_dir, "B", "pdflatex").unwrap();
        let db = ProjectDb::open(&from_dir).unwrap();
        let paths: BTreeSet<_> = db.list().unwrap().into_iter().map(|f| f.path).collect();
        assert!(paths.contains("ghost.tex"), "folder import keeps every source");
        assert!(!paths.contains("main.pdf") && !paths.contains("main.aux"), "build output is skipped");
        assert_eq!(db.root_file(), "main.tex");

        let exported = out.path().join("export");
        let rep = export_project(&db, &exported, false).unwrap();
        assert_eq!(rep.count, paths.len());
        assert_eq!(fs::read(exported.join("figs/logo.png")).unwrap(), PNG);
        assert!(export_project(&db, &exported, false).is_err());
        assert!(export_project(&db, &exported, true).is_ok());
    }

    #[test]
    fn project_session_keeps_files_inside_the_project() {
        let out = tempfile::tempdir().unwrap();
        let path = out.path().join("p.ftproj");
        let files = HashMap::from([("main.tex".to_string(), "\\documentclass{article}".to_string())]);
        let mut s = Session::create_project(&path, "P", "pdflatex", &files, "main.tex").unwrap();
        s.save_files(&HashMap::from([("sec.tex".into(), "Mục 1".into())])).unwrap();

        let img = out.path().join("photo.jpg");
        fs::write(&img, PNG).unwrap();
        s.add_files(&[img], Some("figs")).unwrap();
        let info = s.info().unwrap();
        assert_eq!(info.mode, "project");
        assert_eq!(info.files["sec.tex"], "Mục 1");
        assert_eq!(info.assets[0].path, "figs/photo.jpg");
        assert!(Path::new(&info.work_dir).join("figs/photo.jpg").is_file());

        s.rename_file("sec.tex", "chapters/sec1.tex").unwrap();
        assert!(Path::new(&s.info().unwrap().work_dir).join("chapters/sec1.tex").is_file());
        assert!(!Path::new(&s.info().unwrap().work_dir).join("sec.tex").exists());
        assert!(s.rename_file("chapters/sec1.tex", "main.tex").is_err(), "no overwrite");
        s.rename_file("main.tex", "book.tex").unwrap();
        assert_eq!(s.root_file(), "book.tex", "root follows a rename");
        s.rename_file("chapters/sec1.tex", "sec.tex").unwrap();

        s.remove_file("sec.tex").unwrap();
        drop(s);
        let reopened = Session::open_project(&path).unwrap().info().unwrap();
        assert!(!reopened.files.contains_key("sec.tex"));
        assert_eq!(reopened.assets.len(), 1);
        let _ = fs::remove_dir_all(build_dir_for(&path));
    }

    /// 1×1 PNG, small enough to embed.
    const DOT_PNG: &[u8] = &[
        0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A, 0x00, 0x00, 0x00, 0x0D, 0x49, 0x48, 0x44, 0x52, 0x00, 0x00, 0x00,
        0x01, 0x00, 0x00, 0x00, 0x01, 0x08, 0x06, 0x00, 0x00, 0x00, 0x1F, 0x15, 0xC4, 0x89, 0x00, 0x00, 0x00, 0x0D, 0x49,
        0x44, 0x41, 0x54, 0x78, 0xDA, 0x63, 0xF8, 0xFF, 0xFF, 0x3F, 0x00, 0x05, 0xFE, 0x02, 0xFE, 0xA7, 0xD6, 0xA4, 0xD2,
        0x00, 0x00, 0x00, 0x00, 0x49, 0x45, 0x4E, 0x44, 0xAE, 0x42, 0x60, 0x82,
    ];

    async fn compile(session: &Session) -> fasttex_daemon::CompileResult {
        use fasttex_daemon::{CompilationMode, CompileOptions, TeXEngine, TeXLiveRunner};
        let work = session.work_dir();
        let options = CompileOptions {
            engine: TeXEngine::PdfLatex,
            mode: CompilationMode::Full,
            synctex: true,
            max_passes: 3,
            export_pdf: true,
        };
        TeXLiveRunner::new(&work, &shadow_of(&work))
            .compile(&work.join(session.root_file()), &options)
            .await
            .unwrap()
    }

    #[tokio::test]
    #[ignore = "needs TeX Live on PATH"]
    async fn both_modes_compile_with_texlive() {
        // Mode 1: in place, aux hidden, PDF next to the root file.
        let ext = tempfile::tempdir().unwrap();
        write(ext.path(), "bai.tex", b"\\documentclass{article}\\begin{document}\\input{sec}\\end{document}");
        write(ext.path(), "sec.tex", b"Hello external mode.");
        let s = Session::open_external_file(&ext.path().join("bai.tex")).unwrap();
        let r = compile(&s).await;
        assert!(!r.diagnostics.has_errors(), "{:?}", r.diagnostics.diagnostics);
        assert!(ext.path().join("bai.pdf").is_file(), "PDF next to the .tex");
        assert!(!ext.path().join("bai.aux").exists(), "no aux clutter next to the .tex");
        assert!(shadow_of(ext.path()).join("bai.aux").is_file());

        // Mode 2: figure stored as BLOB, compiled in the private build folder.
        let out = tempfile::tempdir().unwrap();
        let proj = out.path().join("p.ftproj");
        let main = "\\documentclass{book}\\usepackage{graphicx}\\begin{document}\\includegraphics[width=1cm]{figs/dot}\n\\include{chapters/c1}\n\\end{document}";
        let files = HashMap::from([
            ("main.tex".to_string(), main.to_string()),
            ("chapters/c1.tex".to_string(), "\\chapter{One}Included from a sub-folder.".to_string()),
        ]);
        let mut s = Session::create_project(&proj, "P", "pdflatex", &files, "main.tex").unwrap();
        let img = out.path().join("dot.png");
        fs::write(&img, DOT_PNG).unwrap();
        s.add_files(&[img.clone()], Some("figs")).unwrap();
        fs::remove_file(&img).unwrap();

        let r = compile(&s).await;
        assert!(!r.diagnostics.has_errors(), "{:?}", r.diagnostics.diagnostics);
        assert!(s.work_dir().join("main.pdf").is_file());
        let beside: Vec<_> = fs::read_dir(out.path()).unwrap().map(|e| e.unwrap().file_name()).collect();
        assert_eq!(beside, vec![std::ffi::OsString::from("p.ftproj")], "nothing leaks next to the project file");
        let _ = fs::remove_dir_all(build_dir_for(&proj));
    }
}
