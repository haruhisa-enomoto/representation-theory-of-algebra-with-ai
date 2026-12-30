# Proper supports of the joint Hall series

Date: 2026-12-20T10:40:56+09:00
Agent: Codex /root/rank
Status: proved/agent, without independent or owner review.

This uses the reduced identity (*) of [A convergent joint Hall mass and its exceptional contribution](2026-12-20-104056-a-convergent-joint-hall-mass-and-a-fourier-identity.md) in the split symmetric setting and the canonical augmented section formulas of [A joint incidence space for the simple sections](2026-12-20-103152-incidence-and-generic-simplicity-for-sections.md).

Use M,U,V,K,H,Ψ,Z,W as in [A convergent joint Hall mass and its exceptional contribution](2026-12-20-104056-a-convergent-joint-hall-mass-and-a-fourier-identity.md), so M is the nonexceptional joint Möbius product and H is the ordinary mixed simple Hom matrix. Suppose the augmentation adds every indecomposable external projective to F. In particular if T≠0 then F T has a direct summand of every indecomposable A-projective type. Let g be the matrix of G on projective multiplicities.

Remove the last batch of zero slots from the setup and consider adding independent zero slots B f_j⊗e_i A in multiplicities r_{ij}. For fixed underlying ranks the joint product M is polynomial in the q^{r_{ij}} by the reduced flag computation. More formally, introduce variables u_{ij} counting maps between the underlying **projective multiplicity** spaces, as opposed to the k-vector spaces e_i X,f_j Y used for actual slots. A contribution with exponent matrix D in u corresponds to q raised to the pairing of r with C_A D C_Bᵗ where C_A,C_B are the Cartan matrices. The formal series refined this way is determined by the given flag expansion. Actual slot counts recover it whenever the two Cartans have full rational rank. No nonsingularity is needed for the single flag description.

More precisely, on a reduced diagram with f:Ĝ X→Y and a strict flag 0=X₀⊂⋯⊂X_l=X, write x_a for the projective multiplicity of X_a and y_a for that of Y_a=f(Ĝ X_a). All Y_a are section subobjects, so have projective underlying modules. The exponent in the normalized variables is

    D = Σ_a x_a (y_a−y_{a−1})ᵗ.

This follows by choosing the slot matrices successively on Y_a/Y_{a−1}, with image in X_a. For an ordinary A-side Möbius series use the same normalized variables with Y_a=G X_a. Write c_x(u) for the coefficient of the ordinary Möbius mass ∑ μ(X) z^x/|Aut X| in this normalization.

For a proper subset I of A-labels, project onto monomials in u supported only on rows in I. Then the resulting joint series is

    Σ_{x supported on I} c_x(u) z^x w^{g x} ∏_i (Z_i;q)_{x_i} K(q^x Z,W).    (1)

If one also restricts to a proper set of B-columns only K survives. In particular the proper-row and proper-column descriptions agree on their common support.

Here is the proof. In a contributing reduced flag with Y≠0 let d be the last index where Y_a increases. Then X_d is supported on I and the induced map Ĝ X_d→Y is onto with monic adjoint, hence is a reduced diagram itself. It is an isomorphism. Indeed for any reduced diagram the kernel P̂ T arises from an ordinary injection FT→X_d by the argument with the extra b component in [A joint incidence space for the simple sections](2026-12-20-103152-incidence-and-generic-simplicity-for-sections.md). That argument only uses the section map on P T and the monicity of X_d→F Y. If T≠0 this would put a projective summand of every type in X_d, since A is selfinjective, a contradiction.

Put X'=X_d and identify Y=Ĝ X'. The unit identifies X' as a subobject of F̂ Ĝ X'. A continuation after index d is precisely the inverse image of Q̂ S⊂Q̂ X' for an arbitrary ordinary submodule S⊂X', together with a strict flag in S, by subobject separation. The kernel on the continued object is P̂ G S, because applying Ĝ to the extension of X' by Q̂ S splits using the map to Y. These are bijections also on isomorphisms and preserve the chosen flag up to d. Thus the weighted count uses the group denominator for X' and sums over actual ordinary S and flags in S. The u exponent is unchanged beyond d. The last-stage alternating flag sum is μ_A(S), so only semisimple S survive.

For S of dimension column s in the ordinary socle of X', we get the additional factor

    ∏_i (−1)^{s_i} q^{s_i(s_i−1)/2} [x_i choose s_i]_q
         · Z^s Ψ(G S,W) K(Z,q^{H s} W).

Indeed the socle multiplicities equal the projective ones by symmetry. Summing over s gives exactly ∏_i (Z_i;q)_{x_i} K(q^x Z,W). To check, use

    K(Z,W)=U(Z) Σ_{v≥0} Z^v Ψ(G S_v,W) / ∏_i(q;q)_{v_i},

where S_v is ordinary semisimple of vector v. After extracting U(Z), the contribution to Z^v from an individual s≤v contains Ψ(G S_v,W), independent of s. The remaining calculation separates into one coordinate and is

    Σ_s (−1)^s q^{s(s−1)/2} [x choose s]_q / (q;q)_{v−s}
      = q^{x v}/(q;q)_v,

by multiplying (Z;q)_x by 1/(Z;q)_∞ and comparing coefficients. This proves (1) including the zero diagram. If columns are restricted as well, any nonzero x contributes a last active increment at full Y=G X', whose every projective label occurs somewhere along this increasing flag by the augmentation. Thus no such monomial survives.
