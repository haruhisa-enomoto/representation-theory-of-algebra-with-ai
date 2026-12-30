# A symmetric algebra with exactly one syzygy orbit of indecomposable counterexamples

Date: 2026-12-24T13:42:14+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

A symmetric algebra has an invertible syzygy on its stable category.
Whenever one nonprojective module has zero positive self-extensions,
so does every forward and backward syzygy. Here we construct examples
over every field on which **this accounts for all the exceptions**.
We identify a larger class too, the modules with only finitely many
positive self-extension degrees.

## 1. Construction and result

Use the algebra of [one isolated simple](2026-12-24-134025-isolating-one-injective-simple-and-every-term-of-its-resolution.md)
and denote it now by A, with marked simple U=D(pA), pA=k p,
q=1−p. Here D is k-duality. Recall these properties.

1. U has infinite grade and the only indecomposable
   nonprojective left A-modules with zero positive regular Ext
   are Ω^j U, j≥0.
2. For bounded finite complexes X, bounded RHom_A(X,Aq)
   implies bounded RHom_A(X,A). Indeed Aq contains the sink
   projective in the isolation result.
3. On the right bounded regular Ext implies finite pd.

Over every field the given input exists. It also includes
**every nonmatching parameter** of the
[program construction](2026-12-24-132201-undecidability-of-auslander-reiten-and-the-two-nakayama-conditions.md).

Take d=dim A, an integer r≥100000 d^10, and

    F=(Aq ⊗ₖ qA)^r,        E=A ⋉ F,             Γ=E ⋉ DE.
    λ=r dim(qAq)−1.

Use the simple U also for its inflation to Γ. Write Ω for
minimal syzygy, using minimal inverse syzygies for negative
indices over Γ, and omit projective summands in stable statements.

**Theorem.** The following hold for left Γ-modules.

* In the stable category, thick(U) is equivalent to the
  perfect category of k[ε]/(ε²) with ε in cohomological
  degree −1 and zero differential, sending U to the free
  module. In particular this category is nonzero.
* For a module M the following five conditions are equivalent.

      M belongs stably to thick(U).
      Extⁱ_Γ(M,M)=0 for i≫0.
      Tor^Γ_i(A,M)=0 for i≫0.
      limsup |Ωⁿ M|^{1/n} ≤ d.
      limsup |Ωⁿ M|^{1/n} < λ.

  If M lies outside, then for **each** nonprojective N,

      dim Extⁱ_Γ(M,N) ≥ c(M,N) λ^i          for all i≫0,              (1)

  with c(M,N)>0. For **every** nonprojective N the dimensions
  of its inverse syzygies Ω^{−n}N are bounded below by a
  positive constant times λ^n for n≫0.
* The complete list of indecomposable nonprojectives with
  Ext^{>0}_Γ(M,M)=0 is

      … , Ω⁻²U, Ω⁻¹U, U, ΩU, Ω²U, … .

  There are no repetitions. All remain indecomposable under
  any field extension. A nonprojective module has zero
  positive self-Ext precisely when its projective-free part
  is a sum of copies of a **single** term of this list.

In particular, in the family for undecidability the number of
syzygy orbits of indecomposable counterexamples to Tachikawa II
is always either zero or one, with the choice undecidable. The
extra category in the second bullet is therefore empty of
nonzero stable objects or has a fixed explicit description.

## 2. Either growth or exactness on the positive end

Use the notation and calculations of [the three layers and the
two tails](2026-12-24-133236-a-symmetric-algebra-where-every-pair-of-nonprojectives-has-large-high-ext.md#2-three-pieces-of-an-exact-complex).
We recall only what is needed and justify the change in hypothesis:
we now have infinite grade at the selected vertex. For a complete
minimal resolution P, with Ω^n M the image of P_n→P_{n−1},
the three layer complexes are

    L=A ⊗_Γ P,       C=(F⊕DF) ⊗_A L,       B=DA ⊗_A L.

These are termwise tensors in homological indices. Put

    s_n=|qH_n(L)|+|qH_n(B)|.

Recall that H_n(C) has just the two parts with multiplicities
r|qH_n(L)| and r|qH_n(B)|. There is an exact sequence

    H_{n+1}(C) → H_n(B) → H_{n+1}(L) → H_n(C).                         (2)

In particular (λ+1)s_n≤s_{n+1}+s_{n−1}. On either end, if
s_n does not eventually vanish, it grows at least geometrically
outward with factor λ there. The [top multiplicity estimates](2026-12-24-133236-a-symmetric-algebra-where-every-pair-of-nonprojectives-has-large-high-ext.md#4-many-copies-of-every-unselected-simple)
use only this outward growth, independently at each end.

First take the negative end. Were s_n=0 for all n sufficiently
negative, the homology of L there would consist of copies of U.
Since U has infinite grade and is nonzero, it has infinite pd.
The [sum over a finite window](2026-12-24-134025-isolating-one-injective-simple-and-every-term-of-its-resolution.md#6-why-the-other-side-always-has-zero-category)
with A/rad A in place of H₀, using the injectivity of U, shows
that H_n(L)=0 for all sufficiently negative n. In fact each
copy of U in that tail would contribute at least one vector
at a single fixed degree farther up the resolution. Now (2)
gives the same vanishing for B. Thus L and its projective dual
are exact on the corresponding ends. Property 3 in §1 applied
to the right cokernel far enough along the projective dual
shows that the resolution must stop, as in §3 of the two-tail
proof. Since reduction to A preserves tops, this is impossible
for a nonprojective. The negative end therefore always grows.
The inequality s_n≤2d |top P_n| gives the stated estimate for
inverse syzygies.

For the positive end suppose s_n=0 for n≫0. We claim both
H_n(L) and H_n(B) then vanish for n≫0. To prove this, cut
off L retaining its terms in degrees ≥0, obtaining L'. This
is a bounded-below projective complex. For a sufficiently
large a there is a triangle

    T → L' → Y → ,

with T the homological truncation retaining homology in
degrees ≥a, and Y bounded in homology. By injectivity, T
is a direct sum of shifts of copies of U, as in the window
calculation. Hence RHom_A(T,A)=0. The assertion for the
infinite sum follows by sending coproducts to products.
So the regular dual of L' is that of Y. Its Aq-component
is bounded, by qH_n(B)=0 for large n and the projective
dual calculation. Property 2 in §1 now gives boundedness
of the whole dual. This proves H_n(B)=0 at the positive
end and then (2) proves H_n(L)=0 there.

It follows that if s_n does not eventually vanish in the
positive direction, both the geometric lower bound on
|Ω^n M| and (1) hold. Indeed the positive-end calculation
for M and the negative-end calculation for N are exactly
the inputs of [the top-to-socle proof](2026-12-24-133236-a-symmetric-algebra-where-every-pair-of-nonprojectives-has-large-high-ext.md#5-the-negative-tail-and-positive-extensions).
We have just checked their hypotheses separately. Thus
the only remaining case has both L and B exact in high
positive degrees.

## 3. Reducing the remaining objects

Let 𝒞 be the full subcategory of the stable category cut
out by eventual vanishing of Tor^Γ_i(A,M). This is exactly
the condition H_n(L)=0 for n≫0. It is thick, by the Tor
sequences and dimension shifting in both directions.
Reduction induces an exact functor

    R: 𝒞 → D_sg(A),               M ↦ A ⊗ᴸ_Γ M.                         (3)

Here one can either use bounded complexes with bounded
derived reduction modulo perfects, or use the complete
resolution tails. For the first description, a bounded
complex is a shift of a module modulo perfects and the
singularity category of the symmetric algebra is its
stable category, since syzygy is an autoequivalence in
the stabilization formula. The boundedness test is
unchanged under maps with perfect cone. This also gives
(3) on all the morphisms. The functor kills no nonzero
object: minimal projective resolutions remain minimal on
reduction, with the same tops. If the reduction is perfect,
the original resolution terminates.

Since U has infinite grade we have

    Γ ⊗ᴸ_A U ≃ U.

Indeed F ⊗ᴸ_A U=0 by qU=0, the term DF by the dual
vanishing to Aq, and DA by the full dual vanishing.
Consequently U belongs to 𝒞 with R(U)=U by associativity.
Adjunction gives RHom_Γ(U,U)≃k. Every object of thick(U)
then has zero self-Ext in high positive degrees, by exact
sequences of maps and finite triangles. Its positive growth
rate is at most d as well. For U the minimal A-resolution
induces a Γ-resolution by the preceding tensor calculation,
so the bound follows from free covers over A. The bound
passes through shifts, sums, summands and triangles by
testing the projective sizes by maps to the semisimple
quotient in high degrees. Projective sizes and sizes of
the corresponding syzygies are comparable by fixed constants
via covers. In taking the n-th roots a fixed shift does not
raise the upper exponential bound.

We next prove that any module with **both** H_n(L) and
H_n(B) zero in high positive degrees belongs to thick(U).
One can take a sufficiently high syzygy M' of such a module
to arrange that

    W=A ⊗_Γ M',             Tor^Γ_{>0}(A,M')=0,
    Ext_A^{>0}(W,A)=0.                                                 (4)

In fact the reduced positive resolution is then a resolution
of W, and B gives exactness of its dual in positive degrees.
The positive syzygies of W are the reductions of further
syzygies. By property 1 and one more syzygy if necessary,

    W ≃ ⊕_{j≥1} (Ω_A^j U)^{m(j)}.                                     (5)

If W=0 we are done. Otherwise let l be the largest index
in (5).

Consider the natural surjection M'→W on restriction to A.
Its kernel K has a filtration with factors

    F ⊗_A W,                  DF ⊗_A W,               DA ⊗_A W.         (6)

Indeed tensor the three-layer filtration of the right
regular Γ-module with M'. Reduction has no higher Tor by
(4). For the other layers use associativity through A.
They have no positive Tor with W by (4), projectivity on
the right for F, and duality for DA and DF. The resulting
short exact sequences give (6).

The first factor is projective, the second injective over
A. The last has injective dimension at most l−1. In fact
for j≥1, applying DA ⊗ᴸ_A − to the first j steps of the
resolution of U starts from DA ⊗ᴸ_A U=0 and takes the
projective terms to injectives. On each syzygy the tensor
is in degree zero by the regular Ext vanishings. Thus for
j=1 the term is injective, and thereafter each new one is
the kernel of a surjection from an injective onto the
preceding one. We conclude

    Ext^{l+1}_A(U,K)=0.

Hence the map

    Ext^l_Γ(U,M') → Ext^l_A(U,W)                                       (7)

is onto. Indeed derived induction of U is U, so by
adjunction (7) is the map into the quotient W on restriction.
It agrees with derived reduction since the counit followed
by reduction on the induced source uses the identity of U.

Choose a lift of the class corresponding to the inclusion of
one copy of Ω_A^l U in (5). As l>0 this is a stable map
Ω_Γ^l U→M' whose reduction is that inclusion in D_sg(A),
by [the stable map formula](2026-12-24-134025-isolating-one-injective-simple-and-every-term-of-its-resolution.md#2-maps-in-the-singularity-category).
Its cone has one fewer indecomposable in its reduction.

For precision, perform induction on the number of summands of
R(M), counted in D_sg(A). The count is finite for objects
with the two exact tails under consideration by (4)–(5);
each summand is a shift of U with scalar endomorphisms, and
taking a syzygy preserves the count. The condition on those
tails is thick: besides bounded reduction, it is boundedness
of DA ⊗ᴸ_A R(M), which is unaffected by adding perfect
complexes in the reduction. Thus the cone still satisfies
the condition. Count zero gives the zero stable object by
(3). This proves membership in thick(U) by the lifted
triangle.

Finally, any object of 𝒞 has positive rate at most d:
its high reduced resolution is a minimal A-resolution,
with unchanged tops. This rules out the growth alternative
in §2, so both exactness conditions hold. The induction
therefore proves 𝒞=thick(U). Conversely outside 𝒞
the two exactness conditions cannot both hold, so (1)
does hold. This proves all equivalences in §1.

## 4. Identifying the category and its rigid objects

The graded stable maps from U to its shifts have dimension
one in degrees 0 and −1, and zero otherwise. We have
computed the positive degrees. For the negative ones take
a minimal complete resolution. Maps from its terms to U
give a complex with zero differentials since U is simple.
The negative terms are those of the minimal injective
resolution, with the first at index −1. Because Γ is
symmetric their multiplicities of the marked projective
are read on the socle, hence give dim Ext^j_Γ(U,U) at
index −1−j. This computes stable maps since the complete
resolution calculates stable Hom in every degree, by
cutting at a syzygy. It also gives k in degree zero.

For the enhancement, take the dg endomorphism algebra of
the complete resolution. Degree-zero maps modulo homotopy
are the stable maps, and likewise on shifts: a module map
lifts in one direction by projectivity and in the other by
injectivity, and the same comparison shows that changing
by a map through projectives gives a homotopy. Inside this
dg algebra keep just k times the unit in degree zero,
cycles in degree −1, all lower terms and no positive
terms. This is a subalgebra quasi-isomorphic to the original.
Projection onto its cohomology is a quasi-isomorphism as
well, by the two surviving degrees. The dg Yoneda functor
therefore gives the equivalence in §1: on U it gives the
free module, and full faithfulness and the image extend
from this generator by finite triangles and summands.

For clarity put R₀=k[ε]/(ε²), |ε|=−1, with zero differential.
The indecomposables of its perfect category have a simple
description. Up to shift they are the finite chains of free
generators in degrees

    0,2,…,2(b−1),

with differential taking each to ε times the next and
vanishing on the last. Indeed a finite cell complex reduces
by cancellation of unit entries to a minimal free one with
all differentials multiples of ε. A unit entry splits a
contractible pair by using the differential of the source
as a new target generator and eliminating its row. In the
minimal complex only the indicated jumps of two degrees
are possible and the square of the differential is automatic.
Thus one has a finite representation of an oriented line
in each parity. Its direct sum decomposition into intervals
follows by successively tracking images along the line,
choosing bases adapted to the nested images. Each interval
has degree-zero endomorphism ring k: its scalar at each
generator is the same, and ε cannot contribute in degree
zero between generators of the same parity. The identity
survives reduction modulo ε. The finite sums are already
closed under summands by the finite-dimensional endomorphism
rings and these indecomposable decompositions.

For b>1 the map taking the first generator to the last
and all others to zero gives a self-map in positive degree
2(b−1). It is a cocycle and survives modulo ε, whereas
any homotopy gives zero there. Hence only shifts of the
free module are indecomposable with zero positive self-Ext.
Two distinct shifts always have a positive map in one
direction by the identity. This proves the classification
in §1 in the stable category and therefore for the actual
projective-free modules. The stable scalar endomorphism
ring of each syzygy also shows absolute indecomposability:
maps through projectives are radical on it, and scalar
extension preserves the resulting nilpotent ideal with
quotient the extended field.
