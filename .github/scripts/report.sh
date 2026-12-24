#!/usr/bin/env bash
# Gửi báo cáo job lên nhánh `ci-report` để người làm (hay subagent) đọc bằng git, không cần API.
# Dùng: report.sh <tên-job> <tệp-log> <trạng-thái>
set -u
job="$1"; log="$2"; status="$3"
branch="${GITHUB_REF_NAME//\//_}"
lib="TeX Packages/TeX-Compute Library"
out="$(mktemp)"
{
  echo "status: $status"; echo "sha: $GITHUB_SHA"; echo "job: $job"; echo
  [ -f "$log" ] && tail -n 400 "$log"
  for f in "$lib"/*/build/test*/*.fc; do
    [ -f "$f" ] && { echo; echo "=== $f"; head -80 "$f"; }
  done
} > "$out"
dir="$(mktemp -d)"
url="https://x-access-token:${GITHUB_TOKEN}@github.com/${GITHUB_REPOSITORY}.git"
for try in 1 2 3 4 5; do
  rm -rf "$dir/rb"
  if ! git clone -q --depth 1 --branch ci-report "$url" "$dir/rb" 2>/dev/null; then
    mkdir "$dir/rb"; git -C "$dir/rb" init -q -b ci-report; git -C "$dir/rb" remote add origin "$url"
  fi
  mkdir -p "$dir/rb/reports/$branch"
  cp "$out" "$dir/rb/reports/$branch/$job.txt"
  if [ -n "${BLESS_DIR:-}" ] && [ -d "$BLESS_DIR" ]; then
    mkdir -p "$dir/rb/bless/$branch"; cp -r "$BLESS_DIR"/. "$dir/rb/bless/$branch/"
  fi
  if [ -n "${PREVIEW_DIR:-}" ] && [ -d "$PREVIEW_DIR" ]; then
    mkdir -p "$dir/rb/previews/$branch"
    cp -r "$PREVIEW_DIR"/. "$dir/rb/previews/$branch/"
    {
      echo "# Xem trước PDF và ảnh render (tự động từ CI)"
      echo
      echo "Cập nhật từ nhánh \`$branch\` (job \`$job\`, sha \`${GITHUB_SHA:0:7}\`)."
      echo
      (cd "$dir/rb/previews" && find . -type f \( -name '*.pdf' -o -name '*.png' \) | sed 's|^\./||' | sort | while IFS= read -r rel; do
        echo "- [$rel]($rel)"
      done)
    } > "$dir/rb/previews/README.md"
  fi
  git -C "$dir/rb" add -A
  git -C "$dir/rb" -c user.name=ci -c user.email=ci@example.invalid commit -q -m "report $branch $job" || pushed=1
  if [ "${pushed:-0}" -eq 1 ] || git -C "$dir/rb" push -q origin ci-report; then
    if [ -n "${GITHUB_STEP_SUMMARY:-}" ] && [ -n "${PREVIEW_DIR:-}" ] && [ -d "$PREVIEW_DIR" ]; then
      {
        echo "### Xem trực tiếp PDF / ảnh render (\`$branch\`)"
        (cd "$PREVIEW_DIR" && find . -type f \( -name '*.pdf' -o -name '*.png' \) | sed 's|^\./||' | sort | while IFS= read -r rel; do
          echo "- [$rel](https://github.com/${GITHUB_REPOSITORY}/blob/ci-report/previews/${branch}/${rel})"
        done)
      } >> "$GITHUB_STEP_SUMMARY"
    fi
    exit 0
  fi
  sleep $((try * 2))
done
exit 0
