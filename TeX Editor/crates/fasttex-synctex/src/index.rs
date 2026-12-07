use crate::parser::{is_gzip_header, normalize_path_key, parse_record_line};
use crate::types::{SourceLocation, SyncPoint, SyncRecord, SyncTexError};
use flate2::read::GzDecoder;
use rustc_hash::FxHashMap;
use std::fs::File;
use std::io::Read;
use std::path::{Path, PathBuf};

/// Bidirectional spatial coordinate index for a compiled LaTeX document.
#[derive(Debug, Clone, Default)]
pub struct SyncIndex {
    /// Maps input file tag -> file path
    pub inputs: FxHashMap<u32, PathBuf>,
    /// Normalized path -> tag
    pub input_tags: FxHashMap<String, u32>,
    /// Forward index: (tag, line) -> list of record indices
    pub line_index: FxHashMap<(u32, usize), Vec<SyncRecord>>,
    /// Inverse index per page: page -> list of records
    pub page_records: FxHashMap<u32, Vec<SyncRecord>>,
    pub unit: f64,
    pub magnification: f64,
    pub x_offset: f64,
    pub y_offset: f64,
}

impl std::str::FromStr for SyncIndex {
    type Err = SyncTexError;

    fn from_str(s: &str) -> Result<Self, Self::Err> {
        Self::from_str(s)
    }
}

impl SyncIndex {
    /// Load and decompress from a `.synctex.gz` or uncompressed `.synctex` file.
    pub fn from_file(path: impl AsRef<Path>) -> Result<Self, SyncTexError> {
        let path = path.as_ref();
        let mut file = File::open(path)?;
        let mut buffer = Vec::new();
        file.read_to_end(&mut buffer)?;

        if path.extension().and_then(|s| s.to_str()) == Some("gz") || is_gzip_header(&buffer) {
            Self::from_gz_bytes(&buffer)
        } else {
            let content = String::from_utf8(buffer)
                .map_err(|e| SyncTexError::Malformed(format!("UTF-8 decode error: {}", e)))?;
            Self::from_str(&content)
        }
    }

    /// Decompress gzip bytes directly in memory.
    pub fn from_gz_bytes(bytes: &[u8]) -> Result<Self, SyncTexError> {
        let mut decoder = GzDecoder::new(bytes);
        let mut text = String::new();
        decoder
            .read_to_string(&mut text)
            .map_err(|e| SyncTexError::Decompress(e.to_string()))?;
        Self::from_str(&text)
    }

    /// Parse raw SyncTeX text into spatial index.
    #[allow(clippy::should_implement_trait)]
    pub fn from_str(content: &str) -> Result<Self, SyncTexError> {
        let mut index = SyncIndex {
            unit: 1.0,
            magnification: 1000.0,
            x_offset: 0.0,
            y_offset: 0.0,
            ..Default::default()
        };

        let mut current_page: Option<u32> = None;
        let mut in_content = false;

        for line in content.lines() {
            let line = line.trim();
            if line.is_empty() {
                continue;
            }

            if !in_content {
                if let Some(rest) = line.strip_prefix("Input:") {
                    // Format: Input:<tag>:<path>
                    if let Some((tag_str, path_str)) = rest.split_once(':') {
                        if let Ok(tag) = tag_str.trim().parse::<u32>() {
                            let p = PathBuf::from(path_str.trim());
                            let normalized = normalize_path_key(&p);
                            index.inputs.insert(tag, p);
                            index.input_tags.insert(normalized, tag);
                        }
                    }
                    continue;
                }

                if let Some(rest) = line.strip_prefix("Magnification:") {
                    if let Ok(m) = rest.trim().parse::<f64>() {
                        index.magnification = m;
                    }
                    continue;
                }

                if let Some(rest) = line.strip_prefix("Unit:") {
                    if let Ok(u) = rest.trim().parse::<f64>() {
                        index.unit = u;
                    }
                    continue;
                }

                if let Some(rest) = line.strip_prefix("X Offset:") {
                    if let Ok(x) = rest.trim().parse::<f64>() {
                        index.x_offset = x;
                    }
                    continue;
                }

                if let Some(rest) = line.strip_prefix("Y Offset:") {
                    if let Ok(y) = rest.trim().parse::<f64>() {
                        index.y_offset = y;
                    }
                    continue;
                }

                if line.starts_with("Content:") {
                    in_content = true;
                    continue;
                }
            }

            // Inside content section
            if let Some(rest) = line.strip_prefix('{') {
                // Page open: {1
                if let Ok(p) = rest.trim().parse::<u32>() {
                    current_page = Some(p);
                }
                continue;
            }

            if line.starts_with('}') {
                // Page close: }1
                current_page = None;
                continue;
            }

            let Some(page) = current_page else {
                continue;
            };

            // Parse box or leaf records
            // Types: [ ( h v k x g $
            let first_char = line.chars().next().unwrap_or(' ');
            if matches!(first_char, '[' | '(' | 'h' | 'v' | 'k' | 'x' | 'g' | '$') {
                if let Some(rec) = parse_record_line(&line[1..], page, &index) {
                    index
                        .line_index
                        .entry((rec.tag, rec.line))
                        .or_default()
                        .push(rec);
                    index.page_records.entry(page).or_default().push(rec);
                }
            }
        }

        Ok(index)
    }

    /// Forward Search: Map `(file_path, line, col)` to PDF coordinate `(page, x, y, width, height)`.
    pub fn forward_search(
        &self,
        file_path: impl AsRef<Path>,
        line: usize,
        column: Option<usize>,
    ) -> Option<SyncPoint> {
        let tag = self.resolve_tag(file_path.as_ref())?;

        // 1. Try exact line match
        if let Some(records) = self.line_index.get(&(tag, line)) {
            if let Some(sp) = pick_best_forward_match(records, column) {
                return Some(sp);
            }
        }

        // 2. Proximity search: check line - 1, line + 1, up to line +/- 5
        for delta in 1..=5 {
            if line > delta {
                if let Some(records) = self.line_index.get(&(tag, line - delta)) {
                    if let Some(sp) = pick_best_forward_match(records, column) {
                        return Some(sp);
                    }
                }
            }
            if let Some(records) = self.line_index.get(&(tag, line + delta)) {
                if let Some(sp) = pick_best_forward_match(records, column) {
                    return Some(sp);
                }
            }
        }

        None
    }

    /// Inverse Search: Map PDF click coordinate `(page, x, y)` to LaTeX `(file, line, column)`.
    pub fn inverse_search(&self, page: u32, px: f64, py: f64) -> Option<SourceLocation> {
        let records = self.page_records.get(&page)?;
        if records.is_empty() {
            return None;
        }

        // First pass: find records whose bounding box contains (px, py)
        let containing: Vec<&SyncRecord> = records.iter().filter(|r| r.contains(px, py)).collect();

        let chosen = if !containing.is_empty() {
            // Find the one with smallest area or closest center
            containing
                .into_iter()
                .min_by(|a, b| {
                    let dist_a = a.distance_squared(px, py);
                    let dist_b = b.distance_squared(px, py);
                    dist_a.partial_cmp(&dist_b).unwrap_or(std::cmp::Ordering::Equal)
                })
        } else {
            // Nearest Euclidean distance fallback
            records
                .iter()
                .min_by(|a, b| {
                    let dist_a = a.distance_squared(px, py);
                    let dist_b = b.distance_squared(px, py);
                    dist_a.partial_cmp(&dist_b).unwrap_or(std::cmp::Ordering::Equal)
                })
        }?;

        let file = self.inputs.get(&chosen.tag)?.clone();
        Some(SourceLocation {
            file,
            line: chosen.line,
            column: chosen.column,
        })
    }

    fn resolve_tag(&self, path: &Path) -> Option<u32> {
        let norm = normalize_path_key(path);
        if let Some(&tag) = self.input_tags.get(&norm) {
            return Some(tag);
        }

        // Fallback: match by file_name (e.g. main.tex)
        if let Some(file_name) = path.file_name().and_then(|s| s.to_str()) {
            let lower_name = file_name.to_lowercase();
            for (tag, orig) in &self.inputs {
                if let Some(oname) = orig.file_name().and_then(|s| s.to_str()) {
                    if oname.to_lowercase() == lower_name {
                        return Some(*tag);
                    }
                }
            }
        }

        None
    }
}

fn pick_best_forward_match(records: &[SyncRecord], column: Option<usize>) -> Option<SyncPoint> {
    if records.is_empty() {
        return None;
    }

    let rec = if let Some(target_col) = column {
        records
            .iter()
            .min_by_key(|r| {
                let col = r.column.unwrap_or(1);
                (col as isize - target_col as isize).abs()
            })
            .unwrap_or(&records[0])
    } else {
        &records[0]
    };

    Some(SyncPoint {
        page: rec.page,
        x: rec.x,
        y: rec.y,
        width: rec.width.max(10.0),
        height: rec.height.max(10.0),
    })
}

/// Parses SyncTeX record line:
/// Examples:
/// `1,42:123456,654321:50000,10000,0`
/// `1,42,5:123456,654321:50000,10000`
#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_synctex_parse_and_search() {
        let sample = r#"SyncTeX Version:1
Input:1:d:/project/main.tex
Input:2:d:/project/chapter1.tex
Output:pdf
Magnification:1000
Unit:1
X Offset:0
Y Offset:0
Content:
!123
{1
[1,10:655360,1310720:655360,655360,0
(1,10,5:655360,1310720:327680,655360,0
k1,11:655360,1966080:655360
)
]
}1
Postamble:
Count:1
"#;

        let index = SyncIndex::from_str(sample).expect("failed to parse sample");
        assert_eq!(index.inputs.len(), 2);

        // Forward search line 10
        let pt = index.forward_search(Path::new("d:/project/main.tex"), 10, None);
        assert!(pt.is_some());
        let pt = pt.unwrap();
        assert_eq!(pt.page, 1);
        assert!((pt.x - 10.0).abs() < 1e-4);
        assert!((pt.y - 20.0).abs() < 1e-4);

        // Inverse search near (12.0, 20.0) on page 1
        let loc = index.inverse_search(1, 12.0, 20.0);
        assert!(loc.is_some());
        let loc = loc.unwrap();
        assert_eq!(loc.file, PathBuf::from("d:/project/main.tex"));
        assert_eq!(loc.line, 10);
    }
}

