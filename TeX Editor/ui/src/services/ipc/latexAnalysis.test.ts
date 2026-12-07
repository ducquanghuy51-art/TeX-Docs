import { describe, expect, it } from 'vitest';
import { findActiveBlock, parseOutline } from './latexAnalysis';

describe('parseOutline', () => {
  it('extracts chapters, sections, packages, macros, and included files across multiple files', () => {
    const main = `\\documentclass{report}
\\usepackage{amsmath}
\\usepackage[utf8]{vietnam}
\\newcommand{\\diff}{\\mathrm{d}}
\\begin{document}
\\chapter{Introduction}
\\include{chapters/ch1}
\\end{document}
`;
    const ch1 = `\\section{Overview}
\\subsection{Details}
`;
    const files = {
      'main.tex': main,
      'chapters/ch1.tex': ch1,
    };

    const result = parseOutline(main, files, 'main.tex');

    expect(result.packages.map((p) => p.name)).toEqual(['amsmath', 'vietnam']);
    expect(result.macros).toContain('\\diff');
    expect(result.includedFiles.map((f) => f.fileName)).toContain('chapters/ch1.tex');
    expect(result.outline.filter((o) => o.kind !== 'file').map((o) => `${o.kind}:${o.title}@${o.fileName}`)).toEqual([
      'chapter:Introduction@main.tex',
      'section:Overview@chapters/ch1.tex',
      'subsection:Details@chapters/ch1.tex',
    ]);
  });
});

describe('findActiveBlock', () => {
  const sample = [
    '\\documentclass{article}',
    '\\begin{document}',
    '',
    'First paragraph line 1.',
    'First paragraph line 2.',
    '',
    '\\begin{equation}',
    '  e^{i\\pi} + 1 = 0',
    '\\end{equation}',
    '',
    '% \\begin{tikzpicture}',
    'Second paragraph.',
    '\\end{document}',
  ].join('\n');

  it('detects enclosing environment under cursor', () => {
    const block = findActiveBlock(sample, 8);
    expect(block.kind).toBe('environment');
    expect(block.label).toBe('equation');
    expect(block.startLine).toBe(7);
    expect(block.endLine).toBe(9);
  });

  it('falls back to paragraph and ignores commented environments', () => {
    const p1 = findActiveBlock(sample, 4);
    expect(p1.kind).toBe('paragraph');
    expect(p1.startLine).toBe(4);
    expect(p1.endLine).toBe(5);

    const p2 = findActiveBlock(sample, 12);
    expect(p2.kind).toBe('paragraph');
    expect(p2.content).toContain('Second paragraph.');
  });
});
