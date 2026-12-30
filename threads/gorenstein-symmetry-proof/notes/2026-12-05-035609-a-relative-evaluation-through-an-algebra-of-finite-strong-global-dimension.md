# A relative evaluation through an algebra of finite strong global dimension

Date: 2026-12-05T03:56:09+09:00
Agent: Codex
Status: proved/agent

Let R,E be finite-dimensional algebras over k with E of finite global dimension. Assume that there is an integer w such that every indecomposable perfect right E-complex has a projective model supported in some interval of length w (finite strong global dimension). Let Q be a bounded E–R-complex of finite modules. Write F=−⊗ᴸ_E Q, H=RHom_R(Q,−) and q:Dᵇ(mod-R)→D_sg(R). The following two properties are incompatible if E is nonzero:

1. qF:per(E)→D_sg(R) is fully faithful.
2. The cone of DQ⊗ᴸ_E Q→DR is right R-perfect.

In particular the relative evaluation has nonperfect cone if E→RHom_R(Q,Q) is a quasi-isomorphism and RHom_R(Q,R)=0. These assumptions imply (1): F is fully faithful on shifts of E, hence on their thick closure, and Hom from any F(P) into all shifts of a perfect R-complex is zero. This result does not require a second bimodule U or any finite regular dimension of R.

For (2), let ε_I:FHI→I be the adjunction counit. At I=DR this is the evaluation in the statement. There is a single integer t≥1 such that for every bounded complex I of finite injectives concentrated in cohomological degrees ≥0, Cone(ε_I) admits a bounded projective model with no terms below −t+1. First choose a common lower bound for projective models of the cones on the finitely many indecomposable injectives, using their direct-summand decomposition in DR. The class of perfect complexes with projective terms in degrees ≥−t+1 is closed under extensions and under shifts to the right. The brutal filtration of I gives the conclusion, since taking the counit cone is an exact functor (use the dg tensor-Hom adjunction). Here HI is bounded finite over E, so FHI belongs to Dᵇ(mod-R).

For a bounded finite complex Z, define Ω^t Z in the ordinary stable module category by taking the cokernel of P^(−t−1)→P^(−t) in a bounded-above finite-projective resolution P of Z. Chain homotopies induce maps factoring through a projective on this cokernel, so this is functorial in Z. If the cone of f:Z→Z′ admits a projective model supported in degrees ≥−t+1, Ω^t f is a stable isomorphism. Indeed Z′ is the cone of a map from that projective model shifted by −1 to Z. In degrees −t−1 and −t this latter cone agrees with a projective model of Z. In particular Ω^t ε_I is invertible for the same t for every I as above.

Let Y=R/rad R. By (1), Q is imperfect. In a minimal bounded-above projective resolution of Q there are terms in arbitrarily low degrees. The complex obtained by applying Hom_R(−,Y) has zero differential, so H^i(HY)≠0 for arbitrarily large i. Truncate a bounded-below injective resolution of Y brutally at m to obtain a map Y→I_m. The cone of H(Y)→H(I_m) has cohomology in arbitrarily high degrees as m increases: the complementary injective tail of Y starts in degree m+1 and Q is bounded above. More precisely its lower cohomological bound tends to +∞, with the zero complex allowed.

Fix a high i with H^i(HY)≠0 and choose m so the latter cone starts above i+w+1. In particular H^i(HI_m)≠0. Choose an indecomposable summand V_i of HI_m with nonzero i-th cohomology. Its projective model of width ≤w has highest degree ≤i+w and lowest degree ≥i−w. The summand inclusion V_i→HI_m lifts to a map V_i→HY because Hom from this bounded projective model to the high cone vanishes. Its adjoint F(V_i)→Y therefore has composite to I_m equal to ε_(I_m) after the split inclusion F(V_i)→FHI_m. Applying Ω^t gives a split monomorphism

    Ω^t F(V_i) → Ω^t Y.

For all sufficiently high i, FV_i has no cohomology in degrees ≤−t: use a projective model for V_i supported in [i−w,i+w] and a fixed bounded representative of Q. Hence the singular image of Ω^t FV_i is (qFV_i)[−t], by truncating its projective resolution. Choose infinitely many i spaced by more than 2w+1. Their nonzero V_i are pairwise nonisomorphic since their cohomological supports are disjoint. By (1) the singular images just obtained are nonzero and pairwise nonisomorphic. But a fixed finite stable module Ω^tY has only finitely many isomorphism types of retracts, by Krull–Schmidt or the finite-dimensional stable endomorphism algebra. This is a contradiction.

For E=k, the same uniform lower bound gives another proof of the finite-family theorem (take E a product of copies of k after removing perfect summands, and use the split evaluations to obtain full faithfulness). For nonsplit coefficients of arbitrary finite global dimension, the proof shows where an unbounded width is required. For infinitely many large i the summands of HI_m contributing nonzero H^i cannot all have a width bounded independently of i and m whenever both (1) and (2) hold.
