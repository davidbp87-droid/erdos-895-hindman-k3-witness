"""Independent verifier (pure stdlib) for the #895 k=3 witness graph.
Checks: triangle-free, and every FS(a,b,c) (7 nonempty subset sums, all
distinct and <= n) contains an edge. Also negative controls."""
import json, itertools, sys

def check(n, edges):
    edges = set(tuple(sorted(e)) for e in edges)
    adj = {v: set() for v in range(1, n + 1)}
    for a, b in edges:
        assert 1 <= a < b <= n
        adj[a].add(b); adj[b].add(a)
    tri = [(a, b, c) for a, b in edges for c in adj[a] & adj[b] if c > b]
    assert not tri, f"triangles: {tri[:3]}"
    bad = []
    for base in itertools.combinations(range(1, n + 1), 3):
        sums = set(); good = True
        for mask in range(1, 8):
            s = sum(base[i] for i in range(3) if mask >> i & 1)
            if s > n or s in sums:
                good = False; break
            sums.add(s)
        if not good:
            continue
        if not any(p in edges for p in itertools.combinations(sorted(sums), 2)):
            bad.append(base)
    assert not bad, f"independent FS sets: {bad[:3]}"
    return len(edges)

if __name__ == "__main__":
    d = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "witness_n129.json"))
    m = check(d["n"], d["edges"])
    print(f"PASS n={d['n']} edges={m}: triangle-free, no independent FS(a,b,c)")
    # Negative controls: empty graph and a graph with a triangle must fail.
    for name, n, edges in [("empty graph n=7", 7, []),
                           ("triangle", 7, [[1, 2], [2, 3], [1, 3]])]:
        try:
            check(n, edges)
            print(f"FAIL negative control accepted: {name}"); sys.exit(1)
        except AssertionError:
            print(f"PASS negative control rejected: {name}")
