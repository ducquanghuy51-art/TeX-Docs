param(
    [Parameter(Position = 0)]
    [ValidateSet("status", "sync", "release-sync", "editor", "check-compute", "test-demos", "test-install", "verify-all", "help")]
    [string]$Command = "help",
    [string]$Demo = ""
)

$ErrorActionPreference = "Stop"
$rootDir = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
$editorDir = Join-Path $rootDir "TeX Editor"
$uiDir = Join-Path $editorDir "ui"
$computeDir = Join-Path $rootDir "TeX Packages\TeX-Compute Library"

function Invoke-ComputeGates {
    $pkgs = @(
        "core", "FuncCompute", "GeoCompute", "GraphCompute",
        "LinAlgCompute", "ProbCompute", "SeqCompute",
        "SetCompute", "StatCompute", "TrigCompute"
    )
    $failed = @()
    foreach ($pkg in $pkgs) {
        $pkgDir = Join-Path $computeDir $pkg
        $gate = Join-Path $pkgDir "gate\check.py"
        if (Test-Path $gate) {
            Write-Host "=== Checking $pkg ===" -ForegroundColor Cyan
            Push-Location $pkgDir
            try {
                python gate/check.py
                if ($LASTEXITCODE -ne 0) {
                    $failed += $pkg
                }
            } finally {
                Pop-Location
            }
        }
    }
    if ($failed.Count -gt 0) {
        Write-Host "`nFailed packages: $($failed -join ', ')" -ForegroundColor Red
        return 1
    }
    Write-Host "`nAll Compute gate checks passed." -ForegroundColor Green
    return 0
}

switch ($Command) {
    "sync" {
        & (Join-Path $rootDir "scripts\sync-packages.ps1")
        exit $LASTEXITCODE
    }
    "release-sync" {
        & (Join-Path $rootDir "scripts\sync-packages.ps1") -Release
        exit $LASTEXITCODE
    }
    "editor" {
        & (Join-Path $rootDir "scripts\sync-packages.ps1")
        if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
        Push-Location $uiDir
        try {
            npm run build
            if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
        } finally {
            Pop-Location
        }
        Push-Location $editorDir
        try {
            cargo build --manifest-path src-tauri/Cargo.toml --bin fasttex-studio
            if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
            $exePath = Join-Path $editorDir "target\debug\fasttex-studio.exe"
            $proc = Start-Process -FilePath $exePath -WorkingDirectory $editorDir -WindowStyle Normal -PassThru
            Write-Host "FastTeX Studio launched (PID $($proc.Id))." -ForegroundColor Green
            Wait-Process -Id $proc.Id
            exit 0
        } finally {
            Pop-Location
        }
    }
    "check-compute" {
        exit (Invoke-ComputeGates)
    }
    "test-install" {
        node (Join-Path $rootDir "scripts\test-clean-install.mjs")
        exit $LASTEXITCODE
    }
    "test-demos" {
        & (Join-Path $rootDir "scripts\sync-packages.ps1") -SyncBuiltin
        if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
        Push-Location $editorDir
        try {
            if ($Demo) {
                $env:DEMO = $Demo
            } else {
                Remove-Item Env:DEMO -ErrorAction SilentlyContinue
            }
            cargo test -p fasttex-daemon --test demo_projects -- --ignored --nocapture
            exit $LASTEXITCODE
        } finally {
            Remove-Item Env:DEMO -ErrorAction SilentlyContinue
            Pop-Location
        }
    }
    "verify-all" {
        $gateCode = Invoke-ComputeGates
        if ($gateCode -ne 0) { exit $gateCode }

        Write-Host "`n=== Clean-install test ===" -ForegroundColor Cyan
        node (Join-Path $rootDir "scripts\test-clean-install.mjs")
        if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

        & (Join-Path $rootDir "scripts\sync-packages.ps1") -SyncBuiltin
        if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

        Push-Location $editorDir
        try {
            Write-Host "`n=== Rust Tests (packages) ===" -ForegroundColor Cyan
            cargo test --manifest-path src-tauri/Cargo.toml commands::packages
            if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
        } finally {
            Pop-Location
        }

        Push-Location $uiDir
        try {
            Write-Host "`n=== UI Vitest ===" -ForegroundColor Cyan
            npm test
            if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
            Write-Host "`n=== UI Build ===" -ForegroundColor Cyan
            npm run build
            exit $LASTEXITCODE
        } finally {
            Pop-Location
        }
    }
    "status" {
        Write-Host "=== TeX Docs (Monorepo) ===" -ForegroundColor Cyan
        git -C $rootDir status -sb
        exit 0
    }
    default {
        Write-Host @"
TeX Docs Workspace CLI

Usage: .\scripts\dev.ps1 <command> [-Demo <id>]

Commands:
  sync           Sync packages from TeX Packages -> ~/.fasttex/packages
  release-sync   Run gate/check.py + l3build unpack + sync (including builtin_packages)
  editor         Sync packages and start TeX Editor (cargo tauri dev)
  check-compute  Run gate/check.py across all 9 *Compute packages
  test-demos     Sync packages and compile TeX Editor/demos (optional: -Demo <id>)
  test-install   Install and sync into empty folders, load all Compute packages
  verify-all     Run Compute gates, clean-install test, sync, Rust unit tests, UI tests & build
  status         Show git status for TeX Editor and TeX-Compute Library
"@
        exit 0
    }
}
