# A single faithful component and the idealizer at a finite stage

Date: 2026-12-29T17:37:36+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

Use the setup of [triple signs](2026-12-29-173736-both-strict-signs-after-retaining-the-common-semistables.md). The sum of the Γ-idempotents corresponding to the first component X of (X,Y,φ) gives a full idempotent of R_S and of End(forget G). Thus the first component alone computes these algebras up to Morita equivalence. In particular if e omits one positive vertex, the first block of Γ is local and a single vertex suffices.

Indeed choose near full chambers ξ,η with all S-modules in t_ξ∩f_η as in [triple stages](2026-12-29-173736-stable-endomorphisms-and-the-defect-at-a-finite-stage.md). Every Z of A_S restricts to a weakly positive triple at ψ(ξ). Its arrow is epic in H_ξ by [triple cuts](2026-12-29-173736-the-two-ordinary-modules-of-an-arrow-and-the-two-cuts.md). Thus if X=0 we get Y=0 too. The X-component functor is exact and faithful, proving fullness in R_S. On G(S-mod) the X-component is B/rB. It preserves monomorphisms and epimorphisms and is nonzero on each simple S-module, so its coordinate is full in End(forget G) by the last argument of [triple stages](2026-12-29-173736-stable-endomorphisms-and-the-defect-at-a-finite-stage.md).

## The idealizer

Write Q=S⊗_C C', and K for the kernel of the canonical epimorphism S→Q. It is a left ideal with Ke=0. Then

    End(B ↦ B/rB) ≅ {s∈S : Ks⊆K} / {s∈S : Ks=0},                   (1)

with B in mod S and the functor taking values in vector spaces. In this description the endomorphism given by s acts by left multiplication. Indeed

    rB = Hom_S(S/K,B) = {b∈B : Kb=0}.

Left multiplication descends exactly when Ks⊆K, as is seen by testing at B=S/K and the class of 1. It acts as zero exactly when Ks=0, by testing at S. All natural endomorphisms arise this way by lifting against the epimorphism forget→forget/r using representability by S. The quotient of (1) by the image of K is stable End_S(Q)^op. This follows also from the idealizer formula for End_S(S/K), since maps through projectives are precisely the classes modulo K of s with Ks=0.

## The extra maps before reducing objects

For the projective object P_X of A_S representing the vector-space functor Z↦X_Z, the S-module V(P_X) has a canonical epimorphism to K with kernel Tor₁^C(S,C'). To see this let D₀ be the cone of C→C' in ordinary degrees −1,0. The cohomology in degree zero lies in t by [relative cotilting](2026-12-29-171105-cotilting-over-the-endomorphism-ring-of-relative-injectives.md) and is consequently killed by S⊗_C−. Thus S⊗ᴸ_C D₀ has no nonnegative cohomology. For B∈mod S, the right adjunction gives

    Hom_S(V(P_X),B) = X_{Λ⁺(B)}
                     = Hom_{D(C)}(D₀,B[1])
                     = Hom_S(H⁻¹(S⊗ᴸ_C D₀),B).

The middle equality is the evaluation triangle defining X⁺. Truncating the derived coinduction above degree one has no effect on that degree. The last equality uses derived adjunction and the degree bound. The asserted short exact sequence is the cohomology sequence of the induced cone. Dually the S-module V(J_X) of the injective object representing D X is D(S/CeS), by the left adjunction and X_{Λ(B)}=B/CeB.

In particular the map from the algebra of X-operators on A_S to (1) has image containing K modulo its right annihilator, by the surjectivity on both rectangular blocks involving the S-component in [triple gluing](2026-12-29-173736-retaining-the-common-semistables-at-a-stage.md). The quotient homomorphism acts on stable End_S(Q)^op by the canonical right C'-action on Q. Indeed the abelian category killed by V has X-component equal to the underlying ordinary vector space on mod C'/C'eC', and its action on the reduced defects of projective short exact sequences is the canonical one on stable Hom_S(Q,B), as in (3) of [triple stages](2026-12-29-173736-stable-endomorphisms-and-the-defect-at-a-finite-stage.md).
