# The abelian category obtained by retaining the common semistables at a stage

Date: 2026-12-29T17:37:36+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

Continue with [triple cuts](2026-12-29-173736-the-two-ordinary-modules-of-an-arrow-and-the-two-cuts.md), [triple extensions](2026-12-29-173736-adjoints-and-first-extensions-with-the-common-semistables.md) and [triple stages](2026-12-29-173736-stable-endomorphisms-and-the-defect-at-a-finite-stage.md). Use a homomorphism C→S to a finite-dimensional algebra such that all S-modules restrict into f_η for a fixed sufficiently near full chamber η or η=θ. Omit restriction in notation. Use R for the triple category with W=0 and V for its ordinary-module functor.

Consider the category A_S with objects

    (Z,B,α),        Z∈R,     B∈mod S,     α:V(Z) ≅ B in mod C.

Morphisms are pairs compatible with α. We write V also for the projection to mod S and use G(B) for the reduced object with first coordinate Λ₀(B). The objects with V=0 are the common semistables U.

## A finite-dimensional algebra

The category A_S is abelian, with exact projections and kernels and cokernels computed componentwise. Indeed for a map of triples in R the cokernel and image are in R by quotient closure. For its kernel K, the six-term sequence in [triple cuts](2026-12-29-173736-the-two-ordinary-modules-of-an-arrow-and-the-two-cuts.md) gives an injection

    W(K) → coker(V(Z₁)→V(Z₂)).

The target restricts from an S-module, hence belongs to f_η, whereas W(K) belongs to t_η. Thus W(K)=0 and all componentwise kernels and cokernels exist with their required isomorphisms.

The functor V has fully faithful left and right adjoints Λ, Λ⁺ of [triple extensions](2026-12-29-173736-adjoints-and-first-extensions-with-the-common-semistables.md) on the restricted S-modules, with their evident S-components. The usual maps Λ(VZ)→Z→Λ⁺(VZ) are isomorphisms under V and their composite has image G(VZ). It follows that the simple objects are exactly

    U(U₀) for the simple C'/C'eC'-modules U₀, and
    G(B₀) for the simple S-modules B₀.

Indeed G(B₀) has neither a subobject nor a quotient in U, and a simple object with nonzero V has both maps above respectively epic and monic. For the latter, simplicity of V follows by the left adjunction applied to a submodule. Finite length follows by taking lengths in the Γ-component, which is exact and faithful.

This is the module category of a finite-dimensional algebra. Here is a direct proof of enough projectives. For an object X of prescribed simple top, the dimension of V(X) is bounded uniformly, since

    dim V(X) = hom(X,Λ⁺(DS))

and the latter is bounded by summing hom(X,L) over the composition factors L of this fixed target. The cokernel of Λ(VX)→X is the largest quotient in U, of bounded length by the prescribed top and the finite algebra for U. The length of Λ(VX) is bounded in terms of dim V(X), directly by the formula for Λ. Thus lengths with prescribed simple top are bounded. Choose an object of maximal length with that top. It is projective. Given an epimorphism onto it, take a subobject of the source of minimal length still surjecting. Its kernel is superfluous, so this subobject has the same simple top and by maximality maps isomorphically onto the target. Taking the sum over the finite list gives a projective generator.

Let F' denote the sum of the two underlying vector-space functors via Γ and S, and put

    H' = End(F'),          p = projection onto the S-component,   q=1−p.

Since F' is faithful and exact it is represented by a projective generator as in [triple stages](2026-12-29-173736-stable-endomorphisms-and-the-defect-at-a-finite-stage.md). Thus A_S=mod H', pH'p=S by adjunction, and H'/H'pH' is Morita equivalent to C'/C'eC'. In particular the rank is exactly

    rank H' = rank S + rank(C'/C'eC').

The idempotent q is full since the Γ-component is faithful.

## Relation with the smaller collection of reduced objects

Let H=End(F' G) as in [triple stages](2026-12-29-173736-stable-endomorphisms-and-the-defect-at-a-finite-stage.md). Restriction of transformations H'→H is an isomorphism at pH'p and is surjective on each rectangular block involving p. Indeed H'p identifies with F'Λ(S) and Hp with F'G(S), with the comparison induced by the canonical epimorphism Λ(S)→G(S). Dually use G(DS)→Λ⁺(DS). In particular the image contains HpH. The image modulo this ideal is obtained by evaluating the action of H'/H'pH' on the defects

    U(stable Hom_S(S⊗_C C',X)),         X∈mod S.

Indeed those are the homologies of the reduced triples attached to short exact sequences with projective middle, also in A_S, and one such test gives the regular H/HpH-module by (2) of [triple stages](2026-12-29-173736-stable-endomorphisms-and-the-defect-at-a-finite-stage.md). This comparison does not presume surjectivity on the entire stable endomorphism ring.

## Increasing stages

An inclusion S⊆T with the hypotheses gives the evident restriction A_T→A_S. It is faithful and exact, and its restriction to U is the identity. It need not be full on all objects. It induces H'_S→H'_T and H_S→H_T. The latter map is injective since restriction acts faithfully on F'G(S), using S⊆T and preservation of monomorphisms. On H/HpH the map is given, up to the equivalences in [triple stages](2026-12-29-173736-stable-endomorphisms-and-the-defect-at-a-finite-stage.md), by tensoring stable maps with T. Indeed an epi presentation by representables restricts to the corresponding presentation for T⊗_S P_R→T⊗_S C_R, which remains epic with projective source. This argument does not require flatness.
