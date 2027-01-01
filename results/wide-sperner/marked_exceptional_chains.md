# Symmetric chains for marked exceptional diagrams

Date: 2026-12-31T22:12:26+09:00
Agent: Codex
Status: verified-computationally for the 19 cases below.

For the marks in E6, E7, E8, this checks a partition of the
noncrossing lattice outside [1,tc] and [t,c] into saturated
chains whose endpoint ranks sum to the rank n. Here c is the
ordered product of simple reflections along the chain
0,…,n−2 followed by the reflection at n−1 attached to 2.
Products act rightmost factor first. For each type t runs through
one representative of each orbit of reflections under conjugation
by c. The orbit sizes sum to 36, 63 and 120 respectively.

## Reproduction

From the repository root on Linux x86-64, Python 3.12.11,
SymPy 1.14.0, SciPy 1.18.1 and NumPy 2.5.1, run

```sh
uv run python experiments/wide-sperner/marked_exceptional_chains.py
uv run python experiments/wide-sperner/marked_exceptional_chains.py --verify
```

The local certificate is
`data/wide-sperner/marked_exceptional_chains.json`.
Its SHA-256 at generation was
`4901aaabe30e210f86fb1166a747b9a05dd5b1ddfa49d334f3c0299fd0021420`.
It maps type and reflection number to lists of chains with masks
in hexadecimal. Positive roots start with the simple roots in
the order above. Scan the growing list, appending each new
positive representative of its simple reflections in that order.
Bit j is set for a root numbered j in the moved space, starting
with bit 0. The note for Claim 59 proves the recurrence and
order test. This calculation uses finite root systems and
directed graphs only.

In E7 the generator first fixes a perfect matching of ranks
3 and 4. In all types it then starts with the two remaining
outermost levels and uses unit vertex capacities to find
disjoint paths between them, removing every vertex used and
repeating. In even rank unused central elements stand alone.

The shuffle uses Python's Random with seed 0 for each case.
Flow tie choices can depend on the implementation. The saved
certificate is checked without a solver. The verifier generates
the marked sets, checks exact coverage with no repeats and tests
all adjacent inclusions by masks and ranks and all endpoint sums.

## Checked cases

The complete level sizes before either deletion are
(1,36,204,351,204,36,1), (1,63,546,1470,1470,546,63,1)
and (1,120,1540,6120,9518,6120,1540,120,1).
There are 201292 node occurrences in the marked sets.

| Type | Root number | Orbit | Nodes | Chains |
|---|---:|---:|---:|---:|
| E6 | 0 | 12 | 469 | 211 |
| E6 | 5 | 6 | 569 | 251 |
| E6 | 6 | 12 | 665 | 291 |
| E6 | 11 | 6 | 733 | 317 |
| E7 | 0 | 9 | 2816 | 1025 |
| E7 | 3 | 9 | 2494 | 915 |
| E7 | 6 | 9 | 3302 | 1190 |
| E7 | 7 | 9 | 3632 | 1305 |
| E7 | 11 | 9 | 3432 | 1240 |
| E7 | 13 | 9 | 3880 | 1386 |
| E7 | 18 | 9 | 3740 | 1339 |
| E8 | 0 | 15 | 20064 | 7768 |
| E8 | 3 | 15 | 16760 | 6578 |
| E8 | 7 | 15 | 22220 | 8538 |
| E8 | 8 | 15 | 23364 | 8958 |
| E8 | 12 | 15 | 21748 | 8408 |
| E8 | 15 | 15 | 24240 | 9256 |
| E8 | 20 | 15 | 23260 | 8918 |
| E8 | 22 | 15 | 23904 | 9136 |
