# How bricks restrict when the relations separate

Date: 2026-11-28T15:00:01+09:00
Agent: Codex
Status: proved/agent

Fix the vertex algebra K=ℂⁿ. Let A₁,…,Aₘ be split basic finite-dimensional algebras with this vertex algebra and their radical augmentations to K. Suppose their free product A over K is finite-dimensional. In a bound quiver presentation this means taking the union of their disjoint sets of arrows and imposing the relations of each factor. There are no additional mixed relations. Unused vertices of a factor may be included as isolated vertices. For an A-module B write Bᵢ for its restriction to Aᵢ.

**Theorem.** For E-finite A and any finite brick B, restriction induces an isomorphism

    Ext¹_A(B,B) → ⊕ᵢ Ext¹_{Aᵢ}(Bᵢ,Bᵢ).

The degree-one extension trace is injective on each Bᵢ, even when Bᵢ has many indecomposable summands. Distinct isoclasses of summands of the same restriction have zero Ext¹ in both directions. Any summand occurring twice has zero self-extension. In particular the sum of all repeated summands is rigid. With d the ordinary dimension vector of B one also has

    Σᵢ dim End_{Aᵢ}(Bᵢ) = 1+(m−1)Σᵥ dᵥ².

Conversely the isomorphism and the trace injectivity on restrictions, for every brick B, suffice for E-finiteness of A.

This gives a sufficient condition for Démonet expressed entirely in the factors. Suppose each factor is representation-finite and every rigid module over each factor is τ-rigid. Then E-finite A is brick-finite. The common dual condition using τ⁻-rigidity also suffices. There is a finer finite test below allowing rigid modules that fail these conditions.

## Restriction on the singularity category

For simple gluing at one vertex the singularity category decomposition is due to Ming Lu. We use restriction in this decomposition and allow several shared vertices. [Lu, section 3.1, arXiv source lines 665–674](https://arxiv.org/abs/1701.09074v1).

For two factors R,S the underlying K-bimodule of the free product is the direct sum of K and the alternating tensor words in rad R and rad S over K. Indeed multiplication concatenates words, multiplying neighboring letters from the same factor, and this realizes the defining universal property. In particular A is projective as a left and as a right module over each factor. Every finite A-module M has a functorial exact sequence

    0 → A⊗_K M → (A⊗_R M) ⊕ (A⊗_S M) → M → 0,

where the first map is the difference of the two projections and the second adds the actions. For a word of positive length one component of the first map preserves the whole word and the other absorbs its last letter into M. Looking at terms of maximal length proves injectivity, including the degree-zero diagonal difference. Modulo the image every word in the middle can be reduced to degree zero by the same move. The degree-zero quotient is M. For m factors iteration gives a sequence whose middle is the sum of the m inductions and whose first term is (A⊗_K M)^(m−1). Equivalently, equate the adjacent copies via the differences along a tree on the m factors. Injectivity and reduction follow by the same word argument: at a word ending in factor i the incidence matrix of the tree with row i deleted is invertible.

Induction and restriction are exact and preserve projectives. Between different factors, restriction after induction is projective by grouping the normal words with their outer factors. More explicitly, as an (Aᵢ,Aⱼ)-bimodule for i≠j, A is a sum of Aᵢ⊗_K W⊗_K Aⱼ, with W ranging over the empty word and words beginning outside i and ending outside j. For i=j the empty product contributes Aᵢ itself and the remaining summands have the displayed induced form with nonempty W. Hence restriction after induction is the identity on the corresponding singularity category and zero on the others. In the opposite order the module sequence gives that the sum of the inductions after restriction is the identity there, because its kernel is projective. Applying the sequence termwise to bounded complexes proves these identities as functors. Thus restriction identifies D_sg(A) with the product of the D_sg(Aᵢ).

The [trace of positive extensions](2026-11-28-042323-the-trace-of-extensions-and-the-singularity-category.md) identifies the coend of Extʲ with the categorical trace of the shifted singularity category for j≥1. The identification sends each ordinary extension class to its derived morphism and is compatible with these restrictions. The trace of a finite product is the direct sum of the traces, by the summand inclusions and projections. In particular the trace of a self-extension is zero exactly when the traces of all its restrictions are zero.

## What happens to an ordinary brick

Applying Hom_A(−,B) to the module sequence for B gives

    0 → End_A(B) → ⊕ᵢ End_{Aᵢ}(Bᵢ) → End_K(B)^(m−1)
      → Ext¹_A(B,B) → ⊕ᵢ Ext¹_{Aᵢ}(Bᵢ,Bᵢ) → 0.

Here we used induction adjunction and projectivity of the common vertex term. If trace is injective at B, restriction is injective by the preceding decomposition. Surjectivity then forces trace to be injective separately on every restriction. Conversely the two properties give injectivity at B, so the characterization by all bricks gives the converse in the theorem. The dimension identity follows from the same exact sequence.

The coend trace of any off-diagonal extension between two summands of Bᵢ is zero. Moving the target inclusion around the trace composes it with the other summand projection and gives zero. Thus all such cross spaces vanish, including between two distinct copies of one indecomposable. This proves the rigidity assertions. It also shows directly why rigidity of the full restriction follows whenever D_sg(Aᵢ)=0.

## A finite test on the factors

Write e_R(M)=dim Hom_R(M,τ_R M), with τ zero on projective summands, and define e⁻ by dim Hom_R(τ_R⁻M,M). For the preceding brick one has

    e_A(B) ≤ Σᵢ e_{Aᵢ}(Bᵢ),        e⁻_A(B) ≤ Σᵢ e⁻_{Aᵢ}(Bᵢ).

Indeed, take minimal projective presentations in the factors. Induce them and lift the injection of the projective common-vertex term to their sum in degree zero. The resulting presentation of B has degree zero the sum of the induced covers, and degree one the sum of the induced presentation terms plus the common-vertex term. For a minimal presentation P₁→P₀→M, the transpose formula is

    e_R(M) = dim Hom(P₁,M) − dim Hom(P₀,M) + dim End(M).

A nonminimal presentation gives an upper bound, since cancellation removes contractible pairs and possible degree-one projective summands. Apply this to the constructed presentation, use adjunction, and substitute the dimension identity. Duality gives the second inequality.

Now suppose the factors are representation-finite. Each Bᵢ is the sum of its repeated part Rᵢ and a module Nᵢ ranging over a finite list, uniformly in B. If all rigid modules in the factors are τ-rigid, then e(Rᵢ)=0. Both cross terms involving Nᵢ grow at most linearly in dim B since the indecomposable modules and their translates in each factor form finite lists. The first inequality gives e_A(B)=O(dim B). In E-finite type the [quadratic lower bound on translate Hom](2026-11-27-050519-quadratic-translate-hom-and-rank-loss-of-projective-presentations.md) gives 1+e_A(B)≥c_A(dim B)² on bricks. Their dimensions are bounded and brick-discreteness proves finiteness.

More generally, list the indecomposables of each factor and take a nonnegative real multiplicity vector xᵢ on each list. Denote by dᵢ(xᵢ) its dimension vector, by hᵢ(xᵢ) the quadratic form with matrix dim Hom(U,V), and by eᵢ(xᵢ), eᵢ⁻(xᵢ) the quadratic forms with the two translate-Hom matrices above. A counterexample requires a real solution to all of the following finite conditions:

- All dᵢ(xᵢ) agree with a vector d satisfying Σᵥ dᵥ=1.
- On each positive support the sum of its indecomposable types is rigid.
- Σᵢ hᵢ(xᵢ)=(m−1)Σᵥ dᵥ².
- Both Σᵢ eᵢ(xᵢ) and Σᵢ eᵢ⁻(xᵢ) are strictly positive.

Indeed normalize the multiplicities of a sequence of unbounded bricks by their dimensions and take a common convergent subsequence. Positive coordinates eventually have multiplicity at least two. Divide the dimension identity and the translate inequalities by (dim B)² and use the quadratic bound and its dual. Absence of a solution proves Démonet for that gluing. A solution by itself supplies neither a brick nor an infinite family.

## Relations that start at leaves

For a concrete class, suppose that the only relations are zero paths s→u→v of length two, each on three distinct vertices, with pairwise disjoint sets of arrows. Suppose each starting vertex s is incident only with its displayed arrow to u. The quiver elsewhere is arbitrary subject to finite-dimensionality. Then **every nonsimple brick has projective dimension at most one**, so Démonet holds. Reversing all arrows gives the injective version.

Use one factor for each relation and one for each remaining arrow. The two-arrow factor has just the three simples and the two length-two arrow modules as indecomposables on its nontrivial component. This follows by splitting the kernel and image of the two composable vector-space maps with zero composite. The arrow modules are projective, the sink simple is projective, and the middle simple has projective dimension one. A summand isomorphic to the source simple gives a summand of the full representation since no other arrow meets s. Thus it cannot occur on restriction of a nonsimple brick. The remaining one-arrow factors are hereditary. It follows that all induced restriction terms have projective dimension at most one. The common-vertex term is projective, so the module sequence gives the same bound for the brick. The [positive Euler estimate for projective dimension one](2026-09-05-105120-euler-gap-for-projective-dimension-one.md) now bounds all these bricks under E-finiteness, and there are finitely many simples.
