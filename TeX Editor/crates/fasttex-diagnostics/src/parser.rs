use crate::types::{DiagnosticCategory, DiagnosticReport, DiagnosticSeverity, LatexDiagnostic};
use regex::Regex;
use std::path::PathBuf;

/// Fast stream and buffer parser for TeX output logs.
pub struct LogParser {
    file_line_error_re: Regex,
    line_number_re: Regex,
    box_warning_re: Regex,
    latex_warning_ref_re: Regex,
    latex_warning_cite_re: Regex,
    missing_file_re: Regex,
    page_count_re: Regex,
    output_written_re: Regex,
    wrapped_page_re: Regex,
}

impl Default for LogParser {
    fn default() -> Self {
        Self::new()
    }
}

impl LogParser {
    pub fn new() -> Self {
        Self {
            // Matches: ./main.tex:42: Undefined control sequence.
            // or c:/Users/me/My Book/chapters/bài 1.tex:7: Missing $ inserted.
            file_line_error_re: Regex::new(r#"^((?:[a-zA-Z]:[\\/])?[^:]+?\.[a-zA-Z0-9]+):(\d+):\s*(.*)$"#).unwrap(),
            // Matches: l.42 \somecommand
            line_number_re: Regex::new(r#"^l\.(\d+)\s*(.*)$"#).unwrap(),
            // Matches: Overfull \hbox (12.34pt too wide) in paragraph at lines 45--50
            // or Underfull \vbox (badness 10000) has occurred while \output is active
            box_warning_re: Regex::new(r#"^(Overfull|Underfull)\s+\\([hv]box)\s+\((.*?)\)(?:.*?(?:at lines\s+(\d+)--(\d+)|line\s+(\d+)))?"#).unwrap(),
            // Matches: LaTeX Warning: Reference 'fig:foo' on page 2 undefined on input line 88.
            latex_warning_ref_re: Regex::new(r#"LaTeX Warning:\s+Reference\s+[`'"]?([^`'"]+)[`'"]?\s+on page\s+(\d+)\s+undefined on input line\s+(\d+)"#).unwrap(),
            // Matches: LaTeX Warning: Citation 'bar' on page 3 undefined on input line 99.
            latex_warning_cite_re: Regex::new(r#"LaTeX Warning:\s+Citation\s+[`'"]?([^`'"]+)[`'"]?\s+on page\s+(\d+)\s+undefined on input line\s+(\d+)"#).unwrap(),
            // Matches: ! LaTeX Error: File 'foo.sty' not found.
            missing_file_re: Regex::new(r#"(?:! LaTeX Error:\s+)?File\s+[`'"]([^`'"]+)['`"]\s+not found"#).unwrap(),
            // Matches: Output written on main.pdf (3 pages, 12345 bytes) or "D:/path with spaces/main.pdf" (5 pages...)
            output_written_re: Regex::new(r#"Output written on\s+("?[^()]+?"?)\s+\((\d+)\s+pages?"#).unwrap(),
            wrapped_page_re: Regex::new(r#"\((\d+)\s+pages?,\s+\d+\s+bytes\)"#).unwrap(),
            page_count_re: Regex::new(r#"\[(\d+)\]"#).unwrap(),
        }
    }

    /// Parse log from an in-memory string.
    pub fn parse_str(&self, content: &str) -> DiagnosticReport {
        let lines: Vec<&str> = content.lines().collect();
        self.parse_lines(&lines)
    }

    /// Parse log lines into a structured DiagnosticReport.
    pub fn parse_lines(&self, lines: &[&str]) -> DiagnosticReport {
        let mut report = DiagnosticReport::default();
        let mut file_stack: Vec<PathBuf> = Vec::new();
        let mut i = 0;

        while i < lines.len() {
            let raw_line = lines[i].trim_end();

            // Check rerun condition
            if raw_line.contains("Rerun to get cross-references right")
                || raw_line.contains("Label(s) may have changed. Rerun")
                || raw_line.contains("Please (re)run Biber")
                || raw_line.contains("Rerun LaTeX")
            {
                report.needs_rerun = true;
            }

            // Check for output written: "Output written on output.pdf (5 pages, ...)"
            // TeX limits line width to ~80 chars, so long paths often wrap before (N pages, M bytes).
            let mut output_line = raw_line.to_string();
            if raw_line.contains("Output written on") && !raw_line.contains("page") && i + 1 < lines.len() {
                output_line.push(' ');
                output_line.push_str(lines[i + 1].trim());
            }

            if let Some(caps) = self.output_written_re.captures(&output_line) {
                if let Some(out_name) = caps.get(1) {
                    let clean_name = out_name.as_str().trim_matches('"').trim();
                    report.output_file = Some(clean_name.to_string());
                }
                if let Some(pages) = caps.get(2) {
                    if let Ok(p) = pages.as_str().parse::<usize>() {
                        report.page_count = Some(p);
                    }
                }
            } else if let Some(caps) = self.wrapped_page_re.captures(raw_line) {
                if let Some(pages) = caps.get(1) {
                    if let Ok(p) = pages.as_str().parse::<usize>() {
                        report.page_count = Some(p);
                    }
                }
            }

            // Track file inclusion stack via parentheses: (path/to/file.tex ... )
            self.update_file_stack(raw_line, &mut file_stack);
            let current_file = file_stack.last().cloned();

            // 1. Check for -file-line-error: "filename.tex:123: Message"
            if let Some(caps) = self.file_line_error_re.captures(raw_line) {
                let file_path = PathBuf::from(caps.get(1).unwrap().as_str());
                let line_num: usize = caps.get(2).unwrap().as_str().parse().unwrap_or(0);
                let message = caps.get(3).unwrap().as_str().to_string();

                let mut diag = LatexDiagnostic::new(
                    DiagnosticSeverity::Error,
                    DiagnosticCategory::SyntaxError,
                    message.clone(),
                )
                .with_location(Some(file_path), Some(line_num));

                // Check for snippet following: "l.123 \command"
                if i + 1 < lines.len() {
                    let next_line = lines[i + 1].trim_end();
                    if let Some(scaps) = self.line_number_re.captures(next_line) {
                        let snippet = scaps.get(2).unwrap().as_str();
                        diag = diag.with_snippet(snippet);
                        i += 1;
                    }
                }

                // Enrich if missing package or file
                if let Some(mcaps) = self.missing_file_re.captures(&message) {
                    let missing = mcaps.get(1).unwrap().as_str();
                    let base_pkg = missing.strip_suffix(".sty").unwrap_or(missing);
                    let ctan_pkg = match base_pkg {
                        "tikz" => "pgf",
                        other => other,
                    };
                    diag.category = DiagnosticCategory::MissingPackage;
                    diag.help = Some(format!(
                        "File '{}' not found. If this is a CTAN package, try: tlmgr install {}",
                        missing,
                        ctan_pkg
                    ));
                }

                report.diagnostics.push(diag);
                i += 1;
                continue;
            }

            // 2. Check for traditional TeX error: "! Error message"
            if raw_line.starts_with('!') {
                let error_msg = raw_line.trim_start_matches('!').trim().to_string();
                let mut error_line: Option<usize> = None;
                let mut snippet: Option<String> = None;

                // Look ahead for "l.<num> <context>"
                let mut j = i + 1;
                while j < lines.len() && j <= i + 5 {
                    let ahead = lines[j].trim_end();
                    if let Some(lcaps) = self.line_number_re.captures(ahead) {
                        error_line = lcaps.get(1).unwrap().as_str().parse().ok();
                        snippet = Some(lcaps.get(2).unwrap().as_str().to_string());
                        break;
                    }
                    if ahead.starts_with('!') {
                        break;
                    }
                    j += 1;
                }

                let mut diag = LatexDiagnostic::new(
                    DiagnosticSeverity::Error,
                    DiagnosticCategory::SyntaxError,
                    error_msg.clone(),
                )
                .with_location(current_file.clone(), error_line);

                if let Some(s) = snippet {
                    diag = diag.with_snippet(s);
                }

                if let Some(mcaps) = self.missing_file_re.captures(&error_msg) {
                    let missing = mcaps.get(1).unwrap().as_str();
                    let base_pkg = missing.strip_suffix(".sty").unwrap_or(missing);
                    let ctan_pkg = match base_pkg {
                        "tikz" => "pgf",
                        other => other,
                    };
                    diag.category = DiagnosticCategory::MissingPackage;
                    diag.help = Some(format!(
                        "LaTeX package or file '{}' missing. Install via: tlmgr install {}",
                        missing,
                        ctan_pkg
                    ));
                }

                report.diagnostics.push(diag);
                i += 1;
                continue;
            }

            // 3. Check for Overfull / Underfull box warnings
            if let Some(caps) = self.box_warning_re.captures(raw_line) {
                let box_type = caps.get(2).unwrap().as_str();
                let details = caps.get(3).unwrap().as_str();
                let start_line: Option<usize> = caps
                    .get(4)
                    .or_else(|| caps.get(6))
                    .and_then(|m| m.as_str().parse().ok());

                let diag = LatexDiagnostic::new(
                    DiagnosticSeverity::Warning,
                    DiagnosticCategory::BoxWarning,
                    format!("{} \\{} ({})", caps.get(1).unwrap().as_str(), box_type, details),
                )
                .with_location(current_file.clone(), start_line)
                .with_help("Adjust spacing, linebreaks, or use \\sloppy / microtype.");

                report.diagnostics.push(diag);
                i += 1;
                continue;
            }

            // 4. Undefined reference warning
            if let Some(caps) = self.latex_warning_ref_re.captures(raw_line) {
                let ref_id = caps.get(1).unwrap().as_str();
                let page: Option<usize> = caps.get(2).and_then(|m| m.as_str().parse().ok());
                let line_num: Option<usize> = caps.get(3).and_then(|m| m.as_str().parse().ok());

                let diag = LatexDiagnostic::new(
                    DiagnosticSeverity::Warning,
                    DiagnosticCategory::UndefinedReference,
                    format!("Undefined reference '{}' on page {}", ref_id, page.unwrap_or(1)),
                )
                .with_location(current_file.clone(), line_num)
                .with_help(format!("Ensure \\label{{{}}} exists and compile multiple passes.", ref_id));

                report.diagnostics.push(diag);
                report.needs_rerun = true;
                i += 1;
                continue;
            }

            // 5. Undefined citation warning
            if let Some(caps) = self.latex_warning_cite_re.captures(raw_line) {
                let cite_key = caps.get(1).unwrap().as_str();
                let line_num: Option<usize> = caps.get(3).and_then(|m| m.as_str().parse().ok());

                let diag = LatexDiagnostic::new(
                    DiagnosticSeverity::Warning,
                    DiagnosticCategory::UndefinedCitation,
                    format!("Citation '{}' undefined", cite_key),
                )
                .with_location(current_file.clone(), line_num)
                .with_help(format!("Check bibliography database for key '{}' and run bibtex/biber.", cite_key));

                report.diagnostics.push(diag);
                report.needs_rerun = true;
                i += 1;
                continue;
            }

            // 6. Generic LaTeX Warning
            if raw_line.contains("LaTeX Warning:") {
                let msg = raw_line.trim().to_string();
                let diag = LatexDiagnostic::new(
                    DiagnosticSeverity::Warning,
                    DiagnosticCategory::Generic,
                    msg,
                )
                .with_location(current_file.clone(), None);

                report.diagnostics.push(diag);
                i += 1;
                continue;
            }

            // 7. Page indicators: e.g. [1] [2] [3]
            for pcaps in self.page_count_re.captures_iter(raw_line) {
                if let Some(p) = pcaps.get(1).and_then(|m| m.as_str().parse::<usize>().ok()) {
                    let cur = report.page_count.unwrap_or(0);
                    if p > cur {
                        report.page_count = Some(p);
                    }
                }
            }

            i += 1;
        }

        report
    }

    /// Heuristic to maintain active filename by tracking open parenthesis `(./subfile.tex`.
    fn update_file_stack(&self, line: &str, stack: &mut Vec<PathBuf>) {
        let mut chars = line.chars().peekable();
        while let Some(ch) = chars.next() {
            if ch == '(' {
                // Potential file start
                let mut token = String::new();
                while let Some(&next) = chars.peek() {
                    if next.is_whitespace() || next == '(' || next == ')' || next == '[' || next == ']' {
                        break;
                    }
                    token.push(chars.next().unwrap());
                }

                if (token.ends_with(".tex")
                    || token.ends_with(".sty")
                    || token.ends_with(".cls")
                    || token.ends_with(".def")
                    || token.ends_with(".aux"))
                    && !token.contains(" ")
                {
                    stack.push(PathBuf::from(token));
                }
            } else if ch == ')' && !stack.is_empty() {
                stack.pop();
            }
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::path::Path;

    #[test]
    fn test_parse_file_line_error() {
        let log = r#"
This is pdfTeX, Version 3.141592653-2.6-1.40.25 (TeX Live 2025)
./main.tex:42: Undefined control sequence.
l.42 \unknowncommand
                    {argument}
Output written on main.pdf (1 page, 1234 bytes).
"#;
        let parser = LogParser::new();
        let report = parser.parse_str(log);

        assert!(report.has_errors());
        assert_eq!(report.diagnostics.len(), 1);
        let d = &report.diagnostics[0];
        assert_eq!(d.severity, DiagnosticSeverity::Error);
        assert_eq!(d.file.as_ref().unwrap(), Path::new("./main.tex"));
        assert_eq!(d.line, Some(42));
        assert_eq!(d.message, "Undefined control sequence.");
        assert_eq!(d.context_snippet.as_deref(), Some("\\unknowncommand"));
        assert_eq!(report.page_count, Some(1));
        assert_eq!(report.output_file.as_deref(), Some("main.pdf"));
    }

    #[test]
    fn test_parse_windows_absolute_paths() {
        let log = "c:/Users/me/Thư mục có dấu cách/chapters/bài 1.tex:7: Missing $ inserted.\n\
                   l.7 a^\n\
                   D:\\Books\\main.tex:12: Undefined control sequence.\n";
        let report = LogParser::new().parse_str(log);

        assert_eq!(report.errors().count(), 2);
        let first = &report.diagnostics[0];
        assert_eq!(first.file.as_ref().unwrap(), Path::new("c:/Users/me/Thư mục có dấu cách/chapters/bài 1.tex"));
        assert_eq!(first.line, Some(7));
        assert_eq!(first.message, "Missing $ inserted.");
        let second = &report.diagnostics[1];
        assert_eq!(second.file.as_ref().unwrap(), Path::new("D:\\Books\\main.tex"));
        assert_eq!(second.line, Some(12));
    }

    #[test]
    fn test_parse_missing_package() {
        let log = r#"
! LaTeX Error: File 'tikz.sty' not found.
Type X to quit or <RETURN> to proceed
l.5 \usepackage
               {tikz}
"#;
        let parser = LogParser::new();
        let report = parser.parse_str(log);

        assert!(report.has_errors());
        let d = &report.diagnostics[0];
        assert_eq!(d.category, DiagnosticCategory::MissingPackage);
        assert!(d.help.as_ref().unwrap().contains("tlmgr install pgf"));
    }

    #[test]
    fn test_parse_box_and_rerun_warnings() {
        let log = r#"
Overfull \hbox (14.28172pt too wide) in paragraph at lines 15--22
LaTeX Warning: Reference 'fig:result' on page 2 undefined on input line 88.
LaTeX Warning: Label(s) may have changed. Rerun to get cross-references right.
"#;
        let parser = LogParser::new();
        let report = parser.parse_str(log);

        assert!(!report.has_errors());
        assert!(report.needs_rerun);
        assert_eq!(report.diagnostics.len(), 3);
        assert_eq!(report.diagnostics[0].category, DiagnosticCategory::BoxWarning);
        assert_eq!(report.diagnostics[1].category, DiagnosticCategory::UndefinedReference);
        assert_eq!(report.diagnostics[1].line, Some(88));
    }
}

