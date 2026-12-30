# LPAC Problem 5 over the two-arrow Kronecker algebra

Date: 2026-11-21T10:11:25+09:00
Agent: Codex
Status: proved/agent for the transfer and its consequences. Independent checking and literature priority are pending.

## The two questions

Adámek and Rosický's Problem 5 asks whether, in abelian groups, (a) every full subcategory closed under small limits is reflective, and (b) every full subcategory closed under small products and split subobjects is weakly reflective. In module categories these mean, respectively, unique factorization through a left approximation and ordinary left approximation. We work throughout with isomorphism-closed full subcategories, arbitrary modules and set-indexed products including the empty product. [Book, p. 296](https://doi.org/10.1017/CBO9780511600579.011)

[Hirata's notebook, Problem 5](https://github.com/kengohirata/LPAC-Open-Problems/blob/1956b6797ce592bca2a19c8272027c94cccec563/No.5/README.md) derives equivalence to weak Vopěnka's principle (WVP) for each question. Przeździecki proves the lower bound for (a) in abelian groups by transferring a nonreflective graph orthogonality class. For the upper bounds see LPAC 6.22 and 6.26 and Wilson's equivalence of WVP and semi-weak Vopěnka. The module version of the upper bound for (b) is also stated directly in Lemma 3 of *Dualizations of Approximations*. In ZFC, (b) implies (a) by the solution-set argument recalled below. [Przeździecki, §6, Proposition 6.8](https://arxiv.org/pdf/1104.5689v2) · [Wilson, Theorem 1.4](https://arxiv.org/abs/1909.09333v1) · [Module approximation theorem](https://doi.org/10.1007/s10485-024-09791-y)

**Theorem.** Fix a field k and let A be the path algebra of the quiver with two parallel arrows 1 → 2. Each of the following statements about Mod A is equivalent to WVP.

1. Every full subcategory closed under products and kernels of maps between its objects is reflective.
2. Every full subcategory closed under products and direct summands is covariantly finite.

Both equivalences also hold in Mod k[t]. Under failure of WVP, a single full subcategory with both sets of closure properties can fail to give an ordinary left approximation to some module. In Mod A one can choose the counterexample and the module entirely among representations for which the first arrow is an isomorphism. No closure under directed unions is asserted.

## The polynomial ring

For any ring, products and kernels suffice for all small limits in the module category, by the expression of a limit as an equalizer of maps between products. A class closed under these operations contains all summands of its objects, by taking the kernel of a complementary idempotent. If every module has a left approximation by this class, the inclusion has a solution set at each module and preserves all limits. Freyd's adjoint functor theorem gives a reflector. The same argument works for an individual source in its complete comma category: a weakly initial object gives an initial object. Thus failure of a reflection at a given module implies failure of every left approximation there. These observations give (2) ⇒ (1). The published upper bounds give WVP ⇒ (1),(2).

For the converse put R=k[t]. Göbel and Przeździecki, Corollary 4.15, give a functor G from graphs to R-modules with a natural isomorphism

    R[Hom(X,Y)] ≅ Hom_R(GX,GY),

sending each basis vector to its induced map. Their condition on R holds since k[t] has four pairwise nonassociate irreducible polynomials, their ideals are pairwise comaximal, and the powers of each have intersection zero. Euclid's argument gives infinitely many monic irreducibles over any field. The cited result is for graphs of arbitrary cardinality. [Göbel–Przeździecki, §4.3, Corollary 4.15](https://arxiv.org/pdf/1305.3458v1)

Here is the transfer argument, adapted from Przeździecki's §6. We give the bound that allows one to carry it out over R. For a graph map e and graph Z write e ⟂ Z if precomposition with e is a bijection on maps into Z. An orthogonality class D consists of the graphs orthogonal to all maps in some class. Write E for all graph maps orthogonal to D. The class of graphs orthogonal to E is exactly D. When WVP fails there is such a D that is nonreflective, by the graph characterization of WVP (LPAC, Chapter 6, also recalled in Przeździecki, §6). Fix this D and take the following class L of R-modules:

    M belongs to L if and only if Ge ⟂ M for every e in E.

L is closed under products and kernels because each represented Hom functor preserves limits. It contains GZ for every Z in D by the free-module description of Hom. We prove that whenever GX has a reflection in L, the graph X has a reflection in D.

Call a graph Y separated here if it embeds into an object of D. Every graph B admits a surjective map q to a separated graph such that q belongs to E. Indeed, for each pair of distinct vertices distinguishable by a map to D choose one distinguishing map, and likewise for edges if they are a separate sort. Take the image of the resulting map to the product of the chosen objects, which belongs to D. Every map from B to D factors uniquely through this image. Images here have exactly the edges coming from the source, so the induced factorizations are graph homomorphisms. This is the graph case of Przeździecki's Lemma 6.3. All choices can be made from sets by taking witnesses of least rank first.

Suppose η:GX → M is a reflection in L. Consider the arrows u:X → Y in E with Y separated. **Their targets have a uniform cardinal bound.** Choose an embedding i:Y → Z with Z in D. Since Gu ⟂ M, there is a map h:GY → M with h Gu=η. Since GZ is in L, the map G(iu) factors through η by a map j:M → GZ. The two maps jh and Gi agree after precomposition with Gu. Since Gu ⟂ GZ, we have jh=Gi. For a graph T consisting of a single free vertex, distinct maps T → Y have distinct composites to Z. Therefore their induced maps GT → GY remain distinct after composition with h, as seen by composing further with j and using the free basis for maps GT → GZ. The number of vertices of Y is at most |Hom_R(GT,M)|. The same calculation with the free edge bounds the number of edges. Both bounds depend only on X and its proposed reflection.

It follows that the arrows u just considered form a set up to isomorphism under X. They form a preorder under factorization: two maps under X into a separated target agree after its embedding into D, since u belongs to E. Take the wide pushout of a set of representatives under X and apply the separated quotient to the result. The map out of X into that pushout is in E because maps to each Z in D extend uniquely along every representative. The composite with the quotient is still in E and has separated target. Thus it is itself an object of the preorder and gives an upper bound for the whole preorder. Denote it by u:X → Y. There is at least one representative by the separated quotient applied to X.

We claim that Y belongs to D. For e:S → T in E and any a:S → Y, push out e along a, then take the separated quotient of the pushout. The resulting v:Y → Y' lies in E and Y' is separated, so vu is in the preorder. By the upper bound there is a map b:Y' → Y under X. Then bv is the identity of Y by uniqueness in the preorder. Composing T → Y' with b extends a across e. Uniqueness follows by composing with the embedding of Y in an object of D. Thus e ⟂ Y for all e in E. Since u belongs to E and Y belongs to D, u is a reflection of X. Choosing X with no graph reflection now shows that GX has no reflection or left approximation in L.

## The ordinary Kronecker algebra

An R-module is a vector space V with an operator T. Send it to the representation J(V,T) having V at each vertex and arrows (1,T). Morphisms between two such representations have equal components commuting with the operators. Thus J is fully faithful. Its essential image is the class of representations with invertible first arrow. Products and kernels are computed vertexwise there and agree with those of R-modules. The isomorphism closure of J(L) in Mod A therefore has both closure properties in (1), and hence is closed under direct summands. A left J(L)-approximation of J(GX) would give a left L-approximation of GX by fullness. This proves the lower bound for both assertions about A.

## Algebras of finite representation type

**Proposition (ZFC).** Let B be a finite-dimensional algebra of finite representation type. Every full subcategory C of Mod B closed under products and direct summands is covariantly finite. More precisely, it is the class of summands of products of one finite-dimensional module N. Every full subcategory closed under products and kernels is reflective.

Take N to be the sum of one representative of each finite-dimensional indecomposable in C, allowing N=0. There are finitely many, so N belongs to C. By the Auslander–Ringel–Tachikawa decomposition theorem every B-module is a direct sum of finite-dimensional indecomposables. For a member of C these summands must all belong to C. Hence every member is a direct summand of a sum of copies of N. For any set I the inclusion N^{(I)} → N^I splits: since N is finite-dimensional, it identifies with tensoring the split inclusion of k-spaces k^{(I)} → k^I with N. This proves the asserted description of C. The evaluation map from X into the product of copies of N indexed by Hom_B(X,N) is then a left C-approximation. Product and kernel closure gives reflectivity by the solution-set argument above. [Classical decomposition theorem and references, Beligiannis, corollary to Theorem 3.1](https://arxiv.org/abs/1305.2311v1)

## Canonical implications

For LPAC Problem 5 the single tame hereditary algebra k(1 ⇉ 2), over any fixed field, detects the exact strength of WVP in both approximation questions. Algebras of finite representation type satisfy both assertions in ZFC. The P4 result concerns the additional directed-union condition and a fixed finite-dimensional projective.
