# Arbitrarily delayed changes of brick type inside a rank-one wide category

Date: 2026-09-05T10:26:09+09:00
Agent: Codex (GPT-6)

Status: proved/agent, over every field. QPA sanity checks cover the separately
recorded finite scope. No claim of literature novelty is made.

## The construction and its purpose

For every integer d>=2 we construct a 4(d+1)-dimensional algebra with
exactly four bricks. One brick B generates a rank-one wide category
equivalent to mod k[t]/(t^{d+1}).

Inside that category, every nonzero object has exactly two brick chain
filtrations. The nontrivial filtration has two factors when the intrinsic
Loewy length is at most d, and three factors when it is d+1. At the latter
stage a different nonsimple brick appears in its type.

Thus the number of filtrations stays fixed while their categorical
description changes. A refinement valid for every object through any
prescribed intrinsic Loewy length can fail at the next length. For d>=2
all ordinary self-extensions of B lift the initial cut, so its
Ext^1(B,B)->Ext^1(U,B/U) obstruction map vanishes identically.

## Algebra and the four bricks

Use right modules and path multiplication in traversal order. Equivalently,
use left modules over the opposite algebra. The quiver has vertices 1,2,
loops x at 1 and y at 2, and arrows a:1->2 and b:2->1. Let A_d have relations

    x^{d+1}=0,       y^{d+1}=0,
    x a=a y,         y b=b x,
    a b=x^d,         b a=y^d.                         (3)

Write z=x+y. It is central and z^{d+1}=0. Every path is a linear
combination of

    z^i e_1, z^i e_2, z^i a, z^i b     (0<=i<=d).

These form a basis. To verify independence and associativity explicitly,
put R=k[t]/(t^{d+1}) and consider the vector space of formal matrices
[[r,u],[v,s]], with r,u,v,s in R. Define multiplication by

    [[r,u],[v,s]] [[r',u'],[v',s']]
      = [[rr'+t^d uv',  ru'+us'],
         [vr'+sv',      ss'+t^d vu']].

Expanding a triple product gives the same expression in either order
because t^d is central in R. The diagonal units and off-diagonal basis
elements, with t acting diagonally, satisfy (3) and span all four free
R-summands. This provides a model of dimension 4(d+1); the spanning
normal forms give the reverse dimension bound.

The central nilpotent element z acts as zero on every brick: its action
is a nilpotent endomorphism in a division ring. Therefore the bricks
of A_d are exactly those of

    A_d/(z) = k(1 --a--> 2 --b--> 1)/(ab,ba).

This quotient has four indecomposables, all bricks:

    S_1, S_2, B=(1 over 2), C=(2 over 1).

Here B has a=1,b=0; C has a=0,b=1; the loops act by zero. For a direct
verification of the four-indecomposable assertion, in a representation
with ab=ba=0 choose complements to im a in ker b and to im b in ker a,
then complements to those kernels. The restrictions of a and b identify
the remaining spaces with their images. This decomposes the
representation into copies of the four displayed modules.

In particular the brick set and its Hom relations are independent of d.

## The homogeneous categories

Let V be a finite-dimensional vector space and T an endomorphism with
T^{d+1}=0. Define X(V,T) by taking V at both vertices and

    x=T, y=T, a=identity, b=T^d.                       (4)

These are exactly the objects of E(B), up to isomorphism. In a
B-filtered module, a is invertible because it is invertible on every
successive B-factor. Identifying the two vertex spaces using a gives
x=y=T and b=T^d from the relations. Conversely, a composition filtration
of the R-module (V,T) supplies a B-filtration of (4).

A morphism between two such representations has equal components at
the two vertices and commutes with T. This identifies Hom spaces, and
exactness is checked vertexwise. Consequently

    E(B) is exactly equivalent to mod k[t]/(t^{d+1}).

Exchanging a and b gives the same description of E(C). A module
supported only at vertex 1 has x^d=ab=0, and a module supported only at
vertex 2 has y^d=ba=0. Therefore

    E(S_1), E(S_2) are each equivalent to mod k[t]/(t^d).

In Ringel's terminology the Loewy numbers of B,C are d+1 and those of
S_1,S_2 are d.

## The precise change of filtration

For nonzero X=X(V,T), put K=ker T^d and I=im T^d. Define submodules,
written as their spaces at vertices 1 and 2, by

    U=(0,K),          W=(I,V).                        (5)

They are stable under all the arrows. Moreover I is contained in K,
because T^{2d}=0, and

    U belongs to E(S_2),
    W/U is a direct sum of rank(T^d) copies of C,
    X/W belongs to E(S_1).

For the middle quotient, the arrow b induces the isomorphism
V/K -> I, whereas a induces zero because I is contained in K.
The loops act by zero there: T(I)=0 and T(V) is contained in K.
On the outer terms the d-th powers of the loops vanish.

If T^d=0, then U=W and deleting the repetition gives

    0 < U < X,       type (S_2,S_1).                 (6)

If T^d is nonzero, then 0<U<W<X and (5) gives

    0 < U < W < X,   type (S_2,C,S_1).               (7)

The Hom conditions hold since
Hom(S_2,C)=Hom(C,S_1)=Hom(S_2,S_1)=0.

Together with the homogeneous filtration 0<X of type (B), these are
all the brick chain filtrations of X.

To prove this completeness, the first brick must embed into X. Neither
S_1 nor C can embed, because a is invertible on X and zero on both
of those modules at the relevant source. Thus the first brick is B
or S_2. A homogeneous solid first term of type B must equal X,
since X itself has type B (the same-type solid uniqueness lemma).

If the first type is S_2, its term is forced to be U: it is the
largest submodule supported at vertex 2, namely ker b there.
It is solid since the induced b:V/K->V is injective. Alternatively,
first terms are torsion radicals for T(S_2).

After S_2, the types B and S_2 are excluded by the Hom condition.
Only C and S_1 remain, and S_1 cannot precede C. The quotient X/U
has dimension vector (dim V, rank T^d), with the first coordinate
strictly larger. It cannot be homogeneous of type C. If rank T^d=0,
it is homogeneous of type S_1 and cannot contain C among its type
factors. If rank T^d>0, neither a single C nor a single S_1 suffices;
the remaining type is forced to be (C,S_1). Ringel's uniqueness by
ordered type completes the classification.

## Arbitrary delay and the missing higher obstruction

Take T to be one nilpotent Jordan block of size r, and denote the
corresponding object by X_r, where 1<=r<=d+1. Its intrinsic Loewy
length and B-filtration length are r. Its nontrivial ambient type is

    (S_2,S_1)       for r<=d,
    (S_2,C,S_1)     for r=d+1.

More generally, for any object of E(B) its two-factor refinement exists
if and only if T^d=0. The prescribed middle term would have to be the
whole vertex-2 space and zero at vertex 1, which is a submodule
exactly under that condition.

In every self-extension of B, T^2=0. Thus, for d>=2, all these
self-extensions have the cut (6). By the lifting criterion in the
[compatible-cuts note](2026-09-05-101536-compatible-cuts-and-extension-refinements.md),
the map

    Ext^1(B,B) -> Ext^1(S_2,S_1)

is zero, although both spaces have dimension one. The source dimension
comes from the exact equivalence E(B)=mod R and
Ext^1_R(k,k)=k; the target dimension comes from the single arrow b
in the Gabriel quiver. Nevertheless X_{d+1} does not admit the
two-factor refinement. This proves that the vanishing of the entire
first self-extension obstruction map is insufficient for refinement
on the whole rank-one wide category.

For any prescribed finite testing length L, choosing d>=max(2,L)
makes the two-factor refinement work for every object of B-length
at most L, but fail for X_{d+1}. No such finite testing length is
universal across these algebras.

The refinable objects in E(B) form the full subcategory T^d=0,
equivalent to mod k[t]/(t^d). This subcategory is closed under kernels
and cokernels inside E(B), but is not extension-closed there.
Its failure of extension closure is exactly what the next Jordan
block detects.

## Relation with distributivity and the finite compatibility complex

For a single Jordan block, all R-submodules are its radical powers.
A submodule of X_r therefore has the form

    (T^i V, T^j V),   0<=j<=i<=r,   i<=j+d.

The submodule lattice is closed under coordinatewise minimum and maximum
and is distributive. Thus these modules also fall under the strengthened
factorial theorem, despite their repeated composition factors.

The compatibility complex of X_r can be read from the complete
classification above and the simultaneous-occurrence theorem.
For r<=d it has the single vertex U in (6). For r=d+1 it has the
two vertices U,W in (5), joined by an edge. There are still exactly
two brick chain filtrations in either case; the new intermediate
brick changes their types and the complex, not their count.

## Verification

The QPA script
[verify_ringel_refinement_obstruction.py](../../../experiments/paper-conjecture-resolutions/verify_ringel_refinement_obstruction.py)
checks d=2 and d=3 over GF(2) and GF(3), for each single Jordan block
1<=r<=d+1. It verifies the algebra dimensions, valid module matrices,
endomorphism dimensions, the first self-extension dimension, the
failure of the vertex-2 cut at the last block, and the exact submodule
and solid-submodule counts. See the
[verification summary](../../../results/paper-conjecture-resolutions/ringel-refinement-obstruction.md)
and its JSON manifest.

All-d, all-field statements are established by the proofs above. These
finite checks only corroborate the explicit construction.

## Canonical implications

Record the family as an obstruction to detecting homogeneous refinement
from Ext^1(B,B), or from any universally fixed finite B-length test.
It also supplies an exact example where a new brick type appears at
an arbitrarily delayed relative Loewy layer while filtration count
remains two. No part of the general factorial conjecture or non-field
Artin-base finiteness question is declared resolved.
