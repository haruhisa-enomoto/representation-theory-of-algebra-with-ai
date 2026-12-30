# Recollement superadditivity for Dynkin path algebras and string algebras

Date: 2026-09-04T13:45:00+09:00
Agent: Claude (Fable 5.1)
Mode: theory-development program
Parent: [`2026-09-04-121500-recollement-superadditivity.md`](2026-09-04-121500-recollement-superadditivity.md)

## Summary

Two proved special cases of Conjecture RS
(`chi(mod A) >= chi(mod eAe) + chi(mod A/AeA)`):

1. `A = kQ`, `Q` a Dynkin quiver over an algebraically closed field, `e`
   any set of vertices.  Proof: `chi(mod kQ) = h - 1` is the height of the
   highest root, and the highest root dominates every positive root.
2. `A` a representation-finite string algebra, `e` any idempotent.  Proof:
   `eAe` is again a string algebra, so all three surpluses vanish.

Both are `proved/agent`.  Together with the primitive case (Claim 21) they
are the current proved territory of Claim 114.

## 1. Dynkin path algebras

Let `Q` be a Dynkin quiver with `n` vertices, `A = kQ`, `e` a nonempty
proper set of vertices, `e'` its complement.  Let `theta` be the highest
root of the root system of `Q`, so `h - 1 = ht(theta) = sum_i theta_i`
(BHK Proposition-Definition 4.3, item `h_3`, together with Gabriel's
theorem: the indecomposable of largest dimension has dimension vector
`theta`).

**Facts.**

- `A/AeA = kQ_{e'}` is the path algebra of the full subquiver on `e'`,
  whose components `D` are Dynkin quivers.
- `eAe` is hereditary (a standard fact for hereditary `A`) and
  representation-finite, so by Gabriel's theorem it is a product of path
  algebras of Dynkin quivers `C` (its quiver has the `e`-vertices, and an
  arrow for each path between `e`-vertices with no interior `e`-vertex;
  distinct such paths in a tree have distinct endpoints).
- BHK Theorem 4.4 and additivity over products:
  `chi(mod A/AeA) = sum_D ht(theta_D)` and `chi(mod eAe) = sum_C ht(theta_C)`.
- Dominance: `theta - beta` is a nonnegative integer combination of simple
  roots for every positive root `beta` of `Q` (the highest root is the
  maximum of the positive roots in the dominance order).

**Theorem 1.**  `ht(theta) >= sum_C ht(theta_C) + sum_D ht(theta_D)`, i.e.
`def(kQ, e) >= 0`.

*Proof.*  Split `ht(theta) = sum_{i in e} theta_i + sum_{i in e'} theta_i`.

*Complement side.*  For a component `D` of `Q_{e'}`, the highest root
`theta_D` of the root subsystem spanned by the simple roots in `D` is a
positive root of `Q` supported on `D`.  Dominance gives
`theta|_D >= theta_D` componentwise; the components `D` have disjoint
supports, so `sum_{i in e'} theta_i >= sum_D ht(theta_D)`.

*Subalgebra side.*  Let `C` be a component of the quiver of `eAe` and
`M_C` the indecomposable `kC`-module of largest dimension, regarded as an
`eAe`-module; `dim M_C = theta_C` as a vector on the vertices of `C`
(zero elsewhere in `e`).  Put `N = Ae (x)_{eAe} M_C`.  Then
`e N = eAe (x)_{eAe} M_C = M_C` is indecomposable, so exactly one
indecomposable summand `N_0` of `N` has `e N_0 != 0`, and `e N_0 = M_C`.
By Gabriel's theorem `beta := dim N_0` is a positive root of `Q`, and its
restriction to `e` is `dim(e N_0) = theta_C`, because `(dim X)_i = dim e_i X`
and `e N_0 = bigoplus_{i in e} e_i N_0`.  Dominance gives
`theta|_e >= beta|_e = theta_C`, supported on `C`.  Summing over the
components `C` (disjoint supports inside `e`) yields
`sum_{i in e} theta_i >= sum_C ht(theta_C)`.

Adding the two sides proves the theorem.  ∎

**Remarks.**

- The same argument gives the explicit deletion loss for a single vertex
  `x` of a Dynkin quiver: `Delta_x(kQ) = ht(theta) - 1 - sum_D ht(theta_D)`,
  with `D` the components of `Q - x`.  For example, `Delta_x(kA_n) = 0`
  for every `x` (the deletion theorem's equality clause: `A_n` is thin), and
  `Delta_c(kD_4) = 5 - 1 - 3 = 1` at the branch vertex.
- The proof uses only: `chi(mod kQ) = ht(theta)`, Gabriel's theorem, and
  dominance of the highest root.  It does not use almost split sequences.
- Over an arbitrary field the same proof works for Dynkin species once
  `chi(mod Lambda) = (h-1) chi(Lambda)` is combined with a valued version
  of `ht(theta)`; not carried out.

## 2. String algebras

**Lemma 2.**  Let `A = kQ/I` be a string algebra (monomial special
biserial) and `e` a set of vertices.  Then `eAe` is a string algebra.

*Proof.*  Say a path is nonzero if it avoids every relation.  A basis of
`eAe` is the set of nonzero paths with both endpoints in `e`.  Every such
path factors uniquely as a concatenation of *e-arrows*: nonzero paths
between `e`-vertices with no interior `e`-vertex (split at the interior
`e`-vertices).  Hence `eAe = kQ_e/I_e`, where `Q_e` has the `e`-vertices and
the e-arrows, and `I_e` is spanned by the concatenations of e-arrows whose
product is zero in `A`: distinct concatenations give distinct paths of `Q`
(a path of `Q` determines the sequence of `e`-vertices it visits), so no
linear combination of distinct nonzero concatenations vanishes.  Thus `I_e`
is monomial and admissible (each e-arrow is a nonzero path; `Q_e` has no
oriented cycle of nonzero... more precisely `A` finite-dimensional makes
`I_e` cofinite, and single e-arrows are not in `I_e`).

Special biserial conditions for `Q_e`.  Fix `u in e`.  In a string algebra
the nonzero paths starting at `u` form at most two chains
`a, ba, cba, ...` (at most two arrows leave `u`, and each arrow `a` has at
most one arrow `b` with `ba != 0`).  Along one chain the e-arrows starting at
`u` are the initial segments ending at an `e`-vertex, and only the shortest
one is an e-arrow (longer ones pass through that `e`-vertex).  So at most
two e-arrows start at `u`; dually at most two end at `u`.  Given an e-arrow
`p: u -> v`, an e-arrow `q: v -> w` with `qp != 0` in `A` is an initial
segment of the unique chain continuing `p` (the last arrow of `p` has at
most one continuation), hence unique; dually on the left.  ∎

**Corollary 3.**  For a representation-finite string algebra `A` and any
idempotent `e`, `sigma(A) = sigma(eAe) = sigma(A/AeA) = 0`, so Conjecture
RS and Conjecture LM hold with equality.

*Proof.*  `A/AeA` is a quotient of a string algebra by vertices, hence a
string algebra; `eAe` is a string algebra by Lemma 2; both are
representation-finite; BHK Theorem 3.5 gives `sigma = 0` for all three.
For LM, all deletion losses vanish.  ∎

The special biserial case with commutativity relations is not covered by
Lemma 2 as stated; the census contains such algebras (incidence algebras of
the two-element Boolean lattice and its subposets) and shows no violation.

## Consequences for Claim 114

- Proved territory of (RS): primitive `e` (any `A`); Dynkin path algebras
  (any `e`); string algebras (any `e`).
- The first genuinely open cases are non-hereditary algebras with
  `sigma > 0` and `|e| >= 2`, e.g. monomial quotients of `kD_4` with a
  three-mesh, where the census shows defects `0, 1, 2`.
