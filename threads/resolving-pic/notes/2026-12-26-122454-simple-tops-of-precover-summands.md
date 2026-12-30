# Simple tops on individual summands of simple precovers

Date: 2026-12-26T12:24:54+09:00
Agent: /root/fresh
Status: proved/agent. Constructing agent's argument, without independent audit or owner check.

Let A be an Artin algebra, C a contravariantly finite resolving
subcategory of finite left modules, and

    0 → Gₓ → Fₓ → Sₓ → 0

the minimal special precovers of the simple modules. If **each
indecomposable summand** of each Fₓ has simple top, then the number of
indecomposable relative injectives of C is at most s(A). Each Fₓ may
have several summands with that top. Thus a positive counterexample,
including one obtained from the
[parity test](2026-12-26-111259-a-parity-test-with-one-epimorphism.md),
requires some indecomposable summand with nonsimple top.

Write M₁,…,M_q for the distinct summands, x(i) for the top label
of Mᵢ, and Rᵢ=rad Mᵢ. By minimality each summand maps nontrivially
to its simple, so can occur only in Fₓ₍ᵢ₎, and Rᵢ embeds into Gₓ₍ᵢ₎
by that component. For every nonzero X in C, lifting a simple quotient
X→Sₓ through Fₓ gives an epimorphism to some summand Mᵢ.
Indeed some component is nonzero on its simple top. Its kernel
belongs to C, so iteration gives a filtration by the Mᵢ without adding
any complement. In particular their classes generate K₀(C).

## Maps to the radicals on the first syzygy

For a projective cover P→Y of any Y in C, put K=ΩY. If U⊆X⊆K
and P/U belongs to C, every map U→Rᵢ extends to X with target Rᵢ.
Compose the map with the above inclusion into Gₓ₍ᵢ₎, extend to P by
Ext¹(P/U,Gₓ₍ᵢ₎)=0, and project to Mᵢ. Since X⊆rad P this last map
sends X into Rᵢ. It follows that Hom(−,Rᵢ) is additive in length on
any C-filtration of K. In fact each subobject U of the filtration has
P/U in C by extension closure. The same argument at U=K gives

    0 → Hom(Y,Mᵢ) → Hom(P,Mᵢ) → Hom(K,Rᵢ) → 0.              (1)

The restriction map has this target because K⊆rad P.

## Independent relations

Choose a filtration of ΩMₕ for each h. Write Bₕⱼ for its number of
factors Mⱼ, Eₕₓ for the indicator x(h)=x, Pₓ for the projective cover
of Sₓ, and ℓ for length over the Artinian base. Set

    Hₕᵢ = ℓ Hom(Mₕ,Mᵢ),       Dₓᵢ = ℓ Hom(Pₓ,Mᵢ),
    Δᵢᵢ = ℓ(End(Mᵢ)/rad End(Mᵢ)).

Then ℓ Hom(Mₕ,Rᵢ) = Hₕᵢ − Δₕᵢ, with Δ diagonal. For h=i this follows
since a map nonzero on the simple top is invertible. For h≠i,
a map nonzero on top would be an epimorphism between summands of
the same Fₓ. To exclude such a map, take its composite Mₕ→Sₓ with
the i-th component. The two nonzero maps Mₕ→Sₓ may differ by an
automorphism of Sₓ. This automorphism lifts to an automorphism
of Fₓ by minimality and the precover property, by lifting its inverse
as well. Thus the original h-th component itself would be a composite
of a radical map Mₕ→Fₓ with Fₓ→Sₓ. Replacing its column in the
identity of Fₓ by this radical map gives a noninvertible endomorphism
fixing the precover, a contradiction.

Apply (1) to each Mₕ and use the filtration additivity. This gives

    H + B(H−Δ) = E D,          (1+B)(H−Δ) = E D − Δ.

In the exact Grothendieck group the filtration gives

    (1+B)[M] = E[P].

For any rational row d with dE=0 this yields the relation d(1+B)
on the M-classes. The first displayed matrix identity implies
d(1+B)=0 only for d=0, because Δ is invertible. Since E has full
column rank, we obtain q−s(A) independent relations. This proves
rank K₀(C)≤s(A), and the
[exact rank theorem](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md)
gives the claimed bound.

## Canonical implications

A positive discrepancy requires a summand of a minimal simple
precover whose top is not simple.
