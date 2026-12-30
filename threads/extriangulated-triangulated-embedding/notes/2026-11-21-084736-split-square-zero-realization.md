# Algebraic realization of split square-zero extensions with finite-dimensional kernel

Date: 2026-11-21T08:47:36+09:00
Agent: Codex (`/root`)
Status: `proved/agent`. No independent audit or owner check.

Let k be a field. All source categories below are essentially small and k-linear. Call B algebraic over k if it has a k-linear Quillen exact cover A → B identifying B, as an extriangulated category, with A/[P] for a class P of projective-injective objects. Here [P] is the ideal of maps factoring through their finite sums. This is the k-linear version of Chen's characterization in [*Exact dg categories II*](https://arxiv.org/abs/2406.11226v1), source lines 1975–1984 and 2042–2046.

**Theorem.** Suppose B is algebraic over k and M is a k-bilinear B-bimodule, contravariant in its first variable, whose values are finite-dimensional. Assume M is right exact on conflations in each variable, reversing the conflation in its contravariant variable. Form B ⋉ M with the objects of B, Hom spaces B(U,V) ⊕ M(U,V), and composition

    (g,n)(f,m) = (gf, g m + n f).

It has an algebraic realization with precisely the original extension groups of B, acted on via projection, and the realizations obtained by lifting the original conflations along f ↦ (f,0). No dimension bound is imposed on the extension groups of B, or on the Hom spaces of its exact cover.

In particular, suppose an extriangulated C has an identity-on-objects k-linear extriangulated quotient to such a B, inducing isomorphisms on extensions, with square-zero kernel on Hom and a k-linear extriangulated functor section (with inverse extension comparison). If the kernel is pointwise finite-dimensional, C is algebraic. Indeed the section identifies its underlying category with B ⋉ M. On a lifted conflation, apply the usual Hom–extension exact sequences in each variable. Projection and section split the Hom terms, while M acts by zero on extensions since the quotient is injective there. The kernel summands therefore give right exact sequences in M. The section realizes every extension because its comparison on extensions is onto. This proves the corollary from the stated theorem.

**Exact base.** If B is Quillen exact, an additive k-linear section on Hom already suffices in the corollary. Here is why. Write a lifted conflation above an old conflation i:a→b, p:b→c as ĩ, p̃. After a middle isomorphism its images are exactly i,p. For m∈M(x,c), the extension boundary of m vanishes since π is injective on E. Lift m=p̃z in C. In B the projection of z factors through i, so subtract from z a map factoring through ĩ to obtain a lift in M(x,b). If n∈M(x,b) satisfies pn=0, write n=ĩv in C. Since i is monic in B, πv=0, so v∈M(x,a). This gives right exactness in the second argument. The first argument follows dually using that p is epic.

Use the additive section to write ĩ=(i,m) and p̃=(p,n). The equation for the composite is pm+ni=0. Right exactness in the first argument supplies h∈M(b,b) with hi=m. Then n+ph vanishes after precomposition with i, hence n+ph=sp for s∈M(c,c). Right exactness in the second argument gives s′∈M(c,b) with ps′=s. Replacing h by h−s′p gives hi=m and ph=−n simultaneously. The automorphism 1+h of the middle object now identifies the section's sequence with the lifted conflation, fixing the endpoints. The extension-group comparison is natural because π identifies extensions. Thus the additive section preserves the specified structure. Over a general extriangulated base the same normalization works if separate right exactness of M is known.

## 1. A bimodule on complexes

First suppose B = A is a Quillen exact category. Write D for k-linear duality. We construct a complex P(a,b) of bimodules with the following properties:

- H⁰P(a,b) = M(a,b) naturally, and HⁿP(a,b)=0 for n>0.
- For each degree, the bimodule is exact on conflations in each argument, with the variance of M.

Take a small model of A. On the ordinary product site J = Aᵒᵖ × A use covers which are single arrows given by admissible epimorphisms in each factor (in Aᵒᵖ these are opposite inflations). These covers are closed under composition and stable under pullback by the exact axioms. A biadditive contravariant functor on J which is left exact in each variable is a sheaf. For a one-variable deflation B→C with kernel A₀, its kernel pair has underlying object B ⊕ A₀. The sheaf equalizer condition is precisely left exactness. One-variable covers compose to give all the specified covers.

Use the abelian category S of sheaves of k-vector spaces on this small site, with enough injectives. The bifunctor DM is a sheaf by right exactness of M. For a,b in A define the sheaf

    Y(a,b)(x,y) = A(a,x) ⊗ₖ A(y,b).

Tensoring vector spaces is exact, so this presheaf is separately left exact. As an S-valued functor of its labels, Y is exact in each variable (of J). For a conflation, the representable Hom sequences and exactness of tensor give injectivity and middle exactness pointwise. Surjectivity at the last term holds locally: a section is a finite sum of elementary tensors, and each offending factor lifts after pulling back its deflation (or pushing out its inflation in A). A common refinement works for the finite sum. This proves the epimorphism of sheaves.

Choose a nonnegative injective resolution DM → I• in S and set

    P(a,b) = D Hom_S(Y(a,b),I•),

with the dual cochain grading. A morphism of sheaves Y(a,b)→DM is uniquely determined by the value on id_a ⊗ id_b. Conversely, separate k-linearity and naturality of DM yield the morphism for any such value. Thus H⁰P(a,b) is DDM(a,b), naturally M(a,b) by finite-dimensionality. Positive degrees vanish. Exactness of Y, injectivity of each Iⁿ, and duality over k give the second asserted property. This argument uses ordinary sheaves of vector spaces and does not assume the chosen injectives themselves are biadditive as presheaves. Additivity on the labels comes from Y.

## 2. Adjoining the bimodule and passing to the derived category

Write K for the dg category of bounded complexes in A. Extend P to a dg K-bimodule by totalizing P(Uⁱ,Vʲ) for bounded complexes U,V. A term of internal degree r has total degree r+j−i; use the usual Hom differential in the contravariant variable and the tensor differential in the covariant variable. Equivalently this is the extension of a dg bimodule to finite shifts, sums and twisted differentials. Each total degree uses finitely many pairs (i,j).

If U or V is bounded acyclic in the exact structure, P(U,V) is acyclic. For example each complex in the U-direction, with internal degree and V-term fixed, is exact since the differentials of U factor through conflations of its cycles. The U-direction has a fixed finite range, so exactness of these rows gives exactness of the total complex, including when P is unbounded below. Equivalently, the row spectral sequence has only finitely many terms on each total-degree diagonal. The V-direction gives the same conclusion.

Form the dg category K ⋉ P with the same objects by adjoining P as a square-zero ideal. Take its Drinfeld quotient by the full subcategory on bounded acyclic complexes, and let T be the homotopy category of its pretriangulated hull. This is an algebraic triangulated category. Denote the ordinary dg derived quotient of K by K₀. Section and projection respect the chosen acyclic objects and give split dg functors between the two quotients.

For any old complexes U,V the kernel on Hom complexes in the quotient has P(U,V) as a quasi-isomorphic subcomplex. Indeed, Drinfeld's formula freely adjoins a degree −1 contracting homotopy at each acyclic object, and filters the resulting words by the number of contracting homotopies. The projection discards the words with at least one P factor. In the kernel the length-zero part is precisely P(U,V). In every positive length, each P factor borders an acyclic object on at least one side. It is thus an acyclic complex. Each associated graded summand is a tensor of complexes over k with such a factor and is acyclic. Exactness of direct sums and of the increasing union of the finite filtration levels proves the assertion. For the word formula and the agreement with Verdier localization over a field, see [Drinfeld, *DG quotients of DG categories*](https://arxiv.org/abs/math/0210114v7), §3, source lines 1019–1064 and 1085–1119.

The inclusion of K₀ into the enlarged quotient induces an exact functor from Dᵇ(A) to T on taking pretriangulated hulls. For stalks a,b the Hom groups in T split into those of Dᵇ(A) and HⁿP(a,b). Hence degree zero consists of A(a,b) ⊕ M(a,b), with the indicated square-zero composition. In degree one only Ext¹_A(a,b) survives. The projection respects composition and is an isomorphism in degree one, so the entire M ideal acts trivially on these extensions. The ordinary embedding of A in its bounded derived category realizes the conflations. Their images remain distinguished in T under the exact functor. Every degree-one map between stalks is represented in this way. Two triangles with the same connecting map are isomorphic with identities on the endpoints, so the replete image of the stalks is extension-closed. This proves the theorem for an exact base.

## 3. Descent through an exact cover and applications

For a k-linear exact cover π:A→B as above, pull M back to A. It remains separately right exact and pointwise finite-dimensional. Apply §§1–2 to obtain the algebraic category A ⋉ π*M. Its degree-one extensions are those of A, so each member of P remains projective-injective. The bimodule vanishes whenever either argument belongs to P, since π sends that object to zero. Thus the ideal generated by P in the enlarged category is exactly the old ideal [P] in the degree-zero A summands. Quotienting gives precisely B ⋉ M on Hom, extension groups, and realized sequences. Algebraicity passes to this quotient by Chen's characterization cited above.

For example, suppose each object is a sum of objects of two algebraic full extension-closed blocks, there are no extensions between blocks in either direction, and every composite of two off-diagonal morphisms is zero. With finite-dimensional off-diagonal Hom spaces this category is algebraic. The diagonal section from the product preserves the conflations, by additivity, and identifies all extension groups. Projection is an extriangulated functor because each class has its block-diagonal realization, and the off-diagonal maps act trivially on E by the mixed vanishing. The theorem applies to the off-diagonal ideal. One-way morphisms are included.

In the [polynomial counterexample](2026-11-21-083134-polynomial-module-nonembedding.md) the two diagonal blocks are exact: the X block is split exact, and the matrix block consists of finite free vertex pairs with a matrix d and vertexwise split exact sequences. For the latter assertion, kernels and cokernels of the block inclusions and projections are vertexwise, and pushouts of the block inflations, pullbacks of the block deflations and their composites are again vertexwise split extensions with upper triangular matrix. Equivalently at a finite stage it is the exact category of representations of the finite-arrow quiver on finite free R-modules with vertexwise split sequences, and every exact axiom passes to the union. The previous counterexample has an infinite-dimensional off-diagonal value Hom(X,A)=k[t]. Any version retaining the exact diagonal blocks, absence of mixed extensions, and one-way cross maps, but making the cross Hom spaces finite-dimensional over k, satisfies the positive theorem.

### A three-object model for the field-coefficient family

There is a shorter model when the vertex coefficient ring is k itself. Let G be any k-vector space, possibly infinite-dimensional. Take the dg category on X,Y,A with zero differential, scalar identities, and just the following off-diagonal graded Hom spaces:

    Hom⁻¹(X,Y)=G*,      Hom¹(Y,A)=G,      Hom⁰(X,A)=k.

Define the product G ⊗ G* → k by evaluation. There are no three composable off-diagonal factors, so this defines an associative dg category. In its pretriangulated hull take X and the twisted sums B(d) of Y⊗U and A⊗V with off-diagonal degree-one differential d∈Homₖ(U,V)⊗G, for finite-dimensional U,V. Between B(d) and B(d′) the Hom complex is concentrated in degrees zero and one, with differential (a,b) ↦ d′a−bd. From X to B(d) the complex is G*⊗U → V in degrees −1,0 with differential contraction by d. All Hom from B(d) to X vanish. Thus the degree-zero and degree-one calculations recover exactly the field-coefficient matrix category and its cross maps X→B(d) with values in V/im(contraction). Evaluation on any finite-dimensional span of entries of d is surjective from G* onto its dual. Finally, the cone of a degree-one block z gives the same upper triangular middle matrix as in the original construction. These objects and their finite sums therefore form a full extension-closed subcategory with the specified structure. In particular the data E(Y,A)=G can be arbitrarily large while every old Hom space remains finite-dimensional.

## Canonical implications

This gives an actual extension-closed realization for the stated class over every field, without an Ext-finiteness assumption. The unrestricted Hom-finite question remains open. An additive square-zero extension of an exact base for which there is no linear functor section is outside the theorem. A section of the vector spaces of morphisms alone does not ensure compatibility with composition. The proof uses no finite computation.
