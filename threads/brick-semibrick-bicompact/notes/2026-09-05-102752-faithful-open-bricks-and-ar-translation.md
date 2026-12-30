# Faithful open bricks and the failure of ordinary brick preservation

Date: 2026-09-05T10:27:52+09:00
Agent: codex
Status: proved/agent; separately specified QPA checks are verified-computationally

## A controlled passage to projective dimension one

All modules in this note are finite-dimensional **right** modules over a
finite-dimensional algebra `A` over an arbitrary field `k`. Put `J=rad A`
and choose `ell` with `J^ell=0`. Write `D=Hom_k(-,k)` and `tau` for
Auslander--Reiten translation. Stable Hom means Hom modulo maps through
projectives; costable Hom means Hom modulo maps through injectives.

If `B` is a faithful noninjective brick, then

```text
Hom_A(DA,B)=0,
X=tau^(-1)B is indecomposable nonprojective with pd X=1,
End_A(X)/rad End_A(X) = stable End_A(X) is isomorphic to End_A(B),
(rad End_A(X))^ell=0.
```

The last assertion bounds the nilpotence length, not the vector-space
dimension of the endomorphism radical.

For the first assertion, faithfulness gives an epimorphism `B^r -> DA`:
the faithful left module `DB` cogenerates the left regular module, and
duality gives the epimorphism. If `h:DA -> B` were nonzero, its composite
with this epimorphism would have a nonzero component `B -> DA -> B`.
That component is invertible because `B` is a brick. Thus `B` would be a
direct summand of `DA`, contradicting noninjectivity.

The standard criterion `pd Y <= 1` if and only if
`Hom_A(DA,tau Y)=0` now applies to `X`. Since `X` is nonprojective,
its projective dimension is exactly one. Translation induces the
equivalence from the stable to the costable module category. The
costable endomorphism ring of `B` equals its ordinary endomorphism ring:
every map from an injective to `B` is zero by the first assertion.

Here is a direct proof of the nilpotence bound, valid more generally for
any indecomposable nonprojective `X` whose stable endomorphism ring is a
division ring. Put `E=End_A(X)`, and let `P(X,X)` be its ideal of maps
through projectives. The ring `E` is local, and its division quotient
`E/P(X,X)` implies `P(X,X)=rad E`. Every map from `X` to an
indecomposable projective `P` has image in `PJ`. Otherwise its image
surjects onto the simple top of `P`; Nakayama's lemma makes the map
surjective, and projectivity splits it, contradicting the assumptions
on `X`. Decomposing arbitrary projectives shows that every map in
`rad E` sends `X` into `XJ`. By `A`-linearity it sends `XJ^i` into
`XJ^(i+1)`. A product of `ell` such maps is zero.

One can also identify the submodule moved by these maps. Let

```text
I_X = sum of im(f), over all f in Hom_A(X,A).
```

This is a two-sided ideal: each image is a right ideal and left
multiplication in `A` is an endomorphism of the right regular module.
The preceding argument gives `I_X subset J`. Factoring through finite
sums of `A`, and using that maps `A -> X` are `a |-> xa`, gives

```text
(rad E)X = X I_X.
```

For faithful noninjective bricks `B,C` and their inverse translates
`X,Y`, the same equivalence identifies stable `Hom_A(X,Y)` with
ordinary `Hom_A(B,C)`. It does not identify ordinary `Hom_A(X,Y)`
with that space.

### Relation to the literature

Mousavand--Paquette, *On the bricks (Schur representations) of finite
dimensional algebras*, [arXiv:2508.11789v1](https://arxiv.org/abs/2508.11789v1),
local source
`references/items/arxiv/2508.11789v1/source/SurveyBricks_arXiv_1_.tex`,
lines 1087--1095, proves the analogous vanishing for all but possibly
one weakly faithful brick and explicitly states the projective-dimension
criterion, citing Assem--Simson--Skowronski, Chapter IV, Lemma 2.7.
Lines 1097--1100 warn that inverse translation need not preserve general
position. Lines 1103--1106 recall the stable/costable equivalence.
The argument here uses actual faithfulness and proves directly that its
only possible exceptional bricks are injective. No claim about merely
weakly faithful bricks is needed here.

## An explicit faithful open brick with a nonbrick inverse translate

Let `R=k[a]/(a^4)` and

```text
A = k(1 --b--> 2, with a loop a at 2)/(a^4).
```

A module whose arrow `b` is injective can be specified by an inclusion
of a `k`-subspace `V` in an `R`-module `W`. Morphisms are `R`-linear
maps on `W` carrying `V` into the target subspace.

Define

```text
B: W=R direct-sum kf, af=0,  V=span_k{1,a+f}.
```

It has dimension vector `(2,5)` and is faithful: the regular `R`
summand detects all loop paths, and the image of the source vector `1`
detects the four independent paths `b,ba,ba^2,ba^3`. The remaining
source idempotent acts nontrivially at vertex 1.

To check the brick property, an `R`-endomorphism of `W` has the form

```text
F(1)=p(a)+v f,     F(f)=u a^3+w f.
```

Preserving `V` first gives `p_2=p_3=0` and `v=p_1`. Applying `F` to
`a+f` then gives `p_1=u=0` and `w=p_0`. Thus `End_A(B)=k`.

Over an algebraically closed field the reduced representation variety
of dimension `(2,5)` is the product of `Mat_(2,5)` with the variety of
matrices `Z` of size five satisfying `Z^4=0`. The latter is irreducible
with dense Jordan type `(4,1)`: this partition dominates every partition
of five with parts at most four. Its dimension is `25-7=18`, since
`dim End_R(R direct-sum k)=7`. The product therefore has dimension
`10+18=28`. The orbit of `B` has dimension `4+25-1=28`, so it is open
and dense. In particular `B` is geometrically open over every base field.

Nevertheless `Ext^1_A(B,B)` is nonzero over every field. Keep `b`
fixed and change the loop on the summand `kf` to multiplication by
`epsilon` over `k[epsilon]/(epsilon^2)`. Its fourth power remains zero.
The infinitesimal change in the loop has trace one. A trivial
first-order deformation changes the loop by a commutator, of trace
zero. Thus this deformation gives a nonsplit self-extension. Openness
in the reduced variety has not removed the nonreduced infinitesimal
direction.

Now define

```text
X: W=Ru direct-sum Rv, V=span_k{u,av,au+a^3v}.
```

This has dimension vector `(3,8)`. Write an `R`-endomorphism as
`F(u)=pu+qv`, `F(v)=ru+sv`. Preservation of the three displayed
vectors gives exactly

```text
F(u)=alpha u,
F(v)=r_3 a^3u+(alpha+s_3 a^3)v.
```

Consequently

```text
End_A(X) is isomorphic to k[e_1,e_2]/(e_1,e_2)^2.
```

It is local, so `X` is indecomposable, but it is not a brick. Its two
radical basis maps factor through `P_2=(0,R)`: the map `X -> P_2`
sends `u` to zero and `v` to `a^3`, and maps `P_2 -> X` send `1`
to `u` or to `v`.

## Verification that tau X=B

Put `P_i=e_i A`. A minimal projective presentation of `X` is

```text
0 -> P_2^2 -> P_1^3 direct-sum P_2 -> X -> 0.
```

At vertex 2 the surjection is the `R`-linear map

```text
(r_1,r_2,r_3,r_4) |-> (r_1+a r_3)u+(a r_2+a^3r_3+r_4)v.
```

Its kernel is free with basis

```text
z_1=(-a,0,1,-a^3),   z_2=(0,1,0,-a).
```

The source-vertex map is an isomorphism. The presentation is minimal:
the first three entries of each kernel vector lie in the radical of
the corresponding `P_1` (their vertex-2 coordinates represent paths
beginning with `b`), and the last entries lie in the radical of `P_2`.
This also proves `pd X=1`.

Let `lambda:R -> k` extract the coefficient of `a^3`. The Frobenius
pairing `(x,y) |-> lambda(xy)` identifies `DR` with `R`. Applying
the Nakayama functor `nu` to the injection in the presentation computes
`tau X` as the kernel of `nu(P_2^2) -> nu(P_1^3 direct-sum P_2)`.
Here `I_1=(k,0)` and `I_2=(R,R)` with arrow the identity, under this
pairing. Its vertex-2 space is

```text
W'={(x,y) in R^2 : a^3x+ay=0}=RU direct-sum kF,
U=(1,-a^2), F=(0,a^3).
```

The three vertex-1 conditions contributed by `I_1^3` are

```text
lambda(ax)=0,   lambda(y)=0,   lambda(x)=0.
```

They give `x=x_0+x_1a` and
`y=-a^2x+x_1a^3`. Thus the vertex-1 subspace is
`span_k{U,aU+F}`. This identifies the kernel with `B`, proving
`tau X=B` and `tau^(-1)B=X` over every field.

## Killing the endomorphism radical does not restore a brick

In this example `(rad End_A(X))X` is the submodule at vertex 2
spanned by `a^3u,a^3v`. Write `R_3=k[a]/(a^3)`. The quotient is

```text
(span{u,au} subset R_3u) direct-sum (span{av} subset R_3v).
```

Both summands are nonzero. Thus even this quotient of an indecomposable
module with division stable endomorphism ring need not be a brick, or
even indecomposable. Endomorphisms of the quotient need not lift to `X`.

## Computational check and scope

The explicit matrices, regeneration command, engine versions, and expected
invariants are preserved in
[`faithful-open-brick-translate.md`](../../../results/brick-semibrick-bicompact/faithful-open-brick-translate.md).
The QPA Rust port through its Python binding checks the single pair
`B,X` over `Q` and `F_2`. It finds `dim Ext^1(B,B)=1`,
`dim Ext^1(X,X)=2`, `dim End(X)=3`, and a two-dimensional
square-zero endomorphism radical consisting of projective-factor maps;
both translation identifications hold. The computation is not used to
infer openness or field independence; those have the preceding proofs.

## Canonical implications

The faithful tail in the algebraically closed minimal-counterexample
reduction (Claim 7) gives infinitely many pairwise nonisomorphic inverse
translates of projective dimension one and division stable endomorphism
rings. Their endomorphism radicals have uniformly bounded nilpotence
length. Claim 7 allows only finitely many ordinary bricks of projective
dimension at most one, so almost all these translates would be nonbricks.

The following shortcuts are refuted, including under actual faithfulness
of the original brick: open orbit implies rigidity; inverse translation
preserves ordinary bricks; quotient by the images of radical
endomorphisms restores an ordinary brick.

The remaining step is a mechanism extracting actual Hom-orthogonal bricks
or a non-open brick from these translates. Uniform radical nilpotence
alone gives neither a dimension bound on the endomorphism algebra nor
lifts of quotient endomorphisms. The example already belongs to a class
known to satisfy Enomoto; it is an obstruction to proof shortcuts, not a
counterexample to either campaign conjecture.
