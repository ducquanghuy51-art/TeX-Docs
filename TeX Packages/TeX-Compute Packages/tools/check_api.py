#!/usr/bin/env python3
"""QA check: verify uniform 3-file api/ skeleton, canonical 8+6 structure, links, and 100% command coverage."""
import re
import sys
import unicodedata
from pathlib import Path

from common import config, parser

PKG_ROOT: Path
API_DIR: Path
PKG_PREFIX: str
ALLOWED_PREFIXES: tuple
DEPRECATED_ALLOW: set
EXPECTED_FILES: set


def configure(root: Path) -> None:
    global PKG_ROOT, API_DIR, PKG_PREFIX, ALLOWED_PREFIXES, DEPRECATED_ALLOW, EXPECTED_FILES
    settings = config(root)
    PKG_ROOT = root
    API_DIR = root / "api"
    PKG_PREFIX = settings["PREFIX"]
    ALLOWED_PREFIXES = settings["ALLOWED_PREFIXES"]
    DEPRECATED_ALLOW = settings.get("DEPRECATED_ALLOW", set())
    EXPECTED_FILES = {"README.md", f"{PKG_PREFIX}-user-api.md", f"{PKG_PREFIX}-developer-api.md"}

CMD_RE = re.compile(
    r"\\(?:New|Provide|Declare)(?:Expandable)?DocumentCommand\s*\{?\s*(\\[A-Za-z@]+)"
    r"|\\NewCommandCopy\s*\{?\s*(\\[A-Za-z@]+)"
    r"|\\cs_new_protected:Npn\s*(\\[A-Z][A-Za-z0-9]*)\b"
)
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)#\s]+)(?:#[^)]*)?\)")
ANCHOR_REF_RE = re.compile(r"\]\(#([^)\s]+)\)")
ANCHOR_DEF_RE = re.compile(r"<a\s+id=[\"']([^\"']+)[\"']\s*>")

USER_ANCHORS = (
    "sec-1-overview",
    "sec-2-index",
    "sec-3-syntax-keys",
    "sec-4-commands",
    "sec-5-access",
    "sec-6-drivers",
    "sec-7-diagnostics",
    "sec-8-pitfalls",
)
DEV_ANCHORS = (
    "dev-1-architecture",
    "dev-2-store-lifecycle",
    "dev-3-expl3-api",
    "dev-4-contracts",
    "dev-5-diagnostics",
    "dev-6-coverage",
)


def strip_code_fences(lines: list[str]) -> list[str]:
    in_code = False
    out: list[str] = []
    for line in lines:
        if line.startswith("```"):
            in_code = not in_code
            continue
        if not in_code:
            out.append(line)
    return out


def github_slug(text: str) -> str:
    cleaned = re.sub(r"[\`*_~]", "", text.strip().lower())
    out_chars: list[str] = []
    for ch in cleaned:
        cat = unicodedata.category(ch)
        if cat.startswith(("L", "N")) or ch in (" ", "-", "_"):
            out_chars.append(ch)
    return re.sub(r"\s+", "-", "".join(out_chars))


def collect_public_commands() -> set[str]:
    cmds: set[str] = set()
    for folder in ("src", "drivers"):
        d = PKG_ROOT / folder
        if not d.is_dir():
            continue
        for p in d.rglob("*"):
            if not p.is_file() or p.suffix not in (".sty", ".tex"):
                continue
            txt = p.read_text(encoding="utf-8", errors="ignore")
            for m in CMD_RE.finditer(txt):
                cmd = m.group(1) or m.group(2) or m.group(3)
                if cmd and "@" not in cmd:
                    cmds.add(cmd)
    return cmds


def check_links(md_path: Path, is_root_readme: bool = False) -> list[str]:
    errors: list[str] = []
    txt = md_path.read_text(encoding="utf-8", errors="ignore")
    for m in LINK_RE.finditer(txt):
        target = m.group(1)
        if target.startswith(("http://", "https://", "mailto:")):
            continue
        if target.startswith("file://"):
            errors.append(f"{md_path.relative_to(PKG_ROOT)}: forbidden absolute link {target}")
            continue
        if is_root_readme and target.startswith("../docs/") and not (PKG_ROOT.parent / "docs").is_dir():
            continue
        resolved = (md_path.parent / target).resolve()
        if not resolved.exists():
            errors.append(f"{md_path.relative_to(PKG_ROOT)}: broken link {target}")
    return errors


def check_doc_structure(md_path: Path, kind: str) -> list[str]:
    errors: list[str] = []
    rel = md_path.relative_to(PKG_ROOT)
    txt = md_path.read_text(encoding="utf-8", errors="ignore")
    lines = strip_code_fences(txt.splitlines())
    h1_list = [l for l in lines if l.startswith("# ")]
    h2_list = [l for l in lines if l.startswith("## ")]

    if kind == "readme":
        if len(h1_list) != 1 or len(h2_list) != 1 or h2_list[0] != "## Danh mục Tài liệu":
            errors.append(f"{rel}: api/README.md must keep concise 2-part layout (1 H1 + '## Danh mục Tài liệu')")
        return errors

    if kind == "user":
        expected_h1 = f"# `{PKG_PREFIX}` (`{PKG_ROOT.name}`) — Tài liệu API Người dùng (`User API`)"
        expected_h2_count = 9
        expected_sec_count = 8
        req_anchors = USER_ANCHORS
        sibling = f"{PKG_PREFIX}-developer-api.md"
    else:
        expected_h1 = f"# `{PKG_PREFIX}` (`{PKG_ROOT.name}`) — Tài liệu API Nhà phát triển (`Developer API` · `expl3`)"
        expected_h2_count = 7
        expected_sec_count = 6
        req_anchors = DEV_ANCHORS
        sibling = f"{PKG_PREFIX}-user-api.md"
        if "```mermaid" not in txt:
            errors.append(f"{rel}: missing Mermaid architecture/DAG diagram")

    if not h1_list or h1_list[0] != expected_h1:
        errors.append(f"{rel}: non-canonical H1 (expected '{expected_h1}')")
    if sibling not in txt:
        errors.append(f"{rel}: missing metadata/cross-link to {sibling}")
    if len(h2_list) != expected_h2_count:
        errors.append(f"{rel}: expected {expected_h2_count} H2 headings (TOC + {expected_sec_count} sections), found {len(h2_list)}")
    else:
        if h2_list[0] != "## Mục lục":
            errors.append(f"{rel}: first H2 must be '## Mục lục', found '{h2_list[0]}'")
        for idx in range(1, expected_sec_count + 1):
            if not h2_list[idx].startswith(f"## {idx}. "):
                errors.append(f"{rel}: H2 #{idx} must start with '## {idx}. ', found '{h2_list[idx]}'")

    anchors = set(ANCHOR_DEF_RE.findall("\n".join(lines)))
    for l in lines:
        hm = re.match(r"^#{1,6}\s+(.+)$", l)
        if hm:
            anchors.add(github_slug(hm.group(1)))

    for req in req_anchors:
        if req not in anchors:
            errors.append(f"{rel}: missing canonical anchor <a id=\"{req}\"></a>")
        if f"#{req}" not in txt:
            errors.append(f"{rel}: missing TOC link to #{req}")

    missing_refs = sorted({ref for ref in ANCHOR_REF_RE.findall("\n".join(lines)) if ref not in anchors})
    if missing_refs:
        errors.append(f"{rel}: broken internal anchor(s): {', '.join(missing_refs[:10])}")

    return errors



def check_command_naming(cmds: set[str]) -> list[str]:
    errors: list[str] = []
    for c in sorted(cmds):
        if c in DEPRECATED_ALLOW:
            continue
        if len(c) < 2 or not c[1].isupper():
            errors.append(f"non-PascalCase public command: {c}")
        if not any(c.startswith(p) for p in ALLOWED_PREFIXES):
            errors.append(f"disallowed prefix on public command: {c} (allowed: {', '.join(ALLOWED_PREFIXES)})")
        if "Internal" in c:
            errors.append(f"leaked internal public command: {c}")
    return errors


def main() -> int:
    configure(parser(__doc__).parse_args().package.resolve())
    errors: list[str] = []
    if not API_DIR.is_dir():
        print("MISSING api/ directory")
        return 1

    actual_files = {p.relative_to(API_DIR).as_posix() for p in API_DIR.rglob("*") if p.is_file()}
    missing_std = sorted(EXPECTED_FILES - actual_files)
    extra_std = sorted(actual_files - EXPECTED_FILES)
    if missing_std:
        errors.append(f"missing standard api/ file(s): {', '.join(missing_std)}")
    if extra_std:
        errors.append(f"non-standard extra file(s) in api/: {', '.join(extra_std)}")

    readme = API_DIR / "README.md"
    readme_txt = readme.read_text(encoding="utf-8", errors="ignore") if readme.is_file() else ""
    for req in (f"{PKG_PREFIX}-user-api.md", f"{PKG_PREFIX}-developer-api.md"):
        if req in actual_files and req not in readme_txt:
            errors.append(f"unindexed file in api/README.md: {req}")

    api_texts: list[str] = []
    for rel in sorted(actual_files & EXPECTED_FILES):
        p = API_DIR / rel
        if p.suffix.lower() == ".md":
            api_texts.append(p.read_text(encoding="utf-8", errors="ignore"))
            errors.extend(check_links(p))
            if rel == "README.md":
                errors.extend(check_doc_structure(p, "readme"))
            elif rel == f"{PKG_PREFIX}-user-api.md":
                errors.extend(check_doc_structure(p, "user"))
            elif rel == f"{PKG_PREFIX}-developer-api.md":
                errors.extend(check_doc_structure(p, "dev"))

    root_readme = PKG_ROOT / "README.md"
    if root_readme.is_file():
        errors.extend(check_links(root_readme, is_root_readme=True))

    merged_api = "\n".join(api_texts)
    cmds = collect_public_commands()
    missing = sorted(c for c in cmds if c not in merged_api)
    if missing:
        errors.append(f"undocumented commands ({len(missing)}): {', '.join(missing[:10])}")
    errors.extend(check_command_naming(cmds))

    if errors:
        for e in errors:
            print("API CHECK ERROR:", e)
        return 1

    print(f"API check passed: {PKG_ROOT.name} (3/3 skeleton, 8+6 canonical structure, {len(cmds)}/{len(cmds)} commands, naming OK, 0 broken links)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
