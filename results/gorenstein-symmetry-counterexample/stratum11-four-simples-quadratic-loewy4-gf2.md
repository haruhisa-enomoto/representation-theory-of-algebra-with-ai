# Stratum GS-11: four-simple classes on the 4-cycle (GF(2), quadratic, Loewy 4)

Date: 2026-07-23
Agent: claude
Engine: qpa (Rust QPA port, Python binding) 0.1.0, GF(2), bound 8, cap 200.
Program: `experiments/gorenstein-symmetry-counterexample/stratum11-four-simples-quadratic-gf2.py`
Data: `data/gorenstein-symmetry-counterexample/stratum11-quiver-{4CD,4CDDo,4CDDa,4CT}-four-simples-quadratic-loewy4-gf2.json`

## Scope

Four-vertex quivers containing the oriented 4-cycle `a: 1->2, b: 2->3,
c: 3->4, d: 4->1` plus parallel structure (classes without parallel
arrows are visibly monomial throughout, as in GS-5): `4CD` = doubled
`1->2`; `4CDDo` = doubled opposite edges `1->2`, `3->4`; `4CDDa` =
doubled adjacent edges `1->2`, `2->3`; `4CT` = tripled `1->2`. Ideals
`<I_2> + J^4`, Loewy length exactly 4, opposite folding by
machine-validated involutions (validated at startup), visibly monomial
cases excluded.

## Counts

| quiver | enumerated | op-folded | Loewy-excluded | monomial-excluded | computed | Gorenstein | undecided | candidates |
|---|---|---|---|---|---|---|---|---|
| `4CD` | 100 | 33 | 25 | 27 | 15 | 7 | 8 | 0 |
| `4CDDo` | 625 | 270 | 61 | 118 | 176 | 56 | 120 | 0 |
| `4CDDa` | 3350 | 1343 | 488 | 246 | 1273 | 366 | 907 | 0 |
| `4CT` | 1024 | 416 | 161 | 114 | 333 | 124 | 209 | 0 |

Gorenstein id distributions: `4CD` id 1 (1), 3 (4), 4 (2); `4CDDo` id 3
(24), 4 (4), 5 (28); `4CDDa` id 2 (18), 3 (92), 4 (156), 5 (100); `4CT`
id 1 (4), 3 (50), 4 (52), 5 (18).

## Outcome

5,099 raw pairs, 1,797 computed, 553 Iwanaga--Gorenstein, 1,244
undecided, 0 counterexample candidates. The four-simple cycle classes
carry a dense Gorenstein locus (553 anchors, ids 1--5) in line with the
three-simple pattern; no one-sided behavior anywhere.
