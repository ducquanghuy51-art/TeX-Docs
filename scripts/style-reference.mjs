#!/usr/bin/env node
// P0-03: render reference page images of the frozen Book/ library into Library/reference/ (not committed).
// Usage: node scripts/style-reference.mjs [new-style-name ...]
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const BOOK = path.join(ROOT, 'TeX Packages', 'TeX-Style Packages', 'Book');
const OUT = path.join(ROOT, 'TeX Packages', 'TeX-Style Packages', 'Library', 'reference');

export const STYLES = {
  'book-01': 'calculus-classic', 'book-02': 'further-pure', 'book-03': 'solution-manual',
  'book-04': 'highschool-vn', 'book-05': 'olympiad-contest', 'book-06': 'olympiad-topic',
  'book-07': 'cornell', 'book-08': 'physics-university', 'book-09': 'calculus-modern',
  'book-10': 'pure-mathematics', 'book-11': 'physics-diploma', 'book-12': 'math-coursebook',
  'book-13': 'math-lower-secondary', 'book-14': 'math-topics',
};

// book-12 needs licensed fonts: stand-ins from TeX Live, for the reference rendering only.
const STAND_INS = {
  texgyreheros: ['Dax-Regular', 'Dax-Medium', 'Dax-MediumItalic', 'Dax-Bold', 'Dax-Black', 'Dax-Italic',
    'Formata-Light', 'Formata-LightItalic', 'Formata-Regular', 'Formata-Italic', 'Formata-Medium',
    'Formata-Bold', 'Formata-BoldCondensed'],
  texgyretermes: ['MinionPro-Regular', 'MinionPro-It', 'MinionPro-Bold'],
};

function projects() {
  return fs.readdirSync(BOOK, { withFileTypes: true })
    .filter((c) => c.isDirectory() && /^0\d-/.test(c.name))
    .flatMap((c) => fs.readdirSync(path.join(BOOK, c.name))
      .filter((p) => p.startsWith('book-'))
      .map((p) => ({ id: p.slice(0, 7), dir: path.join(BOOK, c.name, p) })));
}

function run(cmd, args, options = {}) {
  return spawnSync(cmd, args, { encoding: 'utf8', timeout: 420000, ...options });
}

function standInFonts(work) {
  const dir = path.join(work, 'examples', 'fonts'); // the package default is ./fonts/
  fs.mkdirSync(dir);
  for (const [family, names] of Object.entries(STAND_INS)) {
    for (const name of names) {
      const style = /Bold.*Italic/.test(name) ? 'bolditalic'
        : /Bold|Black/.test(name) ? 'bold' : /Italic|-It$/.test(name) ? 'italic' : 'regular';
      const source = run('kpsewhich', [`${family}-${style}.otf`]).stdout.trim();
      if (!source) throw new Error(`stand-in font not found: ${family}-${style}.otf`);
      fs.copyFileSync(source, path.join(dir, `${name}.otf`));
    }
  }
}

/** Compile showcase.tex in a temporary copy; fall back to the committed PDF. */
function buildPdf({ id, dir }) {
  const work = fs.mkdtempSync(path.join(os.tmpdir(), `style-ref-${id}-`));
  for (const sub of ['src', 'examples']) fs.cpSync(path.join(dir, sub), path.join(work, sub), { recursive: true });
  const w = work.replace(/\\/g, '/');
  const env = { ...process.env, TEXINPUTS: `${w}/src//;${w}/examples//;`, LUAINPUTS: `${w}/src//;` };
  const engine = id === 'book-01' ? '-pdf' : '-lualatex';
  const args = [engine, '-norc', '-interaction=nonstopmode', '-halt-on-error', '-outdir=../out'];
  if (id === 'book-12') standInFonts(work);
  args.push('showcase.tex');
  const result = run('latexmk', args, { cwd: path.join(work, 'examples'), env });
  const built = path.join(work, 'out', 'showcase.pdf');
  if (result.status === 0 && fs.existsSync(built)) {
    return { pdf: built, source: id === 'book-12' ? 'built-with-stand-in-fonts' : 'built', work };
  }
  const committed = path.join(dir, 'examples', 'showcase.pdf');
  if (fs.existsSync(committed)) return { pdf: committed, source: 'committed-pdf', work };
  const log = path.join(work, 'out', 'showcase.log');
  const error = fs.existsSync(log) ? (fs.readFileSync(log, 'latin1').match(/^! .*$/m)?.[0] ?? '') : result.stderr;
  return { pdf: null, source: 'failed', error, work };
}

const wanted = new Set(process.argv.slice(2));
let failed = 0;
for (const project of projects()) {
  const style = STYLES[project.id];
  if (wanted.size && !wanted.has(style)) continue;
  const { pdf, source, error, work } = buildPdf(project);
  if (!pdf) {
    console.log(`${project.id} ${style}: FAILED ${error} (${work})`);
    failed += 1;
    continue;
  }
  const out = path.join(OUT, style);
  fs.rmSync(out, { recursive: true, force: true });
  fs.mkdirSync(out, { recursive: true });
  const render = run('rungs', ['-dSAFER', '-dBATCH', '-dNOPAUSE', '-sDEVICE=png16m', '-r72',
    '-dTextAlphaBits=4', '-dGraphicsAlphaBits=4', '-o', path.join(out, 'page-%03d.png'), pdf]);
  const pages = fs.readdirSync(out).filter((f) => f.endsWith('.png')).length;
  if (render.status !== 0 || pages === 0) {
    console.log(`${project.id} ${style}: RENDER FAILED`);
    failed += 1;
    continue;
  }
  fs.copyFileSync(pdf, path.join(out, 'reference.pdf'));
  fs.writeFileSync(path.join(out, 'info.json'), JSON.stringify({ legacy: project.id, source, pages }, null, 2) + '\n');
  fs.rmSync(work, { recursive: true, force: true });
  console.log(`${project.id} ${style}: ${pages} pages (${source})`);
}
process.exit(failed ? 1 : 0);
