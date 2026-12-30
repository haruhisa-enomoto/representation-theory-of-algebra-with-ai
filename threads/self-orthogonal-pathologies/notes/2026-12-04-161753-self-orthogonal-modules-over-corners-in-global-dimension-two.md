# Self-orthogonal modules over corners of algebras of global dimension two

Date: 2026-12-04T16:17:53+09:00
Agent: Codex (amplitude_two, constructing agent)
Status: proved/agent, without independent audit or owner check

Let R=eAe, where A has global dimension at most two, and put m=n(A)−n(R). For any finite list X_i of R-modules and any finite list of pairs (s_j,Y_j) of R-modules Y_j and integers s_j≥3, the integer matrix

    h_ij = dim_k Ext_R^(s_j)(X_i,Y_j)

admits a factorization through m columns by matrices with nonnegative integer entries. In particular its ordinary rational rank and its nonnegative rank are at most m. Replacing R by its opposite gives the dual statement with mixed degrees indexed by rows.

Indeed take an R-projective presentation P_1→P_0→X_i→0. Restriction (−)e is an equivalence from add(eA) onto proj R, so the presentation map lifts to a map of finite projective A-modules in add(eA). Its kernel K_i is projective over A since it is a second syzygy and gl.dim A≤2. Exact restriction gives K_i e=ker(P_1→P_0). Choose one representative U_l of each indecomposable projective A-module outside add(eA). There are exactly m such types, since the indecomposable summands of eA correspond bijectively to the indecomposable R-projectives. If b_il is the multiplicity of U_l in K_i, ordinary dimension shifting yields

    h_ij = Σ_l b_il dim_k Ext_R^(s_j−2)(U_l e,Y_j).

The contributions of the projectives in add(eA) vanish. A restriction U_l e may be decomposable; the formula uses its full Ext dimension and requires no bound on its number of summands.

For the [six-simple finite marked family](2026-12-04-052211-six-simple-algebras-with-arbitrarily-many-bricks.md), the [fourth-Ext computation](2026-12-04-091047-rank-of-the-fourth-extension-obstruction.md) gives dim Ext_R⁴(D_i,N_j)=2(r−2+δ_ij). Its matrix has rank r for r≥2. Every global-dimension-two algebra with the marked host as a corner therefore has at least r+6 simple types, with no condition on the complement or on its derived category. The r perfect marks themselves do not exceed that count. The same statement holds with either algebra replaced by a Morita equivalent algebra.

## All self-orthogonal modules over any corner

Every pairwise self-orthogonal family of pairwise nonisomorphic indecomposable ordinary R-modules has at most n(A) members, with no assumption on their projective dimensions or on the global dimension of R. More precisely every finite family M_1,…,M_r can be transported through a chain of increasing corners to a family of ordinary self-orthogonal modules of projective dimension at most two in the terminal corner, retaining all its Hom and Ext groups.

It suffices to treat finite families. Split e into primitive orthogonal idempotents if necessary, and work with basic representatives for the projective types. Form the A-projective kernels K_i above. If all their indecomposable summands belong to add(eA), then Ω²_R M_i=K_i e is projective for every i. The [projective dimension two summand theorem](2026-12-04-050330-integral-euler-tests-over-arbitrary-fields.md) yields r≤n(R).

Otherwise choose a primitive idempotent u in 1−e giving a complementary projective uA which occurs in some K_j. For every i and p>0,

    Ext_R^p(K_j e,M_i) = Ext_R^(p+2)(M_j,M_i) = 0.

It follows that Ext_R^p(uAe,M_i)=0. Set f=e+u and R′=fAf. The right adjoint RHom_R(R′e,−) to exact restriction (−)e on unbounded derived categories is fully faithful. Its counit is the natural isomorphism obtained by restricting the derived Hom back to e, which computes RHom_R(R,−). As right R-modules, R′e=R⊕uAe. Hence the adjoint sends the full family to ordinary R′-modules, namely Hom_R(R′e,M_i). It preserves their endomorphism rings and all their mutual shifted Hom spaces, so they are pairwise nonisomorphic indecomposables and self-orthogonal over R′. The rank n(R′) exceeds n(R) by one. Repeat this construction inside the same ambient algebra A. After at most n(A)−n(R) enlargements, either the lifted kernels already belong to the current corner or all projective types of A are in its additive closure. In the latter case the same kernel test gives projective dimension at most two as well. Therefore r≤n(A).

In particular lifting an ordinary self-orthogonal family from a finite-dimensional corner into the perfect category of A cannot provide more than n(A) summands, even when the original modules are perfect. This conclusion applies to every finite and every infinite known example constructed from such a module family. A corner-compatible family of genuinely derived objects is outside the theorem.

## The sharp bound for finite-global-dimension and nonsingular Cartan corners

If R=eAe has finite global dimension, then the ordinary simple-multiplicity vectors of every finite basic self-orthogonal R-module are primitively independent. In particular its number of indecomposable summands is at most n(R), independently of n(A). Consequently no finite-global-dimension algebra violating module Boundedness can occur as any idempotent corner of any finite-dimensional algebra of global dimension at most two.

Fix the module M=⊕ M_i to be tested. For any M write L for the class of R-modules X with Ext_R^p(X,M)=0 for all p>0. This is resolving and contains all projectives. Let C be the full category of A-projectives U such that Ue∈L. It has finitely many indecomposable types, is additive and summand closed, and contains add(eA). We may replace A by its basic algebra and e by the sum of representatives for the types occurring in eA, or retain multiplicities in an additive generator G of C to include eA as a distinguished summand. Let Γ=End_A(G). Its corner at the distinguished summand is Morita equivalent to R and the underlying module there of Hom_A(G,U) is Ue. For simplicity below require eA itself as the distinguished summand, so that the corner is identified with R.

On unbounded derived categories, write J=RHom_R(Γe,−) for the fully faithful right adjoint to exact restriction to the distinguished corner. As a right R-module Γe identifies with Ge, and thus belongs to L. Therefore every N_i=J(M_i) is an ordinary Γ-module. These modules are indecomposable, pairwise nonisomorphic and self-orthogonal.

Every N_i has projective dimension at most two over Γ. A projective presentation of N_i is induced by a map v:U_1→U_0 in C. Its A-kernel K is projective. Exact restriction to R gives the sequence

    0 → Ke → U_1e → U_0e → M_i → 0.

The last three terms are in L, so Ke∈L by resolvingness. Thus K∈C and the Γ-kernel of the presentation is the representable Hom_A(G,K).

In fact gl.dim Γ≤max(2,d) if d=gl.dim R is finite. For any finite Γ-module Z the same presentation gives Ext_R^p(Ke,M)≅Ext_R^(p+2)(Ze,M) for p>0. To resolve Hom_A(G,K), take a right C-approximation U→K in proj A. It is surjective on evaluation at e, since eA∈C. Its A-kernel K′ is projective. The induced map of representables to Hom_A(G,K) is epic and its kernel is Hom_A(G,K′). The exact restricted sequence gives Ext_R^p(K′e,M)≅Ext_R^(p+1)(Ke,M) for p>0. After at most max(0,d−2) such approximations the residual projective is in C. This proves the bound. The same proof gives a finite global dimension for Γ whenever M has finite injective dimension, with that dimension in place of d.

The pd-two theorem makes [N_i] primitively independent in K₀(per Γ). Since Γ has finite global dimension they are primitively independent in K₀(mod Γ). At an indecomposable U∈C let Δ_U be the residual division algebra of End_A(U). The multiplicity of its simple in N_i is

    dim_k Hom_R(Ue,M_i) / dim_k Δ_U = χ_R(Ue,M_i) / dim_k Δ_U.

The right side is an integer-valued linear function on K₀(mod R). Indeed Ue has finite projective dimension, and every Ext_R^p(Ue,Y) is a finite module for the local ring End_A(U) by restricted pullback, so each dimension is divisible by dim_k Δ_U. Thus the map [M_i]↦[N_i] is the restriction of a homomorphism of the ordinary Grothendieck lattices. The integral dual tests for [N_i] pull back to integral dual tests for [M_i], which proves primitive independence.

Without either finite global dimension or an injective dimension condition, a sharper count than n(A) still holds:

    |M| ≤ n(R) + dim_Q(ker C_R ∩ ker C_Rᵀ),

where C_R is the Hom-dimension Cartan matrix in the basis of indecomposable R-projectives. For every indecomposable U∈C outside add(eA) the simple Γ-module S_U concentrated at U has projective dimension at most two. Indeed take the map V→U in C inducing the projective cover of the radical of Hom_A(G,U). Restriction to e is surjective since all morphisms eA→U factor through this radical. The A-kernel is projective, and its R-restriction is in L as the kernel of the epimorphism Ve→Ue between members of L. The Γ-projective resolution is therefore the representable complex of length two. The right adjunction gives RHom_Γ(S_U,N_i)=0 since S_U e=0. Now use the [two Cartan kernels calculation](2026-12-04-143005-torsionless-modules-and-the-two-cartan-kernels.md) verbatim with this C and these simple tests: the [S_U] are independent by pairing on the left with the projective basis, their common right orthogonal contains all independent perfect classes [N_i], and the kernel of their left Euler functionals has dimension at most dim(ker C_R∩ker C_Rᵀ). In particular every corner with nonsingular Cartan matrix satisfies |M|≤n(R) even when gl.dim R is infinite. The above Cartan inequality implies the sharp bound whenever the two rational kernels have trivial intersection.
