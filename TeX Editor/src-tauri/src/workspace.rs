//! Workspace folders and starter templates for FastTeX Studio projects.

use std::collections::HashMap;
use std::path::PathBuf;

pub fn get_default_workspace_dir(project_id: &str) -> PathBuf {
    if let Some(userprofile) = std::env::var_os("USERPROFILE") {
        PathBuf::from(userprofile)
            .join(".fasttex")
            .join("workspaces")
            .join(project_id)
    } else if let Some(home) = std::env::var_os("HOME") {
        PathBuf::from(home)
            .join(".fasttex")
            .join("workspaces")
            .join(project_id)
    } else {
        std::env::current_dir()
            .unwrap_or_default()
            .join(".fasttex")
            .join("workspaces")
            .join(project_id)
    }
}

/// Generates template files for a newly created project.
pub fn get_template_files(template: &str, project_name: &str) -> (HashMap<String, String>, String) {
    let mut files = HashMap::new();
    let primary_file = "document.tex".to_string();

    match template {
        "report" => {
            let doc = format!(
                r#"\documentclass{{report}}
\usepackage[utf8]{{inputenc}}
\usepackage[utf8]{{vietnam}}
\usepackage{{amsmath,amssymb}}
\usepackage{{tcolorbox}}
\usepackage{{tikz}}
\usepackage{{fastcolors}}

\title{{{}}}
\author{{FastTeX Architect}}
\date{{\today}}

\newcommand{{\differential}}{{\mathrm{{d}}}}

\begin{{document}}
\maketitle
\tableofcontents

\include{{chapter1}}
\include{{chapter2}}

\end{{document}}
"#,
                project_name
            );

            let ch1 = r#"\chapter{Tổng Quan & Kiến Trúc Dự Án}

\section{Lưu Trữ Trong Cơ Sở Dữ Liệu SQLite}
Dự án này được lưu trữ trực tiếp, an toàn trong CSDL SQLite của FastTeX Studio thay vì rời rạc ngoài ổ đĩa.
Mọi tệp tin, công thức toán và mã nguồn đều được quản lý tập trung và tự động đồng bộ.

\begin{equation}
\label{eq:einstein}
E = m c^2
\end{equation}

\section{Hộp Định Lý Nổi Bật}
\begin{tcolorbox}[colback=indigo!5!white,colframe=indigo!75!black,title=Định lý bảo toàn cấu trúc]
Toàn bộ các tệp liên kết qua \texttt{\textbackslash include} và \texttt{\textbackslash input} được đồng bộ trong suốt và tự động biên dịch siêu tốc.
\end{tcolorbox}
"#;

            let ch2 = r#"\chapter{Thử Nghiệm & Đồ Họa TikZ}

\section{Sơ đồ minh họa TikZ}
\begin{tikzpicture}[scale=1.2]
  \draw[thick, fill=indigo!20, rounded corners=6pt] (0,0) rectangle (4,2.5);
  \node at (2,1.25) {\textbf{FastTeX SQLite Engine}};
\end{tikzpicture}

\section{Công thức Tích phân Cauchy}
\begin{equation}
f(a) = \frac{1}{2\pi i} \oint_\gamma \frac{f(z)}{z - a} \differential z
\end{equation}
"#;

            files.insert("document.tex".to_string(), doc);
            files.insert("chapter1.tex".to_string(), ch1.to_string());
            files.insert("chapter2.tex".to_string(), ch2.to_string());
        }

        "article" => {
            let doc = format!(
                r#"\documentclass[11pt,a4paper]{{article}}
\usepackage[utf8]{{inputenc}}
\usepackage[utf8]{{vietnam}}
\usepackage{{amsmath,amssymb}}
\usepackage{{geometry}}
\geometry{{a4paper, margin=1in}}
\usepackage{{fastcolors}}

\title{{{}}}
\author{{Tác Giả Nghiên Cứu}}
\date{{\today}}

\begin{{document}}
\maketitle

\begin{{abstract}}
Tóm tắt nội dung bài báo khoa học. Nghiên cứu trình bày phương pháp biên dịch tài liệu LaTeX tối ưu hóa tốc độ với bộ nhớ đệm định dạng (.fmt) và cơ sở dữ liệu SQLite nhúng.
\end{{abstract}}

\section{{Giới Thiệu}}
Nội dung phần mở đầu giới thiệu bài báo...

\section{{Phương Pháp Nghiên Cứu}}
Mô hình toán học được biểu diễn theo hệ phương trình sau:
\begin{{equation}}
f(x) = \sum_{{n=0}}^{{\infty}} \frac{{f^{{(n)}}(a)}}{{n!}} (x - a)^n
\end{{equation}}

\section{{Kết Luận}}
Bài báo đã chứng minh tính hiệu quả và an toàn của việc quản lý tài liệu trong CSDL SQLite.

\end{{document}}
"#,
                project_name
            );
            files.insert("document.tex".to_string(), doc);
        }

        "beamer" => {
            let doc = format!(
                r#"\documentclass{{beamer}}
\usepackage[utf8]{{inputenc}}
\usepackage[utf8]{{vietnam}}
\usepackage{{amsmath,amssymb}}
\usetheme{{Madrid}}
\usecolortheme{{default}}

\title{{{}}}
\subtitle{{Báo Cáo Thuyết Trình Khoa Học}}
\author{{Người Trình Bày}}
\date{{\today}}

\begin{{document}}

\begin{{frame}}
  \titlepage
\end{{frame}}

\begin{{frame}}{{Mục Lục}}
  \tableofcontents
\end{{frame}}

\section{{Tổng Quan}}
\begin{{frame}}{{Tổng Quan Đề Tài}}
  \begin{{itemize}}
    \item Quản lý dự án toàn vẹn trong CSDL SQLite.
    \item Tốc độ biên dịch tức thời với định dạng bộ nhớ .fmt.
    \item Hỗ trợ chuyển đổi linh hoạt giữa các bài thuyết trình.
  \end{{itemize}}
\end{{frame}}

\section{{Kết Quả}}
\begin{{frame}}{{Khung Đánh Giá}}
  \begin{{block}}{{Điểm Sáng Công Nghệ}}
    FastTeX Turbo Studio kết hợp sức mạnh native Rust cùng giao diện React trực quan.
  \end{{block}}
\end{{frame}}

\begin{{frame}}
  \centering
  \Huge \textbf{{Xin Chân Thành Cảm Ơn!}}
\end{{frame}}

\end{{document}}
"#,
                project_name
            );
            files.insert("document.tex".to_string(), doc);
        }

        _ => {
            // Blank minimal document
            let doc = format!(
                r#"\documentclass{{article}}
\usepackage[utf8]{{inputenc}}
\usepackage[utf8]{{vietnam}}

\title{{{}}}
\author{{Tác Giả}}
\date{{\today}}

\begin{{document}}
\maketitle

\section{{Bắt Đầu}}
Dự án trống đã sẵn sàng để bạn soạn thảo tài liệu.

\end{{document}}
"#,
                project_name
            );
            files.insert("document.tex".to_string(), doc);
        }
    }

    (files, primary_file)
}
