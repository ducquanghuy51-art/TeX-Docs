#!/usr/bin/env node
// Clean-install test for the *Compute packages.
// Installs every package into an empty TDS tree and syncs into an empty folder,
// checks that each runtime file of src/ and drivers/ arrived in both, then loads
// every package from each of them with every engine.
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { execFile } from 'node:child_process';
import { promisify } from 'node:util';
import { fileURLToPath } from 'node:url';

const run = promisify(execFile);
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const COMPUTE_DIR = path.join(ROOT, 'TeX Packages', 'TeX-Compute Library');
const ENGINES = ['pdflatex', 'xelatex', 'lualatex'];
const PACKAGES = {
  core: 'tccore',
  FuncCompute: 'fastfunc',
  GeoCompute: 'fastgeo',
  GraphCompute: 'fastgraph',
  LinAlgCompute: 'fastlinalg',
  ProbCompute: 'fastprob',
  SeqCompute: 'fastseq',
  SetCompute: 'fastset',
  StatCompute: 'faststat',
  TrigCompute: 'fasttrig',
};

const onlyAt = process.argv.indexOf('--only');
const only = onlyAt > 0 ? process.argv[onlyAt + 1] : null;
if (onlyAt > 0 && !PACKAGES[only]) {
  console.error(`Unknown package: ${only}. Expected one of: ${Object.keys(PACKAGES).join(', ')}`);
  process.exit(2);
}
const selected = Object.entries(PACKAGES).filter(([dir]) => !only || dir === only);

const work = fs.mkdtempSync(path.join(os.tmpdir(), 'texdocs-clean-'));
const tree = path.join(work, 'tree');
const synced = path.join(work, 'sync');
const emptyHome = path.join(work, 'empty-home');
const loadDir = path.join(work, 'load');
for (const d of [tree, synced, emptyHome, loadDir]) fs.mkdirSync(d);

const failures = [];

function isRuntimeFile(name) {
  return name.endsWith('.code.tex') || /\.(sty|cls|def|lua)$/i.test(name);
}

function runtimeFiles(pkgDir) {
  const list = (sub) => {
    const dir = path.join(pkgDir, sub);
    if (!fs.existsSync(dir)) return [];
    // In a folder with PARTS the .code.tex files are sources of the assembled .sty.
    const assembled = fs.existsSync(path.join(dir, 'PARTS'));
    return fs.readdirSync(dir).filter(isRuntimeFile).filter((n) => !assembled || n.endsWith('.sty'));
  };
  return [...new Set([...list('src'), ...list('drivers')])];
}

function filesBelow(dir) {
  return new Set(
    fs.readdirSync(dir, { recursive: true, withFileTypes: true })
      .filter((d) => d.isFile())
      .map((d) => d.name),
  );
}

function errorLine(logFile) {
  if (!fs.existsSync(logFile)) return 'no log written';
  const lines = fs.readFileSync(logFile, 'utf8').split(/\r?\n/);
  const at = lines.findIndex((l) => l.startsWith('!'));
  return at < 0 ? 'no error line in log' : lines.slice(at, at + 3).join(' ').trim();
}

async function load(source, engine, pkg, option) {
  const job = `${source}-${engine}-${pkg}-${option || 'default'}`;
  fs.writeFileSync(
    path.join(loadDir, `${job}.tex`),
    `\\documentclass{article}\\usepackage[${option}]{${pkg}}\\begin{document}x\\end{document}\n`,
  );
  const env = { ...process.env };
  delete env.TEXINPUTS;
  env.TEXMFHOME = source === 'install' ? tree : emptyHome;
  if (source === 'sync') env.TEXINPUTS = `.${path.delimiter}${synced}${path.delimiter}`;
  try {
    await run(engine, ['-interaction=nonstopmode', '-halt-on-error', `${job}.tex`], {
      cwd: loadDir, env, timeout: 300_000, maxBuffer: 16 * 1024 * 1024,
    });
  } catch (error) {
    const reason = error.code === 'ENOENT' ? `${engine} not found on PATH` : errorLine(path.join(loadDir, `${job}.log`));
    failures.push(`load ${job}: ${reason}`);
  }
}

console.log(`Clean-install test in ${work}`);

for (const [dir] of selected) {
  process.stdout.write(`  install ${dir}\n`);
  try {
    await run('l3build', ['install', '--texmfhome', tree], {
      cwd: path.join(COMPUTE_DIR, dir), maxBuffer: 16 * 1024 * 1024,
    });
  } catch (error) {
    failures.push(`install ${dir}: ${error.message}`);
  }
}

try {
  await run(process.execPath, [path.join(ROOT, 'scripts', 'sync-packages.mjs'), '--dest', synced], {
    maxBuffer: 16 * 1024 * 1024,
  });
} catch (error) {
  failures.push(`sync: ${error.message}`);
}

const inTree = filesBelow(tree);
const inSync = filesBelow(synced);
for (const [dir] of selected) {
  for (const name of runtimeFiles(path.join(COMPUTE_DIR, dir))) {
    if (!inTree.has(name)) failures.push(`${dir}: ${name} is not installed`);
    if (!inSync.has(name)) failures.push(`${dir}: ${name} is not synced`);
  }
}

const jobs = [];
for (const [, pkg] of selected) {
  for (const engine of ENGINES) {
    jobs.push(['install', engine, pkg, ''], ['install', engine, pkg, 'all'], ['sync', engine, pkg, 'all']);
  }
}
console.log(`  loading ${jobs.length} documents`);
const queue = [...jobs];
await Promise.all(
  Array.from({ length: Math.min(4, os.cpus().length) }, async () => {
    while (queue.length) await load(...queue.shift());
  }),
);

if (failures.length) {
  console.error(`\nClean-install test FAILED (${failures.length}); logs kept in ${work}`);
  for (const f of failures) console.error(`  ${f}`);
  process.exit(1);
}
fs.rmSync(work, { recursive: true, force: true });
console.log(`\nClean-install test passed: ${selected.length} packages, ${jobs.length} loads.`);
