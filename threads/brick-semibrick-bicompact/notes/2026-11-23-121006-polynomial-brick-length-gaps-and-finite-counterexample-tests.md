# Polynomial gaps in brick lengths and finite tests for rank-three counterexamples

Date: 2026-11-23T12:10:06+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check pending.

Let A be a basic algebra of dimension d over an algebraically closed field, with n ≥ 2 simples. Length is composition length, equal here to vector-space dimension. Write ‖ ‖ for the integer one-norm. A wall brick is the brick labelling a mutation of basic two-term silting objects.

**Theorem 1.** For every integer L ≥ 1, if A has any brick longer than L, it has a wall brick B with

    L < length(B) ≤ d L^(n−1).

In particular, in rank three, existence of a brick of any size above a prescribed threshold is decidable for an effectively presented multiplication table (for instance over the algebraic closure of a finitely generated field with exact arithmetic) by testing ordinary module varieties through dimension dL². A second finite test in Theorem 3 allows the algebra itself to vary.

## The wall brick belonging to one summand

Write a basic two-term silting complex as T = ⊕ Uᵢ in degrees −1 and 0. In the basis of indecomposable projectives let G have columns g(Uᵢ) and let C = G⁻ᵀ. The i-th column of C is ±dim Bᵢ. The corresponding simple Xᵢ of the silting heart is Bᵢ or Bᵢ[1], respectively, and dim Hom(Uⱼ,Xᵢ) = δᵢⱼ. The Bᵢ are the mutation wall labels. These facts use the ordinary dimension-vector pairing for split basic algebras. [Fu, two-term hearts and c-vectors](https://arxiv.org/abs/1404.4260), [Treffinger, bricks and c-vectors](https://arxiv.org/abs/1711.01152).

We claim that each label satisfies

    length(Bᵢ) ≤ d ‖g(Uᵢ)‖.                                         (1)

For a positive label, Bᵢ belongs to Fac H⁰(T). For any j, Hom(Uⱼ,Bᵢ) identifies with Hom(H⁰(Uⱼ),Bᵢ), by taking chain maps from the projective complex to the stalk module. In an epimorphism from copies of H⁰(T) onto Bᵢ, all components except those from H⁰(Uᵢ) vanish, and these remaining components are scalar multiples of a single map. This map is surjective.

For a negative label, Bᵢ belongs to Sub H⁻¹(νT), where ν is Nakayama duality on projectives. This is the torsion-free half of the support τ-tilting torsion pair: H⁻¹(νT) consists of the Auslander–Reiten translates and the injectives from shifted projective summands. Duality gives

    D Hom(Uⱼ,Bᵢ[1]) = Hom(Bᵢ[1],νUⱼ) = Hom(Bᵢ,H⁻¹(νUⱼ)).

The second equality follows by taking chain maps into the two-term injective complex. The components of an embedding into copies of H⁻¹(νT) therefore give a single injection into H⁻¹(νUᵢ). [Adachi–Iyama–Reiten, support τ-tilting torsion pairs](https://arxiv.org/abs/1210.1036v4).

In a minimal two-term presilting complex, no indecomposable projective occurs in both degrees: its identity component would survive modulo the radical in Hom(U,U[1]). Thus the number of summands in the two terms is exactly ‖g(U)‖. Each indecomposable projective and each indecomposable injective has dimension at most d. The surjection and injection just proved imply (1).

## First passage to a long label

Call a chamber short if all its wall labels have length at most L. For any such chamber every g-column has norm at most L^(n−1). Indeed, the entries of the i-th g-column are, up to sign, the maximal minors of C with column i removed. In summing the absolute values of their determinant expansions, each monomial with pairwise distinct row indices occurs at most once. The product of the one-norms of the other n−1 columns bounds this sum. Unimodularity gives the assertion.

On mutation at index k the wall opposite k stays in place and its primitive c-normal changes sign. This also follows by dualizing the exchange relation g′ₖ = −gₖ + Σⱼ≠ₖ aⱼgⱼ. All summands Uⱼ for j ≠ k stay in place. Although their labels can change, (1) bounds each new label by d L^(n−1). Consequently every neighbor of a short chamber has all labels at most d L^(n−1).

The standard chamber is short. If A is brick-finite, its mutation graph is connected, and every brick occurs as a wall label, by the finite torsion lattice brick labelling. If A is brick-infinite, the mutation component of the standard chamber is infinite: a finite component would exhaust the graph by Adachi–Iyama–Reiten and imply brick-finiteness by Demonet–Iyama–Jasso. Only finitely many chambers can be short, since there are finitely many possible integer matrices C, the matrix G is determined by C, and g-vectors determine the summands. Thus in either case the hypothesis gives a path from the standard chamber to a chamber with a long label. The first such chamber proves Theorem 1. The argument in the infinite case also gives unbounded wall-brick lengths. [Adachi–Iyama–Reiten, finite-component and g-vector theorems](https://arxiv.org/abs/1210.1036v4), [Demonet–Iyama–Jasso, brick correspondence](https://arxiv.org/abs/1503.00285v6), [finite wall-brick surjectivity](2026-11-22-125001-single-brick-dij-bijection-grothendieck-cancellativity-and-algebra-operations.md).

In rank three the number of short chambers is at most [2(binomial(L+3,3)−1)]³, by sign coherence of the c-columns. One can alternatively search just this finite portion of the standard mutation component and its immediate neighbors.

**Theorem 2 (g-vector version).** If A has an indecomposable two-term presilting g-vector of norm greater than t ≥ 1, it has one of norm in (t, t+(n−1)dt³]. Start at the standard chamber and stop at the first mutation leaving the bound t on its columns. Such a path exists by completion, connectivity in the finite case, and the infinite-component argument above in the infinite case. Each of the n−1 unchanged summands occurs at most dt² times in the middle term of the exchange triangle: a minimal left or right approximation is a summand of the approximation obtained from bases of the relevant Hom spaces. The chain map spaces between the two complexes have dimension at most dt² by counting their projective summands degree by degree. Taking g-vectors in the exchange triangle gives the stated upper bound.

## A decision procedure for a finite level

**Theorem 3.** Fix rank three. Define P(d,t), for d ≥ 3 and t ≥ 1, by the following finite conditions on a common algebra law of dimension d over some algebraically closed field:

1. Every integral projective class g with ‖g‖ ≤ t lies in the two-term silting fan.
2. There is an ordinary brick of length strictly greater than t and at most dt².

P is uniformly decidable. A counterexample to Demonet in dimension d over some algebraically closed field exists if and only if P(d,t) holds for every t. Both assertions also hold if the characteristic is specified in advance, including characteristic zero.

Here is an algorithm to evaluate P.

1. Enumerate the finitely many block dimensions of the radical J with three labelled idempotents and total algebra dimension d. In bases for these blocks, write down the structure constants for multiplication in J compatible with the idempotents, associativity equations and all equations J^d = 0. Adjoining the three labelled idempotents gives all split basic laws in these charts.
2. For every nonzero g in the ball, form P⁻ and P⁺ from its negative and positive parts. Introduce an arbitrary differential f in Hom(P⁻,P⁺). Require surjectivity of (a,b) ↦ bf−fa from End(P⁻) ⊕ End(P⁺) to Hom(P⁻,P⁺). This cokernel is Hom in the homotopy category from the complex to its shift. Thus the condition exhibits a presilting complex of class g. Conversely an integral point of a chamber is a nonnegative *integral* combination of its generators by unimodularity; its minimal presilting representative has precisely the prescribed terms. This proves the coverage test.
3. Enumerate triples of nonnegative vertex dimensions of total size in (t,dt²]. Write the module equations in matrices for the radical basis with the labelled idempotents acting by projections. Require the endomorphism equations on the block-diagonal matrices to have kernel of dimension one. Scalars always belong to the kernel, so this is a maximal-rank test. Each rank condition above is a finite disjunction of nonzero minors. Rank zero requires no inequality. Adjoin an inverse variable for a chosen nonzero minor.
4. For each choice evaluate the resulting finite list of polynomial equations over the prime field by Gröbner bases. If the characteristic is free, test first over the rationals. When the ideal there is the unit ideal, clear denominators in an identity representing 1 to obtain a nonzero integer N in the original ideal. Only primes dividing N can contribute, and there are finitely many to check. A proper ideal over the rationals already gives a geometric point in characteristic zero.

When characteristic is free, every affirmative finite level also has a certificate over a finite field. Indeed the equations, with the inverse variables, give a nonempty finite-type scheme over the integers, which has a closed point with finite residue field. One can enumerate such a point after the decision. A certificate consists of the common multiplication table, one differential for each required g, and one module with scalar centralizer. Verification uses exact field arithmetic. No algebra is required to recur at the next level.

For the equivalence in Theorem 3, a counterexample supplies every P(d,t) by unbounded wall-brick lengths and Theorem 1. Conversely, on the space of geometric laws the length-window test is equivalent by Theorem 1 to existence of *any* brick longer than t. Hence the loci described by the two conditions decrease as t grows. If none is empty, first-order compactness gives a single algebraically closed field and a single multiplication table meeting them all. In detail, choose one of the finitely many labelled charts occurring for arbitrarily large t. Name its structure constants in the language of fields, impose the chart equations and all the finite-level formulas on these constants. Every finite subsystem is realized at the greatest of its levels in this chart, or at a larger level. Compactness supplies a model. Specifying a characteristic adds its field axioms throughout. All integral classes of the resulting algebra are covered, and it has bricks of unbounded length. This proves the converse. For characteristic zero the limit algebra can also be taken over ℂ: the finitely many structure constants generate a field of finite transcendence degree over ℚ, all finite-level conditions descend to its algebraic closure by the Nullstellensatz, and this closure embeds into ℂ.

## What can halt

For a fixed d, evaluate P(d,1), P(d,2), … and stop at the first false value. This halts exactly when dimension d has no counterexample. Its output t certifies for *every* law of that dimension that either an integral class of norm at most t is missing or every brick has length at most t. In the latter case the algebra is brick-finite by the infinite-component argument. That is a uniform, verifiable cutoff even when all characteristics are considered at once.

In the positive direction, a sufficient construction is a fixed d and a proof producing finite-field certificates for all t. Compactness then proves actual existence even if the tables and prime characteristics vary. For a characteristic-zero counterexample it suffices to produce certificates at primes p > t for every t: every finite set of characteristic-zero axioms can then be imposed in the compactness argument. Conversely, a characteristic-zero solution at a finite level spreads to all sufficiently large primes, since the image of its finite-type chart in Spec ℤ is constructible and contains the generic point.

The unconditional global criterion is ∃d ≥ 3 ∀t ≥ 1 P(d,t), with a decidable matrix. In particular, access to the ordinary halting oracle suffices for a positive search: query the fixed-d procedure successively at d = 3, 4, … and stop at the first d where the oracle reports divergence. Without an oracle the universal quantifier prevents this construction alone from giving a positive halting criterion. The argument gives neither an impossibility result for that task nor a counterexample.

## The first exact cutoffs

The least false level t is 1, 2 and 3 in algebra dimensions 3, 4 and 5, respectively, in every characteristic. These are computations by proof.

In dimension 3 the algebra is semisimple. In dimensions 4 and 5 the radical J has dimension at most two. If J² ≠ 0, its dimension and that of J/J² must both be one. Lift a homogeneous arrow spanning J/J². Its square spans J²/J³ = J², so it is a loop. The algebra is the product of a local algebra of dimension three and two fields. Its only bricks are simple: for a nonsimple indecomposable over a local algebra the top-to-simple-to-socle composite gives a noninvertible nonzero endomorphism.

Suppose J² = 0. For a nonsimple brick the top and radical have disjoint vertex supports, since any common simple yields a nonzero noninvertible top-to-socle endomorphism. All effective arrows on this module therefore go from its top vertices to its radical vertices. There are at most two such arrows. If there is no parallel pair, the effective quiver is a union of paths of type A of at most three vertices. Each indecomposable has dimensions at most one at every vertex, hence length at most three (at most two if dim J = 1). If two parallel arrows between distinct vertices occur, both span the radical in dimension five. The algebra is Kronecker times a field. The presentation between the corresponding projectives with one copy at each endpoint has a two-dimensional differential space and scalar endpoint actions. Its tangent map has rank at most one, so a weight of norm two is missing.

These bounds show that the stated cutoffs give false levels. To see sharpness in dimension four, take the path algebra of a single edge and an isolated vertex. The edge gives a brick of length two. In dimension five take the path algebra of the fork 1 ← 2 → 3. Its representation with both maps equal to the identity on k is a brick of length three. Both algebras are of Dynkin type with all integral classes covered, so they pass every smaller positive level.

## Canonical implications

Theorem 1 supplies a computable upper endpoint for the brick-length interval relative to any given lower threshold, refining the family bounds in [brick-conjectures Claim 6](../../brick-conjectures/CLAIMS.md#6-brick-finiteness-in-families-and-uniform-bounds). Theorem 3 makes failure of Demonet in a fixed algebra dimension equivalent to the survival of explicit, decidable finite levels. It complements the [geometric generic-component test](2026-11-22-100531-generic-algebras-and-uniform-missing-weights.md).
