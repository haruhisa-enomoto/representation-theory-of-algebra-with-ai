# Verification of the four-arrow trace bound

Date: 2026-09-13T21:06:44+09:00
Agent: /root
Status: verified-computationally in the finite scopes below

The [agent proof](../../threads/fd-atlas-problem-resolution/notes/2026-09-13-210728-four-arrow-trace-bound.md)
proves dim A≤20 and rad⁷ A=0 for arbitrary admissible quotients on the
quiver a,b:0→1, c,d:1→0 with A/[A,A]≅k², over every field. This record
checks the finite quadratic census that suggested the proof and its
sharpness witnesses.

Run from the repository root:

```bash
uv run python experiments/fd-atlas-problem-resolution/verify_four_arrow_trace_bound.py \
  --output data/fd-atlas-problem-resolution/four-arrow-trace-bound.json
```

Engine: QPA Rust port through the Python bindings, package `qpa-rust`
0.1.0; Python 3.12.11. The campaign QPA preflight passed. Modules are
right modules, and path multiplication is in traversal order.

Over F₂, the program enumerates all complementary pairs of subspaces
in the four-dimensional quadratic cycle space. There are 802 labelled
pairs and 20 orbits under the 72 changes of arrow bases and vertex swaps.
For each orbit QPA computes the quotient after adding J⁸. Eighteen
orbits have degree six zero and total dimension at most 16; because the
relations are homogeneous, this establishes the same vanishing in their
untruncated quadratic algebras. Two orbits have Hilbert dimensions
2,4,4,4,4,4,4,4 through degree seven. The infinite-dimensional description
of those two orbits is proved in the note, not inferred from a cutoff.

Over Q, adding adbc to `(ac,bd,da,cb)` gives graded dimensions
2,4,4,4,3,2,1, total dimension 20 and Loewy length seven. The verifier
checks that every surviving positive closed path has a zero cyclic
rotation. Adding adbc+bcad instead gives dimensions 2,4,4,4,3, total
17 and Loewy length five. The all-field statements follow from the
path calculations in the proof.

Data: `data/fd-atlas-problem-resolution/four-arrow-trace-bound.json`.
It records every orbit representative, its multiplicity and graded
counts, together with the two quartic-relation witnesses. This is a
closed deterministic verification; no bounded-resolution inference
or claim of finite global dimension for the sharp witness is made.
