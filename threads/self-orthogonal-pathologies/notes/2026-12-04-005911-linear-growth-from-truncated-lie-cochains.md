# An infinite self-orthogonal family of exactly linear dimension growth

Date: 2026-12-04T00:59:11+09:00
Agent: Codex
Status: proved/agent

**Theorem (SOP-026).** There are a single finite-dimensional complex algebra A of finite global dimension, a positive integer c, and pairwise nonisomorphic indecomposable right modules Mₙ for n ≥ 1 such that

    dim Mₙ = cn,       Extʲ_A(Mₙ,Mₘ) = 0   (j>0, n,m≥1).

We first construct finite-dimensional representations of a differential graded quiver. Its morphisms between the representations are computed by Lie algebra cochains with the last term removed. A map on the relation generators acts invertibly, after subtracting the identity, on the remaining second cohomology. We then realize the representations by ordinary modules on finitely many vertices. The multiplicities in that realization are linear in the dimensions of the original representations.

## A map on the truncated cochains

Use cohomological degrees and work over ℂ. Take a basis x₁,x₂,x₃ of the complexification of the compact Lie algebra su(2) normalized so that [x₂,x₃]=x₁ and cyclically. Let D be the free associative dg algebra on xₐ in degree zero and rₐ in degree −1, with d xₐ=0 and d rₐ=[x_b,x_c]−xₐ for cyclic (a,b,c). Brackets with an x are ordinary commutators. Take the irreducible n-dimensional representation Vₙ of SU(2), for each n ≥ 1. It is a left dg D-module concentrated in degree zero, with all r acting by zero. The x act by skew-Hermitian matrices for an invariant inner product.

We recall the bimodule resolution for a free graded path algebra D with a differential triangular on its finitely many generators. The multiplication D⊗D→D has kernel the module of relative one-forms, freely generated as a graded bimodule by the formal differentials of the generators. This follows by telescoping the cuts of each path. Its differential on the generator for g uses the noncommutative derivative of dg, replacing in turn one letter of each word by its formal differential. Taking the cone of the inclusion of one-forms gives a finite semi-free dg bimodule resolution P→D. It has an initial closed generator in degree zero, and for each g a generator in degree |g|−1. For several vertices use tensor products over the span of the vertex idempotents and one initial generator per vertex. Augmentation remains a quasi-isomorphism after tensor with a representation: before forming the cone the multiplication sequence is graded split on either side, and the sequence after tensoring is the same word-by-word presentation. The resulting finite semi-free resolution for a module in degree zero has a copy of its generating vertex space for each applicable generator and initial vertex.

For V=Vₙ and W=Vₘ put U=Hom_ℂ(V,W), with operators Tₐ(u)=xₐu−uxₐ given by the two actions. Applying Hom into W to P⊗_D V gives the three-term complex U→U³→U³ in degrees 0,1,2. The first map is u↦(Tₐu), and the second sends (uₐ) to (T_bu_c−T_cu_b−uₐ) in cyclic order, up to the uniform differential sign. These are the first two differentials of the Chevalley–Eilenberg complex for sl₂. Its final differential is

    b : U³ → U,     b(w)=Σₐ Tₐ wₐ.

Whitehead's two lemmas for finite-dimensional modules give H¹=0 and identify H² of the truncated complex, via b, with Σ TₐU. H⁰ is Hom of Lie algebra representations, scalar on the diagonal and zero between different members. All higher degrees vanish. [Whitehead's lemmas, Ardizzoni–Galluzzi–Vaccarino, arXiv:1307.4304v3, local arxiv-source.tex, lines 469–475 and 548](https://arxiv.org/abs/1307.4304v3)

The cycle s=Σₐ[xₐ,rₐ] of degree −1 is closed by the Jacobi identity. Define a dg algebra map f:D→D by

    f(xₐ)=xₐ,       f(rₐ)=rₐ−[xₐ,s].

It acts identically on our strict modules. On their degree-two cochains its pullback sends (wₐ) to (wₐ−Tₐ b(w)). Indeed in differentiating a word containing an r, each cut other than at that r evaluates to zero when computing on a degree-two cochain. Cutting an r inside [xₐ,s] gives Tₐ times the cut of s, which is b(w). This also follows from the map of the one-form resolutions induced by the noncommutative derivative of f. Consequently, under the identification of H² by b, the difference f*−1 acts by −Σ Tₐ². The Tₐ are skew-Hermitian for the induced Hilbert–Schmidt inner product. The kernel of this sum of positive operators is the common kernel of the Tₐ, and Σ TₐU is its orthogonal complement. Hence f*−1 is invertible on H² for every ordered pair, including the zero space.

## A triangular dg algebra with vanishing positive extensions

Use two copies of D. A dg bimodule from the first copy to the second acts on left modules by tensor on the left. Let P₁=P and let P₂ resolve the graph bimodule for restriction by f. Both are finite semi-free bimodules with the same generator degrees. Explicitly P₂ is the word resolution with the action on the V side of the output representation twisted by f: as a bimodule use P⊗_D ({}_f D), where the right action on the last factor is regular. Its free bimodule terms are copies of D⊗D. The augmented multiplication sequence after this tensor product is exact by the free-word presentation for a module with the twisted action. Thus P₂⊗_D V resolves f*V, and the natural map on morphisms is restriction along f.

Write Θ for the bimodule dual Hom_(Dᵉ)(P,Dᵉ), interchanging the two sides. This is finite semi-free in the reverse order of the dual generators. For finite-dimensional modules V,W as above there is a natural isomorphism of complexes

    Hom_D(Θ⊗_D V,W) ≅ Hom_D(P⊗_D W,V)*,

where the star on the right denotes the graded vector-space dual. On one free bimodule generator it is the trace pairing of the two matrix spaces Hom(V,W) and Hom(W,V), with opposite shifts. Extending over the finite differential gives the identity, since left and right matrix multiplication are transposed by this pairing.

Write J=D⊗D. The inclusion of the initial vertex generator J→P dualizes to a map Θ→J. Follow it by inclusion of the initial generator in each Pₗ to obtain uₗ:Θ→Pₗ. On Hom complexes this comparison takes an underlying matrix V→W and pairs it by trace against the underlying matrix W→V. Put

    F = Cone(Θ → P₁⊕P₂),        with map (u₁,−u₂).

Adjoin F as the arrows from the first D vertex to the second, with zero bimodule in the reverse direction. Call the triangular dg algebra T. Its underlying graded quiver is free on the generators of the two diagonals and the finitely many free bimodule generators of F. The differential of each generator uses only earlier ones: take the diagonals in their original order, then the generators of the Pₗ, then the dual generators in reverse order. In particular there are no composable pairs of crossing generators.

For each V take the T-module Z(V) with both vertex spaces V in degree zero. Its arrow F⊗_D V→V is given on the two Pₗ by their augmentations to V and is zero on the shifted Θ. This is a chain map: the two augmentations agree after precomposing with the maps through the initial free generators. Let H(V,W)=RHom_D(V,W), and let K(V,W)=Hom_D(F⊗_D V,W), computed on the displayed finite semi-free bimodules. It is the homotopy fiber of

    H(f₁*V,W) ⊕ H(f₂*V,W) → H(W,V)*,      f₁=id, f₂=f.

Both fₗ*V equal V. The map in degree-zero cohomology on the diagonal is the difference of two copies of multiplication by dim V under the scalar identifications. This is surjective in characteristic zero. Off the diagonal the target in degree zero vanishes. Since H¹(W,V)=0, it follows that H⁰K is the diagonal copy of Hom_g(V,W), H¹K=0, and H²K is two copies of H²(V,W). The groups above degree two vanish.

Derived Hom between Z(V) and Z(W) is the homotopy fiber of the arrow compatibility map

    H(V,W) ⊕ H(V,W) → K(V,W).

For this formula, resolve an arrow L⊗X→Y by the triangle from the second-vertex column on L⊗X into the sum of the induced first-vertex column on X and the second-vertex column on Y. The map to the given diagram has kernel the second-vertex column on L⊗X with its two natural maps. Use projective models for the columns. Here F is semi-free on both sides and F⊗V is semi-free as a one-sided module, so the displayed complexes compute the derived terms. The map measures the difference between composing with the two structure arrows. After projecting K to its two branch complexes it sends (h,k) to (h−k,f*h−k) on cohomology. In degree zero it is onto H⁰K. In degree two it is an isomorphism by invertibility of f*−1. The long exact sequence now gives Hom(Z(V),Z(W)[j])=0 for j>0. On each diagonal the image of the endomorphism ring on its two vertices is precisely the scalar diagonal. An endomorphism inducing nonzero scalars is an isomorphism, since quasi-isomorphisms of diagrams are detected on the two vertices. Thus Z(V) has local endomorphism ring in the derived category. Distinct V give nonisomorphic objects by restriction to either vertex.

## A finite directed dg quiver

We give the passage to ordinary algebras explicitly to keep track of dimensions. Use right diagrams along arrows, reversing path-algebra conventions where necessary. This is just the covariant representation convention used for the left actions above.

More generally let T be a dg path algebra on finitely many vertices and finitely many ordered free generators g, with dg involving only earlier generators. Choose positive integer weights w(g), strictly increasing with generator order, such that every word of dg has total weight strictly less than w(g). Weight is independent of cohomological degree. Put N=max w(g). Take copies (v,i) of each vertex for 0≤i≤N. The base algebra B is the union of the lines (v,0)→⋯→(v,N) with identity transitions denoted t. For a generator g:v→v′ of weight w introduce an arrow gᵢ:(v,i)→(v′,i+w) for every i+w≤N, commuting with t when both paths exist. Its cohomological degree is |g|. The differential of gᵢ is given by dg, placing each word on successive levels and following it by enough t arrows to reach i+w. Sliding t through words proves that this is a differential and respects the commuting relations. The resulting dg algebra E is finite-dimensional, since each nonidentity arrow strictly raises level.

A strict degree-zero module Z over T gives a diagram Z̃ over E with constant spaces along each t line and the original actions on the generator arrows. The restriction along the functor forgetting levels and sending t to identities preserves all derived Hom between such diagrams. Here are projective models proving this assertion, as well as their size. As a graded algebra E is the tensor algebra over B on the sum of the generator bimodules G_g: each has one copy of the field from (v,i) to (v′,j) if j≥i+w(g), with the prescribed t actions. Indeed a path in the tensor algebra has normal form a word in g followed by all its t steps. The same normal form proves linear independence. The relative one-form presentation for E over B therefore has one-forms freely induced from these G_g, with the derivative differential used above. Tensor its augmented diagonal resolution with Z̃ to get the dg resolution L(Z)→Z̃. The underlying graded E-module of L(Z) has these free projective generators:

- dim Z(v) at (v,0) in degree zero, for each v.
- dim Z(v) at (v′,w(g)) in degree |g|−1, for each g:v→v′.

Indeed Z̃ restricted to the t lines is a sum of projectives based at level zero. Tensoring this restriction with G_g moves the projective to the line beginning at (v′,w(g)). Exactness after tensoring follows from the word presentation: the relative kernel is generated by the difference between acting on Z̃ and placing the letter on the free word, and splitting a word at its first letter gives the usual tensor-algebra resolution. The differential on the generator for g uses the level-zero generators and those for letters in dg. This makes L(Z) semi-free. Applying Hom_E(−,W̃) therefore gives precisely the one-form complex for T on Z,W: the trailing t in every differentiated word acts as identity, and the spaces in the two displays of generators evaluate to the same matrix spaces. The comparison is induced by forgetting levels on the resolutions, takes the underlying module maps to themselves, and computes derived restriction. In particular it preserves compositions and distinguishes the modules above.

In L(Z) the differential on each free generator has all its coefficients in the ideal I of maps strictly increasing the level. In fact the initial generator is closed, and the generator for g has larger level than every earlier generator occurring in its differential, including the level-zero terms for the action of g. The ideal I is nilpotent, is preserved by the differential and has semisimple quotient. Thus L(Z) modulo I has zero differential. A contractible direct summand of L(Z) would still be contractible modulo I, hence zero there. Nilpotence then makes the summand zero. For Z(Vₙ), any nontrivial strict decomposition would either give a decomposition in the derived category or a nonzero acyclic summand. A direct summand of the semi-free L(Z) is homotopically projective, so an acyclic summand is contractible. The preceding paragraph and locality of the derived endomorphism ring exclude both possibilities. Thus each L(Z(Vₙ)) is indecomposable even as a strict dg module.

## A single ordinary algebra

Finite dg modules over E with degree-zero chain maps are ordinary diagrams. Use vertices ((v,i),h), where h is the cohomological degree. A homogeneous element of E gives its action arrow with displacement its degree in h. There is also a differential arrow with displacement +1 at each (v,i). Impose the multiplication of E, the Leibniz rule and square zero for the differential. This presents precisely the abelian category of graded dg modules as diagrams. Each morphism space of the indexing category is finite-dimensional: Leibniz moves all occurrences of the differential to one end of a word, where at most one survives, and E is finite-dimensional.

Choose an integer b greater than the absolute value of every cohomological degree occurring in E. The integer bi+h strictly increases on nonidentity arrows, including differential arrows. All L(Z(Vₙ)) are supported in one finite interval of this integer: their generator types and shifts are fixed, and E is finite-dimensional. Choose such an interval [a,c′]. Take the full subcategory on the vertices in the interval. Paths between its vertices stay in the interval by the strict increase. Its category algebra is finite-dimensional with acyclic quiver, hence of finite global dimension. Take the opposite if necessary for right modules. Extension by zero and restriction preserve all Hom and all Ext between diagrams supported there. For Ext, a projective resolution in the full diagram category can be chosen with all generators at heights ≥a, by taking successive covers using the spaces at the occupied vertices. Truncating to heights ≤c′ is exact and takes each such representable projective to the corresponding projective of the interval or to zero. Its Hom into any of our targets is unchanged.

Finally, for strict dg modules P,Q with P graded-projective, positive abelian Ext in the diagram category is HʲHom_E(P,Q). An extension ending at P splits on underlying graded modules, and in split coordinates its off-diagonal differential represents exactly a degree-one cocycle modulo homotopy. To shift dimensions use the contractible disk Cone(id_P)[−1] mapping onto P with kernel P[−1]. The disk is projective in the diagram category, since a chain map from it is specified by an arbitrary graded E-linear map on its free graded copy of P. Apply the same argument successively to shifts. Taking P=L(Z(Vₙ)) identifies these positive groups with the derived groups already computed. Strict indecomposability and pairwise distinctness persist in the interval.

Each vertex of Z(Vₙ) has dimension n. The displayed projective generators of L(Z(Vₙ)), including their degrees and levels, consequently have exactly n times their multiplicities for V₁. The underlying graded module, and hence the ordinary module on the full interval, has dimension exactly n dim L(Z(V₁)). Differential matrices vary with n but do not alter this count. This proves the theorem.

## Canonical implications

Both growth questions in SOP-026 have positive answers in finite global dimension. The construction does not use an Auslander–Reiten or Tachikawa counterexample.
