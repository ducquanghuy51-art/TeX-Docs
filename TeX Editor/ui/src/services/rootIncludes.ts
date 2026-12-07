/**
 * Editing the root document's `\include` / `\input` lines that pull project files into the compile.
 */

const CHAPTER_CLASSES = new Set(['book', 'report', 'memoir', 'scrbook', 'scrreprt', 'ctexbook', 'ctexrep']);

const escapeRe = (s: string) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');

/** `chapters/a.tex` -> `chapters/a` (how \include / \input reference it). */
export const includeTarget = (path: string) => path.replace(/\.tex$/i, '');

function stripComment(line: string): string {
  for (let i = 0; i < line.length; i++) {
    if (line[i] !== '%') continue;
    let bs = 0;
    for (let j = i - 1; j >= 0 && line[j] === '\\'; j--) bs++;
    if (bs % 2 === 0) return line.slice(0, i);
  }
  return line;
}

/** Whether the root uses chapters (book/report-like class, or already contains \chapter). */
export function rootHasChapters(root: string): boolean {
  const code = root.split('\n').map(stripComment).join('\n');
  const cls = /\\documentclass\s*(?:\[[^\]]*\])?\s*\{([^}]+)\}/.exec(code)?.[1]?.trim();
  return (cls !== undefined && CHAPTER_CLASSES.has(cls)) || /\\chapter\s*\*?\s*\{/.test(code) || /olympiadbook/.test(code);
}

/** Filesystem- and \include-safe name: strips Vietnamese diacritics, spaces -> '-', keeps folders. */
export function slugPath(input: string): string {
  const segments = input
    .replace(/\\/g, '/')
    .split('/')
    .map((seg) =>
      seg
        .normalize('NFD')
        .replace(/[\u0300-\u036f]/g, '')
        .replace(/đ/g, 'd')
        .replace(/Đ/g, 'D')
        .replace(/\.tex$/i, '')
        .toLowerCase()
        .replace(/[^a-z0-9._-]+/g, '-')
        .replace(/^-+|-+$/g, '')
    )
    .filter(Boolean);
  return segments.length ? `${segments.join('/')}.tex` : '';
}

/** Index of the (uncommented) line that includes `path`, or -1. */
export function findIncludeLine(root: string, path: string): number {
  const target = escapeRe(includeTarget(path));
  const re = new RegExp(`\\\\(?:include|input|subfile)\\s*\\{\\s*(?:\\./)?${target}(?:\\.tex)?\\s*\\}`);
  return root.split('\n').findIndex((line) => re.test(stripComment(line)));
}

export const isIncluded = (root: string, path: string) => findIncludeLine(root, path) >= 0;

/** Inserts `\include{…}` (chapter classes) or `\input{…}` just before `\end{document}`. */
export function addInclude(root: string, path: string): string {
  if (isIncluded(root, path)) return root;
  const line = `${rootHasChapters(root) ? '\\include' : '\\input'}{${includeTarget(path)}}`;
  const lines = root.split('\n');
  let end = -1;
  lines.forEach((l, i) => {
    if (/\\end\s*\{document\}/.test(stripComment(l))) end = i;
  });
  if (end < 0) return `${root.replace(/\s*$/, '')}\n${line}\n`;
  lines.splice(end, 0, line, '');
  return lines.join('\n');
}

export function removeInclude(root: string, path: string): string {
  const idx = findIncludeLine(root, path);
  if (idx < 0) return root;
  const lines = root.split('\n');
  lines.splice(idx, 1);
  if (lines[idx] !== undefined && lines[idx].trim() === '' && lines[idx - 1]?.trim() === '') lines.splice(idx, 1);
  return lines.join('\n');
}

/** Points an existing include at the renamed file, keeping the command and any `.tex` suffix style. */
export function renameInclude(root: string, from: string, to: string): string {
  const idx = findIncludeLine(root, from);
  if (idx < 0) return root;
  const lines = root.split('\n');
  const target = escapeRe(includeTarget(from));
  lines[idx] = lines[idx].replace(
    new RegExp(`(\\{\\s*(?:\\./)?)${target}((?:\\.tex)?\\s*\\})`),
    `$1${includeTarget(to)}$2`
  );
  return lines.join('\n');
}

function beginDocumentLine(lines: string[]): number {
  return lines.findIndex((l) => /\\begin\s*\{document\}/.test(stripComment(l)));
}

/** Inserts `\input{…}` just before `\begin{document}` (macros, settings shared by the whole project). */
export function addPreambleInput(root: string, path: string): string {
  if (isIncluded(root, path)) return root;
  const line = `\\input{${includeTarget(path)}}`;
  const lines = root.split('\n');
  const begin = beginDocumentLine(lines);
  if (begin < 0) return `${line}\n${root}`;
  lines.splice(begin, 0, line);
  return lines.join('\n');
}

/**
 * Project files pulled in by the root, in the order they appear (= compile order).
 * `part` limits the search to the preamble or to the document body.
 */
export function includedOrder(
  root: string,
  files: Record<string, string>,
  part: 'all' | 'preamble' | 'body' = 'all'
): string[] {
  const out: string[] = [];
  const lines = root.split('\n');
  const begin = beginDocumentLine(lines);
  for (const [i, line] of lines.entries()) {
    if (part === 'preamble' && (begin < 0 || i >= begin)) continue;
    if (part === 'body' && begin >= 0 && i < begin) continue;
    for (const m of stripComment(line).matchAll(/\\(?:include|input|subfile)\s*\{\s*([^}]+?)\s*\}/g)) {
      const target = m[1].replace(/^\.\//, '');
      const path = files[target] !== undefined ? target : `${includeTarget(target)}.tex`;
      if (files[path] !== undefined && !out.includes(path)) out.push(path);
    }
  }
  return out;
}

/** Swaps the include line of `path` with its neighbour in compile order. */
export function moveInclude(
  root: string,
  files: Record<string, string>,
  path: string,
  direction: 'up' | 'down'
): string {
  const order = includedOrder(root, files, 'body');
  const i = order.indexOf(path);
  const j = direction === 'up' ? i - 1 : i + 1;
  if (i < 0 || j < 0 || j >= order.length) return root;
  const a = findIncludeLine(root, order[i]);
  const b = findIncludeLine(root, order[j]);
  if (a < 0 || b < 0 || a === b) return root;
  const lines = root.split('\n');
  [lines[a], lines[b]] = [lines[b], lines[a]];
  return lines.join('\n');
}

/** Starter content for a new project file: a chapter or section titled with the user's text. */
export function starterContent(title: string, chapters: boolean): string {
  const safe = title.replace(/[\\&%$#_{}~^]/g, (c) => (c === '\\' ? '\\textbackslash{}' : `\\${c}`));
  return `${chapters ? '\\chapter' : '\\section'}{${safe}}\n\n`;
}
