import type { DocumentCategory } from '../../types/theme';

export const PAPER_CATEGORY: DocumentCategory = {
  id: 'paper',
  name: 'Bài Báo & Luận Văn',
  subtitle: 'Nghiên cứu khoa học, bài báo ISI/IEEE, khóa luận tốt nghiệp',
  iconName: 'FileText',
  description: 'Chuẩn format hội nghị quốc tế, tạp chí 2 cột, tóm tắt abstract và danh mục tài liệu tham khảo chuẩn mực.',
  styles: [
    {
      id: 'paper-ieee',
      categoryId: 'paper',
      name: 'Tạp Chí 2 Cột Quốc Tế',
      englishName: 'IEEE / ACM Two-Column',
      badge: 'IEEE STANDARD',
      primaryColor: '#1E40AF',
      accentColor: '#0891B2',
      fontType: 'serif',
      fontName: 'Times New Roman / Nimbus Roman',
      description: 'Bố cục 2 cột truyền thống của các hội nghị IEEE, ACM, Springer. Tiết kiệm trang và trích dẫn số học chuẩn mực.',
      features: [
        'Định dạng 2 cột song song cân đối tuyệt đối',
        'Khối Tóm tắt (Abstract) in nghiêng đóng khung đầu trang',
        'Hệ thống trích dẫn số [1], [2] khoa học chuẩn xác',
        'Hỗ trợ hình vẽ/bảng biểu tràn 1 hoặc cả 2 cột'
      ],
      documentClass: 'article',
      classOptions: 'journal,twocolumn,10pt',
      themeStyleParam: 'ieee',
      sampleTemplate: `\\documentclass[twocolumn,10pt]{article}
\\usepackage[top=1.8cm,bottom=2.0cm,left=1.5cm,right=1.5cm]{geometry}
\\usepackage[utf8]{inputenc}
\\usepackage[utf8]{vietnam}
\\usepackage{amsmath,amssymb}
\\usepackage{booktabs}
\\usepackage{fastcolors}
\\usepackage[type=paper,style=ieee]{fasttheme}

\\title{Tối Ưu Hóa Tốc Độ Biên Dịch LaTeX Thời Gian Thực \\\\ Dựa Trên Kiến Trúc Bộ Nhớ Bóng \\& Preamble Dumping}

\\author{
\\textbf{Nguyễn Văn An}$^1$, \\quad \\textbf{Trần Thị Bích}$^2$ \\\\[0.5ex]
\\textit{$^{1,2}$Viện Khoa Học Dữ Liệu \\& Trí Tuệ Nhân Tạo, Đại Học Bách Khoa} \\\\[0.5ex]
\\texttt{\\{an.nv, bich.tt\\}@hust.edu.vn}
}
\\date{\\today}

\\begin{document}
\\maketitle

\\begin{abstract}
Độ trễ biên dịch tài liệu khoa học lớn là rào cản lớn nhất đối với tính tương tác trong quá trình nghiên cứu và xuất bản. Bài báo này đề xuất kiến trúc bộ nhớ bóng (Shadow Workspace) kết hợp cơ chế đổ khuôn định dạng tiền xử lý (Preamble Format Dumping) cho bộ máy TeX. Kết quả thực nghiệm cho thấy thời gian phản hồi giữa các lần lưu file giảm từ $1{,}820\\,\\mathrm{ms}$ xuống còn $14{,}8\\,\\mathrm{ms}$, tương đương mức tăng tốc $123\\times$, đồng thời giữ nguyên $100\\%$ độ trung thực của hệ thống phông chữ và trích dẫn khoa học.
\\end{abstract}

\\section{Giới Thiệu}
Trong suốt hơn bốn thập kỷ qua, hệ thống soạn thảo \\LaTeX{} đã khẳng định vị thế chuẩn mực tuyệt đối trong xuất bản học thuật. Tuy nhiên, kiến trúc tuần tự của kpathsea và macro expansion khiến việc tải hàng chục thư viện gói mở rộng trong phần tiền sảnh (preamble) tiêu tốn hơn $80\\%$ tổng thời gian biên dịch...

\\section{Kiến Trúc Thực Nghiệm}
Hệ thống phân tách không gian làm việc thành hai tầng độc lập: tầng dự án người dùng (Project Layer) và tầng bộ nhớ bóng (Shadow Layer). Bộ tạo tiền sảnh tự động kiểm tra chữ ký hàm băm SHA-256 của các chỉ thị \\texttt{\\string\\usepackage}:
\\begin{equation}
\\mathcal{H}_{\\text{preamble}} = \\operatorname{SHA-256}\\Big(\\bigoplus_{i=1}^n \\operatorname{Token}(p_i)\\Big)
\\end{equation}
Khi $\\mathcal{H}_{\\text{preamble}}$ không thay đổi, trình điều khiển trực tiếp nạp tệp \\texttt{.fmt} nhị phân đã lưu trong bộ đệm thay vì nạp lại mã nguồn macro.

\\section{Kết Quả Thực Nghiệm}
Bảng sau so sánh hiệu năng giữa hệ thống truyền thống và kiến trúc đề xuất trên cùng một tập tài liệu kiểm thử gồm 50 trang có công thức toán phức tạp:

\\begin{table}[h]
\\centering
\\small
\\begin{tabular}{lrrr}
\\toprule
\\textbf{Hệ Thống} & \\textbf{Khởi Động} & \\textbf{Lưu Kế Tiếp} & \\textbf{Tăng Tốc} \\\\
\\midrule
Vanilla pdfTeX & $1{,}850\\,\\mathrm{ms}$ & $1{,}820\\,\\mathrm{ms}$ & $1.0\\times$ \\\\
XeLaTeX Engine & $2{,}410\\,\\mathrm{ms}$ & $2{,}380\\,\\mathrm{ms}$ & $0.76\\times$ \\\\
\\textbf{FastTeX Shadow} & $\\mathbf{180}\\,\\mathrm{ms}$ & $\\mathbf{14.8}\\,\\mathrm{ms}$ & $\\mathbf{123.0}\\times$ \\\\
\\bottomrule
\\end{tabular}
\\caption{Đo đạc độ trễ phản hồi biên dịch.}
\\end{table}

\\section{Kết Luận}
Phương pháp giải phóng hoàn toàn sức mạnh biên dịch thời gian thực cho giới nghiên cứu, tạo nền tảng cho thế hệ công cụ viết học thuật tức thì tiếp theo.

\\end{document}`
    },
    {
      id: 'paper-thesis',
      categoryId: 'paper',
      name: 'Luận Văn Đại Học Chuẩn',
      englishName: 'University Master / PhD Monograph',
      badge: 'BỘ GD&ĐT CHUẨN',
      primaryColor: '#002147',
      accentColor: '#059669',
      fontType: 'serif',
      fontName: 'Times New Roman 13pt',
      description: 'Tuân thủ nghiêm ngặt quy định lề gáy 3.5cm, dãn dòng 1.5 của Bộ GD&ĐT cho luận văn Thạc sĩ và Tiến sĩ.',
      features: [
        'Lề gáy sách 3.5cm chuẩn quy cách đóng tập mạ vàng',
        'Cỡ chữ 13pt, dãn dòng 1.5 line spacing',
        'Khung bìa trang nhã kèm lời cam đoan và lời cảm ơn'
      ],
      documentClass: 'report',
      classOptions: 'a4paper,12pt',
      themeStyleParam: 'thesis',
      sampleTemplate: `\\documentclass[a4paper,12pt]{report}
\\usepackage[top=2.0cm,bottom=2.0cm,left=3.5cm,right=2.0cm]{geometry}
\\usepackage[utf8]{inputenc}
\\usepackage[utf8]{vietnam}
\\usepackage{amsmath,amssymb}
\\usepackage{booktabs}
\\usepackage{fastcolors}
\\usepackage[type=paper,style=thesis]{fasttheme}

\\title{\\Huge\\bfseries LUẬN VĂN THẠC SĨ KỸ THUẬT \\\\[1.5ex] \\Large NGHIÊN CỨU VÀ PHÁT TRIỂN HỆ THỐNG BIÊN DỊCH TÀI LIỆU KHOA HỌC HIỆU NĂNG CAO}
\\author{
\\textbf{Học viên:} NGUYỄN VĂN CHUNG \\\\[0.5ex]
\\textbf{Chuyên ngành:} Khoa Học Máy Tính --- Mã số: 8480101 \\\\[0.5ex]
\\textbf{Người hướng dẫn khoa học:} PGS. TS. TRẦN THỊ HỒNG
}
\\date{Hà Nội, Năm 2026}

\\begin{document}
\\maketitle

\\chapter*{LỜI CAM ĐOAN}
\\thispagestyle{plain}
Tôi xin cam đoan đây là công trình nghiên cứu của riêng tôi dưới sự hướng dẫn khoa học của PGS. TS. Trần Thị Hồng. Các số liệu, kết quả trình bày trong luận văn là hoàn toàn trung thực và chưa từng được công bố trong bất kỳ công trình nào khác.
\\par\\vspace{2cm}
\\hfill\\begin{tabular}{c}
\\textbf{Học viên cam đoan}\\\\[2cm]
\\textbf{Nguyễn Văn Chung}
\\end{tabular}

\\tableofcontents

\\chapter{TỔNG QUAN VÀ TÍNH CẤP THIẾT CỦA ĐỀ TÀI}

\\section{Tính cấp thiết của đề tài}
Trong xu thế chuyển đổi số quốc gia và hiện đại hóa công nghệ xuất bản học thuật, nhu cầu tạo lập các báo cáo kỹ thuật và tài liệu toán học chất lượng cao ngày càng trở nên cấp bách...

\\section{Mục tiêu và đối tượng nghiên cứu}
Luận văn tập trung giải quyết các bài toán kỹ thuật cốt lõi:
\\begin{enumerate}
\\item Xây dựng cơ chế băm trạng thái tiền sảnh cục bộ để xác định chính xác thời điểm cần tái lập môi trường biên dịch;
\\item Tích hợp cơ sở dữ liệu nhúng SQLite nhằm quản lý toàn vẹn các phiên bản và tài nguyên đính kèm của dự án;
\\item Đánh giá thực nghiệm hiệu năng hệ thống trên các tập dữ liệu thực tế của các trường đại học tại Việt Nam.
\\end{enumerate}

\\section{Phương pháp nghiên cứu}
Đề tài kết hợp phương pháp nghiên cứu lý thuyết hệ thống hướng đối tượng với phương pháp thực nghiệm kiểm chứng đối chuẩn (benchmarking) trên các nền tảng hệ điều hành hiện đại.

\\end{document}`
    },
    {
      id: 'paper-arxiv',
      categoryId: 'paper',
      name: 'Bản Thảo Đơn Cột Hiện Đại',
      englishName: 'ArXiv / Nature Clean',
      badge: 'ARXIV CLEAN',
      primaryColor: '#4F46E5',
      accentColor: '#D97706',
      fontType: 'serif',
      fontName: 'Palatino / TeX Gyre Pagella',
      description: 'Bố cục đơn cột thoáng đạt, thẩm mỹ tao nhã thích hợp đọc trên màn hình máy tính bảng và đăng tải preprint.',
      features: [
        'Đơn cột dãn dòng thoáng đọc rất êm mắt',
        'Tiêu đề section thanh lịch với màu chàm sang trọng',
        'Liên kết web và tham chiếu màu sắc tinh tế'
      ],
      documentClass: 'article',
      classOptions: 'a4paper,11pt',
      themeStyleParam: 'arxiv',
      sampleTemplate: `\\documentclass[a4paper,11pt]{article}
\\usepackage[top=2.5cm,bottom=2.5cm,left=2.5cm,right=2.5cm]{geometry}
\\usepackage[utf8]{inputenc}
\\usepackage[utf8]{vietnam}
\\usepackage{amsmath,amssymb}
\\usepackage{booktabs}
\\usepackage{fastcolors}
\\usepackage[type=paper,style=arxiv]{fasttheme}

\\title{\\LARGE\\bfseries Deep Preambular Cache: Sub-15ms Incremental Document Generation for Modern Mathematical Workstations}

\\author{
\\textbf{FastTeX Engineering Research Group} \\\\[0.5ex]
\\textit{Department of Applied Computational Systems}
}
\\date{\\today}

\\begin{document}
\\maketitle

\\begin{abstract}
Document compilation latency remains a primary bottleneck in interactive mathematical writing. We formalize the \\textit{Incremental Preamble Invariance} theorem and introduce a zero-copy shadow workspace model. By separating static type declarations from volatile document bodies, our system achieves sustained under-15ms incremental compilation cycles while preserving full typographic fidelity.
\\end{abstract}

\\section{Introduction \\& Motivation}
Interactive computational notebooks and live preview systems require near-instantaneous feedback. Traditional batch-oriented TeX execution pipelines incur quadratic latency penalties when loading comprehensive package bundles...

\\begin{fastbox}[fastIndigo]{Định Lý Bất Biến Tiền Sảnh (Preamble Invariance)}
Nếu cây cú pháp tiền sảnh $\\mathcal{T}_{\\text{preamble}}$ không thay đổi ngữ nghĩa, trạng thái bộ nhớ định dạng $\\mathcal{S}_{\\text{fmt}}$ được bảo toàn tuyệt đối đối với mọi chuỗi token trong phần thân tài liệu $\\mathcal{B}_{\\text{body}}$.
\\end{fastbox}

\\section{Experimental Validation}
Empirical tests conducted across 1,200 interactive editing sessions demonstrate a cache hit ratio exceeding $94.6\\%$, reducing developer cognitive disruption to zero.

\\section*{Lời Cảm Ơn}
Nhóm nghiên cứu xin chân thành cảm ơn cộng đồng mã nguồn mở TeX Live và các chuyên gia đồ họa khoa học đã đóng góp ý kiến quý báu cho phiên bản này.

\\end{document}`
    }
  ]
};
