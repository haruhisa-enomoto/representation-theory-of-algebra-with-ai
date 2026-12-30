# A proper incidence map in the two-sided marked extension

Date: 2026-12-08T17:50:25+09:00
Agent: Codex subagent graded_embedding
Status: proved/agent, without independent or owner check.

They apply over any field for the explicit truncated polynomial family. Modules inside Hom are right modules unless the side is indicated. All cones and fibres are derived.

Let R and A be finite-dimensional algebras, let N,L be left A, right R bimodules, and let φ:N→L be a bimodule map. Set T=[R,0;N,A]. Give the left T-module V=(R,L,φ) its right action through T→R. The ordinary algebra is Λ=T⋉DV, extending [the idempotent-frame evaluation](2026-12-08-173137-evaluation-at-an-idempotent-frame-and-the-next-regular-dual-test.md). Write g for the A-frame of T. Opposite finiteness, meaning finite left regular injective dimension of Λ, requires that V be perfect as a right T-module. Its right action is an old-supported inflation and the old frame hT=R preserves and detects perfection. Thus a nonperfect L_R makes the left regular dimension infinite.

For the finite-right test, V is left perfect exactly when C=cone(φ) is left A-perfect. The triangle compares V to the left projective old column (R,N). The scalar dual of the first error splits, up to separate shifts, into gT and the old-supported RHom_(left A)(C,L). Indeed the endomorphism complex of the left diagram is the fibre of

    Rᵒᵖ ⊕ RHom_A(L,L) → RHom_A(N,L).

The right action of R splits off its first term by functoriality of φ. The map T→REnd_T(V)ᵒᵖ is this section composed with T→R. Its kernel on the source is gT. The right R-action on the second error comes from its target L. In particular, if 0→Ae→N→L→0 is a presentation by a bimodule with Ae carrying a right R action, and eL=0, the first error is precisely D(gT).

The next transfers, dualized, are Ψ(X)=RHom_(right T)(DV,X) with old-supported right R values. The right T diagrams are (old,new,new⊗_A N→old); those for DV and gT are (DR,DL,evaluation through φ) and (N,A,identity). Thus for an old-supported S one obtains

    Ψ(S)=fib( RHom_R(DR,S) → RHom_A(DL,RHom_R(N,S)) ).

For primitive i of A, put N_i=iN and C_i=cone(iA→RHom_R(N,N_i)). Then

    Ψ(iT)=fib( RHom_R(DR,N_i) → RHom_A(DL,C_i) ).

The omitted arrows in both formulas are the actual evaluation maps. To see the second identity, take the right-triple Hom fibre, with sources RHom_R(DR,N_i) and RHom_A(DL,iA) and common target RHom_A(DL,RHom_R(N,N_i)), then take the first source to the cone of the second. D(iT) is left T-perfect precisely when N_i has finite right R-injective dimension and C_i has finite right A-injective dimension. This follows by presenting the old-supported component of D(iT) by old induction. Its error at the new component is, up to shift, DC_i. Each DΨ(iT) must also be left T-perfect. In particular every Ψ(iT) must have finite right R-injective dimension.

## The modular obstruction

Assume R=k[x]/xᵐ, every N_i is free of rank r_i, A is split basic, and the kernel Ae above gives eL=0. Set P_{ij}=dim_k(iAj), and ℓ_i=dim_k iL. The formula ℓ_i=mr_i−P_{ie} holds regardless of the right action on Ae. No grading hypothesis is needed. The full regular dimension test just described implies that each ℓ_i is divisible by m.

Indeed let Y_ij be the signed multiplicity of I_j=D(Aj) in a finite right-injective representative of C_i. The old R is Frobenius. The Euler dimensions of C_i under evaluation at each primitive give

    Y Pᵀ = m r rᵀ − P.

The first term of the fibre for Ψ(iT) is free of rank r_i, and its second term is represented by terms with summands Hom_A(DL,I_j)=L_j. Since Ψ(iT) must be right R-perfect, its Euler dimension is divisible by m. Hence Yℓ=0 modulo m. Work in (ℤ/m)ⁿ. We have P=−YPᵀ, and transposition gives P=Y P Yᵀ. Therefore im P⊂Y(im P). Finite cardinality of im P implies equality and Y acts bijectively on im P. Since ℓ=−P[e] lies in im P, it is zero. The same proof works if the kernel is a sum of left projectives and its derived Hom into L vanishes, using the corresponding combination of columns of P.

For rank-one N_i this excludes every nonzero proper L_i. In higher ranks it leaves nonprojective L_i of length divisible by m. If the algebras, modules, exact sequence and actions are homogeneous, the identical calculation takes place with Hilbert matrices, the involution t↔t⁻¹ on duals, and the symmetric quotient by 1+t+⋯+tᵐ⁻¹. After base change to a characteristic-zero cyclotomic field at any nontrivial mth root of unity and tracking that involution, the finite-dimensional image argument gives vanishing of the specialized graded classes. In particular two copies of the same graded scalar over the graded dual numbers still fail when they have the same internal shift.

## An exact intermediate repair

Let R be symmetric and N consist of two copies of its regular right module, labelled e and q, and a finite list of projective right modules P_i with chosen submodules K_i and quotients L_i. In End_R(N), the e,q block is [R,0;R,R]. Maps from e and q into P_i take values in K_i. Maps P_i→e factor through L_i, and maps P_i→q are arbitrary. Between P_i and P_j retain all maps preserving the indicated submodules. These spaces multiply as stated since maps through q with source e take values in the prescribed K, and the composite e→P_i→e via L_i vanishes. This defines A. The inclusion Ae→N is evaluation on 1_R. At e and q it is the identity, so its quotient has entries 0,0,L_i and eL=0.

The native e-row defect Hom_R(N,R)/eA has entries 0,R,Hom_R(K_i,R). To identify the last entries, extend maps K_i→R across P_i by injectivity of symmetric R. The pairings with the corresponding entries 0,R,K_i of Aq are natural and perfect, by evaluation and the symmetrizing form. Thus C_e=I_q, so D C_e is an actual left projective. In the q-row every native map was retained and C_q=0. Each donor row at i has entries L_i,L_i and the maps K_j→L_i factoring through an R-projective. The last identification uses that a map factoring through a projective extends across P_j and lifts across P_i→L_i. These give working examples that repair the e-row, but the modular obstruction still excludes every truncated-polynomial rank-one choice with an imperfect L_i. No ordinary counterexample follows from this calculation.

## A full row over a commutative local Frobenius base

Assume that R is commutative local Frobenius, acts centrally on A, that the left and right R-actions agree on the indicated modules, and every N_i is finite free over R. Suppose there is a q with N_q=R and C_q=0, including the two-frame repair above. If all the finite-right tests pass and L is right R-imperfect, the donor A already has finite right and infinite left regular injective dimensions. This applies in arbitrary ranks even if every entry of L has length a multiple of dim R.

Indeed Ψ(qT)=R. The required left T-perfection of its dual, the old-supported R, forces N left A-perfect: the old-induced projective column Th→(R,0) has new kernel (0,N). Each C_i is right A-injective-perfect. Since the middle term in iA→Hom_R(N,N_i)→C_i is a sum of copies of DN, which are right A-injective-perfect by perfection of N, the right regular A-module has finite injective dimension. If its left regular module has infinite injective dimension, the claimed donor has already been obtained.

Suppose now both regular dimensions of A are finite. The exact sequence for φ with perfect kernel gives L left A-perfect. Hence DL is right A-injective-perfect, and over this two-sided Gorenstein A it is right A-perfect as well. On old perfect central R-complexes the displayed fibre gives Ψ(S)=Ψ(R)⊗ᴸ_R S by the tensor identity for a perfect complex S. The successive transfers starting at R must be R-perfect and eventually zero. If Ψ(R) were nonzero then its derived reduction to the residue field would be nonzero, and every tensor power would remain nonzero by the field Künneth formula. Hence Ψ(R)=0 and the unit R→RHom_A(DL,Hom_R(N,R)) is invertible.

Taking its direct sums for N_i identifies RHom_R(DR,N_i)→RHom_A(DL,Hom_R(N,N_i)) with an isomorphism. By the defining triangle for C_i and the fibre for Ψ(iT), it follows that Ψ(iT)=RHom_A(DL,iA). Thus X=RHom_(right A)(DL,A) is perfect over R. The right A-perfection of DL gives DL=RHom_(left A)(X,A). Computing the last expression against a finite left-injective resolution of A gives an R-perfect complex: each left A-injective D(jA) contributes D(jX), which is R-perfect by the Frobenius property and by perfection of each summand jX over R. This contradicts the assumed R-imperfection of L.

In fact a full row is unnecessary. If some S=Ψ(iT) is nonzero in a passing example, all the preceding conclusions still follow. Here is an elementary proof of the tensor generation used in this strengthening. Every nonzero perfect complex S over a commutative artinian local ring generates per R as a thick subcategory. Indeed the cone C of evaluation S∨⊗S→R is perfect, and the map u:R→C reduces to zero over the residue field because the evaluation there is a split surjection in the derived category of the field. In a finite free model of C, this allows the representing cocycle of u to be adjusted by a boundary to lie in the maximal ideal times C. A tensor power u^⊗d is zero as a chain map once the d-th power of that ideal vanishes. Its cone belongs to thick(S) by successively tensoring the evaluation triangle and using that any thick subcategory of per R is a tensor ideal. This cone has R[1] as a direct summand.

Now D S must be left T-perfect, which makes D Hom_R(N,S) left A-perfect. Apply the contravariant functor D Hom_R(N,−) to the thick generation by S to obtain left perfection of N itself. Thus A has finite right regular dimension. Also Ψ(S) is right R-perfect, so the same generation and the perfect tensor identity show Ψ(R) is R-perfect. If Ψ(R) were nonzero, every power of it tensored with S would stay nonzero after residue-field reduction. The required eventual extinction forces Ψ(R)=0, and the same double-dual proof applies. Consequently, in this central local setup, every first transfer Ψ(iT) must vanish unless A already supplies the requested counterexample.

## Two further arbitrary-rank tests

Let R=k[x]/xᵐ act centrally, with A⊂End_R(N) and N_i free. Suppose all C_i are actual right injective A-modules. Then passing even the first two transfers forces L to be R-free. For any R-module U define h(U) by assigning min(s,m−s) to R/(xˢ) and extending additively. This detects nonfree modules, is invariant under D and under stable syzygy, and vanishes on free modules. Let H_ij=h(iAj) and let Y record the multiplicities of the right injective C_i. In the short exact sequence iAj→Hom_R(N_j,N_i)→C_i j the middle term is free. Hence h(iAj)=h(C_i j). Taking injective components, whose isomorphisms respect the central R-action, gives H=Y Hᵀ. Likewise h(L_i)=h(iAe) by the defining short exact sequence. The actual module RHom_A(DL,C_i)=⊕_j L_j^(Y_ij) must be R-perfect: both the source and fibre of its comparison are R-perfect. It is therefore R-free. Thus Y h(L)=0, even though h(L)=H[e]. The identity H=Y H Yᵀ over ℚ gives invertibility of Y on im H and forces h(L)=0.

Now take m=2 and N_e=R with the kernel Ae embedded by coordinate evaluation. Choose ordinary free bases without internal shifts. Write M=End_k(N/xN), let B be the image of A in M, and set C={u∈M:xu∈A}. Then B⊂C by centrality. A determines a normalized derivation B→M/C by taking the x-part of an arbitrary lift of an element of B. If it is inner, conjugation by an automorphism 1+xS of N gives A=B⊕xC. One can keep the displayed primitive summands fixed. Indeed one may lift the primitive idempotents in block-diagonal coordinates, and the derivation is zero on them. All off-diagonal blocks of S are then in C and may be removed from S without changing its inner class. The conjugation transports Ae and L via evaluation, with a unit change in the rank-one e-source.

The resulting model is homogeneous with x in degree one. At each label i the degree-zero and degree-one pieces of L_i have dimensions r_i−dim B_ie and r_i−dim C_ie. Their difference is exactly the number of nonfree scalar summands of L_i. Indeed its kernel K_i=B_ie+xC_ie inside R^{r_i} is a sum of a free part and a scalar part of dimension dim C_ie−dim B_ie. The graded Euler obstruction at t=−1 now forces vanishing of this difference at every label. Thus a central dual-number order of this form can work only if its derivation B→M/C is genuinely outer. This statement does not suppose that the original order was supplied with a grading.

## The trace on an incidence row

When every first transfer vanishes, identify M=End_R(N) with its scalar dual by the ordinary matrix trace followed by the Frobenius form on R, using free bases. Put H=A^⊥, so DC_i=Hi. Duality identifies the simultaneous first equality with the derived evaluation

    DL⊗ᴸ_A H → DN.

In degree zero this sends λ⊗h to the functional λφh on N. This is the dual form of the right-triple evaluation above; the trace pairing converts the native rank-one endomorphism arising from n∈N into evaluation against h(n). In particular {v∈N | H v⊂ker φ}=0 is necessary. If H⊂A then evaluating at the nonzero marked frame vector shows that this test fails. For example take characteristic two, an R-linear differential d on N, and A=ker[d,−]. The trace identifies H with im[d,−], and [d,−]²=0 gives H⊂A. When N contains the marked differential-zero frame (R,0) and φ is d onto its image, its kernel is exactly Ae. This rules out these differential-centralizer models even for a nonhomogeneous differential.

In the central dual-number notation above the residues of H form C^⊥ inside M=End_k(N/xN), where the orthogonal uses the ordinary field trace: orthogonality to xC cuts out precisely C^⊥, and the unrestricted x-coefficient of a lift imposes all remaining linear equations on B. Applying the criterion on xN already requires {v∈N/xN | C^⊥ v⊂Ce}=0, with Ce interpreted in the marked rank-one ambient column.

With all first transfers zero, the Euler condition also strengthens to the exact integral equality Yℓ=mr, since the old R-complexes being tested are actually the free modules N_i. For an invertible P put z=P⁻¹r and s=rᵀz, with r_e=1. From YPᵀ=mrrᵀ−P one gets (ms−1)ℓ=mPᵀz. Indeed multiplying by P⁻¹ first shows P⁻ᵀℓ is proportional to z, with proportionality scalar m/(ms−1). The e-coordinate gives (Pe)ᵀz=0. Pairing with z and using ℓ=mr−Pe forces s=0 or 2/m. In particular most naive residual Kronecker pencils fail already at the numerical test. For example take m=2, r=(1,4,4), B equal to the disjoint marked scalar and a two-arrow Kronecker algebra represented at four distinct rational points, and choose two-coordinate tangent spaces in both directions between the frame and the two Kronecker labels, with the minimal donor tangent C=B on the Kronecker block. Then

    P=[[2,2,2],[2,2,0],[2,4,2]],
    Y=[[0,3,−3],[2,13,−12],[2,12,−11]].

Here ℓ=(0,6,6) and Yℓ=(0,6,6), whereas 2r=(2,8,8). A first-order motion of one of the four distinct points changes the representation but cannot affect this calculation.
