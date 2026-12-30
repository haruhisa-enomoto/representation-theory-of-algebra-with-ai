# The coherent category inside a symmetric stable category and the ordinary syzygy formula

Date: 2026-12-16T14:13:12+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Over any field k take the [ordinary resolution Γ with marked vertices](2026-12-16-141033-two-finite-tests-on-the-vertices-of-an-algebra-of-finite-global-dimension.md).
Write e for the idempotent of the original algebra R=eΓe, put
A=Γ/ΓeΓ, and write S=DΓ⊗ᴸ_Γ− for Serre duality on the bounded
derived category of Γ. Recall that for every finite left A-module X

    S X ≃ F X[d],

naturally, viewed as Γ-complexes. Write h=d+1. Form the symmetric
algebra Δ=Γ⋉DΓ and inflate A-modules to Δ. Use Ω for minimal
syzygy and negative powers for minimal cosyzygy over Δ.

**Theorem.** One has Δ/ΔeΔ=A and, as ordinary modules,

    Ω^{h} X ≃ F X.                                                    (1)

This is natural on stable modules. For finite A-modules X,Y there
are identifications in all nonnegative degrees, writing the degree
uniquely as mh+l with m≥0 and 0≤l≤d,

    Ext^{mh+l}_Δ(X,Y) ≃ Ext^l_Γ(Fᵐ X,Y)
                       ≃ D Ext^{d−l}_Γ(Y,F^{m+1} X).                  (2)

One may also take Y any inflated finite Γ-module in (2). In
particular, for A-modules,

    Ext^{mh}_Δ(X,Y)     ≃ Hom_A(Fᵐ X,Y),
    D Ext^{mh+d}_Δ(X,Y) ≃ Hom_A(Y,F^{m+1} X).                          (3)

The [coherent category 𝓗](2026-12-16-111239-inverting-the-embedding-gives-a-noncommutative-projective-scheme.md) is equivalent to
the full subcategory of the stable category of Δ on objects Z
such that

    e Ω^{mh} Z = 0                       for every sufficiently large m,   (4)

using projective-free representatives. The equivalence takes the
degree twist Φ to Ω^h. It identifies short exact sequences with
the triangles between these objects, and the image is extension
closed. The only object also satisfying (4) in the negative
direction is zero. For a nonzero X in A-mod, Ω^{−mh}X is supported
on the omitted vertices precisely if X∈im Fᵐ.

In particular the category with the irrational rank, the absence
of simple objects and the stability condition of the original
construction has an ordinary syzygy interpretation. For a fixed
nonzero Z in it the dimension of Ω^n Z is bounded above and below
by positive constants times λ^{n/h}, n≥0. Its dimension vectors at
n=mh divided by λᵐ converge to its rank times a fixed nonzero vector.

## 1. The syzygy calculation

First eΓ is a faithful right Γ-module: it is R⊕M with the action
of the opposite endomorphism algebra. In DΓ the span of DΓ e Γ
is everything, since its annihilator under the evaluation pairing
is {x∈Γ:eΓ x=0}. Hence DΓ⊂ΔeΔ, proving the quotient assertion.

For the syzygy argument use internal weights zero and one on
the two summands of Δ. Denote inflation into weight j by J_j.
For a bounded Γ-complex U there is a triangle in the graded
derived category

    J₁(S U) → Δ⊗ᴸ_Γ U → J₀ U → J₁(S U)[1].

Indeed resolve by finite projectives and use the square-zero
extension. The middle term is perfect by finite global dimension.
Thus J₀X≃J₁(FX)[h] in the graded stable category. Here a bounded
complex over the self-injective algebra is viewed in its singular
category, identified with the stable category by a sufficiently
deep syzygy and inverse shift. This identification follows by
truncating a projective resolution and the full faithfulness of
stable maps on Gorenstein-projectives, also in the graded category.
See the [graded reflection calculation](2026-12-16-112708-reflection-of-a-complete-resolution-over-a-symmetric-algebra.md#1-the-degree-of-a-projective-generator)
for the other handedness. Forgetting the grading yields (1) stably.
No inflated module has a projective summand since DΓ acts nontrivially
on every indecomposable projective. Minimal syzygies and cosyzygies
are projective-free, so (1) holds ordinarily by Krull–Schmidt.
Moreover any composite between inflated modules through a
projective is zero: elements annihilated by DΓ in a free module
lie in its DΓ summand, killed by maps back to inflated modules.

For clarity, for an inflated target and m≥0 the same triangle
gives, in each internal weight j≥0,

    Ext^m_{gr Δ}(J₀ X,J_j Y) ≃ Hom_{D(Γ)}(Sʲ X,Y[m−j]).

The middle term of the triangle has maps to weight zero only.
Maps from complexes supported at strictly larger weights to the
target vanish by resolving with generators at least in that larger
weight. Iterating this argument gives the formula and zero at
all negative weights. Ordinary Ext is the direct sum over weights,
as seen on any graded projective resolution with finite terms.
Now Sʲ X≃FʲX[dj] and every FʲX has projective dimension at most
d. Exactly one weight can contribute in any nonnegative degree.
This proves (2) and (3) by Serre duality. In the identity at degree
zero ordinary and stable maps agree by the preceding argument.

## 2. The heart and its two directions

The inflation of A-mod is fully faithful in the stable category.
It is exact for the triangulated structure. The first extensions
are precisely those in A-mod by (2) and closure of the supported
modules in Γ-mod under extensions. In particular all triangles
with these ends are given by such sequences, and a pair of maps
of these objects extending to a triangle is a short exact sequence
under this identification.

At stage m of the direct limit along F, send X to Ω^{−mh} X.
The stable identifications in (1) identify successive functors
along the transition. All maps and all triples in the increasing
union are computed at a common stage. This proves the equivalence
with 𝓗, including extension closure. The union is exactly (4)
since annihilation by e means inflation from A, and the next
h syzygies again give such an inflation. For X in the original
stage, a negative power is supported iff it is such a module Y,
equivalently iff X≃FᵐY by (1) and the ordinary isomorphisms of
projective-free representatives. Every nontrivial preimage step
strictly decreases dimension, by positivity of the multiplicities.
This proves the negative assertion also after moving an arbitrary
object of the union to the original stage.

Finally on writing Z=Ω^{−ah}X with X supported, the dimension
vectors in (4) are T₀^{m−a} dimvec X on the omitted vertices for
m≥a. With the positive right Perron vector normalized by the
positive left rank ρ taking value one on it, their limit after
division by λᵐ is that right vector times λ^{−a}ρ(X), the
rank in 𝓗. Intermediate syzygies have dimensions bounded by
a constant multiple of the previous one, by projective covers,
and the same bound backward by injective envelopes. This proves
the two-sided estimate for all positive degrees.

## 3. Reading ordinary Ext series

In particular take X=S_t the simple used in the [automaton
realization](2026-12-16-134942-reading-a-finite-automaton-by-ordinary-first-extensions.md), and Y=L_ξ the brick there.
The integer sequence in formula (1) of that note is precisely

    dim Ext^{mh+d}_Δ(S_t,L_ξ).

Both modules now belong to a single ordinary symmetric algebra.
Thus the [parameter test for transcendental leading coefficients](2026-12-16-135410-a-linear-family-in-which-algebraic-parameters-give-transcendental-growth-constants.md)
works with ordinary cohomological degrees in this arithmetic
progression. At every exceptional parameter even the **full**
ordinary Ext series fails to be rational: extracting every h-th
coefficient from a rational series gives a rational series by
the linear recurrence or finite matrix formula. The other
residue classes are given by (2), and no converse rationality
conclusion for the full series is needed here.
