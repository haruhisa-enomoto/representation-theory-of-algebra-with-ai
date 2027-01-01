# Three cosyzygies in the stable Auslander tensor product

Date: 2027-01-01T05:33:10+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

In the [two-functor enlargement](2027-01-01-052723-two-cubic-variables-and-one-square-zero-variable.md)
for D=Tₘ⊗Tₙ with arbitrary m,n≥2, keep the notation E, U, B,
H, Q, Y(L). For every finite right B-module L there is a
stable isomorphism over B

    Q(Ω_D⁻¹ Y(L)) ≅ Ω_B⁻³ L.                                      (1)

Consequently, suppose B has a generator-cogenerator V of
endomorphism global dimension at most three, and there exists
one of endomorphism global dimension at most four containing
V and Ω_B⁻³ V up to additive closure. Then

    rep.dim (T₂⊗D) ≤ 4.

Indeed Q(Ω_D⁻¹ U) is projective by the cited proof. Formula (1)
therefore gives exactly the other inclusion required there,
since we can absorb projectives into the second generator.

## The coordinate twists

Write R=Tₘ, Rᵢ=R/(xⁱ), A=End_R(⊕Rᵢ), Bₘ=A/[projectives].
For i<m, choose the standard projective epimorphism R→Rᵢ,
identifying its kernel with R_{m−i} by multiplication by xⁱ.
In the stable category Ω_R permutes the chosen objects by
i↦m−i and exchanges inclusions between neighbors with projections
between the corresponding lengths. Indeed for the inclusion
Rᵢ→Rᵢ₊₁ lift by x on R and for the projection lift by the
identity. Thus it induces an involutive algebra automorphism
σₘ of Bₘ, using the arrows that generate Bₘ. Use σ=σₘ⊗σₙ.
For a right B-module Z, write Z^σ for pullback along σ, so
the component at (i,j) changes to that at (m−i,n−j).

## Computing Q after one cosyzygy

Let P_{ij} be the right B-projective at (i,j) with i<m, j<n,
and U_{ij}=Rᵢ⊗Tₙ(j) the rectangle. A projective resolution over
E of P_{ij} starts with H applied to the maps

    U_{mj} ⊕ U_{in} → U_{ij}

given by the coordinate projections. The resulting cokernel
is precisely P_{ij}, since factoring through a projective in
either coordinate is detected by its indicated projection.
The kernel of this displayed map is Y(P_{ij}), by the
second-syzygy construction in (5) of the
[transpose reduction](2027-01-01-050256-removing-the-highest-projective-dimension-using-the-transpose.md).
There is an exact sequence

    0 → U_{m−i,n−j} → D → Y(P_{ij}) → 0,

using the tensor of the two kernel inclusions and the two
projections with opposite signs. Under Ω_D the map on Y
induced by a tensor f⊗g of maps of lengths goes to
Ω_R f⊗Ω_{Tₙ}g in the stable category, by lifting the two
coordinate maps to the regular modules and applying them
on this diagram. Thus the induced action on the labels is σ.

For any D-module X the components of Q(Ω_D⁻¹ X) are maps
from those Y(P_{ij}) to Ω_D⁻¹ X modulo maps through U, by
(1) of the two-functor enlargement. Shifting by Ω_D identifies
these with maps from U_{m−i,n−j} to X modulo maps through
Ω_D U and projectives. Every map from a rectangle to Ω_D U
factors through the boundary rectangles by (5) of
[the ideal calculation](2027-01-01-045437-resolving-by-transposes-over-stable-auslander-algebras.md#the-first-syzygies-of-u).
Conversely all boundary rectangles are in add(Ω_D U⊕D), since
the first syzygy just interchanges complementary lengths on the
nonfree coordinate. Dividing out maps through the boundary
rectangles is tensoring HX with the quotient B of E. Keeping
track of the preceding label action therefore gives

    Q(Ω_D⁻¹ X) ≅ (HX⊗_E B)^σ.                                    (2)

## The homology at the other end

For a right B-module L we have

    Tor₃^E(L,B)=0,                 Tor₄^E(L,B) ≅ L^σ.

Indeed resolve the left Bₘ-projective at i over A by applying
Hom_R(−,⊕Rₐ) to the short exact sequence

    0 → Rᵢ → R → R_{m−i} → 0.

The left projective at i is represented by maps out of Rᵢ,
so the inclusion Rᵢ→R gives the first differential. The resolution has
projective labels i,m,m−i in homological degrees zero, one,
two respectively. The cokernel is stable Hom out of Rᵢ because
projectives are injective. On the final projective the maps of
labels lift by the cosyzygy, again σₘ since this is the inverse
of the syzygy. Tensor these resolutions for the two coordinates.
On applying L⊗_E−, any term using a middle projective vanishes.
The degree-four term remains, with the stated right B-action,
and degree three is zero.

Now take a projective resolution of L over E with terms
P₀,…,P₄. Put P̄ᵢ=Pᵢ⊗_E B. The last computation gives an exact
sequence of right B-modules

    0 → L^σ → P̄₄ → P̄₃ → P̄₂ → (Ω_E² L)⊗_E B → 0.

Since B is self-injective and H Y(L)=Ω_E² L up to projectives,
this proves (1) on applying (2), using σ²=1 and the fact that
twisting transports cosyzygies.
