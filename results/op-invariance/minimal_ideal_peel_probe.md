# Minimal-ideal peeling probe

Date: `2026-07-11T18:00:20+09:00`

Command: `bash tools/uv-run python experiments/op-invariance/minimal_ideal_peel_probe.py`

Conventions: right modules over `GF(2)`; relation words are written in
left-to-right path order.  Fac uses all Hom-image spans (quotients of finite
direct sums), and Sub uses the independent joint-kernel criterion.

This is a targeted finite probe, not a census.  In the lollipop the displayed
minimal ideals are `k*x^2` and `k*a`; in the crossing they are `k*(a c)` and
`k*(b d)`; in the bowtie they are `k*(a1 a3)` and `k*(a2 a4)`.  Each is a
one-dimensional square-zero two-sided socle ideal.

Every computed quotient satisfies `Q(q)=S(q)`.

| case | indecomposables | closed sets | common Q/S profile |
|---|---:|---:|---|
| `lollipop` | 7 | 20 | `[1, 2, 3, 4, 4, 3, 2, 1]` |
| `lollipop_kill_x2` | 5 | 12 | `[1, 2, 3, 3, 2, 1]` |
| `lollipop_kill_a` | 4 | 8 | `[1, 2, 2, 2, 1]` |
| `lollipop_kill_x2_a` | 3 | 6 | `[1, 2, 2, 1]` |
| `crossing` | 13 | 504 | `[1, 5, 14, 30, 51, 71, 83, 82, 69, 49, 29, 14, 5, 1]` |
| `crossing_kill_ac` | 12 | 384 | `[1, 5, 14, 29, 47, 62, 68, 62, 47, 29, 14, 5, 1]` |
| `crossing_kill_bd` | 12 | 384 | `[1, 5, 14, 29, 47, 62, 68, 62, 47, 29, 14, 5, 1]` |
| `crossing_kill_ac_bd` | 11 | 288 | `[1, 5, 14, 28, 43, 53, 53, 43, 28, 14, 5, 1]` |
| `bowtie` | 11 | 126 | `[1, 3, 7, 13, 18, 22, 21, 18, 12, 7, 3, 1]` |
| `bowtie_kill_a1a3` | 10 | 96 | `[1, 3, 7, 12, 16, 18, 16, 12, 7, 3, 1]` |
| `bowtie_kill_a2a4` | 10 | 96 | `[1, 3, 7, 12, 16, 18, 16, 12, 7, 3, 1]` |
| `bowtie_kill_a1a3_a2a4` | 9 | 72 | `[1, 3, 7, 11, 14, 14, 11, 7, 3, 1]` |

The faithful annihilator cell is recovered exactly as
`R(A)-R(A/I_1)-R(A/I_2)+R(A/(I_1+I_2))`:

- `lollipop`: faithful profile `[0, 0, 0, 0, 1, 2, 2, 1]`; factorization `q^4 (q+1) (q^2+q+1)`; total `6`.  Peeling the first displayed minimal ideal changes the total by the nonintegral ratio `5/3`.
- `crossing`: faithful profile `[0, 0, 0, 0, 0, 0, 0, 1, 3, 5, 6, 5, 3, 1]`; factorization `q^7 (q+1)^2 (q^2+1) (q^2+q+1)`; total `24`.  Peeling the first displayed minimal ideal changes the total by the nonintegral ratio `21/16`.
- `bowtie`: faithful profile `[0, 0, 0, 0, 0, 0, 0, 1, 1, 2, 1, 1]`; factorization `q^7 (q^2+1) (q^2+q+1)`; total `6`.  Peeling the first displayed minimal ideal changes the total by the nonintegral ratio `21/16`.

Interpretation: quotient-minimal induction localizes any possible OP discrepancy
to the faithful intersection of all minimal-ideal boundaries, but it cannot peel
a minimal ideal by a universal integral polynomial factor.  Indeed, if
`R_A(q)=f(q)R_{A/I}(q)` with `f in Z[q]`, evaluation at `q=1` would make the
displayed total ratio an integer.  The ratios above rule this out already in
these tiny OP-positive examples.  The inclusion-exclusion formula remains exact;
using quotient OP on its nonempty terms merely returns the faithful reformulation
and is therefore not an induction proof by itself.
