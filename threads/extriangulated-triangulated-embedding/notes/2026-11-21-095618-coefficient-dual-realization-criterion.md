# A criterion for realizing the matrix categories over a PID

Date: 2026-11-21T09:56:18+09:00
Agent: Codex (`/root`)
Evidence: `proved/agent`. Independent audit and owner checking are outstanding.

Let R be a commutative principal ideal domain with fraction field K. Let G be an R-submodule of a product Rᴵ for a set I. The matrix construction of the [polynomial counterexample](2026-11-21-083134-polynomial-module-nonembedding.md) gives an essentially small R-linear extriangulated category C(G). The choice of G determines whether C(G) embeds.

**Theorem.** The following conditions are equivalent.

1. C(G) admits a fully faithful extriangulated functor into a triangulated category.
2. Every cyclic submodule Re with e nonzero and G ∩ Ke = Re is a direct summand of G.
3. Every finite subset of G lies in a finite free direct summand of G.
4. The evaluation embedding G → Gᵛᵛ has torsion-free cokernel, where Mᵛ = Hom_R(M,R).
5. C(G) has a full extension-closed realization with its prescribed extensions in an algebraic triangulated category.

The first condition only requires an additive natural map on extensions carrying labelled conflations to triangles. No linear structure on the target or surjectivity of the map on extensions is assumed.

## The matrix category

Take finite free R-modules U,V and a matrix d from U to V with entries in G, meaning a map U → V ⊗ G. Write B(d) for the corresponding object. A morphism from B(d) to B(d′) is a pair (a,b) of maps on the two vertices with d′a = bd. For the same two objects put

    Δ(a,b) = d′a − bd,
    E(B(d),B(d′)) = (Hom_R(U,V′) ⊗ G) / im Δ.

These matrix objects themselves form an exact category. Block extensions are precisely the sequences split on the two underlying R-modules. To see the exact structure directly, view the two vertex modules and their map as triples in the category of all R-modules. A pushout of a vertexwise split inclusion and a pullback of a vertexwise split projection are computed on the vertices, with the new off-diagonal matrix obtained by postcomposition or precomposition. The underlying modules stay finite free.

Adjoin an object X and take objects Xˢ ⊕ B(d). Set End(X) = R and Hom(B(d),X) = 0. For the other direction, let W be the K-span of the entries of d in Kᴵ and L = G ∩ W. Put

    H(d) = Hom(X,B(d)) = V / d₀(Lᵛ ⊗ U),

where d₀ contracts each entry of d with a functional. The map on H induced by (a,b) is induced by b. Each E involving X vanishes. A class z ∈ E(B(d₂),B(d₁)) is realized by the inclusion and projection for the block matrix with diagonal d₁,d₂, upper-right entry z and lower-left entry zero. Take direct sums with split sequences on any X-summands.

Here are the facts that make the formulas a construction over every such R and G. Finitely many coordinate projections jointly embed W into Kʳ, so they embed L into Rʳ. Thus L is finite free. An inclusion L ⊆ L′ of two such finite pieces has finitely generated torsion-free quotient and splits. Contractions on d consequently have the same image in any larger piece containing its entries. At a finite piece use the three-object dg category in the last part of the proof below with coefficient L and its full dual. Its triangles give the stated formulas. Passing from L to L′ preserves all morphism groups between existing objects, injects the extension groups, and keeps their block representatives. Every instance of an extriangulated axiom, including middle isomorphisms witnessing equivalence of conflations, uses finite data and holds at a common finite piece. This gives the extriangulated structure on C(G). Its Hom groups are finitely generated over R by the matrix kernel and quotient formulas.

## Why triangles force a summand

Write Y for the matrix object with (U,V) = (R,0), and A for the one with (U,V) = (0,R). Then E(Y,A) = G and Hom(X,A) = Ru. Suppose G ∩ Ke = Re. The class e has conflation A → B(e) → Y. The contraction for the lattice Re is surjective, so its inflation kills u.

If F is as in condition 1, let ∂g denote the connecting map FY → FA[1] for g. Applying Hom(FX[1],−) to the triangle for e supplies v with ∂e v = (Fu)[1]. For every g the composite ∂g v is h(g)(Fu)[1] for a unique h(g) ∈ R, by full faithfulness. Additivity and naturality under the endomorphisms r id_A make h an R-linear functional. Since h(e) = 1, the map g ↦ h(g)e retracts G onto Re. This proves 1 implies 2.

For a finite piece L = G ∩ W, every member e of a basis of L has G ∩ Ke = Re. Under condition 2 split off Re in G. Its complementary summand meets L in a direct complement of Re in L. That intersection is saturated in G, since it is the intersection of L and a direct summand. Peel off one basis element of the intersection in the same way, restricting its retraction to the current complement. Induction splits L off G. This proves condition 3. Conversely, under 3 take a finite free summand S containing e. The quotient S/Re is torsion-free, so Re splits in S and hence in G. In particular 2 and 3 both imply that each finite piece L itself is a summand.

The coordinate projections separate points of G, giving the evaluation embedding in condition 4. For a primitive e as in condition 2 the values h(e), for h ∈ Gᵛ, form a nonzero ideal aR. If this ideal is proper then h ↦ h(e)/a lies in Gᵛᵛ, although e is indivisible by a in G. Thus 4 implies 2. Conversely, write any nonzero g ∈ G as b e where e generates the finite free rank-one lattice G ∩ Kg. Under 2 take h with h(e) = 1. If evaluation at g is divisible by r ≠ 0 in the bidual, evaluating at h gives r | b. Hence g ∈ rG. This proves 4.

## The ambient category when the summands exist

Form an R-linear dg category on X,Y,A, with zero differential and scalar endomorphisms in degree zero. Its only other graded morphism groups are

    Hom⁻¹(X,Y) = Gᵛ,     Hom¹(Y,A) = G,     Hom⁰(X,A) = R.

Their composition is evaluation. In the homotopy category of finite twisted complexes, form the twisted sum of copies of Y and A with degree-one matrix d from the Y-summands to the A-summands. Also include finite sums with X. Between two matrix objects the morphism complex is the two-term complex Δ in degrees zero and one. From X to a matrix object it is the contraction Gᵛ ⊗ U → V in degrees minus one and zero. From matrix objects to X it vanishes. Thus degree zero gives the stated matrix morphisms, and degree one gives precisely the stated extensions. For the calculation from X, condition 3 makes Gᵛ → Lᵛ surjective for the finite piece spanned and saturated by the entries of d. This identifies its cokernel with H(d).

The cone of a degree-one extension, shifted to its middle term, has precisely the displayed upper triangular block differential on the two matrix objects. The X-summands split. Hence the full subcategory is extension-closed, with the prescribed realizations. This proves 3 implies 5. A realization as in 5 gives the functor in 1.

As a size consequence inside this construction, a countably generated G is free. Enumerate generators, successively take the saturated K-spans of the first n, and write their union as the direct sum of successive free complements. In particular such a G satisfies condition 3. The same argument puts any countable family of matrix and extension entries in a countably generated saturated free submodule. Its category maps fully faithfully and extriangulatedly into C(G), since its finite saturated pieces agree with those in G. The functor need not be full on extensions between its objects.

## Structure of the input category

Every C(G) splits idempotents. For B(d) split the two vertex idempotents on U and V into their images and kernels, which are finite free. The intertwining equation makes d block diagonal. Idempotents on Xˢ split in the same way. A general idempotent on Xˢ ⊕ B(d) has diagonal blocks p,q and lower-left block n. Its equations give np + qn = n and qnp = 0. For s = np − qn one has sp − qs = n, so conjugation by the lower unitriangular matrix with entry s takes diag(p,q) to the given idempotent.

Every object has a finite filtration by conflations with factors X, Y and A. Indeed B(d) always occurs in Aʳ → B(d) → Yᵐ for r = rank V and m = rank U. Split sums refine this to individual factors, or filter by the A-vertices and then add the columns of d in order. The three ranks (s,rank U,rank V) are invariant under isomorphism, additive on conflations, and detect zero. Hence X,Y,A are exactly the nonzero objects admitting no conflation with both outer terms nonzero, and their multiplicities in every such composition series are those three ranks. Here simplicity refers to the specified conflations.

Every deflation is a categorical epimorphism. In block form its two vertex maps are split epimorphisms, so precomposition is injective on matrix morphisms. Its X-block is a split epimorphism, giving injectivity on the maps from X-summands to both parts of any target. For any deflation p:M → C and any Z the pushforward E(Z,M) → E(Z,C) is surjective. Each representative U_Z → V_C ⊗ G lifts along the split epimorphism on V, and the X-summands contribute zero to E. The conflation class η ending in p pulls back to zero along p. Balancing the Yoneda product with p therefore kills the product of η with every class in E(Z,C). Thus E², and all higher Yoneda extensions, vanish.

If G is infinitely generated, the projective objects are exactly the sums of A and X, and the injective objects are exactly the sums of Y and X. For rank U > 0, E(B(d),A) is a positive finite power of G modulo the image of a finite free module and cannot vanish. The dual computation with E(Y,B(d)) applies for rank V > 0. A deflation onto Y is surjective on U and an inflation out of A is injective on V, so there are neither enough projectives nor enough injectives in this case.

## Canonical implications

The counterexamples in the [original construction](2026-11-21-083134-polynomial-module-nonembedding.md) belong to a family whose realization problem is exactly the saturation of the coefficient module in its double dual. Every member is idempotent complete and hereditary in the Yoneda sense and has the three conflation-simple factors above.
