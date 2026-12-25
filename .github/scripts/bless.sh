#!/usr/bin/env bash
# Sinh tệp .tlg cho test mới hoặc figures.md5 cho ảnh chuẩn (Phụ lục C9).
# Thông điệp commit chứa:
#   [bless <pdftex|xetex|luatex> <Gói> <test1> <test2> ... | all]
#   [bless images <Gói>]
# Kết quả nằm ở nhánh ci-report, thư mục bless/<nhánh>/<Gói>/.
set -eu
line="$(printf '%s' "$MESSAGE" | grep -o '\[bless [A-Za-z0-9 _,.-]*\]' | head -1 | tr -d '[]')"
[ -n "$line" ] || exit 0
read -r _ mode packages names <<<"$line"
lib="TeX Packages/TeX-Compute Library"
mkdir -p "${RUNNER_TEMP}/bless"

IFS=',' read -ra pkg_list <<<"$packages"
for package in "${pkg_list[@]}"; do
  [ -d "$lib/$package" ] || { echo "không có gói $package"; exit 1; }
  out="${RUNNER_TEMP}/bless/$package"
  mkdir -p "$out"

  if [ "$mode" = "images" ]; then
    echo "=== IMAGES $package ==="
    (cd "$lib/core" && l3build unpack)
    if [ "$package" != "core" ]; then
      (cd "$lib/$package" && l3build unpack)
    fi
    if python "$lib/tools/images.py" --package "$package" --update --out-dir "$out"; then
      cp "$lib/$package/testfiles/figures.md5" "$out/"
    else
      echo "IMAGES_FAILED=$package"
      (
        tmpd="$(mktemp -d)"
        TEXINPUTS=".:$(pwd)/$lib/$package/build/unpacked:$(pwd)/$lib/core/build/unpacked:" \
          pdflatex -interaction=nonstopmode -output-directory="$tmpd" "$lib/$package/bench/figures.tex" >/dev/null 2>&1 || true
        grep -E '^!|Package tccore (Error|Warning|Info)|Undefined|LaTeX Error|Output written' "$tmpd/figures.log" | head -n 40 || true
        echo "--- tail figures.log ---"
        tail -n 25 "$tmpd/figures.log" || true
        echo "--- trace with pdflatex ---"
        cat "$lib/$package/build/unpacked/"*-draw-progression.code.tex 2>/dev/null | head -n 20 || true
        rm -rf "$tmpd"
      )
    fi
    continue
  fi

  case "$mode" in pdftex|xetex|luatex) ;; *) echo "engine lạ: $mode"; exit 1;; esac
  (
    cd "$lib/$package"
    if [ "$names" = "all" ]; then
      tlist="$(ls testfiles/*.lvt | xargs -n1 basename | sed 's/\.lvt$//' | tr '\n' ' ')"
    else
      tlist="$names"
    fi
    echo "=== Blessing $package ($mode): $tlist ==="
    l3build save -e "$mode" $tlist
    for n in $tlist; do
      if [ "$mode" = pdftex ]; then cp "testfiles/$n.tlg" "$out/"; else cp "testfiles/$n.$mode.tlg" "$out/"; fi
    done
  )
done
echo "BLESS_DIR=${RUNNER_TEMP}/bless" >> "$GITHUB_ENV"
