# Pure-injective summands and the finite part of a tilting completion

Date: 2026-12-04T14:24:52+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

Let A be a finite-dimensional algebra of finite global dimension over a field k. Let W be any self-orthogonal family of finite modules, B its positive right Ext-perpendicular in all modules, and T a tilting module for B. Write H for the finite-dimensional objects of Add(T). Equivalently, H is the finite part of the cotorsion kernel of B.

Every pure-injective object of Add(T) is Σ-pure-injective and a direct sum of at most countable-dimensional indecomposables. Here Σ-pure-injective means that every direct sum of copies is pure-injective. In particular this kernel contains no nonzero superdecomposable pure-injective module. If W is infinite or oversized and T is pure-injective, T contains a countably infinite-dimensional indecomposable summand.

If H has only finitely many indecomposable types, each tilting representative splits as a direct sum of copies of those finite modules and an object with no nonzero finite-dimensional summands. Every type in H occurs. For oversized W the latter object is nonzero. These conclusions apply in particular to each finite maximal oversized module constructed in [Claim 58](../CLAIMS.md#58-finite-maximal-self-orthogonal-modules-of-unbounded-excess).

## Pure-injective modules in the kernel

We first prove a general observation. Suppose a pure-injective module E is an internal direct sum of modules Eᵢ of at most countable k-dimension over a k-algebra. Each Eᵢ is pure-injective and therefore Σ-pure-injective. The countable-dimensional criterion is Prest's Corollary 4.4.10, recalled by Bennett-Tennenhaus and Crawley-Boevey at lines 84–90 of their versioned TeX source. We use the equivalent descending chain condition for positive primitive definable subgroups. These are projections of solution subspaces of finite systems of homogeneous linear equations over the algebra. They are preserved by maps and commute with direct sums. [Bennett-Tennenhaus and Crawley-Boevey](https://arxiv.org/abs/1705.10145v1)

If a descending chain P₁(E) ⊇ P₂(E) ⊇ ⋯ fails to stabilize, choose increasing indices mⱼ and pairwise different summands Eᵢⱼ with an element aⱼ in P_{mⱼ}(Eᵢⱼ) outside P_{mⱼ+1}(Eᵢⱼ). This is possible since the chain stabilizes on every finite sum of previously chosen summands and decreases strictly on E at arbitrarily late stages. The congruences

    x − (a₁ + ⋯ + aⱼ) ∈ P_{mⱼ+1}(E)      for every j

are finitely solvable by their partial sums. Pure-injectivity gives a common solution. Its projection to each Eᵢⱼ differs from aⱼ by an element of P_{mⱼ+1}(Eᵢⱼ), so all these projections are nonzero. This contradicts finite support in the direct sum. Thus E itself satisfies the descending chain condition and is Σ-pure-injective.

Apply this observation to objects of Add(T), which split into modules of at most countable k-dimension by [the countable tilting construction](2026-12-04-130212-countable-big-tilting-completions-and-pure-projectivity.md). Each Σ-pure-injective summand Eᵢ decomposes into indecomposables by the general decomposition theorem, recalled at line 118 of the cited source. If T itself is pure-injective, all members of this decomposition cannot be finite-dimensional for an infinite or oversized W, by the pure-projective obstruction in the countable tilting construction.

## Splitting off all finite summands when H has finite type

Every finite indecomposable U in Add(T) is a summand of T. Indeed a splitting U → T⁽ᴵ⁾ → U gives a finite sum of endomorphisms of U through individual copies of T, because U is finitely generated. The sum is the identity. Since End(U) is local, one term is a unit.

Choose a maximal family of finite indecomposable submodules of T whose sum is direct and every finite partial sum is a direct summand of T. Such a family exists by the union-of-chains condition. Its direct sum S is pure in T. A finite system with constants in S has all its constants in one finite partial sum, and projection onto that sum takes any solution in T to a solution in S.

Let N be the finite direct sum of representatives of the indecomposable types in H. The finite k-dimension of N gives the descending chain condition on its positive primitive subgroups, so N is Σ-pure-injective. The module S is a direct summand of a sum of copies of N and is therefore pure-injective. Hence T=S⊕V. Any finite indecomposable summand of V would enlarge the chosen family. Every finite indecomposable summand U of T must occur in S: the identity on U is a sum of terms through S and V, and localness forces a splitting into one of these two. A splitting into S factors through a finite partial sum. Thus the finite types occurring in S are exactly the types of H. If W is oversized, the pure-projective obstruction gives V≠0.

Finally, for W=add M and M maximal self-orthogonal among finite modules, H=add M. Indeed H is self-orthogonal and contains M, so each of its objects may be adjoined to M. For the finite maximal oversized modules this gives a nonzero complementary summand in every tilting representative, and any nonzero pure-injective summand of that complement contains a countably infinite-dimensional indecomposable. The existence of such an indecomposable for arbitrary representatives remains open.
