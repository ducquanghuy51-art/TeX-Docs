use crate::project_db::is_text_path;
use crate::session::rel_key;
use regex::Regex;
use std::collections::{BTreeSet, HashSet, VecDeque};
use std::fs;
use std::path::{Path, PathBuf};
use std::sync::OnceLock;
use walkdir::WalkDir;

const SKIP_DIRS: &[&str] = &["node_modules", "target", ".git", ".fasttex", "_minted", "build"];
const AUX_EXTS: &[&str] = &[
    "aux", "log", "toc", "lof", "lot", "out", "fls", "fdb_latexmk", "xdv", "synctex", "gz", "bbl", "blg",
    "bcf", "run", "idx", "ilg", "ind", "nav", "snm", "vrb", "fmt", "ftproj",
];
const GRAPHICS_EXTS: &[&str] = &["pdf", "png", "jpg", "jpeg", "eps", "svg"];

// TeX dependency resolver
// ---------------------------------------------------------------------------

pub fn strip_tex_comments(src: &str) -> String {
    src.lines()
        .map(|line| {
            let bytes = line.as_bytes();
            for i in 0..bytes.len() {
                if bytes[i] == b'%' {
                    let backslashes = bytes[..i].iter().rev().take_while(|&&c| c == b'\\').count();
                    if backslashes % 2 == 0 {
                        return &line[..i];
                    }
                }
            }
            line
        })
        .collect::<Vec<_>>()
        .join("\n")
}

struct DepPatterns {
    input: Regex,
    package: Regex,
    class: Regex,
    bib: Regex,
    bibres: Regex,
    bibstyle: Regex,
    graphics: Regex,
    graphicspath: Regex,
    braced: Regex,
}

fn patterns() -> &'static DepPatterns {
    static P: OnceLock<DepPatterns> = OnceLock::new();
    P.get_or_init(|| DepPatterns {
        input: Regex::new(r"\\(?:input|include|subfile|InputIfFileExists)\s*\{([^}]+)\}").unwrap(),
        package: Regex::new(r"\\(?:usepackage|RequirePackage)\s*(?:\[[^\]]*\])?\s*\{([^}]+)\}").unwrap(),
        class: Regex::new(r"\\documentclass\s*(?:\[[^\]]*\])?\s*\{([^}]+)\}").unwrap(),
        bib: Regex::new(r"\\bibliography\s*\{([^}]+)\}").unwrap(),
        bibres: Regex::new(r"\\addbibresource\s*(?:\[[^\]]*\])?\s*\{([^}]+)\}").unwrap(),
        bibstyle: Regex::new(r"\\bibliographystyle\s*\{([^}]+)\}").unwrap(),
        graphics: Regex::new(r"\\includegraphics\s*\*?\s*(?:\[[^\]]*\])?\s*\{([^}]+)\}").unwrap(),
        graphicspath: Regex::new(r"\\graphicspath\s*\{((?:\s*\{[^}]*\})+)\s*\}").unwrap(),
        braced: Regex::new(r"\{([^}]*)\}").unwrap(),
    })
}

fn first_existing(base: &Path, name: &str, exts: &[&str]) -> Option<PathBuf> {
    let direct = base.join(name);
    if direct.is_file() {
        return Some(direct);
    }
    exts.iter().map(|e| base.join(format!("{}.{}", name, e))).find(|p| p.is_file())
}

/// Files a root `.tex` pulls in from its own folder tree (TeX resolves paths from the root's folder).
/// Graphics are included only when `with_graphics` is set (needed for import, not for editing).
pub fn collect_dependencies(root: &Path, with_graphics: bool) -> Vec<PathBuf> {
    let base = root.parent().unwrap_or(Path::new(".")).to_path_buf();
    let p = patterns();
    let mut seen: HashSet<PathBuf> = HashSet::new();
    let mut out = Vec::new();
    let mut queue = VecDeque::from([root.to_path_buf()]);
    let mut graphic_dirs: Vec<PathBuf> = vec![base.clone()];
    let mut pending_graphics: Vec<String> = Vec::new();

    while let Some(file) = queue.pop_front() {
        let key = fs::canonicalize(&file).unwrap_or_else(|_| file.clone());
        if !seen.insert(key) {
            continue;
        }
        if file != root {
            out.push(file.clone());
        }
        let ext = file.extension().map(|e| e.to_string_lossy().to_lowercase()).unwrap_or_default();
        if !matches!(ext.as_str(), "tex" | "ltx" | "sty" | "cls") {
            continue;
        }
        let Ok(raw) = fs::read_to_string(&file) else { continue };
        let src = strip_tex_comments(&raw);

        let mut push = |found: Option<PathBuf>| {
            if let Some(f) = found {
                queue.push_back(f);
            }
        };
        for c in p.input.captures_iter(&src) {
            push(first_existing(&base, c[1].trim(), &["tex"]));
        }
        for c in p.package.captures_iter(&src) {
            for name in c[1].split(',') {
                push(first_existing(&base, &format!("{}.sty", name.trim()), &[]));
            }
        }
        for c in p.class.captures_iter(&src) {
            push(first_existing(&base, &format!("{}.cls", c[1].trim()), &[]));
        }
        for c in p.bib.captures_iter(&src) {
            for name in c[1].split(',') {
                push(first_existing(&base, name.trim(), &["bib"]));
            }
        }
        for c in p.bibres.captures_iter(&src) {
            push(first_existing(&base, c[1].trim(), &[]));
        }
        for c in p.bibstyle.captures_iter(&src) {
            push(first_existing(&base, &format!("{}.bst", c[1].trim()), &[]));
        }
        if with_graphics {
            for c in p.graphicspath.captures_iter(&src) {
                for d in p.braced.captures_iter(&c[1]) {
                    graphic_dirs.push(base.join(d[1].trim()));
                }
            }
            pending_graphics.extend(p.graphics.captures_iter(&src).map(|c| c[1].trim().to_string()));
        }
    }

    for g in pending_graphics {
        if let Some(found) = graphic_dirs.iter().find_map(|d| first_existing(d, &g, GRAPHICS_EXTS)) {
            let key = fs::canonicalize(&found).unwrap_or_else(|_| found.clone());
            if seen.insert(key) {
                out.push(found);
            }
        }
    }
    out
}

fn is_skipped_dir(name: &str) -> bool {
    name.starts_with('.') || SKIP_DIRS.contains(&name)
}

/// Text sources of a folder (what the editor shows) plus the preferred root file.
pub fn scan_folder_sources(dir: &Path) -> (BTreeSet<String>, Option<String>) {
    let mut files = BTreeSet::new();
    let mut root: Option<String> = None;
    for entry in WalkDir::new(dir)
        .max_depth(6)
        .into_iter()
        .filter_entry(|e| e.depth() == 0 || !is_skipped_dir(&e.file_name().to_string_lossy()))
        .flatten()
        .filter(|e| e.file_type().is_file())
    {
        let rel = rel_key(dir, entry.path());
        if !is_text_path(&rel) {
            continue;
        }
        if rel.ends_with(".tex") {
            let is_preferred = rel == "main.tex" || rel == "document.tex";
            let has_class = root.is_none()
                && fs::read_to_string(entry.path()).map(|s| strip_tex_comments(&s).contains("\\documentclass")).unwrap_or(false);
            if is_preferred || has_class {
                root = Some(rel.clone());
            }
        }
        files.insert(rel);
    }
    (files, root)
}

/// Files an import should take from a folder: sources and assets, without build artefacts.
pub fn scan_folder_for_import(dir: &Path) -> Vec<PathBuf> {
    let all: Vec<PathBuf> = WalkDir::new(dir)
        .max_depth(8)
        .into_iter()
        .filter_entry(|e| e.depth() == 0 || !is_skipped_dir(&e.file_name().to_string_lossy()))
        .flatten()
        .filter(|e| e.file_type().is_file())
        .map(|e| e.into_path())
        .collect();
    let tex_stems: HashSet<PathBuf> =
        all.iter().filter(|p| p.extension().is_some_and(|e| e == "tex")).map(|p| p.with_extension("")).collect();
    all.into_iter()
        .filter(|p| {
            let ext = p.extension().map(|e| e.to_string_lossy().to_lowercase()).unwrap_or_default();
            let name = p.file_name().unwrap_or_default().to_string_lossy();
            // A PDF next to a same-named .tex is that file's output, not a figure.
            !AUX_EXTS.contains(&ext.as_str())
                && !name.ends_with(".synctex.gz")
                && !(ext == "pdf" && tex_stems.contains(&p.with_extension("")))
        })
        .collect()
}

