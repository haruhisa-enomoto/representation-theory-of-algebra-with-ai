# Stratum GS-8: three-simple classes over GF(3) (quadratic, Loewy 4)

Date: 2026-07-23
Agent: claude
Engine: qpa (Rust QPA port, Python binding) 0.1.0, GF(3), bound 8, cap 200.
Program: `experiments/gorenstein-symmetry-counterexample/stratum8-three-simples-gf3-quadratic-loewy4.py`
Data: `data/gorenstein-symmetry-counterexample/stratum8-quiver-{3CD,3CT,3CDR,3CDD}-three-simples-quadratic-loewy4-gf3.json`

## Scope

The GS-5/GS-7 three-vertex quiver classes rerun over GF(3): oriented
3-cycle plus extra arrows, ideals `<I_2> + J^4`, Loewy length exactly 4,
F_3-subspaces enumerated as canonical RREFs, opposite folding by each
class's machine-validated involution, visibly monomial cases excluded.
`3CL` and `3CR` are omitted for the same reason as over GF(2): all their
degree-2 components are at most one-dimensional, so every presentation is
visibly monomial regardless of the field.

## Counts

| quiver | enumerated | op-folded | Loewy-excluded | monomial-excluded | computed | Gorenstein | undecided | candidates |
|---|---|---|---|---|---|---|---|---|
| `3CD` | 72 | 19 | 24 | 14 | 15 | 11 | 4 | 0 |
| `3CT` | 1568 | 534 | 446 | 57 | 531 | 314 | 217 | 0 |
| `3CDR` | 2592 | 1166 | 190 | 247 | 989 | 108 | 881 | 0 |
| `3CDD` | 7632 | 3097 | 1158 | 123 | 3254 | 1033 | 2221 | 0 |

Gorenstein id distributions: `3CD` id 1 (2), 3 (4), 4 (5); `3CT` id 1
(10), 3 (40), 4 (264); `3CDR` id 3 (16), 4 (77), 5 (15); `3CDD` id 3
(200), 4 (602), 5 (231).

## GS-8E: extension probe at the 1,466 anchors

Program: `extend-gs8-points.py`.
Data: `data/gorenstein-symmetry-counterexample/extension8-single-line-deg3-of-gs8-gorenstein-points-gf3.json`

All 5,778 single-line degree-3 extensions of the 1,466 anchors: 566
Loewy-excluded, 5,212 computed; 5,210 undecided (both sides lose
finiteness together) and exactly 2 remain Iwanaga--Gorenstein (both
`3CDR` id-3 anchors extending to id-4 algebras, both sides — the same
transition as the single surviving GF(2) extension in GS-7E). 0
candidates.

## GS-8T: tail probe at the anchors

Program: `perturb-gs8-points.py`.
Data: `data/gorenstein-symmetry-counterexample/perturbation5-cubic-tails-of-gs8-gorenstein-points-gf3.json`

Exact count of admissible (anchor, RREF relation, nonzero degree-3
coset) tails across the 1,466 anchors: 68, all at `3CDR` anchors (the
other classes have zero degree-3 quotient in every relation component;
full cosets, not lines, since over GF(3) tails `t` and `2t` give
different ideals). All 68 remain Iwanaga--Gorenstein. 0 candidates.

## Outcome

11,864 raw pairs, 4,789 computed, 1,466 Iwanaga--Gorenstein, 3,323
undecided, 0 counterexample candidates. This is by far the densest
Gorenstein locus of the campaign (1,466 anchors against 313 for the same
classes over GF(2)); the id range (1--5) matches GF(2). The extension
probe at every anchor again moves both sides at once.
