# Boundary annihilators preserve the numerical obstruction

Date: 2026-09-05T09:48:13+09:00
Agent: codex
Status: proved/agent

## Exact reduction

Let `A` be finite-dimensional over any field and let
`(T,F)=(T_A(M),F_A(N))` be a bicompact torsion pair. If an ideal `I`
annihilates both `M` and `N`, then `I subset rad A`, and restriction to
`B=A/I` gives the bicompact pair

```text
(T_B(M),F_B(N)).
```

Under the natural identification `K_0(mod B)=K_0(mod A)`, its two
numerical cones are exactly `cone T` and `cone F`. Consequently the
restricted pair is functorially finite if and only if the original pair
is functorially finite.

The restriction statement is Claim 83, proved in
[`2026-09-05-092619-rigid-semibrick-candidate-and-quotient-obstruction.md`](2026-09-05-092619-rigid-semibrick-candidate-and-quotient-obstruction.md).
The reflection and cone assertions require the annihilator hypothesis;
they are not asserted for arbitrary ideals.

## Proof

Every simple module `S` lies in `T` or in `F`, since its torsion radical
is either zero or all of `S`. In the first case `Hom(M,S)!=0`: otherwise
`T_A(M)` would be contained in `^perp S`, which does not contain `S`.
Thus `S` is a quotient of `M`. In the second case, dually,
`Hom(S,N)!=0`, so `S` embeds in `N`. Therefore `I` annihilates every
simple module and lies in `rad A`. In particular the quotient preserves
the complete list of simple modules and identifies the Grothendieck
groups as stated.

Every object of `T_A(M)` has a finite filtration by factor modules of
`M`. Every such factor is a `B`-module belonging to `T_B(M)`. Hence

```text
cone T_A(M) subset cone T_B(M).
```

The reverse inclusion follows from inflation and the restriction
description. The dual argument, using filtrations by submodules of `N`,
gives equality of the torsion-free cones.

Asai proves over arbitrary fields that a bicompact torsion pair is
functorially finite exactly when its two cones meet only at zero. Apply
this criterion on both sides of the cone equalities. This proves the
equivalence.

Equivalently, suppose `0!=X in T` and `0!=Y in F` have the same
Grothendieck class. Replace `X` by the direct sum of the factor modules
of `M` in a chosen filtration, and replace `Y` by the direct sum of
the submodules of `N` in a chosen filtration. These are nonzero
`B`-modules in the restricted halves, with the same original classes.
Thus the numerical overlap itself is already witnessed in the quotient,
even when the original witnesses are not annihilated by `I`.

## Consequence for a minimum counterexample

In a counterexample of minimum algebra dimension, over a fixed field,

```text
ann_A(M) intersect ann_A(N)=0
```

for every choice of finite generators `T=T_A(M)`, `F=F_A(N)`.
Otherwise the reduction gives a counterexample over a smaller algebra.
In particular the direct sum of the lower and upper canonical brick
labels is faithful.

This is independent of Claim 83's earlier requirement that every
equal-class overlap pair be jointly faithful. The finite generators need
not themselves have the same class. Neither necessary condition proves
functorial finiteness.

## A removable part of the two-sided socle

Suppose `A` is basic, write `J=rad A`, and partition its primitive
idempotents according to the halves containing the corresponding simple
modules. Let `e_T` and `e_F` be the two sums. Put

```text
Z_0={a in A : Ja=0=aJ},
I=e_T Z_0 e_F.
```

This is a two-sided ideal. Indeed multiplication on `Z_0` factors through
`A/J`, and in a basic algebra the distinct primitive diagonal blocks of
`A/J` are division rings; thus both indicated block supports are
preserved. It lies in `J` since the two sets of blocks are disjoint.

The ideal annihilates every object of `T` and every object of `F`.
For `X in T`, all simple factors of `top X` lie in `T`, because they
are quotients of `X`. Therefore `e_F X subset JX`, and `aJ=0` gives
`IX=0`. For `Y in F`, every simple submodule lies in `F`.
Since `Ja=0`, the image `IY` is contained in `e_T soc Y=0`.

In particular this ideal annihilates `M,N`, so it can be removed by the
exact reduction above. A minimum-dimensional basic counterexample must
satisfy

```text
e_T {a : Ja=0=aJ} e_F = 0.
```

In path language for a split basic algebra, this removes two-sided-socle
elements acting from an `F` vertex to a `T` vertex. It does not remove
arbitrary arrows in that direction: the equations `Ja=aJ=0` are used
in both annihilation arguments. The complementary socle blocks, and
faithful finite boundaries, remain possible.

## Source locator and canonical implications

Sota Asai, *Bicompact torsion classes and conjectures on brick infinite
algebras*, arXiv:2604.04505v1,
`references/items/arxiv/2604.04505v1/source/bicompact_tors1_arXiv1.tex`,
lines 953--1059: bicompactness plus numerical disjointness is equivalent
to functorial finiteness; numerical disjointness is equivalent to
zero intersection of the two cones. The algebraically closed field
assumption begins only after this argument. The filtrations are also
used explicitly in the compact-polyhedral lemma, lines 980--991.

- Strengthen Claim 83 by reflection of functorial finiteness for common
  annihilators of the two finite generators and by the resulting
  faithfulness requirement on a minimal boundary.
- The two-sided-socle reduction is a concrete application of that same
  claim. It supplies no contradiction for a faithful boundary after all
  such removable ideals have vanished.
- Neither campaign conjecture is resolved by this reduction.
