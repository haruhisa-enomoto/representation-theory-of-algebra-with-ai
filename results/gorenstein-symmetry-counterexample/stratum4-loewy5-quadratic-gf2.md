# Stratum GS-4: Loewy-length-5 quadratic-generated GF(2) sieve

Date: 2026-07-23
Agent: claude
Engine: qpa (Rust QPA port, Python binding) 0.1.0, GF(2), bound 8.
Program: `experiments/gorenstein-symmetry-counterexample/stratum4-loewy5-quadratic-gf2.py`
Data: `data/gorenstein-symmetry-counterexample/stratum4-quiver-*.json`

## Question

Does any algebra `kQ/(<I_2> + J^5)` of Loewy length exactly 5 on the
two-vertex quiver classes have exactly one finite self-injective dimension?

## Scope and counts

Same quadratic case lists as GS-2 (the ideal is determined by `I_2`), one
more radical layer. Classes `[L]`, `[T]`, `[3T]`, `[LL]`, `[LT]`, `[DD]`
are fully closed; `[2L]` is pending (case-list histogram in progress).
Large algebras run as a separate dimension-tail sub-stratum at cap 80
(`[DD]`: dimensions >= 24, 239 rows); the main parts at cap 200. Exact
per-class counts (enumerated = folded + Loewy-excluded + monomial-excluded
+ computed):

| quiver | enumerated | folded | Loewy<5 | monomial | computed | Gorenstein | undecided |
|---|---|---|---|---|---|---|---|
| `[L]` | 40 | 5 | 18 | 16 | 1 | 0 | 1 |
| `[T]` | 25 | 3 | 15 | 5 | 2 | 0 | 2 |
| `[3T]` | 256 | 56 | 129 | 22 | 49 | 0 | 49 |
| `[LL]` | 625 | 193 | 139 | 141 | 152 | 2 | 150 |
| `[LT]` | 800 | — | 260 | 203 | 337 | 0 | 337 |
| `[DD]` | 4489 | 1113 | 1849 | 120 | 1407 | 120 | 1287 |

`[DD]` main part (dimensions 12--21, 1168 rows, 4 shards) plus tail
(dimensions 24--46, 239 rows, cap 80). All 120 `[DD]` Gorenstein points
have id 4 on both sides; the tail is entirely undecided.

## Outcome

1948 computed presentations over six classes, 122 Iwanaga--Gorenstein
(2 in `[LL]` id 2; 120 in `[DD]` id 4), 1826 undecided, 0 counterexample
candidates. The Gorenstein locus at Loewy length 5 is thin except in
`[DD]`, where the doubled 2-cycle carries a dense id-4 locus (120 of 1407
computed) — mirroring the GS-2 pattern where `[DD]` was also the densest
class. `[2L]` remains pending.
