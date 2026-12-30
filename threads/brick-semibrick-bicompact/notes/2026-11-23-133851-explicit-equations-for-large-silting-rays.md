# Equations in the multiplication table for existence of a large silting ray

Date: 2026-11-23T13:38:51+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check pending.

Fix a labelled split basic rank-three algebra chart of total dimension d over ℤ. In a basis consisting of primitive idempotents and radical block bases, the variables x are the structure constants of radical multiplication. Write X for the scheme of laws. All assertions about points refer to their geometric fibres. The ray of an indecomposable two-term presilting object is represented by its primitive integral g-vector, with the one-norm as size.

**Theorem.** For every t ≥ 1 the locus of laws with at least one silting ray of size greater than t is a Zariski closed subset Zₜ of X. Set H = t + 2dt³. One can write equations defining Zₜ over ℤ, of degree in x at most

    (2H+1)³ (dH²+2).

The construction uses only matrix minors and polynomial coefficients. It gives a recursive system of integral polynomial identities in the multiplication table alone whose simultaneous vanishing is *equivalent* to geometric brick-infinitude.

## The two generic matrices

For a nonzero primitive g, form P⁻ and P⁺ from its negative and positive parts. The terms have disjoint projective supports. In the labelled Hom bases let f be the differential with independent variables y for all its entries and let N = dim Hom(P⁻,P⁺). Form the following two matrices:

    D_g(f) : (a,c) ↦ cf−fa,
    M_g(f) : (a,c) ↦ (cf−fa, τ(a,c)).

Their common source is End(P⁻) ⊕ End(P⁺). The three coordinates of τ are the positive-term minus negative-term traces on the tops at the three vertices. These have integer coefficients in the labelled coordinates. Entries of D are linear in y and degree at most one in x. For a fixed law, generic rank means rank over its residue field extended by the independent y variables.

Coverage of g is equivalent to generic rank D = N by the tangent criterion. When g is covered, the generic differential is presilting. Basic linear algebra gives

    rank M − N = dim τ(ker D).

By the trace formula this is the number of distinct indecomposable summand types. Since g is primitive, rank M ≤ N+1 holds at the generic point exactly when g itself is a silting ray. In particular there is no need to select a right inverse of D. [Trace formula in arbitrary characteristic](2026-11-23-130056-traces-of-presilting-summands-and-continued-fraction-certificates.md).

Let V_g be the closed set defined by *all y-coefficients* of all minors of order N+2 of M_g; an unavailable minor gives no equation. Each coefficient has degree at most N+2 in x. On the open locus covering g, membership in V_g means that g is a ray. Outside that open locus this interpretation of the individual V_g is unnecessary.

## Removing the coverage hypothesis

Take the union of V_g over primitive g with t < ‖g‖₁ ≤ H. A brick-finite algebra covers every integral weight. On such a law the union detects exactly a ray in this interval. For a brick-infinite algebra there are unboundedly many indecomposable presilting g-vectors. The first-passage bound for mutation gives a ray in the interval on *every* such algebra, whether or not it is E-finite; at that particular g, coverage is automatic. Applying first passage also in the brick-finite case proves that the union is exactly Zₜ.

There are at most (2H+1)³ terms in the union, each with N ≤ dH². To take the union over ℤ, use the product of the respective ideals, taking one coefficient generator from each factor for each product. This proves the degree bound and provides the equations. Empty lists and unit ideals have their usual meanings. [Silting-ray first passage](2026-11-23-121006-polynomial-brick-length-gaps-and-finite-counterexample-tests.md), [Demonet–Iyama–Jasso, finiteness equivalences](https://arxiv.org/abs/1503.00285v6).

In particular the nested closed sets Zₜ cut out the brick-infinite locus. Noetherianity implies eventual stabilization in each chart. Equality at a particular pair of consecutive stages does not certify eventual stabilization.

## A test without a prescribed sequence of rays

Write Uₜ for coverage of all nonzero weights of one-norm at most t. It is explicitly open, since at each g some y-coefficient of an N-minor of D must be nonzero. Zero-row targets impose no condition. The complement of Uₜ has defining equations of degree at most (2t+1)³dt² by taking a finite union in the same way. Thus for an arbitrary table, the conjunction of the following conditions characterizes a counterexample:

1. For every t, the table belongs to Uₜ.
2. For every t, the finite list of equations for Zₜ vanishes at the table.

The second assertion can be proved or tested as a polynomial identity without specifying which ray lies in any given interval. In particular it imposes no arithmetic condition on an accumulation direction. Uniformly in d and t, whether Uₜ ∩ Zₜ has a geometric point is decidable by ideal arithmetic. Nonemptiness at every t in a fixed d gives a counterexample by compactness, including when the tables vary. The infinite simultaneous identity and the infinite collection of open conditions still require justification before a positive search may halt.
