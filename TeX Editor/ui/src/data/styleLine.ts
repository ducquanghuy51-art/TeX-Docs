import { DOCUMENT_CATEGORIES } from './themes';
import type { DocumentStyleOption } from '../types/theme';

/** Styles of the `tsbook` class are chosen by `\documentclass`, not by a package line. */
export const isClassStyle = (style: DocumentStyleOption) => style.documentClass === 'tsbook';

/** Package that carries the style: a custom package (e.g. audino) or the `fasttheme` dispatcher. */
export const stylePackageName = (style: DocumentStyleOption) =>
  isClassStyle(style) ? `tsstyle-${style.themeStyleParam}` : style.customPackageName ? style.customPackageName.replace(/\.sty$/, '') : 'fasttheme';

/** The `.sty` file holding the style's look. */
export const styleFileName = (style: DocumentStyleOption) =>
  isClassStyle(style) ? `${stylePackageName(style)}.sty` : style.customPackageName ?? `fasttheme-${style.categoryId}-${style.themeStyleParam}.sty`;

/** Exactly the preamble line "Áp dụng" writes into the root: `\documentclass` or `\usepackage`. */
export function styleUsepackageLine(style: DocumentStyleOption): string {
  if (isClassStyle(style)) return `\\documentclass[${style.classOptions}]{tsbook}`;
  if (style.customPackageName) {
    const opts = style.customPackageOptions ? `[${style.customPackageOptions}]` : '';
    return `\\usepackage${opts}{${stylePackageName(style)}}`;
  }
  return `\\usepackage[type=${style.categoryId},style=${style.themeStyleParam}]{fasttheme}`;
}

/** File created by "Tạo tệp từ mẫu này". */
export const styleTemplateFileName = (style: DocumentStyleOption) => `${style.categoryId}_${style.themeStyleParam}.tex`;

const escapeRe = (s: string) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');

/** Regex matching the style's `\usepackage[...]{pkg}` line (any options). */
export const styleLineRegex = (style: DocumentStyleOption, flags = '') =>
  isClassStyle(style)
    ? new RegExp(`\\\\documentclass\\s*\\[[^\\]]*style=${escapeRe(style.themeStyleParam)}(?![\\w-])[^\\]]*\\]\\{tsbook\\}`, flags)
    : new RegExp(`\\\\usepackage(?:\\[[^\\]]*\\])?\\{${escapeRe(stylePackageName(style))}\\}`, flags);

export const ALL_STYLES: DocumentStyleOption[] = DOCUMENT_CATEGORIES.flatMap((c) => c.styles);

const CLASS_LINE = /\\documentclass\s*(?:\[[^\]]*\])?\s*\{[^}]*\}/;
/** Lines of styles that cannot live next to the `tsbook` class. */
const PACKAGE_STYLE_LINES = /^[ \t]*\\usepackage(?:\[[^\]]*\])?\{(?:fasttheme|audino|olympiadbook)\}[ \t]*\r?\n/gm;

/**
 * Puts the style into a root file. A `tsbook` style replaces the class line and drops package styles;
 * a package style on a `tsbook` document first gives the document its own class back.
 */
export function applyStyle(root: string, style: DocumentStyleOption): string {
  const line = styleUsepackageLine(style);
  if (isClassStyle(style)) {
    const body = root.replace(PACKAGE_STYLE_LINES, '');
    return CLASS_LINE.test(body) ? body.replace(CLASS_LINE, () => line) : `${line}\n${body}`;
  }
  const base = /\\documentclass\s*(?:\[[^\]]*\])?\s*\{tsbook\}/.test(root)
    ? root.replace(CLASS_LINE, () => `\\documentclass[${style.classOptions}]{${style.documentClass}}`)
    : root;
  if (styleLineRegex(style).test(base)) return base.replace(styleLineRegex(style, 'g'), () => line);
  const support = style.customPackageName ? '' : '\\usepackage{fastcolors}\n\\usepackage{fasttypography}\n';
  return base.includes('\\begin{document}')
    ? base.replace('\\begin{document}', () => `${support}${line}\n\n\\begin{document}`)
    : `${support}${line}\n${base}`;
}

/** Style applied by a root file, or null. */
export function detectStyle(root: string): DocumentStyleOption | null {
  const themeParam = /\\usepackage\[(?:type=[^,\s]+,)?style=([^,\s\]]+)\]\{fasttheme\}/.exec(root)?.[1];
  for (const s of ALL_STYLES) {
    if (isClassStyle(s) || s.customPackageName ? styleLineRegex(s).test(root) : themeParam === s.themeStyleParam) return s;
  }
  return null;
}
