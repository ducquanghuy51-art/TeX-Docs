#!/usr/bin/env node
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { execSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const ROOT_DIR = path.resolve(__dirname, '..');

const TEX_EXTS = new Set(['.sty', '.cls', '.def', '.lua']);
const COMPUTE_PACKAGES = [
  'FuncCompute',
  'GeoCompute',
  'GraphCompute',
  'LinAlgCompute',
  'ProbCompute',
  'SeqCompute',
  'SetCompute',
  'StatCompute',
  'TrigCompute',
];

function parseArgs(argv) {
  const args = {
    dryRun: false,
    build: false,
    gate: false,
    includeTest: false,
    syncBuiltin: false,
    verbose: false,
    dest: path.join(os.homedir(), '.fasttex', 'packages'),
  };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === '--dry-run') args.dryRun = true;
    else if (a === '--build') args.build = true;
    else if (a === '--gate') args.gate = true;
    else if (a === '--release') {
      args.gate = true;
      args.build = true;
      args.syncBuiltin = true;
    } else if (a === '--include-test') args.includeTest = true;
    else if (a === '--sync-builtin') args.syncBuiltin = true;
    else if (a === '--verbose' || a === '-v') args.verbose = true;
    else if (a === '--dest' && argv[i + 1]) args.dest = path.resolve(argv[++i]);
    else if (a === '--help' || a === '-h') {
      console.log(`Usage: node scripts/sync-packages.mjs [options]
  --dry-run       Preview files without copying
  --gate          Run 'python gate/check.py' in each *Compute package before syncing
  --build         Run 'l3build unpack' in each *Compute package before syncing
  --release       Shorthand for --gate --build --sync-builtin
  --include-test  Include TeX-Style Packages/Test/* packages
  --sync-builtin  Update matching files in TeX Editor/builtin_packages/ from TeX Packages
  --dest <dir>    Target directory (default: ~/.fasttex/packages)
  --verbose, -v   Print every copied file`);
      process.exit(0);
    }
  }
  return args;
}

function isTexPackageFile(name) {
  if (name.endsWith('.code.tex')) return true;
  return TEX_EXTS.has(path.extname(name).toLowerCase());
}

function listPackageFiles(dir) {
  if (!fs.existsSync(dir)) return [];
  return fs
    .readdirSync(dir, { withFileTypes: true })
    .filter((d) => d.isFile() && isTexPackageFile(d.name))
    .map((d) => path.join(dir, d.name));
}

function collectComputePackages(buildFirst, runGate) {
  const baseDir = path.join(ROOT_DIR, 'TeX Packages', 'TeX-Compute Packages');
  const entries = [];

  for (const pkg of COMPUTE_PACKAGES) {
    const pkgDir = path.join(baseDir, pkg);
    if (!fs.existsSync(pkgDir)) continue;

    if (runGate) {
      const gateScript = path.join(pkgDir, 'gate', 'check.py');
      if (fs.existsSync(gateScript)) {
        console.log(`[gate] Running gate/check.py in ${pkg}...`);
        execSync('python gate/check.py', { cwd: pkgDir, stdio: 'inherit' });
      }
    }

    if (buildFirst) {
      console.log(`[build] Running l3build unpack in ${pkg}...`);
      execSync('l3build unpack', { cwd: pkgDir, stdio: 'inherit' });
    }

    const unpackedDir = path.join(pkgDir, 'build', 'unpacked');
    const srcDir = path.join(pkgDir, 'src');
    const unpackedFiles = listPackageFiles(unpackedDir);
    const chosenDir = unpackedFiles.length > 0 ? unpackedDir : srcDir;
    const files = unpackedFiles.length > 0 ? unpackedFiles : listPackageFiles(srcDir);

    // drivers/ holds runtime files that src/ loads. With drivers/PARTS only the
    // assembled .sty files are runtime files; the .code.tex files are their sources.
    const driverDir = path.join(pkgDir, 'drivers');
    const assembled = fs.existsSync(path.join(driverDir, 'PARTS'));
    const seen = new Set(files.map((f) => path.basename(f)));
    for (const f of listPackageFiles(driverDir)) {
      if (assembled && !f.endsWith('.sty')) continue;
      if (!seen.has(path.basename(f))) files.push(f);
    }

    entries.push({
      name: pkg,
      group: 'tex-compute',
      sourceDir: path.relative(ROOT_DIR, chosenDir).replace(/\\/g, '/'),
      files,
    });
  }
  return entries;
}

function collectStylePackages(includeTest) {
  const bookDir = path.join(ROOT_DIR, 'TeX Packages', 'TeX-Style Packages', 'Book');
  const entries = [];

  if (fs.existsSync(bookDir)) {
    for (const cat of fs.readdirSync(bookDir, { withFileTypes: true })) {
      if (!cat.isDirectory() || cat.name.startsWith('_') || cat.name === 'Raw' || cat.name === 'dist' || cat.name === 'tools') {
        continue;
      }
      const catDir = path.join(bookDir, cat.name);
      for (const proj of fs.readdirSync(catDir, { withFileTypes: true })) {
        if (!proj.isDirectory()) continue;
        const srcDir = path.join(catDir, proj.name, 'src');
        const files = listPackageFiles(srcDir);
        if (files.length > 0) {
          entries.push({
            name: proj.name,
            group: 'tex-style',
            sourceDir: path.relative(ROOT_DIR, srcDir).replace(/\\/g, '/'),
            files,
          });
        }
      }
    }
  }

  if (includeTest) {
    const testDir = path.join(ROOT_DIR, 'TeX Packages', 'TeX-Style Packages', 'Test');
    if (fs.existsSync(testDir)) {
      for (const sub of fs.readdirSync(testDir, { withFileTypes: true })) {
        if (!sub.isDirectory()) continue;
        const subDir = path.join(testDir, sub.name);
        const files = listPackageFiles(subDir);
        if (files.length > 0) {
          entries.push({
            name: sub.name,
            group: 'tex-style-test',
            sourceDir: path.relative(ROOT_DIR, subDir).replace(/\\/g, '/'),
            files,
          });
        }
      }
    }
  }

  return entries;
}

function main() {
  const args = parseArgs(process.argv.slice(2));
  const computeEntries = collectComputePackages(args.build, args.gate);
  const styleEntries = collectStylePackages(args.includeTest);
  const allEntries = [...computeEntries, ...styleEntries];

  const seenFiles = new Map();
  let totalFiles = 0;

  if (!args.dryRun) {
    fs.mkdirSync(args.dest, { recursive: true });
  }

  const manifestPackages = [];

  for (const entry of allEntries) {
    const copiedNames = [];
    for (const srcFile of entry.files) {
      const fileName = path.basename(srcFile);
      if (seenFiles.has(fileName)) {
        console.warn(`[warn] Duplicate file "${fileName}" from ${entry.sourceDir} (already seen in ${seenFiles.get(fileName)})`);
      }
      seenFiles.set(fileName, entry.sourceDir);
      copiedNames.push(fileName);
      totalFiles++;

      const destFile = path.join(args.dest, fileName);
      if (args.verbose || args.dryRun) {
        console.log(`${args.dryRun ? '[dry-run]' : '[copy]'} ${entry.sourceDir}/${fileName} -> ${destFile}`);
      }
      if (!args.dryRun) {
        fs.copyFileSync(srcFile, destFile);
      }

      const builtinMirror = path.join(ROOT_DIR, 'TeX Editor', 'builtin_packages', fileName);
      if (args.syncBuiltin && fs.existsSync(builtinMirror)) {
        console.log(`${args.dryRun ? '[dry-run]' : '[sync-builtin]'} ${entry.sourceDir}/${fileName} -> TeX Editor/builtin_packages/${fileName}`);
        if (!args.dryRun) {
          fs.copyFileSync(srcFile, builtinMirror);
        }
      }
    }

    manifestPackages.push({
      name: entry.name,
      group: entry.group,
      sourceDir: entry.sourceDir,
      files: copiedNames,
    });
  }

  const manifest = {
    generatedAt: new Date().toISOString(),
    workspaceRoot: ROOT_DIR,
    destDir: args.dest,
    packageCount: manifestPackages.length,
    fileCount: totalFiles,
    packages: manifestPackages,
  };

  if (!args.dryRun) {
    fs.writeFileSync(path.join(args.dest, 'manifest.json'), JSON.stringify(manifest, null, 2) + '\n', 'utf8');
  }

  console.log(
    `\n${args.dryRun ? '[dry-run] Would sync' : '[done] Synced'} ${totalFiles} files from ${manifestPackages.length} packages into ${args.dest}`
  );
}

main();
