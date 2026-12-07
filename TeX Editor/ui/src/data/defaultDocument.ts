export const INITIAL_MASTER_DOCUMENT = `\\documentclass{report}
\\usepackage[utf8]{inputenc}
\\usepackage[utf8]{vietnam}
\\usepackage{amsmath}
\\usepackage{tcolorbox}
\\usepackage{tikz}
\\usepackage{fastcolors}

\\title{FastTeX Turbo Studio Architecture Verification}
\\author{Principal Systems Architect}
\\date{\\today}

\\newcommand{\\differential}{\\mathrm{d}}

\\begin{document}
\\maketitle
\\tableofcontents

\\include{chapter1}
\\include{chapter2}

\\end{document}
`;

export const INITIAL_CHAPTER1 = `\\chapter{Overview and Precompilation Speed}

\\section{Format Dumping (.fmt) Architecture}
FastTeX wraps the local TeX Live compiler to accelerate compilation via automatic preamble format dumping and workspace shadowing.
Heavy packages such as \\texttt{tikz} and \\texttt{tcolorbox} load in under 15ms directly from precompiled memory!

\\begin{equation}
\\label{eq:euler}
e^{i\\pi} + 1 = 0
\\end{equation}

\\section{Cauchy Integral Theorem}
Let $f(z)$ be holomorphic in a simply connected domain $D$. Then:
\\begin{equation}
f(a) = \\frac{1}{2\\pi i} \\oint_\\gamma \\frac{f(z)}{z - a} \\differential z
\\end{equation}

\\section{FastTeX Builtin Color System}
Tài liệu này sử dụng gói màu riêng \\fastbadge[fastIndigo]{fastcolors.sty} được tự động phân giải qua đường dẫn \\fastcode{TEXINPUTS} toàn cục.

Ví dụ các màu sắc và macro tiện lợi:
\\begin{itemize}
  \\item Màu sắc thương hiệu: \\tcblue{fastBlue}, \\tcindigo{fastIndigo}, \\tcnord{nordFrostBlue}.
  \\item Màu học thuật \\& xuất bản: \\tcnavy{mathNavy}, \\tccrimson{mathCrimson}.
  \\item Macro tô sáng và nhãn: \\fastbadge[fastEmerald]{Thành công}, \\fasthighlight[fastAmber]{Dữ liệu quan trọng cần lưu ý}, \\fasttag[fastRose]{Phiên bản 1.0}.
\\end{itemize}
`;

export const INITIAL_CHAPTER2 = `\\chapter{Interactive Graphics and Focus Isolation}

\\section{Interactive TikZ Graphic}
\\begin{tikzpicture}
  \\draw[thick, fill=blue!20] (0,0) rectangle (3,2);
  \\node at (1.5,1) {FastTeX Focus};
\\end{tikzpicture}

\\section{Multi-file Synchronous Compilation}
\\begin{tcolorbox}[title=Multi-file Synchronous Build]
Subfiles and chapters connected via \\texttt{\\textbackslash include} or \\texttt{\\textbackslash input} compile seamlessly with zero clutter in workspace root.
\\end{tcolorbox}
`;

export const DEFAULT_FILES: Record<string, string> = {
  'document.tex': INITIAL_MASTER_DOCUMENT,
  'chapter1.tex': INITIAL_CHAPTER1,
  'chapter2.tex': INITIAL_CHAPTER2,
};

export const DEFAULT_TABS: string[] = ['document.tex', 'chapter1.tex', 'chapter2.tex'];
