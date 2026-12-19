#!/usr/bin/env node
// Visual gate of the TeX-Style library (plan-002, P1-04). Works on the PDFs built by style-ci.mjs.
//   compare  page images of the new showcase next to the legacy reference, in one HTML page
//   approve  record the hashes of the current pages as the baseline of a style
//   check    fail when a page differs from the approved baseline
// Usage: node scripts/style-visual.mjs <compare|approve|check> [--library <dir>] [--out <dir>] [style ...]
import crypto from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';
import { spawnSync } from 'node:child_process';
import { pathToFileURL } from 'node:url';
import { DEFAULT_LIBRARY, listProjects, parseOptions } from './style-lib.mjs';

const DPI = 72;

const ghostscript = () => (process.platform === 'win32' ? 'rungs' : 'gs');

export function renderPages(pdf, dir) {
  fs.rmSync(dir, { recursive: true, force: true });
  fs.mkdirSync(dir, { recursive: true });
  const result = spawnSync(ghostscript(), ['-dSAFER', '-dBATCH', '-dNOPAUSE', '-sDEVICE=png16m', `-r${DPI}`,
    '-dTextAlphaBits=4', '-dGraphicsAlphaBits=4', '-o', path.join(dir, 'page-%03d.png'), pdf], { encoding: 'utf8' });
  const pages = fs.readdirSync(dir).filter((f) => f.endsWith('.png')).sort();
  if (result.status !== 0 || pages.length === 0) throw new Error(`cannot render ${pdf}`);
  return pages.map((name) => path.join(dir, name));
}

const hash = (file) => crypto.createHash('sha256').update(fs.readFileSync(file)).digest('hex');

/** Pages (1-based) that differ between two lists of hashes, missing and extra pages included. */
export function changedPages(before, after) {
  const pages = [];
  for (let i = 0; i < Math.max(before.length, after.length); i += 1) if (before[i] !== after[i]) pages.push(i + 1);
  return pages;
}

function compareHtml(style, fresh, reference, htmlDir) {
  const cell = (file) => (file
    ? `<img src="${path.relative(htmlDir, file).split(path.sep).map(encodeURIComponent).join('/')}" alt="">`
    : '<p>không có trang</p>');
  const rows = Array.from({ length: Math.max(fresh.length, reference.length) },
    (_, i) => `<tr><th>${i + 1}</th><td>${cell(reference[i])}</td><td>${cell(fresh[i])}</td></tr>`);
  return `<!doctype html><meta charset="utf-8"><title>${style}</title>
<style>table{width:100%;border-collapse:collapse}td{width:49%;vertical-align:top;border:1px solid #999}img{width:100%}</style>
<h1>${style}</h1><table><tr><th></th><th>Bản tham chiếu (${reference.length} trang)</th><th>Bản mới (${fresh.length} trang)</th></tr>
${rows.join('\n')}</table>\n`;
}

export function styleVisual(mode, { library = DEFAULT_LIBRARY, out = path.join(library, 'build', 'ci'), only = [] } = {}) {
  if (!['compare', 'approve', 'check'].includes(mode)) throw new Error(`Unknown mode: ${mode}. Use compare, approve or check.`);
  const styles = listProjects(library).projects.filter((p) => p.kind === 'style' && (only.length === 0 || only.includes(p.name)));
  const results = [];
  for (const style of styles) {
    const baselineFile = path.join(style.dir, 'tests', 'baseline', 'pages.json');
    if (mode === 'check' && !fs.existsSync(baselineFile)) {
      results.push({ style: style.name, status: 'skip', message: 'no approved baseline' });
      continue;
    }
    const pdf = path.join(out, style.name, 'showcase', 'showcase.pdf');
    if (!fs.existsSync(pdf)) {
      results.push({ style: style.name, status: 'fail', message: 'showcase.pdf not built (run style-ci.mjs)' });
      continue;
    }
    const pageDir = path.join(out, style.name, 'pages');
    const pages = renderPages(pdf, pageDir);
    if (mode === 'compare') {
      const referenceDir = path.join(library, 'reference', style.name);
      const reference = fs.existsSync(referenceDir)
        ? fs.readdirSync(referenceDir).filter((f) => f.endsWith('.png')).sort().map((f) => path.join(referenceDir, f))
        : [];
      const html = path.join(out, style.name, 'compare.html');
      fs.writeFileSync(html, compareHtml(style.name, pages, reference, path.dirname(html)));
      results.push({ style: style.name, status: 'pass', message: html });
    } else if (mode === 'approve') {
      fs.mkdirSync(path.dirname(baselineFile), { recursive: true });
      fs.writeFileSync(baselineFile, `${JSON.stringify({ dpi: DPI, pages: pages.map(hash) }, null, 2)}\n`);
      results.push({ style: style.name, status: 'pass', message: `${pages.length} page(s) approved` });
    } else {
      const baseline = JSON.parse(fs.readFileSync(baselineFile, 'utf8'));
      const changed = changedPages(baseline.pages, pages.map(hash));
      results.push({ style: style.name, status: changed.length ? 'fail' : 'pass',
        message: changed.length ? `page(s) changed: ${changed.join(', ')}` : `${pages.length} page(s) unchanged` });
    }
  }
  return results;
}

if (import.meta.url === pathToFileURL(process.argv[1]).href) {
  const options = parseOptions(process.argv.slice(2), { library: DEFAULT_LIBRARY, out: '' });
  const [mode = 'check', ...only] = options._;
  const library = path.resolve(options.library);
  const results = styleVisual(mode, { library, only, ...(options.out && { out: path.resolve(options.out) }) });
  results.forEach((r) => console.log(`${r.status} ${r.style}: ${r.message}`));
  if (results.length === 0) console.log('style-visual: no style (0 projects)');
  process.exitCode = results.length === 0 || results.some((r) => r.status === 'fail') ? 1 : 0;
}
