# Torsion-part census

Exact census of the finite poset `Sol(M) = {U <= M : Hom(U, M/U) = 0}` of
torsion parts of every module of bounded length over small algebras and
prime fields, with tests of the poset properties and counting inequalities
discussed in
`threads/ringel-brick-chain-filtrations/notes/2026-09-03-090503-torsion-part-theory.md`.

Engine: Python binding `qpa` of the QPA_rust_python port (commit recorded in
the note).  Left modules over path algebras and admissible quotients, prime
field coefficients.  `ringel_factorial_probe.py` is the earlier
brick-chain-filtration counter, copied here because the census imports it.

Commands (run from the repository root):

```sh
uv run python experiments/paper-conjecture-resolutions/torsion-part-census/sol_census.py --length 5 --prime 2 > census_gf2_len5.jsonl
uv run python experiments/paper-conjecture-resolutions/torsion-part-census/sol_census.py --length 4 --prime 3 --only Kron2
uv run python experiments/paper-conjecture-resolutions/torsion-part-census/sol_census.py --length 4 --prime 3 --only cyc2_ab0
uv run python experiments/paper-conjecture-resolutions/torsion-part-census/sol_census.py --length 4 --prime 3 --only D4out
```

Scope: every module (not only indecomposables) of length at most the bound,
as enumerated by QPA's `all_modules_of_length_at_most`.  Families: linear
`A3`, `A4`; outward `D4`; Kronecker; `k(1<->2)/(ab)`; cyclic Nakayama with
Kupisch series (4,4,4); linear `A3` with radical square zero.

Per family the JSON line records the modules for which `Sol(M)` is not a
lattice, is a lattice but not semidistributive, has more maximal chains
than `length!`, more elements of some length `d` than `C(length, d)`, more
than `2^length` elements, or violates the foundation weight inequality (W);
and the maxima of `|Sol(M)|`, maximal-chain count, and foundation count per
length.
