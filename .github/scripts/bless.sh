#!/usr/bin/env bash
# Sinh tệp .tlg cho test mới hoặc figures.md5 cho ảnh chuẩn (Phụ lục C9).
# Thông điệp commit chứa:
#   [bless <pdftex|xetex|luatex> <Gói> <test1> <test2> ... | all]
#   [bless images <Gói>]
# Kết quả nằm ở nhánh ci-report, thư mục bless/<nhánh>/<Gói>/.
set -eu
line="$(printf '%s' "$MESSAGE" | grep -o '\[bless [A-Za-z0-9 _.-]*\]' | head -1 | tr -d '[]')"
[ -n "$line" ] || exit 0
read -r _ mode package names <<<"$line"
lib="TeX Packages/TeX-Compute Library"
[ -d "$lib/$package" ] || { echo "không có gói $package"; exit 1; }
out="${RUNNER_TEMP}/bless/$package"
mkdir -p "$out"

if [ "$mode" = "images" ]; then
  (cd "$lib/core" && l3build unpack)
  if [ "$package" != "core" ]; then
    (cd "$lib/$package" && l3build unpack)
  fi
  python "$lib/tools/images.py" --package "$package" --update --out-dir "$out"
  cp "$lib/$package/testfiles/figures.md5" "$out/"
  echo "BLESS_DIR=${RUNNER_TEMP}/bless" >> "$GITHUB_ENV"
  exit 0
fi

case "$mode" in pdftex|xetex|luatex) ;; *) echo "engine lạ: $mode"; exit 1;; esac
cd "$lib/$package"
if [ "$names" = "all" ]; then
  names="$(ls testfiles/*.lvt | xargs -n1 basename | sed 's/\.lvt$//' | tr '\n' ' ')"
fi
l3build save -e "$mode" $names
for n in $names; do
  if [ "$mode" = pdftex ]; then cp "testfiles/$n.tlg" "$out/"; else cp "testfiles/$n.$mode.tlg" "$out/"; fi
done
echo "BLESS_DIR=${RUNNER_TEMP}/bless" >> "$GITHUB_ENV"
