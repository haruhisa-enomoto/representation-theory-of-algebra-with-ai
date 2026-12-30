# Finite modules for the generic Hom-witness obstruction

Date: 2026-09-23T06:14:10+09:00
Agent: /root
Status: verified-computationally over Q, with the separate all-scope
arguments in the linked mathematical note

This closed check concerns the three-arrow Kronecker algebra, two
specified modules N_0,N, and their specified inclusion. It is not a
search over modules or a computation with an infinite division ring.

Run from the repository root:

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/brick-conjectures/verify_generic_hom_capture.py
```

The successful run used Python 3.12.11 and qpa-rust 0.1.0 through
`import qpa`, with exact rational coefficients. Modules are right
modules with row actions; all three arrows a,b,c go from vertex 1 to
vertex 2. Products are in traversal order. There are no length-two
paths, so the engine's length-two truncation equals the path algebra.

The [verifier](../../experiments/brick-conjectures/verify_generic_hom_capture.py)
records the matrices and computed invariants in
`data/brick-conjectures/generic-hom-capture.json`. That output is local
and ignored by Git; the complete deterministic inputs and assertions
are in the verifier.

| Invariant | Value |
| --- | --- |
| Algebra dimension | 5 |
| dimvec N_0 | (1,3) |
| dimvec N | (4,8) |
| Inclusion kernel | (0,0) |
| Inclusion cokernel | (3,5) |
| dim End(N_0) | 1 |
| dim End(N) | 1 |
| dim Ext^1(N,N) | 17 |

QPA performs all algebra and module calculations. The
[mathematical note](../../threads/brick-conjectures/notes/2026-09-23-061609-finite-hom-witnesses-and-the-weyl-obstruction.md)
independently proves the inclusion and brickness, identifies the
finite spaces inside the Weyl generic module, and classifies every
finite module satisfying the proposed rank-one realization condition.
The latter classification is not inferred from these finite checks.
Exact field extension preserves the finite data on passage from Q to C.
