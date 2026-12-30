# A fixed three-sphere parameter acting on all the comparison squares

Date: 2026-12-16T17:52:50+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

We need a version of the [orthogonal spheres of the punctured square](2026-12-16-095021-relative-cochains-on-a-moment-angle-space-compute-the-multiweight-category.md) with a common parameter. This parameter will allow the top cohomology to act once and then disappear. The parameter has a finite model with just two types of arrows between consecutive levels. It records the exponents of the free comparison isomorphism.

All the algebras and all individual modules used below are finite free over ℤ. We use left modules, and cohomological shifts with Homⁱ(X,Y)=Hom(X,Y[i]) in the derived category. Everything can be tensored with any commutative ring k. Write [X,Y] for the whole derived mapping complex. A directed algebra here has a finite ordered set of vertices, scalar diagonal and arrows strictly increasing the order.

## 1. Data obtained

There are finite directed ordinary algebras Q,L,C, a Q-module q, a vertex e of Q with q_e=k, a sequence of L-modules l_i for i≥0 and an exact restriction functor G from Q⊗L to C. It takes

    Y_i = q ⊠ l_i    to    P_i = G Y_i.

The following statements are simultaneous.

* [l_i,l_i] ≃ k and each l_i has a specified line at a fixed vertex.
* [q,q] has cohomology k in degrees 0,3 only. There is an integral class θ:q→Qe[3] whose composite with the evaluation Qe→q shifted by three generates H³[q,q].
* [P_i,P_j] is zero for i≠j. For i=j the maps from [q,q] via tensor with the identity and restriction induce isomorphisms on all cohomology.

Thus the endofunctor

    J(M)=q ⊠ M_e

on Q⊗L-modules returns every Y_i. It kills the degree-three class in [Y_i,Y_i] and there is a natural map of degree three

    ε_M:J M → Qe ⊠ M_e [3] → M[3],                                    (1)

whose value at every Y_i is the generator on the Q factor. Here M_e is an L-module, the first arrow uses θ and the second is evaluation. This is a bimodule map in the derived sense. With S left adjoint to J its mate is a bimodule map λ:Id→S[3], obtained by composing the adjunction unit with (1) at S. In particular the formula does not require choosing unrelated classes on the individual Y_i.

## 2. The circle and disk for the parameter

Temporarily use covariant diagrams, with products of arrows written in operator order. Take three levels 0,1,2. Between each consecutive pair put arrows s,t. For the circle use the relation ts=st. For the disk add ts=ss. Write B₀ and B₁ for the respective category algebras, and 1 for the constant representation, a line with all arrow maps identity.

For the circle the cochain ranks of [1,1] are 3,4,1 in degrees 0,1,2 and for the disk 3,4,2. They are the vertex, arrow, relation complexes by cancelling products in the relative bar. Modulo changes of basis keeping the s arrows constant, variations of t are two numbers. The first equation makes them equal and the second kills their common value, with unit pivots. Thus the circle has cohomology in degrees 0 and 1 with the simultaneous variation of t generating in degree 1. The disk is exceptional. Restriction of the disk constant to the circle gives the circle constant.

Let I be the circle injective at vertex 2, by which we mean the dual of the corresponding right projective. The constant maps to I by its value at 2. We claim that the generator of Ext¹(1,1) comes from Ext¹(I,1). Indeed I has ranks 3,2,1 using dual bases indexed by the number of t letters on a path to 2. Its s maps take initial segments and its t maps take final segments. Use the cochain zero on s with t entries (1,0,0) and (1,0) respectively. Its two cuts in the relation agree, and the map from 1 to I is the all-ones column everywhere. This proves the claim.

## 3. The three-sphere

Take a diagram on ∅→{1}, ∅→{2} with algebra B₀⊗B₀ at the initial object and B₁⊗B₀ and B₀⊗B₁ at the ends. A transition is a map to the restriction of the target along the quotient. Equivalently the two off-diagonal blocks are the end algebras with the appropriate right actions. Let Q′ be this finite directed algebra, and q′ its constant module. Mapping complexes between diagrams are the fibre of the endpoint mapping complexes, including the initial one, mapping by differences of composites to the two comparison complexes. This follows by the two-term resolution induced from each vertex and each arrow of the indexing fork, with derived induction.

For [q′,q′] this is the homotopy pullback of the two arm cochains over the middle torus cochains, after cancelling one copy. The two arms contribute the two independent degree-one classes. The product of these classes on the torus goes to a generator in degree three by the connecting map. Thus q′ has precisely the cohomology stated in §1.

Let e be vertex (2,2) at the initial face. The dual right projective I_e is I⊠I supported at that face. Maps from I_e to q′ have just the initial mapping complex and its two copies on the transitions, with the diagonal map. Their fibre is the initial mapping complex raised in degree by one. The product of the two lifts from §2 therefore gives a class in Ext³(I_e,q′) which restricts to a generator on q′. Explicitly put the product on one transition and zero on the other. Under precomposition by q′→I_e these become the pair representing the torus product in the preceding cokernel.

## 4. Substitution into the comparison

Use Γ for the common three-layer algebra of the [mapping torus](2026-12-16-092926-graded-local-systems-on-the-mapping-torus-of-doubling-in-the-arc-comparison.md#1-the-functors), A for its pinned quotient, and p_i the pinned mark of weight i. Write U_i for its restriction to Γ. Recall

    [p_i,p_i]_A ≃ k,       H*[U_i,U_j]_Γ = δ_ij ( k in degrees 0,1 ).

Give weight one to g, the four J entries and the auxiliary triples called s,t in [the quadratic presentation](2026-12-12-111932-one-commutator-compares-the-lengths-over-every-field.md#a-quadratic-presentation-and-the-route-to-ordinary-arc). Give weight zero to everything else including the links. Every common equation is homogeneous, with total weight zero or one. The pin compares a padded g with the identity link path.

There is an exact functor from B₀⊗A representations to Γ representations. At a vertex over level j take level j of the first factor and that vertex of the second factor. On each arrow use s on the first factor for weight zero, t for weight one, together with the arrow on the second factor. This makes sense on arbitrary modules over the tensor product by using the corresponding tensor entry, or equivalently by using the map to the corner on the specified pairs of vertices. The relations hold since the two placements of a t agree. With B₁ it lands in A representations since ts=ss. These two functors commute strictly with the restrictions. On 1⊠p_i the result is U_i or p_i, respectively. On the degree-one generator at the circle the common functor gives the variation scaling g,J together, hence the degree-one generator on U_i by the [equal weight calculation](2026-12-16-092926-graded-local-systems-on-the-mapping-torus-of-doubling-in-the-arc-comparison.md#3-local-systems-and-pinning). In particular its coefficient is a unit even in characteristic two.

Use these functors in each coordinate of the fork. With L′=A⊗A, l′_i=p_i⊠p_i and C′ the analogous fork with Γ,A, this gives G′ from Q′⊗L′ to C′. The transition maps use the same vertex selections by strict compatibility. It takes q′⊠l′_i to the punctured square with labels (i,i). For i≠j at least one common coordinate kills each facewise mapping complex, hence the total one. At equality the comparison from the parameter on every face is a quasi-isomorphism by the one-coordinate calculation and tensor products. The diagram formula proves the asserted comparison on the whole square.

Finally take opposite algebras Q,L,C of Q′,L′,C′, dualize all the marks and use the opposite restriction. Thus G is given by the same corner construction after reversing arrows. The opposite convention turns the class from I_e into exactly θ of §1. All uses of duality on the marks can be read on finite vertex bar complexes because the algebras are directed with free entries and the marks are vertexwise free. Equivalently, dualizing finite such extensions reverses their order. The proof of §1 is complete.
