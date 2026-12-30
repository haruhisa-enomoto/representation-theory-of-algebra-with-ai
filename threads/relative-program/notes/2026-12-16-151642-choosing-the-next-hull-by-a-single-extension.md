# Choosing the next hull by a single extension

Date: 2026-12-16T15:16:42+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. A second invariant, in degree one

Use the assumptions and closures Q,S,H of
[the categorical proof](2026-12-16-105839-a-categorical-proof-by-passing-to-the-costable-category.md). Take the **first** hull B as
given and work in it, including for the extension groups E.
Write P,I for its projectives and injectives. By abuse use
the same letters for their basic additive generators. Let

    T be Q-closed with full hull,     U be S-closed with full hull.

Thus I ⊆ T and P ⊆ U. A class ξ in E(I,P) is an extension
P → M → I. Form the two subbimodules

    K(T) = {ξ : f_* ξ = 0 for every f : P → T₀ with T₀ in T},
    K′(U)= {ξ : g^* ξ = 0 for every g : U₀ → I with U₀ in U}.

They are the evaluations E^T(I,P), E_U(I,P) of the relative
subfunctors of [Iyama–Nakaoka–Palu](https://arxiv.org/abs/1805.03776v3),
lines 1683–1704.
The two ring actions on E(I,P) are by pushout on P and pullback
on I. We do not assume their restrictions to the base ring agree.

**Theorem.**

* The equidistribution bijection preserves this invariant:

      U = Φ_B(T)    ⇒    K(T) = K′(U).                               (1)

  In fact equality holds exactly when the two inputs specify
  the **same next hull** in B⁺. The possible values, ordered by
  reverse inclusion, are the hull lattice of B⁺.
* Each value has a unique largest T and a unique largest U. They
  are matched. Given **any** conflation

      p → M → i,            p projective,       i injective,           (2)

  including arbitrary finite sums at the ends, a matched pair of
  such largest members is

      {X : B(M,X) → B(p,X) is onto},
      {Y : B(Y,M) → B(Y,i) is onto}.                                 (3)

  All the largest pairs arise in this way. Two choices give the
  same next hull if and only if the first vanishing sets agree,
  equivalently if the second ones agree. These two sets are the
  zero sets of the covariant and contravariant defects.
* Consequently at every step after the first hull one can choose
  any single boundary extension, up to equality of these zero
  sets. In particular these parameters need no Coxeter group or
  listing of wide subcategories. The choices inside the next hull
  still matter for individual T and U when the largest members
  are not chosen.

Equivalently, in addition to sharing their annihilator in an
ordinary module category, matched T and U have, over the common
factor algebra A, the same invisible extensions in Ext¹_A(DA,A),
using a projective and an injective generator. On one side test
all pushouts to T, on the other all pullbacks from U.

## 2. The pairing that makes the two tests agree

Use a bar for the quotient by injectives, an underline in words
for the quotient by projectives. Let D be the Artin duality of
the commutative Artinian base R. We use a pairing

    B̄(Y,τX) ≅ D E(X,Y)                                                (4)

natural in both variables, where R acts on E(X,Y) **through Y**.
This is the usual AR–Serre argument. We include the details
for the one-sided scalar convention. Compare
Iyama–Nakaoka–Palu, §§2–3,
especially lines 767–787 and 1090–1178 for the standard setting.

For fixed X a conflation Z → p → X from a projective presents
E(X,−) by B(p,−) → B(Z,−), so these are finite-length R-modules
using the stated action. For indecomposable nonprojective X
choose its almost split extension δ in E(X,τX). Choose an
R-functional into the injective cogenerator nonzero on δ.
Pair h : Y → τX and η in E(X,Y) by applying it to h_* η.

Given nonzero η, the deflation in its realization factors through
the almost split deflation to X. Completing the square gives h
with h_* η = δ. Conversely a nonzero costable h has h_* θ ≠ 0
for some θ in E(Z′,Y), using an inflation from Y to an injective
and the exact Hom sequence. The dual almost split argument
gives a pullback of h_* θ equal to δ. Pulling θ back by that
same map supplies η. This proves nondegeneracy in both variables
of the pairing and hence (4), by duality on finite lengths.
Use direct sums and zero on projectives.

For naturality in X one may take the equivalence represented
by (4). Here is a verification of full faithfulness. Natural
transformations E(X,−) → E(X′,−) are exactly pullbacks by maps
X′ → X modulo projectives. Indeed on the presenting extension
Z → p → X the value must be in the kernel of
E(X′,Z) → E(X′,p). It comes from a map X′ → X, unique modulo
maps through p, by exactness. All maps through projectives
factor through p. This proves the assertion by the presentation.
These transformations are R-linear in their values since R acts
through the second argument. Duality and Yoneda now give full
faithfulness, and all noninjective labels occur. Thus we have
an additive AR equivalence, and its labels are exactly the ones
used by the recursion. The labels suffice to identify all the
subcategories here.

## 3. The next hull and the annihilator

Let M⁺ = B̄(P,τI), the boundary bimodule of B⁺. Recall
[B⁺ and its relative structure](2026-12-16-105839-a-categorical-proof-by-passing-to-the-costable-category.md#4-the-smaller-category).
For a class of objects A₀ in B⁺ write D_{A₀} for its subbimodule
of maps P → τI through A₀. In (4) let ⊥ denote annihilation
in E(I,P). Then

    K(T) = (D_{T̄})^⊥,              K′(U) = (D_{τ(U mod P)})^⊥.       (5)

Indeed evaluate against a composite P → T₀ → τI. Varying
the second map detects exactly the pushforward to T₀ by (4).
For the other formula any map τU₀ → τI is τg modulo injectives.
Varying the first map P → τU₀ therefore detects the pullback
along g. This proves both statements, also with sums.

All the submodules here are closed under the respective R-actions
of (4). On E(I,P) use the P action throughout. The pairing is
perfect, so taking annihilators reverses inclusion and detects
equality. The boundary theorem
[§1(2)](2026-12-16-150517-classifying-hulls-by-maps-between-the-boundaries.md#1-how-far-the-first-invariant-goes)
applies to B⁺ unconditionally. Thus D_{A₀} determines and is
determined by H_{B⁺}(A₀), compatibly with inclusion. This proves
the first part of the theorem. In particular for full T

    K(T) = 0   ⇔   τ(I mod P) ⊆ T̄,

since a Q-closed set has full hull precisely when it contains
the injectives. Dually K′(U) = 0 means τ(U mod P) contains the
image of P.

## 4. Arbitrary extensions and the exact test on subbimodules

For a subbimodule K of E(I,P) put

    L(K) = {X : f_* K = 0 for every f : P → X},
    R(K) = {Y : g^* K = 0 for every g : Y → I}.

Every subbimodule comes from the entries of a single extension
as in (2), by generating under the two actions. Indeed it has
finite length over R through P. One can take a diagonal sum
over an R-generating set. Conversely given (2) take all its
matrix entries on P,I and close under the two actions. The two
displayed sets give exactly (3) by the extension sequences.
In particular L(K) is Q-closed by projective lifting, contains
I and has full hull. The dual assertions hold for R(K).

Here is what these classes become one step later:

    L(K) mod I   =   τ(R(K) mod P)
                 =   {x in B⁺ : D_{add x} ⊆ K^⊥}.                  (6)

This is the same pairing calculation as (5), now testing a
single object. The last set is a hull by (1) of the boundary
theorem. Write it as B_K. Because Φ_{B⁺} fixes every hull, (6)
proves that L(K) and R(K) are matched. They are the largest
sets on the two sides giving this B_K, since any such set
descends into B_K. Every hull in B⁺ occurs: take K equal to
the annihilator of its boundary subbimodule in (4). This proves
the remaining assertions in §1.

Precisely the following subbimodules occur in (1):

    K = K(L(K)) = K′(R(K)).                                          (7)

The two expressions on the right always agree. Their common
value is the closure of K under the two tests. Indeed (6) selects
the largest boundary subbimodule of a hull inside K^⊥. Dualizing
gives the least attainable value containing K. Formula (7) is
therefore an intrinsic recognition test by pushouts alone, or
by pullbacks alone, using just indecomposable objects.

The condition matters already for representations of the fork
1 → 2 ← 3. Here B⁺ for the full category is split on the three
projectives S₂, [1,2], [2,3], since the other three labels are
the injectives. No nonzero map out of an injective to one of
these projectives occurs: their socles are at 2, their tops at
1 or 3 for the two longer ones, and commuting with the arrow from
the missing leaf kills a proposed map from the full interval.
The additive B⁺ has exactly the two nonidentity radical arrows
from S₂ to the longer intervals, up to scalars. Its boundary
bimodule uses the whole category on both sides. The subbimodule
spanned by a single arrow is nonzero and contains no identity.
It cannot be the maps through a subcategory. Its annihilator
is a subbimodule of E(I,P) by naturality of (4), and fails (7).

## 5. A counting consequence and a smaller extension calculation

Write 𝒦 for the set of fixed points in (7). For every K in 𝒦
and B of nonempty boundary the contribution in the original
category from T with first hull B and value K(T) = K is

    q^{|I|+|I_{B_K}|} Z_{B_K⁺}(q),                                  (8)

where I_{B_K} is the boundary of injectives in B_K. If this
second boundary is empty replace its entire factor by q^{|B_K|}.
Exactly the same formula holds on the U-side with K′. This is
the full-hull recursion applied twice using (5).

For a given T, choose a left T-approximation at P which is an
inflation. This is possible by adding an inflation into an
injective. Complete to P → T₀ → T₁. Here T₁ also lies in T by
Q-closure. Then K(T) is exactly the image of

    B(I,T₁) → E(I,P).

Indeed it suffices to test pushout along the approximation, so
the assertion follows by exactness. Dually a right U-approximation
deflation U₀ → I with preceding map U₁ → U₀ gives K′(U)
as the image of B(U₁,P). For a matched pair these two images
coincide. Neither all extension groups of the two approximations
nor a sorted word need be computed to compare the images.

## Canonical implications

After choosing the first hull, all later hull choices have a
description by zero sets of the two defects of one extension.
The equality of the relative extension subbimodules is equivalent
to agreement of the next hull, with no compatibility of the two
base-ring actions required.
