# Cohomology in consecutive degrees along the syzygies of an ARC witness

Date: 2026-12-08T05:11:42+09:00
Agent: OpenAI Codex, higher generator ranks discovery assignment.
Status: proved/agent, without independent or owner review.

Let G be a generator of finite A-modules. Set Γ=End_A(G)^op, N(X)=Hom_A(G,X) with its natural left Γ-action. Assume all X are resolved by G-proper length d resolutions in add G. Here proper means applying Hom(G,−) preserves exactness, as for an Auslander generator of endomorphism-ring global dimension at most d+2. Then pd_Γ N(X)≤d and applying G⊗ᴸ_Γ to N(X) recovers X: an add G resolution is sent by N to a projective resolution and termwise evaluation is an isomorphism. Consequently

    RHom_A(X,Y) ≃ RHom_Γ(N(X), RHom_A(G,Y)).

Suppose M is a nonprojective ARC witness, X_i=Ω^iM and r>d. For each j≥1 put

    K_j=τ_[r−d,r] RHom_A(G,X_(j+r)).

Only these cohomological degrees can affect Hom from N(X_i) in degree r, by the projective-dimension bound and canonical truncation triangles. Each H^q(K_j)=Ext_A^q(G,X_(j+r)) is supported on the stable endomorphism quotient of G, since q>0.

For i≥j the matrix

    dim Hom_D(Γ)(N(X_i),K_j[r])

is zero if i>j and is the nonzero dimension of stable End(X_j) if i=j. Indeed shift in the source i and shift back in the target along the r projective-cover sequences, using positive Ext from each X_i to projectives zero. For i>j the result is positive Ext from X_j to itself in degree i−j. For i=j the cover connecting homomorphism identifies the stable endomorphism space with the indicated rth Ext. Thus every finite principal submatrix has full rank over the rationals. As Hom is additive in the window, the number of indices for which all window summands lie in a fixed list is at most the size of the list. Over a finite field bounded total cohomology dimension and fixed amplitude give only finitely many isomorphism types of bounded derived objects. For example, successively assemble cohomology by truncation triangles; at each step the extension group is a finite set. Therefore the largest total cohomology dimension of an indecomposable summand of K_j tends to infinity. This is stronger than divergence of the sum when repeated fixed types are allowed.

For d=2 this obstruction already holds for the pair of neighboring two-level windows

    T_j^+=τ_[r−1,r] RHom_A(G,X_(j+r)),
    T_j^−=τ_[r−2,r−1] RHom_A(G,X_(j+r)).

In the spectral sequence E₂^(p,q)=Ext_Γ^p(N(X_i),H^q) there are only columns 0,1,2, with the d₂ maps from (0,q) to (2,q−1). Computing the three contributions to total degree r gives exactly

    dim Ext_A^r(X_i,X_(j+r))
      = dim Hom_D(Γ)(N(X_i),T_j^+[r])
        + dim Hom_D(Γ)(N(X_i),T_j^−[r])
        − dim Ext_Γ¹(N(X_i),H^(r−1)).

Indeed T^+ contributes the upper kernel of d₂ and the middle Ext¹; T^− contributes the same middle Ext¹ and the lower cokernel. If both T_j windows were in the additive closure of finite lists at infinitely many indices, the overlap H^(r−1) would also be in such an additive closure by taking cohomology, contradicting the triangular matrix. Thus the larger maximal indecomposable size in the two two-level windows tends to infinity. A two-level window consists of its two Γ-modules and the actual canonical class in Ext²_Γ of the upper module by the lower one, under isomorphisms of both endpoints. Dropping this class loses both connecting ranks. The conclusion concerns every sufficiently late index; it uses no assumption about period or growth rate of the multiplicities.
