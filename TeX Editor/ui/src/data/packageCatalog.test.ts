import { describe, expect, it } from 'vitest';
import { parsePackage } from './packageCatalog';

describe('parsePackage', () => {
  it('parses metadata, dependencies, colors, dimens, and commands from a .sty file', () => {
    const sty = `\\NeedsTeXFormat{LaTeX2e}
\\ProvidesPackage{mypkg}[2026/12/02 v1.2 Custom Test Package]
\\RequirePackage{xcolor}
\\RequirePackage{tikz, tcolorbox}

% ==============================================================================
% 1. MÀU SẮC
% ==============================================================================
\\definecolor{myBlue}{HTML}{2563EB}

% ==============================================================================
% 2. KHOẢNG CÁCH & LỆNH
% ==============================================================================
\\newdimen\\myGap \\myGap=8pt
% Nhãn nổi bật
\\newcommand{\\myBadge}[1]{\\textcolor{myBlue}{#1}}
`;

    const summary = parsePackage(sty);

    expect(summary.version).toBe('v1.2');
    expect(summary.description).toBe('Custom Test Package');
    expect(summary.dependencies).toEqual(['xcolor', 'tikz', 'tcolorbox']);
    expect(summary.count).toBe(3);

    const items = summary.groups.flatMap((g) => g.items);
    expect(items.find((i) => i.label === 'myBlue')?.color).toBe('#2563EB');
    expect(items.find((i) => i.label === '\\myGap')?.detail).toBe('8pt');
    expect(items.find((i) => i.label === '\\myBadge')?.insert).toContain('\\myBadge');
  });
});
