# The integral graph of odd-cycle insertion needs at most one even auxiliary variable

Date: 2026-12-08T10:30:07+09:00
Agent: OpenAI Codex, direct compact-lift discovery assignment.
Status: proved/agent for the lifting theorem and its applications below, conditional on the existing integral chart and window constructions. The unstabilized lift of the signed chart remains a separate question.

## The two side classes of the graph

Let B be a smooth proper directed window with split ordered vertices over k, where k is a field or ℤ and the window has finite free integral Hom complexes. Denote its left and right vertex projectives by Pᵢ and Pᵢᵛ. Write Hᵢⱼ = χ Hom_B(Pᵢ,Pⱼ). Its matrix H is unitriangular. The class of the diagonal in the basis Pᵢ ⊠ Pⱼᵛ is H⁻¹. Indeed a matrix X of coefficients acts on the vertex basis of K₀(per B) by XH. This argument also works over ℤ since K₀(ℤ) = ℤ. The directed bar gives the same inverse by the finite geometric series for its strictly triangular part.

Use the integral clock-free signed chart D and its two window maps in coordinates U and V, as in the [three finite bimodule comparisons](2026-12-08-081546-three-finite-bimodule-tests-for-extracting-an-ordinary-arc-algebra.md). Put Uᵢ = U ⊗_B Pᵢ and Vᵢ = V ⊗_B Pᵢ. The local graph in the overlap, after using insertion to identify the further chart with D, is the diagonal Δ_D. Its one-sided restrictions are V and U*. Both evaluations U ⊗_B U* → Δ_D and V ⊗_B V* → Δ_D are equivalences, by the two fully faithful restrictions of the existing chart construction. Stars take the pointwise D-projective dual. In these formulas the identified target chart is used on the appropriate side, so treating its window map as U a second time would be incorrect.

Use the 32 chart vertex classes, two signed vertices each with four independent root/bulk choices. For D itself these can be used before the final connective shifts. Write A for the matrix expressing [Uᵢ] in those classes, one column per window vertex. Every type occurs, up to a shift, at an actual window vertex, including on each punctured face. Thus A is split surjective over ℤ. The clock-free insertion fixes the root and adds one copy of it to the odd-color vertex C₀. The even-color space is its translate under T and does not give another independent vertex. Consequently [Vᵢ] are the columns of A′ = T A, with

    S = [[1,1],[0,1]],                 T = S^⊗4 ⊕ S^⊗4.

The signs of any finite-window vertex shifts are already in A. T is unimodular. Exactly the same reasoning applies to the punctured and full two-coordinate charts, with T = S^⊗2.

The formal free abelian group of chart vertices and the formal group of their exterior pairs inject into their compact Grothendieck groups. At either signed block, independently take an external product of four odd-cycle modules with half-lengths nᵣ ∈ {1,2}; restrict the appropriate full product to its punctured factor. Extend by zero on the other signed block. Each module is proper and evaluates on the two vertex projectives of each coordinate with dimensions (1,nᵣ). The two rows (1,1),(1,2) form an integral unimodular matrix. Their products separate all chart vertex classes. Exterior products of these modules with their k-duals separate the external pair classes, using ordinary Euler characteristics. The same tests over ℚ detect integral relations, as all indicated integral classes are given in this free subgroup and descend to the same test matrices. The two-coordinate version uses just two independent half-lengths. No assertion that these classes exhaust the entire K₀ of the chart is needed.

Applying the two evaluations to the finite bar diagonal consequently gives an equality of integer matrices

    A H⁻¹ Aᵗ = A′ H⁻¹ A′ᵗ.                                    (1)

Indeed its two sides are the external-pair coefficients of the same Δ_D. A global coefficient matrix X has the desired two one-sided classes exactly when

    A X H = A′,                    H X A′ᵗ = Aᵗ.               (2)

For the first equality evaluate the D–B diagrams on their right window vertex. For the second evaluate the B–D diagrams on their left window vertex and use the dual chart basis. Evaluation on every window vertex detects these whole classes: filter the diagram by the directed finite window, with factors its vertex values tensored with the corresponding oriented vertex simples. The simples have integral finite projective resolutions, and H is unimodular. All vertex values used here lie in the free chart subgroup just described.

Both equations can be solved simultaneously. Set C = A′ H⁻¹, J = H⁻¹ Aᵗ and N = A′ᵗ. Let E be a right inverse to A and L a left inverse to N. Then (1) is AJ = CN and

    X = E C + (J − E C N) L                                    (3)

satisfies AX=C and XN=J. Represent X globally by a finite object, using shifted external projectives for negative multiplicities. Its two one-sided **classes** agree with those of the graph. This does not assume there are any compatible isomorphisms on a global object of class X.

## The remaining obstruction and its external product

For clarity write L,M for the two singly localized compact kernel categories, I for their double overlap and V for the idempotent-complete compact joint quotient. Their Ind-categories have the pullback description proved in the [common-lift theorem](2026-12-05-063438-a-uniform-lift-for-compact-adjunctions-after-exterior-product.md): V consists of compact triples with an overlap equivalence. The square

    V → L
    ↓   ↓
    M → I

becomes a homotopy pullback square under **nonconnective** algebraic K-theory. Here is a direct excision check. On the Ind-categories the top map is a localization: to an L-object x one may assign the triple (x, localize-right(x), identity) with the double-local image restricted back to M. This is its fully faithful right adjoint, by the mapping-pullback formula. Its kernel consists exactly of (0,y,0) for y in the kernel of M → I. The bottom row is the localization in the remaining variable. Its kernel is generated by the exterior products of the indicated source-side compact cone generators with the localized representables on the other side. These are compact in M, and the corresponding triples (0,y,0) are compact in V by the same mapping-pullback formula. Both rows therefore give exact sequences on compacts, up to idempotent completion, with identical left kernel. Nonconnective K-theory carries exact sequences to cofiber sequences, so comparison gives the stated cartesian square. For the localization property see Blumberg–Gepner–Tabuada, *A universal characterization of higher algebraic K-theory*, arXiv:1001.2282v4, source `references/items/arxiv/1001.2282v4/source/arxiv-source.tex`, introductory statement around lines 415–427 and definition around lines 4108–4120. The argument needs no excision assertion for arbitrary squares of rings.

Writing q for the original window map into V and P for the actual graph triple, (2) and the exact sequence of this square yield

    [P] − q[X] = ∂g,                  g ∈ K₁(I).                (4)

This accounts for the actual clutch. Its representative is determined only modulo the two side images. We do not set g to zero.

Now tensor the finite window in each variable with a finite window W for a chart R, and take the two enlarged localizations simultaneously in corresponding primary and auxiliary variables. Exterior tensor with the global diagonal Δ_W gives an exact functor on the original joint square into its enlarged square: on L or M tensor with the appropriate singly localized graph of Δ_W, and on I tensor with the double-localized diagonal Δ_R. These functors commute with all four edges by associativity and homologicality of W → R. They carry (4) to the corresponding diagram's boundary formula. If [Δ_R]=0 in K₀(per(Rᵉ)), the map on K₁(I) given by exterior product with Δ_R vanishes. Indeed the exterior product is biexact and the assignment of an object in its second variable to the induced map on K₁ of its first is additive on triangles and factors through K₀. The finite global part q[X] ⊠ Δ_W lifts from the new finite enveloping window. Hence the stabilized graph triple has a global compact lift, by the dense-subcategory class criterion. It retains its actual overlap identification.

Take R = k[z] with z in cohomological degree two and zero differential. A two-layer auxiliary window W has two vertices and two parallel arrows, the link in degree zero and z in degree two. Inversion of the link gives exactly the one-generator tensor algebra k[z]; this is the one-generator instance of the layer theorem. Shift a layer to make the finite window connective if needed. The diagonal has a two-term resolution on multiplication by z_left − z_right of even degree, so its class over Rᵉ vanishes. The residue k is proper perfect with exterior self algebra on one class of degree −1 by its one-step Koszul resolution. Thus **one even variable suffices for this actual odd-cycle graph**. After scalar marking the signed example has singular endomorphism algebra Λ(k²), both generators of degree −1, over every field. This does not yield pure degree-zero Tor by itself. One may equally take |z| an arbitrary positive even integer and obtain an additional exterior class of degree 1−|z|. The window, the solution (3), the relative diagonal resolution, the K-theoretic argument and the compact-density theorem all work over ℤ. With the integral clock-free input the lift is a single integral compact bimodule, including after all field base changes. No explicit matrices for that final kernel are claimed.

## The diagonal of the punctured and signed charts

For the raw chart R₀ every Euler pairing between two odd-cycle marks is zero: at different lengths the two modules are totally orthogonal and at equal lengths they have the circle algebra. Its smooth diagonal lies in the vertex-pair span, by the finite cellular diagonal or the finite window evaluation. The same two half-length tests separate that span, so [Δ_R₀]=0. The full chart S adds the single degree −1 relative cell η at the root, dη=c. On every pair it adds a degree-two row Hom(PM_i,PM_j) to the old mapping cochain. The Euler pairing is therefore identically one on the odd cycles. This is precisely the value of the root vertex pair; separation gives [Δ_S]=[P_root ⊠ P_rootᵛ]. Thus [Δ_U] for U=S⊗S is the analogous joint-root pair.

For a pair of marks on C with independently chosen half-length in each coordinate, the mapping pullback for the three faces gives Euler characteristic zero. Each face has an R₀ coordinate and its Euler characteristic on that pair is zero. The four root/bulk vectors obtained from half-lengths 1 and 2 again separate every chart vertex, and testing both inputs separates all exterior pairs. The diagonal of C belongs to the vertex-pair span by the finite face window evaluation, so **[Δ_C]=0**. The clock-free signed chart also has zero diagonal class. Each of the two signed vertex blocks, U⊗C and C⊗U, has a zero diagonal factor. Each term of its mixed coefficient is an exterior product of a root pair with a one-sided extension of Δ_C or a one-sided extension of its dual, with the factors exchanged as appropriate. All these classes vanish by exactness; their fiber and cofiber do as well. The length-one relative bar for the triangular gluing expresses its diagonal by the two induced vertex diagonals and the induced mixed coefficient. All three classes vanish. These arguments are integral by the rational separation test on the known free external-pair expansions, or by the integral bar and its root operations.

More generally two compact graph triples P₁,P₂, each matching the two side classes of a finite Xᵢ, have a directly liftable exterior product whenever both graph classes on their double overlaps vanish. To see this, first add and subtract q[X₁] ⊠ P₂. Exterior product with the fixed triple P₂ sends the boundary g₁ to g₁ ⊠ [P₂|I]; this is zero. Exterior product with q[X₁] sends the boundary g₂ to [qX₁|I] ⊠ g₂; this is also zero because [qX₁|I]=[P₁|I]. The finite X₁ ⊠ X₂ remains. This yields actual unstabilized compact adjunctions for simultaneous insertion on C⊗C, with marks having C*(S³×S³), and for the exterior square of the signed chart itself, with marks of algebra Λ(k²). The unrestricted raw chart R₀ need not have full insertion. Its zero diagonal alone does not give a graph triple of the required kind.

Zero class of Δ_D in per(Dᵉ) does not by itself give vanishing under **convolution** by D. Since D is not proper, arbitrary exterior Dᵉ projectives cannot be composed over D while preserving bimodule perfection. In particular treating its vanishing class as the zero identity functor would already be wrong for k[z₂].
