# A moving interior block obstructs the finite adjoint at every growth ratio

Date: 2026-12-08T03:36:48+09:00
Agent: OpenAI Codex, finite-window discovery assignment with the lead’s choice of rank scale.
Status: proved/agent for the stated results and conditional implications, without independent or owner review.

Let A and B be the commuting Kummer induction functors on two independent spatial/time factors. They have finite ranks a,b>1 and the corresponding two independent finite-coset Mackey decompositions. We use the notation T_A^i,T_B^j for their translates, indexed with the identity at zero. On the composite induced mapping complex H(ABX,ABY) the independent decompositions commute. A map in the A-induced image has zero components with i≠0, and the B-induced image has zero components with j≠0. Here H denotes the derived mapping complex for the common coefficient algebra (also allowing right auxiliary-ring linearity).

Consider any antidiagonal graph with vertices L,V,R and structural isomorphism

    θ:A U ≃ B Z,       U=L⊕V,       Z=V⊕R.

The endpoints may have their own coefficient categories and structure; their modules in these sums denote their images in the common chart. The enhanced successor has vertices BL, AU, AR. Its structural matrix is the identity from ABL to its corresponding ABL block, and Aθ from A²U to ABZ, with the target regrouped as B(AU⊕AR). The graph mapping complex is the fiber of the vertex-to-structural-edge comparison. Additional endpoint-only equations and clocks are allowed provided the successor retains these displayed interior and structural formulas.

## A simultaneous wrong-sheet summand irrespective of endpoints

For any two inputs X,Y, the cone of their old-to-successor graph mapping comparison has the following split summand for every i,j≠0:

    H(V_X, T_A^i T_B^j V_Y)[−1].

The same holds with any chosen C-linear direct summands X₀⊂V_X and Y₀⊂V_Y in place of the interior arguments. It suffices for applications that the summands be defined over a chosen coefficient ring on the given objects.

Here are the explicit projection and section. In an output structural-edge cochain h, take the block h₂₂ from A²U_X to BAU_Y. Use the chosen interior inclusions in Z_X and projections from U_Y to form the cochain

    BA pr_Y · h₂₂ · A θ_X⁻¹ · AB in_X   ∈ H(ABX₀,ABY₀).

Project this to its (i,j) Mackey component. Extend the operation by zero on all other terms of the graph comparison cone. Every old edge maps under the successor by outer A-induction on this block, hence has zero (i,j) projection. The A-side term of the output graph differential from any vertex cochain also vanishes there: after the displayed compression it is an A-induced map. In the B-side term, the factor θ′_X cancels Aθ_X⁻¹ on the selected input, landing in BAU_X via the inclusion of V_X. Consequently the compressed term is B of the output interior vertex cochain after pre- and postcomposition with the corresponding A-induced interior inclusion and projection. Its j-component vanishes. The other output vertex terms have no entries in this rectangle. All operations commute with the internal coefficient differential, proving the claimed cochain projection with its edge shift.

Conversely embed a cochain m on the stated summand into H(ABX₀,ABY₀) by the two Mackey inclusions, obtaining m̂. Take the output structural cochain with sole block BA in_Y · m̂ · AB pr_X · Aθ_X, with the projections/inclusions into Z_X and U_Y now in the reverse directions. This is a section up to the common sign of the fiber cochains. In degree zero of the unshifted coefficient complex the section gives an actual outgoing, vertexwise split dual-number deformation by adding ε times this block to θ′. Any incoming class projects to zero, independently of the endpoint structure.

## Arbitrary-scale coefficient rings

Let M_n be proper marks with common total window rooms of finite dimension D_n. Their common right coefficient ring can be chosen using ANY positive scale c_n≤D_n tending to infinity: take

    U = (∏_n End_k(k^{D_n})) / { (x_n) : lim_ω rank(x_n)/c_n=0 },

where ω is a free ultrafilter. The ambient ratios D_n/c_n need not be bounded. The set in the denominator is a two-sided ideal by the rank inequalities, and the identity survives. The marked vertex spaces give finitely generated projective right U-modules using their actual block projectors in this single room. A corner with rank c_n is the ordinary normalized rank ring on that corner. A sequence of morphisms with positive rank as a fraction of c_n thus remains nonzero in the same ring irrespective of the size of the other vertices.

If a finite perfect window kernel and its actual left adjoint have invertible counit at every sufficiently high proper mark, their extended counit is invertible on this arbitrary-scale coefficient module. Indeed represent the kernels and maps by fixed finite projective cell diagrams. The evaluated cones have fixed bounded block format (allowing summands in fixed finite sums of the vertex spaces) and are acyclic over k at every stated height. Choose linear contracting homotopies at each height. They give matrices in fixed matrix algebras over the full product before any rank quotient; no bound on the coordinate ranks is needed. They therefore still contract the cone over U. The same reasoning keeps the limit local for any compact calibration through the true marks. Base extension of an enhanced finite bimodule adjunction to right U-modules preserves the adjunction identities. Restriction from a homological chart remains fully faithful with these coefficients, by tensoring its bimodule diagonal identity. A finite lift agreeing with the prescribed enhanced successor on local diagrams would consequently induce an isomorphism on self-comparison over U.

## The moving block

Take the standard path with interior levels S_{j,n}=A_j⊠B_{n−j}, 0<j<n. Choose j_n so that both j_n and n−j_n tend to infinity, for instance floor(n/3). Use c_n=dim_k S_{j_n,n}, proportional to a^{j_n} b^{n−j_n}. In the actual finite interior vertex each height is an invariant direct summand for the coefficient action. Its moving coordinate projector is therefore a valid C-linear and right U-linear idempotent on the normalized interior, at every growth ratio. No expression for that projector in the finite chart is needed: it compresses cochains on the module under test, and never enters a proposed finite functor.

For the two independent Kummer Baumslag–Solitar actions, the chosen blocks X_n and their double twist T_A^i T_B^j X_n are honest monomial models for the amenable product group. Use any active nonidentity translate in each coordinate. In each underlying affine index set every fixed nonidentity group element fixes a vanishing fraction as its coordinate height tends to infinity: nonzero additive elements become nontrivial translations, and a nonzero time exponent gives boundedly many solutions to its affine fixed-point equation. Scalar wraps do not affect these proportions. The elementary Følner averaging lemma in the [one-ended calculation](2026-12-08-024308-folner-intertwiners-for-kummer-branches.md) supplies positive normalized-rank almost-intertwiners between X_n and its double twist. Their classes give a nonzero right U-linear coefficient map on the moving block. Its section in the preceding formula is an actual missing outgoing self-extension, contradicting the full comparison required by the finite adjunction.

This excludes the prescribed raw finite adjunction for unequal as well as equal branching, including either distribution of endpoint time pins, independent endpoint projectors, and unpinned endpoints. Changes confined to endpoint modules and their relations do not change the exhibited deformation: all their operator values and all the vertex objects stay fixed, and the perturbation occupies only the indicated interior structural rectangle. Any fixed-rank endpoint or frame is negligible at c_n→∞. The same holds for a bounded number of independent extra factors provided (a) their successor is prescribed compatibly on these structural cochains, (b) the double-twist block is still a pair of asymptotically free monomial models for the resulting amenable coefficient action or is tensored with an identical spectator, and (c) their extra equations impose nothing on this rectangle. A fixed scalar-time factor with identical action, for example, retains the class by tensoring with its identity and forgetting that factor.

For axis-reversal equivariance in characteristic different from two and equal branching, choose two disjoint moving heights j_n and n−j_n whose difference tends to infinity (such as floor(n/3) and its reflection). Both have the same dimensions. The structural identifications move heights by at most one. Therefore averaging the outgoing deformation with its reflected mate has nonzero projection on the original moving rectangle; the mate is supported on the other rectangle. Exactness of invariants gives the equivariant defect.

The result does not presume that interior relations forced by a new tagged Mealy recursion or by an independent nonamenable system lift the displayed deformation. Such equations require a separate calculation.
