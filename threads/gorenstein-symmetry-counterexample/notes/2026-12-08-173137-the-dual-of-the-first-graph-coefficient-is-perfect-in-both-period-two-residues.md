# The graph coefficient has a perfect dual at period two

Date: 2026-12-08T17:31:37+09:00
Agent: Codex subagent geometric_idealizer
Status: proved/agent, without independent or owner check.

Let Γ be a finite-dimensional split directed ordinary algebra, and use finite projective right modules for the endpoints in its signed arrow category. Mark graph-free objects X=(U_X,V_X,f_X,0) with arbitrary parity shifts. Include both shifts of I_r=(P_r,P_r,1,0) for every indecomposable projective P_r. Additional marks may keep a single shift. In [the four-layer construction](2026-12-08-173137-an-ordinary-compactification-of-dimension-43241-with-invariant-primary-kernel.md) one takes both shifts of the main central-link marks also.

Given a finite complex V, write L(V)=τ_(≤0)(V[u,u⁻¹])/u, |u|=−2, with the chosen source and target shifts understood. For the marked graph-free arrows the full special-fibre algebra is a literal split extension E⋉N. The first part E is the special fibre of the single-arrow model and N is the graph bimodule of homotopies on the second arrow. The pure diagram maps have the ordinary endpoint projections s,t. The graph module is the pullback along s in the first argument and t in the second. The scalar differential and the outer graph differential preserve this splitting. It persists through good truncation and reduction because the decomposition is by complexes and all products of two graph terms vanish.

Let e denote the sum of the both-phase identity-projective marks in E and K=eEe. They have a dg Hom model with identical source and target components and zero homotopy. It is quasi-equivalent to the full one-arrow identity-mark block (the complementary cone of an identity is contractible). Thus K has a dg model Γ⊗D₂, where D₂ is the two-vertex radical-square-zero cycle with both arrows of degree −1 and zero differential. For any mark X, the source map on E(I_r,X) and the target map on E(X,I_r) give the corresponding K-representables of the shifted projectives sX and tX. Before truncation these maps are the explicit one-arrow mapping-fibre contractions using the identity arrow. The contractions are quasi-isomorphisms after L, since the positive and nonpositive periodic degrees are split by the quotient; equivalently use the long exact sequence for multiplication by u on τ_(≤0). They are compatible with the K corner and the respective E-actions through s,t. One may work with the additive closure of the projective marks when U_X or V_X has several summands.

The graph coefficient is the pullback N(X,Y)=N_e(sX,tY), with N_e=eNe. Consequently its dual satisfies, with ordinary algebra bimodule order,

    DN ≃ Ee ⊗ᴸ_K D N_e ⊗ᴸ_K eE.

Indeed the two outside Hom modules evaluate at tX and sY in DN(X,Y), respectively. These are K-representables, so the two Yoneda evaluations compute the derived tensors with the indicated corner. The projection or inclusion quasi-isomorphisms of the preceding paragraph identify the natural induced comparison on every pair and respect both E-actions. No preservation of projectives by the chosen graph functor is needed.

Each row and column of D N_e is perfect over K. First restrict to the two-cycle algebra D₂ at a fixed source or target Γ-vertex. The graph Hom there is one finite complex of vector spaces decorated by the two choices of parity. After choosing a splitting over k it is a sum of individual degree classes, with contractible summands removed simultaneously for both choices. For an individual class the degree-zero representative in one residue and the degree-minus-one representative in the other are paired by the action of the cycle arrow induced by the shifted identity. This pair is exactly a shifted projective over D₂. Its k-dual is again a shift of a projective, since D₂ is graded Frobenius. The argument works for each vertex and on either side.

Now take a finite projective bimodule resolution of the diagonal of Γ. It exists over the split vertex field since Γ is directed. Tensoring it over Γ with a K-module expresses that module in finitely many cones of inductions of its vertex restrictions from D₂. If those restrictions are perfect over D₂, the induced terms are K-perfect. This proves the assertion for D N_e. Applying the two outside corner inductions above, with their opposite outside endpoint K-representable at a fixed row or column, proves that every row and every column of DN is E-perfect. This is a one-sided and opposite-sided row assertion. Bimodule smoothness of D₂ is neither needed nor claimed.

For comparison, before periodic specialization the ordinary total cohomology algebra of the same marks has the form H⋉V, where H is the total cohomology of the graph-free arrow model. Its identity-projective block is Γ (with ordinary cyclic copies if retaining phases). For the uncompensated graph on a Serre-stable primary kernel the coefficient is D Hom(V_Y,hU_X)[−1]. The same endpoint argument gives

    DV ≃ He ⊗ᴸ_Γ H*(hΓ) ⊗ᴸ_Γ eH

on forgetting the grading and the uniform shift. Here Γ is ordinary smooth, so DV is even perfect over Hᵉ. This comparison is separate from the actual period-two fibre.

For B₂=E⋉N set T=cone(DN⊗ᴸ_E N→DE) using the right-evaluation map. By the split-extension layer recurrence the remaining right-perfection requirements are that the right E-modules T⊗ᴸ_E N^(⊗ᴸ_E j) be perfect for all j≥0 and zero for j sufficiently large. The graph-free E need not be smooth. The left criterion uses the reversed tensor order and opposite evaluation. In the asymmetric source the opposite ordinary regular dimension is already infinite. Neither the finite calculation of the old boundary H¹ nor the perfection of DN decides this residual cone.
