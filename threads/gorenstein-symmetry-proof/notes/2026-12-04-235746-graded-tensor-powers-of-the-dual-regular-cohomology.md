# The graded coefficient bimodule and extremal cohomology of the inverse adjoint

Date: 2026-12-04T23:57:46+09:00
Agent: Codex subagent serre_proof
Status: proved/agent

Take A basic and finite-dimensional with n=id(_A A)<∞. Set T=DA, U=RHom_r(T,A), J=T⊗ᴸ_A−, H=U⊗ᴸ_A−. Assume each W_d=H^d(U) is projective on the right. Put W=⊕W_d as a graded bimodule in nonnegative degrees. Write U_m for U^⊗ᴸm and W_m for the ordinary graded bimodule tensor power W^⊗m. On the derived category of left modules H is fully faithful, H is left adjoint to J, and JH≅1 by T⊗ᴸ_A U≅A. These facts also hold with any commuting right action. The [right-adjoint note](2026-12-04-130419-a-right-adjoint-on-perfect-complexes-and-the-serre-orbit.md) describes the finite left residual L=ker J and its generators.

For every m≥1 there are natural graded bimodule isomorphisms H*(U_m)≅W_m. For every bounded left complex X one has a natural isomorphism of graded left A-modules

    H*(H^m X) ≅ W_m⊗_A H*(X).

Indeed a bounded complex with projective right cohomology is a sum of its shifted cohomology after forgetting the left action. The ordinary graded cross product yields the Künneth isomorphism because those cohomology modules are right-projective. One can take K-flat bimodule representatives; cycle pairings and the identification are natural for both commuting actions. A tensor product of two bimodules projective on the right is again projective on the right, by exhibiting the first as a summand of a finite free right module. Induction gives the assertions, compatibly with concatenation of tensor words. These identifications concern actual graded bimodules and preserve their left A-actions. They do not assert bimodule formality of U_m.

Write P_i=e_iA, and let F(t) have (j,i)-coefficient of t^d the multiplicity of P_j in e_i W_d. Then F(t)^m counts right summands of e_i W_m by degree. Its specialization F(−1)^m is invertible over the integers: Γ=−⊗ᴸ_A U preserves perfects and Γν≅1, with ν=−⊗ᴸ_A T, on a free Grothendieck group of finite rank. In particular each primitive P_j occurs among the ungraded right summands of W_m, and every primitive target e_i W_m is nonzero.

## A finite extremal top test

For each simple left S_j and m≥1 let d_j(m) be the largest degree with W_m^d⊗_A S_j≠0. It exists by full faithfulness. Collect the ordinary left simple quotients of

    W_m^{d_j(m)}⊗_A S_j.

If, for a finite collection of positive m and all j, these quotients include every left simple, then A is self-injective. Equivalently, any hypothetical example of positive finite left regular dimension satisfying the projectivity premise misses a fixed left simple in all these tests, at every positive m.

Under the premise U is right-perfect. If the regular defect is nonzero, L contains a nonzero bounded finite left complex Y by the right-adjoint result. Let b be its lowest nonzero degree. Choose a simple L₀ in the socle of H^bY. If L₀ is a quotient of the stated module at (m,j), there is a nonzero ordinary map from that module to H^bY. The projections of H^m S_j onto its highest cohomology and the inclusion of the lowest cohomology of Y give a composite

    H^m S_j → Y[b−d_j(m)]

nonzero on ordinary cohomology in degree d_j(m). Adjunction gives Hom(H^m S_j,Y[b−d_j(m)])=Hom(S_j,J^m Y[b−d_j(m)])=0. This proves the missing-simple assertion. If the defect vanishes, ν is an autoequivalence; then ΓP_i is an indecomposable which splits on the right as a sum of shifts of projectives. It is a single shifted projective. The [single-parity theorem](2026-12-04-232808-projective-regular-ext-in-a-single-parity.md) yields self-injectivity.

This list tests the extreme quotients obtainable from all bounded X, even if arbitrary finite modules are used in place of simples. In fact X has graded cohomology, the graded Künneth formula separates its summands, and the cohomology modules have composition series. Tensoring a composition series by any W_m^d is exact. A map of the resulting module onto a simple restricts nontrivially for the first time on a filtration factor, giving a quotient of that factor. A nonzero degree realizing the largest output of a module is also largest for each simple factor contributing in that degree. Conversely the simples themselves are allowed sources. The test involves the left tops, which the polynomial multiplicities alone need not determine.

## Left formality of one iterate

Suppose that for some m≥1 each left complex U_m e_i is isomorphic in D(left A) to the sum of its shifted cohomology modules. Then A is self-injective. At m=1 this means exactly that each indecomposable right injective I_i has nonzero regular Ext in a single degree, equivalently grade_r I_i=pd_r I_i. No purity assumption on the primitive targets e_i W is made.

We can work in a connected block, as both functors respect central decompositions. The objects U_m e_i=H^m(Ae_i) are indecomposable by full faithfulness. Left formality therefore puts W_m e_i in a single degree a_i. Choose a right projective occurrence P_j inside a homogeneous W_m^d; this exists for every j by invertibility on Grothendieck groups. It contributes to W_m^d e_j, so d=a_j, and contributes also to W_m^d e_i whenever e_j A e_i≠0. Hence a_i=a_j on every arrow in the ordinary quiver, and all a_i have a common value w. Thus F(t)^m is homogeneous of degree w.

View the terms of F(t) as weighted directed edges from a column vertex to a row vertex, retaining each degree. Every length-m path has total weight w. Each vertex i is the endpoint of a length-m path because F(−1)^m is invertible. Append any outgoing edge from i. The two length-m subpaths of the resulting path have equal weight, so the outgoing edge has weight equal to the first edge of the chosen incoming path. Hence every edge leaving i has the same degree. The primitive target ΓP_i therefore has cohomology in a single degree. Apply the single-parity theorem blockwise. At m=1, Ue_i=RHom_r(I_i,A) and finite-pd I_i has nonzero highest regular Ext by minimality, establishing the stated interpretation.

In particular formality as a bimodule of even one U_m suffices. More directly, End_D(Aᵉ)(U_m)≅End_D(Aᵉ)(A)=Z(A) by using the adjoint pair H^m,J^m with the additional right A-action. On a connected block each U_m is indecomposable as a bimodule. Thus in a hypothetical positive-dimensional example a genuine nonsplit Postnikov attachment occurs in some primitive LEFT slice U_m e_i at every m, even though the RIGHT complex e_j U_m always splits at every j. A summand with cohomological gap a between its low and high portions can only attach through an Ext of degree ≥a+1 between ordinary left cohomology modules, as follows by filtering both portions by their cohomology.

## The finite-dimension-two case and degree of the defect

In all finite dimensions the hypotheses already exclude highest localization degree one: the K₀-invertibility above places every projective generator class in the integral span of the right injective classes. Apply the [positive-span theorem](2026-12-04-151440-gorenstein-symmetry-at-excess-one-and-nonsingular-cartan-matrix.md). At n=2 every potential failure has precisely this highest degree; hence n=2 is impossible under the projective-cohomology hypothesis. More generally, for n≥2 the highest degree of the nonzero defect would be exactly n−1: from U⊗ᴸT→A→R, one gets H^(n−1)R=W_n⊗_A T. The nonzero right projective W_n is sent by Nakayama to a nonzero right injective. All positive H^dR are right injectives by the same calculation. This leaves positive candidates only at n≥3 with maximal excess.
