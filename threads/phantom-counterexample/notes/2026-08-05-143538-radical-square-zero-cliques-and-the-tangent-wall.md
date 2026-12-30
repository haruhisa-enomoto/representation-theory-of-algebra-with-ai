# Radical-square-zero cliques, socle covering, and the tangent wall

Date: 2026-08-05T14:35:38+09:00
Agent: claude

Status: the socle-covering reduction and the N-letter/clique
computations are `proved/agent` and `verified-computationally` on the
listed strata; the tangent-wall statement is `proved/agent` at the
deformation-theoretic level and `observed` as the universal failure
shape; the reformulation of the hunt (Section 5) is analysis, not a
theorem.

## 1. Why radical square zero

Over `A = kQ/rad^2` the radical of every projective is semisimple, so
the syzygy of any non-projective module is a direct sum of simples.
All-degree self-orthogonality collapses to finite combinatorics:

- `Ext^d(M, N) = Ext^{d-1}(Omega M, N)` with `Omega M` semisimple, so
  vanishing for all `d >= 2` reduces to `Ext^e(S, N) = 0` for every
  simple `S` in the **reachable set** `R(M)` (the arrow-closure of the
  support of `Omega M`) and every `e >= 1`;
- `Ext^1(S_k, N) = 0` iff the multiplication map
  `N e_k -> (+)_{alpha: k -> l} (soc N)_l` is surjective
  (**socle covering**);
- if `R(M)` is all of the quiver, every target letter must be
  injective; a counterexample therefore needs a proper arrow-closed
  reachable set, i.e. the infinite-pd cycle must avoid part of the
  quiver.  On a two-vertex quiver whose only cycle passes through both
  vertices, Boundedness holds outright for infinite-pd letters.

## 2. The star quiver and its N-letters

Let `Q_k` be the star: loop `u` at vertex `1`, arrows `b_i: i -> 1`
(`i = 2..k+1`), `rad^2 = 0`, `n = k+1` simples.  The string letters

```text
N_i = (x --u--> y <--b_i-- z_i),   dim vector (2, 0,..,1,..,0),
```

satisfy `Omega N_i = S_1` (single kernel branch `(u, -b_i)`), have
infinite projective dimension (`S_1` is `Omega`-periodic), are
discrete (no parameter), and:

- socle covering holds at vertex 1 for `P_1` and every `N_j`
  (`im u = ker u` on the 2-dimensional vertex-1 part), so all
  `Ext^{>=2}` vanish against the family;
- the single branch `(u, -b_i)` is covered by `Hom(P_1, N_j)` via
  `phi(u) = alpha y_j`, so all `Ext^1(N_i, N_j)` vanish, including the
  diagonal.

**Closed stratum.**  For `k in {1, 2, 3}`: `U = P_1 + N_2 + ... +
N_{k+1}` is an exact `n`-clique of pairwise all-degree-orthogonal
indecomposables (all ordered profiles to depth 12 are zero), with all
non-projective members of infinite projective dimension.

## 3. The (n+1)-st letter is blocked by branch counting

The natural extra letter is `I_1`, the injective envelope of `S_1`
(top `u^* + b_2^* + ... + b_{k+1}^*`, socle `e_1^*`).  Ext into it
vanishes for free.  But `Omega I_1 = S_1^k` with branches
`(u, -b_i)`, and the only cover summand mapping nontrivially to `P_1`
is `P_1` itself, so the through-image in `Hom(S_1^k, P_1) = k^k` is the
diagonal:

```text
dim Ext^1(I_1, P_1) = k - 1.
```

Verified: `0, 1, 2` for `k = 1, 2, 3`.  At `k = 1` the letter
collapses instead: `I_1 = N_2` (machine-checked isomorphism), so the
clique gains nothing.  Every other indecomposable fails by direct
socle-covering violations (`Ext^1(S_i, P_1) != 0`,
`Ext^1(N_j, P_i) != 0`).  The bound `m = n` is tight and achieved in
every closed stratum.

## 4. The theta-family and the tangent wall

Doubling one leaf arrow (`b, b': 2 -> 1`) creates the family
`M(theta) = (b: z -> y, b': z -> theta y)`.  Closed stratum: all
ordered pairs `theta in {0..5}` to depth 12: cross profiles identically
zero, diagonal profile exactly `[1, 0, ..., 0]` -- the same signature
as the P44 drift letters over the funnel host, now over a
five-dimensional radical-square-zero algebra.

This identifies the wall: the diagonal class of `M(theta)` is the
Kodaira--Spencer tangent of the family.  **A non-isotrivial family of
pairwise-orthogonal modules always carries its tangent as a nonzero
self-extension; continuous families can never furnish the letters.**
Both architectures (quantum drift, radical-square-zero strings) realize
maximal cross-orthogonality through a one-parameter family and pay for
it with exactly this one class.

## 5. The sharpened hunt

Combining the walls:

- continuous families are out (tangent wall);
- tau-rigid discrete letters are out (`Hom(U, tau U) = 0` forces
  `m <= n` by Adachi--Iyama--Reiten);
- local self-injective corners are out (a totally rigid non-projective
  module would refute the Auslander--Reiten conjecture).

So a Boundedness counterexample must consist of `n + 1` **discrete**
pairwise all-degree-orthogonal letters over a **non-self-injective**
algebra, at least one letter having `Hom(U_i, tau U_j) != 0` with every
such map factoring through an injective, in every degree
simultaneously.  In the radical-square-zero model this becomes a pure
counting question: the number of independent socle-branches of the
letters' syzygies must not exceed the covering capacity of their
supports -- the star strata realize equality, and every enlargement
tried (extra injective letter, extra arrows) breaks it by exactly the
branch count.  Whether some quiver makes the count go strictly the
other way is now the sharpest open form of the hunt on this front.

## 6. Verification

- Program:
  [`verify_radical_square_zero_cliques.py`](../../../experiments/phantom-counterexample/verify_radical_square_zero_cliques.py)
- Manifest:
  [`radical-square-zero-cliques.json`](../../../results/phantom-counterexample/radical-square-zero-cliques.json)
- Engine: `qpa-rust 0.1.0` Python binding, right modules,
  traversal-order products, `GF(1009)`.  Full run under one second.

## Canonical implications

- Radical-square-zero algebras are a fully combinatorial testing ground
  for Boundedness: all-degree conditions are finite socle-covering
  checks.  The star strata give the first exact `n`-cliques with
  infinite-pd members in the campaign.
- The tangent wall unifies the P44 drift wall and the theta-family
  wall: it is deformation theory, not corner arithmetic.  Any future
  design must use discrete letters.
- Next moves: (i) the branch-counting inequality over
  radical-square-zero algebras -- either prove it as a theorem (closing
  this stratum class) or find a quiver where covering capacity exceeds
  branch count (a counterexample); (ii) the same counting question over
  radical-cube-zero hosts where syzygies are 2-step; (iii) rotation
  options unchanged (P43 conservation proof, P38/P39, GARC/AC,
  Yamagata).
