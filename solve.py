"""SAT search for a triangle-free graph on {1..n} with no independent
FS(a,b,c) (Erdos #895, Hajnal variant, k=3). Requires python-sat:
    pip install python-sat
Usage: python3 solve.py [n]   (default 129; CaDiCaL via PySAT)"""
import sys, time, itertools, json
from pysat.solvers import Cadical153

def solve(n, k=3):
    pairs = [(i, j) for i in range(1, n + 1) for j in range(i + 1, n + 1)]
    idx = {p: i + 1 for i, p in enumerate(pairs)}
    clauses = []
    for a, b, c in itertools.combinations(range(1, n + 1), 3):
        clauses.append([-idx[(a, b)], -idx[(a, c)], -idx[(b, c)]])
    for base in itertools.combinations(range(1, n + 1), k):
        sums = set(); ok = True
        for mask in range(1, 1 << k):
            s = sum(base[i] for i in range(k) if mask >> i & 1)
            if s > n or s in sums:
                ok = False; break
            sums.add(s)
        if ok:
            clauses.append([idx[p] for p in itertools.combinations(sorted(sums), 2)])
    print(f"n={n} vars={len(pairs)} clauses={len(clauses)}", flush=True)
    t0 = time.time()
    with Cadical153(bootstrap_with=clauses) as s:
        sat = s.solve()
        print(f"n={n} SAT={sat} time={time.time()-t0:.1f}s", flush=True)
        if sat:
            model = set(s.get_model())
            edges = [list(p) for p in pairs if idx[p] in model]
            json.dump({"n": n, "k": k, "edges": edges},
                      open(f"witness_n{n}.json", "w"))
            print(f"wrote witness_n{n}.json edges={len(edges)}")
        return sat

if __name__ == "__main__":
    solve(int(sys.argv[1]) if len(sys.argv) > 1 else 129)
