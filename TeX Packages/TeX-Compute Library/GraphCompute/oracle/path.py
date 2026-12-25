"""Oracle của Path (fastgraph). Viết từ định nghĩa toán, không từ mã TeX (luật T11)."""
import heapq
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from oracle import Fail, cli  # noqa: E402

OBJECT = "Path"
COMMAND = "GraphSolvePath"
FIELDS = ["distance", "path", "max-flow", "matching-size"]


def _parse_graph(raw):
    adj = {}
    for item in str(raw).split(","):
        t = item.strip()
        if not t:
            continue
        if ":" in t:
            edge_s, w_s = t.split(":", 1)
            w = int(w_s.strip())
        else:
            edge_s, w = t, 1
        if w < 0 or "-" not in edge_s:
            raise Fail("bad-input")
        u, v = [p.strip() for p in edge_s.split("-", 1)]
        if not u or not v:
            raise Fail("bad-input")
        adj.setdefault(u, []).append((v, w))
        adj.setdefault(v, []).append((u, w))
    return adj


def solve(graph, source=None, target_node=None, op=None, **kwargs):
    if target_node is None:
        target_node = kwargs.get("target-node")
    adj = _parse_graph(graph)
    if not adj:
        raise Fail("bad-input")
    src = str(source).strip() if source else sorted(adj.keys())[0]
    dst = str(target_node).strip() if target_node else sorted(adj.keys())[-1]
    if src not in adj or dst not in adj:
        return {"distance": "-1", "path": "", "max-flow": "0", "matching-size": "0"}

    dist = {src: 0}
    prev = {}
    pq = [(0, src)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist.get(u, 10**18):
            continue
        if u == dst:
            break
        for v, w in sorted(adj[u]):
            nd = d + w
            if nd < dist.get(v, 10**18):
                dist[v] = nd
                prev[v] = u
                heapq.heappush(pq, (nd, v))

    if dst not in dist:
        return {"distance": "-1", "path": "", "max-flow": "0", "matching-size": "0"}
    path = []
    cur = dst
    while cur in prev:
        path.append(cur)
        cur = prev[cur]
    path.append(src)
    path.reverse()
    return {
        "distance": str(dist[dst]),
        "path": ",".join(path),
        "max-flow": "0",
        "matching-size": "0",
    }


def keys(inputs):
    parts = [f"graph = {{{inputs['graph']}}}"]
    if inputs.get("source"):
        parts.append(f"source = {inputs['source']}")
    if inputs.get("target-node"):
        parts.append(f"target-node = {inputs['target-node']}")
    return ", ".join(parts)


EDGE = [
    {"graph": "A-B:2, B-C:3", "source": "A", "target-node": "C"},
    {"graph": "A-B:1, B-C:1, A-C:5", "source": "A", "target-node": "C"},
    {"graph": "A-B:2, C-D:3", "source": "A", "target-node": "D"},
]

EXAMPLES = [
    (
        {"graph": "A-B:2, B-C:3", "source": "A", "target-node": "C"},
        {"distance": "5", "path": "A,B,C", "max-flow": "0", "matching-size": "0"},
    ),
]


def cases(rng, count):
    out = list(EDGE)
    names = ["A", "B", "C", "D", "E"]
    while len(out) < count:
        nv = rng.randint(3, 5)
        vs = names[:nv]
        es = []
        for i in range(nv):
            for j in range(i + 1, nv):
                if rng.random() < 0.5:
                    w = rng.randint(1, 9)
                    es.append(f"{vs[i]}-{vs[j]}:{w}")
        if not es:
            es.append("A-B:1")
        out.append({"graph": ", ".join(es), "source": vs[0], "target-node": vs[-1]})
    return out


if __name__ == "__main__":
    cli(sys.modules[__name__])
