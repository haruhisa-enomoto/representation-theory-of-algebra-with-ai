Date: 2026-08-01T22:14:49+09:00
Agent: Codex
Type: proof refinement

# Level-two ideal formula and manifest opposite symmetry

## Scope

The universal Artin level-two theorem is proved in
`2026-08-01-203103-universal-artin-level-two-equality.md`.  This note records
its exact ideal-count form and, over an algebraically closed field, classifies
the contributing factors.  The resulting formula recovers
`binom(v,2)+m` while explaining the quotient--submodule and opposite
symmetries before any arrow count.

For an Artin algebra `B`, write

```text
K_Q(B)=ind Fac(DB),             K_S(B)=ind Sub(B),
d(B)=|K_Q(B)|=|K_S(B)|.
```

The equality is Ringel's torsionless--cotorsionless cardinality theorem.

## Universal ideal parametrization

For every Artin algebra `A`, let

```text
J_2(A)={I two-sided ideal of A : d(A/I)=2}.
```

Annihilator and inflation give bijections

```text
L_Q^2(A)  <->  J_2(A)  <->  L_S^2(A).                  (1)
```

On the Q side, the inverse sends `I` to the inflation of `K_Q(A/I)`; on
the S side it sends `I` to the inflation of `K_S(A/I)`.  Thus the
Q-to-S bijection preserves the annihilator exactly.

Indeed, a faithful closed two-element support contains the appropriate
minimal faithful core.  If `d(B)>2`, no such support exists, while if
`d(B)=2`, the core is the unique such support.  If `d(B)=1`, then `B` has
one simple module and its indecomposable projective is isomorphic to that
simple: both occur in the one-element torsionless core.  Hence `B` is
Morita equivalent to a division ring and has only one indecomposable
isomorphism class.  It again contributes no two-element support.

Consequently, as cardinalities for every Artin algebra and as finite counts
in the representation-finite case,

```text
|L_Q^2(A)|=|L_S^2(A)|=#{I two-sided ideal of A : d(A/I)=2}.   (2)
```

Formula (2) is intrinsically left--right symmetric: the very same ideal
condition parametrizes both sides, and Ringel's theorem supplies its
left--right invariance.

## Contributing factors over an algebraically closed field

Now suppose that `A` is finite-dimensional and representation-finite over an
algebraically closed field `k`.  If `B=A/I` has `d(B)=2`, let `v(B)` be its
number of simples.  Since the indecomposable projectives belong to `K_S(B)`,
one has `v(B)<=2`.

If `v(B)=2`, then the torsionless core consists exactly of the two
projectives.  Every right ideal is therefore projective, so `B` is
hereditary.  After Morita basicization, its two-vertex acyclic quiver has at
most one arrow: two arrows give the representation-infinite Kronecker
algebra.  Thus `B` is Morita equivalent to `k x k` or `kA_2`.

If `v(B)=1`, Morita basicization gives a one-vertex representation-finite
algebra.  Its Gabriel quiver has at most one loop.  With no loop it is `k`
and has core size one; with one loop it is `k[x]/(x^ell)`, whose
indecomposable modules of lengths `1,...,ell` all embed in the regular module,
so its torsionless-core size is `ell`.  The condition `d(B)=2` therefore
forces `ell=2`.  Thus `B` is Morita equivalent to
`k[epsilon]/(epsilon^2)`.

Conversely, each of these three algebras has faithful-core size two.  Hence

```text
J_2(A)
 = {I : A/I is Morita equivalent to
          k x k, kA_2, or k[epsilon]/(epsilon^2)}.       (3)
```

All three model algebras are Morita equivalent to their opposites.  Thus
(3), as well as the intrinsic formula (2), makes opposite symmetry visible
factor by factor.

## Recovery of the quiver formula

Assume that `A` is basic, and let `v` be the number of vertices and `m` the
number of arrows of its Gabriel quiver.  The factors in (3) split as follows.

- Factors Morita equivalent to `k x k` are indexed by unordered pairs of
  distinct simple modules.  They contribute `binom(v,2)`.
- A nonloop arrow gives the corresponding one-arrow factor `kA_2`.
- A loop gives the corresponding factor `k[epsilon]/(epsilon^2)`.

Representation-finiteness over an algebraically closed field excludes
parallel arrows, so these constructions and their converses identify the
nonsemisimple factors in (3) with the `m` Gabriel arrows.  Therefore (2)
specializes to

```text
|L_Q^2(A)|=|L_S^2(A)|=binom(v,2)+m.                    (4)
```

The logical order is important: the ideal/core formula (2) proves and
explains the left--right equality; the quiver count (4) is its split
algebraically closed evaluation.

## Relation to bottom level three

The direct degree-three factor formula is now transparent from the same
viewpoint.  Every core-size-two factor contributes once at level two.  At
level three, only `kA_2` among the three factors in (3) has a third
indecomposable, so it contributes its full support once more; factors with
core size three contribute their unique core.  This gives

```text
|L_*^3(A)|
 = #{I : d(A/I)=3}
   + #{I : A/I is Morita equivalent to kA_2},           *=Q,S.
```

## Canonical implications

- `op-invariance:29` admits the exact ideal-count formula (2), and in the
  algebraically closed representation-finite scope the factor-type formula
  (3).
- The familiar `binom(v,2)+m` formula is best presented as the evaluation of
  the intrinsically symmetric ideal formula, rather than as the reason for
  quotient--submodule equality.
- Together with the direct level-three formula, this supplies a unified
  factor-based presentation of the first two nontrivial bottom levels.
