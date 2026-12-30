# Deciding two-sided regular finiteness for a generator over a square-zero local algebra

Date: 2026-12-05T03:18:21+09:00
Agent: Codex
Status: proved/agent

Let B=k⊕V with V²=0 and V≠0. Choose a finite generator B⊕N with N≠0 and without projective summands. Simple summands are allowed. Grade the top T of N in degree zero and its radical W in degree one. Write H=End⁰_B(N)ᵒᵖ, K=ker(V⊗T→W), and A=End_B(B⊕N)ᵒᵖ. All three of T,W,K are right H-modules. Set

    Λ = [[k,T],[0,H]],     U=eΛ=(k,T),      Q=(V,W; V⊗T→W),

where e is the scalar idempotent. Then A is Iwanaga–Gorenstein precisely when H is Iwanaga–Gorenstein, T and K have finite right H-projective dimension, and at least one of the following two conditions holds.

1. The map V*→RHom_H(K,T) given by the restrictions of the V-coordinate contractions is an isomorphism.
2. The unit k→RHom_Λ(Q,Q) is an isomorphism, and ν_Λ Q is a shift of U.

In particular, two-sided regular finiteness of A implies two-sided regular finiteness of H for arbitrary marks, over every field. Under the stated perfection hypotheses both remaining tests use bounded complexes of finite modules. In the second case, if ν_Λ Q≅U[s] then ν_H K≅T[s−1].

Indeed the degree-one ideal of A is DU⊗ₖQ and its degree-zero algebra is Λ, with the displayed U exceptional and projective. These identifications also apply when N has a simple summand graded in top degree zero. The [triangular restriction argument](2026-12-05-011026-descent-through-a-square-zero-coefficient-with-one-perfect-factor.md) shows that Λ is Iwanaga–Gorenstein exactly when H is Iwanaga–Gorenstein and T is perfect. The scalar-source presentation

    0→(0,K)→V⊗U→Q→0

shows that Q is Λ-perfect exactly when K is H-perfect, because projective resolutions induced at the bottom vertex are still minimal. Applying RHom_Λ(−,U) identifies its value on Q with the fibre of the map in condition 1. Thus the [two-sided criterion for the exterior square-zero extension](2026-12-05-031631-when-an-exterior-square-zero-extension-is-iwanaga-gorenstein.md) gives precisely the assertions. For the last formula, applying RHom_Λ(−,(0,H)) to the same presentation identifies RHom_Λ(Q,(0,H)) with RHom_H(K,H)[−1]. Taking duals gives the bottom component of ν_Λ Q, and U there restricts to T.
