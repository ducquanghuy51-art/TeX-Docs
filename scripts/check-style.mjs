#!/usr/bin/env node
// Static gates G0 (structure) and G2 (lint) of TSS 2.0 for the TeX-Style library (plan-002, P1-02).
// Usage: node scripts/check-style.mjs [--library <dir>]
// Exit code: 0 no errors, 1 errors or no project at all.
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import { DEFAULT_LIBRARY, ROOT, installFiles, isRuntimeFile, listProjects, parseOptions, walk } from './style-lib.mjs';

const REQUIRED = ['README.md', 'CHANGELOG.md', 'build.lua', '.latexmkrc', 'src', 'examples', 'docs'];
const ALLOWED_DIRS = new Set(['src', 'testfiles', 'examples', 'docs', 'tests', 'design', 'build']);
const KEBAB = /^[a-z0-9]+(-[a-z0-9]+)*$/;
const FORBIDDEN_COMMANDS = /\\(def|edef|xdef|gdef|let|newcommand|renewcommand|providecommand|@ifnextchar|DeclareOption)(?![A-Za-z_:@])/g;
const COLOR_NUMBER = /\\(definecolor|providecolor|colorlet)\b[^\n]*\{\s*(HTML|cmyk|CMYK|rgb|RGB|gray)\s*\}\s*\{|\\(color|textcolor)\s*\[\s*(HTML|cmyk|CMYK|rgb|RGB|gray)\s*\]/;

const stripComment = (line) => line.replace(/(^|[^\\])%.*$/, '$1');

/** Balanced {...} group starting at or after `from`; returns [content, end] or null. */
function group(text, from) {
  const open = text.indexOf('{', from);
  if (open < 0) return null;
  let depth = 0;
  for (let i = open; i < text.length; i += 1) {
    if (text[i] === '\\') { i += 1; continue; }
    if (text[i] === '{') depth += 1;
    else if (text[i] === '}' && (depth -= 1) === 0) return [text.slice(open + 1, i), i + 1];
  }
  return null;
}

/** The component list core declares, and the component names a file uses or implements literally. */
function components(code) {
  const names = (re) => [...code.matchAll(re)].map((m) => m[1]);
  const declared = code.match(/\\clist_const:Nn\s*\\c_tsbook_components_clist\s*\{([^}]*)\}/);
  const used = names(/\\tsbook_use:n\s*\{\s*([a-z][a-z/-]*)\s*\}/g);
  for (const env of names(/\\__tsbook_new_env:nn\s*\{[^}]*\}\s*\{\s*([a-z-]+)\s*\}/g)) used.push(`${env}/begin`, `${env}/end`);
  used.push(...names(/\\__tsbook_heading:nnn\s*\{\s*([a-z-]+)\s*\}/g));
  return {
    declared: declared ? declared[1].split(',').map((c) => c.trim()).filter(Boolean) : [],
    used,
    implemented: names(/\\tsbook_implement:nn\s*\{\s*([a-z][a-z/-]*)\s*\}/g),
  };
}

export function checkLibrary(library = DEFAULT_LIBRARY) {
  const errors = [];
  const warnings = [];
  const { projects, planned } = listProjects(library);
  const rel = (file) => path.relative(library, file).replace(/\\/g, '/');
  const error = (rule, where, message) => errors.push(`${rule} ${where}: ${message}`);
  const warn = (rule, where, message) => warnings.push(`${rule} ${where}: ${message}`);

  if (projects.length === 0) error('G0', rel(library) || '.', 'no project to check (0 projects)');

  const declared = new Set();
  const coreUsed = new Set();
  const styleImplemented = [];

  for (const project of projects) {
    const { name, kind, dir } = project;
    const where = rel(dir);
    const required = kind === 'core' ? [...REQUIRED, 'testfiles'] : REQUIRED;
    for (const entry of required) {
      if (!fs.existsSync(path.join(dir, entry))) error('STR-1', where, `missing ${entry}`);
    }
    for (const d of fs.readdirSync(dir, { withFileTypes: true })) {
      if (d.isDirectory() && !ALLOWED_DIRS.has(d.name)) error('STR-3', `${where}/${d.name}`, 'directory not in the standard layout');
    }
    if (kind === 'style' && !KEBAB.test(name)) error('ID-1', where, 'style name is not kebab-case');

    const src = path.join(dir, 'src');
    const main = kind === 'core' ? 'tsbook.cls' : `tsstyle-${name}.sty`;
    if (fs.existsSync(src) && !fs.existsSync(path.join(src, main))) error('SRC-1', where, `missing src/${main}`);

    const emptyDirs = (d) => {
      if (!fs.existsSync(d)) return;
      const entries = fs.readdirSync(d, { withFileTypes: true });
      if (entries.length === 0) error('SRC-8', rel(d), 'empty directory');
      entries.filter((e) => e.isDirectory()).forEach((e) => emptyDirs(path.join(d, e.name)));
    };
    emptyDirs(src);

    const installed = new Set(installFiles(project));
    for (const file of walk(src)) {
      if (!installed.has(file)) error('SRC-6', rel(file), 'only runtime files and assets/ belong in src/');
    }

    const own = kind === 'core' ? /^tsbook(\.cls$|-[a-z0-9-]+(\.code\.tex|\.(sty|def|lua))$)/
      : new RegExp(`^tsstyle-${name}(-[a-z0-9-]+)?(\\.code\\.tex|\\.(sty|def|lua))$`);

    for (const file of installed) {
      const base = path.basename(file);
      if (!isRuntimeFile(base)) continue;
      const at = rel(file);
      if (!own.test(base)) error('ID-3', at, `file name must follow ${own.source}`);

      const text = fs.readFileSync(file, 'utf8');
      const lines = text.split('\n');
      if (text.charCodeAt(0) === 0xfeff) error('LNG-10', at, 'byte order mark');
      if (text.includes('\r')) error('LNG-10', at, 'CRLF line endings (use LF)');
      if (text.includes('\t')) error('LNG-10', at, 'tab characters');
      const long = lines.filter((l) => l.replace(/\r$/, '').length > 100).length;
      if (long) warn('LNG-10', at, `${long} line(s) over 100 columns`);
      if (lines.length > 1500) error('SRC-4', at, `${lines.length} lines (limit 1500)`);
      else if (lines.length > 800) warn('SRC-4', at, `${lines.length} lines (keep under 800)`);

      if (base.endsWith('.lua')) continue;
      const isLatexPackage = /\.(sty|cls)$/.test(base);
      if (isLatexPackage && !/\\ProvidesExpl(Package|Class)\b/.test(text)) error('LNG-2', at, 'missing \\ProvidesExplPackage or \\ProvidesExplClass');

      // Raw LaTeX2e is allowed only between \ExplSyntaxOff and \ExplSyntaxOn, with a comment giving the reason.
      // Colour numbers are allowed in token files and between "% <tokens>" and "% </tokens>".
      const tokenFile = base === 'tsbook-tokens.sty' || base.endsWith('.def') || /-tokens\.sty$/.test(base);
      let raw = false;
      let tokens = false;
      lines.forEach((line, i) => {
        const n = `${at}:${i + 1}`;
        if (/^\s*%\s*<tokens>/.test(line)) tokens = true;
        if (/^\s*%\s*<\/tokens>/.test(line)) tokens = false;
        const code = stripComment(line);
        if (/\\ExplSyntaxOff\b/.test(code)) {
          raw = true;
          if (!/%/.test(line) && !/^\s*%/.test(lines[i - 1] ?? '')) error('LNG-5', n, '\\ExplSyntaxOff without a comment giving the reason');
        }
        if (/\\ExplSyntaxOn\b/.test(code)) raw = false;
        if (!raw) {
          for (const m of code.matchAll(FORBIDDEN_COMMANDS)) error(m[1] === 'DeclareOption' ? 'LNG-3' : 'LNG-5', n, `\\${m[1]} is not allowed`);
        }
        if (!tokenFile && !tokens && COLOR_NUMBER.test(code)) error('TOK-1', n, 'numeric colour outside a token block');
        if (/\\(RequirePackage|usepackage)\s*(\[[^\]]*\])?\s*\{[^}]*\b(kvoptions|keyval)\b/.test(code)) error('LNG-3', n, 'kvoptions/keyval are not allowed');
        const load = code.match(/\\(?:RequirePackage|usepackage|LoadClass|input|file_input:n)\s*(?:\[[^\]]*\])?\s*\{\s*([^}]*)\}/);
        if (load && /[/\\]/.test(load[1].replace(/\\[A-Za-z_:]+/g, ''))) error('SRC-3', n, `load by bare file name, not "${load[1].trim()}"`);
        const other = code.match(/\b(tsstyle-[a-z0-9-]+)/);
        if (kind === 'style' && load && other && !other[1].startsWith(`tsstyle-${name}`)) error('SRC-2', n, `a style must not load ${other[1]}`);
      });

      const code = lines.map(stripComment).join('\n');
      for (let at2 = code.indexOf('\\keys_define:'); at2 >= 0; at2 = code.indexOf('\\keys_define:', at2 + 1)) {
        const module = group(code, at2);
        const body = module && group(code, module[1]);
        if (!body) continue;
        for (const m of body[0].matchAll(/(?:^|[,{])\s*([^\s,{}=]+)\s*\.[a-z_]+(?::[A-Za-z]*)?\s*(?:=|,|\})/gm)) {
          if (m[1].includes('#')) continue; // key name passed in as an argument
          if (!m[1].split('/').every((part) => KEBAB.test(part))) error('LNG-7', at, `key "${m[1]}" is not kebab-case`);
        }
      }
      for (const m of code.matchAll(/\\(?:New|Renew|Provide|Declare)(?:Expandable)?Document(Command|Environment)\s*/g)) {
        const target = code.slice(m.index + m[0].length).match(/^\{?\s*\\?([A-Za-z]+)/)?.[1] ?? '';
        const targetEnd = m[1] === 'Environment' || code[m.index + m[0].length] === '{'
          ? group(code, m.index + m[0].length)?.[1]
          : m.index + m[0].length + 1 + target.length;
        const spec = targetEnd && group(code, targetEnd)?.[0];
        if (spec && /\bg\b/.test(spec.replace(/\{[^{}]*\}/g, ''))) error('LNG-7', at, `${target}: argument type g is not allowed`);
        if (kind === 'style' && /^Book/.test(target)) error('API-1', at, `a style must not define ${target}; use \\tsbook_implement:nn`);
      }

      const found = components(code);
      if (kind === 'core') {
        found.used.forEach((c) => coreUsed.add(c));
        found.declared.forEach((c) => declared.add(c));
      } else {
        found.implemented.forEach((c) => styleImplemented.push([c, at]));
      }
    }

    const testfiles = path.join(dir, 'testfiles');
    for (const lvt of walk(testfiles).filter((f) => f.endsWith('.lvt'))) {
      const at = rel(lvt);
      if (!/\\TYPE\b/.test(fs.readFileSync(lvt, 'utf8'))) error('QA-2', at, 'test has no \\TYPE marker');
      const tlg = lvt.replace(/\.lvt$/, '.tlg');
      const body = fs.existsSync(tlg)
        ? fs.readFileSync(tlg, 'utf8').split(/\r?\n/).filter((l) => l && !/^(This is a generated file|Don't change this file)/.test(l))
        : [];
      if (body.length === 0) error('QA-2', at, 'reference log (.tlg) is missing or empty');
    }
  }

  // API-1: core declares every component (\BookCheckComplete then finds missing presentations
  // at build time); a style may only implement a declared one.
  if (projects.some((p) => p.kind === 'core') && declared.size === 0) error('API-1', 'core', 'no \\c_tsbook_components_clist declared');
  for (const name of coreUsed) {
    if (declared.size > 0 && !declared.has(name)) error('API-1', 'core', `component "${name}" is used but not declared`);
  }
  for (const [name, at] of styleImplemented) {
    if (declared.size > 0 && !declared.has(name)) error('API-1', at, `implements unknown component "${name}"`);
  }

  // ID-4: installed names are unique over the whole repository, Compute packages included.
  const owners = new Map();
  const computeDir = path.join(ROOT, 'TeX Packages', 'TeX-Compute Library');
  const compute = fs.readdirSync(computeDir, { withFileTypes: true })
    .filter((d) => d.isDirectory() && (d.name === 'core' || d.name.endsWith('Compute')))
    .flatMap((d) => [...new Set(['src', 'drivers']
      .flatMap((s) => walk(path.join(computeDir, d.name, s)))
      .filter((f) => isRuntimeFile(path.basename(f)))
      .map((f) => path.basename(f).toLowerCase()))].map((base) => [base, `${d.name}`]));
  const style = projects.flatMap((p) => installFiles(p).map((f) => [path.basename(f).toLowerCase(), rel(f)]));
  for (const [base, from] of [...compute, ...style]) owners.set(base, [...(owners.get(base) ?? []), from]);
  for (const [base] of style) {
    if (owners.get(base)?.length > 1) {
      error('ID-4', base, `name used by ${owners.get(base).join(', ')}`);
      owners.delete(base);
    }
  }

  return { errors, warnings, projects, planned };
}

if (import.meta.url === pathToFileURL(process.argv[1]).href) {
  const options = parseOptions(process.argv.slice(2), { library: DEFAULT_LIBRARY });
  const { errors, warnings, projects, planned } = checkLibrary(path.resolve(options.library));
  warnings.forEach((w) => console.log(`warning ${w}`));
  errors.forEach((e) => console.log(`error ${e}`));
  console.log(`check-style: ${projects.length} project(s), ${planned.length} planned style(s), ${errors.length} error(s), ${warnings.length} warning(s)`);
  process.exitCode = errors.length ? 1 : 0;
}
