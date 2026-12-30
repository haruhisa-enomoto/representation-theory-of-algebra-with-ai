# Stratum GS-6: two-vertex quadratic-generated Loewy-4 GF(3) sieve

Date: 2026-07-23
Agent: claude
Engine: qpa (Rust QPA port, Python binding) 0.1.0, GF(3), bound 8, cap 200.
Program: `experiments/gorenstein-symmetry-counterexample/stratum6-gf3-quadratic-loewy4.py`
Data: `data/gorenstein-symmetry-counterexample/stratum6-quiver-*-quadratic-loewy4-gf3.json`

## Question

Does the field matter? The GS-1/GS-2 two-vertex classes rerun over GF(3):
ideals `<I_2> + J^4`, Loewy length exactly 4, `I_2` any F_3-subspace of
the degree-2 path space (canonical RREF enumeration), opposite folding by
the class involution, visibly monomial cases excluded.

## Counts

| quiver | enumerated | op-folded | Loewy-excluded | monomial-excluded | computed | Gorenstein | undecided | candidates |
|---|---|---|---|---|---|---|---|---|
| `[L]` | 48 | 8 | 15 | 19 | 6 | 2 | 4 | 0 |
| `[T]` | 36 | 10 | 11 | 6 | 9 | 5 | 4 | 0 |
| `[3T]` | 784 | 351 | 55 | 28 | 350 | 114 | 236 | 0 |
| `[LL]` | 1296 | 450 | 197 | 152 | 497 | 32 | 465 | 0 |
| `[LT]` | 2016 | — | 307 | 231 | 1478 | 8 | 1470 | 0 |

Gorenstein id values: `[L]` id 0 (2); `[T]` id 3 (5); `[3T]` id 3 (114);
`[LL]` id 0 (14), id 2 (18); `[LT]` id 2 (8). The shape mirrors GF(2)
(GS-1/GS-2) closely: same classes carry the finite locus, same id range.

`[DD]` (44,944 raw pairs) and `[2L]` (191,808 raw pairs) are deferred: a
`[DD]` pilot (shard 0 of 16, limit 60) computed 60 of 87 enumerated
pairs, all undecided, at ~6.5 s/row; the full class extrapolates to
roughly 31,000 computed rows (~56 CPU-hours), much over the batch budget.

## GS-6E: extension probe at the Gorenstein anchors

Program: `extend-gf3-points.py`.
Data: `data/gorenstein-symmetry-counterexample/extension3-single-line-deg3-of-gf3-gorenstein-points.json`
(L/T/3T) and `extension5-single-line-deg3-of-gf3-ll-lt-gorenstein-points.json`
(LL/LT).

L/T/3T part (121 anchors): 465 single-line degree-3 extensions, 460
computed, 458 undecided, 2 still Gorenstein (both `[L]`, id 0 -> id 1 on
both sides), 0 candidates. LL/LT part (40 anchors): 54 extensions, 26
Loewy-excluded, 28 computed, all undecided, 0 candidates. All 161 GF(3)
anchors are now extension-probed.

## Outcome

2340 computed presentations over five classes, 161 Iwanaga--Gorenstein,
2179 undecided, 0 counterexample candidates. Changing the field from
GF(2) to GF(3) does not open any one-sided behavior in these classes.
