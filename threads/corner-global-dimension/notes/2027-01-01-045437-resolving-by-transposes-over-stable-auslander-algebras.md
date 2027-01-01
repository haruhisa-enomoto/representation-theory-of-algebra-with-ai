# Resolving by transposes over a tensor product of stable Auslander algebras

Date: 2027-01-01T04:54:37+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Put Tₘ=k[x]/xᵐ. Over **any field**, for 4≤m,n≤5,

    c.gldim (Tₘ⊗Tₙ⊗T₂) = gen.dim (Tₘ⊗Tₙ⊗T₂)
                        = rep.dim (Tₘ⊗Tₙ⊗T₂) = 5.

In particular this determines the three dimensions of
k[C₄ × C₄ × C₂] in characteristic two. The tensor product bound
from the two-variable values is six. The saving comes from a
larger generator in the bottom layer of the square-zero ideal,
constructed by transpose.

## Setup

First take m,n≥2 arbitrary. Let D=Tₘ⊗Tₙ. Write Tₘ(i) for the
cyclic module of length i over Tₘ, and Uₘ=⊕_{i=1}^m Tₘ(i).
Take

    U = Uₘ⊗Uₙ,     Eₘ = End_{Tₘ}(Uₘ),     E = End_D(U) = Eₘ⊗Eₙ.

Let Bₘ be the quotient of Eₘ by maps factoring through projectives,
and take B=Bₘ⊗Bₙ. Thus B is obtained by deleting the vertices
(i,j) with i=m or j=n. We call those the boundary vertices.

We shall prove the following bound. Suppose that V is a generator
and cogenerator for left B-modules with gl.dim End_B(V)≤b+2,
where b≥0. Then there exists a D-generator W with

    U ⊕ Ω_D U ∈ add W,
    resdim_W X ≤ 1+b        for every finite D-module X.          (1)

Here resdim is the length of a resolution by add W exact under
Hom(W,−). In particular the layer criterion of
[the simultaneous resolution argument](2027-01-01-032926-resolving-the-layers-simultaneously-and-a-tensor-product-bound.md#the-layer-criterion)
gives

    rep.dim (D⊗T₂) ≤ 3 + max(2,b).                               (2)

Indeed take the two layers for the powers of (z) with z²=0,
using U at the top and W at the bottom. All D-modules have
resdim_U at most two, since E has global dimension at most
four and Hom_D(U,X) is a second syzygy (use a copresentation
by injective D-modules, hence projectives). The endomorphism
algebra Eₘ has global dimension at most two by the same
projective-presentation argument since Uₘ is an additive
generator, and the simple modules are split, so the tensor
bound on E applies. A presentation at the top with projective
epimorphism P→L over D, L∈add U, gives the D⊗T₂-module

    (P⊗T₂)/(ker(P→L)⊗kz).

Its annihilator of z is the direct sum of L and ker(P→L)
as D-modules. Thus (1) is exactly the closure needed at the
bottom. The bound from the criterion is
2+max(2+1,1+b). Self-injectivity gives (2).

## Transpose on the first step

Write HX=Hom_D(U,X) as a right E-module. This is a fully
faithful functor since U contains D. Its image consists precisely
of second syzygies over E. The forward implication was observed
above, and any kernel of a map of projective E-modules is the
image under H of the corresponding kernel in mod D. Write
(-)* for the dual Hom_E(−,E), on either side as appropriate.

For every X and i>0, the module

    TⁱX = Ext_Eⁱ(HX,E)

is a left B-module. In fact at a boundary vertex (m,j) the
component in question is Ext into the right projective

    Hom_{Tₘ}(Uₘ,Tₘ) ⊗ Hom_{Tₙ}(Uₙ,Tₙ(j)).

The first tensor factor is the dual of the left projective
Eₘeₘ, by the Frobenius form on Tₘ, where eₘ is the idempotent
at Tₘ. Thus Ext reduces by adjunction to Ext over Eₙ out of
(HX)(eₘ⊗1). Restriction at that idempotent sends E-projectives
to Eₙ-projectives and is exact. But the restricted module is
Hom_{Tₙ}(Uₙ,X), projective over Eₙ, so all positive Ext vanish.
Use the other restriction at (i,n).

Conversely each left B-module C satisfies

    Ext_Eⁱ(C,E)=0           for 0≤i<4.                             (3)

Indeed the simple left Eₘ-modules at the nonprojective labels
i<m have grade two. Their projective resolutions are obtained
by applying Hom_{Tₘ}(−,Uₘ) to

    0 → Tₘ(i) → Tₘ(i−1)⊕Tₘ(i+1) → Tₘ(i) → 0,

using Tₘ(0)=0 and the standard inclusions and projections with
one sign reversed. The sequence is almost split: each map from
a cyclic summand into Tₘ(i) that is not split epic factors
through the projection from length i+1 when its source is
longer and otherwise through length i−1. Duality gives the
other side. Thus the cokernel in the projective resolution is
simple and applying (-)* proves the grade assertion. Tensoring
the two resolutions proves (3) for the split simple B-modules,
and composition series suffice.

Let 𝓛 be the class of D-modules X with pd_E HX≤1. It contains
add U. The assignment X↦T¹X induces an anti-equivalence

    𝓛/[add U]  →  B-mod.                                         (4)

Here is a proof. On 𝓛 the functor is the ordinary transpose
of HX, computed by dualizing a projective resolution of length
one and taking the cokernel. For any C∈B-mod take a finite
projective presentation P₁→P₀→C→0 over E and put
N=coker(P₀*→P₁*). By (3) this is a projective resolution of
N of length at most one, and Ext_E¹(N,E)=C. Moreover, continuing
the resolution of C and dualizing gives N=ker(P₂*→P₃*)
by (3). Hence N=HX for some X∈𝓛.

For completeness, transposing maps of projective resolutions
above is full modulo projectives. Any map of the transposes
lifts through their projective presentations
P₀*→P₁* (now P₁→P₀ denotes a length-one resolution of the
original right module). Dualizing induces a map of the original
cokernels in the required direction. If a lift induces zero on
transposes, its component on P₁* factors through the target
P₀* by projectivity. Subtract the resulting homotopy. The
original map of resolutions then vanishes on degree one, so
its map of cokernels factors through the degree-zero target
projective. Conversely such maps induce zero on Ext¹. This
proves (4).

## The first syzygies of U

For 1≤a≤m, 1≤c≤n the standard rectangles in U are D/(xᵃ,yᶜ).
Their syzygies are the ideals I=(xᵃ,yᶜ), with the convention
that xᵐ=yⁿ=0. They belong to 𝓛. Indeed the resolution

    0 → (xᵃyᶜ) → (xᵃ)⊕(yᶜ) → I → 0                               (5)

is by rectangles and is H-exact. Each map from a rectangle
is specified by a vector killed by two powers xⁱ,yʲ. When
the vector lies in I these conditions hold monomial by
monomial, so one can separate it into the two summands
preserving both conditions.

We claim T¹I is projective over B. This is immediate when one
of the two displayed powers is zero. Otherwise identify (xᵃyᶜ)
with Tₘ(m−a)⊗Tₙ(n−c). The cokernel obtained on applying
Hom_D(−,U) to (5) is the tensor product of the two quotients

    Hom_{Tₘ}(Tₘ(m−a),Uₘ) / [projectives],
    Hom_{Tₙ}(Tₙ(n−c),Uₙ) / [projectives].

Indeed each of the two restrictions in (5) in one factor
takes maps from a regular module and restricts along the
canonical inclusion of its ideal. This gives exactly the maps
factoring through a projective, by injectivity of projectives.
The quotients are projective over Bₘ and Bₙ respectively.
This proves the claim.

## Taking proper approximations

Let W consist of U together with lifts of the summands of V
by (4). Then W has the inclusion in (1) by the preceding claim.
More generally an X∈𝓛 belongs to add W whenever T¹X belongs
to add V. Indeed (4) exhibits a retraction up to a map through
add U, and one additional summand from add U corrects it to
an actual retraction.

For X∈𝓛 take a right add W approximation W₀→X and let K be
its kernel. Applying H gives a short exact sequence since U
is included. Hence K∈𝓛 and the Ext sequence gives

    T¹X → T¹W₀ → T¹K → 0.

The first map is a left add V approximation by (4), hence
monic since V is a cogenerator. Iterating therefore gives
resdim_W X≤b. Indeed left add V coresolutions exact under
Hom_B(−,V) have length at most b by the endomorphism bound
and the generator property: Hom_B(X′,V) is a second syzygy
using a presentation of X′ by projectives. Once it becomes
projective the corresponding module is in add V by full
faithfulness, using the cogenerator property.

For arbitrary X, pd_E HX≤2. One right add W approximation
already has kernel in 𝓛 by the same H-exact sequence. This
proves (1).

## The exponents four and five

For m≤5 the algebra Bₘ has finite representation type. In fact
any right Bₘ-module is presented by two projective modules in
the form of stable Hom from Uₘ into a map of Tₘ-modules. Add
a projective to the source so the map becomes epic, without
changing the presentation. Epimorphisms over Tₘ, i.e. flags of
two terms, have only finitely many indecomposable types by
[the finite flag classification](2027-01-01-030800-separate-powers-in-two-variables-and-a-weighted-bound.md#the-finite-flags)
(Plahotnik, as cited via Kvamme there). Decomposing the
epimorphism therefore proves the assertion. Left modules
follow by duality.

First work over the prime field. For m,n≤5 take V the tensor
product of the two additive generators. It is a generator and
cogenerator and its endomorphism global dimension is at most
four since the prime field is perfect. In detail, the two
endomorphism algebras have global dimension at most two,
and the tensor product of their semisimple quotients is
semisimple by separability. Tensoring resolutions of these
quotients gives the stated bound. Thus (2) gives five.
The constructed generator and endomorphism bound extend to
any field since the semisimple quotient of the endomorphism
algebra over the prime field is again separable. The
[stable lower bound](2027-01-01-043937-the-exact-stable-dimension-of-every-finite-abelian-p-group-algebra.md)
gives five when 4≤m,n≤5, since 1/m+1/n+1/2≤1.
