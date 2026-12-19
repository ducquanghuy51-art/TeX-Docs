import type { DocumentCategory } from '../../types/theme';

export const BOOK_CATEGORY: DocumentCategory = {
  id: 'book',
  name: 'Sách & Giáo Trình',
  subtitle: 'Tài liệu dài, nhiều chương, giáo án, chuyên khảo',
  iconName: 'BookOpen',
  description: 'Cấu trúc hoàn chỉnh với Bìa, Mục lục, Chương mục (\\chapter), Đồ thị TikZ và Phụ lục.',
  styles: [
    {
      id: 'book-tech',
      categoryId: 'book',
      name: 'Sách Công Nghệ Hiện Đại',
      englishName: 'Modern Tech & STEM',
      badge: 'O\'REILLY STYLE',
      primaryColor: '#4F46E5',
      accentColor: '#06B6D4',
      fontType: 'sans',
      fontName: 'Inter / Roboto Sans-serif',
      description: 'Tông màu công nghệ chàm/lam, khối mã nguồn bo tròn, hộp ghi chú chú thích trực quan.',
      features: [
        'Hộp Mẹo/Cảnh báo bo góc hiện đại (tcolorbox)',
        'Code blocks có màu highlight & số thứ tự dòng',
        'Tiêu đề chương phẳng, hiện đại với nhãn số to',
        'Biên dịch siêu tốc với bộ đệm .fmt'
      ],
      documentClass: 'report',
      classOptions: 'a4paper,11pt',
      themeStyleParam: 'tech',
      sampleTemplate: `\\documentclass[a4paper,11pt]{report}
\\usepackage[top=2.4cm,bottom=2.4cm,left=2.5cm,right=2.5cm]{geometry}
\\usepackage[utf8]{inputenc}
\\usepackage[utf8]{vietnam}
\\usepackage{amsmath,amssymb}
\\usepackage{tikz}
\\usepackage{booktabs}
\\usepackage{fastcolors}
\\usepackage{fasttypography}
\\usepackage{fastspacing}
\\usepackage[type=book,style=tech]{fasttheme}

\\title{\\Huge\\bfseries\\sffamily Cẩm Nang Kỹ Thuật \\\\ Kiến Trúc Hệ Thống Biên Dịch}
\\author{\\textbf{Ban Kỹ Thuật \\& Hệ Thống FastTeX} \\\\ \\textit{Viện Công Nghệ Tiên Tiến}}
\\date{Năm Học 2026 -- 2027}

\\begin{document}
\\maketitle
\\tableofcontents

\\chapter{Kiến Trúc Bộ Biên Dịch Thời Gian Thực}

\\section{Nguyên Lý Vận Hành Pre-compilation}
Trong quy trình làm việc khoa học hiện đại, độ trễ phản hồi khi biên dịch mã nguồn LaTeX luôn là trở ngại lớn nhất đối với trải nghiệm của tác giả. FastTeX ứng dụng cơ chế \\textbf{Format Dumping (.fmt)} kết hợp phân vùng bộ nhớ bóng (Shadow Workspace) để loại bỏ hoàn toàn việc nạp lại hàng trăm gói mở rộng trong mỗi chu kỳ lưu file.

\\begin{center}
\\begin{tikzpicture}[node distance=1.8cm, auto, >=stealth, thick]
\\node [draw=fastIndigo, fill=fastIndigo!10, rounded corners=6pt, text width=2.8cm, align=center, minimum height=1cm] (source) {\\textbf{Mã Nguồn}\\\\\\texttt{.tex} file};
\\node [draw=fastCyan, fill=fastCyan!10, rounded corners=6pt, right of=source, node distance=3.6cm, text width=2.8cm, align=center, minimum height=1cm] (shadow) {\\textbf{Shadow Engine}\\\\Format Injection};
\\node [draw=fastEmerald, fill=fastEmerald!10, rounded corners=6pt, right of=shadow, node distance=3.6cm, text width=2.8cm, align=center, minimum height=1cm] (pdf) {\\textbf{PDF Sync}\\\\< 15ms Latency};

\\draw [->, draw=fastIndigo, line width=1.5pt] (source) -- (shadow);
\\draw [->, draw=fastEmerald, line width=1.5pt] (shadow) -- (pdf);
\\end{tikzpicture}
\\end{center}

\\section{Các Khối Thiết Kế Cốt Lõi}

\\begin{fastbox}[fastIndigo]{Khối Bộ Đệm Bộ Nhớ Trực Tiếp}
Hệ thống duy trì định dạng tiền xử lý trong thư mục đệm \\texttt{.fasttex/fmt\\_cache}. Khi người dùng chỉnh sửa nội dung sau \\texttt{\\string\\begin\\{document\\}}, tiến trình biên dịch chỉ cần xử lý cây cú pháp phần thân, giảm từ 1.8 giây xuống còn \\textbf{12ms}.
\\end{fastbox}

\\begin{fasttip}[Mẹo Tối Ưu Cho Kỹ Sư Hệ Thống]
Luôn phân tách các định nghĩa gói mở rộng nặng vào khối tiền sảnh (preamble) cố định và tận dụng phím tắt \\textbf{Ctrl+Enter} để kích hoạt chế độ biên dịch tăng tốc.
\\end{fasttip}

\\begin{fastwarning}[Ranh Giới An Toàn Dữ Liệu]
Mọi file phụ trợ trung gian (\\texttt{.aux}, \\texttt{.log}, \\texttt{.fls}) được giữ nguyên trong thư mục bóng, đảm bảo thư mục làm việc của dự án luôn sạch sẽ 100\\%.
\\end{fastwarning}

\\end{document}`
    },
    {
      id: 'book-academic',
      categoryId: 'book',
      name: 'Hàn Lâm Kinh Điển',
      englishName: 'Academic Formal Book',
      badge: 'OXFORD / CAMBRIDGE',
      primaryColor: '#002147',
      accentColor: '#990000',
      fontType: 'serif',
      fontName: 'Latin Modern / Times Serif',
      description: 'Định dạng kinh điển của các nhà xuất bản học thuật châu Âu. Cân đối, trang nhã, công thức toán sắc nét.',
      features: [
        'Chữ có chân Serif chuẩn mực Gutenberg',
        'Hộp định lý/bổ đề viền mảnh Oxford Navy',
        'Đánh số chương La Mã & trích dẫn mở đầu (Epigraph)',
        'Bảng biểu khoa học chuẩn booktabs'
      ],
      documentClass: 'book',
      classOptions: 'a4paper,11pt',
      themeStyleParam: 'academic',
      sampleTemplate: `\\documentclass[a4paper,11pt]{book}
\\usepackage[top=2.5cm,bottom=2.5cm,left=2.8cm,right=2.5cm]{geometry}
\\usepackage[utf8]{inputenc}
\\usepackage[utf8]{vietnam}
\\usepackage{amsmath,amsthm,amssymb}
\\usepackage{booktabs}
\\usepackage{fastcolors}
\\usepackage{fasttypography}
\\usepackage[type=book,style=academic]{fasttheme}

\\title{\\Huge\\bfseries Chuyên Khảo Giải Tích Hàm \\\\ \\Large \\& Không Gian Hilbert Hiện Đại}
\\author{\\textsc{Viện Nghiên Cứu Toán Học Cao Cấp}}
\\date{\\today}

\\begin{document}
\\maketitle
\\tableofcontents

\\chapter{Không Gian Banach \\& Không Gian Hilbert}

\\section{Cơ Sở Không Gian Định Chuẩn}
Cho $X$ là một không gian vectơ trên trường số thực $\\mathbb{R}$ hoặc phức $\\mathbb{C}$. Một ánh xạ $\\|\\cdot\\|: X \\to [0, +\\infty)$ được gọi là một chuẩn nếu thỏa mãn tiên đề tách, tiên đề thuần nhất và bất đẳng thức tam giác.

\\begin{fasttheorem}{Định Lý Biểu Diễn Riesz}{thm:riesz}
Cho $H$ là một không gian Hilbert thực với tích vô hướng $\\langle \\cdot, \\cdot \\rangle$. Khi đó với mọi phiếm hàm tuyến tính liên tục $f \\in H^*$, tồn tại duy nhất một phần tử $y \\in H$ sao cho:
\\begin{equation}
f(x) = \\langle x, y \\rangle, \\quad \\forall x \\in H
\\end{equation}
Hơn nữa, ánh xạ $f \\mapsto y$ là một đẳng cự đẳng cấu và $\\|f\\|_{H^*} = \\|y\\|_H$.
\\end{fasttheorem}

\\begin{proof}
Nếu $f = 0$, ta chọn $y = 0$. Giả sử $f \\neq 0$. Khi đó hạt nhân $M = \\ker f$ là một không gian con đóng thực sự của $H$. Theo định lý phép chiếu trực giao, tồn tại $z_0 \\in M^\\perp$ với $\\|z_0\\| = 1$. Đặt:
\\[
y = \\frac{f(z_0)}{\\|z_0\\|^2} z_0
\\]
Khi đó với mọi $x \\in H$, phần tử $x - \\frac{f(x)}{f(z_0)}z_0$ thuộc $\\ker f = M$. Lấy tích vô hướng với $z_0$, ta thu được đẳng thức cần chứng minh. Tính duy nhất suy ra trực tiếp từ tính không suy biến của tích vô hướng.
\\end{proof}

\\section{So Sánh Các Không Gian Hàm Chuẩn Mực}
Dưới đây là bảng phân loại các cấu trúc không gian hàm thường gặp trong vật lý lý thuyết và giải tích:

\\begin{table}[h]
\\centering
\\small
\\begin{tabular}{p{2.2cm}p{1.8cm}p{3.2cm}p{6.0cm}}
\\toprule
\\textbf{Không Gian} & \\textbf{Ký Hiệu} & \\textbf{Chuẩn Đi Kèm} & \\textbf{Tính Chất Cốt Lõi} \\\\
\\midrule
Lebesgue & $L^p(\\Omega)$ & $(\\int |u|^p \\mathrm{d}x)^{1/p}$ & Đầy đủ, khả ly khi $1 \\le p < \\infty$ \\\\
Hilbert & $L^2(\\Omega)$ & $\\sqrt{\\langle u, u \\rangle}$ & Tự đối ngẫu, có cơ sở trực chuẩn \\\\
Sobolev & $H^1(\\Omega)$ & $(\\|u\\|_{L^2}^2 + \\|\\nabla u\\|_{L^2}^2)^{1/2}$ & Hỗ trợ nghiệm yếu của đạo hàm \\\\
\\bottomrule
\\end{tabular}
\\caption{Phân loại các không gian hàm cơ bản.}
\\end{table}

\\end{document}`
    },
    {
      id: 'book-illustrated',
      categoryId: 'book',
      name: 'Giáo Trình Trực Quan',
      englishName: 'Interactive Illustrated',
      badge: 'VISUAL STEM',
      primaryColor: '#059669',
      accentColor: '#D97706',
      fontType: 'hybrid',
      fontName: 'Sans-serif + Serif Accent',
      description: 'Bố cục lề rộng sinh động, phù hợp bài giảng trực quan, sơ đồ TikZ và ghi chú biên trang.',
      features: [
        'Lề trang rộng bố trí hình vẽ & ghi chú biên',
        'Hộp ghi nhớ màu ngọc lục bảo (Emerald) sinh động',
        'Đồ thị minh họa màu sắc phối hợp nhịp nhàng'
      ],
      documentClass: 'report',
      classOptions: 'a4paper,11pt',
      themeStyleParam: 'illustrated',
      sampleTemplate: `\\documentclass[a4paper,11pt]{report}
\\usepackage[top=2.4cm,bottom=2.4cm,left=2.5cm,right=2.5cm]{geometry}
\\usepackage[utf8]{inputenc}
\\usepackage[utf8]{vietnam}
\\usepackage{amsmath,amssymb}
\\usepackage{tikz}
\\usetikzlibrary{decorations.pathmorphing}
\\usepackage{fastcolors}
\\usepackage{fasttypography}
\\usepackage[type=book,style=illustrated]{fasttheme}

\\title{\\Huge\\bfseries\\sffamily Giáo Trình Vật Lý Hiện Đại \\\\ \\Large Khám Phá Quang Học Lượng Tử}
\\author{\\textbf{Bộ Môn Vật Lý Ứng Dụng} \\\\ Trường Đại Học Khoa Học Tự Nhiên}
\\date{\\today}

\\begin{document}
\\maketitle
\\tableofcontents

\\chapter{Quang Học Lượng Tử \\& Bản Chất Sóng - Hạt}

\\section{Hiện Tượng Quang Điện \\& Giả Thuyết Planck}
Vào cuối thế kỷ 19, các thí nghiệm về bức xạ vật đen và hiện tượng quang điện ngoài đã thách thức trực tiếp lý thuyết điện từ cổ điển của Maxwell. Albert Einstein đã kế thừa ý tưởng của Max Planck để đưa ra giả thuyết lượng tử ánh sáng mang tính cách mạng.

\\begin{center}
\\begin{tikzpicture}[scale=1.1]
% Metal surface
\\fill[color=gray!20] (-3,-0.5) rectangle (3,0);
\\draw[thick, color=gray!80] (-3,0) -- (3,0);
\\node at (0, -0.25) {\\textsf{\\footnotesize Bề mặt kim loại (Công thoát $A$)}};

% Incoming photon
\\draw[->, thick, color=fastAmber, decorate, decoration={snake,amplitude=2.5mm,segment length=5mm}] (-2.2,2.2) -- (-0.6,0.3);
\\node[above left, color=fastAmber] at (-1.5,1.5) {\\textbf{Photon} ($E = h\\nu$)};

% Outgoing electron
\\draw[->, very thick, color=fastEmerald] (0.5,0.2) -- (2.0,2.0);
\\fill[color=fastEmerald] (0.5,0.2) circle (3pt);
\\node[above right, color=fastEmerald] at (1.5,1.5) {\\textbf{Quang electron} ($W_{d\\max}$)};
\\end{tikzpicture}
\\end{center}

\\begin{fastbox}[fastEmerald]{Phương Trình Quang Điện Einstein}
Năng lượng của một hạt photon truyền toàn bộ cho một electron trong mạng tinh thể kim loại tuân theo định luật bảo toàn năng lượng:
\\[
h\\nu = A + \\frac{1}{2}m v_{0\\max}^2 = A + e U_h
\\]
Trong đó $h = 6{,}626 \\times 10^{-34}\\,\\mathrm{J\\cdot s}$ là hằng số Planck, $A$ là công thoát electron, và $U_h$ là hiệu điện thế hãm.
\\end{fastbox}

\\begin{fasttip}[Quan Sát Thực Nghiệm Trọng Tâm]
Hiện tượng quang điện chỉ xảy ra khi bước sóng của ánh sáng kích thích nhỏ hơn hoặc bằng giới hạn quang điện $\\lambda_0 = \\frac{hc}{A}$ của kim loại đó.
\\end{fasttip}

\\end{document}`
    },
    {
      id: 'book-olympiad',
      categoryId: 'book',
      name: 'Tuyển Tập Đề Thi Olympic',
      englishName: 'Olympiad Problem Book',
      badge: 'AoPS / OLYMPIAD',
      primaryColor: '#14274E',
      accentColor: '#B5883E',
      fontType: 'serif',
      fontName: 'TeX Gyre Pagella',
      requiredEngine: 'lualatex',
      description: 'Sách tuyển tập đề thi Olympic & HSG trên lớp tsbook: bài toán có chuyên đề, độ khó và nguồn; gợi ý, lời giải soạn cạnh đề rồi gom về cuối sách.',
      features: [
        'Gợi ý và lời giải soạn cạnh đề, gom về cuối sách (solutions=end)',
        'Bài toán và lời giải liên kết trang hai chiều',
        'Chế độ solutions=none để in riêng đề',
        'Khổ 17×24, B5 hoặc A4'
      ],
      documentClass: 'tsbook',
      classOptions: 'style=olympiad-contest',
      themeStyleParam: 'olympiad-contest',
      sampleTemplate: `% Tuyển tập đề thi Olympic -- style olympiad-contest của lớp tsbook.
% Biên dịch bằng LuaLaTeX (FastTeX tự chọn cho lớp tsbook).
%   solutions = end | inline | none     paper = 17x24 | b5 | a4
\\documentclass[style=olympiad-contest, solutions=end, paper=17x24]{tsbook}

\\BookSetup{title={Tuyển tập đề thi Olympic}, author={Ban biên soạn}, year=2026}

\\begin{document}
\\BookCover[subtitle={Đề bài, gợi ý và lời giải}, author={Ban biên soạn}, year=2026]{Tuyển tập đề thi Olympic}
\\BookContents[depth=1]

\\BookChapter[intro={Bất đẳng thức và số học.}]{Đề số 1}

\\begin{BookProblem}[topic={Bất đẳng thức}, level=2, source={Bất đẳng thức Nesbitt}]
Cho $a,b,c>0$. Chứng minh rằng
\\[ \\frac{a}{b+c}+\\frac{b}{c+a}+\\frac{c}{a+b}\\ge\\frac32. \\]
\\begin{BookHint}
Cộng $1$ vào mỗi phân số.
\\end{BookHint}
\\begin{BookSolution}
Đặt $x=b+c$, $y=c+a$, $z=a+b$. Vế trái cộng $3$ bằng
$\\frac{x+y+z}{2}\\left(\\frac1x+\\frac1y+\\frac1z\\right)\\ge\\frac92$.
\\end{BookSolution}
\\end{BookProblem}

\\begin{BookProblem}[topic={Số học}, level=1]
Chứng minh rằng $p^2\\equiv 1 \\pmod{24}$ với mọi số nguyên tố $p>3$.
\\begin{BookSolution}
$p-1$ và $p+1$ là hai số chẵn liên tiếp nên $8\\mid p^2-1$; lại có $3\\mid p^2-1$.
\\end{BookSolution}
\\end{BookProblem}

\\BookPrintSolutions
\\end{document}
`
    }
  ]
};
