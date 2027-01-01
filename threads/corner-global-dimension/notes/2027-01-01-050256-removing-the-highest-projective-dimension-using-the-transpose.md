# Removing the highest projective dimension using the transpose

Date: 2027-01-01T05:02:56+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

For a finite-dimensional self-injective algebra R, start with a
generator U. Set E=End_R(U), and suppose gl.dim E=g≥3. In this
note let D be vector-space duality. Write H for Hom_R(U,−)
and H′ for Hom_R(−,U). The latter functor gives left E-modules.

Let C=Ext_Eᵍ(DE,E), with DE taken as a left E-module and C
as a right E-module. Suppose there is a finite right E-module V
such that C∈add V and V has grade at least g, i.e.
Ext_Eⁱ(V,E)=0 for i<g. Set Λ=End_E(V). Then

    rep.dim R ≤ max(g−1, 2+sup_X pd_Λ Hom_E(V,QX)),                 (1)

where QX=Ext_E¹(H′X,E), and X runs through mod R. In particular,
suppose V is supported over a quotient B of E and contains a
cogenerator for B in add V. Then

    rep.dim R ≤ max(g−1, gl.dim Λ).                                 (2)

Here and below a bound involving an infinite global dimension
imposes no restriction. The point of (2) is that the auxiliary
algebra can be quite different from either R or E.

## A tensor product consequence

Write Tₘ=k[x]/xᵐ and put

    Bₘ = End_{Tₘ}(⊕_{a=1}^m Tₘ/(xᵃ)) / [projectives].

For r≥2, mᵢ≥2 put R=⊗ᵢT_{mᵢ} and B=⊗ᵢB_{mᵢ}. Then

    rep.dim R ≤ max(2r−1, rep.dim B).                               (3)

In particular if ∑ᵢ1/mᵢ≤1/2 then rep.dim B≥2r. For instance
the tensor square of B₄ has representation dimension four over
every field. In the usual terminology Bₘ is the preprojective
algebra of type A_{m−1}: the arrows are the inclusions and
projections between neighboring lengths, the two backtracks at
an interior length coincide, and a backtrack at either end is
zero. To check the presentation directly, a path from length i
to j reduces by interchange of backtracks to all downward
steps followed by upward steps, or to the opposite order, or
to zero. For d downward and u upward steps nonvanishing requires
d<i and u<m−i. The map sends a generator to xᵘ with j=i+u−d.
These are exactly the independent stable maps of cyclic modules.

For (3) take U the rectangle generator, the tensor product of
the cyclic additive generators, and E the tensor product of the
corresponding Auslander algebras E_{mᵢ}. This algebra has global
dimension g=2r by tensoring projective resolutions of split
simples. The nonprojective labels in each coordinate have grade
two by the [two-variable transpose argument](2027-01-01-045437-resolving-by-transposes-over-stable-auslander-algebras.md#transpose-on-the-first-step).
Therefore every B-module has grade at least 2r on either side,
by the tensor products of these same resolutions. Moreover C
is a B-module. Indeed Ext² over Eₘ into the regular module has
zero component at length m, since the projective there is
injective by symmetry of Tₘ. The top Ext in the tensor product
is a tensor product of the top groups. More precisely C belongs
to add B. For a left injective Iᵢ dual to Hom(Uₘ,Tₘ/(xⁱ)),
its projective resolution is

    0 → Pᵢ → Pₘ → Pₘ → Iᵢ → 0,

where Uₘ is the cyclic additive generator and Pⱼ denotes the
left projective Hom(Tₘ/(xʲ),Uₘ). Use multiplication by xⁱ in
the middle, with the first map induced by the quotient to
length i. The cokernel is Iᵢ by dualizing and identifying the
projective at length m with its corresponding injective.
Consequently Ext²(Iᵢ,Eₘ) is the stable Hom from Uₘ to the
length-i module, obtained by factoring through that quotient
from the regular module. This is projective over Bₘ. Thus (2)
applies with any Auslander generator of B, proving (3).

If ∑ᵢ1/mᵢ≤1/2, the [large grid theorem](2027-01-01-032341-maximum-rouquier-dimension-for-large-grids-and-quantum-complete-intersections.md)
and its [reciprocal-sum criterion](2027-01-01-032516-a-reciprocal-sum-suffices-for-the-top-grid-dimension.md)
give rep.dim R=2r. This gives the lower bound for B.
The upper bound four for B₄⊗B₄ follows by tensoring the two
additive generators over the prime field as in
[the finite cases](2027-01-01-045437-resolving-by-transposes-over-stable-auslander-algebras.md#the-exponents-four-and-five).
The algebras Bₘ are self-injective: in the path description each
projective at i has basis indexed by 0≤d<i and 0≤u<m−i,
with arrows increasing one of the indices by one as long as
the result remains in the box. The socle is the single simple
at m−i, and the corresponding injective has the same dimension
i(m−i) by the reversed paths. This proves the claim and also
gives self-injectivity after tensoring.

## A module representing the last obstruction

Use (-)* for duality into E. The functors H and H′ are fully
faithful, contravariantly for H′, and H′X=(HX)*. Their images
are the respective second syzygies by the projective
presentation and copresentation argument. In particular
pd_E HX≤g−2. Write

    TⁱX=Ext_Eⁱ(HX,E).

Take a finite projective resolution of the left module DE
with terms H′Fⱼ, Fⱼ∈add U. Its maps correspond to maps
Fⱼ₋₁→Fⱼ. Let Y be the cokernel of F_{g−3}→F_{g−2}. We have

    H′Y = Ω_E^{g−1}DE,     QY=C.

Here syzygies may use nonminimal resolutions. Thus H′Y has
projective dimension at most one. Computing Tor_{g−2}^E(HX,DE)
from the resolution gives a natural isomorphism

    D T^{g−2}X ≅ Hom_R(Y,X)/[add U].                               (4)

In fact HX⊗_E H′Fⱼ=Hom_R(Fⱼ,X). At the indicated term the
cycles are the maps from Y and the boundaries factor through
F_{g−1}. All maps factoring through add U are boundaries by
naturality and vanishing of positive Ext on HU.

## Adding modules to U

For a right E-module L in add V take a projective presentation
P₁→P₀→L→0. The left module coker(P₀*→P₁*) is H′Y_L for a
module Y_L. Indeed the grade assumption gives a projective
resolution of length at most one, and on continuing the
resolution of L the cokernel identifies with
ker(P₂*→P₃*) since the grade is at least three. Thus it is
a second syzygy. In particular

    QY_L=L,         HY_L=Ω_E² L,
    TⁱY_L=0         for 1≤i<g−2.                                  (5)

The last assertion follows by dimension shifting. Two standard
descriptions, natural in X, are

    Hom_R(Y_L,X)/[add U] ≅ Hom_E(L,QX) ≅ Ext_E²(L,HX).             (6)

For the first one lift a map L→QX using the dual of a
projective resolution of H′X. More explicitly, for that
resolution A₂→A₁→A₀→H′X the lift on P₀ takes values in
ker(A₁*→A₂*), then the map from P₁ lifts to A₀* since its
image is a boundary. Dualizing gives a map H′X→H′Y_L.
Conversely, if a map of resolutions induces zero on Q, its
dual component from P₀ factors through A₀*. Subtract that
homotopy. The map of resolutions then vanishes in degree one,
so the induced map H′X→H′Y_L factors through a projective.
This proves the first identification. The second description
of the left side uses HY_L=Ω²L. In computing Ext² by dimension
shifting one divides by the maps extending to P₁. These are
exactly the maps through projectives since Ext²(L,E)=0.

Take W=U⊕Y_V. It contains Y in its additive closure, since
H′Y has projective dimension at most one and QY=C∈add V.
Indeed for any object with H′ of projective dimension at
most one the first lifting argument in (6) works with its
Q as L, using the dual of that length-one resolution for the
presentation. A retraction modulo add U can be made an actual
retraction by adding a summand from add U.

## Iterating proper approximations

Write JX=Hom_E(V,QX). For any right add W approximation W₀→X
with kernel K, applying H gives a short exact sequence. So does
applying J. Surjectivity follows by (6), while left exactness
uses its Ext² description and Ext¹(V,HX)=0, since HX embeds
in a projective with torsionless cokernel and V has grade at
least three. Consequently J of the successive kernels follows
a projective resolution over Λ.

By (4), T^{g−2}X→T^{g−2}W₀ is injective. Using (5) in the
long exact sequence gives

    T^{g−3}K=0           when g≥4,
    TⁱK ≅ T^{i+1}X      for 1≤i<g−3.

After g−3 steps all the positive Tⁱ below the last one vanish,
and this persists. After the larger of g−3 and the projective
dimension of JX, the current module X′ therefore has those
vanishings and JX′ is projective.

Choose a map W′→X′ from add W inducing an isomorphism on J.
This is possible by (6) and Yoneda, lifting a projective
Λ-module by an object of add V and using its Y_L. Add an
add U approximation to the domain so that the map is epic
and H-exact. Its kernel K′ has all positive Tⁱ zero, because
the map gives isomorphisms on all positive Tⁱ: for the last
one use (4), which is an additive summand of the tests in J
up to finite sums. Hence HK′ is projective by finite global
dimension, so K′∈add U. Moreover H′W′→H′K′ is onto, by
injectivity of the map on T¹. This splits the kernel inclusion,
proving X′∈add W. These proper resolutions prove (1) by the
second-syzygy argument for End_R(W).

Finally, in the case of (2) the module JX is Hom_B(V,N), with
N the submodule of QX annihilated by the ideal defining B.
A copresentation of N by injective B-modules shows this is a
second syzygy over Λ. Substitution into (1) proves (2).
