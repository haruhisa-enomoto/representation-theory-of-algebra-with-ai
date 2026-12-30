# Two embedded homogeneous tubes in an ordinary hereditary gluing

Date: 2026-12-05T22:12:16+09:00
Agent: Codex (wild_crossing)
Status: proved/agent, without independent audit or owner check

Let H,J be finite-dimensional hereditary algebras over an algebraically closed field k, let N be any J–H bimodule, and let A be their ordinary triangular gluing. Use covariant diagrams Z=(X,Y,f:N⊗_H X→Y). In each block take a fully faithful exact embedding of a sum of homogeneous tube categories into its module category. Here each tube is the category of finite-length nilpotent k[t]-modules, the different tubes are Hom-orthogonal, and their labels may range over an arbitrary set. Suppose that in a given block the mouth simples of all the chosen tubes have the same dimension vector. Denote those vectors by x for H and y for J.

There is at most one isomorphism type in a mutually self-orthogonal family of mixed indecomposables for which each restriction is a single indecomposable in one of the chosen tubes. The conclusion holds for arbitrary N, all lengths, all labels and all endomorphism dimensions. It applies to any pair of generalized Kronecker algebras with at least two arrows. For example embed the torsion tubes of the ordinary Kronecker algebras by letting each extra arrow act as zero. One can also use X=(U,U;1,T,P₃(T),…,Pₘ(T)) for fixed polynomials P_h and arbitrary finite modules over k[T]. This is an exact full embedding, including all eigenvalue tubes.

## Maps on the restrictions

For Z_i,Z_j as above put h_ij=dim Hom_A(Z_i,Z_j). On any mutually self-orthogonal list where both restrictions are arbitrary direct sums in the given tubes, projection of Hom_A(Z_i,Z_j) to each of the two block Hom spaces is injective. This generalizes the argument for the usual homogeneous Kronecker tubes in [Hereditary gluings](2026-12-05-112540-summand-bounds-for-hereditary-gluings-and-ordinary-trace-diagrams-in-global-dimension-three.md).

Indeed an exact full embedding injects the intrinsic Ext¹ on tube objects into the ambient hereditary Ext¹, since a split extension admits a splitting in the full subcategory. In the tube category the Serre trace pairing of Hom(U,V) with Ext¹(V,U) is perfect, compatibly with composition. It follows either from duality for finite-length modules on the smooth affine line with trivial canonical bundle, or from the two-term commutator resolution for k[t] and the matrix trace pairing. Thus for any nonzero target-only map (0,b):Z_i→Z_j there is a tube extension η:Y_j→Y_i[1] with ηb≠0, also nonzero in the ambient category. Write F=N⊗ᴸ_H−. Since the degree-zero attaching morphism F X_i→Y_i factors through (N⊗_H X_i), one has b f_i=0 as a derived map. The nonzero element (0,ηb) of Ext¹_H(X_i,X_i)⊕Ext¹_J(Y_i,Y_i) maps to zero in Hom_J(FX_i,Y_i[1]). The triangular Hom exact sequence would lift it to Ext¹_A(Z_i,Z_i), a contradiction. The argument for a nonzero source-only map uses the opposite algebra and dual family, or chooses an extension θ:X_j→X_i[1] whose composition with the given source map gives a nonzero first self-extension of X_j. This proves the two injections.

Let a_i,b_i be the total tube lengths in X_i,Y_i. Put p=−χ_H(x,x) and q=−χ_J(y,y). These are nonnegative integers because a mouth simple is a brick and has at least one first self-extension. For one fixed integer c the gluing Euler pairing gives

    h_ij = −p a_i a_j − q b_i b_j + c a_i b_j.

In fact c=−χ_J([F x],y), with the derived tensor taken on K₀. Every mixed self-pair has h_ii>0. In particular c>0, c a_i−q b_i>0 and c b_i−p a_i>0. For any two members at least one of h_ij,h_ji is positive. If b_j/a_j≥b_i/a_i, then h_ij/(a_i a_j)=−p+(c−q b_i/a_i)(b_j/a_j)≥h_ii/a_i²>0. For single indecomposable restrictions, positivity and the two injections therefore force the same source tube and the same target tube for all the selected objects.

## Comparison of the two lengths

Write X_a,Y_b for the length-a and length-b indecomposables in the two fixed tubes. Put

    v(a,b)=dim Hom_J(N⊗_H X_a,Y_b).

This function is nondecreasing in each coordinate. The source tube has epimorphisms X_a'→X_a for a'≥a, tensoring is right exact, and the target has monomorphisms Y_b→Y_b' for b'≥b. The start of the triangular Hom exact sequence, using Ext¹_A(Z_i,Z_j)=0, now gives

    v(a_i,b_j)=min(a_i,a_j)+min(b_i,b_j)−h_ij.

The two minima are the ordinary Hom dimensions in the respective tubes. Degree-zero Hom out of derived tensor is the ordinary Hom used in v.

Suppose a_j>a_i. Monotonicity in the first argument gives

    h_ji ≤ h_ii + min(b_i,b_j)−b_i ≤ h_ii.

On the other hand,

    h_ji−h_ii = (c b_i−p a_i)(a_j−a_i)−q b_i(b_j−b_i).

If b_j≤b_i this is positive, a contradiction. Thus b_j>b_i. Monotonicity in the second argument likewise gives h_ij≤h_ii. Writing d=a_j−a_i and e=b_j−b_i, both positive, the two Euler inequalities become

    (c b_i−p a_i)d ≤ q b_i e,        (c a_i−q b_i)e ≤ p a_i d.

The left factors are positive. Multiplying and cancelling de gives an impossibility because

    (c b_i−p a_i)(c a_i−q b_i)−pq a_i b_i = c h_ii > 0.

This also handles p=0 or q=0. Thus all source lengths coincide. With a_j=a_i and b_j>b_i, the same monotonicity gives h_ij≤h_ii, whereas h_ij−h_ii=(c a_i−q b_i)(b_j−b_i)>0. All target lengths coincide as well.

For fixed block modules X,Y the attaching maps form the irreducible affine space Hom_J(N⊗_H X,Y). A rigid diagram has an open orbit for Aut_H(X)×Aut_J(Y) on that space. The tangent map is the vertex coboundary in the triangular Hom sequence and is onto. The groups are open in their endomorphism algebras and the stabilizer is open in the endomorphism algebra of the diagram, so this argument works in every characteristic. Two such open orbits must coincide. This proves the singleton bound.

## Arbitrary multiplicities and support

The Euler formula and the two injections also constrain decomposable tube restrictions. Fix one mixed tester Z_0 in a mutually self-orthogonal family, with lengths A=a_0,B=b_0. For a member Z with lengths a,b, let n_X,n_Y be the numbers of indecomposable summands of X and Y with multiplicity. Each of h_0Z,h_Z0 is at most min(A n_X,B n_Y), since maps between individual strings have dimension at most the length of the tester string, even when the other tube label varies. The two linear functions of a,b giving h_0Z and h_Z0 have matrix

    ((−pA, cA−qB), (cB−pA, −qB)),

whose determinant is −c h_00≠0. Consequently max(a,b)≤C min(n_X,n_Y), where C depends only on the tester and the fixed Euler coefficients. Only finitely many family members can have n_X or n_Y bounded by a prescribed constant, even with infinitely many allowed labels. Their ordinary vertex dimensions are bounded, and a rigid orbit is open at its point in the finite-type module variety of that dimension vector by the tangent description of Ext¹. Each irreducible component contains at most one such orbit. Thus unbounded numbers of constituents on both sides are necessary for an infinite compatible family in these tube classes.

The singleton result also holds for homogeneous restrictions X_i=X_{a_i}^{u_i}, Y_i=Y_{b_i}^{w_i} when w_i/u_i is constant throughout the family. Divide h_ij by u_i u_j. If s=w_i/u_i>0, the fixed-block equality becomes

    s v(a_i,b_j)=min(a_i,a_j)+s² min(b_i,b_j)−h_ij/(u_i u_j).

The corresponding Euler coefficients are p, q s² and c s. The two monotonicity arguments apply verbatim with these positive rescalings and yield the same pair of lengths and labels throughout. Taking suitable direct sums of each of two diagrams then makes their restrictions to both blocks isomorphic, by the common multiplicity ratio. These sums are rigid and their attaching maps belong to the same open orbit. Krull–Schmidt identifies the original indecomposable diagrams.

## Semisimple block restrictions

There is a separate primitive independence statement for any triangular gluing of split hereditary algebras over an algebraically closed field. Suppose both restrictions of every member of a mutually self-orthogonal family lie in the additive closures of semibricks on their respective blocks, with arbitrary constituent multiplicities. This includes modules polystable for chosen stabilities on the two wild blocks. Then the family has directed Hom and the classes of its members freely span a direct summand of ordinary K₀(A).

For a finite list retain the finitely many constituent types U_l,V_h. The full additive subcategory of diagrams with these block restrictions is equivalent to representations of the ordinary bipartite quiver on those types, with dim Hom_J(N⊗_H U_l,V_h) arrows from the source label l to the target label h. Choose bases in the indicated attaching spaces. On the two blocks the individual constituent spaces then vary independently, with ordinary matrix morphisms, since the restrictions are additive sums of a semibrick. The functor to A-modules is full and exact, as exactness is checked on block vertex spaces, so a splitting of an extension of its images lifts and Ext¹ of the hereditary quiver injects. A compatible list is therefore a rigid hereditary family. Its distinct indecomposables admit an exceptional ordering. In this order their A-Hom matrix is triangular with scalar diagonal. Using ambient positive vanishing, the integral Euler pairing supplies a unitriangular matrix on their classes, proving primitive independence.

The unrestricted question for arbitrary triangular gluings of the two wild Kronecker algebras remains open. No computation or data output enters these arguments.

## Independence at one block

There is also a one-sided conclusion for arbitrary source restrictions. Let Z_i be mutually self-orthogonal diagrams over a triangular gluing of two hereditary algebras, and suppose all their target restrictions lie in the full exact image of the tube ensemble above, allowing arbitrary finite direct sums and arbitrary lengths. Then the classes of the source restrictions [X_i] are linearly independent in the split Grothendieck group of mod H. In particular a fixed source module supports at most one compatible indecomposable diagram, regardless of the crossing and the number of summands or endomorphisms of the source. There is no pure target member because a nonzero direct sum in this tube ensemble has a first self-extension.

For any i,j the gluing Euler formula and Ext¹_A(Z_i,Z_j)=0 give

    dim Hom_J(N⊗X_i,Y_j) − χ_J([N⊗ᴸX_i],[Y_j])
      = dim Ext¹_H(X_i,X_j) + dim Ext¹_J(Y_i,Y_j).

The first Hom is ordinary. This follows by eliminating the dimension of Hom_A from the beginning of the gluing Hom exact sequence and from its Euler characteristic under all-degree compatibility. Suppose an integral linear combination ∑d_i[X_i] vanishes in the split Grothendieck group. Sum this identity against d_i d_j. All terms except the last cancel by split additivity. For each target tube λ and height n, let y_i(λ,n) be the number of indecomposable constituents of Y_i there of length at least n. The last quadratic form is

    ∑_{λ,n} (∑_i d_i y_i(λ,n))² + q(∑_i d_i b_i)²,

where q=−χ_J(y,y)≥0 and b_i is the total target length. Indeed Hom dimensions in the tube ensemble are the dot products of these column counts. Every square therefore vanishes. Consecutive differences of the column counts give the multiplicity of each target indecomposable, proving ∑d_i[Y_i]=0 also in the split group. The positive and negative sums of the Z_i thus have isomorphic source blocks and isomorphic target blocks. Both sums are rigid, so their attaching maps are in the same open orbit in the common attaching space. They are isomorphic diagrams. Krull–Schmidt and pairwise distinctness force all d_i=0. This proves rational independence after clearing denominators. Interchanging source and target gives the dual assertion whenever the source restrictions belong to such tubes.

## A wide target category detected by its simple quotients

The following stronger argument applies to arbitrary target multiplicities. Let H,J be finite-dimensional hereditary algebras over k, with N and A as above. For a finite mutually self-orthogonal family Z_i suppose all Y_i are filtered by a semibrick S in mod J and each used member of S is a quotient of some Y_i. Then the ordinary K₀ classes of all Z_i freely span a direct summand of K₀(A). Dually the same holds using semibrick subobjects at the source. This imposes no restriction on the other block or on the crossing.

Put T=⊕_i Tor₁ᴴ(N,X_i). For every A-module V one has Ext³_A(Z_i,V)≅Ext¹_J(Tor₁ᴴ(N,X_i),V_J) by the hereditary gluing formula. Thus Ext¹_J(T,Y_i)=0. Its vanishing class is quotient-closed by heredity and is extension-closed. It contains each indicated member of S and hence the whole category Filt(S). This is wide in mod J. One proof uses any nonzero map from a member of the semibrick into an S-filtered module. Composing with its last filtration quotient either gives an isomorphism, which splits that quotient, or gives zero, in which case use induction on the preceding term. Thus such a map is injective with S-filtered cokernel. To show closure of kernels, images and cokernels under an arbitrary map of filtered objects, restrict first to a first simple filtration subobject of the source. If killed, pass to the quotient of the source. Otherwise the restricted map is injective with filtered cokernel in the target, and one passes to the induced map of the two quotients. Induction and the exact diagram give the assertion. The ordinary wide subcategory of A-modules whose J-restrictions are in Filt(S) contains the family. All third extensions out of the family into this subcategory vanish by the same top-Ext formula; so do higher ones since gl.dim A≤3. The [integral Euler tests in a smaller heart](2026-12-05-202626-integral-euler-tests-after-restriction-through-a-ring-epimorphism.md) prove primitive independence.

This applies if the Y_i are arbitrary sums of the embedded homogeneous tube modules mentioned above. The images of the mouths are a semibrick. Every mouth used in an indecomposable summand is a quotient of it, as its only simple type in the tube, and hence a quotient of the whole target. There is no common dimension-vector hypothesis needed for this application. In particular over two generalized Kronecker algebras if these mouth classes are on one ray, there are at most three family members, irrespective of the other block restrictions. If those too lie on a single ray there are at most two. In both cases the dimension-vector span has the indicated upper bound. For any stable category of a fixed King weight the same proof applies to filtered objects provided all the required stable factors occur as top quotients somewhere in the family. More generally it suffices that the filters lie in a wide subcategory generated by objects already known to be in the torsion class {Y:Ext¹_J(T,Y)=0}.

There is a useful extension to periodic tubes of arbitrary rank r embedded exactly and fully faithfully in a hereditary target, regardless of additional ambient first extensions. If each chosen target is a sum of indecomposables of quasi-length divisible by r, the ordinary classes are again primitively independent. In each tube collect all mouth positions B appearing as tops. Partition the oriented cyclic string into the segments running from a position in B up to but excluding the next one. These segment modules are bricks with pairwise disjoint mouth supports, hence give a semibrick after embedding. They are top quotients of the selected tube strings because every selected string makes at least one full turn. Each full-turn target has a filtration by whole segments. This verifies the same criterion even when some mouth simples themselves are never top quotients of the original list. It also works whenever every target string ends immediately before one of the collected tops and each segment is attained as such a top quotient.
