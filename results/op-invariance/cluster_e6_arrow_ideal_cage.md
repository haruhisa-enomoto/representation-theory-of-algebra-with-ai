# Dense cluster-tilted E6 arrow-ideal OP cage

Date: `2026-07-15T08:57:52+09:00`

Command: `uv run python experiments/op-invariance/cluster_e6_arrow_ideal_cage.py`

The fixed core is the cluster-tilted E6 presentation obtained by the
zero-based mutation sequence `[1,3,2]`. Computation uses right modules
over `GF(2)`, direct-sum-safe Hom-image Fac closure, and direct joint-kernel
Sub closure. The opposite profile is induced independently from the
explicit opposite baseline presentation.

## Scope and result

- Input singleton/pair arrow generating sets: `45`.
- Distinct two-sided ideals after deduplication: `45`.
- Completed exact profile comparisons: `45`.
- Graded OP matches: `45`.
- Weak OP matches: `45`.
- Counterexamples: `[]`.
- Palindromic quotient profiles: `4`.

| arrow generators | ideal basis | ideal dim | quotient dim | indecs | closed sets | triple OP | palindromic |
|---|---|---:|---:|---:|---:|---|---|
| `a` | `a,bi` | 2 | 18 | 28 | 47040 | MATCH | no |
| `b` | `b,bi,eg` | 3 | 17 | 25 | 24192 | MATCH | no |
| `c` | `c,cd,gi` | 3 | 17 | 25 | 23520 | MATCH | no |
| `d` | `d,cd,eg` | 3 | 17 | 32 | 69120 | MATCH | no |
| `e` | `e,eg,he` | 3 | 17 | 32 | 69120 | MATCH | no |
| `f` | `f,gi` | 2 | 18 | 28 | 47040 | MATCH | no |
| `g` | `g,eg,gi` | 3 | 17 | 25 | 24192 | MATCH | no |
| `h` | `h,bi,he` | 3 | 17 | 25 | 23520 | MATCH | no |
| `i` | `i,bi,gi` | 3 | 17 | 25 | 26460 | MATCH | no |
| `a,b` | `a,b,bi,eg` | 4 | 16 | 24 | 16128 | MATCH | no |
| `a,c` | `a,c,bi,cd,gi` | 5 | 15 | 20 | 6720 | MATCH | no |
| `a,d` | `a,d,bi,cd,eg` | 5 | 15 | 24 | 15360 | MATCH | no |
| `a,e` | `a,e,bi,eg,he` | 5 | 15 | 24 | 15360 | MATCH | no |
| `a,f` | `a,f,bi,gi` | 4 | 16 | 23 | 14112 | MATCH | no |
| `a,g` | `a,g,bi,eg,gi` | 5 | 15 | 21 | 9072 | MATCH | no |
| `a,h` | `a,h,bi,he` | 4 | 16 | 21 | 7840 | MATCH | no |
| `a,i` | `a,i,bi,gi` | 4 | 16 | 21 | 8820 | MATCH | no |
| `b,c` | `b,c,bi,cd,eg,gi` | 6 | 14 | 17 | 3456 | MATCH | yes |
| `b,d` | `b,d,bi,cd,eg` | 5 | 15 | 22 | 9216 | MATCH | no |
| `b,e` | `b,e,bi,eg,he` | 5 | 15 | 22 | 9216 | MATCH | no |
| `b,f` | `b,f,bi,eg,gi` | 5 | 15 | 21 | 9072 | MATCH | no |
| `b,g` | `b,g,bi,eg,gi` | 5 | 15 | 21 | 9072 | MATCH | no |
| `b,h` | `b,h,bi,eg,he` | 5 | 15 | 18 | 4032 | MATCH | no |
| `b,i` | `b,i,bi,eg,gi` | 5 | 15 | 18 | 4536 | MATCH | no |
| `c,d` | `c,d,cd,eg,gi` | 5 | 15 | 22 | 10080 | MATCH | no |
| `c,e` | `c,e,cd,eg,gi,he` | 6 | 14 | 21 | 7560 | MATCH | no |
| `c,f` | `c,f,cd,gi` | 4 | 16 | 21 | 7840 | MATCH | no |
| `c,g` | `c,g,cd,eg,gi` | 5 | 15 | 18 | 4032 | MATCH | no |
| `c,h` | `c,h,bi,cd,gi,he` | 6 | 14 | 21 | 7560 | MATCH | no |
| `c,i` | `c,i,bi,cd,gi` | 5 | 15 | 22 | 10080 | MATCH | no |
| `d,e` | `d,e,cd,eg,he` | 5 | 15 | 30 | 34560 | MATCH | no |
| `d,f` | `d,f,cd,eg,gi` | 5 | 15 | 24 | 15360 | MATCH | no |
| `d,g` | `d,g,cd,eg,gi` | 5 | 15 | 22 | 9216 | MATCH | no |
| `d,h` | `d,h,bi,cd,eg,he` | 6 | 14 | 21 | 7560 | MATCH | no |
| `d,i` | `d,i,bi,cd,eg,gi` | 6 | 14 | 21 | 8640 | MATCH | yes |
| `e,f` | `e,f,eg,gi,he` | 5 | 15 | 24 | 15360 | MATCH | no |
| `e,g` | `e,g,eg,gi,he` | 5 | 15 | 22 | 9216 | MATCH | no |
| `e,h` | `e,h,bi,eg,he` | 5 | 15 | 22 | 10080 | MATCH | no |
| `e,i` | `e,i,bi,eg,gi,he` | 6 | 14 | 21 | 8640 | MATCH | yes |
| `f,g` | `f,g,eg,gi` | 4 | 16 | 24 | 16128 | MATCH | no |
| `f,h` | `f,h,bi,gi,he` | 5 | 15 | 20 | 6720 | MATCH | no |
| `f,i` | `f,i,bi,gi` | 4 | 16 | 21 | 8820 | MATCH | no |
| `g,h` | `g,h,bi,eg,gi,he` | 6 | 14 | 17 | 3456 | MATCH | yes |
| `g,i` | `g,i,bi,eg,gi` | 5 | 15 | 18 | 4536 | MATCH | no |
| `h,i` | `h,i,bi,gi,he` | 5 | 15 | 22 | 10080 | MATCH | no |

## Exact reuse and checks

The 36-object baseline Hom oracle is computed once. For each arrow ideal,
the quotient indecomposables are exactly the baseline modules annihilated
by all selected arrow matrices. Fac/Sub Horn rules are restricted to that
full annihilator subcategory. The opposite baseline is separately computed
and matched by dimension vector under duality. Three representative
quotients are also recomputed from scratch in QPA and agree coefficientwise
with the induced profiles: `{'c': 'coefficientwise match', 'b,h': 'coefficientwise match', 'c,g': 'coefficientwise match'}`.

All 36 baseline modules are absolutely indecomposable with distinct
dimension vectors. The cluster-tilted E6 count exhausts them after scalar
extension to `overline{GF(2)}`. Arrow-action matrices and Hom ranks commute
with scalar extension, so every displayed profile transports exactly.

Scope stops at one arrow or one unordered arrow pair on this fixed core.
No mixed arrow-socle ideal and no second mutation core is included.
