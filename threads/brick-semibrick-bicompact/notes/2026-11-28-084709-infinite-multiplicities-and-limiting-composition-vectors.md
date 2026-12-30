# Infinite multiplicities and limiting composition vectors

Date: 2026-11-28T08:47:09+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Let A be a finite-dimensional algebra over any field and H an arbitrary left module. Write z(X)=[X]/ℓ(X) for the vector of simple multiplicities of a nonzero finite module divided by its composition length. Suppose the support of the two-term silting fan is dense in the real weight space. Then

    {limits of z(X) for X⊆H finite with ℓ(X)→∞}
      = closure {z(B) : 0≠B finite and B⁽ℕ⁾ embeds in H}.

Both sets are convex. The same equality holds for finite quotients of H and epimorphisms H→B⁽ℕ⁾. Neither countability of H nor brick-discreteness is needed. Density holds in particular if A is E-finite. The proof uses exact multiplicity tests valid without the density hypothesis.

## Detecting multiplicity by a finite module

Let X,Y be finite, D the k-dual, and κ any infinite cardinal. Then

1. dimₖ Hom(X,H)≥κ if and only if a nonzero quotient B of X satisfies B⁽κ⁾⊆H.
2. dimₖ(DY⊗ₐH)≥κ if and only if a nonzero submodule B of Y satisfies H↠B⁽κ⁾.

In each test B can be chosen to be a brick. In (2) the tensor dimension is the appropriate cardinal. Its k-dual is Hom(H,Y), so for κ=ℵ₀ either space tests infinitude.

For (1), let V range over submodules of H of k-codimension less than κ. The space Hom(X,V) still has dimension at least κ, since Hom(X,H/V) has dimension less than κ. Among the common kernels in X of all maps X→V choose one K of largest dimension. For every further restriction of this V the common kernel is still K. In particular K≠X. One can embed X/K in every such restriction. Choose one map and then choose successive maps with images disjoint from their predecessors, until their common kernel is K. At each step take a submodule of finite codimension in the current target disjoint from the previous finite image sum. A further map detects a vector in the previous common kernel outside K. The sum of these finitely many maps has kernel K.

Now insert copies of X/K successively for κ steps. A submodule W of dimension less than κ can always be avoided by a submodule of codimension less than κ. Indeed embed W in the injective Homₖ(A,W) by w↦(a↦aw), and extend the embedding to the ambient module. Take the kernel. At each stage before κ, the sum of the copies already inserted has dimension less than κ. This also covers singular κ.

For (2), let U range over submodules of H of k-dimension less than κ. The tensor dimension for H/U is still at least κ. Choose U minimizing the dimension of the sum B of the images of all maps H/U→Y. It is nonzero and stays the same on enlarging U subject to the size constraint. In fact B is a quotient after every such enlargement. Start with a map into B. Protect its image by choosing a finite submodule in the source surjecting onto that image. Choose the next map to kill that submodule and to have image outside the old image, using the minimality of B. The sum of the two maps contains the old image and grows modulo it. Repeat to attain B. Enlarging an arbitrary initial constraint by the chosen U shows that H/U′↠B for every U′ of dimension less than κ.

We give the simultaneous quotient argument because H need not be countably generated. Construct nested Uᵢ⊆H for i≤κ and compatible epimorphisms Uᵢ→B⁽ⁱ⁾ extending to maps on H, where i is an ordinal. The codomain inclusions at successive stages are the coordinate inclusions. Start from zero. At stage i<κ take a global extension and pair it with an epimorphism H/Uᵢ→B. This pair is onto because Uᵢ already carries all old coordinates. Add finitely many lifts to Uᵢ to obtain Uᵢ₊₁. Before κ its dimension remains less than κ. At a limit ordinal j the maps on the union are still onto B⁽ʲ⁾ and still extend to H. In fact for any vector space Z,

    Homₐ(H,B⊗ₖZ) ≅ Homₖ(DB⊗ₐH,Z).

The linear map on DB⊗Uⱼ kills the kernel of DB⊗Uⱼ→DB⊗H. Every kernel element comes from some earlier stage where the map extended globally. Extend linearly from the image to DB⊗H. This gives the required map also at j=κ.

The reverse implications follow from the independent copies in (1), and in (2) by tensoring the epimorphism with DY, since its pairing with B⊆Y gives DY⊗ₐB≠0. Finally take a nonzero endomorphism of the finite B of least positive rank. Its image is a brick, since inserting a nonzero noninvertible endomorphism of the image would lower that rank. This image is both a quotient and a submodule of B and can replace it in either test.

## The two closed sets of vectors

Write R for the closure on the right of the submodule formula. Finite direct sums of modules occurring there still occur with countable multiplicity. Indeed an embedding of infinitely many copies of B gives one copy in every cofinite submodule, by taking a scalar combination of individual embeddings which dies in the finite quotient. A nontrivial combination is monic. Thus countably many prescribed copies of finitely many types can be inserted one after another disjointly. For quotients use that H↠B⁽ℕ⁾ gives H/U↠B for every finite U and use the simultaneous quotient construction above, cycling through the finite list. At its last, countable limit the extension argument works with the direct sum of the finitely many types as B, or equivalently by extending each isotypic component separately. Taking arbitrary finite multiplicities now gives density of rational convex mixtures, so R is convex. Taking larger direct sums shows R is contained in the limiting set, which is closed by a diagonal sequence. Both sets are empty for finite H.

If a limit v for submodules lay outside R, strict affine separation on the unit simplex would give a linear weight positive at v and strictly negative throughout R. For infinite H, R is nonempty since the essential socle of H is infinite-dimensional. The separating weights form an open set, so choose in it a weight g in a silting cone. Write it as a positive combination of indecomposable two-term presilting classes Uᵢ with coefficients aᵢ. Put Mᵢ=H⁰(Uᵢ), Nᵢ=H⁻¹(νUᵢ). The two-term Euler identity and presilting orthogonality give

    g(Z)=Σᵢ aᵢ(dim Hom(Mᵢ,Z)−dim Hom(Z,Nᵢ)),       Hom(Mᵢ,Nⱼ)=0.

In particular every nonzero quotient of Mᵢ has positive g-value and every nonzero submodule of Nᵢ negative g-value. These are the usual silting torsion pairs. [Asai, §3](https://arxiv.org/abs/1905.02180v2).

If Hom(Mᵢ,H) were infinite, (1) would yield a quotient B of Mᵢ with z(B)∈R, an impossibility. Consequently g(Z) is bounded above by Σᵢaᵢ dim Hom(Mᵢ,H) on *all* finite submodules Z. Dividing by ℓ(Z) and taking the limit contradicts g(v)>0. For quotients separate with opposite signs. Finiteness of Hom(H,Nᵢ) follows from (2) and gives a uniform lower bound on g(Z) for every finite quotient. The top of infinite H has infinite dimension by nilpotence of rad A, so the quotient set R is also nonempty. This proves both equalities.

## Where density matters

For the three-arrow Kronecker algebra over an infinite field, choose finite modules Xⱼ of vector (dⱼ,dⱼ) such that every submodule of vector (s,t) with s≤j satisfies t≥2s. They exist for dⱼ>6j². For s≥1 and t<2s, the incidence variety of triples of maps together with source and target subspaces of dimensions s,t carried one into the other has dimension relative to the ambient triple space

    s(dⱼ−s)+t(dⱼ−t)−3s(dⱼ−t)
      = (t−2s)dⱼ+3st−s²−t² < 0.

The forbidden triples lie in a proper closed subset by projectivity of the Grassmannians, even geometrically. Choose a rational triple in the nonempty open over the infinite field.

For H=⊕ⱼXⱼ the vector (1/2,1/2) is a limit of finite submodule vectors. If B⁽ℕ⁾ embeds in H and B has vector (v,w), a copy of B embeds in the tail j≥v. Its support in this direct sum is finite. Filtering B by successive coordinate kernels gives submodules of individual Xⱼ of source dimension at most v as the factors. Hence w≥2v. The vector (1/2,1/2) lies strictly outside the closed set for countably repeated submodules. This supplies an example without the density hypothesis over every infinite field.

## Canonical implications

For any algebra with dense silting fan, inequalities on normalized submodule and quotient limits at unbounded length are equivalent to inequalities on the finite modules that occur with infinite multiplicity. This applies to every module and in particular to the missing-weight cones of infinite bricks. The two multiplicity tests themselves hold over every finite-dimensional algebra. [Application to the torsion classes at missing directions](2026-11-28-085000-recovering-a-torsion-pair-from-infinite-multiplicities.md).
