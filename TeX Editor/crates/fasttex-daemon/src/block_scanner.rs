//! Fast active-block isolation scanner for instant single-block focus mode compilation.
//!
//! Identifies logical blocks (LaTeX environments like `tikzpicture`, `equation`, `tcolorbox`,
//! sections, or paragraphs) surrounding the user's cursor position.

use serde::{Deserialize, Serialize};

/// Type of logical LaTeX block.
#[derive(Debug, Clone, Copy, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "snake_case")]
pub enum BlockKind {
    Environment,
    Section,
    Paragraph,
    FallbackFull,
}

/// A sliced active block for focused compilation.
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct ActiveBlock {
    pub kind: BlockKind,
    pub start_line: usize,
    pub end_line: usize,
    pub content: String,
    pub label: Option<String>,
}

pub struct BlockScanner;

impl BlockScanner {
    /// Scans document and extracts the logical block enclosing `cursor_line` (1-indexed).
    pub fn scan_active_block(content: &str, cursor_line: usize) -> ActiveBlock {
        let lines: Vec<&str> = content.lines().collect();
        if lines.is_empty() {
            return ActiveBlock {
                kind: BlockKind::FallbackFull,
                start_line: 1,
                end_line: 1,
                content: String::new(),
                label: None,
            };
        }

        let target_idx = if cursor_line > 0 && cursor_line <= lines.len() {
            cursor_line - 1
        } else {
            lines.len() - 1
        };

        // 1. Check if cursor is inside a LaTeX environment: \begin{...} ... \end{...}
        if let Some(env_block) = Self::find_enclosing_environment(&lines, target_idx) {
            return env_block;
        }

        // 2. Check if cursor is inside a section: \section{...} ... next \section
        if let Some(sec_block) = Self::find_enclosing_section(&lines, target_idx) {
            return sec_block;
        }

        // 3. Fallback: Paragraph bounded by blank lines
        Self::find_enclosing_paragraph(&lines, target_idx)
    }

    /// Finds innermost \begin{env} ... \end{env} surrounding target_idx.
    fn find_enclosing_environment(lines: &[&str], target_idx: usize) -> Option<ActiveBlock> {
        let mut env_stack: Vec<(usize, String)> = Vec::new();
        let mut matched_env: Option<(usize, usize, String)> = None;

        for (idx, line) in lines.iter().enumerate() {
            let trimmed = line.trim();
            if trimmed.starts_with('%') {
                continue;
            }

            // Find \begin{name}
            let mut search_idx = 0;
            while let Some(begin_pos) = line[search_idx..].find(r"\begin{") {
                let actual_begin = search_idx + begin_pos;
                if let Some(close_brace) = line[actual_begin..].find('}') {
                    let env_name = &line[actual_begin + 7..actual_begin + close_brace];
                    // Skip 'document' environment since that's the whole file
                    if env_name != "document" {
                        env_stack.push((idx, env_name.to_string()));
                    }
                    search_idx = actual_begin + close_brace + 1;
                } else {
                    break;
                }
            }

            // Find \end{name}
            search_idx = 0;
            while let Some(end_pos) = line[search_idx..].find(r"\end{") {
                let actual_end = search_idx + end_pos;
                if let Some(close_brace) = line[actual_end..].find('}') {
                    let env_name = &line[actual_end + 5..actual_end + close_brace];
                    if let Some(pos) = env_stack.iter().rposition(|(_, name)| name == env_name) {
                        let (start_idx, name) = env_stack.remove(pos);
                        if target_idx >= start_idx && target_idx <= idx {
                            // If we already have a matched env, prefer the narrower one (larger start_idx)
                            if matched_env.as_ref().map(|(s, e, _)| start_idx >= *s && idx <= *e).unwrap_or(true) {
                                matched_env = Some((start_idx, idx, name));
                            }
                        }
                    }
                    search_idx = actual_end + close_brace + 1;
                } else {
                    break;
                }
            }
        }

        if let Some((s_idx, e_idx, name)) = matched_env {
            let block_content = lines[s_idx..=e_idx].join("\n");
            return Some(ActiveBlock {
                kind: BlockKind::Environment,
                start_line: s_idx + 1,
                end_line: e_idx + 1,
                content: block_content,
                label: Some(name),
            });
        }

        None
    }

    /// Finds section block starting at \section, \subsection, etc. up to next section or end.
    fn find_enclosing_section(lines: &[&str], target_idx: usize) -> Option<ActiveBlock> {
        let section_headers = [
            r"\part",
            r"\chapter",
            r"\section",
            r"\subsection",
            r"\subsubsection",
        ];

        let mut start_idx = None;
        let mut label = None;

        for idx in (0..=target_idx).rev() {
            let line = lines[idx].trim();
            if line.starts_with('%') {
                continue;
            }
            if let Some(sh) = section_headers.iter().find(|sh| line.starts_with(*sh)) {
                start_idx = Some(idx);
                label = Some(sh.trim_start_matches('\\').to_string());
                break;
            }
        }

        let start_idx = start_idx?;

        // Find end: next section header or end of document body
        let mut end_idx = lines.len() - 1;
        for (idx, line) in lines.iter().enumerate().skip(start_idx + 1) {
            let trimmed = line.trim();
            if trimmed.starts_with(r"\end{document}") {
                end_idx = idx.saturating_sub(1);
                break;
            }
            if section_headers.iter().any(|sh| trimmed.starts_with(*sh)) {
                end_idx = idx.saturating_sub(1);
                break;
            }
        }

        let content = lines[start_idx..=end_idx].join("\n");
        Some(ActiveBlock {
            kind: BlockKind::Section,
            start_line: start_idx + 1,
            end_line: end_idx + 1,
            content,
            label,
        })
    }

    /// Finds paragraph block bounded by blank lines.
    fn find_enclosing_paragraph(lines: &[&str], target_idx: usize) -> ActiveBlock {
        let mut start_idx = target_idx;
        while start_idx > 0 && !lines[start_idx - 1].trim().is_empty() {
            start_idx -= 1;
        }

        let mut end_idx = target_idx;
        while end_idx + 1 < lines.len() && !lines[end_idx + 1].trim().is_empty() {
            end_idx += 1;
        }

        let content = lines[start_idx..=end_idx].join("\n");
        ActiveBlock {
            kind: BlockKind::Paragraph,
            start_line: start_idx + 1,
            end_line: end_idx + 1,
            content,
            label: None,
        }
    }

    /// Wraps the extracted block into a standalone compilable document using precompiled format.
    pub fn build_focus_document(active_block: &ActiveBlock) -> String {
        let content = active_block.content.trim();
        // If block already includes \begin{document}, use as is
        if content.contains(r"\begin{document}") {
            content.to_string()
        } else {
            format!("\\begin{{document}}\n{}\n\\end{{document}}\n", content)
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_find_enclosing_environment() {
        let tex = r#"\documentclass{article}
\begin{document}
Intro text here.

\begin{tikzpicture}
  \draw (0,0) -- (1,1);
\end{tikzpicture}

After tikz.
\end{document}
"#;
        // Cursor on line 6 (inside tikzpicture)
        let block = BlockScanner::scan_active_block(tex, 6);
        assert_eq!(block.kind, BlockKind::Environment);
        assert_eq!(block.label.as_deref(), Some("tikzpicture"));
        assert_eq!(block.start_line, 5);
        assert_eq!(block.end_line, 7);
        assert!(block.content.contains(r"\draw (0,0) -- (1,1);"));

        let focus_doc = BlockScanner::build_focus_document(&block);
        assert!(focus_doc.starts_with(r"\begin{document}"));
        assert!(focus_doc.ends_with("\\end{document}\n"));
    }

    #[test]
    fn test_find_enclosing_section() {
        let tex = r#"\documentclass{article}
\begin{document}
\section{First Section}
Content of first.

\section{Second Section}
Content of second. Cursor is here.
More content.

\end{document}
"#;
        let block = BlockScanner::scan_active_block(tex, 8);
        assert_eq!(block.kind, BlockKind::Section);
        assert_eq!(block.label.as_deref(), Some("section"));
        assert!(block.content.contains("Content of second."));
        assert!(!block.content.contains("First Section"));
    }
}
