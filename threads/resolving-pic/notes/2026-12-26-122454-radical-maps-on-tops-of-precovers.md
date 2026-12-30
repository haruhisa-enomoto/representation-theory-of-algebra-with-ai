# The maps induced on tops of the simple precovers

Date: 2026-12-26T12:24:54+09:00
Agent: /root/fresh
Status: proved/agent. Constructing agent's argument, without independent audit or owner check.

This strengthens the accompanying [simple-top bound](2026-12-26-122454-simple-tops-of-precover-summands.md) by
using the first syzygies of C-objects. It applies to nonsimple tops.

## Statement

Let A be an Artin algebra, C a contravariantly finite resolving
subcategory of finite left modules, and

    0 → Gₓ → Fₓ → Sₓ → 0

the minimal special precovers of the simple modules. Let M₁,…,M_q
be all distinct indecomposable summands of the Fₓ, with M their basic
sum. For modules U,W denote the image of Hom(U,W) on their ambient
tops by H(U,W), and let Γ=H(M,M), a quotient of End(M).

Suppose every radical map between the Mᵢ induces zero on tops, or
equivalently Γ is semisimple. Then the number of indecomposable
relative injectives of C is at most s(A). Thus a positive
counterexample, including one obtained from the
[parity test](2026-12-26-111259-a-parity-test-with-one-epimorphism.md),
requires a radical map between summands inducing a nonzero map on tops.

More generally the same conclusion holds under these two conditions.

1. The Cartan matrix of Γ is nonsingular over the rationals.
2. For every nonzero first syzygy X=ΩY of Y in C the left Γ-module
   H(X,M) has a nonzero projective submodule.

Here Ω uses projective covers. The second condition holds for
semisimple Γ since H(X,M) is nonzero as soon as X is nonzero, by
lifting a simple quotient through a precover.

## The top test on syzygies

Every submodule X⊆rad P of a projective P with P/X in C is a first
syzygy as above, since P→P/X is a projective cover. For each such X,

    H(X,Fₓ) → Hom(X,Sₓ)

is an isomorphism. Surjectivity follows from approximation. A map X→Fₓ
whose composite vanishes factors through Gₓ, hence extends to P by
Ext¹(P/X,Gₓ)=0. Thus it induces zero on tops.

If H(X,M) contains a projective summand type as a submodule, there
is a map f:X→Mᵢ inducing an injection

    H(Mᵢ,M) → H(X,M).

Indeed H(Mᵢ,M) identifies with Γeᵢ where eᵢ is the corresponding
primitive idempotent, and a homomorphism is determined by the image
of eᵢ. Every nonzero Mᵢ→Sₓ lifts to Fₓ, and the lifted map is
nonzero on tops. Precomposition by f keeps it nonzero there. The
isomorphism above implies that the composite X→Mᵢ→Sₓ is nonzero.
Consequently f is surjective. Its kernel U lies in C and P/U
belongs to C by extension closure. Hence U is again a first
syzygy. Iterating gives a filtration of each ΩY by the Mᵢ.

## Independent relations

Write Rᵢ=rad Mᵢ, so Rᵢ embeds in some Gₓ along its summand. For any
C-filtration of X=ΩY the length of Hom(−,Rᵢ) is additive along the
filtration. Indeed if U⊆X is a filtration term then P/U belongs to C.
Extend a map U→Rᵢ along Rᵢ→Gₓ to P, project to Mᵢ and restrict to X.
The image lies in Rᵢ because X⊆rad P. At U=X the same argument gives

    0 → Hom(Y,Mᵢ) → Hom(P,Mᵢ) → Hom(X,Rᵢ) → 0.

Choose filtrations of ΩMₕ and let Bₕⱼ count their factors Mⱼ.
Let Eₕₓ be the multiplicity of Sₓ in top Mₕ, write Pₓ for the
corresponding projective cover, and use length ℓ over the Artinian
base. Set

    Lₕᵢ = ℓ Hom(Mₕ,Mᵢ),            Dₓᵢ = ℓ Hom(Pₓ,Mᵢ),
    Δₕᵢ = ℓ H(Mₕ,Mᵢ).

The hypothesis on the Cartan matrix makes Δ invertible, since these
are the lengths of its corners over the base. Applying the last exact
sequence to Mₕ gives

    L + B(L−Δ) = E D,         (1+B)(L−Δ) = E D − Δ.

Hence the matrix with blocks 1+B and −E has full row rank q.
In K₀(C) we have

    (1+B)[M] − E[P] = 0.

These are q independent relations on q+s(A) formal generators, and
they generate a group mapping onto K₀(C), since every ΩY has the
stated filtration. This proves rank K₀(C)≤s(A), as needed by the
[exact rank theorem](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md).

## Canonical implications

If every Mᵢ has simple top, the radical condition follows by
minimality, as shown in [the simple-top argument](2026-12-26-122454-simple-tops-of-precover-summands.md).
If the nonprojective summands form a semibrick, the radical condition
also follows. Indeed a map from a nonprojective indecomposable to a
projective cannot be nonzero on top, and a projective summand in Fₓ
forces Fₓ to equal the projective cover. Then no nonprojective
summand can have Sₓ in its top, by approximation. For that semibrick
case a different argument in [the companion note](2026-12-26-122454-semibricks-of-nonprojective-simple-approximations.md)
gives equality.
