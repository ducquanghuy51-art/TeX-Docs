param(
    [string]$TexLiveDir = "C:\texlive\2025"
)

$ErrorActionPreference = "Stop"
$binDir = Join-Path $TexLiveDir "bin\windows"

if (-not (Test-Path (Join-Path $binDir "pdflatex.exe"))) {
    Write-Host "Khong tim thay pdflatex.exe tai: $binDir" -ForegroundColor Red
    Write-Host "Hay giai nen texlive-2025-portable.tar.gz vao C:\ (tao C:\texlive\2025) hoac truyen -TexLiveDir <duong-dan>." -ForegroundColor Yellow
    exit 1
}

$userPath = [Environment]::GetEnvironmentVariable("Path", "User")
$parts = if ($userPath) { $userPath -split ";" | Where-Object { $_ -ne "" } } else { @() }

if ($parts -notcontains $binDir) {
    $newPath = ($parts + $binDir) -join ";"
    [Environment]::SetEnvironmentVariable("Path", $newPath, "User")
    Write-Host "[OK] Da them $binDir vao User PATH." -ForegroundColor Green
} else {
    Write-Host "[OK] $binDir da co trong User PATH." -ForegroundColor Green
}

if (($env:Path -split ";") -notcontains $binDir) {
    $env:Path = "$env:Path;$binDir"
}

Write-Host "`nKiem tra cong cu TeX Live:" -ForegroundColor Cyan
& (Join-Path $binDir "pdflatex.exe") --version | Select-Object -First 1
& (Join-Path $binDir "l3build.exe") --version | Select-Object -First 1
Write-Host "`nHoan tat! Mo cua so PowerShell moi de su dung pdflatex/xelatex/lualatex/l3build." -ForegroundColor Green
