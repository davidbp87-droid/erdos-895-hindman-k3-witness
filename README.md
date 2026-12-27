# Erdős Problem #895 (Hajnal variant, k=3): an avoiding graph on {1,…,129}

## Claim (finite partial advance; not a solution of #895, no prize claim)

There exists a triangle-free graph on the vertex set {1, …, 129} with
**no independent set of the form FS(a,b,c)** — the 7 nonempty subset sums
of three distinct positive integers a<b<c, **with all seven subset sums
required to be distinct** (the convention used throughout this package)
and ≤129. The explicit graph (1348 edges) is in `witness_n129.json`.

Consequently, if N(3) denotes the least n such that every triangle-free
graph on {1,…,n} contains an independent FS(a,b,c), then

**N(3) ≥ 130.**

No exact value of N(3) is claimed; SAT searches at n≥130 were still
running / inconclusive at packaging time (see batch report).

## Prior work (declared honestly)

- Erdős–Hajnal #895 as stated (independent a, b, a+b, i.e. k=2) was
  resolved by Barber (personal communication, SAT) with threshold n≥18.
- Hajnal's stronger question (independent FS set for general k) was
  recorded as open on erdosproblems.com/895. Deuber–Gunderson–Hindman–
  Strauss studied independent finite sums in K_m-free graphs.
- **Dec-2026 claim:** Palomar registry entry PALOMAR-2026-12-21-000070
  (registered 21 Dec 2026) claims a complete Lean proof that for every k
  and all sufficiently large n an independent FS set exists. That claim,
  if correct, implies N(3) is finite; it does not give its value. This
  package only bounds N(3) from below and does not compete with that proof.
- Erdős Problem a Day page for #895 (checked 2026-12-26) states nobody
  has sent an attempt yet. No prior explicit k=3 avoiding graph or lower
  bound for N(3) was located in the novelty search below; absence of a
  located source is not proof none exists.

## Novelty check (2026-12-26)

Sources checked before computing: erdosproblems.com/895 and its
proof-claims thread; erdosproblemaday.com/problem/895; OEIS keyword
search (no sequence for N(k) located); Zenodo/DataCite and web search
for "Erdős 895" December 2026 (Palomar entry above located and declared);
web search for Hajnal/Hindman k=3 threshold / avoiding graph (no finite
threshold value or witness located).

## How it was found / how to check

`solve.py` encodes edge variables with (i) triangle clauses
(¬e_ab ∨ ¬e_ac ∨ ¬e_bc) and (ii) for every base a<b<c whose 7 subset
sums are distinct and ≤n, a clause requiring at least one edge inside
FS(a,b,c); solved with CaDiCaL via PySAT (`pip install python-sat`).
Witnesses were also found for every n≤129 tested (40,45,…,129).

Independent verification (second implementation, pure stdlib, no solver):

    nice -n 10 python3 verify.py
    # PASS n=129 edges=1348: triangle-free, no independent FS(a,b,c)
    # PASS negative control rejected: empty graph n=7
    # PASS negative control rejected: triangle

## Disclosure

Prepared with AI assistance (Muse (Meta) Spark 1.3). David Balsa
authorized this work and did not personally check the mathematics.
Not peer reviewed.

## Reviewer note (2026-12-27)
Convention clarified after review (VERIFIED, 2026-12-27): the bound
N(3) >= 130 above is for the distinct-subset-sums convention stated in
the claim. Under the Formal Conjectures wording, where the seven sums
are not required to be distinct, this witness graph does NOT work: for
a,b,c = 1,21,22 the subset-sum set {1,21,22,23,43,44} is independent in
it (checked directly against witness_n129.json). The reviewer reports
a different graph on 129 vertices avoiding those too, so N(3) >= 130
would hold either way; that graph is the reviewer's and is not included
or claimed here.
