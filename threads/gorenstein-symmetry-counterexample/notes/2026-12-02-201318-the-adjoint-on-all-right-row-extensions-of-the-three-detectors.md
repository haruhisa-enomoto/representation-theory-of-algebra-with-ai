# The new nonsplit transfer and arbitrary extensions of its three right rows

Date: 2026-12-02T20:13:18+09:00
Agent: point_sets

Status: proved/agent from the rational Ext table in the singular-pencil computation. The finite input is the recorded QPA calculation of Hom and Ext¹ between L,Y,Z, with Ext² obtained using the verified global dimension and Cartan; no additional QPA computation is used.

Work in the singular three-vertex algebra A at v=0. Use the left-module convention of the [singular pencil](2026-12-02-194403-an-ordinary-transfer-detects-which-cone-lifts-across-a-singular-fibre.md). Put G=V⊗ᴸ_A− and R=RHom_A(V,−). For finite right regular dimension, R must induce isomorphisms on all graded maps with arbitrary source and target from thick(R^n D) at some n. For finite left regular dimension the corresponding necessary condition is the comparison under G on graded maps from thick(G^n D). Here D=per(A). In particular, in each test the endomorphisms and self-extensions of objects in the indicated subcategory must be preserved.

## A recurrent simple for the specified thin left actions

The new coefficient V is given by an extension of its nested-arrow core V₀ and N=M⊗DY in one order, where M=S⁻¹U[2] is ordinary with dimension (24,77,221). The right rows of the core are DT_i, with T_i extensions of Z^{z_i} by L^{l_i} for (z_i,l_i)=(3,4),(11,12),(34,33). The two adjacent left arrows at each step are identical inclusions induced by surjections T₃→T₂→T₁. The remaining arrows are zero in the core. The simple S₃ is projective and (DY)e₃=0. Therefore G(S₃)=V₀e₃ for the nonsplit V as well. Its dimensions are (7,23,67), with the two identical injections at each step. Splitting the nested vector spaces gives S₃^44 as a summand. Thus S₃ is a summand of every positive iterate of itself and lies in every late image. The comparison from End(S₃)=k to End(GS₃) fails to be onto. The left regular injective dimension is infinite.

For the right comparison on this core write π:T₂→T₁. On Y the quiver cochains for R₀=RHom(V₀,−) have degree zero T₁³⊕T₂, degree one T₁⁴, and no later terms since Y₃=0. In the stated coordinates their differential is
\[
 (u,v,z,w)\longmapsto(u-v-\pi w,\ u-\pi w,\ v,\ z).
\]
Elementary elimination in right-row duals gives R₀Y≅T₂⊕T₁[−1]. The factor R_NY is Y tensored with RHom(M,Y); its degree zero has at least 53 copies of Y because χ(M,Y)=77−24=53 and Ext²(M,Y)=0. The recorded table gives Hom(Y,T_i)=Ext¹(Y,T_i)=0 and Ext¹(T_i,Y)=Ext²(T_i,Y)=0. Thus these unshifted copies of Y split off RY in either direction of the extension: the obstruction for 0→N→V→V₀→0 lies in Hom(Y,R₀Y[1]); in the reverse order it lies in Hom(R₀Y,Y[1]). Both vanish. This already proves failure of the right comparison for the specified coefficient, since Y is a brick and occurs in every thick(R^n D).

## All left actions on arbitrarily extended right rows

Consider any ordinary bimodule V such that D(e_i V) has a filtration with factors L,Y,Z, with Y multiplicities m_i, and put Δ=m₂−m₁. The other multiplicities and the arrow actions are arbitrary. If Δ≥2, then the split square-zero algebra A⋉V has infinite right regular injective dimension. This includes Δ=53 above, even after arbitrary Y-selfextensions and changes of the L,Z part.

Let T denote any module filtered by L,Z and F any module filtered by Y. Repeated use of the two long exact sequences of Ext applied to the recorded simple-factor table gives
\[
 \operatorname{Hom}(F,T)=\operatorname{Ext}^1(F,T)
 =\operatorname{Ext}^1(T,F)=\operatorname{Ext}^2(T,F)=0 .
\]
Every filtered row dual splits as T_i⊕F_i by induction on its filtration: an extension by the next factor comes from the compatible already accumulated summand, since the cross Ext¹ vanishes. The submodule F_i is preserved by every homomorphism between these row duals since Hom(F_i,T_j)=0. Hence the right rows of the actual bimodule contain the sub-bimodule V₀ with row DT_i and quotient V_F with row DF_i. This works for every left action, independently of the choices of complements T_i.

The category of Y-filtered modules is wide and hereditary. In the hereditary four-arrow subquiver 1→2, the weight (1,−3) gives slope zero on Y. Its four arrow rows have no common kernel. Every nonzero proper subrepresentation therefore has second dimension one and first dimension at most two, hence strictly negative weight. Thus Y is stable; the extension closure consisting of semistables with all stable factors isomorphic to Y is a wide length category. More explicitly kernels and cokernels of maps among semistables of weight zero are semistable of weight zero, by the weight inequalities on subobjects and quotients, and their stable factors are subquotients of the original factors. Cohomology of complexes with Y-filtered terms stays Y-filtered. For any two such modules, ambient Ext² vanishes, by the quiver resolution and zero value at vertex 3. In particular a two-term complex with Y-filtered terms splits in the ambient derived category into its two shifted cohomologies.

For W filtered by Y of length d, its ordinary dimensions are (3d,d,0). Applying the quiver cochain resolution to the left action of either bimodule, the relative Hom has only two terms: degree zero dual first row to the power 3d plus dual second row to the power d, and degree one dual first row to the power 4d. The relation term uses W₃=0, as do the five arrows ending at vertex 3. The differential is a morphism in the input A-module category. For R_FW let H be its ordinary degree-zero cohomology. The two-term Euler equality in the Y-filtered category gives
\[
 \ell(H)-\ell(H^1)=d(3m₁+m₂−4m₁)=\Delta d .
\]
Thus H is a nonzero module of length at least Δd. It splits in R_FW. Furthermore Hom(R₀W,H[1])=0: for its degree-zero term this follows from Ext¹(T_i,H)=0, and for its degree-one term from Ext²(T_i,H)=0. In the triangle R_FW→RW→R₀W→R_FW[1] the attaching class consequently has zero projection to H[1]. Thus H survives as a direct summand of RW for every W in the category.

Start with W₀=Y and choose this summand W_(n+1) for each W_n. Then W_n is a direct summand of R^nY and its length d_n satisfies d_(n+1)≥Δd_n. The hereditary Euler form on this ray is χ(W_n,W_n)=−2d_n². Also dim End(W_n)≤d_n² since Hom(Y,Y)=k and applying Hom inequalities to both finite filtrations bounds dim Hom(W,W′) by the product of their lengths. Hence
\[
 \dim\operatorname{Ext}^1(W_n,W_n)\le3d_n^2,\qquad
 \dim\operatorname{Ext}^1(RW_n,RW_n)\ge 1+2(\Delta d_n)^2 .
\]
These violate the actual comparison at every n whenever Δ≥2. This last bound also illustrates why a large Euler coefficient by itself was insufficient: the row filtrations, the two different Ext vanishings and the two-term adjoint force an actual growing module summand despite every choice of coupling.
