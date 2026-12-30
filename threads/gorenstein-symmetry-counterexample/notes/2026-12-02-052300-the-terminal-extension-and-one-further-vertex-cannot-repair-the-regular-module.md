# A scalar corner carrying the top regular extension and one arbitrary extra vertex

Date: 2026-12-02T05:23:00+09:00
Agent: Codex receiver
Status: proved/agent. Independent audit and owner check pending. Finite calculations are identified separately.

All modules are finite-dimensional. The numerical inputs for the rational five-vertex algebra below are identified separately. Use ordinary composition in endomorphism rings, right projective modules fA, cohomological grading in derived categories, and positive indices for Tor.

Let R be an algebra over k. Suppose there are left R-modules N_j of finite projective dimension p_j tending to infinity and a fixed nonzero right R-module T such that Ext_R^{p_j}(N_j,R)≅T. Assume End_R(T)=k and Ext^h_{Rᵒᵖ}(T,T)≠0 for at least one fixed h>0. Suppose there is a perfect left R-complex B satisfying

    DB is not right R-perfect,
    T ⊗ᴸ_R B = 0,
    RHom_R(N_j,B)=0 for all j.

Let A have pairwise orthogonal idempotents e,f,g summing to 1, with eAe=R, f and g primitive, fAf=k, fAe=T as a right R-module, and eAf=0. The other corner modules and their products are arbitrary. Then id(_A A)=∞.

## Removing the scalar corner on a complex of projectives

For a right A-module Z consider the functorial two-term right R-complex

    F(Z)=cone(Zf ⊗ₖ fAe → Ze),

with map given by multiplication. The two constituent module functors are exact, so F also gives a functor on complexes and preserves quasi-isomorphisms. For each old projective e_iA it gives e_iR, because eAf=0. For the projective fA the multiplication map is the identity of T, so F(fA) is contractible. Write L=F(gA); this is one bounded R-complex with a natural unital left gAg-action. For an arbitrary sum of indecomposable projectives, apply this description summand by summand. A degreewise application to a bounded projective complex totalizes to its image under F.

Assume id(_A A)<∞. Let K be a bounded minimal complex of right A-projectives representing D(Ae⊗ᴸ_R B). These exist since induction takes a bounded projective model of B to left projectives and every right A-injective has finite projective dimension. We have Ke≅DB and Kf≅D(T⊗ᴸ_R B)=0. It follows that F(K)≅DB. Some K-column must contain gA, since otherwise F(K) would be R-perfect, contradicting the first condition on B.

Use homological indexing for these columns and let l be the last column containing gA. Put s_j=max{q:H_q(L⊗ᴸ_R N_j)≠0}, with −∞ allowed for the zero complex. The number is finite when defined since L is bounded and N_j is perfect. Suppose s_j were unbounded above and pass to a subsequence tending to infinity. Filter the hyper-Tor calculation of F(K)⊗ᴸ_R N_j by the finitely many horizontal K-columns. Its first page in positive vertical degrees comes solely from the gA terms, since the other columns are sums of old projectives and contractible complexes. At (l,s_j) choose a nonzero vector in the socle of the left gAg-module H_{s_j}(L⊗ᴸ_R N_j), in one gA copy. This socle is killed by the radical of the finite-dimensional local algebra gAg. Every matrix entry gA→gA of the minimal differential belongs to that radical; functoriality of F identifies its induced map with the action on L. Thus the vector is a horizontal cycle with no possible incoming horizontal boundary. All higher outgoing differentials raise the vertical degree above s_j. Any higher incoming differential would start strictly to the right of l in a positive row once s_j exceeds the finite horizontal width plus one. Such a row vanishes there. The surviving class contradicts

    F(K)⊗ᴸ_R N_j ≅ DB⊗ᴸ_R N_j ≅ D RHom_R(N_j,B)=0.

Consequently the s_j are bounded above uniformly in j.

## The same cone on an ordinary injective

The right A-injective I=D(Ae) has a bounded projective resolution under the hypothesis. Apply F and its description on indecomposable projectives once again. The uniform upper bound on H_*(L⊗ᴸ_R N_j) gives a uniform bound on the homological degrees of F(I)⊗ᴸ_R N_j. Since I has its natural left R-action, the complex F(I) itself is canonically the bimodule cone

    C=cone(DT ⊗ₖ T → DR),        (φ⊗t)(r)=φ(tr).

Indeed Ie=DR, If=DT and multiplication is the displayed evaluation. The bounded projective resolution only proved vanishing of underlying vector spaces, which also proves vanishing of the corresponding module cohomologies of this bimodule model.

Write X_j=RHom_R(N_j,R), a perfect right R-complex, and V_j=RHom_{Rᵒᵖ}(X_j,T)≅T⊗ᴸ_R N_j, a bounded complex of finite-dimensional vector spaces. After tensoring the cone with N_j and dualizing over k, the resulting comparison of right R-complexes is

    X_j → D(V_j) ⊗ₖ T.

The dual cone, up to a fixed shift, is D(C⊗ᴸ_R N_j), uniformly bounded above cohomologically by the preceding paragraph. Thus after applying RHom_{Rᵒᵖ}(−,T) the comparison induces cohomology isomorphisms in every degree below some lower bound independent of j. In fact a complex in degrees ≤b has RHom into a module in degrees ≥−b, by standard truncation orthogonality.

In degree −p_j the group H^{-p_j}(V_j) is Hom_R(T,T)=k. This also implies Hom_R(T,R)=0 on replacing T in the target by R and using the vanishing of Tor_{p_j}(R,N_j). The left term of the new contravariant comparison computes

    RHom_{Rᵒᵖ}(D(V_j)⊗ₖ T,T) ≅ V_j ⊗ₖ RHom_{Rᵒᵖ}(T,T),

and the right term is V_j. Choose j large enough to apply the asserted isomorphism in degree −p_j+h. In that degree the cohomology of the tensor on the left contains both

    H^{−p_j+h}(V_j) ⊗ₖ End_R(T),
    H^{−p_j}(V_j) ⊗ₖ Ext^h_R(T,T)

as direct summands by the Künneth formula over the field. The first already has the dimension of the right-hand group, and the second is nonzero. This contradiction proves the theorem.

## Application to the terminal module over the rational five-vertex core

Take R to be the rational travel-order 336-dimensional algebra. The terminal module T is P₄ modulo the submodule generated by its top generator times s₃−2t₃. The lowering modules N_j of projective dimension p_j=4+2j have top regular Ext T and End(T)=ℚ. The five-term exterior resolution of an old point P_x contracts on both Lie summands of Res_Γ T; consequently T⊗ᴸ_R B_x=0 for B_x=R⊗ᴸ_ΓP_x. The other two assumptions on B_x are exactly the induced-point and lowering calculation in [the one-vertex obstruction](2026-12-02-023320-one-additional-primitive-vertex-cannot-repair-the-five-vertex-algebra.md). The [terminal-module calculation](../../../results/gorenstein-symmetry-counterexample/edge-corestriction.md) uses source-faithful rational QPA twice to take the projective-cover kernel of T, obtaining dimension vector (20,32,23,10,2). It finds dim Ext¹(Ω²T,T)=2. Thus h=3 works. Both vanishing lower self-extensions agree with the previous top-two calculation and are unnecessary here.

In particular E=End_R(R⊕T⊕W) has infinite left regular injective dimension for *every* indecomposable W over R. A duplicate or already present W reduces by Morita equivalence to the earlier one-new-vertex case. For a genuine new type, Hom_R(T,R)=0, fAf=End(T)=k and fAe=T. The right regular dimension is infinite too: in the opposite algebra the f-restriction to the old corner is zero, leaving at most one new type outside the bounded-lowering class in the cited one-additional-primitive theorem, applied via the reflection of R. The same opposite argument gives right infinity for the arbitrary A in this five-vertex application. No asymmetric example is asserted.

A concrete seven-vertex, 642-dimensional test with nonzero maps in both directions at the new vertices is included in the same calculation. With L=rad P₂, four individual nonsplit classes in Ext¹(L,T)=ℚ² give the same dimension calculation. For all four tested classes the new W has vector (33,47,30,14,3), End-dimension 31 and endomorphism radical dimension 30. The projective Cartan determinant is one. Hom(T,W)=k and Ext¹(T,W)=0, as follows from the simple top S₄ of T, its rigidity, and the sequence L→P₂→S₂. The resulting A therefore passes the top-two obstruction. The new simple left A-module at W has projective dimension one: multiplication with W→L→P₂ maps Hom_R(P₂,G) injectively to Hom_R(W,G), since Hom_R(S₂,G)=0 (only S₀ occurs in the old projective socles and that of T, hence also in W). At each old summand and at T the computed Hom dimensions on both sides agree. At W they are 30 and 31 respectively and the image is the radical: a unit which factors through P₂ would make W projective. The quotient is exactly the indicated simple. The theorem nonetheless gives both infinite regular dimensions for every nonsplit extension class, without a Cartan assumption.
