import { describe, expect, it } from 'vitest';
import {
  addInclude,
  addPreambleInput,
  includedOrder,
  moveInclude,
  removeInclude,
  renameInclude,
  rootHasChapters,
  slugPath,
  starterContent,
} from './rootIncludes';

describe('rootIncludes', () => {
  it('slugifies Vietnamese titles into kebab-case .tex paths', () => {
    expect(slugPath('Giới hạn & Liên tục')).toBe('gioi-han-lien-tuc.tex');
    expect(slugPath('chapters/Đạo hàm')).toBe('chapters/dao-ham.tex');
  });

  it('detects chapters and generates matching starter content', () => {
    expect(rootHasChapters('\\documentclass{book}')).toBe(true);
    expect(rootHasChapters('\\documentclass{article}')).toBe(false);
    expect(starterContent('Mở đầu', true)).toContain('\\chapter{Mở đầu}');
    expect(starterContent('Mở đầu', false)).toContain('\\section{Mở đầu}');
  });

  it('adds, renames, reorders, and removes includes in root source', () => {
    const base = `\\documentclass{book}
\\begin{document}
\\include{chapters/a}
\\end{document}
`;
    const withB = addInclude(base, 'chapters/b.tex');
    expect(includedOrder(withB, { 'chapters/a.tex': '', 'chapters/b.tex': '' })).toEqual([
      'chapters/a.tex',
      'chapters/b.tex',
    ]);

    const moved = moveInclude(withB, { 'chapters/a.tex': '', 'chapters/b.tex': '' }, 'chapters/b.tex', 'up');
    expect(includedOrder(moved, { 'chapters/a.tex': '', 'chapters/b.tex': '' })).toEqual([
      'chapters/b.tex',
      'chapters/a.tex',
    ]);

    const renamed = renameInclude(moved, 'chapters/a.tex', 'chapters/alpha.tex');
    expect(renamed).toContain('\\include{chapters/alpha}');

    const removed = removeInclude(renamed, 'chapters/alpha.tex');
    expect(removed).not.toContain('chapters/alpha');

    const withMacros = addPreambleInput(base, 'macros/defs.tex');
    expect(withMacros).toContain('\\input{macros/defs}\n\\begin{document}');
  });
});
