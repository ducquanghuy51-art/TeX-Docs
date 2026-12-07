import { describe, expect, it } from 'vitest';
import { ALL_STYLES, detectStyle, styleUsepackageLine } from './styleLine';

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
    expect(styleUsepackageLine(olympiad!)).toBe('\\usepackage[theme=navy,paper=17x24]{olympiadbook}');
  });

  it('detects active style from root preamble or returns null', () => {
    expect(detectStyle('\\documentclass{book}\n\\usepackage[type=book,style=academic]{fasttheme}\n')?.id).toBe(
      'book-academic'
    );
    expect(detectStyle('\\documentclass{article}\n\\usepackage[solution]{audino}\n')?.id).toBe('edu-audino');
    expect(detectStyle('\\documentclass{article}\n\\usepackage{amsmath}\n')).toBeNull();
  });
});
