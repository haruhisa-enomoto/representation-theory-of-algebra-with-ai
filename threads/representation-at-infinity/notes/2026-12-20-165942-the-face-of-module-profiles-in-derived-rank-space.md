# The face of module profiles in derived rank space

Date: 2026-12-20T16:59:42+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over a field k. Use left
modules, cochain complexes and T=per A=Kᵇ(proj A) inside
D=Dᵇ(mod A). Write |Z|=Σ_i dim_k Hⁱ Z. For 0≠Z∈D set

    r_Z(P) = Σ_j hom_D(P,Z[j]) / |Z|,              P∈T.

Let Cᵈ(A) be the pointwise closure of these profiles. Allow all
bounded complexes. Let ∂ᵈ(A) use only indecomposable complexes
escaping every finite list **up to shift**. For ordinary modules
write C(A), ∂(A) as in the [Hom profile construction](./2026-12-20-145434-translation-on-limits-of-hom-dimensions.md).

**Theorem.** There is a continuous affine retraction onto the
ordinary module profiles inside Cᵈ(A). It takes r_Z to the
profile of ⊕_i Hⁱ Z. On every perfect test the retracted
profile is the greatest among profiles with that same ordinary
part. Its image is a closed face. For an actual bounded complex
membership in this face is equivalent to formality, that is,
being a direct sum of shifts of modules.

For the category of coherent tests at a point on this face
there are exact functorial filtrations by degree. Each degree
is a Serre subcategory equivalent to the ordinary category of
tests at the corresponding module profile. Objects have only
finitely many nonzero factors. The filtration concerns objects
in the quotient category, including their maps, even though
the derived ranks themselves forget the origin of the shift.

## 1. Rank functions and coherent tests

We use the rank functions of [Chuang–Lazarev](https://arxiv.org/abs/2101.01248v2),
Rank_paper_corrected.tex lines 553–584, with the variance chosen
for left modules. They give restriction to the projectives and
the extension formula for Sylvester ranks via infinity-periodic
ranks. Here we compare ordinary, shift-invariant ranks on all
perfect complexes. For passage to additive sizes see
[Conde–Gorsky–Marks–Zvonareva](https://arxiv.org/abs/2209.00898v2),
rank_functions.tex lines 304–315 and 865–890, applied to the
opposite triangulated category.

Write F_T for the coherent covariant k-linear functors on T
and B_P=Hom_D(P,−). The category is abelian by weak cokernels
from triangles. A presentation by representables extends a test
to all Z∈D by the same cokernel. Evaluation there is exact:
a triangle completing the map gives a projective resolution by
the long sequence of representables, which remains exact upon
evaluation at Z away from its final cokernel. Thus all the
higher left derived functors of this evaluation vanish. In
particular the extension is functorial. Denote the size on G by

    r_Z[G] = Σ_j dim G(Z[j]) / |Z|.

The sum is finite. The size is additive on short exact sequences
and invariant under shift. Each size is a linear combination of
finitely many perfect test values. Indeed in a triangle P→Q→R→
the total rank of B_Q→B_P divided by |Z| is

    (r_Z(P)+r_Z(Q)−r_Z(R))/2,

by exactness and shift. Use this on a presentation. The same
formula holds for an arbitrary shift-invariant additive size,
by applying it to the images in that long exact sequence.

Coordinates are bounded by the triangle inequality using any
bounded projective representative of P. For example each term
is a summand of a finite free module and evaluation on A has
size one. Hence Cᵈ(A) is compact and is convex by taking direct
sums with repetitions. All formulas pass to limits. A k-linear
triangle equivalence of bounded derived categories gives a
projective homeomorphism on these sets, preserving ∂ᵈ and the
test categories up to a common change of size. It preserves
perfects: these are the objects with Hom into all shifts of each
bounded target supported at finitely many degrees, as is seen
by testing a minimal projective resolution against the sum of
the simples. The change of size is evaluation on the inverse
image of the new projective generator and is bounded above
and away from zero by generation of perfects on both sides.

## 2. Extension and retraction

Write F_A for ordinary coherent tests on finite modules. There
are exact functors

    j_i:F_A→F_T,     G ↦ G∘Hⁱ,
    s_i:F_T→F_A,     F ↦ (X ↦ F(X[−i])).

Indeed Hⁱ is represented by A[−i], and Hom into Hⁱ from a
finite module is a kernel on copies of Hⁱ. For s_i the restriction
of a representable is cohomology of a finite complex of ordinary
representables, and presentations suffice. We have s_i j_i=1
and s_i j_l=0 if i≠l. For each F only finitely many s_i F
are nonzero by a presentation.

Define for sizes

    e_A(h)[F] = Σ_i h[s_i F],           p_A(r)[G]=r[j₀G].

They are continuous affine and p_A e_A=1. On actual objects
e_A(h_X)=r_X and p_A(r_Z)=h_{⊕ Hⁱ Z}. Hence they have the
claimed domains and images on closures. In particular the
ordinary coordinates are recovered by finite formulas. For
a module presentation P₁→P₀→M→0 and P its two-term complex
in degrees −1,0,

    2 p_A(r)(M) = r(P) + r(P₀) − r(P₁).

For any P the truncation filtration of Z and the triangle
inequality give

    r(P) ≤ e_A p_A(r)(P).                                             (1)

This proves greatestness and the face assertion by simultaneous
equality. Equivalently use the spectral sequence of the bounded
projective test against Z. For a fixed P equality means that
no total dimension is lost to the differentials after the
cohomology of Z has been taken and the resulting horizontal
cohomology computed.

For an actual Z equality for all P forces every Postnikov
connecting map to vanish. Indeed applying the inequalities along
the cohomology truncations shows that the maps out of each layer
into the shifted earlier truncation are killed by Hom(P,−)
for every perfect P, in all degrees. A nonzero map between
bounded finite complexes is detected from a perfect complex:
take a bounded-above finite projective resolution of the source
and a sufficiently long brutal truncation from below. The
cone of its map to the source lies in degrees strictly below
the cohomology of the target, so has no maps to that target.
Thus restriction on the given Hom space is injective. This
argument has no global dimension hypothesis. Splitting proves
formality and the converse follows from additivity.

## 3. The degree filtration

Fix r=e_A(h). Let Dᵈ_r be F_T modulo its Serre subcategory of
zero-size tests. The functors j_i,s_i induce exact functors
between D_h and Dᵈ_r since r[F]=Σ_i h[s_i F]. The s_i are jointly
faithful by testing images. The j_i are fully faithful: they
have s_i as a left inverse and all other s_l vanish on them.
Moreover the essential image of j_i is closed under subquotients.
For a subobject of j_i G take its s_i-image in G and apply j_i.
The two subobjects coincide since their intersection gives that
same s_i-image and all other restrictions vanish. Quotients
follow by exactness.

Every object has an increasing filtration with successive
factors in the j_i images in increasing order of i. To see
this for B_P use the brutal truncations P_{≤i}, quotient
complexes of a bounded projective representative. Take

    F_i = im(B_{P_{≤i}}→B_P).

Then F_i/F_{i−1} is a subquotient of B_{Pⁱ[−i]} by the triangle
with the single term in degree i. This last representable
belongs to the image of j_i. Arbitrary tests are quotients
of representables. Exactness of s_i identifies the i-th
factor with j_i s_i F. In particular the image of j_i is
exactly the category where all restrictions outside degree i
vanish. It is Serre.

The subobject F_i is characterized by having no degrees >i,
with the quotient having no degrees ≤i. There are no maps
between the two disjoint support ranges, by joint faithfulness.
This proves uniqueness and functoriality. The filtration and
all its graded functors are exact by applying the s_i. In
particular the ordered Grothendieck group is the direct sum
of the ordered groups of the layers with componentwise cone.
No splitting of the object into its layers is assumed.

## 4. Greatestness among abstract ranks

For clarity the ordered assertion (1) and face result also
hold for all normalized shift-invariant nonnegative additive
sizes on F_T, with the ordinary side now all normalized
nonnegative additive sizes on F_A. Finite approximation is
not needed for this assertion. Here are details of the bound.
Already in F_T the successive subquotient F_i/F_{i−1} above is
a subquotient of j_i s_i B_P. In fact it is a quotient of
the image of B_{P_{≤i}}→B_{Pⁱ[−i]}. This image lies in the
kernel of the map induced by the preceding differential
d^(i−1) on degree-i cohomology, since a chain map on P_{≤i}
kills that composite on cohomology. The image contains the
maps induced by dⁱ from Hom(P^(i+1),Hⁱ(−)). Each such map
lifts by using only its degree-i component on P_{≤i}, and
its extension to P is null-homotopic by that same factorization
through dⁱ. Thus F_i/F_{i−1} is a subquotient of the stated
kernel modulo this latter image, precisely j_i s_i B_P.
All assertions can be checked pointwise on complexes of
projectives, lifting maps to cycles by projectivity. Summing
sizes proves (1). The degree filtration proof for r=e_A(h)
works unchanged in this generality.
