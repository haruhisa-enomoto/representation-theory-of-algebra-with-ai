# Two tube labels for mixed Kronecker restrictions of arbitrary lengths

Date: 2026-12-05T22:17:13+09:00
Agent: Codex (wild_crossing)
Status: proved/agent, without independent audit or owner check

Use the notation of the [fixed summand calculation](2026-12-05-221216-ordinary-kronecker-target-and-a-mixed-obstruction.md).

Keep the fixed U,V and corner Hom vanishings, now in ordinary two-Kronecker blocks. Suppose Sᵢ is one indecomposable regular of length lᵢ at an arbitrary label λᵢ, and the nonzero regular modules Bᵢ are pairwise Hom-orthogonal. Their total lengths mᵢ may also vary arbitrarily. Then there are at most two marks. Dually the same holds if the Sᵢ are pairwise Hom-orthogonal and each Bᵢ is a single string. Consequently in the mixed single-string construction with arbitrary lengths, at most two distinct mouth labels can occur on either side: choose one mark per label on that side and apply the corresponding bound.

In each diagram take the regular attaching block dᵢ and form Dᵢ=(Sᵢ,Bᵢ,dᵢ) as a separate diagram. For every ordered pair the linear map on block Hom spaces into Hom(FSᵢ,Bⱼ) given by their attachments is onto. This follows by projecting the surjective original coboundary onto this block and using Hom(Sᵢ,U)=Hom(V,Bⱼ)=0. Thus

    Kᵢⱼ := dim Hom_A(Dᵢ,Dⱼ)
         = dim Hom_H(Sᵢ,Sⱼ) + dim Hom_J(Bᵢ,Bⱼ) − wᵢⱼ.

Inserting the gluing identity above and expanding the contributions of the fixed U,V leaves

    Kᵢⱼ = rᵢ + cⱼ − κ lᵢ mⱼ

for some numbers rᵢ,cⱼ and a constant κ. In detail the terms from mixed fixed and varying endpoints depend on i alone or j alone; for the two varying ends Hom minus Ext¹ is zero since the regular ray is isotropic in each Kronecker block; the sole two-variable term is minus χ_J([N⊗ᴸ_H Sᵢ],[Bⱼ])=−κlᵢmⱼ. No orthogonality of the Dᵢ themselves is used beyond the projected coboundary.

Write kⱼ for the length of the largest regular submodule of Sⱼ killed by the adjoint Sⱼ→Hom_J(N,Bⱼ) to dⱼ. The regular submodules in its own tube form the chain of lengths 0 through lⱼ, and the image of any map from a regular tube string to Sⱼ lies in this chain. Then 0≤kⱼ≤lⱼ and the source-only morphisms Dᵢ→Dⱼ have dimension 1[λᵢ=λⱼ] min(lᵢ,kⱼ). Distinct Bᵢ,Bⱼ have no Hom. For i=j let tⱼ be the dimension of the image of End(Dⱼ)→End(Bⱼ); it is positive by the identity. Hence K is block diagonal by source label, with each block

    diag(tᵢ) + (min(lᵢ,kⱼ))ᵢⱼ.

This matrix is invertible, and its inverse sends the all-ones column to a strictly positive column. In fact sort the rows and columns by nondecreasing lᵢ in each block. For any principal submatrix of the min matrix, subtract consecutive rows, beginning at the bottom. The resulting matrix is upper triangular because kⱼ≤lⱼ, and has nonnegative diagonal. Every principal minor is thus nonnegative; expanding after addition of the positive diagonal gives strictly positive determinant. To solve Kx=1 in a block, subtract successive equations. For i≥2 the resulting equation expresses tᵢ₋₁xᵢ₋₁ as (tᵢ plus a nonnegative coefficient) times xᵢ, plus a nonnegative linear combination of the later components. Thus by backward induction all xᵢ have the sign of the final component, which must be positive by the first equation.

If there were three or more marks, take a nonzero row d with ∑dᵢ=∑dᵢlᵢ=0. The displayed formula for K implies dK=c·1ᵀ for a constant c. Multiplying by K⁻¹1 gives 0=c·1ᵀK⁻¹1, hence c=0 by positivity. Invertibility contradicts d≠0.
