# Two embeddings of the same module category and every subsequent deletion

Date: 2026-12-29T12:51:06+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use the [two torsion classes](2026-12-29-125106-two-torsion-classes-on-a-finite-deflation-closed-subcategory.md) for a finite deflation-closed
subcategory T with hull B, injectives I and T̄=T/[I]. Let q:T→T̄
be projection and σ:T→T̄ relative AR translation. The two restrictions

    mod T̄  ─q*→ mod T ←σ*─  mod T̄

are fully faithful exact. The first image F₁ is Serre and the
second W is wide. More precisely W=V∩L^⊥, for the torsion classes
L⊆V of defects with and without the left approximation condition.
Write F₀=mod T and identify the two images by

    Ψ : F₁ → W,            q* M ↦ σ* M.

There is no AR or projective hypothesis on B in this construction.

## Deletion is restriction of both embeddings

At one step use the relative costable category B/[I] retaining the
extensions killed by pullback from I. Use T₁=T̄ in that category
and its own hull B₁. Repeat on the new input, writing Tⱼ,Bⱼ,Iⱼ
for the objects at step j, starting at j=0. Use the quotient maps
to view mod Tⱼ as a Serre subcategory Fⱼ of mod T. Thus indecomposable
injectives of Bⱼ are precisely the vertices deleted at step j.

**Theorem.** At every step the two defect classes are the restrictions
of L,V to Fⱼ, and the equivalence of the two images is

    Ψ : Fⱼ₊₁ ≃ W ∩ Fⱼ.                                              (1)

In particular Fⱼ is just the domain of definition of Ψʲ inside
the original module category. No further hull calculations are
needed. In object terms Iⱼ₊₁ consists of the surviving summands
of σⱼ Iⱼ. This proves [the orbit description](2026-12-29-113619-recursion-by-restriction-of-the-defect-category.md#3-the-successive-injectives-inside-t)
even for inputs whose hull lacks projectives.

Indeed take one step. Since I is injective, pullback vanishing
from I alone makes its objects projective-injective for the
retained extensions. Deflations in the quotient between members
of T̄ lift up to isomorphism to such deflations between members
of T. The latter condition follows since I⊆T and the quotient
removes exactly I. In particular T̄ is deflation-closed there.
By the [defect calculation](2026-12-29-113619-recursion-by-restriction-of-the-defect-category.md#1-restricting-defects)
the new V is V ∩ F₁. The same holds for L since the left
approximation property is unchanged. An extension of a map
modulo I can be corrected by extending its error through an
injective. Thus W in the next category is W ∩ F₁. Indeed the
L-radical of a module vanishing on I still vanishes there.

For M in W ∩ F₁ write M as the defect of y→a→b with all three
terms in T. This conflation is retained and represents M also
downstairs. The inverse of Ψ takes M to the dual of the covariant
defect on T, viewed as a module zero on I. Downstairs the formula
is identical. Maps through I already extend along y→a, so these
defects agree, including the maps of defects by completing squares.
Thus Ψ⁻¹ on W ∩ F₁ is the inverse equivalence at the next step.
This proves (1) by induction. Equivalently the modules in mod T̄
whose pullback along σ vanishes on I are exactly those vanishing
on I₁. Testing on simple modules gives add σI=I₁. The identities
of restrictions also give σ₁ q≅q₁ σ by evaluation and Yoneda.
In particular the successive deletions remove the new summands in
I, σI, σ²I, …, with representatives chosen outside I.

## A single map on the lattice of torsion classes

Write tors A for the torsion classes in an abelian length category
A. Put

    R(U) = L ∗ Ψ(U ∩ F₁),                  U in tors F₀.

Use the [wide-interval theorem of Asai and Pfeifer](https://arxiv.org/abs/1905.01148v2)
(source lines 743–762).
For a wide interval [L,V] in a length category the operation
X↦L ∗ X identifies tors W with this interval. Its inverse is
intersection with W. Here the length category is mod T and the
wide property follows from the two embeddings. Restriction of
torsion classes to a Serre subcategory preserves nonempty joins
and meets and is surjective. Indeed joins are filtration closures
of unions, and all factors of an object in the Serre subcategory
remain there. Thus R is a lattice endomorphism
(for binary joins and meets) with image [L,V].

**Every image of Rʲ is a wide interval.** Its associated wide
subcategory is Ψʲ(Fⱼ), equivalent to mod Tⱼ. In particular the
number of simple types in the wide subcategory at step j is exactly
the size of the remaining input. The drops are the successive
boundary sizes in the matching proof.

To see this, write Lⱼ=L ∩ Fⱼ and Vⱼ=V ∩ Fⱼ. Each operation

    Rⱼ : tors Fⱼ₊₁ → tors Fⱼ,          X ↦ Lⱼ ∗ Ψ(X)

identifies its source with the interval [Lⱼ,Vⱼ] by (1). It commutes
with restriction one step further since Fⱼ₊₁ is Serre in Fⱼ and
Ψ⁻¹(Fⱼ₊₁ ∩ W)=Fⱼ₊₂. Hence for j>0,

    Rʲ(U) = R₀ R₁ ⋯ Rⱼ₋₁(U ∩ Fⱼ).

This gives an interval. For any nested subinterval [A,C] of the
source of Rᵢ, its image has intersection of upper endpoint with
the right perpendicular of the lower endpoint equal to
Ψ(C ∩ A^⊥). Indeed perpendicularity to Lᵢ forces membership in W,
where the remaining test is just against Ψ(A). Thus wide intervals
map to wide intervals, proving the assertion by iteration.

## Functorial finiteness in the first interval

If V is not functorially finite, **no** torsion class in [L,V]
is functorially finite. For any such U one has V=U ∗ Fac G,
where G is a projective generator of W. In fact W is generated by
ordinary quotients of G, and L⊆U⊆V. A finite generator for U would
give one for V by the [extension argument](2026-12-29-122346-the-two-parts-of-a-defect-and-one-sided-ar-translation.md#3-when-the-hull-has-projectives).

If V is functorially finite, so is L. In this case R₀ induces a
bijection on functorially finite torsion classes between its
source and [L,V]. For the forward direction use the same extension
argument with a generator in W of the internal torsion class.
For the reverse direction take a generator M of U∈[L,V] and
project to M/t_L M in W. Every surjection from a sum of M to a
member of W factors through the corresponding sum of these
quotients. This gives a generator in W of U ∩ W. The same applies
after every deletion by restriction of a finite generator, dividing
by the trace from the deleted vertices.

## The part that survives

Take d minimal with F_d=F_{d+1}. Then I_d=0. In B_d every
object X has a conflation X→0→ΣX with ΣX in T_d, since T_d is
deflation-closed. The identities

    B_d(X,Y) ≅ 𝔼(ΣX,Y) ≅ B_d(ΣX,ΣY)

show that Σ is fully faithful. Hence B_d has finite type, and Σ
permutes the indecomposable types. In particular B_d=T_d, and
every object is both an inflation source into zero and a deflation
target from zero. Here L_d=0, V_d=F_d and Ψ restricts to an
autoequivalence of F_d induced by AR translation in B_d. Indeed
one may apply the [enlargement theorem](2026-12-29-125106-enlarging-a-hereditary-extriangulated-structure.md) with the split
structure. Both boundaries of B_d are zero.

Consequently the images of the powers of R stabilize exactly
at d. Their final wide subcategory is the **Serre** subcategory
F_d itself. On this interval R acts by the preceding autoequivalence
under the identification with tors F_d, since restriction of R to
these vertices is Ψ. In particular the eventual image is a point
exactly when no vertices remain. This description also explains
why the matching recursion stops at the whole remaining category.
The vertices remaining are forced by zero in the final reduction,
which can differ from being forced by zero in the original category.
