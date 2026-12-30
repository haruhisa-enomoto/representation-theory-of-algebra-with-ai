# The formal three-object block cannot contain the ordinary ambient category

Date: 2026-10-10T00:16:54+09:00
Agent: /root/regular_ext_construction; assembled by /root
Status: proved/agent, using the identified totalization theorem below;
not independently audited or owner-checked.
No new QPA computation is used.

## Result and precise scope

More generally, for any finite acyclic quiver with any integer arrow
grading, every exceptional collection of length equal to the number of
vertices in the perfect category of its zero-differential graded path
algebra is full. The proof below is written for this general number of
vertices after constructing the particular Koszul-dual model. No grading
sign or parity restriction, or algebraic-closure hypothesis, is used.

Let B be the formal dg algebra of the exceptional triple in the rational
Liu--Shen example. It has three primitive idempotents, zero differential,
and radical-square-zero arrows of degree2 with multiplicities

```text
1 -> 2: 5,    2 -> 3: 7,    1 -> 3: 31.
```

Every exceptional collection of length three in Perf(B) is full.
Consequently there is no fully faithful enhanced exact functor

```text
Perf(A25) -> Perf(B),
```

where A25 is the ordinary25-dimensional Liu--Shen ambient algebra.
In particular the proposed reverse embedding, followed by the known
embedding Perf(B)->Perf(A25), cannot produce a proper selfembedding.
The result also excludes every strong exceptional triple in Perf(B).

It does not exclude every possible admissible phantom in Perf(B): the
argument needs an exceptional collection in its complement. It says that
no nonzero right orthogonal of a three-object exceptional collection can
provide one. It does not decide projection through a Serre-translated
block in the ambient category.

The argument works over Q as stated, and does not require an algebraic
closure.

## Source and applicability of totalization

The literature input is Martin Kalck and Dong Yang, *Derived categories
of graded gentle one-cycle algebras*, arXiv:1611.01903v4,
https://arxiv.org/abs/1611.01903v4.

Exact local source:

```text
references/items/arxiv/1611.01903v4/source/arxiv-source.tex
```

The theorem labelled `thm:tot-is-orbital`, source lines942--961, is stated
for arbitrary graded algebras, not just gentle ones. Part(e), lines950--959,
assumes graded hereditary and gives

```text
Perf(Gamma) = Db(grmod Gamma) / ([1]<-1>).
```

The proof at lines1012--1021 explicitly supplies essential surjectivity:
every dg Gamma-module is isomorphic to its total cohomology with zero
differential when Gamma is graded hereditary. Thus this is stronger than
the general triangulated-hull statement in part(d). The general orbitally
fully faithful statement is part(b), line946, proved in the same theorem.
Neither statement has an algebraically closed field hypothesis. The
algebraic-closure assumption elsewhere in the paper concerns a different
classification theorem and is not used here.

The local catalog was consulted before reading this already available
version. Its metadata fixes source SHA256
21118008d2440b3a809d67692b8709eafd531083dda765c7c6aec50d5594feed.

The formal B input is inherited from the [phantom source note](2026-10-09-233740-phantom-projectors-and-two-serre-twist-boundaries.md), which identifies the Liu–Shen source and preserves the Ext table and degree argument for formality. It is used without an independent audit.

## A finite graded hereditary Koszul-dual model

Write S=k^3 and B=S direct_sum V, with V in degree2 and V^2=0.
Its augmented simple dg module S is a compact generator of Perf(B).
Here are both parts of this statement.

First, the reduced relative bar resolution has terms obtained from
tensor powers of V[1] over S. There are no composable paths of length
three, so only lengths0,1,2 occur; it is a finite resolution by finite
sums of shifted B-projectives. Hence S is perfect. Second, the triangle
V->B->S expresses B using S, since V is a finite sum of shifted simple
S-modules. Hence B belongs to thick(S).

The relative bar convolution algebra computing the derived endomorphisms
of S is

```text
Gamma = T_S(D(V[1])).
```

One can reverse all arrows, or take the opposite algebra, according to
the chosen left/right Morita convention; nothing below depends on that
choice. The generators have degree-1. The differential is zero because
the reduced multiplication V tensor_S V->V is zero. Bar concatenation
gives the ordinary free path multiplication in Gamma. Thus dg Morita
equivalence identifies Perf(B) with Perf(Gamma).

Gamma is the path algebra of an acyclic three-vertex quiver, with arrow
multiplicities5,7,31 and all arrows in degree-1. Its total dimension is
3+5+7+31+5*7=81. The path algebra is hereditary in the graded sense:
the usual vertex/arrow projective resolution of a graded representation
is homogeneous after shifting each arrow term by its degree, and has
length at most one. Its underlying ungraded algebra H is the ordinary
hereditary path algebra of the same acyclic quiver. These verify exactly
the hypotheses of Kalck--Yang part(e).

All modules occurring below have finite total dimension. Indeed Gamma
is finite-dimensional, so every perfect dg object has finite total
cohomology. Conversely every finite graded Gamma-module has a finite
graded projective resolution of length at most one.

## Forgetting grading detects exceptional collections

Let M,N be finite graded Gamma-modules, regarded as dg modules with
zero differential. Write FM,FN for the underlying ungraded H-modules.
Orbitally fully faithful totalization gives, for every integer n,

```text
Hom_D(Gamma)(M,N[n])
  = direct_sum_p Ext_gr^(n+p)(M,N<-p>).
```

Only graded Ext degrees0,1 occur. Summing dimensions over n and then
forgetting the internal grading therefore gives

```text
sum_n dim Hom_D(Gamma)(M,N[n])
  = dim Hom_H(FM,FN) + dim Ext_H^1(FM,FN).            (1)
```

For completeness, the last equality follows by forgetting a finite
graded projective resolution of M. Each ungraded Hom between its terms
and FN is the direct sum of its homogeneous components. Consequently
the ungraded Hom/Ext groups are exactly the sums over internal degrees
of the graded Hom/Ext groups. No signs or Euler cancellation enter(1).

Now take an exceptional collection X1,...,Xn in Perf(Gamma), where n is
the number of vertices. By the essential-surjectivity statement above,
choose finite graded modules Mi representing Xi. The identity of Mi
already gives a nonzero element of Hom_H(FMi,FMi). If Xi is exceptional,
the left side of(1) for M=N=Mi is1. Hence

```text
End_H(FMi)=k,       Ext_H^1(FMi,FMi)=0.
```

Similarly, backward derived orthogonality of Xi and Xj gives both
Hom_H(FMj,FMi)=0 and Ext_H^1(FMj,FMi)=0 whenever j>i. Therefore the
underlying modules FMi form an ordinary exceptional collection over H.
This conclusion is valid over an arbitrary field when exceptional means
derived endomorphism algebra k, as it does for the source over Q.

## Full length forces fullness, without a field-extension argument

Use the simple-module basis of K0(H). The ordinary Euler form is
nondegenerate because H is a finite acyclic path algebra: its Cartan
matrix is triangular with diagonal1. The Gram matrix of the classes
[FM1],...,[FMn] is upper triangular with diagonal1 by the preceding
exceptional-collection calculation. Hence these n classes form a basis
of K0(H) tensor_Q. More explicitly, if D is their dimension-vector matrix
and E the Euler matrix, then D^t E D has determinant1, so D is invertible.

Suppose X belongs to the right orthogonal of all Xi in Perf(Gamma).
Again represent X by a finite graded module N. Equation(1) shows that
all ordinary Hom_H(FMi,FN) and Ext_H^1(FMi,FN) vanish. Thus [FN] pairs
to zero with the basis above and is zero in K0(H) tensor_Q. A finite
module has a nonnegative composition-multiplicity vector, so FN=0.
Therefore N=0 and X=0.

A finite exceptional collection in a proper enhanced category is
admissible: its adjoints are constructed successively from the finite
derived Hom evaluation and coevaluation triangles. The vanishing right
orthogonal consequently says that the collection generates Perf(Gamma).
Transporting through the Koszul equivalence proves the claimed fullness
for every three-object exceptional collection in Perf(B).

## Why the proposed ordinary embedding is impossible

The ordinary directed algebra A25 has three ordered indecomposable
projectives forming a full strong exceptional collection. A fully faithful
enhanced exact functor into Perf(B) would carry them to a three-object
strong exceptional collection. By the preceding theorem that image is
full, so the functor would be a dg Morita equivalence.

The degree-zero Hochschild cohomology dimensions rule out that conclusion:

```text
dim HH^0(A25)=1,       dim HH^0(B)=1086.
```

The A25 statement is the literature computation in Liu--Shen
arXiv:2609.27191v1, local `draft5.tex` lines1059--1079, especially the
equation labelled `equation-HH-012`. For this ordinary connected directed
algebra it is also its ordinary center.

The B value can be obtained directly from the normalized relative
Hochschild cochains over S=k^3. In total degree0 there are the three
diagonal length-zero cochains and the length-two cochains

```text
Hom_k(k^5 tensor k^7,k^31), of dimension1085.
```

The latter have internal degree-2 and Hochschild arity2, hence total
degree0. Length-one cochains have total degree1, and there are no
composable length-three inputs. The differential on length-zero
cochains has rank2 because the quiver is connected; the length-two
cochains are cocycles, and there are no cochains of total degree-1
from which boundaries could enter them. Thus HH^0(B) has dimension
1+1085=1086.

The same argument rules out any strong exceptional triple in Perf(B):
its ordinary directed three-object endomorphism algebra would be derived
equivalent to B and has center of dimension at most3, again impossible.

This is an obstruction to this particular compression proposal, not a
Gorenstein-symmetry result and not a general no-phantom theorem for B.

## Canonical implications

The proposed reverse embedding of the ordinary ambient category into its
formal three-object exceptional block is excluded. This removes that
particular selfembedding construction, not all phantom subcategories or
all non-hereditary compression methods.
