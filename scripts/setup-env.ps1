$ErrorActionPreference = "Stop"

if (-not (Get-Command winget -ErrorAction SilentlyContinue)) {
    Write-Host "Khong tim thay winget. Vui long cap nhat App Installer tu Microsoft Store." -ForegroundColor Red
    exit 1
}

$tools = @(
    @{ Name = "Git";     Cmd = "git";    Id = "Git.Git" },
    @{ Name = "Node.js"; Cmd = "node";   Id = "OpenJS.NodeJS.LTS" },
    @{ Name = "Rust";    Cmd = "cargo";  Id = "Rustlang.Rustup" },
    @{ Name = "Python";  Cmd = "python"; Id = "Python.Python.3.12" }
)

foreach ($t in $tools) {
    if (Get-Command $t.Cmd -ErrorAction SilentlyContinue) {
        Write-Host "[OK] $($t.Name) da duoc cai dat." -ForegroundColor Green
    } else {
        Write-Host "[Install] Dang cai $($t.Name) ($($t.Id))..." -ForegroundColor Cyan
        winget install --id $t.Id -e --accept-package-agreements --accept-source-agreements
    }
}

if (-not (Get-Command pdflatex -ErrorAction SilentlyContinue)) {
    Write-Host "`n[Note] Chua thay TeX Live (pdflatex). Neu can bien dich PDF, cai them bang:" -ForegroundColor Yellow
    Write-Host "  winget install --id TeXLive.TeXLive -e --accept-package-agreements --accept-source-agreements"
} else {
    Write-Host "[OK] TeX Live (pdflatex) da san sang." -ForegroundColor Green
}

Write-Host "`nHoan tat! Hay mo cua so PowerShell moi de nhan PATH moi truoc khi chay tiep." -ForegroundColor Cyan
