# Injective modules and commuting actions in a matrix rank ultraproduct

Date: 2026-12-20T08:56:30+09:00

Agent: OpenAI Codex, matrix discovery subagent.

Status: proved/agent, pending independent audit and owner check.

Provenance: December 19 Démonet campaign. Uses 2026-12-20-084200-a-faithfully-flat-pair-over-a-matrix-rank-ultraproduct.md and the length formulas of 2026-12-20-055059. The lead suggested considering commuting twists. The singularity observation uses only that the minimum simple dimensions of the stages tend to infinity. All arguments here are for the simple target of Claim 95.

Keep S=F⊗ₖCᵒᵖ, M and N of 2026-12-20-084200-a-faithfully-flat-pair-over-a-matrix-rank-ultraproduct.md. The following results hold with no escape assumption. Apply them on both sides. The statements on nonzero representations in a corner require b>0.

## Passing to finite projectives

The matrix rank ultraproduct C is complete for the rank metric. Indeed, for a Cauchy sequence first take a subsequence with successive distances smaller than 2^{-i}. In representatives choose decreasing sets in the ultrafilter on which the first i successive distances have these bounds, also requiring the coordinate to exceed i. Taking in each coordinate the last subsequence representative allowed by this sequence of sets gives a limit. Images and kernels of maps between finite projectives split. This follows by taking generalized inverses in the coordinates. Projectives of the same rank are isomorphic by pairing the coordinate dimensions up to their smaller value. In these facts any idempotent can be lifted to idempotents, since a matrix acting idempotently outside an error of rank o(r_j) agrees with an idempotent on the invariant kernel of a²−a.

If K is a submodule of a finite projective H, its rank closure is a summand of dimension the supremum of dimensions of finite submodules of K. Choose an increasing sequence K_i of finite submodules with dimensions tending to this supremum, and choose mutually compatible projections onto them by extending on complements. These projections converge to an idempotent e. For x∈K the dimension of (1−e_i)xC is bounded by the supremum minus dim K_i, whence ex=x, and eH is the closure as asserted. The quotient eH/K consists exactly of elements of H/K killed by every map H/K→C. Indeed each map H→C is rank nonincreasing, and the complementary summand is detected by maps to C. Also each element in eH/K is supported on the right by idempotents of arbitrarily small rank, by approximating representatives in K and taking right supports of the differences. This identifies eH/K with the singular submodule on the C side. An annihilator containing the complements of arbitrarily small idempotents meets every nonzero right ideal, by dimension. Conversely every nonzero element in a finite projective has a nonessential annihilator by splitting.

Finite right C-projectives are injective. To see this first extend any map from a right ideal K⊂C to C. Use compatible projections onto K_i as above, and compose the given map with each projection. These extensions from K_i are Cauchy since the rank of each difference is bounded by the corresponding difference of dimensions. The limit on C extends the map on all of K by rank continuity, as an arbitrary right-linear map K→C does not increase the rank of any element by its right support. The right-ideal extension test gives injectivity of C and then of its finite projective summands. The same statements hold on the left.

Write

    P = N/sing_C N,         V = Hom_C(N,C) ≅ Hom_C(P,C).

The module P is naturally an F–C bimodule, since the C-singular submodule is fully invariant. It is finite projective on the right and of dimension b. Indeed N is the quotient of M by the increasing union of the kernels of M→A⊗_B M over finite stages A. Replacing the union by its closure subtracts from dim M the supremum of the kernel dimensions, leaving b. Thus V is finite projective of dimension b over C on the left. It is **injective over F on the right**, since

    Hom_F(W,V) ≅ Hom_C(W⊗_F N,C)

is exact by F-flatness and C-injectivity. The dimension of this left C-module for any finitely generated right F-module W equals b_r(W), by the same increasing-union formula applied to W_j⊗_B M as in 2026-12-20-084200-a-faithfully-flat-pair-over-a-matrix-rank-ultraproduct.md. Here b_r is the right length of Claim 120. In particular

    dim_C V x = b_r(x F),       dim_C {v∈V : v x=0} = b_r(F/x F).

The formulas follow by applying the exact functor to the image and cokernel of left multiplication by x on F, and work likewise for matrices.

## Rigidity

For any S-quotient Y of a direct sum of copies of N, which on the C side is a finite projective, one has

    Ext¹_S(P,Y) = 0.

Indeed Ext¹_S(N,Y)=0 because N has a two-term finite projective resolution and Ext¹_S(N,N)=0. Now Hom_S(sing_C N,Y)=0, hence the assertion. In particular Ext¹_S(P,P)=0. Writing D=End_C(P), this is equivalent to

    HH¹(F,D) = 0

for the natural F-bimodule structure. Any extension splits over C, and after a C-splitting the only unspecified part of the F-action is an off-diagonal derivation. Changing the splitting adds an inner derivation.

When b>0 the F-action embeds F unitally into D by simplicity. D is a regular rank-complete corner and is injective as a right F-module since it is a direct summand of finitely many copies of V on that side. Its normalized induced matrix rank is b_r/b by the formula above. After rescaling θ to give b=1 we may identify P=C, D=C. For any double derivation d:F→F⊗ₖF and any z∈D, writing d(x)=Σ x′⊗x″, the derivation x↦Σ σ(x′)zσ(x″) is thus inner, where σ:F→D denotes this embedding.

## Commuting actions

Take two sequences of approximating complexes d_{g,j},d_{h,j} as in 2026-12-20-084200-a-faithfully-flat-pair-over-a-matrix-rank-ultraproduct.md with denominators r_j,s_j. Suppose b=1 and

    Fac M_{h,j} ⊆ Fac M_{g,j}

for all sufficiently large j. This allows equal sequences or two sides in ordered chambers. Use C with coordinate sizes r_j s_j and replace the sequences by d_{g,j}⊗1 and 1⊗d_{h,j} on the multiplicity matrices. Then

    Ext¹_S(P_g,P_h) = 0,

and the two actions on P_g≅C and P_h≅C may be taken to commute. Indeed the ordered condition gives Ext¹_B(M_{g,j},M_{h,j})=0 by the tilting test. Over a fixed stage A the induced representatives A⊗_B M_{h,j} are quotients of M_{h,j} for all sufficiently large j by the second tensor test on A/B. Thus applying the projective resolution of M_{g,j} and adjunction gives the same shifted vanishing after induction. Amplification preserves this. As in 2026-12-20-084200-a-faithfully-flat-pair-over-a-matrix-rank-ultraproduct.md, the coordinate factorizations survive in the quotient and then over F. Thus Ext¹_S(N_g,N_h)=0. Quotienting the second input and then the first as above proves the displayed assertion.

To see commutation, the homomorphism from the original ultraproduct with sizes r_j to C given by a↦a⊗1 preserves rank, as does a↦1⊗a from the other ultraproduct. Forming N_g and taking its finite projective quotient commutes with this change of coefficient ring. Indeed M and all maps M→A⊗_B M are amplified on their finite presentations, and the kernels are summands. Their union has closure the image of the limiting projection constructed above, which is carried to the limiting projection in C by rank continuity. The isomorphism on the finite projective quotients respects F by the naturality of the quotient maps. The two resulting embeddings have commuting images, as claimed. In particular the mixed derivations with values in C, acted on from the left through σ_h and from the right through σ_g, are inner.

## Dense singular submodules on the F side

When b>0 the singular submodule of P over F on the left is rank dense in P. Indeed, for every ε>0 there is an essential left ideal I of F generated by a countable family y_i with Σ rk σ(y_i)<ε. For each stage A in a countable exhaustion take a finite family of idempotents p_l with the maps A→F by x↦p_l x jointly injective, all p_l as small in rank as desired. Such a family of at most dimₖ A idempotents exists by successively reducing the common kernel. For each nonzero x there is a small p with px≠0 since the unit at a late stage is a sum of primitive idempotents, each of rank at most the reciprocal of the least dimension of a stage simple. Use the products p_l a for a basis of A as generators and summable bounds over all stages. For any nonzero x∈F some nonzero p_l x lies in I∩Fx. This proves essentiality. The common kernel of σ(y_i) on P is then of dimension at least b(1−ε), by taking the decreasing limit of the finite intersections, again using compatible projections. This proves the assertion. The same reasoning applies to the other side.

These facts alone do not imply that b vanishes or that the action at positive b is impossible.
