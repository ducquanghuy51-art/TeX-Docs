//! TeX Engine representations and command builders for TeX Live engines.

use serde::{Deserialize, Serialize};
use std::fmt;
use std::path::{Path, PathBuf};
use std::str::FromStr;

/// Supported TeX compilation engines.
#[derive(Debug, Clone, Copy, PartialEq, Eq, Hash, Default, Serialize, Deserialize)]
#[serde(rename_all = "lowercase")]
pub enum TeXEngine {
    #[default]
    PdfLatex,
    XeLatex,
    LuaLatex,
    Latexmk,
}

impl fmt::Display for TeXEngine {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            TeXEngine::PdfLatex => write!(f, "pdflatex"),
            TeXEngine::XeLatex => write!(f, "xelatex"),
            TeXEngine::LuaLatex => write!(f, "lualatex"),
            TeXEngine::Latexmk => write!(f, "latexmk"),
        }
    }
}

impl FromStr for TeXEngine {
    type Err = String;

    fn from_str(s: &str) -> Result<Self, Self::Err> {
        match s.to_lowercase().as_str() {
            "pdflatex" | "pdf" => Ok(TeXEngine::PdfLatex),
            "xelatex" | "xe" => Ok(TeXEngine::XeLatex),
            "lualatex" | "lua" => Ok(TeXEngine::LuaLatex),
            "latexmk" => Ok(TeXEngine::Latexmk),
            other => Err(format!("Unsupported TeX engine: {}", other)),
        }
    }
}

impl TeXEngine {
    /// Returns executable name for the engine.
    pub fn binary_name(&self) -> &'static str {
        match self {
            TeXEngine::PdfLatex => "pdflatex",
            TeXEngine::XeLatex => "xelatex",
            TeXEngine::LuaLatex => "lualatex",
            TeXEngine::Latexmk => "latexmk",
        }
    }

    /// Checks if engine supports fast `.fmt` precompiled dumping.
    pub fn supports_format_dump(&self) -> bool {
        match self {
            TeXEngine::PdfLatex | TeXEngine::XeLatex | TeXEngine::LuaLatex => true,
            TeXEngine::Latexmk => false,
        }
    }

    /// Constructs CLI arguments for dumping an `.fmt` file with `&<engine>` initex.
    pub fn build_fmt_dump_args(
        &self,
        jobname: &str,
        preamble_file_name: &str,
    ) -> Vec<String> {
        let base_engine = self.binary_name();
        return vec![
            "-ini".to_string(),
            format!("-jobname={}", jobname),
            "-interaction=nonstopmode".to_string(),
            "-halt-on-error".to_string(),
            format!("&{}", base_engine),
            preamble_file_name.to_string(),
        ];
    }

    /// Constructs CLI arguments for compiling with or without a precompiled format.
    pub fn build_compile_args(
        &self,
        input_file: &Path,
        output_dir: &Path,
        fmt_path: Option<&Path>,
        synctex: bool,
    ) -> Vec<String> {
        let out_dir_str = output_dir.to_string_lossy().replace('\\', "/");
        let input_str = input_file.to_string_lossy().replace('\\', "/");

        match self {
            TeXEngine::Latexmk => {
                let mut args = vec![
                    "-pdf".to_string(),
                    "-interaction=nonstopmode".to_string(),
                    format!("-outdir={}", out_dir_str),
                ];
                if synctex {
                    args.push("-synctex=1".to_string());
                }
                args.push(input_str);
                args
            }
            _ => {
                let mut args = vec![
                    "-interaction=nonstopmode".to_string(),
                    "-file-line-error".to_string(),
                    format!("-output-directory={}", out_dir_str),
                ];

                if synctex {
                    args.push("-synctex=1".to_string());
                }

                if let Some(fmt) = fmt_path {
                    let fmt_str = fmt.to_string_lossy().replace('\\', "/");
                    let fmt_arg = fmt_str.strip_suffix(".fmt").unwrap_or(&fmt_str);
                    args.push(format!("-fmt={}", fmt_arg));
                }

                args.push(input_str);
                args
            }
        }
    }

    /// Locates all available engines on system PATH.
    pub fn detect_available() -> Vec<TeXEngine> {
        let candidates = [
            TeXEngine::PdfLatex,
            TeXEngine::XeLatex,
            TeXEngine::LuaLatex,
            TeXEngine::Latexmk,
        ];
        candidates
            .iter()
            .copied()
            .filter(|e| which_cmd(e.binary_name()).is_some())
            .collect()
    }
}

/// Engine a document cannot be compiled without. `tsbook` (the TeX-Style class) is LuaLaTeX only.
pub fn required_engine(source: &str) -> Option<TeXEngine> {
    source
        .lines()
        .map(|line| line.split('%').next().unwrap_or("").trim())
        .take_while(|code| !code.starts_with("\\begin{document}"))
        .any(|code| code.starts_with("\\documentclass") && code.contains("{tsbook}"))
        .then_some(TeXEngine::LuaLatex)
}

/// Simple cross-platform command resolver in PATH.
pub fn which_cmd(bin: &str) -> Option<PathBuf> {
    let path_var = std::env::var_os("PATH")?;
    let paths = std::env::split_paths(&path_var);

    #[cfg(windows)]
    let extensions = ["exe", "bat", "cmd"];
    #[cfg(not(windows))]
    let extensions = [""];

    for p in paths {
        for ext in &extensions {
            let full = if ext.is_empty() {
                p.join(bin)
            } else {
                p.join(format!("{}.{}", bin, ext))
            };
            if full.is_file() {
                return Some(full);
            }
        }
    }
    None
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn tsbook_documents_require_lualatex() {
        let doc = "% head\n\\documentclass[style=olympiad-contest]{tsbook} % book\n\\begin{document}";
        assert_eq!(required_engine(doc), Some(TeXEngine::LuaLatex));
        assert_eq!(required_engine("\\documentclass{book}\n\\begin{document}"), None);
        assert_eq!(required_engine("% \\documentclass{tsbook}\n\\documentclass{article}"), None);
        assert_eq!(required_engine("\\documentclass{article}\n\\begin{document}\n\\documentclass{tsbook}"), None);
    }
}
