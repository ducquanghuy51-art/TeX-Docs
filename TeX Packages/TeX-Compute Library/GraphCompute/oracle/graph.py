"""Oracle của Graph (fastgraph). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
from collections import deque
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Graph"
COMMAND = "GraphSolveGraph"
FIELDS = ["num-v", "num-e", "degrees", "components", "is-connected", "order"]


def _parse_list(raw):
    if raw is None:
        return []
    if isinstance(raw, (list, tuple)):
        return [str(x).strip() for x in raw if str(x).strip()]
    return [x.strip() for x in str(raw).split(",") if x.strip()]


def solve(vertices=None, edges=None, directed=False, op=None):
    vs = []
    for v in _parse_list(vertices):
        if v not in vs:
            vs.append(v)
    es = []
    for e in _parse_list(edges):
        body = e.split(":", 1)[0].strip()
        if "-" not in body:
            raise Fail("bad-input")
        u, v = [p.strip() for p in body.split("-", 1)]
        if not u or not v:
            raise Fail("bad-input")
        if u not in vs:
            vs.append(u)
        if v not in vs:
            vs.append(v)
        es.append((u, v))

    is_dir = str(directed).strip().lower() == "true"
    adj = {v: [] for v in vs}
    deg = {v: 0 for v in vs}
    for u, v in es:
        adj[u].append(v)
        deg[u] += 1
        if not is_dir:
            adj[v].append(u)
            deg[v] += 1
    for v in vs:
        adj[v].sort()

    # Connected components (undirected view)
    uadj = {v: set() for v in vs}
    for u, v in es:
        uadj[u].add(v)
        uadj[v].add(u)
    seen = set()
    comps = 0
    for v in vs:
        if v not in seen:
            comps += 1
            q = deque([v])
            seen.add(v)
            while q:
                cur = q.popleft()
                for nb in sorted(uadj[cur]):
                    if nb not in seen:
                        seen.add(nb)
                        q.append(nb)

    # BFS order starting from first vertex
    order = []
    if vs:
        visited = {vs[0]}
        q = deque([vs[0]])
        while q:
            cur = q.popleft()
            order.append(cur)
            for nb in adj[cur]:
                if nb not in visited:
                    visited.add(nb)
                    q.append(nb)

    return {
        "num-v": str(len(vs)),
        "num-e": str(len(es)),
        "degrees": ",".join(str(deg[v]) for v in vs),
        "components": str(comps),
        "is-connected": "true" if comps <= 1 else "false",
        "order": ",".join(order),
    }


def keys(inputs):
    parts = []
    if inputs.get("vertices"):
        parts.append(f"vertices = {{{inputs['vertices']}}}")
    if inputs.get("edges"):
        parts.append(f"edges = {{{inputs['edges']}}}")
    if inputs.get("directed"):
        parts.append(f"directed = {str(inputs['directed']).lower()}")
    return ", ".join(parts)


EDGE = [
    {"vertices": "A, B, C", "edges": "A-B:2, B-C:3"},
    {"vertices": "A, B, C, D", "edges": "A-B:1, C-D:1"},
    {"vertices": "A, B, C", "edges": "A-B:1, B-C:1, C-A:1"},
]

EXAMPLES = [
    (
        {"vertices": "A, B, C", "edges": "A-B:2, B-C:3"},
        {
            "num-v": "3",
            "num-e": "2",
            "degrees": "1,2,1",
            "components": "1",
            "is-connected": "true",
            "order": "A,B,C",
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
                if rng.random() < 0.45:
                    w = rng.randint(1, 9)
                    es.append(f"{vs[i]}-{vs[j]}:{w}")
        out.append({"vertices": ", ".join(vs), "edges": ", ".join(es)})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
