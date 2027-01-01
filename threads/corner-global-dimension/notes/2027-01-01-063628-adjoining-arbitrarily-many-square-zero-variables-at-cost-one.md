# Adjoining arbitrarily many square-zero variables at a cost of one each

Date: 2027-01-01T06:36:28+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Write Tₘ=k[x]/xᵐ and S=T₂^{⊗h} over an arbitrary field k, h≥1.
We give a tensor product criterion that saves one from the sum
of the two generator bounds, independently of h.

Let A be self-injective with a generator U, F=End_A(U) and
gl.dim F≤g, where g≥2. Suppose there is a right F-module V with

    Ext_Fᵍ(DF,F) ∈ add V,         Ext_Fⁱ(V,F)=0 for i<g,
    pd_{End_F(V)} Hom_F(V,N) ≤ g−1   for every right F-module N.       (1)

Here DF is a left module in the first Ext. Then

    rep.dim (A⊗S) ≤ g+h.                                               (2)

For example let A be a tensor product of r≥1 separate powers T_{mᵢ}.
If the tensor product B of the preprojective algebras of types
A_{mᵢ−1} has representation dimension at most 2r+1, then

    rep.dim (A⊗S) ≤ 2r+h.

This follows from (1) with g=2r, using the rectangle generator
and a generator-cogenerator V of B. Indeed the grade and top Ext
conditions are in the
[transpose argument](2027-01-01-050256-removing-the-highest-projective-dimension-using-the-transpose.md#a-tensor-product-consequence),
and maps from V into N land in the submodule annihilated by the
kernel of F→B. An injective copresentation there gives the required
second-syzygy bound. In particular the assertion applies for all
mᵢ≤5 by
[the finite cases](2027-01-01-045437-resolving-by-transposes-over-stable-auslander-algebras.md#the-exponents-four-and-five),
taking tensor products of additive generators over the prime
field. This proves, for instance, the exact value h+4 for the
corner, generator and representation dimensions of

    T₄⊗T₄⊗T₂^{⊗h},   T₄⊗T₅⊗T₂^{⊗h},   T₅⊗T₅⊗T₂^{⊗h}.

For the first algebra this includes the abelian 2-group
C₄×C₄×C₂ʰ in characteristic two. The lower bound in these examples
is the
[grid transfer](2027-01-01-031506-products-of-chains-give-extra-oppermann-parameters-on-complete-intersections.md)
with the two long coordinates. Their grid has a detected parameter product of degree
one by the
[reciprocal-sum criterion](2027-01-01-032516-a-reciprocal-sum-suffices-for-the-top-grid-dimension.md)
and the chains belonging to the square-zero coordinates have a
single point.

## The top Ext for the ADR algebra

Write J for the radical of S, l=h+1, Sₐ for the homogeneous
degree-a component, and

    Uᵢ=S/Jⁱ      (1≤i≤l),         U₀=0,
    E=End_S(⊕Uᵢ),                 C=Ext_Eˡ(DE,E).

Here DE is a **right** E-module and C a left E-module, so we
will use the dual generator over S when applying the transpose
argument. We prove

    gl.dim E ≤ l,            Ext_Eⁱ(C,E)=0 for i<l,
    End_E(C) is split directed on h vertices.                        (3)

In fact its entries along the upper triangle are S_{j−i} with
composition by multiplication, up to reversing the order.

Use H=Hom_S(⊕Uᵢ,−), H′=Hom_S(−,⊕Uᵢ). Every S-module without
projective summands is killed by Jʰ, since a cyclic submodule on
which the one-dimensional socle acts nontrivially is free and
splits. For a module X killed by Jᵗ, take a right approximation by
the Uᵢ for i≤t, using a basis of X/(0:J^{t−1}) for the copies of
Uₜ and enough maps from the shorter modules. This suffices also
for the longer modules since maps from them factor through Uₜ.
The kernel is killed by J^{t−1}: on the Uₜ copies its projection
lies in their radicals. Thus pd HX≤h−1, stopping at t=1.
Every second syzygy is an HX by taking kernels between the
representables, proving the global dimension bound.

We use linear free resolutions of Jⁱ, normalizing generators to
degree zero. They exist for every i≥1. Indeed k has a linear
resolution by tensoring the periodic resolutions of the one-variable
simple modules. From 0→J^{i+1}→Jⁱ→Sᵢ→0 the long exact sequence
of Tor against k shows by induction an upper bound i+1+t on
generator degrees in homological position t for the unshifted
J^{i+1}. The lower bound follows from minimality. Write Vₜ for
the generator space in position t in the resolution of Jⁱ, for
a fixed 1≤i≤h. Differential entries are linear forms.

The right indecomposable injective DH′Uᵢ has a projective
presentation obtained by applying H to a free presentation of Uᵢ,
by symmetry of S. Its second syzygy is H(Ω Jⁱ). A projective
resolution of this last module has successive terms

    H(U_{h+1−t}⊗Vₜ),          1≤t≤h,

using the linear differentials. More precisely the terminal map
toward Ω Jⁱ uses the free cover at position one. At stage t one
uses Ωᵗ Jⁱ truncated to degrees strictly less than h+1−t,
normalizing its generators to degree zero. In Ωᵗ Jⁱ, a submodule
of a graded free module with generators in ambient degree one,
the elements killed by Jᵃ are exactly the terms of degrees ≥h−a
in this normalization. This follows by the perfect multiplication
pairings Sᵦ⊗S_{h−b}→Sₕ on the ambient free module. The same argument
with the last retained ambient degree gives after truncation the
terms of degrees ≥h+1−t−a. Consequently every map from a Uₐ lifts
through the indicated truncated cover by lifting the generator in
those degrees. Its kernel is the next truncated syzygy by linearity,
and the final cover is an isomorphism. This proves exactness on H.

Put Pⱼ=H′Uⱼ, and define the left E-modules Δⱼ by

    0 → P_{j−1} → Pⱼ → Δⱼ → 0

using the natural projection Uⱼ→U_{j−1}. At vertex p the space
of Δⱼ is S_{p−j}, interpreted as zero for negative indices.
In particular the maps along inclusions given by degree-one
multiplications act by the same multiplications, and the
projections act by zero. This follows by evaluating the image
of 1 in all the cyclic targets.

Applying E-duality to the preceding resolution, the summand Cᵢ
of C corresponding to Uᵢ is the cokernel of

    Δ₂⊗V_{h−1}* → Δ₁⊗Vₕ*,

where * denotes vector-space duality. When h=1 the penultimate
term of the full resolution uses U_l⊗V₀ and gives the same
formula. The replacement of P₂ by Δ₂ uses that all linear
multiplications U₁→U₂ are killed by projection to U₁.
There is a resolution of Cᵢ with terms

    Δ_{t+1}⊗V_{h−t}*,       0≤t≤h,                                  (4)

using the transposes of the same linear maps. Indeed these are
the indicated portions of the graded S-dual of the free resolution
of Jⁱ, at the degrees retained by vertices 1 through l. Exactness
at intermediate terms follows by injectivity of S. At the leftmost
term, present only at vertex l, the constants in the free dual
of the cover inject under the next differential: a nonzero
constant there vanishing on the kernel would give an epimorphism
Jⁱ→S. This proves (4). The missing injective corresponding to
U_l is projective.

## Grade and the endomorphisms

Lift (4) to the two rows of P's defining the Δ's, with horizontal
maps given by the same multiplications. These commute with the
vertical projections in the cyclic modules. The horizontal
composites vanish by the linear resolution, so the total complex
with the usual signs is a projective resolution of Cᵢ. After
applying E-duality, first take vertical cohomology. In column t
the underlying vertical map, apart from the factor V_{h−t}, is

    H U_{t+1} → H Uₜ.

The kernel is H(k⊗Sₜ) and the cokernel at vertex p is S_{t−p}.
The latter follows by taking the maps to Uₜ modulo those lifting
to U_{t+1}. On both rows the remaining maps use multiplication
by the same linear forms. Thus at vertex p the degree-zero row is

    Sₜ⊗V_{h−t},           0≤t≤h,

and the degree-one row is S_{t−p}⊗V_{h−t}. The first is the
degree-h strand of the normalized resolution of Jⁱ, hence exact
even at t=h since Jⁱ ends in normalized degree h−i<h. The second
is the degree-(h−p) strand, exact except possibly at t=h.
This proves the required grade h+1.

To identify End_E(C), view (4) as a graded S-module calculation
with vertex p in degree p−1. Then Cᵢ is the h-th graded cosyzygy
of D(Jⁱ), after normalizing Jⁱ as above and translating the result
by 2h degrees. Indeed dualize the graded free resolution by
k-duality, identifying each DS with a translated S by the socle
pairing. The cokernel after the term with label Vₕ* is this
cosyzygy. Translating to put its generators in degree zero gives
exactly (4), since in the displayed range the free modules
contribute the indicated spaces. More explicitly the free term
Vₜ* starts in degree −h−t before translation, so the common
translation is by 2h when reading these free terms. The result
has no component at degree h because it embeds into the next
free term, whose top is in degree −1 after translation.

For precision, before translation D(Jⁱ) is supported in
[i−h,0]. In that normalization the common translation of its
h-th cosyzygy to the grading just used is by 2h. Both the
original family and the translated family are thus each
supported in a common interval of width less than h. In such
an interval no nonzero graded map between the modules factors
through a graded projective: a free summand receiving a nonzero
map must have its socle in the interval and one sending a
nonzero map must have its top there. The stable autoequivalence
of graded cosyzygy therefore identifies the two ordinary graded
endomorphism algebras. These graded endomorphisms of the Cᵢ are
exactly their E-endomorphisms since the degree-one multiplications
and projections generate all the cyclic maps and projections
act by zero.

Finally D(Jⁱ) is U_{l−i} with its socle in degree zero by
the perfect pairings. Graded maps from a length-a quotient
to a length-b quotient, both so placed, have image of 1 in
S_{b−a}. All such images work. This proves the description of
End_E(C) and finishes (3).

## The product

Use the generator U⊗D(⊕Uᵢ) of A⊗S, now with U the A-generator
from (1). Its endomorphism algebra is F⊗Eᵒᵖ, of global dimension
at most g+h+1 since E is split. The top Ext in that degree is
the tensor product of the two top Ext modules by tensoring the
resolutions. Thus V⊗C contains it up to additive closure and
has grade at least g+h+1 by (1) and (3).

Write Λ=End_F(V), L=End_E(C). For any right F⊗Eᵒᵖ-module N,
the right Λ⊗L-module Hom(V⊗C,N) has projective dimension at
most g−1 on restriction to Λ by tensor-Hom adjunction and (1).
Its projective dimension over Λ⊗L is therefore at most
g−1+h−1. Indeed use the relative bar resolution for L over its
diagonal idempotent algebra. The normalized terms use strict
chains between its h vertices, so stop at length h−1 and are
induced from components over Λ. Alternatively resolve such a
diagram by its vertex modules tensored with vertex projectives,
then repeat on the kernel, whose first possible vertex increases
at each step. Applying (1) of the
[transpose argument](2027-01-01-050256-removing-the-highest-projective-dimension-using-the-transpose.md)
now gives (2). If a generator bound used above is not sharp
and the initial endomorphism algebra already has global dimension
≤g+h, no enlargement is needed.
