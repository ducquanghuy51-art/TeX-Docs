#!/usr/bin/env python3
r"""Cut the long functions of src/*.code.tex into smaller ones WITHOUT changing what they do (phase 6, task 6.5).

  python tools/split_functions.py split  [--limit 150] [--min 12] [--parts a.code.tex ...]
  python tools/split_functions.py verify SNAPSHOT_DIR     # re-inline the new functions and compare with the snapshot

Two kinds of cut are made in a function longer than --limit lines:

* a BLOCK: a multi-line code block (the branch of a conditional, or the code of one entry of a \str_case table) is
  replaced by a call to a new function whose body is that block, character for character:

      \clist_if_empty:NF \l__x_clist  { ...block... }  ->  \clist_if_empty:NF \l__x_clist  { \__fastgeo_f_mode_6: }
                                                           % (split from \f)
                                                           \cs_new_protected:Npn \__fastgeo_f_mode_6:
                                                             {...block...}

* a RUN: when no block can be moved, a run of consecutive statements (at least 20 lines) becomes the body of a new
  function and is replaced by a one-line call:

      % (split run from \f)
      \cs_new_protected:Npn \__fastgeo_f_part_1:
        {
        ...statements...
        }

Only executed code is moved (T / F / TF branches, \str_case entries, statements of a protected function or command);
never expandable functions, data arguments (\fp_set:Nn \x { ... }) or inline-function bodies.  Anything that uses a
parameter of the enclosing function (#1, #2 ...) stays.  Hashes of inline functions (##1) are NOT changed: inside the
body of any definition a literal # is written ##, in the old function and in the new one alike.

`verify` is independent of `split`: it inlines every generated function back
and checks that the result equals the snapshot taken before the split, so a split is a pure move.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
MARK = "% (split from "
MARK2 = "% (split run from "


class Group:
    def __init__(self, start):
        self.start = start        # index of "{"
        self.end = None           # index of "}"
        self.items = []


CS = re.compile(r"\\([A-Za-z_@]+(?::[A-Za-z]*)?|.)", re.S)


def parse(text):
    root = Group(-1)
    stack = [root]
    i, n = 0, len(text)
    while i < n:
        c = text[i]
        if c == "%":
            while i < n and text[i] != "\n":
                i += 1
        elif c == "\\":
            m = CS.match(text, i)
            stack[-1].items.append(("cs", m.group(1), i, m.end()))
            i = m.end()
        elif c == "{":
            g = Group(i)
            stack[-1].items.append(g)
            stack.append(g)
            i += 1
        elif c == "}":
            g = stack.pop()
            g.end = i
            i += 1
        elif c in " \t\r\n":
            i += 1
        else:
            stack[-1].items.append(("tok", i, i + 1))
            i += 1
    assert len(stack) == 1, "unbalanced braces"
    return root.items


def sig_info(name):
    """(number of ordinary arguments, number of code branches) of an expl3 function name."""
    if ":" not in name:
        return 0, 0
    sig = name.split(":", 1)[1]
    if sig.endswith("TF"):
        br, core = 2, sig[:-2]
    elif sig.endswith(("T", "F")):
        br, core = 1, sig[:-1]
    else:
        br, core = 0, sig
    return len(core.replace("w", "").replace("p", "")), br


def lines_of(text, g):
    return text.count("\n", g.start, g.end) + 1


def consume(items, i):
    """Index after the call that starts at items[i] (a cs): its arguments and its code branches."""
    nargs, br = sig_info(items[i][1])
    j = i + 1
    for _ in range(nargs):
        if j < len(items):
            j += 1
    for _ in range(br):
        if j < len(items) and isinstance(items[j], Group):
            j += 1
    return j


def find_blocks(items, text, found):
    """Append (group, label) for every executed code block reachable from the statement list `items`."""
    i = 0
    while i < len(items):
        it = items[i]
        if not (isinstance(it, tuple) and it[0] == "cs"):
            i += 1
            continue
        name = it[1]
        nargs, br = sig_info(name)
        j = i + 1
        args = []
        for _ in range(nargs):
            if j < len(items):
                args.append(items[j])
                j += 1
        branches = []
        for _ in range(br):
            if j < len(items) and isinstance(items[j], Group):
                branches.append(items[j])
                j += 1
        if name.startswith(("str_case:", "tl_case:", "int_case:")) and len(args) >= 2 and isinstance(args[1], Group):
            tbl = args[1]
            k = 0
            while k + 1 < len(tbl.items):
                key, code = tbl.items[k], tbl.items[k + 1]
                if isinstance(key, Group) and isinstance(code, Group):
                    found.append((code, text[key.start + 1:key.end].strip()))
                    find_blocks(code.items, text, found)
                    k += 2
                else:
                    k += 1
        for b in branches:
            found.append((b, ""))
            find_blocks(b.items, text, found)
        i = j


DIGITS = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]


def letters(s):
    """expl3 names contain no digits: spell them (7 -> seven)."""
    return re.sub(r"[0-9]", lambda m: DIGITS[int(m.group(0))] + "_" if False else DIGITS[int(m.group(0))], s)


def alpha(n):
    """1 -> a, 2 -> b, ... 27 -> aa (a digit-free counter)."""
    out = ""
    while n > 0:
        n, r = divmod(n - 1, 26)
        out = chr(97 + r) + out
    return out


def slug(s, limit=4):
    words = re.findall(r"[A-Za-z0-9]+", s)
    return letters("_".join(w.lower() for w in words[:limit]))


DEFS = ("cs_new_protected:Npn", "NewDocumentCommand", "NewExpandableDocumentCommand", "cs_new:Npn")


def definitions(items):
    out = []
    k = 0
    while k < len(items):
        it = items[k]
        if isinstance(it, tuple) and it[0] == "cs" and it[1] in DEFS and k + 1 < len(items):
            kind, name_it, j = it[1], items[k + 1], k + 2
            if kind.startswith("New"):
                j += 1                                   # argument specification
            else:
                while j < len(items) and not isinstance(items[j], Group):
                    j += 1                               # parameter text
            if j < len(items) and isinstance(items[j], Group) and isinstance(name_it, tuple):
                out.append((kind, name_it, items[k + 2:j], items[j], it[2]))
                k = j
        k += 1
    return out


def written_doubled(kind, between):
    """Inline-function hashes are doubled in this definition (it has parameters, or is a \\NewDocumentCommand)."""
    if kind.startswith("New"):
        return True
    return any(isinstance(x, tuple) and x[0] == "tok" for x in between)


def statements(body):
    """Spans [start, end) of the statements of a body; stray groups/tokens belong to the statement before them."""
    items = body.items
    spans = []
    i = 0
    while i < len(items):
        it = items[i]
        if isinstance(it, tuple) and it[0] == "cs":
            j = consume(items, i)
            last = items[j - 1]
            if isinstance(last, Group):
                end = last.end + 1
            elif last[0] == "cs":
                end = last[3]
            else:
                end = last[2]
            spans.append([it[2], end])
            i = j
        else:
            end = it.end + 1 if isinstance(it, Group) else it[2]
            if spans:
                spans[-1][1] = max(spans[-1][1], end)
            i += 1
    return spans


def line_start(text, pos):
    return text.rfind("\n", 0, pos) + 1


def split_runs(text, body, fname, halve, target, counter, log):
    spans = statements(body)
    chunks, cur = [], []
    for s, e in spans:
        pinned = re.search(r"(?<!#)#[1-9]", text[s:e]) is not None
        if pinned or text[line_start(text, s):s].strip():
            if cur:
                chunks.append(cur)
            cur = []
            continue
        if cur and text.count("\n", line_start(text, cur[0][0]), e) + 1 > target:
            chunks.append(cur)
            cur = []
        cur.append((s, e))
    if cur:
        chunks.append(cur)
    base = re.sub(r"[^a-z0-9_]", "", re.sub(r"^__fastgeo_", "", fname.lstrip("\\")).split(":")[0].lower()) or "fn"
    edits, new_defs = [], []
    for ch in chunks:
        ls, e = line_start(text, ch[0][0]), ch[-1][1]
        n = text.count("\n", ls, e) + 1
        if n < 20 or len(ch) == len(spans):
            continue                                      # too small, or the whole body (would only rename it)
        counter[base + "#run"] = counter.get(base + "#run", 0) + 1
        name = f"\\__fastgeo_{base}_part_{alpha(counter[base + '#run'])}:"
        chunk = text[ls:e]
        indent = text[ls:ch[0][0]]
        new_defs.append(f"{MARK2}{fname})\n\\cs_new_protected:Npn {name}\n  {{\n{chunk}\n  }}\n\n")
        edits.append((ls, e, indent + name))
        log(f"  {fname}: {n:4d} lines (run) -> {name}")
    return edits, new_defs


def insert_before(text, dstart, new_defs):
    ins = dstart
    while ins > 0:                                        # before the comment block that introduces the function
        pnl = text.rfind("\n", 0, ins - 1)
        if text[pnl + 1:ins - 1].startswith("%"):
            ins = pnl + 1
        else:
            break
    return text[:ins] + "".join(new_defs) + text[ins:]


def process(text, limit, min_lines, log):
    counter = {}
    for _round in range(400):                             # safety net: every round moves something, so this ends
        items = parse(text)
        defs = sorted(definitions(items), key=lambda d: -lines_of(text, d[3]))
        progressed = False
        for kind, name_it, between, body, dstart in defs:
            if lines_of(text, body) <= limit:
                break
            if kind == "cs_new:Npn":
                continue                                  # expandable
            fname = text[name_it[2]:name_it[3]]
            halve = written_doubled(kind, between)
            found = []
            find_blocks(body.items, text, found)
            cands = []
            for g, label in found:
                if lines_of(text, g) < min_lines or re.search(r"(?<!#)#[1-9]", text[g.start + 1:g.end]):
                    continue
                cands.append((g, label))
            cands.sort(key=lambda c: (c[0].start, -(c[0].end - c[0].start)))
            chosen = []
            for g, label in cands:
                if any(o.start < g.start and g.end < o.end for o, _ in chosen):
                    continue
                chosen.append((g, label))
            if chosen:
                base = re.sub(r"[^a-z0-9_]", "", re.sub(r"^__fastgeo_", "", fname.lstrip("\\")).split(":")[0].lower()) or "fn"
                edits, new_defs = [], []
                for g, label in chosen:
                    tag = slug(label)
                    if not tag:
                        for line in reversed(text[:g.start].split("\n")[-6:-1]):
                            cm = re.match(r"\s*%\s*(.+)$", line)
                            if cm and not re.match(r"[-=]{5,}", cm.group(1)):
                                tag = slug(cm.group(1), 3)
                                break
                    key = f"{base}_{tag or 'block'}"
                    counter[key] = counter.get(key, 0) + 1
                    new_name = f"\\__fastgeo_{key}" + ("" if counter[key] == 1 else f"_{alpha(counter[key])}") + ":"
                    inner = text[g.start + 1:g.end]
                    new_defs.append(f"{MARK}{fname})\n\\cs_new_protected:Npn {new_name}\n  {{{inner}}}\n\n")
                    edits.append((g.start, g.end + 1, "{ " + new_name + " }"))
                    log(f"  {fname}: {lines_of(text, g):4d} lines -> {new_name}")
            else:
                edits, new_defs = split_runs(text, body, fname, halve, max(60, limit // 2), counter, log)
            if not edits:
                continue
            for s, e, rep in sorted(edits, reverse=True):
                text = text[:s] + rep + text[e:]
            text = insert_before(text, dstart, new_defs)
            progressed = True
            break
        if not progressed:
            return text
    return text


def all_fit(text, limit):
    return all(lines_of(text, d[3]) <= limit or d[0] == "cs_new:Npn" for d in definitions(parse(text)))


# ------------------------------------------------------------------------------------------------- verification
GEN = re.compile(re.escape(MARK) + r"([^\n]*)\)\n\\cs_new_protected:Npn (\\__fastgeo_\S+:)\n  \{")
GEN2 = re.compile(re.escape(MARK2) + r"([^\n]*)\)\n\\cs_new_protected:Npn (\\__fastgeo_\S+:)\n  \{\n")


def close_of(text, start):
    depth, k = 0, start
    while True:
        c = text[k]
        if c == "\\":
            k += 2
            continue
        if c == "%":
            while text[k] != "\n":
                k += 1
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return k
        k += 1


DEF_LINE = re.compile(r"^\\(cs_new_protected:Npn|cs_new:Npn|NewDocumentCommand|NewExpandableDocumentCommand)[ \t]*([^\n{]*)", re.M)


def container_doubled(text, pos):
    """Are the inline-function hashes doubled in the definition that contains position `pos`?"""
    last = None
    for m in DEF_LINE.finditer(text, 0, pos):
        last = m
    assert last is not None, "no enclosing definition"
    return last.group(1).startswith("New") or "#" in last.group(2)


def inline_back(text):
    while True:
        cands = [m for m in (GEN.search(text), GEN2.search(text)) if m]
        if not cands:
            return text
        m = min(cands, key=lambda x: x.start())
        enclosing, name = m.group(1), m.group(2)
        is_run = m.re is GEN2
        if is_run:
            start = m.end() - 2
            k = close_of(text, start)
            assert text[k - 3:k + 1] == "\n  }", name
            body = text[m.end():k - 3]
        else:
            start = m.end() - 1
            k = close_of(text, start)
            body = text[start:k + 1]
        dend = k + 1
        if text[dend:dend + 2] == "\n\n":
            dend += 2
        text = text[:m.start()] + text[dend:]
        if is_run:
            pat = re.compile(r"^[ \t]*" + re.escape(name) + r"$", re.M)
            hits = list(pat.finditer(text))
            assert len(hits) == 1, name
            pos = hits[0].start()
        else:
            call = "{ " + name + " }"
            assert text.count(call) == 1, (name, text.count(call))
            pos = text.index(call)
        # (no change of hashes: inside any definition body an inline-function parameter is written ##1)
        if is_run:
            text = text[:hits[0].start()] + body + text[hits[0].end():]
        else:
            text = text.replace(call, body)


def verify(snapshot):
    bad = 0
    for part in sorted(SRC.glob("fastgeo-*.code.tex")):
        old = (snapshot / part.name).read_text(encoding="utf-8")
        rebuilt = inline_back(part.read_text(encoding="utf-8"))
        if rebuilt != old:
            bad += 1
            import difflib
            d = list(difflib.unified_diff(old.split("\n"), rebuilt.split("\n"), "snapshot", "rebuilt", lineterm="", n=1))
            print(f"MISMATCH {part.name}: {len(d)} diff lines")
            print("\n".join(d[:30]))
        else:
            print(f"ok {part.name}")
    return bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["split", "verify"])
    ap.add_argument("snapshot", nargs="?")
    ap.add_argument("--limit", type=int, default=150)
    ap.add_argument("--min", type=int, default=12)
    ap.add_argument("--parts", nargs="*")
    a = ap.parse_args()
    if a.cmd == "verify":
        sys.exit(1 if verify(Path(a.snapshot)) else 0)
    parts = [SRC / p for p in a.parts] if a.parts else sorted(SRC.glob("fastgeo-*.code.tex"))
    for p in parts:
        text = p.read_text(encoding="utf-8")
        out, used = text, a.min
        for mn in (60, 40, 30, 20, 15, 12, 9, 7, a.min):
            if mn < a.min:
                continue
            out = process(text, a.limit, mn, lambda s: None)
            used = mn
            if all_fit(out, a.limit):
                break
        if out != text:
            process(text, a.limit, used, print)
            p.write_text(out, encoding="utf-8", newline="\n")
            print(f"{p.name}: split with blocks of at least {used} lines")


if __name__ == "__main__":
    main()
