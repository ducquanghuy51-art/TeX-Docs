#!/usr/bin/env python3
"""Turn bench/results/<tag>.json into a Markdown table (bench/results/<tag>.md) and print derived figures."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
tag = sys.argv[1] if len(sys.argv) > 1 else "baseline"
d = json.loads((ROOT / "bench" / "results" / f"{tag}.json").read_text(encoding="utf-8"))
sc = d["scenarios"]
m = d["machine"]
lines = [f"# Benchmark `{tag}`", "",
         f"- Date: {d['date']}", f"- Package: `{Path(d['sty']).name}` (sha256 `{d['sty_sha256'][:16]}…`)",
         f"- Machine: {m.get('cpu')} / {m.get('logical_cores')} logical cores / {m.get('ram_gb')} GB / {m.get('platform')}",
         f"- TeX: {m.get('tex')}", "",
         "| Scenario | Runs | Median s | Min s | Max s | CPU load before | String chars | Strings | Multiletter cs | TeX errors | Note |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
for n, s in sc.items():
    r = s["last_run"]
    note = []
    if r.get("capacity_exceeded"):
        note.append(f"**TeX capacity exceeded: {r['capacity_exceeded']}**")
    if not s["repeated"]:
        note.append("single run")
    lines.append(f"| {n} | {s['runs']} | {s['median_secs']:.2f} | {s['min_secs']:.2f} | {s['max_secs']:.2f} | "
                 f"{s.get('cpu_load_before_percent')} % | {r.get('string_chars', '-'):,} | {r.get('strings', '-'):,} | "
                 f"{r.get('multiletter_cs', '-'):,} | {r.get('tex_errors')} | {'; '.join(note)} |")
lines.append("")
# derived: per-triangle cost
load = sc["B0b_load_only"]["median_secs"]
chars0 = sc["B0b_load_only"]["last_run"]["string_chars"]
lines += ["## Derived figures", "",
          f"Package load alone: {load - sc['B0a_article_only']['median_secs']:.2f} s over a bare article "
          f"({chars0 - sc['B0a_article_only']['last_run']['string_chars']:,} string characters).", "",
          "| N distinct triangles | Time above load (s) | s per triangle | String chars per triangle |", "|---|---|---|---|"]
for k in ("B1_triangles_N001", "B1_triangles_N010", "B1_triangles_N040", "B1_triangles_N100"):
    n = int(k[-3:])
    t = sc[k]["median_secs"] - load
    ch = (sc[k]["last_run"]["string_chars"] - chars0) / n
    lines.append(f"| {n} | {t:.2f} | {t / n:.3f} | {ch:,.0f} |")
r = sc["B2_triangles_reuse_N250"]
lines += ["", f"With the SAME ids reused 250 times: {(r['median_secs'] - load) / 250:.3f} s per triangle, "
          f"{(r['last_run']['string_chars'] - chars0):,} string characters in total "
          f"(single run; the other processes of the machine were not controlled beyond the CPU load shown above).", ""]
out = ROOT / "bench" / "results" / f"{tag}.md"
out.write_text("\n".join(lines), encoding="utf-8")
print("\n".join(lines))
