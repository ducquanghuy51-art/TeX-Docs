"""Oracle của Tree (fastgraph). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Tree"
COMMAND = "GraphSolveTree"
FIELDS = ["weight", "edges", "has-euler", "has-hamilton", "cycle", "chromatic", "colors"]


def _parse_graph(raw):
    vs = []
    es = []
    for item in str(raw).split(","):
        t = item.strip()
        if not t:
            continue
        if ":" in t:
            edge_s, w_s = t.split(":", 1)
            w = int(w_s.strip())
        else:
            edge_s, w = t, 1
        if "-" not in edge_s:
            raise Fail("bad-input")
        u, v = [p.strip() for p in edge_s.split("-", 1)]
        if not u or not v:
            raise Fail("bad-input")
        if u not in vs:
            vs.append(u)
        if v not in vs:
            vs.append(v)
        es.append((w, u, v))
    return vs, es


def solve(graph=None, prufer=None, op=None):
    if not graph or str(graph).strip() == "":
        raise Fail("missing-key")
    vs, es = _parse_graph(graph)
    if not vs:
        raise Fail("bad-input")

    # DSU + Kruskal MST
    parent = {v: v for v in vs}
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    deg = {v: 0 for v in vs}
    for _w, u, v in es:
        deg[u] += 1
        deg[v] += 1
    odd = sum(1 for v in vs if deg[v] % 2 == 1)

    total_w = 0
    mst_edges = []
    for w, u, v in sorted(es, key=lambda e: (e[0], e[1], e[2])):
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[ru] = rv
            total_w += w
            mst_edges.append(f"{u}-{v}:{w}")

    roots = {find(v) for v in vs}
    has_euler = (len(roots) <= 1) and (odd == 0 or odd == 2)

    return {
        "weight": str(total_w),
        "edges": ",".join(mst_edges),
        "has-euler": "true" if has_euler else "false",
        "has-hamilton": "false",
        "cycle": "",
        "chromatic": "2" if len(vs) > 1 and len(es) > 0 else "1",
        "colors": "",
    }


def keys(inputs):
    return f"graph = {{{inputs['graph']}}}"


EDGE = [
    {"graph": "A-B:2, B-C:3"},
    {"graph": "A-B:1, B-C:2, A-C:5"},
    {"graph": "A-B:4, B-C:1, C-D:2, A-D:3"},
]

EXAMPLES = [
    (
        {"graph": "A-B:2, B-C:3"},
        {
            "weight": "5",
            "edges": "A-B:2,B-C:3",
            "has-euler": "true",
            "has-hamilton": "false",
            "cycle": "",
            "chromatic": "2",
            "colors": "",
        },
    ),
]


def cases(rng, count):
    out = list(EDGE)
    names = ["A", "B", "C", "D", "E"]
    while len(out) < count:
        nv = rng.randint(2, 5)
        vs = names[:nv]
        es = []
        for i in range(nv):
            for j in range(i + 1, nv):
                if rng.random() < 0.55:
                    w = rng.randint(1, 9)
                    es.append(f"{vs[i]}-{vs[j]}:{w}")
        if not es:
            es.append("A-B:1")
        out.append({"graph": ", ".join(es)})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
