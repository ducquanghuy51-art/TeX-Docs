export type StarterKind = 'article' | 'report' | 'book';

export const STARTER_KINDS: { id: StarterKind; label: string; hint: string }[] = [
  { id: 'article', label: 'Bài viết', hint: 'article — section, không có chương' },
  { id: 'report', label: 'Báo cáo', hint: 'report — có chương (chapter)' },
  { id: 'book', label: 'Sách', hint: 'book — chương, in hai mặt' },
];

const escapeTitle = (s: string) => s.replace(/[\\&%$#_{}~^]/g, (c) => (c === '\\' ? '\\textbackslash{}' : `\\${c}`));

/**
 * Minimal root document for a new project: compiles with pdfLaTeX (Vietnamese via T5) and
 * XeLaTeX/LuaLaTeX (fontspec). Chapters, sections, figures and styles are added afterwards.
 */
export function buildStarterProject(name: string, kind: StarterKind): Record<string, string> {
  const classOpts = kind === 'book' ? '11pt,a4paper,twoside' : '11pt,a4paper';
  const main = `\\documentclass[${classOpts}]{${kind}}
\\usepackage{iftex}
\\ifPDFTeX
  \\usepackage[utf8]{inputenc}
  \\usepackage[T5]{fontenc}
\\else
  \\usepackage{fontspec}
\\fi
\\usepackage{amsmath,amssymb}
\\usepackage{graphicx}
\\graphicspath{{figures/}}

\\title{${escapeTitle(name)}}
\\author{}
\\date{\\today}

\\begin{document}
\\maketitle
${kind === 'article' ? '' : '\\tableofcontents\n'}
\\end{document}
`;
  return { 'main.tex': main };
}
