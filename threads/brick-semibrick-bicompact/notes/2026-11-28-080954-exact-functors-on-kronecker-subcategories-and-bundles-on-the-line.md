# Exact functors on Kronecker subcategories and bundles on the line

Date: 2026-11-28T08:09:54+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Let K be the path algebra of the two-arrow Kronecker quiver over a field k. Index the preprojectives Pₙ and preinjectives Iₘ by their vectors (n,n+1) and (m+1,m). For q≥0 write D_q for the full subcategory of finite modules without I₀,…,I_(q−1) as direct summands. Use its inherited short exact sequences. Thus D₀ is the whole finite category and D₁ is Bongartz's source.

**Theorem.** For every finite-dimensional k-algebra A, the category of exact k-linear functors D_q→mod A, with natural transformations, is equivalent to the category of vector bundles E on P¹ with an O-linear A-action whose underlying line-bundle summands have degrees from −1 through q. Morphisms of bundles commute with A. The equivalence evaluates on the family (O(−1),O;s,t), where s,t are homogeneous coordinates. For the functor G corresponding to E we have

    G(Pₙ) = H⁰(E(n)),           D G(Iₘ) = H⁰(Eᵛ(m−1)),       n≥0, m≥q.

Here D is k-duality; the right-hand side in the second formula is a right A-module. A functor on D_q extends exactly to D_p for 0≤p≤q precisely when its bundle has no summand of degree greater than p. The extension is unique up to unique isomorphism restricting to a given identification. In particular the one extra possible degree on Bongartz's domain measures the obstruction to exact extension to all Kronecker modules.

## Vector-space functors and their maps

The preinjective Hom spaces and separation from the other components give D_q=⋂_(j<q) ker Hom(I_j,−). Thus D_q contains the projectives and is closed under submodules and extensions. A finite exact vector-space functor on it extends uniquely as a **right exact** functor on mod K. Its values on projectives give a right K-module M by evaluation on K. Every X in D_q has a projective presentation 0→P′→P→X→0 with P′ projective by heredity. This presents its value as M⊗_K X, naturally by lifting morphisms between projective presentations. Transformations between such functors are exactly the right-module maps. Conversely restriction of M⊗_K− is exact precisely when Tor₁(M,X)=0 for every X∈D_q, by these presentations and the long exact Tor sequence.

Write N=DM. The condition becomes Ext¹_K(X,N)=0 for all X∈D_q. The injectives I₀,I₁ qualify. If N is an indecomposable noninjective, the almost split sequence starting at N excludes it whenever τ⁻¹N belongs to D_q. Otherwise τ⁻¹N=I_j for j<q and Hom(I_j,X)=0 on D_q. Auslander–Reiten duality then gives the required Ext vanishing. Since τI_j=I_(j+2), the exact vector-space functors are precisely the finite sums of

    T_i(X) = D Hom_K(X,I_i),       0≤i≤q+1.

The Hom spaces between the T_i are Hom_K(I_j,I_i) from T_i to T_j. They are the binary forms of degree j−i for j≥i and zero in the reverse direction, with polynomial multiplication as composition. This follows by dualizing the polynomial model of the preprojectives. [Kronecker morphisms and binary forms](2026-11-28-010748-endo-noetherian-sums-of-bricks-and-the-kronecker-preprojectives.md) and [Auslander–Reiten duality](https://arxiv.org/abs/1312.6560v2).

Here is the evaluation on the regular family explicitly. T₀ and T₁ are evaluation at the source and sink. With R=k[s,t], choose negative graded pieces to be zero. For i≥1 the projective presentation of the right module DI_i gives T_i(V,W;α,β) as the cokernel of

    V⊗R_(i−2) → W⊗R_(i−1),       v⊗p ↦ αv⊗tp − βv⊗sp.

Indeed the relations between the consecutive degree-(i−1) monomials are precisely these linear pairs. On the family (O(−1),O;s,t) this is the evaluation of the degree-(i−1) forms at the varying point. The quotient is O(i−1), since the sole vanishing linear form at that point generates all the relations. Under the same identification the maps T_i→T_j act by the homogeneous forms of degree j−i, including the two arrow morphisms T₀→T₁. Consequently regular evaluation is fully faithful and identifies the vector-space functors with finite sums of O(−1),…,O(q). Equipping either side with an action of A by its endomorphisms yields the asserted equivalence. This description also proves the extension criterion by restriction on projectives.

For precision on the two components, the usual Pₙ has vertices R_(n−1),R_n, and I_i is the vertex-switched dual of P_i. A map Pₙ→I_i is the pairing induced by one functional on R_(n+i−1) evaluated on products. Indeed the arrow squares identify entries of the two matrices having the same monomial product; the endpoint cases n=0 and i=0 are the corresponding evaluations. Thus T_i(Pₙ)=R_(n+i−1). Likewise D T_i(Iₘ)=R_(m−i). The transformations act by multiplication or its dual. These formulas give both section isomorphisms, including their A-actions. On a length-e regular module at a rational point p, G is restriction of E to the subscheme ep followed by global sections, after trivializing the source twist locally. One sees this by substituting a local coordinate acting by one Jordan block in the cokernel formula. Restriction at a closed point of higher degree uses its residue field and the same local calculation.

In particular every finite-rank A-module over k(t) is the generic fibre of such a functor on some D_q. Start with a basis and a bundle on the open where the action matrices are regular. At each remaining point take the lattice generated under A by a basis lattice. It is finite over the local ring, spans the generic fibre and is contained in a single bounded pole lattice, since only a k-basis of A is needed. On the smooth curve these lattices are free and glue to an A-bundle. Twist to place its smallest line-bundle degree at −1, then take q at least the largest resulting degree and at least zero. The splitting theorem used here holds over any field. [Schoemann and Wiedmann](https://arxiv.org/abs/1712.03056v1).

## A uniform dimension bound

Assume now that k is algebraically closed and E has rank r>0. For independent general parameters x,y let h=dim Hom_A(E_x,E_y). If h>0, **every brick in the image of G** has k-dimension at most (q+1)r³/h. In particular the bound on Bongartz's domain is 2r³/h, independent of dim A.

Write d=−deg E(−q); then 0≤d≤(q+1)r. For a general fixed x put C=E_x and form the sheaf H of A-morphisms C→E(−q). It is the kernel of the module-map equations, from r copies of E(−q) into finitely many copies of E(−q), using a k-basis of A. The kernel and the sheaf image are vector bundles on the smooth curve. Every line-bundle summand of the image has degree at most zero, since it embeds in a sum of bundles of nonpositive splitting degrees. Hence H has rank h and degree at least −rd. Its largest line-bundle degree is at least −⌊rd/h⌋. In particular

    Hom_A(C,H⁰(E(n))) ≠ 0       whenever n+q ≥ ⌊rd/h⌋.

For n≥1 evaluation H⁰(E(n))→C is surjective after trivializing the twist, as all summands of E(n) have nonnegative degrees. If its source has dimension greater than r, any nonzero return map produces a nonzero singular endomorphism. Thus for a brick of dimension greater than r and n≥1 we must have n+q+1≤⌊rd/h⌋. Its size is at most r(n+q+1)≤(q+1)r³/h. The first term H⁰(E) has size at most (q+1)r and h≤r². This proves the bound for all preprojectives. For preinjectives use Eᵛ(q−1) with twist m−q. Its splitting degrees again lie in [−1,q] and its independent-fibre Hom dimension over the opposite algebra is h. Regular indecomposables of quasi-length greater than one acquire a nonzero nilpotent endomorphism by restriction to the local thickening, since E has positive rank. The quasi-simples have dimension r after applying G. An additive functor can have a brick as the image of a direct sum only if a summand already has that brick as its image. This exhausts the inputs.

For a split basic A, the bound on the twist can be refined at the source of a test. If the projective cover of the general C has multiplicities t_j and d_j=−deg e_jE(−q) for the primitive idempotents, one may use Σ_j t_j d_j in place of rd. Indeed a projective presentation computes H as the kernel between the evaluations of two projectives on E(−q); the first term has degree −Σ_j t_j d_j, and the image again has no positive-degree summand. These inequalities concern ordinary Hom of the modules, so the relation ideal of A only affects the projective presentation.
