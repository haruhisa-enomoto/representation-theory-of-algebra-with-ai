# Simple quotients and the minimal morphism of a family of bricks

Date: 2026-11-28T00:46:39+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Let A be a finite-dimensional algebra over a field k and D=Hom_k(−,k), including on infinite-dimensional vector spaces. Write H_Y(T)=Hom_A(T,Y) on finite-dimensional left modules T. Given an infinite family of pairwise nonisomorphic finite bricks, choose a simple S which is a quotient of infinitely many, and choose epimorphisms f_i:B_i→S on that subfamily. Write I_i=im H_(f_i). Our question is which A-module records factorizations that persist when any finite collection of the brick sources is discarded.

## A minimal epimorphism for the whole family

For finite T put

    I(T) = ⋂_{J cofinite} Σ_{i∈J} f_i Hom_A(T,B_i)  ⊆ Hom_A(T,S).

More generally use any proper filter of sets J of indices such that the complement of the occurrences of each fixed source isoclass belongs to the filter. This allows different markings of one source. The formulas and conclusions below hold for this version. For each T the intersection equals a member of the directed decreasing family of subspaces because its ambient space is finite-dimensional.

**Theorem.** There is a unique up to isomorphism right minimal epimorphism a:X→S realizing I and right determined by all finite modules together. In other words a map from any module into S factors through a precisely when all its restrictions along maps from finite modules take values in I. Both X and ker a are pure-injective. X has no nonzero finite-dimensional direct summand, and no finite module right determines a. In addition X satisfies every coherent vanishing condition satisfied by all the B_i on a set in the filter.

Here is an explicit realization before taking the minimal summand. Put

    N = (∏ᵢ DBᵢ)/{(zᵢ) : zᵢ=0 on a set in the filter},
    j:DS → N,     s ↦ [(Dfᵢ(s))ᵢ].

The mark j is monic since each Df_i is. Then b=Dj:DN→S is epic and its kernel D(N/j(DS)) is pure-injective. Indeed the k-dual of any right module is pure-injective by tensor–Hom adjunction and exactness of vector-space duality. For every finite left T, tensoring with T commutes with the reduced product above. A finite presentation gives commutation with products, and filtered colimits commute with tensor. Hence, in the finite-dimensional space DS⊗_A T,

    ker(j⊗T) = ⋃_{J in the filter} ⋂_{i∈J} ker(Dfᵢ⊗T).

Taking annihilators gives exactly I(T), since the annihilator of an intersection of subspaces in a finite-dimensional space is the sum of their annihilators. Thus im H_b=I on all finite tests. For any map g:Y→S with this image containment, the pullback of b along g is a pure epimorphism since every map from a finitely presented module to Y lifts. It splits because its kernel is pure-injective. This proves the factorization assertion for b even when Y is infinite.

Apply Krause's minimal-morphism theorem with the set of all finite modules and the subfunctor I. The minimal map a and b factor through each other. Right minimality splits X off DN and gives a decomposition of b as a on X and zero on a complement. Thus X and ker a are direct summands of the pure-injectives DN and ker b, respectively. The pullback argument is the one in Auslander's Philadelphia notes, Proposition 10.2, p. 59 in the Benson retyping. Auslander's original argument and [Krause, Theorem 1.1 and the minimal decomposition, arXiv:1403.6039v2](https://arxiv.org/abs/1403.6039v2).

To exclude finite summands, fix an indecomposable finite T and a left radical approximation u:T→E, a left almost split map if T is noninjective and T→T/soc T if it is injective. Once occurrences of T itself are discarded, every map T→B_i factors through u. It follows that I(T)=I(E)u. Indeed the corresponding equality holds for every remaining sum of images, and a set in the filter attains the minimum subspace in Hom(E,S). Suppose T were a summand of X. Its component g=a|_T then has the form h u with h∈I(E). Lift h to a map v:E→X. Replacing the inclusion of T in X by vu and keeping the identity on its complement gives an endomorphism fixing a. Its diagonal component on T is noninvertible, since u is not a split monomorphism, and the other column is the identity on the complement. This contradicts right minimality. Also I(P)=Hom(P,S) for the projective cover P of S, so I is nonzero. A finitely generated I would be the image of a finite morphism. On removing redundant summands that morphism is right minimal and its finite-dimensional kernel is pure-injective. By uniqueness it would give finite X. Finally a finite determiner for a would realize I by a finite morphism by the ordinary Auslander bijection, again impossible.

For the vanishing assertion, take a coherent covariant test F with presentation Hom(V,−)→Hom(U,−)→F→0 for a finite morphism u:U→V. Then F(DN)=D ker(N⊗_A u). On each DB_i the tensor kernel is D F(B_i). Exactness of reduced products and finite presentation give

    F(DN) ≅ D (reduced product of D F(Bᵢ)).

In particular F(DN)=0 exactly when F(B_i)=0 on a set in the filter. Its summand X inherits every such vanishing. For the cofinite filter this places X in the intersection of the definable closures of all cofinite subfamilies. This argument uses no countability or field-of-definition hypothesis.

## What the minimal map is for a rational family

Assume k algebraically closed. Let B_t be a family of finite left modules on a cofinite open of the affine line, given by rational matrices regular there. Suppose its generic module G over K=k(t), restricted to A, has End_A(G)=K acting by scalars and finite K-dimension. Choose a simple quotient q:G→S_K as an A_K-module. Such a quotient exists since the simples of A_K are scalar extensions from k. Shrink the open to specialize q to epimorphisms f_t:B_t→S. For every infinite subset of closed parameters the cofinite construction above has minimal map

    b: G ⊗_K D_k K → S,       g ⊗ ℓ ↦ (1_S ⊗ ℓ)q(g).

Indeed set L=Hom_K(G,K), a right module, and restrict the K-dual of q to j:DS→L. Then b=Dj under D_k L≅G⊗_K D_k K, so its source and kernel are both pure-injective. For a finite T, let V=Hom_A(T,S) and consider the K-subspace q Hom_(A_K)(T_K,G) of V⊗K. Its contractions by all ℓ∈D_k K span precisely im H_b(T), by finite presentation of T and the above formula for b. This subspace of V is characterized by its k-linear annihilators. A functional on V kills the generic K-subspace exactly when it kills f_t Hom_A(T,B_t) at all but finitely many chosen parameters. To see this choose a basis of the generic kernel of the module-map equations by minors. Its rational entries specialize to a basis outside finitely many scalars, and a nonzero rational function has only finitely many zeros. Thus the image is the stated intersection of sums.

It remains to check minimality. The source is a direct sum of copies of G. A map G→G^(J) has only finitely many nonzero coordinates, since a nonzero coordinate is an invertible scalar and hence does not kill a chosen nonzero element. Thus maps G→G⊗_K D_k K correspond exactly to ℓ∈D_k K. Their composites into S are the contractions of q, and q is surjective, so a zero composite implies ℓ=0. It follows that Hom_A(G,ker b)=0. Even an arbitrary endomorphism of the whole source fixing b must therefore be the identity. In particular the displayed b is already right minimal. Over a countable algebraically closed k the number of copies of G in it is the continuum. Indeed K is countable of countably infinite k-dimension, and D_k K has cardinality continuum and therefore continuum K-dimension.

Every E-infinite algebra over k has such a rational family with pairwise Hom-orthogonal stable brick fibres by the [two-brick embedding theorem](2026-11-28-000955-two-bricks-detect-e-infinitude-by-pullback-of-extensions.md). Thus one can always use an ordinary simple target and recover a k(t)-generic brick as an actual summand of the minimal map. Conversely, even an arbitrary nonzero endofinite summand of a minimal source from an escaping family of finite bricks implies E-infinitude. It belongs to the definable closure of every cofinite subfamily by the vanishing calculation. An indecomposable summand of the nonzero endofinite module is an endofinite point of the brick boundary, by the decomposition of endofinite modules and isolation of finite points. Apply [the brick boundary criterion](2026-11-27-210742-torsion-pair-cores-at-the-boundary-of-finite-bricks.md).

## Two outcomes at the same simple

On the three-arrow Kronecker quiver take S at the source. The family (k,k;1,t,0) has the asserted scalar endomorphism field at its generic module (K,K;1,t,0), since the centralizer on K of multiplication by t consists of K. The minimal map over S is the evaluation just computed. Now take the increasing preprojective bricks on that same quiver and choose any epimorphisms from them to S, omitting the sink simple. Every coherent test eventually zero on those preprojectives must vanish at their minimal source and all its summands. The computed ordered Grothendieck group of their definable tail, ℤ[(3+√5)/2] with its real order, has no nonzero positive integer-valued additive function. Hence no choice of these quotients or escaping subsequence gives a nonzero endofinite summand. [The wild Kronecker preprojective calculation](2026-11-27-063452-coherent-ranks-and-nonrealizable-limits-of-endofinite-wild-kronecker-bricks.md).

This supplies an obstruction to a proposed general proof. Convergence to a non-finitely-determined morphism always occurs. Whether its minimal source has an endofinite summand can change while both A and S stay fixed.

## Canonical implications

Extend the single-representable result of Claim 224 by the common construction for arbitrary families and the criterion by endofinite summands. The preceding chain and antichain descriptions still give information about the individual morphisms.
