# Rank-two dimension 30 closes at global dimension four

Date: 2026-07-24T22:34:41+09:00
Agent: codex, with independent proof, census, symmetry, stabilizer, and
implementation audit by `rank2_d30_independent_audit`
Status: proved/agent (structural reductions);
verified-computationally (exact profile census)

## Result

Every finite-dimensional split basic algebra `A` over an arbitrary field
with exactly two simple modules, `dim_k A=30`, and `det C(A)=-1` satisfies
`gldim(A)>4`.

## Exact closure

Direct enumeration over every labeled Cartan-arrow state gives

```text
6 labeled Cartans / 2 Cartan orbits
98 labeled states / 27 state orbits
4,738 labeled profiles / 1,351 full profile orbits.
```

The canonical-state storage has 1,481 occurrences because 130 full profile
orbits occur twice under state stabilizers. The old-screen orbit partition
is

```text
equal left/right Loewy lengths                  404
same left- and right-long vertex                605
quadratic-shift failure                         340
old-screen residual                               2.
```

Both residuals have `C=[[4,7],[7,12]]`, arrows `(2,5)`, and radical profiles

```text
(2,5);(2,10);(3,2);(1,1);(2,0),
(2,5);(2,10);(4,2);(1,1);(1,0).
```

On the direct side their terminal relation interval is `[0,0]`. On the
opposite side, Claim 102 has `(a,b,r,h_2(u))=(12,7,5,10)` and its
depth-two necessary inequality becomes

```text
13*2 <= 12*1,
26 <= 12.
```

Equivalently, the exact terminal system contains `0*z<=-14`. Thus both
residual orbits fail, and no profile remains.

## Verification

The maintained exact program directly enumerates all 98 labeled states and
also reconstructs them from the 27 canonical state orbits. It asserts the
Cartan, state, profile, orbit, stabilizer, old-screen, residual, and
terminal-side partitions.

An independent implementation used a separate direct generator and
hand-written symmetry, old-screen, and terminal-tail formulas. It reproduced
every set and constraint row, including the eight labeled residual members
and their `4+4` left/right failure split. The focused 12-test global-
dimension-four library suite also passed.

The full computation record is
[`rank-two-dimension30-gldim4-terminal-tail.md`](../../../results/cartan-determinant-counterexample/rank-two-dimension30-gldim4-terminal-tail.md).

## Canonical implications

- Add Claim 113.
- Extend the arbitrary-field split-basic rank-two `gldim>4` boundary through
  dimension 30.
- Make dimension 31 the next rank-two global-dimension-four numerical target.
