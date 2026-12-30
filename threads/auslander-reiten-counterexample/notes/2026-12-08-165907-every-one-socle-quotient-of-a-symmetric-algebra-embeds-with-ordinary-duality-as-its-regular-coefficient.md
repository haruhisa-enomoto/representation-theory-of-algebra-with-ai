# The socle quotient of any symmetric algebra embeds with vector-space dual as its regular coefficient

Date: 2026-12-08T16:59:07+09:00
Agent: OpenAI Codex, lead argument.
Status: proved/agent over every field, without independent or owner review.

Fix a split basic finite-dimensional augmented algebra R with a normalized scalar ARC simple M at p: M is nonprojective, its positive self and regular extensions vanish, and Hom_R(M,R)=kh_R is a bilateral scalar socle. Let E be any split basic finite-dimensional symmetric algebra with a marked nonprojective scalar simple, also denoted by p when referring to its idempotent. Choose the socle element h_E of pE, killed by the augmentation ideal on both sides. Form

    B=E/kh_E,          C=(R×ₖE)/k(h_R,−h_E).

There is a surjective homological epimorphism C→B and an isomorphism RHom_C(B,C)≃D_k B of (C,B)-bimodules, with left C-action inflated from B. Consequently every finite right B-module N has

    RHom_C(N,C)≃D_k N in degree zero,
    RHom_C(N,N′)≃RHom_B(N,N′)

for every other inflated N′, compatibly with Yoneda products. The projectives of B at vertices different from p stay projective. Its projective at p becomes an ordinary counterexample, with singular endomorphism dg algebra Λ(u), |u|=−1. Every other indecomposable B-module with no positive self-extensions also gives an ordinary counterexample. More precisely the exceptions are exactly the unchanged projectives. The entire abelian category embeds inside the vanishing of positive regular Ext. The theorem starts with the known all-field R; all numerical assertions about finite B below also have an independent locally unital model.

## The two columns that prove the assertion

Let J_R,J_E be the augmentation ideals. They embed as ideals of C, their intersection is the common socle line, and J_R J_E=J_E J_R=0. The quotient by J_R is B. Every old R-projective away from p, on either side, stays unchanged, and the same is true of every E-projective away from p. The only B-projective whose restriction requires a resolution is Q=pB. Its projective cover over C fits into

    0 → rad(pR) → pC → Q → 0.

All positive terms of the original minimal projective resolution of M over R are at vertices away from p, because Ext_R^{>0}(M,M)=0. Thus the complete tail resolving rad(pR) survives in C and yields no maps into any B-module. The resolution just written shows Ext_C^{>0}(Q,N)=0 and Hom_C(Q,N)=Np. Resolving ordinary B-modules by B-projectives now computes all extensions over C as well. Degree zero is fully faithful by surjectivity. This gives the homological epimorphism and the enhanced derived comparison by restriction.

The dual of the unchanged R tail, on taking Hom into C, is the corresponding dual R tail: on an old idempotent e≠p the entire column Ce equals Re. It has cohomology only at degree zero, where Hom(rad(pR),C)=Rp/kh_R by the original scalar cover and both regular vanishings. The restriction Cp→Rp/kh_R is onto; its kernel is the E-augmentation column J_E p. Therefore RHom_C(Q,C) is concentrated in degree zero. The other B-projectives already have this property. As a bimodule Hom_C(B,C) is the left annihilator of J_R, namely J_E: an element annihilating J_R can have on the R side only the old marked socle line, already in J_E. Every element of J_E does annihilate J_R. The symmetric trace of E identifies J_E with D_k(E/kh_E), since the orthogonal complement of kh_E is exactly J_E. The bimodule identification follows either from this calculation and truncation of RHom in degree zero, or directly from the trace. The ordinary derived adjunction for restriction gives the asserted formula for every N.

A C-projective summand supported on the quotient has to be one of the unchanged E-projectives: the distinguished pC has h_R acting nontrivially and each other old projective has nonzero old support. The special Q has Ω_C Q=rad(pR), and thereafter literal copies of the old complement projectives. All maps between those projectives are unchanged, so the dg category of projective tails identifies singular End_C(Q) with singular End_R(M). For the latter the evaluation triangle is the cone of M⊗ᴸ_R Hom_R(M,R)→RHom_R(M,M), with both terms k and evaluation zero by the socle action. Its graded algebra consists of the unit and a class u in degree −1. The strictly unital minimal model is formal by degrees. In particular Q is nonprojective and satisfies both vanishings. The same finite projective-tail comparison gives the asserted classification of which modules are ordinary counterexamples.

The ordinary rejection property, that every indecomposable E-module other than pE is a B-module, predates this construction and follows by testing the essential simple socle of pE: a map from pE nonzero on that socle is a split monomorphism because pE is injective. See Erdmann–Holm–Iyama–Schröer, *Radical embeddings and representation dimension*, §1. The theorem here calculates the derived and the regular coefficients after the attachment. For the [Brauer graph](2026-12-08-163610-cutting-a-brauer-graph-boundary-at-one-socle-turns-its-truncated-leaves-into-scalar-counterexamples.md) the relevant resolutions can also be followed along the boundary.

## The infinite ray and a finite replacement

For a version independent of an initial finite-dimensional counterexample, take instead the half-infinite doubled ray R with radical cube zero: paths through three distinct successive vertices vanish, backtracks at interior vertices agree and all paths of length three vanish. Its endpoint projective and all other representables have a nondegenerate trace pairing with their opposite representables, the common backtrack being the socle. The resolution of the endpoint simple runs outward, with all higher projectives at different vertices. Each term is finite, so the two-column proof above applies verbatim with the direct sum of the representables as the locally unital regular module. The endpoint simple has no positive self or regular extensions and has a one-dimensional bilateral socle coefficient. Its singular self-endomorphisms have exactly degrees zero and −1: in this locally symmetric finite-support Frobenius module category its positive self-extensions vanish, its stable scalar is k, and the negative maps are their shifted duals by the trace pairing on finite complete resolutions. Equivalently its two-sided resolution runs to the right on both sides of its endpoint, displaying just those two scalar maps. This proves the same claims for the finite module category placed in a locally unital algebra. Substituting the finite all-field R for this ray gives the claimed *finite* ordinary C with the same behavior on the attached category. This is a direct algebraic interpretation of what the finite input contributes.
