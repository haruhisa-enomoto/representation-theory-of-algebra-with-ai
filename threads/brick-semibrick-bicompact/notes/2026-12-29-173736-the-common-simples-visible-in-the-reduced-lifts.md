# Which common simples occur in the reduced lifts at a stage?

Date: 2026-12-29T17:37:36+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

Continue with [triple gluing](2026-12-29-173736-retaining-the-common-semistables-at-a-stage.md) at a finite stage S. Write Q=S⊗_C C', Q_j=Q e_j for a primitive idempotent of C' whose simple U_j survives in C'/C'eC'. In the following the simples are those of A_S, including the common simples U(U_j), not the ordinary Γ-simples. Put K=ker(S→Q).

The following are equivalent.

1. Some G(B) with B∈mod S has U(U_j) as a composition factor.
2. G(S) has this composition factor.
3. Some middle defect of G has U(U_j) as a composition factor.
4. Q_j is nonprojective over S.

Indeed a projective cover of B gives an epimorphism G(S)^m→G(B), proving the implication to 2. A filtration of S by simples gives, after applying G, the simple lifts G(B₀) and the middle defects as its composition factors, with multiplicity. The converse from 3 to 1 is immediate. Every defect on a short exact sequence with final term B is a quotient of the defect on a projective presentation of B, by lifting a projective cover. On the latter presentation the multiplicity is exactly

    dim stable Hom_S(Q_j,B)

by (3) of [triple stages](2026-12-29-173736-stable-endomorphisms-and-the-defect-at-a-finite-stage.md). This proves 3⇔4.

Consequently at the limit, U(U_j) disappears eventually from all the reduced objects at the finite stages exactly when F⊗_C C'e_j is projective. Indeed projectivity persists on tensoring to a later stage. Conversely a splitting of a fixed finite free presentation at F descends to a finite stage since quotient, factorization and identity are witnessed by finitely many matrix entries and equations. In particular the number of extra simple types in the image of H'_S acting on all G(B), as compared with S, eventually equals

    #{j : F⊗_C C'e_j is nonprojective}.

This refers to the image of H'_S, as opposed to the possibly larger End(forget G) of [triple stages](2026-12-29-173736-stable-endomorphisms-and-the-defect-at-a-finite-stage.md). The former rank formula uses the simples occurring on G(S) and the equivalence above, or the elementary fact that a faithful module over a finite-dimensional algebra contains every simple as a composition factor.

## When the entire category splits at a finite stage

The reduced functor G is exact exactly when Q is projective. In that case the two functors measuring extensions against U in [triple extensions](2026-12-29-173736-adjoints-and-first-extensions-with-the-common-semistables.md) simplify to

    A_B = rB/T B ≅ (rAnn_S K / CeS) ⊗_S B,
    D_B = Ext¹_C(C',B) ≅ Hom_S(Tor₁^C(S,C'),B).

The first follows by representing r by the projective Q, using Hom_S(Q,S)=rAnn_S K and taking the quotient by the image of CeS. The second is derived adjunction and the vanishing of Ext¹_S(Q,B) and Ext²_S(Q,B) in the two lowest degrees. More explicitly for arbitrary Q there is a natural exact sequence

    0→Ext¹_S(Q,B)→Ext¹_C(C',B)→Hom_S(Tor₁^C(S,C'),B)→Ext²_S(Q,B),

from the truncation triangle for S⊗ᴸ_C C'. For B arbitrary the corresponding first functor has a surjection onto stable Hom_S(Q,B), with kernel the image of (rAnn_S K/CeS)⊗_S B by the definition of maps through projectives.

The following are equivalent.

* A_S is the product of mod S and U by the embedding G and the given U.
* A_B=D_B=0 for all S-modules B.
* Q is projective, rAnn_S K=CeS, and Tor₁^C(S,C')=0.

For the first implication apply the two rows of (2) of [triple extensions](2026-12-29-173736-adjoints-and-first-extensions-with-the-common-semistables.md) in A_S. Their source or target adjoint has the corresponding Hom vanishing against U, so a split sequence forces the displayed U-term to vanish. Conversely if both functors vanish then G is both adjoints, since Λ(B)=G(B)=Λ⁺(B). Thus the natural composite G(VZ)→Z→G(VZ) is the identity and leaves a direct summand killed by V, proving the product assertion. The comparison with the last test follows from the formulas above.
