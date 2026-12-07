import { DOCUMENT_CATEGORIES } from './themes';
import type { DocumentStyleOption } from '../types/theme';

/** Package that carries the style: a custom package (e.g. olympiadbook) or the `fasttheme` dispatcher. */
export const stylePackageName = (style: DocumentStyleOption) =>
  style.customPackageName ? style.customPackageName.replace(/\.sty$/, '') : 'fasttheme';

/** The `.sty` file holding the style's look. */
export const styleFileName = (style: DocumentStyleOption) =>
  style.customPackageName ?? `fasttheme-${style.categoryId}-${style.themeStyleParam}.sty`;

/** Exactly the `\usepackage` line "Áp dụng" writes into the root preamble. */
export function styleUsepackageLine(style: DocumentStyleOption): string {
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
  new RegExp(`\\\\usepackage(?:\\[[^\\]]*\\])?\\{${escapeRe(stylePackageName(style))}\\}`, flags);

export const ALL_STYLES: DocumentStyleOption[] = DOCUMENT_CATEGORIES.flatMap((c) => c.styles);

/** Style applied by a root file, or null. */
export function detectStyle(root: string): DocumentStyleOption | null {
  const themeParam = /\\usepackage\[(?:type=[^,\s]+,)?style=([^,\s\]]+)\]\{fasttheme\}/.exec(root)?.[1];
  for (const s of ALL_STYLES) {
    if (s.customPackageName ? styleLineRegex(s).test(root) : themeParam === s.themeStyleParam) return s;
  }
  return null;
}
