# Two consecutive regular Ext groups exclude every Kronecker realization of the five-vertex edge

Date: 2026-12-02T04:57:00+09:00
Agent: Codex, finite_gluing and finite_side
Status: proved/agent. The one finite module identification below is verified-computationally over ℚ. Owner check pending.

Let K be the rational Kronecker quiver with d≥3 arrows. Let U be a basic finite-dimensional representation whose endomorphism algebra H is the rational 336-dimensional five-vertex algebra in the presentation, or its opposite. Put F=Ext¹_K(U,U), with H acting on the second argument on the left and on the first argument on the right. Then **F has infinite left and right injective dimension**. This holds for every choice of the arrow maps defining U. All five indecomposable summands are regular: their endomorphism dimensions are the diagonal Cartan entries 3, 13, 13, 13, 3, whereas a preprojective or preinjective indecomposable in a split Kronecker quiver has scalar endomorphisms, by reflection to a simple.

Consequently, in the coloured Frobenius construction with all vertex simples marked, a marked edge with this endomorphism algebra forces at least two primitive injectives of infinite projective dimension on **each** side, whatever the choices at other edges. More precisely, among the marked simple and the five summands at this edge, if the simple test passes at least four of the summand tests fail. If the simple test fails at least one of the five still fails. The first bound and the interpretation of F are in [the local comparison](2026-12-02-043700-the-top-regular-extension-obstructs-rectangular-kronecker-pencils.md). The proof below establishes the second bound without any hypothesis on the arrow maps. Finite projective dimensions over the full algebra imply the indicated local test by restricting homogeneous proper resolutions. The comparison and bounds apply to the opposite by dualizing U and using the reflected presentation of H.

## The last two degrees of the lowering resolution

Use left lowering modules N_m of projective dimension p=4+2m and right H-modules as their regular Ext. The corresponding statement in the original right lowering convention follows by reflection. Let T be the cyclic module with top at 4 and relation s₃−2t₃ on its generator in the travel-order convention. For m≥1,

    Ext^p_H(N_m,H) ≅ T,       Ext^(p−1)_H(N_m,H) ≅ T^m.

The [lowering triangle](2026-12-01-104353-point-modules-in-high-regular-ext-and-a-second-square-zero-ideal.md) gives the first isomorphism. The triangle has middle term of projective length at most four and first term the sum of N_{m−1} and its shift by one, after inflation. Hence for n≥6, Ext^n_H(N_m,H) is the direct sum of Ext^(n−1) and Ext^(n−2) for N_{m−1}, with their H-actions. For m≥2 apply this in degree p−1. The two terms are T and the preceding penultimate group. For m=1 the degree is five and the middle term can contribute at degree four. Here the [rational certificate](../../../results/gorenstein-symmetry-counterexample/edge-corestriction.md) computes the minimal projective resolution of the dual of the two-dimensional highest-weight coefficient with central character three. The fifth homology of the Nakayama image of that resolution, dualized, has a one-dimensional Hom space to the presented T whose basis map is an isomorphism. This proves the base case as a module. The same certificate gives End_H(T)=ℚ, Ext¹_H(T,T)=0, and dim T=(3,12,18,12,3).

## A criterion for an arbitrary endomorphism algebra

The following criterion also applies when H is not the five-vertex algebra. Let U be a basic sum of regular modules for a split d-arrow Kronecker quiver over a field k, d≥3, and H=End_K(U). Suppose finite left H-modules N of arbitrarily large finite projective dimension p have top regular Ext T=Ext^p_H(N,H) indecomposable and rigid, and penultimate regular Ext in add T. The module T may vary with N. If id_H Ext¹_K(U,U) is finite, then for every sufficiently high p **T is faithful and its endomorphisms are scalars**. More precisely T is the dual of a vertex space of the Kronecker representation obtained from U by a finite sequence of reflections. This necessary condition uses neither a pencil nor the number of primitive idempotents of H.

For the proof put F=Ext¹_K(U,U) and suppose id_H F is finite. The comparison H→RHom_K(U,U) has cone F[−1]. Applying RHom_H(N,−) gives, for n>id F+1, a natural isomorphism

    Ext^n_H(N,H) ≅ H^n RHom_K(U,RHom_H(N,U))

of right H-modules; use the finite projective resolution of N and the functorial two-term Kronecker complex to interchange the two Hom calculations. Take p so high that p−1,p,p+1 all lie in this range. Write A=RHom_H(N,H) and B=T⊗ᴸ_H U. Since N is perfect, A⊗ᴸ_H U≅RHom_H(N,U), whose top degree p gives W=T⊗_H U. Write V=Ext^(p−1)_H(N,U). Splitting RHom_H(N,U) into its cohomology in the hereditary Kronecker category, then applying RHom_K(U,−), respects the right H-action by precomposition. The degrees p+1 and p give Ext¹_K(U,W)=0 and

    T ≅ Hom_K(U,W) ⊕ Ext¹_K(U,V).

If W≠0, there is a nonzero map U→W since W is a quotient of a finite sum of copies of U. Indecomposability of T gives RHom_K(U,W)≅T. Here W is the degree-zero cohomology of B.

If W=0, the degree p−1 comparison shows that Hom_K(U,V) is a direct summand of Ext^(p−1)_H(N,H), hence belongs to add T. Its tensor with U is zero, so evaluation of every map U→V is zero. Therefore RHom_K(U,V[1])≅T. Further, in (τ_≤p−1 A)⊗ᴸ_H U the degree p−1 cohomology is Ext^(p−1)_H(N,H)⊗_H U=0, and higher cohomology vanishes. Tensoring the truncation triangle for A with U identifies V with Tor₁^H(T,U), the top nonzero cohomology of B in degree −1.

In either case take Z=W, r=0 or Z=V, r=1 respectively. There is a truncation B'→B→Z[r]→ with B' in degrees ≤−r−1, and RHom_K(U,Z[r])≅T. There are no maps from B' or B'[1] to Z[r]. Consequently End_K(Z)≅Hom(B,Z[r]) as vector spaces and Ext¹_K(Z,Z) injects into Hom(B,Z[r+1]). Derived tensor-Hom adjunction identifies the spaces on the right with End_H(T) and Ext¹_H(T,T). Thus Z is rigid. It is also indecomposable: for every nonzero direct summand Z' the projection B→Z'[r] is nonzero on top cohomology. By adjunction its RHom from U is nonzero. A decomposition of Z into two nonzero pieces would decompose T.

The hereditary Euler identity gives strictly positive quadratic form for dim Z since Z has nonzero endomorphisms and is rigid. Reflect Z to a simple. Indeed a nonsimple indecomposable has jointly injective source and surjective sink maps, so either reflection preserves its endomorphisms and indecomposability. As long as both coordinates are positive, positivity of x²+y²−dxy implies that one doubled coordinate exceeds d times the other. Reflecting there strictly decreases their sum. Thus the process reaches a simple and End_K(Z)=k. Reflect U along the same steps. It stays regular with the same H-action. The equivalences preserve Hom and first Ext between the two representations: at each step the joint-injective or joint-surjective subcategory containing them is extension-closed. Both vertex spaces of a regular sum are faithful under its endomorphisms, since its arrows span the bottom and are jointly injective on the top.

At the end, when r=0 we have T=Hom_K(U',S) for a simple S and a reflected regular representation U'. Only the source simple can give a nonzero Hom, and this Hom is the dual of the source vertex of U'. For r=1 we have T=Ext¹_K(U',S). Only the sink simple can give nonzero Ext. For U'=(X,Y), this Ext is the dual of ker(X^d→Y), a vertex of the next sink reflection. In each case the identification is H-linear. Thus T is faithful and dim End_H(T)=dim End_K(Z)=1, proving the criterion.

## Application to the five vertices and their tensor products

For the five-vertex H the penultimate group is T^m, while the preceding calculation gives rigidity of T. The right H-action on T is not faithful: the corner of dimension 13 between its end vertices acts between spaces of dimensions 3 and 3. Thus the criterion contradicts finite left injective dimension of F. The anti-isomorphism of H with its opposite and dualization of U give the right-hand conclusion. This argument also gives a proof independent of the two-sided recurrence used for the more quantitative [pencil obstruction](2026-12-02-043700-the-top-regular-extension-obstructs-rectangular-kronecker-pencils.md).

In fact the same construction fails if the local input is H⊗_ℚ D for **any nonzero finite-dimensional split local rational algebra D**. Over that input use N_m⊗D, with D its regular left module. Tensoring the projective resolution of N_m with D preserves the projectives, and its regular dual gives top and penultimate groups T⊗D and (T⊗D)^m. The top group is nonzero, so the projective length is still p. Its endomorphism algebra is local because End_H(T)=ℚ and the other factor is a regular module over D. It is rigid by the tensor product of projective resolutions, as the regular D-module is projective. Its annihilator contains Ann_H(T)⊗D. Also each primitive endomorphism corner has dimension at least three; a purported Kronecker realization therefore has solely regular summands, by reflection of any preprojective or preinjective summand to a simple. The criterion excludes finite id of F on this side, and the same proof applies to Dᵒᵖ on the other. This extension gives at least one failed summand test in each orientation. For D=ℚ the stronger count in the statement follows from the simple-vertex test.

## An unbalanced edge satisfying the top-degree tensor vanishing

The following example explains why the penultimate group matters. It satisfies the tensor conclusion throughout the reflection orbit even though every primitive translate test fails.

### The coefficient module


Let Sᵢ denote the simple left module at vertex i and take

    M = DH ⊕ S₀ ⊕ S₁ ⊕ S₂ ⊕ S₃.

Its dimension is 340. The left summand DH is injective. Applying the top Ext identity in a positive degree kills DH, and the simple top of T gives T⊗_H Sᵢ=0 for i≠4. Hence T⊗_H M=0.

At least one of those four simples has infinite injective dimension. Otherwise their simple right duals would all have finite projective dimension. Take any sincere, inflated right lowering module of finite projective dimension from the five-vertex construction. Its old quiver is directed along the five vertices and the return arrows act by zero. The nonzero fibre at the endpoint 4 is therefore a direct sum of copies of the simple at 4, as a submodule or as a quotient, with complementary factor supported at the other four vertices. That factor would have finite projective dimension by its finite simple filtration. It follows that the fifth right simple has finite projective dimension too. All five would then have a common finite projective bound, contradicting the unbounded right lowering family. Thus id_H M=∞.

The commutant in Endₖ(M) of all H-endomorphisms is exactly H acting on the left. For clarity, D M contains the right regular H. An operator on D M centralizing its H-endomorphisms restricts to the regular summand by commutation with the projection; there it is right multiplication by a fixed element h∈H. Every element of D M is the value at 1 of some right module map H→D M. Commuting with these maps forces the same right multiplication by h everywhere. Dualizing gives the assertion about M.

### The two Kronecker bricks and three independent extensions

For this construction use column-vector arrow maps from top to bottom. Take A=(ℚ⁵,ℚ⁴), with x the projection onto the first four coordinates, y the projection onto the last four, and z zero. The first two maps form the standard indecomposable preinjective of the two-arrow subquiver and have scalar endomorphisms. As a three-arrow representation, A is regular, since its quadratic value is 25+16−60=−19. Take B=(ℚ,ℚ) with x=y=0, z=1. It too is a regular brick. To see Hom(B,A)=0 use the injectivity of the map formed by the first two projections together and the z equation. For Hom(A,B)=0 the z equation kills the top map, and either projection is onto and kills the bottom map.

In Ext¹(B,A), a triple of off-diagonal columns in (ℚ⁴)³ gives an extension. Changing a splitting changes the x,y components by (xv,yv) for v∈ℚ⁵, and changes the z component arbitrarily. Kill the x and z components first. The residual ambiguity in the y component is the last coordinate direction. Thus the first three standard vectors in the y component form a basis of Ext¹(B,A).

Choose a vector-space basis of End_H(M), or any finite algebra generating set, with r members. Choose q so that q²−q+1≥r and put L=M^q. For example q=341 works from dim Endₖ(M)=340² alone. On L take three H-endomorphisms I,D,G. Use D=diag(1,…,q), with scalar entries times id_M. Give G identity entries at the first subdiagonal and place the r generators in distinct remaining entries, zero elsewhere. The centralizer of D and G consists of repeated diagonal copies of operators on M centralizing End_H(M), hence is H.

Construct the extension

    0 → A⊗L → U → B⊗L → 0

with the three extension basis coefficients I,D,G. Explicitly the top and bottom of U are L⁵⊕L and L⁴⊕L. The diagonal blocks are the A- and B-arrows tensored with id_L. Only the y arrow has an off-diagonal block from the B-top to the A-bottom, namely the column (I,D,G,0)ᵀ. Since Hom(A,B)=0 every endomorphism preserves the displayed submodule. Since Hom(B,A)=0 it is determined by its endomorphisms on the two factors. These are a pair of arbitrary operators on L intertwining all three extension coefficients. The coefficient I identifies the two operators; D and G then force the given H action. Therefore End_K(U)=H with the indicated module structures. In particular its five primitive summands are pairwise nonisomorphic indecomposables. Each has dimension vector (6q·dim eⱼM,5q·dim eⱼM) with negative Kronecker quadratic value, so each is regular.

### Reflection and the pencil

Write X=L⁶ and Y=L⁵. An isomorphism Xᵃ→Yᵇ over the underlying field requires a=5k and b=6k. Every arrow respects the subrepresentation A⊗L. The restricted map would have to be an injection (L⁵)⁵ᵏ→(L⁴)⁶ᵏ, which is impossible since 25k>24k. This excludes all block sizes.

Each sink or source reflection preserves a short exact sequence whose factors are the corresponding reflections of A and B tensored with L. These indecomposables are regular and therefore keep their surjective sink map and injective source map under all successive reflections. The vertex spaces of the reflected short exact sequence remain split as H-modules. In an upper triangular map on locally split factors with surjective diagonal maps, the kernel is the direct sum of the two diagonal kernels over H, using a scalar linear section on the first factor to eliminate the mixed term. For injective diagonal maps use a scalar retraction on the second factor to give the dual cokernel statement. The diagonal maps are throughout scalar matrices tensored with id_L. This proves the split assertion by induction in either direction. In particular each reflected vertex is a positive direct sum of copies of M, so all are T-invisible and have infinite injective dimension. For the first source reflection C=coker(X→Y³) this gives C≅L⁹.

### Why each translate still fails

Write F=Ext¹_K(U,U) with its two H-actions. The hereditary Kronecker calculation gives the natural exact bimodule sequence

    0 → H → Y⊗DY → C⊗DX → F → 0.

Fix j and suppose F eⱼ has finite left H-injective dimension. Pick a lowering module N of projective dimension p exceeding id_H(F eⱼ)+2. Apply Ext_H(N,−) after multiplying that sequence by eⱼ on the right. Since T⊗_H Y=0, Extᵖ_H(N,Y)=0. The two long exact sequences at the common image give

    T eⱼ ≅ coker( Extᵖ⁻¹_H(N,Y)⊗D(eⱼY) → Extᵖ⁻¹_H(N,C)⊗D(eⱼX) ).

In particular h=dim Extᵖ⁻¹_H(N,M)>0. With lⱼ=dim eⱼM, the source on the right has dimension 25q²h lⱼ, whereas the target has dimension 54q²h lⱼ. Hence dim T eⱼ≥29q²h lⱼ≥29. Every component of T has dimension at most 18. This proves infinite injective dimension of F eⱼ for each j. The marked simple test fails too since C≅M^(9q) has infinite injective dimension.

The numerical argument uses only the indicated multiplicities as H-modules and the top Ext identities, even when every rectangular pencil is singular. More generally if X=M^a, Y=M^b and C=M^(db−a) with T⊗_H M=0, the same calculation gives dim T eⱼ≥(dab−a²−b²)h·dim eⱼM for any index whose F eⱼ has finite injective dimension and p chosen as above. For positive Kronecker quadratic deficiency this gives an actual obstruction. A further repair must alter these left H-module evaluations or shrink that lower bound, as well as avoiding an invertible pencil.
