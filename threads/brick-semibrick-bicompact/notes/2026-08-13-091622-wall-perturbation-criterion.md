# The wall perturbation criterion: strict separation is only needed on the wall

Date: 2026-08-13T09:16:22+09:00
Agent: claude (Fable 5)

## Setting

Continuation of the claim 75 note
(`2026-08-13-090837-weak-separation-finite-stable-walls.md`), whose
notation we keep: `(T, F) = (T(M), F(N))` a bicompact torsion pair,
`theta` a weak separator, `W = W_theta` the wall category,
`M_W = M/t_{T_theta}(M)` and `N_W` the maximal `W`-submodule of `N`.

Two facts from Asai (arXiv:2604.04505v1) are used:

- (A1) For a module `X`, the set `{eta : X in T_eta}` is open, because it
  is cut out by finitely many strict conditions `eta([X']) > 0`, one for
  each of the finitely many classes of nonzero factor modules of `X`
  (his Lemma at source lines 762--775).  Dually `{eta : Y in F_eta}` is
  open.
- (A2) TF-equivalence classes with nonempty interior are exactly the
  cones `C^o(T)` of 2-term silting complexes; torsion classes of the
  form `T_eta = barT_eta` with `eta` in such a cone are functorially
  finite (his Propositions at lines 662--704 and 740--750, citing
  arXiv A-wc Theorem 3.17).

We also record for orientation: Asai's numerical-disjointness theorem
(lines 940--1065) combined with his polyhedrality lemma
(`cone T = cone{[Q] : Q a factor of M}` for `T = T(M)`, lines 975--990)
already yields the two-sided criterion "`T(M)` bicompact is functorially
finite iff `cone{[Q] : Q factor of M}` meets `cone{[R] : R submodule of
N]}` only at `0`"; the observation below strengthens exactly this: the
strict separation is only needed for the wall parts `M_W`, `N_W`, at the
price of assuming a weak separator `theta`.

## Theorem (wall perturbation criterion)

Let `(T, F) = (T(M), F(N))` be bicompact and let `theta` be a weak
separator (`theta >= 0` on classes of `T`, `<= 0` on classes of `F`).
Consider the two finite sets of classes

```text
Q_W := {[Q] : Q a nonzero factor module of M_W},
S_W := {[R] : R a nonzero submodule of N_W}
```

(all lying on the hyperplane `theta = 0`).  If

```text
cone(Q_W) intersect cone(S_W) = {0},
```

then `T` is functorially finite.

Consequently, a bicompact non-functorially-finite pair satisfies, for
every weak separator `theta`: there are nonzero factors `Q_i` of `M_W`,
nonzero submodules `R_j` of `N_W`, and positive integers `a_i, b_j` with

```text
sum_i a_i [Q_i] = sum_j b_j [R_j] != 0,
```

so `X := (+)_i Q_i^{a_i} in T intersect W_theta` and
`Y := (+)_j R_j^{b_j} in F intersect W_theta` satisfy `[X] = [Y]`:
the numerical overlap of the pair is realized by `theta`-semistable
modules on every weakly separating wall.

## Proof

Assume the cones meet only at `0`.  Both are finitely generated cones
of nonzero lattice points in the positive orthant of `K_0(mod A)`, so
by Gordan's lemma there exists `psi in K_0(proj A)_R` with
`psi([Q]) > 0` for all `[Q] in Q_W` and `psi([R]) < 0` for all
`[R] in S_W`.  (Feasibility: infeasibility of the strict system is
equivalent to `0 in conv(Q_W union -S_W)`, i.e. to a relation
`sum a_i [Q_i] = sum b_j [R_j]` with nonnegative coefficients not all
zero; a relation using only one side is impossible since a nontrivial
nonnegative combination of nonzero vectors of the positive orthant is
nonzero.)

Set `eta := theta + epsilon psi` with `epsilon > 0` to be chosen.

*`M in T_eta`*: let `Q != 0` be a factor of `M`, so `Q in T` and
`theta(Q) >= 0`.  If `theta(Q) > 0`: since there are only finitely many
classes of factors of `M`, all such `Q` satisfy `eta(Q) > 0` once
`epsilon` is small.  If `theta(Q) = 0`: as shown in the claim 75 note,
`Q` lies in `W` and is a factor of `M_W`, so `eta(Q) = epsilon
psi(Q) > 0`.

*`N in F_eta`*: dually, a nonzero submodule `R <= N` has
`theta(R) <= 0`; the finitely many classes with `theta(R) < 0` survive
small `epsilon`, and a submodule with `theta(R) = 0` lies in `W` (it is
a submodule of `N in barF_theta` with `theta = 0`, hence semistable)
and therefore inside the maximal `W`-submodule `N_W`, giving
`eta(R) = epsilon psi(R) < 0`.

So for small `epsilon > 0` the set
`E := {eta : M in T_eta and N in F_eta}` is nonempty.  By (A1), `E` is
open.  For any `eta in E`: `T_eta` is a torsion class containing `M`,
so `T = T(M) subset T_eta`; and `F_eta` is a torsion-free class
containing `N`, so `F = F(N) subset F_eta`, whence
`barT_eta = ^perp F_eta subset ^perp F = T`.  With
`T_eta subset barT_eta` this collapses to `T = T_eta = barT_eta` for
every `eta in E`.  In particular all points of `E` are TF-equivalent,
so `E` lies in a single TF-equivalence class with nonempty interior.
By (A2) that class is `C^o(U)` for a 2-term silting complex `U`, and
`T = T_eta` is functorially finite.  QED.

## Remarks

- **Subsumption of the endpoint theorem.**  If `M_W = 0` then `M in
  T_theta`, so `T = T(M) subset T_theta subset T` and `T = T_theta`;
  `Q_W` is empty and the criterion applies vacuously: compact
  semistable endpoint classes with any cocompact complement are
  functorially finite.  Dually for `N_W = 0` and `barT_theta`.  Asai's
  Theorem at lines 706--860 (directions (b),(c) => (d) and their
  duals) is recovered.
- **Rank-2 blind spot.**  On a rank-2 algebra all wall classes on one
  ray are proportional, so `cone(Q_W)` and `cone(S_W)` intersect
  whenever both `M_W` and `N_W` are nonzero: the numerical criterion is
  automatically obstructed at interior walls, and the rank-2 interior
  case must be settled by the categorical structure of claim 75, not by
  wall numerics.
- **Higher-rank force.**  In rank `n >= 3` the wall hyperplane has
  dimension `n - 1 >= 2`, and the criterion is a genuine finite test:
  a counterexample needs its wall-restricted factor and submodule cones
  to overlap on every weakly separating wall simultaneously.

## Canonical implications

- Claim 76: the wall perturbation criterion above, with the forced
  semistable numerical overlap on every weakly separating wall of a
  bicompact non-functorially-finite pair.
- The claim 75 interior normal form is upgraded: besides the split
  finite-simple wall, the wall carries modules `X in T intersect W`,
  `Y in F intersect W` with `[X] = [Y] != 0`, `X` filtered by factors
  of `M_W`, `Y` cofiltered by submodules of `N_W`, and `Hom(X, Y) = 0`.
  Claim 11 minimalization now happens inside the wall.
