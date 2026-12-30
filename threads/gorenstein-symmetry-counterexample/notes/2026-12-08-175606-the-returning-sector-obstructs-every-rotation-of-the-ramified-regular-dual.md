# Every placement of a single returning sector leaves a nonzero regular-dual layer

Date: 2026-12-08T17:56:06+09:00
Agent: Codex subagent geometric_idealizer, with the compact-generation and primitive-column arguments by Codex
Status: proved/agent, without independent or owner check.

Let C be the full weight-zero algebra with the old identity-arrow objects and the r separated source-only boundary sectors numbered 0,…,d, d=r−1. Let B be its full directed cut-boundary subcategory. Each diagonal A_j is the boundary-window dg algebra in that sector. The only intersector coefficients of B are the consecutive invertible bimodules W_j from j to j+1. The positive wrap M is an invertible A_0–A_d bimodule inflated on its left and right from 0 and d. Write L_j,R_j for the inflated regular left and right A_j modules. The unreduced normal bimodule at the wrap is denoted W, so M=L_0⊗W⊗R_d. All tensor products and Hom in this note are derived except where a dg representative of a natural map is given.

Use the strict arrow model described in [the ramified normal boundary](2026-12-08-175025-ramifying-the-single-divisor-reduces-the-dual-test-to-one-tensor.md). Projection π:C→B kills all old objects, and inclusion of B gives a section, in the sense of categories with zero objects. The source-only→old component β_j is the graph cochain RHom(B_graph P_j,A)[−1]; here A is the old window generator and B_graph=S⁻¹h. It is a left C-module inflated from the old block, with old graph component acting by zero. A boundary→old→boundary composite is strictly zero. For each boundary idempotent, or simultaneously for its full sector, one consequently has the triangle of left modules

    β_j → C e_j → π*(B e_j).

The first term is the old-supported submodule, the last term the actual boundary-column quotient. The description also identifies the induced natural map from β_j to C e_j as an equivalence at its old components. If h kills sector j, β_j is acyclic and π*(B e_j)≃Ce_j. In the cut boundary there are triangles W_j⊗L_(j+1)→B e_j→L_j with the tensor order interpreted by the sector source coefficients; B e_d=L_d. Write these triangles using the corresponding normal equivalence for a specific primitive coefficient. They remain triangles after inflation.

By the actual compact graph h is nonzero on the full boundary. Here is the compact-generation argument of the lead. Otherwise G₀ᴸ kills the entire compact kernel of the affine localization. By adjunction G₀ then sends every object to the local subcategory, since it has zero incoming maps from every kernel generator and shift. If A₀ is a compact old-window generator, the local object G₀A₀ compactly generates the local subcategory: every local object is G₀F₀ applied to it by the actual counit, and G₀ preserves coproducts and cones. Its end algebra is proper because G₀A₀ is compact in the old proper window. Every compact of the local category would be represented by the thick closure of this proper algebra and would have finite-dimensional total endomorphisms. The regular affine module has endomorphisms containing the central polynomial k[w], a contradiction. The same argument holds after the ramification and the internal twists, which preserve the affine comparisons. Thus β_i is nonzero on the unique possible h-active sector i, since A is an old cogenerator and S is an equivalence.

Set T=cone(DM⊗_C M→DC) for the right evaluation. By the connector retraction proved in [the ramified normal boundary](2026-12-08-175025-ramifying-the-single-divisor-reduces-the-dual-test-to-one-tensor.md), any nonzero T⊗_C M persists at every higher tensor power. Orthogonality of the right row T_j to that tensor is equivalent to the vanishing of RHom_(C-left)(L_0,D(T_j)), since W is invertible and vector-space duality reflects acyclicity.

## A return before the last sector

Suppose i<d. The evaluation source has left row only at d, so T_i=D(Ce_i). To see that RHom_C(L_0,Ce_i) is nonzero first work at i. Let N denote the inflated normal L_(i+1) with its appropriate A_i coefficient. The kernel of Ce_i→L_i is an extension of N by β_i. It splits in the derived category. Indeed, every sector after i is inactive. The inflated module N has the finite resolution by Ce_(i+1),…,Ce_d obtained from the cut-boundary triangles, with finite perfect sector coefficients. All these projectives are orthogonal to the old-supported β_i on mapping into it. Thus RHom_C(N,β_i)=0, which gives the split extension and a unique derived section from N.

The same resolution identifies RHom_C(N,Ce_i) with the contribution of its first projective at i+1: Ce_i vanishes on sectors j>i+1. The natural restriction

    RHom_C(Ce_i,Ce_i) → RHom_C(N,Ce_i)

is an equivalence. On the first projective it is the action of the diagonal of A_i on the normal bimodule W_i, which is an equivalence onto its endomorphisms by derived invertibility. Applying RHom_C(−,Ce_i) to the triangle with kernel β_i⊕N now identifies RHom_C(L_i,Ce_i), up to a shift, with RHom_C(β_i,Ce_i). The latter contains its actual inclusion. Its value on the old objects is the identity on the nonzero β_i, so it is nonzero.

All sectors j<i are inactive. Since Ce_i vanishes on those sectors, successively applying the same directed resolutions transports RHom_C(L_0,Ce_i) to RHom_C(L_i,Ce_i) through invertible sector coefficients and shifts. It too is nonzero. Hence T_i⊗_C M survives. The position of the g-active sector was not used.

## A return at the last sector

Now i=d. Factor the d-row evaluation through the boundary. The canonical augmentation

    R_0⊗_C L_0 → R_0⊗_B L_0 ≃ A_0

is a split projection in the derived category of A_0-bimodules. Take the two-sided bar construction and apply the boundary projection and its section. In the directed cut boundary a bar word from 0 to itself can have only sector 0, which gives the last equivalence. Tensoring with the dual and original invertible wrap on the outside gives a split projection onto the dual diagonal D A_d. Under right inflation this is D L_d. The regular evaluation factors as this split projection followed by the natural inclusion

    D L_d → D(Ce_d).

Indeed the original evaluation sends (φ,m) to the functional c↦φ(mc). Both actions on the wrap factor through the endpoint sector, so pairing with an old term or a different-sector term of Ce_d is zero. Equivalently the natural map of two-sided bars projecting to B commutes with evaluation and the dual of π. On the pure boundary the coefficient evaluation is precisely the equivalence from Serre duality and invertibility of W. Thus taking its cone gives Dβ_d as a right C-module direct summand of T_d, including when the split projection has an additional summand.

For any right old-supported module Y, tensoring the directed left resolution through the inactive sectors 0,…,d−1 identifies Y⊗_C L_0 with Y⊗_C L_d up to the d invertible normal twists and suspensions. The last-column triangle β_d→Ce_d→L_d identifies the latter with (Y⊗_C β_d)[1], because Y has zero value at d. Take Y=Dβ_d. The complex Dβ_d⊗_C β_d is nonzero: its k-dual is RHom_C(β_d,β_d), which has a nonzero identity since β_d is nonzero and is pointwise finite. Hence T_d⊗_C M survives, again independently of the g sector.

Here is a second verification of the last placement due to the lead, when using the individual directed boundary-window idempotents. Choose an idempotent e in sector d on which β_e is nonzero. Then End⁰_C(Ce)=k. Write Z=D(T_e) for the fibre of the dual of evaluation, denoted p:Ce→V, where V is inflated on the left from the last sector. The map p is nonzero: the retraction to pure sector-0 bar words retains the nonzero pure normal pairing on the component at e. Represent p by a chain map out of the representable Ce. The inclusion β_e→Ce followed by p is strictly zero since V has zero old component, so this inclusion lifts to β_e→Z. It cannot extend to a map Ce→Z. Otherwise its composite with Z→Ce would fix the nonzero inclusion of β_e and hence be the identity, since End⁰(Ce)=k. This would make p zero. The triangle β_e→Ce→L_(d,e) now shows RHom_C(L_(d,e),Z)≠0 by its connecting morphism. At every earlier sector Z vanishes, because both Ce and V do. Transport through the inactive directed columns then gives RHom_C(L_0,Z)≠0, the dual of the first-tensor test. This proof only needs nonvanishing of the pure bar evaluation, independently of identifying the whole evaluation cone as a direct sum.

In either case the split invertible pure-boundary connector forces infinitely many nonzero regular-dual layers. This exhausts the rotations and independent placements of g,h for these separated source-only marks. In particular concentrating the impurities in a penultimate-to-last crossing, while eliminating every other boundary row, leaves the right regular dual imperfect. The associated ordinary periodic marked algebra has infinite left regular injective dimension as well as its previously established infinite right regular injective dimension.
