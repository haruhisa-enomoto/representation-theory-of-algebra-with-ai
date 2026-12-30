# A padded equation already forces infinite third extensions in the five levels

Date: 2026-12-16T18:06:09+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Use the original [five levels](2026-12-12-gorenstein-symmetry-simplified-proof.md#part-1-the-ordinary-algebra-and-its-self-embedding)
with the intermediate names for binary operations allowed there.
In one of the final auxiliary sums name the summands before
taking the sum. No change to the quiver or the types of laws is
required. In particular there is no additional socle arrow.

**Theorem.** Let 𝓗 be the union of the finite module categories
under the ordinary embedding F and λ its Perron eigenvalue. For
every field and every pair of nonzero objects X,Y of 𝓗,

    dimₖ Ext³_𝓗(X,Y) = ℵ₀.

All lower Ext spaces are finite-dimensional. If X,Y are presented
at a common stage, the dimensions contributed by the next m stages
and even by the m-th stage alone, modulo all earlier contributions,
are of order λ^{2m}. Thus realization in the proper union has
infinite-dimensional kernel on **every** such third extension
space. It can already miss maps in degree two.

The ordinary predecessor ring E is FP₃ and fails FP₄ as a
bimodule. In particular it is not smooth. Its first negative-direction
Novikov homology is in degree four and has at least continuum
dimension. Moreover for **every** four-term periodic partial
diagonal P of E, of any positive period, H₂ P is a nonzero
finite-length E-bimodule which is not finitely presented. This
applies in particular to degree −1 of the derived predecessor
ring of a fully faithful lift through degree three.

The mechanism is a difference between the lengths of two words
that express the same operation on every image. A padded equation
has room to overlap another copy of itself, even with a matrix
unit between them. All images satisfy the shorter equation too.
Its first variation detects a third extension through this overlap.

## 1. A pair of variations

Let y be an additional **variable** letter for a terminal sum
giving one of the auxiliary paths l or r. In the list of line
laws the only occurrences of y as a letter are its slide and its
own defining equation. In particular

* the expression g₁(y) in its own definition uses the tag, via
  two constant letters followed by G₁,
* the tests reading this equation use numerical tables and
  interval letters, and
* the support and commutation requirements on other families
  are not placed on these terminal letters.

These facts are also visible in the manuscript
at blob 11404ec4e6920edeb5be5e63d2121afd02d97a41,
lines 3453–3478, 3537–3550 and 3680–3728. The number of binary
names used to form these final sums is bounded independently of
the size parameter. More generally all we need is a terminal
definition y=Φ of length d≤5 before the final padding, with
d≥1, taking d=2 for the indicated sum. Write, in composition
order with u the sliding letter,

    c = y u^{d−1} − Φ_d,                 f = c u^{6−d},

where Φ_d includes the right padding to length d. Thus f is
a displayed structural relation at every placement. At every
placement c acts by zero on every F-image, since it has positive
length and kills the extra blocks, and u acts by the identity on
the common block. We work in the free quiver until taking the
indicated reductions.

Write M=FX, N=FY and L=FZ for three finite images. Denote by
M°,N°,L° their common blocks on the line, for instance M°=H⊗X
where X here includes all the label spaces. Take linear maps

    B:M°→L°,               D:L°→N°,                  D B=0.

Define a variation δ_B from M to L by varying the arrow y on
every step by B in the common block, leaving all other entries
unchanged. On paths use the product rule

    δ_B(l w) = L(l) δ_B(w) + δ_B(l) M(w).

Use δ_D similarly from L to N. For a relation symbol s with
polynomial f_s put h_B(s)=δ_B(f_s). This vanishes on all symbols
except those for f, where it is B on the common block, zero
elsewhere. Indeed the slide gives successive differences and
the laws on the external extra rows and columns still vanish.
The same holds for D.

## 2. A third class from the two variations

Let Q₂ be the relation projective in the presentation resolution
of A as a bimodule and V the kernel of its differential. Define
a **linear** map on Q₂ by

    β( l̄ s w̄ ) = δ_D(l) h_B(s) M(w),                                  (1)

with bars denoting reduction from the free paths. This is well
defined. Only the lift of the left coefficient needs checking.
For a change by l₁ f_t l₂ the difference is

    N(l₁) h_D(t) L(l₂) h_B(s) M(w).

For a nonzero term, s and t would both have to occupy six-step
intervals on the line. There are exactly twelve steps. A path
between those intervals can therefore only be scalar at their
common endpoint. The term vanishes by D B=0.

On V the map β is a **bimodule** map. The extra term for
multiplication on the left by a path p is

    δ_D(p) ∑ L(l) h_B(s) M(w),

with the sum over a presentation of the element of V. This sum
vanishes because the assignment h_B is the variation of arrows,
hence factors through the differential Q₂→Q₁ by the product
rule. Right linearity holds throughout. Dimension shift gives
a class via

    Ext³_A(M,N) = Hom_{Aᵉ}(V,Homₖ(M,N)) / res Hom_{Aᵉ}(Q₂,Homₖ(M,N)).

Here is a single identity on which to evaluate these classes.
Choose a constant step letter a acting by the position unit
E₂₁ on one fixed k^m factor of H. Compare

    c a f = c a c u^{6−d}      and      f a c = c u^{6−d} a c.

These have length d+7≤12. On the interval starting at 0 move
u^{6−d} left through the inner c and a by slides. Write s₁,s₂
for the symbols of the two placements of f. Thus

    v = c a s₁ − s₂ a c − (slide multiples)

is an identity, and each slide multiple has c as an
outer left factor. Reducing both coefficients gives v∈V. Since
it is internal to the line, it lies in the closed submodule J of
[the reduced comparison](2026-12-12-gorenstein-symmetry-simplified-proof.md#closing-the-identities).
Every bimodule map on Q₂ gives value zero on v, by N(c)=M(c)=0.
But (1) gives on the common block

    β(v) = D L(a) B.                                                    (2)

Indeed all slide variation values are zero, and δ_D(c a) on that
block is D L(a).

Consequently evaluation on v, projected to the common blocks,
is a surjection

    Ext³_A(M,N) → Homₖ(M°,N°).                                         (3)

Take Z of total dimension m dimₖ X, for instance a sum of
simples. Choose B identifying M° with the slice of L° at index 1
in the selected position. Then L(a) B identifies it with the
disjoint slice at index 2. Take D to be zero on slice 1, arbitrary
on slice 2. This proves (3) over any field.

## 3. The new maps persist

We use [the survival test, §1](2026-12-16-173843-one-socle-arrow-makes-every-third-yoneda-space-infinite.md#1-a-general-test-for-surviving-third-extensions).
Nonzero evaluation in (3) obstructs extension to Q₂ even after
restriction to J, so survives every subsequent application of F.
On the other hand **all previous classes** have evaluation zero.
The representative for applying F in that test is obtained by
substituting the coefficients and then applying the comparison
on the symbols. Every symbol of v is structural. Its comparison
is literally zero by [the original substitution](2026-12-12-gorenstein-symmetry-simplified-proof.md#free-quiver-and-relations).
This argument applies to any representative of the previous
class since evaluation already vanishes on boundaries.

Write I_j for the image in the heart from the j-th common stage
starting with X,Y at stage zero. Subtract any older representative
before using the survival test. We get for j≥1

    dim I_j/I_{j−1} ≥ (dim H)² (dim F^{j−1}X) (dim F^{j−1}Y).

The bar complex gives an upper bound on dim I_j by a fixed
constant times (dim F^j X)(dim F^j Y). Perron growth and finite
descent of Yoneda diagrams prove the assertion. The lower groups
are finite by the proper lift and injectivity of the canonical
second extension map of a heart. For the strict failure of
surjectivity see [the backward maps](2026-12-16-172023-backward-maps-are-forced-and-the-ordinary-diagonal-needs-at-least-four-steps.md).

## 4. A finite-length obstruction to finite presentation

Apply [the partial resolution criterion](2026-12-16-170833-yoneda-finiteness-partial-diagonals-and-the-two-novikov-directions.md)
and [the first Novikov degree](2026-12-16-173631-the-first-infinite-yoneda-degree-and-the-first-novikov-homology.md) to get the
assertions on FP and completion. For the last assertion use
[periodic partial diagonals](2026-12-16-172423-a-fully-faithful-lift-through-degree-three-is-a-periodic-partial-diagonal.md). Take projectives P_i
finite in degrees 0,…,3, with H₀=E and H₁=0. Both H₂ and H₃
have finite length as E-bimodules by [equivariant descent](2026-12-16-174806-correspondences-and-matrix-product-operators-on-closed-paths.md)
and [finite length on restriction](2026-12-16-175435-forgetting-the-return-preserves-finite-length-and-a-trace-gcd-counts-the-summands.md), applied to
the power given by the period. The ring E is unchanged by this
cofinal passage.

Now K=ker(P₂→P₁) is a third syzygy of E, so finitely generated
but not finitely presented by FP₃ and failure of FP₄. Equivalently
one can apply Schanuel's lemma to compare any two such beginnings
of a resolution. Yet im(P₃→P₂)=P₃/H₃ is finitely presented since
H₃ is finitely generated. If H₂ were finitely presented, so would
be K, by closure of finitely presented modules under extensions.
This proves the assertion. The identification with H^{−1} of
the derived predecessor ring is (7) in the periodic criterion.
