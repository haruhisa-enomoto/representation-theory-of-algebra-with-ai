# Orthogonal ARC modules turn the elements of a finite diagram into summands

Date: 2026-12-16T19:25:38+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

There is a finite-dimensional algebra over any field containing as full extension-closed subcategories all representations of **all finite categories of height at most d**, once d is fixed. One can ask that the inclusions preserve all Ext groups and their higher compositions, and that the ambient algebra be symmetric. The same finite free integral algebra works over all fields. In particular no bound on the numbers of vertices, arrows, parallel arrows or relations is involved.

Here the height is the maximum length of a string of composable nonidentity arrows. In the nonzero finite-height case the objects have scalar endomorphisms in the linearization and are partially ordered by reachability. All representations use left modules, i.e. covariant diagrams. We first give a more precise result for categories of elements that also allows scalar factors in relations.

## 1. A fixed shape

Take a finite category D of finite height in which every map is an epimorphism in the categorical sense. Thus for a:i→j, composition on the right with a embeds all the arrows out of j into those out of i. A poset is an example. The opposite of the category of finite nonempty ordinals and order-preserving injections up to a size bound is another.

A finite diagram of sets X on D gives a category ∫X with objects (i,x) for x∈X_i. It has an arrow over a:i→j from (i,x) to (j,X_a x), exactly one per a and x. We allow also a normalized scalar factor c(b,a) for each composable pair in D. Use 1 on identities and require

    c(h,b) c(hb,a) = c(b,a) c(h,ba).

The factors are in the commutative base ring k and may vanish. By a representation with these factors we mean that the maps obey V_b V_a = c(b,a) V_{ba}, with the elements x understood. This is a module for the corresponding linear category, with one independent basis arrow per original arrow. Ordinary representations use all factors 1.

**Assertion.** There is one finite algebra T(D,c), independent of X, into which the modules of each such category ∫X embed by a fully faithful exact functor preserving all derived maps. This holds over fields, and on base-projective data over any commutative ring. It is compatible with changing the base ring in the formula. The embeddings for different X can simultaneously be made mutually orthogonal for any countable list. Here orthogonality includes every cohomological degree. The conclusion holds with a symmetric algebra in place of T(D,c), or with all nonzero images of infinite grade instead.

## 2. Labelling one element by all its images

The input is the [infinite self-orthogonal semibrick](2026-12-16-175644-an-infinite-self-orthogonal-semibrick-over-every-field-from-the-integral-comparison.md). Write B for its first integral algebra extended to k and L_m for the left modules. Thus at a fixed idempotent e we have specified bases of eL_m≅k, and the unit induces

    RHom_B(L_m,L_n) ≃ k if m=n,         0 otherwise.

Put I_i equal to the set of all arrows out of i **including the identity**. Set B_i=B^{⊗ I_i}. For a:i→j take F_a from B_i-modules to B_j-modules by keeping the factors indexed by arrows b a for b∈I_j, evaluating at e on all other factors, and using b as new index. This works precisely because composition with a is injective on I_j. These functors compose by canonical identifications F_b F_a=F_{ba} satisfying associativity. Each is exact and preserves projectives. Indeed it is given by a right summand of the regular input module, with output action on the indicated tensor factors, free over those factors in the integral construction.

Take T(D,c) to have diagonal rings B_i. In the position j,i for an arrow a take one copy of the bimodule F_a(B_i), and multiply along b,a by the identification just given times c(b,a). For a nonidentity arrow with multiple parallels take the direct sum of these entries. The identity is accounted for by the diagonal. This defines a finite free algebra over the base, whose modules are tuples N_i with maps F_a N_i→N_j satisfying the stated composition law. All tensor powers and all coefficients for the integral models are finite. With parameters c one can make the construction first over the parameter ring.

Give distinct integer labels m(i,x) to all the elements of X, also distinct across a countable family when needed. Put

    L(i,x) = ⊠_{a∈I_i} L_{m(target(a), X_a x)}.

The ordered tensor factors can equally be indexed without an ordering. We have compatible identifications F_a L(i,x)=L(j,X_a x), by the chosen bases at e. The identity coordinate distinguishes the different elements, and tensoring the orthogonality calculation gives

    RHom_{B_i}( L(i,x), L(i,x′) ) ≃ δ_{xx′} k.

This uses bounded-above projective resolutions with finite terms and the finite first-quadrant totalization of cochains in each degree. Over ℤ the maps from the displayed scalar answers to the cochains have split exact cones as complexes of abelian groups. One can therefore apply arbitrary base change.

Send a representation V on ∫X to

    N_i = ⊕_{x∈X_i} L(i,x) ⊗ V_{i,x}.

For a:i→j take the maps on the multiplicities V_{i,x}→V_{j,X_a x} into the specified summands, by the above identifications. This gives the asserted exact functor on modules. In particular the underlying maps on the multiplicities can be completely arbitrary maps subject to the given relations. The construction does not require a diagonalization of those maps.

## 3. Checking the derived maps

For two modules N,N′ of T(D,c), use the relative normalized bar resolution over the diagonal rings. More explicitly, at length l induce to T from the last vertex of each nonidentity string

    i₀ → i₁ → ⋯ → i_l

the module F_{a_l}⋯F_{a₁} N_{i₀}. The faces use the module action, multiplication of the two successive bimodules with factor c, and the final induction arrow. This resolves N. For example before normalization the ordinary bar contraction uses insertion of the unit on forgetting to the diagonal. Normalization retains exactly the nonidentity strings since the sum of off-diagonal bimodules is an ideal. The resolution has bounded length. Its induced modules need not be projective, but induction is exact and preserves projectives by the bimodule descriptions. Hence the derived Hom calculation at that string uses

    RHom_{B_{i_l}}( F_{a_l}⋯F_{a₁} N_{i₀}, N′_{i_l} ).

For the assigned modules this reduces to ordinary maps on the multiplicities, one term for each lift of the string to ∫X. Every other term is zero in every degree. The multiplicities at the source are k-projective. Thus the relative bar computes derived maps simply by taking ordinary Hom of its terms into N′, since each term is acyclic for that Hom. Under the identifications this cochain complex is the relative bar computation over ∫X, with precisely the same factors. For disjoint label sets even the matching terms are absent.

For specificity, this proves full faithfulness of the **given** functor on derived maps. One can compare the string cochains by the identities on labels, using the decomposition of F applied to a sum. They preserve both the cochain differential and the product cutting a string into initial and final segments, including the F applied to the first map before composition. This gives a dg model. To see directly why the relative cochains have that composition, lift a cochain to a map on the relative bar by applying it to the input and the initial segment, leaving the remaining segment in place. The graded commutator with the bar differential is the cochain differential by cancellation of the remaining faces. Two cuts compose. Augmentation recovers the original cochain. If projective resolutions are used in addition, the relative bar of a projective resolution is projective term by term since the F_a preserve projectives and restrictions of T-projectives to the diagonal are projective. The comparisons to the cochain complexes just used are quasi-isomorphisms by the string calculation. Equivalently, before induction the embedding sends each representable of ∫X with its multiplicity to the induction from its single label with that multiplicity. This identifies its relative bar directly with the indicated resolution of N. The isomorphisms on Ext also give full faithfulness on bounded derived categories over fields by dévissage. The image on modules is closed under extensions since the comparison on Ext¹ is onto. It is closed under kernels and cokernels over fields by exact full faithfulness.

## 4. From arbitrary categories to the shape of a simplex

Take a finite category C of height at most d. Let D have objects [0],…,[d] and arrows opposite to the order-preserving injections. Let X_n be the set of nonidentity strings in C of length n. Face restrictions are defined because a composite of nonidentity arrows is never an identity. A nonidentity string will mean here one all of whose steps are nonidentity. Then ∫X is the category of these strings mapping to their faces. Use all scalar factors 1.

There is a functor π:∫X→C sending a string to its initial vertex and a face map to the composite from the initial vertex to the first retained vertex. Pullback of diagrams along π is exact, fully faithful and preserves all derived maps. We give the proof so that no cofinality assumption is needed. The derived left adjoint evaluated at c is computed by chains on the comma category (π↓c), with coefficients pulled from the initial vertices. Equivalently, for the representable V at x its counit at c is the augmentation of the complex of strings σ with arrows

    x → first(σ) → c

and all their compatible face maps. This follows by resolving the diagram by induced representables, or from the ordinary bar for left Kan extension. It splits over the composites f:x→c. For a fixed f first restrict to the data (σ,r:first(σ)→c) with the chosen factorization arrow l:x→first(σ), r l=f.

On that category prepend x to σ using l when l is nonidentity, retaining σ if l is an identity. Take the new factorization id_x,f. This is a functor with natural maps to the identity (remove the prepended vertex) and to the constant at the singleton (x,id_x,f) (keep just x). To see functoriality on a face map, keep the first x and the indicated face, omitting any repetition of the initial vertex. When l is an identity but the face drops the initial x, the corresponding arrow l′ is the composite to the first vertex of the face and is nonidentity. If l is nonidentity it stays nonidentity under all further faces. The required face and both naturality squares follow. Thus each factorization category contracts, and the derived counit is an isomorphism on representables. Over a field the finite vertex bar gives finite resolutions by sums of representables, proving the assertion. The same argument works for base-projective diagrams in the stated scope.

This proves the height assertion. In particular the ambient algebra depends only on d, even when C has arbitrarily many arrows or composable pairs.

## 5. Regular targets and the symmetric algebra

As in [the transfer of the infinite semibrick](2026-12-16-175644-an-infinite-self-orthogonal-semibrick-over-every-field-from-the-integral-comparison.md#making-the-entire-family-arc-witnesses), tensor T with the integral scalar ARC algebra, using its scalar module on the new factor. Derived maps are unchanged and maps to the regular target vanish in every degree. Inflating further to the symmetric trivial extension is also derived induction, and preserves all derived maps again. Ordinary maps of the images inject into stable maps, since projection of a map to the symmetric regular module onto the old regular module is zero and the dual ideal acts trivially on the images. In particular nonzero images are nonprojective. Over fields each exceptional input gives an ARC brick in either version. The same argument applies to base-projective diagrams under the base changes in §2. All these transfers are fixed independently of X.

For example the regular module of kC for a finite category of height at most d gives an ARC module over this one symmetric algebra with ordinary and stable endomorphism ring kCᵒᵖ. One may replace the regular module by any sum of the vertex projectives and keep all their Hom spaces and compositions. The input vertices were indexed by elements of finite sets. Their orthogonal replacements make the ambient algebra independent of the sizes of those sets.
