# Two cubic and two square-zero variables

Date: 2027-01-01T06:11:24+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Over any field let Tᵢ=k[x]/xⁱ. Then R=T₃⊗T₃⊗T₂⊗T₂ satisfies

    c.gldim R = gen.dim R = rep.dim R = 5.

More generally the following construction gives the bound
five for representation dimension of T₃⊗T₃⊗S whenever S is
self-injective with separable semisimple quotient and radical
cube zero. We obtain a chain of proper generators over the
two-variable algebra D=T₃⊗T₃.

## Matching the two descriptions

First allow D=Tₘ⊗Tₙ with arbitrary m,n≥2. Use U,E,B as in
[the generator quotient](2027-01-01-055713-the-derived-category-description-of-a-generator-quotient.md)
and write P(X) for the corresponding object in 𝒞. Write
Y_D(M) for the module lift in the
[two-functor enlargement](2027-01-01-052723-two-cubic-variables-and-one-square-zero-variable.md).
Thus H⁰P(X)=QX and P(Y_D(M))=Y(M), a degree-zero stalk.
Put FX=Q(Ω_D X) as in the enlargement.

There is a fixed equivalence Θ of mod B with

    H¹P(X) ≅ Θ(FX)                                                (1)

naturally in X. In fact write T¹X=Ext_E¹(HX,E) as a left
B-module, H=Hom_D(U,−). By (3) of the generator quotient,
derived duality and grade four give

    H¹P(X) ≅ Ext_E⁴(T¹X,E).

Indeed in the reverse of (3) the only cohomology contributing
in that degree is T¹X. Ext_E⁴(−,E) is a duality on B-modules:
the derived dual is concentrated in degree four, its value
there is supported on B, and biduality gives the inverse.
For the support assertion, the projective at a boundary
vertex has injective dimension at most two over E, since
one tensor factor is injective and the other has injective
dimension at most two.

On the other hand FX is the ordinary vector-space dual of
T¹X twisted by reflection of both coordinates. To spell
this out, the duality of cyclic lengths identifies T¹X with
Q(Xᵛ) under the anti-isomorphism reversing the inclusion
and projection arrows. The quotient description (2) of the
two-functor enlargement, on dualizing, has components

    (xⁱX ∩ yʲX)/xⁱyʲX,

whereas FX has the complementary exponents m−i,n−j by the
same calculation there. In Q the inclusion i→i+1 acts
contravariantly by multiplication by x, and the projection by
inclusion of kernels. Indeed on the presenting cyclic modules
D/(xⁱyʲ) the inclusion lifts by x and the projection by the
identity, as in [the three-cosyzygy calculation](2027-01-01-053310-three-cosyzygies-in-the-stable-auslander-tensor-product.md#computing-q-after-one-cosyzygy).
The same actions on the complementary intersection quotients
for FX follow by multiplying, or retaining, the decomposition
in the free module used to prove that description. Thus duality
together with reflection, which interchanges the two arrows,
identifies also their actions. The other coordinate is
identical. This proves (1).

It follows that P(Ω_D⁻¹ Y_D(M)) is, up to degree-zero stalks,
the universal two-term object T(ΘM) of
[the two-degree resolution](2027-01-01-060936-resolving-complexes-supported-on-the-stable-auslander-quotient.md).
Indeed both represent Hom_B(ΘM,H¹P(−)) modulo degree-zero
stalks. For T this is (4) of the generator quotient. For the
shifted lift, shift maps to maps Y_D(M)→Ω_D X and use (1) of
the two-functor enlargement. The kernel consists of maps
through Ω_D⁻¹U and projectives, which have degree-zero
images under P. Conversely every map through a lift of a
degree-zero stalk is killed, by (1). Apply Yoneda and correct
the resulting retractions by adjoining finitely many stalks.

## Three successive generators

Now m=n=3. Take V over B as in
[the two-cycle generator](2027-01-01-061036-a-generator-for-the-tensor-product-of-two-radical-square-zero-two-cycles.md).
Set V₀=Θ⁻¹V and

    G₀ = U ⊕ Y_D(V₀).

By the two-functor enlargement its endomorphism global
dimension is at most three. By the finite-list assertion
there choose a generator V₁ over B, again of endomorphism
global dimension at most three, containing V₀ and Q(Ω_D⁻¹G₀)
up to additive closure. Then

    G₁ = U ⊕ Y_D(V₁) ⊕ Ω_D⁻¹ G₀

has endomorphism global dimension at most four by that
enlargement.

We claim there is a third generator G₂ containing G₁ and
Ω_D⁻¹G₁ up to additive closure, with endomorphism global
dimension at most five. Shift the desired inclusion once:
we need to include G₁ and Ω_D G₁. Their images under P
are summands of sums of the following types:

* Finitely many degree-zero stalks, including those from
  Ω_D⁻¹ U and Y_D(V₀⊕V₁).
* Finitely many degree-one stalks from Ω_D U and Ω_D Y_D(V₁),
  since Q of these is F of the unshifted modules and vanishes.
* T(V) up to degree-zero stalks, by the matching just proved.

The two-cycle generator verifies all auxiliary hypotheses of
the two-degree resolution. Therefore its conclusion gives a
generator W with the bound five containing both desired
shifted classes. Use G₂=D⊕Ω_D⁻¹W. The global dimension
bound is preserved by the stable shift argument in
[the nested generators](2027-01-01-053820-a-square-zero-a-cubic-and-a-quartic-variable.md#two-nested-generators).
This proves the claim.

## Applying the layers

Take the duals of G₀,G₁,G₂ at the top, middle and bottom
of the radical layers of S. The respective proper resolution
bounds over D are one, two and three, by the second-syzygy
argument. Each successive dual generator contains the preceding
one and its syzygy up to summands. Thus the
[layer criterion and tensor product calculation](2027-01-01-032926-resolving-the-layers-simultaneously-and-a-tensor-product-bound.md#the-tensor-product-calculation)
give the bound five. Indeed every lower layer of a lifted
test uses just the chosen module, a projective and the first
syzygy, so the inclusions just stated suffice. Use the same
top and fewer layers if the Loewy length is less than three.
The tensor product is self-injective, so we have bounded the
representation dimension. For S=T₂⊗T₂ the matching lower
bound is the [four-variable complete-intersection bound](2026-12-05-000334-syzygy-resolutions-and-dimension-bounds.md).
