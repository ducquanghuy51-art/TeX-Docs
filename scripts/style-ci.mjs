#!/usr/bin/env node
// Clean-install gate (G1, G4) of the TeX-Style library (plan-002, P1-03): sync into an empty folder,
// then build core's conformance.tex and every style's showcase.tex with that folder only.
// Usage: node scripts/style-ci.mjs [--library <dir>] [--out <dir>] [--jobs 4] [--timeout <seconds>] [style ...]
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { spawn, spawnSync } from 'node:child_process';
import { pathToFileURL } from 'node:url';
import { DEFAULT_LIBRARY, ROOT, listProjects, parseOptions } from './style-lib.mjs';

export const DEFAULT_OUT = path.join(DEFAULT_LIBRARY, 'build', 'ci');

/** Run a command; on timeout kill the whole process tree (latexmk starts the engine). */
function run(command, args, { timeout, ...options }) {
  return new Promise((resolve) => {
    const child = spawn(command, args, { ...options, stdio: 'ignore', detached: process.platform !== 'win32' });
    let timedOut = false;
    const timer = setTimeout(() => {
      timedOut = true;
      if (process.platform === 'win32') spawnSync('taskkill', ['/pid', String(child.pid), '/t', '/f']);
      else process.kill(-child.pid, 'SIGKILL');
    }, timeout);
    child.on('error', (error) => { clearTimeout(timer); resolve({ status: null, error: error.message }); });
    child.on('close', (status) => { clearTimeout(timer); resolve({ status, timedOut }); });
  });
}

/** What makes a build fail even though the engine produced a PDF. */
export function inspectLog(text) {
  const problems = [];
  const first = text.match(/^! .*(\r?\n.*){0,2}/m);
  if (first) problems.push(first[0].replace(/\s+/g, ' '));
  const missing = text.match(/^Missing character: .*$/gm);
  if (missing) problems.push(`${missing.length} missing character(s): ${missing[0]}`);
  if (/There were undefined references|There were undefined citations/.test(text)) problems.push('undefined references');
  const overfull = [...text.matchAll(/^Overfull \\hbox \((\d+(?:\.\d+)?)pt too wide\)/gm)].filter((m) => Number(m[1]) > 1).length;
  return { problems, overfull };
}

async function buildOne({ style, document, sourceDir, tex }, { flat, out, timeout }) {
  const work = path.join(out, style, document);
  fs.rmSync(work, { recursive: true, force: true });
  fs.mkdirSync(work, { recursive: true });
  if (tex === 'showcase.tex') fs.cpSync(sourceDir, work, { recursive: true });
  else fs.copyFileSync(path.join(sourceDir, tex), path.join(work, tex));
  // Only the copy of the example and the flat install; the empty entry adds the TeX distribution.
  const search = ['.', flat, ''].join(path.delimiter);
  const env = { ...process.env, TEXINPUTS: search, LUAINPUTS: search };
  const args = ['-lualatex', '-norc', '-interaction=nonstopmode', '-halt-on-error', `-jobname=${document}`];
  if (document === 'conformance') args.push(`-usepretex=\\def\\ConformanceStyle{${style}}`);
  args.push(tex);
  const result = await run('latexmk', args, { cwd: work, env, timeout });
  const logFile = path.join(work, `${document}.log`);
  const { problems, overfull } = inspectLog(fs.existsSync(logFile) ? fs.readFileSync(logFile, 'utf8') : '');
  if (result.timedOut) problems.unshift(`timed out after ${timeout / 1000} s`);
  else if (result.status !== 0 && problems.length === 0) problems.push(result.error ?? `latexmk exit code ${result.status}`);
  return { style, document, problems, overfull, pdf: path.join(work, `${document}.pdf`) };
}

export async function styleCi({ library = DEFAULT_LIBRARY, out = DEFAULT_OUT, jobs = 4, timeout = 300, only = [] } = {}) {
  const { projects } = listProjects(library);
  const core = projects.find((p) => p.kind === 'core');
  const styles = projects.filter((p) => p.kind === 'style' && (only.length === 0 || only.includes(p.name)));
  const unknown = only.filter((name) => !styles.some((s) => s.name === name));
  if (!core || styles.length === 0 || unknown.length) {
    const reason = !core ? 'no core project' : unknown.length ? `unknown style: ${unknown.join(', ')}` : 'no style to build (0 projects)';
    return { fatal: reason, results: [] };
  }

  const flat = fs.mkdtempSync(path.join(os.tmpdir(), 'style-ci-flat-'));
  const sync = spawnSync(process.execPath, [path.join(ROOT, 'scripts', 'sync-packages.mjs'), '--library', library, '--dest', flat], { encoding: 'utf8' });
  if (sync.status !== 0) return { fatal: `sync failed: ${sync.stderr || sync.stdout}`, results: [] };

  const queue = [];
  const results = [];
  for (const style of styles) {
    for (const [document, sourceDir] of [['conformance', path.join(core.dir, 'examples')], ['showcase', path.join(style.dir, 'examples')]]) {
      const tex = `${document}.tex`;
      if (fs.existsSync(path.join(sourceDir, tex))) queue.push({ style: style.name, document, sourceDir, tex });
      else results.push({ style: style.name, document, problems: [`missing ${tex}`], overfull: 0 });
    }
  }
  const options = { flat, out: path.resolve(out), timeout: timeout * 1000 };
  const worker = async () => {
    for (let job = queue.shift(); job; job = queue.shift()) results.push(await buildOne(job, options));
  };
  await Promise.all(Array.from({ length: Math.max(1, jobs) }, worker));
  fs.rmSync(flat, { recursive: true, force: true });
  results.sort((a, b) => `${a.style}/${a.document}`.localeCompare(`${b.style}/${b.document}`));
  return { results };
}

if (import.meta.url === pathToFileURL(process.argv[1]).href) {
  const options = parseOptions(process.argv.slice(2), { library: DEFAULT_LIBRARY, out: DEFAULT_OUT, jobs: 4, timeout: 300 });
  const { fatal, results } = await styleCi({ ...options, library: path.resolve(options.library), only: options._ });
  for (const r of results) {
    const note = r.overfull ? ` (${r.overfull} overfull box(es) over 1pt)` : '';
    console.log(`${r.problems.length ? 'FAIL' : 'pass'} ${r.style} ${r.document}${note}${r.problems.map((p) => `\n     ${p}`).join('')}`);
  }
  const failed = results.filter((r) => r.problems.length).length;
  console.log(fatal ? `style-ci: ${fatal}` : `style-ci: ${results.length - failed}/${results.length} build(s) passed; output in ${path.resolve(options.out)}`);
  process.exitCode = fatal || failed ? 1 : 0;
}
