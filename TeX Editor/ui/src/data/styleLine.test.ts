import { describe, expect, it } from 'vitest';
import { ALL_STYLES, applyStyle, detectStyle, styleUsepackageLine } from './styleLine';

describe('styleLine', () => {
  it('builds usepackage line for fasttheme styles and custom package styles', () => {
    const academic = ALL_STYLES.find((s) => s.id === 'book-academic');
    const audino = ALL_STYLES.find((s) => s.id === 'edu-audino');
    const olympiad = ALL_STYLES.find((s) => s.id === 'book-olympiad');

    expect(academic).toBeDefined();
    expect(styleUsepackageLine(academic!)).toBe('\\usepackage[type=book,style=academic]{fasttheme}');

    expect(audino).toBeDefined();
    expect(styleUsepackageLine(audino!)).toBe('\\usepackage[solution]{audino}');

    expect(olympiad).toBeDefined();
    expect(styleUsepackageLine(olympiad!)).toBe('\\documentclass[style=olympiad-contest]{tsbook}');
  });

  it('detects active style from root preamble or returns null', () => {
    expect(detectStyle('\\documentclass{book}\n\\usepackage[type=book,style=academic]{fasttheme}\n')?.id).toBe(
      'book-academic'
    );
    expect(detectStyle('\\documentclass{article}\n\\usepackage[solution]{audino}\n')?.id).toBe('edu-audino');
    expect(detectStyle('\\documentclass{article}\n\\usepackage{amsmath}\n')).toBeNull();
  });

  it('switches a document to the tsbook class and back', () => {
    const olympiad = ALL_STYLES.find((s) => s.id === 'book-olympiad')!;
    const academic = ALL_STYLES.find((s) => s.id === 'book-academic')!;
    const doc = '\\documentclass{book}\n\\usepackage[type=book,style=tech]{fasttheme}\n\\begin{document}\n\\end{document}\n';

    const applied = applyStyle(doc, olympiad);
    expect(applied).toContain('\\documentclass[style=olympiad-contest]{tsbook}');
    expect(applied).not.toContain('fasttheme');
    expect(detectStyle(applied)?.id).toBe('book-olympiad');

    const back = applyStyle(applied, academic);
    expect(back).not.toContain('{tsbook}');
    expect(detectStyle(back)?.id).toBe('book-academic');
  });
});
