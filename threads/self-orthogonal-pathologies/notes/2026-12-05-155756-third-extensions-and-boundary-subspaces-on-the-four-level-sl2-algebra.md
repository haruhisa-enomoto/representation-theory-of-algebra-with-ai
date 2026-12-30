# Third extensions and boundary subspaces on the four-level sl₂ algebra

Date: 2026-12-05T15:57:56+09:00
Agent: Codex (geom_three, with the surjective-defect deformation by the lead)
Status: proved/agent, without independent audit or owner check

Work over ℂ. The [four-level algebra](../../enomoto-questions/notes/2026-10-08-230244-four-vertex-sl2-ext-family.md) has dimension 56 and global dimension three. Its arrows between consecutive levels are a central letter t and the three generators of sl₂, with the homogenized bracket relations. Write N(V) for the module taking a finite-dimensional Lie representation V at each level, with t acting as identity. For these modules the [Serre identity](../../enomoto-questions/notes/2026-10-12-181622-telescope-universal-localization-and-spherical-twists.md#5-theorem-d-infinitely-many-commuting-spherical-twists-on-dbmod-b) reads νN(V)=N(V)[3].

## Modules with invertible middle t

If t:W₁→W₂ is invertible, identify the middle spaces with W and write their three other arrows as X_a for a∈g=sl₂. The centrality relations determine the first and last arrows from t₀ and t₂: the maps are X_a t₀ and t₂ X_a. A kernel at t₀ is a common outgoing kernel, splitting off copies of the first-vertex simple; a cokernel at t₂ splits off copies of the last-vertex simple. Apart from these two boundary simples, we can therefore take

    U ⊆ W,              W ↠ W/D,

at the boundaries, with first t the inclusion and last t the quotient. The Lie defects [X_a,X_b]−X_[a,b] must annihilate U and have image in D. These are exactly the remaining relations. Maps between such modules are precisely the three-operator intertwiners preserving both subspaces U,D. This normal form includes arbitrary images and kernels at the two boundaries, and arbitrary field-linear subspaces.

Write w=dim W, α=codim U and β=dim D. The ordinary dimension vector is (w−α,w,w,w−β). The inverse of the upper triangular Cartan matrix has diagonals 1,−4,6,−4. Consequently

    χ_B(M,M) = α²+β²−4αβ.

A self-orthogonal nonzero module requires positive right side. If a Lie defect is nonzero, both α and β are positive and their quotient must lie outside [2−√3,2+√3].

## Honest middle Lie actions

Every mutually self-orthogonal family with honest Lie actions on the middle has at most four distinct indecomposable summands, even when the middle representations vary with arbitrary multiplicities and the boundary subspaces are arbitrary. For a finite subfamily decompose the semisimple W's as ⊕ₗ Vₗ⊗Tₗ. Form the hereditary bipartite quiver with sink vertices l, two sources labelled U,D and dim Vₗ arrows from each source to l. A choice of bases of Vₗ turns the two inclusions into its quiver maps. The quiver representation determines exactly the intertwiners preserving the flags, including their compositions. A quiver internal extension of configurations in which both maps to the total middle are injective still has injective total maps; this follows from the exact sequences of vector spaces and injectivity on both ends. Reconstructing the B-modules from these flag extensions is exact. Any B-splitting is a quiver-splitting by the Hom identification. Thus the map from the hereditary first-extension group to Ext¹_B is injective.

B-self-orthogonality therefore makes the quiver representatives a hereditary partial tilting family. Its pairwise nonisomorphic indecomposables admit an exceptional ordering: this is the exceptional ordering of a rigid family in a hereditary category. [Chao Sun, arXiv:1708.05274v3, citing Aihara–Iyama, Proposition 3.11](https://arxiv.org/abs/1708.05274v3). Their Hom spaces are exactly the B-Hom spaces. Hence their B-Euler matrix is triangular with nonzero diagonal. The ordinary classes are independent since B has finite global dimension. Boundary simples can also be included: the first simple has no maps to any normalized object and the last simple receives no maps from one. Putting the last simple first and the first simple last in the appropriate ordering (or reversing the full convention) preserves triangularity. This gives the claim for all direct summands and all finite subsets, and excludes an infinite family of this type.

## Arbitrary three-operator extensions across two Lie constituents

Write L(Y)=(Y,Y,Y,0) and R(X)=(0,X,X,X), retaining the standard arrows from honest Lie actions on Y,X. Consider arbitrary iterated labels given by short exact sequences

    0 → L(Y_i) → N_i → R(X_i) → 0.

After identifying the middle t, the middle of N_i is a three-operator extension of X_i by Y_i with arbitrary off-diagonal blocks, and its U_i,D_i are both Y_i. Indeed the first and last vertex maps force these descriptions and all off-diagonal matrices satisfy the B-relations. These middle representations need not obey the Lie brackets.

**Top-extension formula.**

    Ext³_B(N_i,N_j) = D Hom_g(X_j,Y_i).

R(X_i) is supported from vertex 1 onward, so its projective dimension is at most two by the three directed levels. Also L(Y_i) is the quotient of N(Y_i) by a sum of copies of the projective last simple. The two long exact sequences identify the left side with Ext³_B(N(Y_i),N_j). In the explicit four-term Chevalley–Eilenberg resolution of N(Y_i), the last differential after applying Hom has source the middle three copies of Hom(Y_i,W_j) and target Hom(Y_i,X_j). Its values factor through the surjection Hom(Y_i,W_j)→Hom(Y_i,X_j) and are exactly the top differential of the ordinary g-cochains of Hom(Y_i,X_j). Its cokernel is D Hom_g(X_j,Y_i), by three-dimensional unimodular duality (or complete reducibility and trace).

Thus full positive vanishing forces the irreducible supports of every X_j and every Y_i to be disjoint. In this case these extensions are described fully faithfully by an ordinary bipartite quiver. Use separate vertices for the irreducibles in the two aggregate supports. Between a top-type V_l and bottom-type V_m take a basis of the cokernel of

    Hom(V_l,V_m) → Hom(V_l,V_m)³,
    b ↦ (ρ_m(a)b−bρ_l(a))_a,

which is Ext¹ over the free three-loop algebra. Choose one fixed complement for each pair, and use it to write the off-diagonal matrices of the three-operator extension. Every extension class has such a representative. A block-upper-triangular morphism must have diagonal g-maps; on comparing its off-diagonal matrices, projection to the chosen complements is precisely the hereditary quiver intertwining condition for the multiplicity spaces. Since the complements are fixed individually for each pair of irreducibles, diagonal multiplicity maps respect them. Once those conditions hold the remaining off-diagonal block is a g-map X_i→Y_j and is zero by the disjoint supports. This proves the Hom identification; a change of splitting used to put an extension in normal form gives an isomorphic module. Sending general quiver representations to these fixed representatives is exact since all four vertex spaces are direct sums or tensor products of the multiplicity spaces and all arrow actions are functorial. Any B-splitting is a quiver splitting. The same hereditary ordering argument gives the four-summand bound. Decomposing such an N_i keeps the same form: its U=D is preserved by idempotents, and subrepresentation plus quotient remain g-semisimple.

A variant of the formula applies when only the domain has invariant source U. For any normalized target N define X_N=W/⟨D⟩, where ⟨D⟩ is the three-operator submodule generated by D. This quotient is an honest Lie module since D contains every defect image. If U_i is invariant in W_i, it is an honest Lie module. There is a map N(U_i)→N_i that is the identity at the source and the inclusion in the middle. Its kernel is supported at the projective last vertex; its cokernel is supported on the last three vertices and has pd≤2. The resulting isomorphisms and spherical duality give

    Ext³_B(N_i,N_j)=Ext³_B(N(U_i),N_j)=D Hom_B(N_j,N(U_i))=D Hom_g(X_{N_j},U_i).

This controls arbitrary target kernels in the top degree.

## Projection through a fixed exceptional object

For any exceptional perfect E let A_i=RHom(E,N_i) for the original pairwise orthogonal spherical modules N_i. Their left projections L_E N_i are the cones of A_i⊗E→N_i. If i≠j then

    RHom(L_E N_i,L_E N_j) = D A_i ⊗ A_j [−2].

Indeed L_E N_j is right perpendicular to E, and applying RHom(N_i,−) to its projection triangle gives this identity by spherical Serre duality. Whenever both evaluations are nonzero, they produce a cross degree in each direction whose sum is four. Individual shifts do not change that sum, so mutual positive vanishing is impossible. If an evaluation vanishes its projection retains the original nonzero self-extension. Right projection has the dual obstruction.

## Exact third extensions for all invertible middle t

For each normalized object N_i let Y_i be the largest three-operator invariant subspace of U_i, and let X_i be W_i modulo the three-operator submodule generated by D_i. These are honest Lie modules, since the Lie defects vanish on U_i and have image in D_i. There is a natural isomorphism

    D Ext³_B(N_i,N_j) ≅ Hom_g(X_j,Y_i).

Here is the top-cochain calculation. Put A=kt⊕g for the four-dimensional homogeneous generator space of the coordinate algebra R, and Ω=R! for its quadratic dual. PBW implies Koszulness: filter by the number of g-letters, obtaining the polynomial algebra on t and g, and use the bar spectral sequence. The polynomial Tor lies on homological degree equal to internal degree, and a differential preserves internal degree and changes homological degree, so R has its Tor on the same diagonal. The graded Koszul bimodule resolution then consists of R⊗(Ω_d)*⊗R. Slicing by total degree between any two chosen levels gives the Koszul bimodule resolution for B: the two outer R-degrees mark the gaps to the start and end of the interior d consecutive steps. Consequently degree d of the Hom complex is the direct sum of Hom((N_i)_a,(N_j)_{a+d})⊗Ω_d, with differential given by left target and signed right source arrows multiplying the Ω factor.

Let z=t* and write g* as exterior generators. In Ω one has z²=0 and zη−(−1)^|η|ηz=d_CE η. This follows by pairing against the relations t⊗x−x⊗t and x⊗y−y⊗x−(t⊗[x,y]+[x,y]⊗t)/2; replacing the original bracket term by this symmetrization uses centrality. These formulas and the exterior relations give the basis Ω_d=Λᵈg*⊕(Λᵈ⁻¹g*)z, as also follows from the polynomial Tor dimensions. Fix a volume form ω and basis θ_a of Λ²g* with x_b* ∧θ_a=δ_ab ω. Since g is unimodular, d_CE θ_a=0.

A member of the dual top cochain space has four linear maps F,G_a:W_j/D_j→U_i, its coefficients dual to ω and θ_a z. Vanishing on the two independent degree-two slots containing θ_a imposes

    ι_i G_a = −X_{i,a}ι_i F,        G_a π_j = −Fπ_j X_{j,a},

where ι_i:U_i↪W_i and π_j:W_j↠W_j/D_j. The left and right multiplications give the same exterior signs since θ_a is even and dθ_a=0; an overall sign on a whole source slot does not affect the kernel. These equations determine all G_a from F and imply that ι_i Fπ_j is an operator intertwiner W_j→W_i killing D_j with image in U_i. It therefore factors uniquely from X_j to Y_i. This embeds the dual top Ext into the stated Lie Hom space.

For surjectivity, first take honest full modules N(Y_i),N(X_j). The same injection gives an isomorphism by the known Chevalley–Eilenberg dimension or spherical duality. Now use the natural maps N(Y_i)→N_i and N_j→N(X_j); these are the inclusion and projection on the middle and have the required first or last components by the definitions of Y_i and X_j. Dualizing the induced map on top cochains sends the volume component of a full-module cycle to its composition with the inclusion in U_i and the quotient from W_j/D_j. Consequently every Lie map X_j→Y_i is attained, and no further equations on the other degree-two slots can cut down the claimed space. This proves the formula.

## Equivariance when the last kernel is a line

First, an Ext¹-rigid module admits an infinitesimal sl₂ action rotating its three operators. More precisely the pairs (a,T) in g⊕gl(W) satisfying TU⊆U, TD⊆D and [T,X_b]=X_[a,b] form a Lie algebra surjecting onto g. For every a the derivative of the Lie automorphism action on the defining arrows gives a first-order self-extension, which splits by rigidity. Its splitting gives precisely such compatible vertex changes, with the middle t forcing the same T at both middle vertices. In characteristic zero Levi decomposition splits the surjection: the solvable radical has zero image, and a simple summand of a Levi factor maps isomorphically to sl₂. Thus U and D are invariant for a lifting action and X is equivariant for it. The lifting action on the line D=kv is trivial.

Use a cyclic sl₂ basis [x_b,x_c]=x_a and write the three nonzero-as-a-system Lie defects as [X_b,X_c]−X_a=vℓ_a. Equivariance identifies the map a↦ℓ_a with a nonzero map from the irreducible adjoint representation into W*. Thus the three forms are independent. Jacobi gives Σ_a[X_a,vℓ_a]=0. Modulo D in the output this reads Σ(X_a v mod D)⊗ℓ_a=0, so each X_a v∈D. The map a↦X_a v from the adjoint representation to the trivial line D is equivariant, hence zero. Consequently D is the trivial module for the actual X operators, and Q=W/D is an honest semisimple Lie module.

## Surjective defect deforms, and the line case has no non-Lie rigid object

Write D for the last kernel of any positive dimension b and r_a=[X_b,X_c]−X_a for the three bracket defects in a cyclic basis. If the combined map C=(r₁,r₂,r₃):W→D³ is onto, the object has a nonzero self-extension. Indeed the Jacobi identity projected to W/D gives Σ(πX_a|D)r_a=0, since πr_a=0. Surjectivity on the three independent coordinates forces each πX_a|D=0. Thus D is X-invariant and the quotient triple is a genuine Lie representation.

Choose a linear projection P_D:W→D↪W and deform X₁ to X₁+εP_D while fixing X₂,X₃ over ℂ[ε]/ε². The whole quotient representation stays fixed, so the deformed defects still take values in D. Write C_ε=C+εC′ and choose a right inverse s of C. Replace U by the free submodule generated by u−εsC′u for u in any basis of U; these vectors lie in ker C_ε. Keep D fixed. All defining equations for the normalized B-module now hold. The trace of X₁ on the whole middle W changes by εb, so no infinitesimal conjugation splits this extension (the middle t remains the identity). This proves the assertion.

In the line-kernel case, any non-Lie Ext¹-rigid object would have full combined defect rank by equivariance and irreducibility of the adjoint representation, as proved above. This contradicts the deformation. Therefore every Ext¹-rigid normalized module with a line last kernel already has an honest Lie middle. Reversing the levels and using the enveloping-algebra antipode gives the same assertion when the first subspace has codimension one. In particular for (α,β)=(4,1) a mutually self-orthogonal family has at most one isomorphism type, since the mixed Euler test forces common w and one-dimensional Hom both ways, excluded for distinct honest objects by the hereditary ordering. Here the common Euler value for defects (4,1) is 1+3(wⱼ−wᵢ). Its nonnegativity in both orders forces the same middle dimension and hence the value one.

## Arbitrary middle modules with an orthogonal brick decomposition

There is also a four-layer version of the hereditary flag argument without any condition on the middle t or on the operators. Assume a four-layer algebra has arrows between consecutive layers and its ideal is generated by quadratic relations, hence by relations on the first or last two steps separately. Fix any finite set of pairwise Hom-orthogonal scalar bricks T_l on the middle two levels. Consider all four-layer modules whose middle is in add(⊕T_l). For each T_l, the tuples of incoming components from one vector at the first layer satisfying the first two-step relations form a vector space K_l. The corresponding tuples of outgoing linear forms into one vector at the final layer form a vector space H_l. For middle ⊕T_l⊗V_l all boundary choices are independent elements of ⊕ Hom(U,V_l)⊗K_l and ⊕ Hom(V_l,Z)⊗H_l. There are no further equations linking them since the relations are quadratically generated. Intertwiners of the middle are precisely the multiplicity maps. This gives an equivalence with representations of an ordinary three-level acyclic quiver having input U, output Z and one middle vertex per l, with the respective multiplicities dim K_l,dim H_l. Its exact sequences yield componentwise exact sequences of original modules; splittings are preserved in either direction. The earlier hereditary exceptional ordering thus gives ordinary class independence for every self-orthogonal subfamily. The proof immediately allows several vertices per layer and arbitrary arrow multiplicities.

## Boundary description of top cohomology when the middle t is singular

The same dual Koszul proof applies if t₀ is injective on the first module and t₂ is surjective on the second, without requiring anything of either middle t. Define Y_i as the largest subspace L⊂(N_i)₀ for which the first x-arrows take L into t₀L and the resulting operators t₀⁻¹x_{0,a} on L give a genuine Lie action. Sums of such subspaces have the same property. Define X_j dually as the largest quotient of (N_j)₃ on which the last x-arrows descend along t₂ and give a genuine Lie representation. Then D Ext³_B(N_i,N_j)=Hom_g(X_j,Y_i).

Indeed the θ equations above now read t₀G_a=−x_{0,a}F and G_a t₂=−F x_{2,a}. They show that L=im F is preserved by the induced operators ρ_a, with G_a=−ρ_a F. In the cyclic basis above dα_s=−θ_s and (α_s z)α_a=Σ_b ε_asb θ_b z−δ_as ω. Thus the remaining source slot on α_s z says Σ ε_asb x_{0,a}G_b−x_{0,s}F=0. Substituting G gives [ρ₂,ρ₃]=ρ₁ and its cyclic companions. The same intertwining equation implies that the representation on im F comes from a genuine Lie quotient of the last pencil. Therefore F factors through X_j→Y_i. Conversely the maps on the first or last boundary into or out of a genuine Lie module extend across the entire four levels by composing the next or previous t arrows, by centrality. The same composition with full spherical modules and injectivity of the volume coordinate therefore gives every indicated Lie map. No middle-arrow invertibility is used.

## A singular middle t followed by an invertible last t

**Theorem.** Every self-orthogonal family of B-modules with t₁ surjective and t₂ invertible has linearly independent ordinary classes; therefore there are at most three indecomposable types. The sizes of the middle kernels, the first maps, and the Lie constituents are unrestricted. Dually the same holds with first t invertible and middle t injective.

Identify the last two spaces with W and split the first middle space as W⊕K, with t₁ the projection. The last arrow triple ρ is an honest Lie action: centrality makes the preceding triple ρ_a t₁, and the last bracket relations on the surjective image of t₁ give the Lie brackets. Thus the suffix on levels 1,2,3 splits as R(W)⊕S₁⊗K. Here S₁ is supported at the first suffix vertex and R(W) has the same honest W on all three suffix vertices. For source U on the first level the complete boundary attachment consists of f:U→W and four independent maps U→K. In the splitting of W⊕K the W-components of the t and x maps are f and ρ_a f. The bracket relations in the first two steps then hold identically. Write u_i=dim U_i, w_i=dim W_i, k_i=dim K_i and h_ij=dim Hom_g(W_i,W_j).

Fix i,j and take ordinary extensions with the suffix sequence split. Their classes are the cokernel of the linear coboundary map from cross changes of source and suffix splitting to the off-diagonal attachment data. The latter space has dimension u_i(w_j+4k_j). The source change has dimension u_i u_j. The suffix changes have dimension h_ij+k_i k_j+w_i k_j: a map R(W_i)→S₁⊗K_j is an arbitrary map W_i→K_j and there are no maps in the other direction. The kernel is Hom_B(N_i,N_j), and a B-splitting of one of these extensions is exactly a coboundary. By Ext¹ vanishing this gives

    dim Hom_B(N_i,N_j) = u_i u_j+h_ij+k_i k_j+w_i k_j−u_i(w_j+4k_j).

Use now the full vanishing and the four-layer Euler matrix on (u_i,w_i+k_i,w_i,w_i). Substitution leaves

    h_ij = w_j(w_i−u_i+3k_i).

The matrix h is the real Gram matrix of the irreducible multiplicity vectors of W_i. Its displayed rank is at most one, so all nonzero such vectors are proportional. Their proportions are exactly those of w_i by applying the fixed dimension-weight functional. All multiplicities, including the zero cases, are therefore fixed rational multiples of w_i.

To turn this into ordinary linear independence, let G be the sum of S₁ and one copy of R(V_l) for each irreducible occurring in a fixed finite subfamily. The suffix category add G is equivalent to the injectives of a finite-dimensional hereditary E by V↦J(V)=D Hom(V,G), with sides chosen accordingly. Indeed End(G) is a directed star with only the maps R(V_l)→S₁ and scalar diagonals. Write A₀ for the suffix algebra. The original first-vertex attachment is a vector-space functor H(V)=Hom_{A₀}(rad P₀,V). On add G there is an E-module T with H(V)=Hom_E(T,J(V)): on the injective cogenerator this follows by dualizing H(G) and then extending to its summands and sums.

Form the finite-dimensional one-point extension Γ of E with source attachment module T. Lift each N_i to the triple with the same source U_i, target J(R(W_i)⊕S₁⊗K_i), and the same attachment under this identification. This preserves Hom and indecomposability. Any Γ extension between lifted modules has a split suffix (its submodule on E is injective) and therefore translates to a B extension; a B-splitting translates back. The lifts have pairwise zero first extensions. Each has injective dimension at most one, because both vertices in the usual triangular derived Hom presentation have no positive groups into the respective source vector space and the injective target, and neither does the crossing into the injective target. The source block is a field so its tensor introduces no higher Tor. The lifts therefore have independent ordinary classes by dual Bongartz completion; Γ has global dimension at most two since E is hereditary.

The ordinary coordinates of each lift are linear in u_i,w_i,k_i: on the suffix their evaluations are dual Hom into each summand of G, linear in the multiplicities of R(V_l) and S₁, and the Lie multiplicities were just shown proportional to w_i. Any relation on the original classes therefore gives a relation on the lifted classes, proving independence. The ordinary vectors all have equal last two components, so their span has dimension at most three.

## Injective middle t with invertible last t

There is a companion bound when t₁ is injective, t₂ is invertible, and the genuine Lie end action has a surjective joint evaluation, as defined below. In particular this gives the three-summand bound with no extra condition whenever t₁ has cokernel of dimension one.

Identify the last two spaces with W, the preceding space with J⊂W, and write π:W→C=W/J, c=dim C. The last operators are X_a. The middle x maps equal X_a restricted to J, and the bracket defects must vanish on J. A kernel of t₀ is a common outgoing kernel since t₁ is injective, splitting a first simple. Normalize the remaining object by identifying the initial space U with its image in W. It is contained in ker π and ker(πX_a) for every a. All its arrows are now determined; the first-step bracket relations follow from the defects vanishing on J.

Suppose first that X is a genuine Lie action and φ=(π,πX₁,πX₂,πX₃):W→C⁴ is surjective. Put α=w−dim U. For any pair of these modules the classes of extensions with the underlying middle Lie module split are calculated with arbitrary off-diagonal π_ji:W_i→C_j and a flag lift b:U_i→W_j/U_j satisfying φ_j b=−φ_ji|U_i, where φ_ji consists of π_ji and its three compositions with X_{i,a}. Surjectivity leaves u_i(α_j−4c_j) free flag parameters, giving total parameter dimension w_i c_j+u_i(α_j−4c_j). Changes of splitting consist of C_i→C_j and Lie morphisms W_i→W_j, with kernel precisely Hom_B(N_i,N_j); all possible B-splittings have this form. Thus a self-orthogonal family satisfies

    w_i c_j+u_i(α_j−4c_j)
       = c_i c_j + h_ij − χ_B(N_i,N_j),
    h_ij=dim Hom_g(W_i,W_j).

The B-vectors are (u_i,w_i−c_i,w_i,w_i). Evaluating their Euler pairing gives h_ij=(α_i−3c_i)w_j. As before this is a Gram matrix, so all multiplicity vectors of the W_i are proportional to their dimensions.

To account for the suffix data, encode its W_i and π_i by the hereditary star quiver with a vertex per Lie constituent, one target for C_i, and dim V_l arrows from l to the target. Morphisms preserve the kernel-preserving suffix maps, and every extension in the star quiver is given by split multiplicity spaces, split C-spaces and the choice of cross π_ji. It lifts to a B extension since φ_j is surjective and hence b exists. Therefore the star-quiver suffix family is mutually Ext¹-rigid. Its indecomposable summands have linearly independent star-quiver dimension vectors by hereditary partial tilting. Their multiplicities in each suffix are thus fixed rational linear functions of its star-quiver vector, itself linear in w_i,c_i by the preceding Gram formula. Each summand retains surjectivity of π and encodes an actual suffix (ker π,W,W); its morphisms are exactly the star-quiver morphisms. The hereditary exceptional ordering makes the end algebra of the resulting finite suffix generator directed, hence of finite global dimension. The same lift to injectives of the suffix end algebra used in the preceding theorem applies: the attachment is represented on those injectives, extensions there have split suffix, and the lifted self-orthogonal objects have injective dimension at most one. Their independent classes in the triangular lift are linear functions of u_i,w_i,c_i, so the original classes are independent. The last two coordinates agree, giving the bound three. The lift has finite global dimension because its old block does and the newly attached single source is a field.

For c=1, a non-Lie Ext¹-rigid module is impossible. The rotation-equivariance lift as in the earlier proof acts trivially on the line W/J. A nonzero defect triple, which factors through that line, would consist of three independent vectors in W by irreducibility of the adjoint representation. In the Jacobi identity write the defects v_a π; restriction to J gives Σ v_a πX_a|J=0, so independence forces X_aJ⊂J. The quotient triple on the line is then zero by equivariance, although this is not needed. Change X₁ by ε times any projection onto a complement of J killing J. The Lie action on J, the images of U, and all defining constraints remain fixed, while trace X₁ varies. This contradicts rigidity.

For an honest rigid object with c=1, the covector π is fixed by the lifting action and a↦πX_a is equivariant. Its image in W* is zero or a copy of the adjoint, disjoint from the trivial line kπ. Thus φ has rank 1 or 4. In the rank-one case πX_a=0; J is a Lie submodule, and semisimplicity splits W as J plus a trivial summand defining a direct summand (0,0,k,k) with last t=1 and its other three arrows zero. This has first self-extensions over the last four-arrow Kronecker edge (its first Euler value is −2, or directly vary the three arrows). The original module therefore cannot be rigid. The rank-four theorem applies to every remaining case. A possible split first simple cannot itself have middle cokernel dimension one; it is handled by ordering it last if decomposable tests are used.
