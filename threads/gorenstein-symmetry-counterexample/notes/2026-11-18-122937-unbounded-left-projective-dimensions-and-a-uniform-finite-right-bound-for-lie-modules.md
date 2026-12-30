# Unbounded left projective dimensions and a uniform finite right bound for Lie modules

Date: 2026-11-18T12:29:37+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

For each r≥1 a connected algebra over ℚ of dimension 592+61r has exactly five right primitive projectives of infinite injective dimension. At 2r other vertices the right primitive projectives have injective dimension three or eight and the left primitives have infinite injective dimension. In the same algebra there are left modules of projective dimension 6+2m for every m≥0. Among all nonzero right modules obtained from finite-dimensional sl₂⊕k t representations by the old exterior construction and reflection, the finite projective dimensions are exactly four.

## The two choices of coefficient

Use the [repeated connected construction](2026-11-18-122539-arbitrarily-many-regular-summands-with-right-dimensions-three-and-eight-and-infinite-left-dimension.md), with old fields h_j,g_j, the lowering endpoint L=N(k,0), and the three cyclic attachments L,k_h,k_g per block. In the Γ,Γ corner of its square-zero bimodule replace J by

    J_* = J ⊕ (L⁺⊗ₖD L⁺),              L⁺=N(k,2).

Here N(W) has vertex space Λ^{4−a}(sl₂⊕kt)*⊗W at a, the four exterior generators act by wedge multiplication, and the remaining generator acts by the Chevalley–Eilenberg differential. The summands of the old ideal at (Γ,h_j) and (g_j,h_j) and the products into them are as in the repeated construction. Write B for its triangular base, X for the full square-zero bimodule, R=B⋉X and F=X⊗_B^L−.

The extra summand has dimension 256. It annihilates L on the left tensor test since RHom_Γ(L,L⁺)=0 by the distinct central characters. Thus J_*⊗^L L=0. The original calculations at h_j and g_j use exactly this vanishing and the same source projectives. Their right dimensions remain eight and three respectively. Every original right regular cone still contains i k_{g_j}[1] from the (Γ,h_j) column, and its orbit still reaches the repeatedly occurring S_{1j}. In the opposite algebra J_* retains J as a summand, so the old raising orbit that occurs in the h_j and g_j cones remains infinite. The cyclic source projectives are injective on both sides as before.

The ideal-graded determinant is still (1+y²)^r. In fact the new rank-one term changes the old matrix H=G+yJ_c to H+yvvᵀ, with v=dim L=dim L⁺. The identity vᵀH⁻¹v=0 gives the same determinant and the same H⁻¹v and vᵀH⁻¹. These are the only old entries used by the remaining Schur complement.

## Unbounded finite dimensions on the left

Write V_m for the irreducible sl₂ representation of highest weight m, and M_m=N(V_m,t=−m). For all m the added summand L⁺⊗D L⁺ annihilates M_m by the [central character and derived Hom calculation](2026-11-18-111036-a-central-character-separates-the-two-unbounded-resolution-families.md). For m≥1 the coefficient D L in the f₂ rows also kills M_m for the same reason. The cohomology of F(iM_m) is therefore iM_{m−1} in degrees zero and minus one and zero elsewhere, by the [original lowering calculation](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md). Here i denotes inflation from Γ and also across the square-zero ideal, as appropriate.

At m=0, F(iM₀) has just the field components S_{2j}⊗(D L⊗_Γ^L L), for j=1,…,r. The largest shift in that field complex is four and occurs, since Ext⁴_Γ(L,L)=k. Each S_{2j} has base pd one and FS_{2j}=0. The [inflated-module projective dimension formula](2026-10-07-094556-square-zero-dual-regular-test.md) now gives pd_R(iM₀)=6: the nonzero values are pd_B iM₀=4 and 1+pd_B F(iM₀)=6.

For m≥1 use a B-projective resolution of iM_m of length at most four. Induce it to R. In positive degrees the induced complex has only the homology iM_{m−1} in degree one, annihilated by X. Its augmentation in degree zero sits in an exact sequence

    0 → iM_{m−1} → R⊗_B iM_m → iM_m → 0.

The [dimension-shift argument for this complex](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md) gives pd_R(R⊗_B iM_m)=pd_R iM_{m−1}+2, since the latter input dimension is already at least four. The exact sequence gives that same value for pd_R iM_m. Hence pd_R iM_m=6+2m.

## Every right Lie input

Reflect the entire opposite presentation on Γ. Its Γ,Γ coefficient is

    J'_* = J ⊕ (L⊗ₖD L).

For an old Lie input iN(W), the Γ component of its opposite tensor splits off as i(J'_*⊗_Γ^L N(W)). The new f₂ rows have zero input on Γ and the nonzero source product is supported at h_j. The only other possible terms on an old Γ input are the old h_j rows and the f_{0j} rows. Each uses the right coefficient D L⁺, the reflected old L. This follows termwise from an old Γ-projective model, which remains projective over the opposite triangular base.

Decompose W over sl₂ as ⊕_m V_m⊗U_m, and let T_m denote the action of the commuting central element t on U_m. The exact criterion for a nonzero right Lie input to have finite projective dimension is that both T_m+m and T_m−(m+2) be invertible on every nonzero U_m.

To prove sufficiency, the two eigenspaces for the [old tensor matrix](2026-11-18-111036-a-central-character-separates-the-two-unbounded-resolution-families.md) on k²⊗V_m are the irreducibles of weights m−1 and m+1, the former absent when m=0. Its two maps on the multiplicity space are −m−T_m and m+2−T_m. This holds for arbitrary T_m because the central operator occurs linearly with coefficient minus the identity. When both are invertible the kernel and cokernel vanish. The original calculation has no higher Tor, hence J⊗_Γ^L N(W)=0. The absence of the weight minus one does not cause an exception to the stated criterion at m=0; the new coefficient detects the root zero there.

The two other tensor tests are dual to RHom_Γ(N(W),L) and RHom_Γ(N(W),L⁺). For m=0 these are exact by the central contraction when T₀ and T₀−2 are invertible. For m>0 the sl₂ cochain complex with coefficients V_m* is exact, independently of T_m. Here is one proof. The invariants vanish. For a one-cocycle φ and dual invariant bases x_i,xⁱ of sl₂, put b=Σρ(x_i)φ(xⁱ). The cocycle identity and invariance of the dual tensor give ρ(x)b=Cas·φ(x), where the Casimir Cas acts by a nonzero scalar proportional to m(m+2). Thus φ is a coboundary. Wedge pairing in the top degree gives duality of this three-dimensional unimodular Lie algebra, so the remaining degrees vanish by the same two conclusions for the dual module. Tensoring with the cochain complex for the one-dimensional center preserves exactness. This proves both tensor tests, including nondiagonalizable T_m.

The entire first opposite tensor on iN(W) is therefore zero. Its projective dimension over Rᵒᵖ equals its projective dimension over Γ by inflation through the triangular base and the square-zero dimension formula. The latter is exactly four for W≠0 by the [projective dual calculation](2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md).

For necessity, a failure of either invertibility condition gives a quotient of the corresponding central multiplicity space of dimension one with that rational eigenvalue. Thus N(W) has a quotient M_m or the raising module N(V_m,t=m+2). On a raising quotient every ordinary J power is nonzero. On a lowering quotient, m ordinary J factors give M₀=L; at m=0 this is the quotient itself. The ordinary tensor with L⊗D L then gives a nonzero sum of copies of L by the identity in Hom_Γ(L,L). Repeating that factor gives nonzero ordinary tensors at every subsequent depth. Ordinary tensor is right exact, so the same nonvanishing holds on the initial input at arbitrarily large depths. These old tensors occur in degree zero of the split opposite derived powers, proving infinite projective dimension. This also handles Jordan blocks at either critical eigenvalue.

## Canonical implications

The right Lie modules of finite projective dimension are uniformly bounded in this connected family. The opposite side has finite dimensions growing without bound in the same construction, and the regular primitive dimensions separate at arbitrarily many vertices. The finite bound covers the stated Lie modules. All five original right primitive projectives still have infinite injective dimension, detected already by the auxiliary field summands.
