/** LaTeX snippets inserted at the cursor, shared by the "Chèn" menu and the command palette. */

export type SnippetGroupId = 'structure' | 'math' | 'float' | 'graphics' | 'exercise' | 'compute';

export interface Snippet {
  id: string;
  label: string;
  hint: string;
  code: string;
}

export interface SnippetGroup {
  id: SnippetGroupId;
  label: string;
  items: Snippet[];
}

export const SNIPPET_GROUPS: SnippetGroup[] = [
  {
    id: 'structure',
    label: 'Cấu trúc',
    items: [
      { id: 'chapter', label: 'Chương', hint: '\\chapter', code: '\\chapter{Tên chương}\n\n' },
      { id: 'section', label: 'Mục', hint: '\\section', code: '\\section{Tên mục}\n\n' },
      { id: 'subsection', label: 'Mục con', hint: '\\subsection', code: '\\subsection{Tên mục con}\n\n' },
    ],
  },
  {
    id: 'math',
    label: 'Toán',
    items: [
      {
        id: 'equation',
        label: 'Phương trình',
        hint: 'equation, có đánh số',
        code: '\\begin{equation}\n  E = mc^2\n  \\label{eq:ten-nhan}\n\\end{equation}\n',
      },
      {
        id: 'align',
        label: 'Hệ căn lề',
        hint: 'align, nhiều dòng',
        code: '\\begin{align}\n  f(x) &= ax^2 + bx + c \\\\\n  f\'(x) &= 2ax + b\n\\end{align}\n',
      },
    ],
  },
  {
    id: 'float',
    label: 'Hình & Bảng',
    items: [
      {
        id: 'figure',
        label: 'Hình ảnh',
        hint: 'figure + \\includegraphics',
        code: '\\begin{figure}[htbp]\n  \\centering\n  \\includegraphics[width=0.7\\textwidth]{ten-hinh}\n  \\caption{Chú thích hình}\n  \\label{fig:ten-hinh}\n\\end{figure}\n',
      },
      {
        id: 'table',
        label: 'Bảng',
        hint: 'table + tabular',
        code: '\\begin{table}[htbp]\n  \\centering\n  \\caption{Chú thích bảng}\n  \\begin{tabular}{|c|l|r|}\n    \\hline\n    STT & Tiêu chí & Giá trị \\\\\n    \\hline\n    1 & Mẫu A & 100 \\\\\n    2 & Mẫu B & 250 \\\\\n    \\hline\n  \\end{tabular}\n  \\label{tab:ten-bang}\n\\end{table}\n',
      },
    ],
  },
  {
    id: 'graphics',
    label: 'Hộp & Đồ họa',
    items: [
      {
        id: 'tcolorbox',
        label: 'Hộp ghi chú',
        hint: 'tcolorbox',
        code: '\\begin{tcolorbox}[title=Ghi chú]\n  Nội dung cần lưu ý.\n\\end{tcolorbox}\n',
      },
      {
        id: 'tikz',
        label: 'Hình vẽ TikZ',
        hint: 'tikzpicture',
        code: '\\begin{tikzpicture}\n  \\draw[thick, ->] (0,0) -- (4,0) node[below] {$x$};\n  \\draw[thick, ->] (0,0) -- (0,3) node[left] {$y$};\n  \\draw[blue, thick] (0,0) circle (1.5);\n\\end{tikzpicture}\n',
      },
      {
        id: 'code',
        label: 'Mã nguồn',
        hint: 'lstlisting',
        code: '\\begin{lstlisting}[language=Python]\ndef hello():\n    print("Xin chào")\n\\end{lstlisting}\n',
      },
    ],
  },
  {
    id: 'exercise',
    label: 'Bài tập',
    items: [
      {
        id: 'problem',
        label: 'Bài toán',
        hint: 'problem (cần gói đề thi / olympiadbook)',
        code: '\\begin{problem}\n  Cho hàm số $f(x) = x^3 - 3x + 1$. Tìm giá trị lớn nhất trên $[0, 2]$.\n\\end{problem}\n',
      },
    ],
  },
  {
    id: 'compute',
    label: 'TeX-Compute',
    items: [
      {
        id: 'calc-val',
        label: 'Tính giá trị (fastcalc)',
        hint: '\\CalcVal (FuncCompute)',
        code: '\\CalcVal{x^2 + 2*x - 3}{x=2}\n',
      },
      {
        id: 'calc-print',
        label: 'In biểu thức (fastcalc)',
        hint: '\\CalcPrint (FuncCompute)',
        code: '\\CalcPrint{sin(pi/6) + cos(pi/3)}\n',
      },
      {
        id: 'geo-coords',
        label: 'Xuất tọa độ hình học (fastgeo)',
        hint: '\\GeoExportCoords (GeoCompute)',
        code: '\\GeoExportCoords{A=(0,0), B=(4,0), C=(1,3)}\n',
      },
      {
        id: 'graph-val',
        label: 'Tính đồ thị (fastgraph)',
        hint: '\\GraphValStrict (GraphCompute)',
        code: '\\GraphValStrict{deg(v1)}\n',
      },
      {
        id: 'lp-val',
        label: 'Đại số tuyến tính / LP (fastlinalg)',
        hint: '\\LPValStrict (LinAlgCompute)',
        code: '\\LPValStrict{det([[1,2],[3,4]])}\n',
      },
      {
        id: 'prob-val',
        label: 'Xác suất (fastprob)',
        hint: '\\ProbValStrict (ProbCompute)',
        code: '\\ProbValStrict{binom(10, 3)}\n',
      },
      {
        id: 'seq-val',
        label: 'Dãy số (fastseq)',
        hint: '\\SeqValStrict (SeqCompute)',
        code: '\\SeqValStrict{fib(10)}\n',
      },
      {
        id: 'set-val',
        label: 'Tập hợp & Logic (fastset)',
        hint: '\\SetValStrict (SetCompute)',
        code: '\\SetValStrict{card({1,2,3} \\cup {3,4})}\n',
      },
      {
        id: 'stat-val',
        label: 'Thống kê (faststats)',
        hint: '\\StatVal (StatCompute)',
        code: '\\StatVal{mean({2, 4, 6, 8, 10})}\n',
      },
      {
        id: 'trig-val',
        label: 'Lượng giác (fasttrig)',
        hint: '\\TrigValStrict (TrigCompute)',
        code: '\\TrigValStrict{sin(pi/4)^2 + cos(pi/4)^2}\n',
      },
    ],
  },
];

export const ALL_SNIPPETS: (Snippet & { group: string })[] = SNIPPET_GROUPS.flatMap((g) =>
  g.items.map((s) => ({ ...s, group: g.label }))
);
