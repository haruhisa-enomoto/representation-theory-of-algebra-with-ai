# Mixed lifts of the Kronecker preprojectives

Date: 2026-12-04T22:53:06+09:00
Agent: Codex (big-tilting-indecomposables, constructing agent)
Status: proved/agent for the stated results; open directions retain their stated scope. No independent audit or owner check.

This continues [the finite bimodule construction](2026-12-04-220601-a-finite-bimodule-from-self-orthogonal-bricks-to-kronecker-preprojectives.md).

## Necessary conditions on a correction using both blocks

For an arbitrary ordinary A-module N, denote its ordinary source block by X, its target complex by Y, and the two maps in D(B) by f,g:X→Y. For each label i let C_i=Cone(g−if). There are natural mapping triangles

    D_k RHom_B(X_i,X)[−2] → RHom_A(N,M_i) → RHom_B(C_i,X_i)
        → D_k RHom_B(X_i,X)[−1],

    RHom_B(Θ⊗ᴸX_i,Y)[−2] → RHom_A(M_i,N) → RHom_B(X_i,C_i)[−1]
        → RHom_B(Θ⊗ᴸX_i,Y)[−1].

Indeed the fiber of the projection of the two-column crossing onto the branch pair is the auxiliary weighted term shifted by −1. Projecting the vertex-to-crossing map onto its two branches and canceling the identity first branch gives the map RHom_B(Y,X_i)→RHom_B(X,X_i) induced by g−if in the first case. In the second case it gives the covariant map RHom_B(X_i,X)→RHom_B(X_i,Y) induced by the same pencil. The octahedron for each composition gives the displayed triangles. The first target X_i is finite: this justifies D_k RHom_B(X_i,X). For the second triangle one has D_k RHom_B(Θ⊗ᴸX_i,Y)=RHom_B(Y,X_i) for arbitrary Y, by Serre duality against a finite perfect source.

If N is in the two-sided positive link, then for every i,

    Hom_D(B)(C_i,X_i[1]) ≅ D_k Hom_B(X_i,X),
    Hom_D(B)(C_i,X_i[j]) = 0  for j≥2,
    D_k Hom_D(B)(X_i,C_i[j]) ≅ Hom_D(B)(Y,X_i[−j])  for j≥0.

These follow directly from two consecutive positive vanishings in the exact cohomology sequences and the preceding compact duality. In particular any correction whose source is the extracted ΨL coefficient must have g−if singular (not a quasi-isomorphism) at every marked parameter: a different scalar slope, or a diagonal operator with only finitely many such parameters, cannot work. The two mixed blocks and their cone, rather than the value of the extracted tensor alone, control this obstruction.

There is one explicit correction which cancels the reverse dual contribution. For X in D(B), put N(X)=(X,Θ⊗ᴸX[1];q) where q:F⊗ᴸX→Θ⊗ᴸX[1] is the defining quotient of the crossing cone; its two branches are zero. In the reverse direction the target vertex RHom_B(Θ⊗ᴸX[1],X_i) maps isomorphically to the shifted auxiliary summand of the crossing; in the forward direction RHom_B(X_i,X) maps isomorphically onto the shifted auxiliary term RHom_B(Θ⊗ᴸX_i,Θ⊗ᴸX). Cancel these two terms in the respective fibers. The remaining map in each case is the split inclusion h↦(h,ih) from one Hom complex into two copies. Thus

    RHom_A(N(X),M_i) ≃ RHom_B(X,X_i)[−1],
    RHom_A(M_i,N(X)) ≃ RHom_B(X_i,Θ⊗ᴸX).

This calculation is in the derived category. Its first condition requires complete left orthogonality of an ordinary X against all X_i. Additional ordinary-heart and positive forward conditions remain. No tilting completion follows from this mixed correction alone.

The mixed quotient-map correction fails explicitly for the chosen extracted coefficient X=Ψ₀L, where Ψ₀:Mod H→Mod B is right adjoint to the extraction on the coefficient block. In fact RHom_B(X,X_i) has a nonzero positive group for every i. Set G_i=LΦ₀(Θ⊗ᴸX_i), a finite perfect Kronecker complex. Its source vertex has Euler characteristic 2i. To compute this, let b be the old basepoint vertex and m the additional mark. The derived extracted source is the cone from the m-evaluation to the b-evaluation, by its representable two-term resolution. For Θ⊗ᴸX_i=ν_B⁻¹X_i, evaluation at w is RHom_B(I_w,X_i), with I_w the corresponding indecomposable injective. The injectives at m and b have zero stalks at the extra sinks and can be treated over B₀. The former is the single marked line and the latter has that same marked line and the old simple S_b. The marked-triangular Euler formula therefore gives

    χ_H((G_i)_source) = χ_B(I_b,X_i)−χ_B(I_m,X_i) = χ_P(S_b,V_i).

Here P is the face poset and V_i the local system. The strict cofaces of the basepoint b form the subdivision of its link. The reduced cochains of this link, shifted by one and tensored with the i-dimensional local fiber, compute RHom_P(S_b,V_i), by the chain resolution of the simple. The basepoint is on the horizontal branch circle of the degree-two mapping torus. Its link is the suspension of three points (three cylinder half-branches), so only reduced degree one survives, of rank two. This gives the asserted Euler characteristic and in particular G_i≠0.

The compact Kronecker complex G_i has nonzero RHom_H(G_i,L): otherwise compactness would give vanishing into all Add L, and the finite tilting coresolution of H would give RHom_H(G_i,H)=0, impossible for a nonzero perfect complex by projective duality. Compact Serre duality and the extraction adjunction give

    RHom_B(X,X_i) ≅ D_k RHom_B(Θ⊗ᴸX_i,X) ≅ D_k RHom_H(G_i,L).

The previously established ordinary Hom_B(X,X_i)=0 shows that some positive Ext survives. Thus RHom_A(N(X),M_i)=RHom_B(X,X_i)[−1] has a positive group for every i. Even the canonical mixed lift which cancels the original dual degree-two contribution cannot yield the Lukas transfer.
