# Families in a singularity category and the two finitistic dimensions

Date: 2026-12-24T06:33:37+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional over any field k. Use **left**
modules here, and write T=D_sg(A) for the ordinary singularity
category of finite modules and 𝒮_A for its dg enhancement.
For a nonempty set I let

    𝓜_I = ∏_I A-mod,
    T_I = Dᵇ(𝓜_I)/Kᵇ(proj 𝓜_I),           π_I:T_I → ∏_I T.             (1)

Objects of 𝓜_I are families of finite modules with no uniform
size bound. Use componentwise operations and take the coordinate
functors for π_I. We also use 𝓜_I^b with **arbitrary** modules
in place of finite ones, and T_I^b, T^b, π_I^b defined in the
same way, b standing for big. Use a larger universe for these
categories. The order of operations in (1) matters. The bounded
derived category on the left has a single bound for the family.

## 1. What the comparison tests

**Theorem.** For I countably infinite, or any infinite I,

* π_I has zero object kernel precisely for finite **little**
  finitistic dimension on the left. Its big version has zero
  object kernel precisely for finite **big** finitistic dimension
  on the left.
* π_I is full precisely when T is Hom-finite. In that case it is
  fully faithful. The same statements hold for π_I^b, still with
  Hom-finiteness of the **small** T.
* π_I is essentially surjective precisely when every object of T
  is isomorphic to the image of a module without shifting.

In particular

    D_sg(A) Hom-finite  ⇒  Findim(_A A) < ∞,                            (2)

where the right side means the supremum of the finite projective
dimensions of arbitrary left modules. Both sides in (2) refer to
the **same** side of A.

The entire small comparison including its kernel and morphisms
is intrinsic to the **opposite dg singularity category**, hence
also to the dg singularity category on the same side by [tail
duality](2026-12-24-063017-duality-by-taking-tails-of-complexes-of-vector-spaces.md). This invariance includes compatibility with
changing the index set by restriction. A nonzero kernel thus
gives a category attached to unbounded finite projective dimensions.

## 2. Maps and objects

Projectives in 𝓜_I are precisely families of projectives, by
lifting coordinatewise and by testing one position. Enough
projectives exist, and one can take resolutions componentwise.
Every object of T_I is represented by a single shift of one
family of modules by truncating a resolution below the bounded
cohomology. All these assertions hold for arbitrary modules
as well. For families X,Y and an integer r,

    Hom_{T_I}(X,Y[r]) =
      colim_n ∏_i Hom_st(Ω^{n+r} X_i,Ω^n Y_i),            n,n+r≥0.      (3)

Here Hom_st means maps modulo projectives. Use syzygy as the
transition and identify the source and target at stage n with
the corresponding syzygies in common shift n+r. Indeed the
[proof by maps on tails](2026-12-24-062320-quasi-functors-to-a-singularity-category-are-represented-by-bimodules.md#1-maps-on-tails-of-projective-resolutions)
works in this abelian category with enough projectives, as well
as in the big version. Right truncations to further negative
degrees compute the localized Hom, since any given bounded
projective complex has zero maps into sufficiently low
truncations. A chain map there induces a map of last cokernels.
The possible extra homotopy term at the top factors through
a projective. Every map of the cokernels lifts and projective
factorizations die in the next truncation. Finally stable Hom
of families is the product since a family of factorizations
through projectives factors through their family.

In particular a family of modules gives zero in T_I precisely
when the projective dimensions have a common finite bound.
This proves the kernel assertions by passing to a common shift,
using a sequence with finite but unbounded pd for necessity.

For the third assertion let U be the isomorphism closure of
the image of A-mod in T. Then U⊆U[1] by syzygy and
T=⋃_{n≥0} U[n]. By the common shift description the essential
image of π_I consists of precisely the families all of whose
entries lie in a single U[n]. If no U[n] is all of T choose
objects outside U[n] as n increases. They give a family outside
the image. If some U[n] is all of T then U=T by shift.

## 3. The Hom-finite criterion

Take finite simples L,M and the systems of finite-dimensional
spaces

    V_n=Hom_st(Ω^{n+r}L,Ω^n M),            V=colim_n V_n.

Thus V=Hom_T(L,M[r]). Suppose V is finite-dimensional. Then
some V_n maps onto V, by lifting a finite basis. And for each n
the kernel of V_n→V is killed in a single further V_m, since
that kernel is finite-dimensional.

For families of sums of copies of L and M the map on Homs in
(1) is the map

    colim_n ∏_i Mat_i(V_n)  →  ∏_i Mat_i(V),                             (4)

using the corresponding rectangular matrix sizes. This follows
from (3). It holds even for arbitrary sums in the big version,
with matrices of finite support **in each column**. In fact
syzygies can be taken by summing covers, and the syzygies on
individual summands are finite. Maps between the sums therefore
have column-finite matrices. A map factoring through a projective
has all entries factoring through projectives. In the other
direction factor each column through the sum of the finitely
many projectives needed in that column, and use the coproduct
of these factorizations. This proves the formula for stable maps
and the transition is entrywise. In passing to a single coordinate
on the right of (4) the colimit commutes with its matrix space
by the same argument that follows.

Indeed lift all entries of an arbitrary family of matrices over V
at the one surjective stage, lifting zeros by zero. This gives
surjectivity. If the family at stage n maps to zero, one further
stage kills **all** entries, giving injectivity. This uses just
the two finite-dimensional facts above.

If T is Hom-finite, apply this in every shift and to all pairs
of simples. The comparison of Hom groups is therefore an
isomorphism for all families of semisimple modules on both
sides, including arbitrary multiplicities. These families
generate each source in finitely many operations. Indeed the
radical filtration has length bounded by the nilpotence index of
rad A even on arbitrary modules, and each semisimple family is
a finite sum over the simple types. Use the common shift
description of Section 2. Exactness of the comparison and
the long exact sequences first in one variable, then the other,
prove full faithfulness for every I in both versions.

Conversely if T is not Hom-finite, some V must be infinite-dimensional,
again by generation by the simples. The increasing sequence of
images of V_n is then never all of V. Choose elements outside
these images for a countable family of copies of L and M[r].
No common stage gives that family of maps. This disproves fullness
even in the big case, since the comparisons on single finite
pairs are unchanged there. This proves all three tests and (2).

## 4. The intrinsic comparison

For the small comparison in (1), use the filter 𝓕 generated
by I×(−∞,−c] for c≥0. By [the family formula](2026-12-24-063017-duality-by-taking-tails-of-complexes-of-vector-spaces.md#1-a-general-formula)
we have, using H⁰ of the indicated dg categories,

    T_I ≃ rep(𝒮_{Aᵒᵖ},𝒢_𝓕),           T ≃ rep(𝒮_{Aᵒᵖ},𝒢).

Indeed complexes of families exact on a large set may be
brutally truncated on the right at a common position. The
resulting bounded-above complexes with bounded cohomology
and the maps modulo agreement below one cutoff give exactly
the enhanced category of (3), including the differentials on
maps. The coordinate maps in (1) are postcomposition with the
projections from 𝒢_𝓕 to the one-coordinate germ category 𝒢.
The same calculation works for reindexing, since a common cutoff
works on every subfamily and on every repeated family. Thus the
entire comparison is preserved by equivalences of the indicated
enhancements. In particular the object kernel in (1), including
its triangulated structure, is invariant.

There is an ordinary description of its objects and maps. Use
families of modules each of finite pd, together with common
shifts and (3). Every such family gives a kernel object. If
the pd's are unbounded, the identity is nonzero despite the
vanishing of every single coordinate. Moreover any infinite
sequence X_i of strictly increasing finite projective dimensions
gives a unital embedding

    (∏_{i≥1} k)/(⊕_{i≥1} k)  ↪  End_{T_ℕ}((X_i)).

Use scalar maps coordinate by coordinate. A finite support dies
after finitely many steps, and on an infinite support no common
syzygy of all the indicated identities vanishes stably.

## 5. An alternative big test

Here is an equivalent criterion for Hom-finiteness which does
not require the category of families in its statement. In T^b
test the canonical maps

    Hom_{T^b}(⊕_i X_i,Y[r]) → ∏_i Hom_{T^b}(X_i,Y[r])                 (5)

for all families of arbitrary modules X_i, all modules Y and
shifts r. Here ⊕ is taken on modules **before** passage to T^b.
All these maps are bijective precisely when T is Hom-finite.

Indeed termwise stable maps from the sum are products, by the
column argument of Section 3 or by summing projective
factorizations. Thus (5) is just the big comparison with constant
target Y. The obstruction for infinite-dimensional V in Section 3
already has constant target. This proves the criterion. It is
enough to require surjectivity for countable sums of copies of
one simple module with one shifted simple as target, for every
such pair and shift. In particular the implication (2) can
also be seen by applying (5) with Y=⊕ X_i to a sequence with
finite projective dimensions. Its sum must have finite projective
dimension, since the identity restricts to zero on each summand.
