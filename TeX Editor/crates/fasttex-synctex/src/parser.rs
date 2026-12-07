use crate::index::SyncIndex;
use crate::types::SyncRecord;
use std::path::Path;

pub(crate) fn parse_record_line(content: &str, page: u32, index: &SyncIndex) -> Option<SyncRecord> {
    let mut parts = content.split(':');
    let source_part = parts.next()?;
    let coord_part = parts.next()?;
    let dim_part = parts.next();

    // Source part: <tag>,<line>[,<col>]
    let mut src_parts = source_part.split(',');
    let tag: u32 = src_parts.next()?.trim().parse().ok()?;
    let line: usize = src_parts.next()?.trim().parse().ok()?;
    let column: Option<usize> = src_parts.next().and_then(|s| s.trim().parse().ok());

    // Coordinate part: <x>,<y>
    let mut coord_split = coord_part.split(',');
    let raw_x: f64 = coord_split.next()?.trim().parse().ok()?;
    let raw_y: f64 = coord_split.next()?.trim().parse().ok()?;

    // Dimension part: <width>,<height>[,<depth>]
    let (raw_w, raw_h) = if let Some(dim) = dim_part {
        let mut dim_split = dim.split(',');
        let w = dim_split.next().and_then(|s| s.trim().parse::<f64>().ok()).unwrap_or(0.0);
        let h = dim_split.next().and_then(|s| s.trim().parse::<f64>().ok()).unwrap_or(0.0);
        (w, h)
    } else {
        (0.0, 0.0)
    };

    // Scaled points conversion: 1 pt = 65536 sp
    let scale = (index.unit / 65536.0) / (index.magnification / 1000.0);
    let x = (raw_x * scale) + index.x_offset;
    let y = (raw_y * scale) + index.y_offset;
    let width = (raw_w * scale).abs();
    let height = (raw_h * scale).abs();

    Some(SyncRecord {
        tag,
        line,
        column,
        page,
        x,
        y,
        width,
        height,
    })
}

pub(crate) fn normalize_path_key(path: &Path) -> String {
    let s = path.to_string_lossy().to_string();
    s.replace('\\', "/").to_lowercase()
}

pub(crate) fn is_gzip_header(bytes: &[u8]) -> bool {
    bytes.len() >= 2 && bytes[0] == 0x1f && bytes[1] == 0x8b
}

