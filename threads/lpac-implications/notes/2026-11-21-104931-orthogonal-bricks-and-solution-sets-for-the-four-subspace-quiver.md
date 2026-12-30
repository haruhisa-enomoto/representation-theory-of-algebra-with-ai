# Orthogonal bricks and solution sets for the four-subspace quiver

Date: 2026-11-21T10:49:31+09:00
Agent: Codex
Status: proved/agent for the module statements and their transfer. Independent checking and literature priority are pending.

## Problem and representation-theoretic statements

Adámek–Rosický, Problem 6, asks whether a full subcategory C of a locally λ-presentable category closed under λ-directed colimits is cone-reflective. Here λ is an infinite regular cardinal. Cone-reflectivity means that, for each X, there is a set of maps X → Cᵢ into C such that every map from X to any member of C factors through one of them. This is a solution set at X. The book gives the affirmative direction under Vopěnka's principle (VP) by Corollary 6.7, even without colimit closure. Hirata's notebook obtains the converse for λ=ℵ₀ in graphs. Under failure of VP there is a rigid proper class of graphs with no maps between distinct members. Its isomorphism closure is closed under directed colimits because each diagram is isomorphic to a constant diagram. Maps from the empty graph to these graphs admit no solution set. The exact strength is full VP. [Book, p. 296](https://doi.org/10.1017/CBO9780511600579.011) · [LPAC, Chapter 6](https://doi.org/10.1017/CBO9780511600579.009) · [Notebook, Problem 6](https://github.com/kengohirata/LPAC-Open-Problems/blob/1956b6797ce592bca2a19c8272027c94cccec563/No.6/README.md)

**Theorem.** Fix any field k. Let A=kQ for the quiver with arrows i → 0 for 1≤i≤4. This is the nine-dimensional hereditary path algebra of affine type D₄. Work in all representations. Let S be the one-dimensional simple projective at 0. Each of the following assertions is equivalent to VP, with the usual class conventions for this principle.

1. Every full, isomorphism-closed additive subcategory of Mod A closed under directed colimits has a solution set at S.
2. Every class of pairwise Hom-orthogonal, pairwise nonisomorphic A-modules with endomorphism algebra k is a set up to isomorphism.

Under failure of VP, (1) fails for a full semisimple abelian subcategory closed under all small colimits, kernels and direct summands in Mod A. Its objects are the set-indexed direct sums of the bricks witnessing the failure of (2). The construction is at the level of arbitrary-dimensional modules.

## From the graphs to the modules

By Göbel–Przeździecki, Corollary 4.14, graphs admit a functor to k-vector spaces equipped with four distinguished subspaces such that the space of morphisms between two images is naturally the free k-space on the graph homomorphisms. The basis vector of a map is its image under the functor. An object consisting of four subspaces of V gives a quiver representation by placing V at 0, the subspaces at the leaves, and their inclusions on the arrows. This passage is fully faithful, since a map at 0 determines the maps on the leaves by restriction. [Göbel–Przeździecki, Theorem 3.16 and Corollary 4.14](https://arxiv.org/pdf/1305.3458v1)

Assume VP fails. Apply this composite to a rigid proper class of graphs, using the graph characterization of VP. Each resulting module B has End(B)=k, and Hom(B,B')=0 whenever the graphs differ. The modules are nonzero and pairwise nonisomorphic. Their central spaces are nonzero because their leaf maps are inclusions. Thus Hom(S,B) ≅ B(0) is nonzero for every one of them. [Graph formulation of VP](https://arxiv.org/abs/1909.09333v1)

## The additive subcategory and its closure

For any class of pairwise Hom-orthogonal k-bricks B, take C to consist of all representations isomorphic to set-indexed direct sums of them. We check its closure even though its bricks need not be finitely generated.

Fix a brick B and write a target as a direct sum of individual copies of bricks. The coordinates of a map out of B vanish at all other types. At each copy of B the coordinate is a scalar multiple of the identity under the chosen identification. Evaluating at a single nonzero element of B shows that only finitely many of these scalars are nonzero. Consequently a morphism between sums is a family, one per brick type, of ordinary linear maps between its multiplicity spaces. In particular C is equivalent to the category of families of k-spaces indexed by the brick types with set-sized support. The realization functor takes such a family (U_B) to the direct sum of B ⊗ₖ U_B.

Kernels and cokernels in Mod A agree with the same operations on multiplicity spaces. Indeed, tensoring a vector space over k with B is exact at every quiver vertex, and direct sums are exact. Coproducts agree as well. This proves closure under all small colimits by the coproduct and cokernel formula, in particular under directed colimits with arbitrary transition maps. It gives closure under summands and proves that C is abelian with every internal short exact sequence split. Semisimplicity refers to the exact sequences in C. No ambient extension-closure assumption is used.

For a set of maps S → Cᵢ, choose a direct-sum description of each target. Only a set of brick types occurs in all these descriptions together. Choose an omitted brick B. Then Hom(Cᵢ,B)=0 for every i. Since Hom(S,B) is nonzero, any nonzero map S → B fails to factor through the family. This disproves (1).

## The converse

Under VP, LPAC Corollary 6.7 supplies solution sets in every full subcategory of the locally presentable category Mod A, so (1) follows. It also rules out a proper class as in (2): apply it to the full subcategory of representatives of that class, with the regular module A as source. Every nonzero B receives a nonzero map A → B. Orthogonality forces each type B to occur among the targets of a solution set. This proves (2) irrespective of the dimension at the central vertex. Together the two directions give the claimed equivalences. Relative to consistency of ZFC with VP these are independence statements, also for k=ℂ.

## Why a set of maps matters

Over ℂ there is an elementary ZFC example with a countable solution family at S and no single left approximation there. In the four-subspace quiver use the bricks Bₙ with central space ℂ² and four lines spanned respectively by e₁, e₂, e₁+e₂, and e₁+n e₂ for integers n≥2. Preserving the first three forces any map to act by a scalar; the fourth forces that scalar to vanish between distinct parameters. Take C to consist of direct sums of copies of these bricks. A map from S into any such sum is supported on finitely many copies, so there is always a nonzero map from S to a brick of another parameter that does not factor through it. For each finite parameter set F take the map into the sum over n in F of two copies of Bₙ that uses the vectors e₁,e₂ in those two copies. Every map from S into C factors through one of these maps, by expressing the finitely many nonzero coordinates in the basis e₁,e₂. These finite sets give a countable solution family. Failure of every set-sized family in the theorem is a strictly stronger obstruction.

## Canonical implications

The full strength of VP is already attained at one one-dimensional simple projective in a fixed tame hereditary module category. Existence of a proper class of pairwise Hom-orthogonal k-bricks for this algebra is equivalent to failure of VP.
