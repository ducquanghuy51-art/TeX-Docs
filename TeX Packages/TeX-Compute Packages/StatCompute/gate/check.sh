#!/usr/bin/env bash
# Gate check: đảm bảo các file bắt buộc tồn tại trước khi release
set -e
PKG_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
REQUIRED=("build.lua" "README.md" "CHANGELOG.md" "LICENSE" ".gitignore")
for f in "${REQUIRED[@]}"; do
    [[ -f "$PKG_ROOT/$f" ]] || { echo "MISSING: $f"; exit 1; }
done
echo "Gate check passed: $(basename "$PKG_ROOT")"