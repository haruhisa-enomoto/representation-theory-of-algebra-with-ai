# Stratum GS-7: three-simple classes with parallel structure (GF(2), quadratic, Loewy 4)

Date: 2026-07-23
Agent: claude
Engine: qpa (Rust QPA port, Python binding) 0.1.0, GF(2), bound 8, cap 200.
Program: `experiments/gorenstein-symmetry-counterexample/stratum5-three-simples-quadratic-gf2.py`
Data: `data/gorenstein-symmetry-counterexample/stratum7-quiver-{3CDD,3CDR,3CT}-three-simples-quadratic-loewy4-gf2.json`

## Scope

Three-vertex quivers on the oriented 3-cycle with parallel structure (GS-5
showed classes without parallel arrows or loops carry no non-monomial
quadratic-generated case): `3CDD` = doubled edges `1->2` and `2->3` plus
`c: 3->1`; `3CDR` = doubled `1->2`, single `2->3`, `3->1`, plus reverse
`d: 2->1`; `3CT` = tripled edge `1->2` plus `b: 2->3`, `c: 3->1`. All three
are isomorphic to their opposites (involutions machine-validated); ideals
`<I_2> + J^4`, Loewy length exactly 4, visibly monomial cases excluded.

## Counts

| quiver | enumerated | op-folded | Loewy-excluded | monomial-excluded | computed | Gorenstein | undecided | candidates |
|---|---|---|---|---|---|---|---|---|
| `3CDD` | 1675 | 662 | 243 | 123 | 647 | 202 | 445 | 0 |
| `3CDR` | 1250 | 551 | 100 | 247 | 352 | 30 | 322 | 0 |
| `3CT` | 512 | 176 | 130 | 57 | 149 | 81 | 68 | 0 |

Gorenstein id distributions: `3CDD` id 3 (53), id 4 (110), id 5 (39);
`3CDR` id 3 (5), id 4 (19), id 5 (6); `3CT` id 1 (4), id 3 (16), id 4
(61). These include the campaign's first id-5 algebras. The Gorenstein
locus is far denser here (313 of 1148 computed) than in any two-simple
stratum.

## GS-7E: extension probe at the 313 anchors

Program: `extend-3cd-points.py` per class.
Data: `data/gorenstein-symmetry-counterexample/extension4-single-line-deg3-of-gs7-gorenstein-points-gf2.json`

All 901 single-line degree-3 extensions of the 313 Gorenstein anchors: 123
Loewy-excluded, 778 computed; 777 undecided (both sides lose finiteness
together) and exactly 1 remains Iwanaga--Gorenstein (a `3CDR` id-3 anchor
extending to an id-4 algebra, both sides). 0 candidates.

## Outcome

Closed, no counterexample candidate. Every probed deformation of the
finite locus again moves both sides at once.
