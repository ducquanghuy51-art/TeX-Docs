/** Ready-made project files ("thành phần") added from the sidebar's "+ Thêm" menu. */

export type ComponentTemplateId = 'chapter' | 'section' | 'appendix' | 'figure' | 'macros';

export interface ComponentTemplate {
  id: ComponentTemplateId;
  label: string;
  hint: string;
  /** File path without the running number, e.g. `chapters/chuong` -> `chapters/chuong-1.tex`. */
  base: string;
  /** `preamble`: `\input` before `\begin{document}`; `body`: before `\end{document}`. */
  placement: 'body' | 'preamble';
  content: (n: number) => string;
}

export const COMPONENT_TEMPLATES: ComponentTemplate[] = [
  {
    id: 'chapter',
    label: 'Chương',
    hint: 'chapters/chuong-N.tex',
    base: 'chapters/chuong',
    placement: 'body',
    content: (n) => `\\chapter{Chương ${n}}\n\n\\section{Mở đầu}\n\n`,
  },
  {
    id: 'section',
    label: 'Mục',
    hint: 'sections/muc-N.tex',
    base: 'sections/muc',
    placement: 'body',
    content: (n) => `\\section{Mục ${n}}\n\n`,
  },
  {
    id: 'appendix',
    label: 'Phụ lục',
    hint: 'chapters/phu-luc-N.tex',
    base: 'chapters/phu-luc',
    placement: 'body',
    content: (n) => `\\chapter{Phụ lục ${n}}\n\n`,
  },
  {
    id: 'figure',
    label: 'Hình vẽ TikZ',
    hint: 'figures/hinh-N.tex',
    base: 'figures/hinh',
    placement: 'body',
    content: (n) =>
      `\\begin{figure}[htbp]\n  \\centering\n  \\begin{tikzpicture}\n    \\draw[thick, ->] (0,0) -- (4,0) node[below] {$x$};\n    \\draw[thick, ->] (0,0) -- (0,3) node[left] {$y$};\n  \\end{tikzpicture}\n  \\caption{Hình ${n}}\n  \\label{fig:hinh-${n}}\n\\end{figure}\n`,
  },
  {
    id: 'macros',
    label: 'Macro & lệnh riêng',
    hint: 'macros.tex, nạp ở phần mở đầu',
    base: 'macros',
    placement: 'preamble',
    content: () =>
      `% Lệnh và ký hiệu dùng chung cho cả dự án\n\\newcommand{\\vect}[1]{\\mathbf{#1}}\n\\newcommand{\\norm}[1]{\\left\\lVert #1 \\right\\rVert}\n`,
  },
];

/** First free `base-N.tex` (or `base.tex` for single-instance templates like macros). */
export function nextComponentPath(t: ComponentTemplate, existing: Record<string, string>): { path: string; n: number } {
  if (t.id === 'macros' && existing[`${t.base}.tex`] === undefined) return { path: `${t.base}.tex`, n: 1 };
  let n = 1;
  while (existing[`${t.base}-${n}.tex`] !== undefined) n++;
  return { path: `${t.base}-${n}.tex`, n };
}
