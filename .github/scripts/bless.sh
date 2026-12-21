#!/usr/bin/env bash
# Sinh tệp .tlg cho test mới. Thông điệp commit chứa: [bless <engine> <Gói> <test> <test> ...]
# Kết quả nằm ở nhánh ci-report, thư mục bless/<nhánh>/<Gói>/.
set -eu
line="$(printf '%s' "$MESSAGE" | grep -o '\[bless [A-Za-z0-9 _.-]*\]' | head -1 | tr -d '[]')"
[ -n "$line" ] || exit 0
read -r _ engine package names <<<"$line"
case "$engine" in pdftex|xetex|luatex) ;; *) echo "engine lạ"; exit 1;; esac
lib="TeX Packages/TeX-Compute Library"
[ -d "$lib/$package" ] || { echo "không có gói $package"; exit 1; }
cd "$lib/$package"
if [ "$names" = "all" ]; then
  names="$(ls testfiles/*.lvt | xargs -n1 basename | sed 's/\.lvt$//' | tr '\n' ' ')"
fi
l3build save -e "$engine" $names
out="${RUNNER_TEMP}/bless/$package"
mkdir -p "$out"
for n in $names; do
  if [ "$engine" = pdftex ]; then cp "testfiles/$n.tlg" "$out/"; else cp "testfiles/$n.$engine.tlg" "$out/"; fi
done
echo "BLESS_DIR=${RUNNER_TEMP}/bless" >> "$GITHUB_ENV"
