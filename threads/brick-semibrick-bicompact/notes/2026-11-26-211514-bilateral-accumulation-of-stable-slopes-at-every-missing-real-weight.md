# Stable slopes on a line through a missing weight

Date: 2026-11-26T21:15:14+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Let A be a finite-dimensional algebra over any field. Identify real projective weights with real linear functionals on composition classes using the projective-module pairing. This identification preserves the rational structure since the pairing on projectives and simples is diagonal with positive integral entries. Fix any linear functional r strictly positive on all simples, for instance composition length. For a real weight θ put μ(M)=θ(M)/r(M) for nonzero finite modules. A module is slope-stable if every proper nonzero submodule has strictly smaller slope. Let S be the set of distinct slopes of stable modules, counting a slope just once.

**Theorem.** The derived set of S (the set of accumulation points of distinct slopes) is exactly the set of t for which θ−tr lies outside the two-term silting fan. At every such t there are distinct stable slopes tending to t from below and from above.

Consequently, if A is brick-infinite, for every fixed positive r there is one real θ and a sequence of slope-stable bricks on each side of zero, with slopes tending to zero. Their lengths tend to infinity. For every N a rational numerator can be chosen retaining at least N distinct stable slopes on each side. If A is E-finite and r is rational, each individual rational numerator gives only finitely many slopes. Thus a counterexample would exhibit pointwise finiteness and unbounded counts for the same denominator. The stable modules supplied by the real numerator need not have equal slope or equal class.

## A gap gives a chamber

Shift θ by a multiple of r so the slope under consideration is zero. Suppose an open interval (a,b) contains no stable slope. In a finite-length module category, every module has a Harder–Narasimhan filtration for μ, and each semistable factor is filtered by stable modules of the same slope. Indeed the finite list of submodule classes gives a submodule of greatest slope and, among those, greatest length. Its quotient has strictly smaller maximal slope, by additivity and maximal length. Repeat and refine equal-slope factors by induction on length.

Fix t in (a,b). The torsion pair formed by the factors of slope >t and those of slope <t is independent of t in that interval. Write its sides as T and F. Closure under quotients and subobjects respectively follows from the slope filtration, or from the numerical torsion-pair definitions. Every nonzero object of T, hence each of its nonzero quotients, has slope at least b. Every nonzero object of F, including each of its nonzero submodules, has slope at most a. These uniform margins imply that θ−tr is interior to the complement of the closure of all semistability walls. Indeed perturb it by a functional η with |η(Sᵢ)|/r(Sᵢ) < min(b−t,t−a) on every ordinary simple. All nonzero objects of T still have strictly positive weight and all nonzero objects of F strictly negative weight. A nonzero semistable object for this perturbed weight could have no nonzero torsion submodule and, lying in F, could not have weight zero.

By Asai's chamber theorem the connected segment with a<t<b therefore lies in a single maximal silting chamber. Its finite endpoints lie in the corresponding closed silting cone. In particular a gap on just one side of zero already puts θ in the fan. This argument uses an open neighborhood in the full weight space, since pointwise absence of a semistable at an irrational weight alone would not give a chamber. [Asai, chamber theorem, version 2, source lines 2245–2259](https://arxiv.org/abs/1905.02180v2).

## A covered weight gives two gaps

If θ is in the relative interior of the cone of a two-term presilting U, the strict numerical torsion and torsion-free classes are Fac H⁰(U) and Sub H⁻¹(νU), respectively. The strict torsion condition tests positivity on all nonzero quotients. The dual condition tests negativity on all nonzero submodules. [Asai, numerical torsion pairs of a presilting object, §3](https://arxiv.org/abs/1905.02180v2).

A slope-stable module X of positive slope belongs to this strict torsion class. Among the nonzero quotients of the fixed generator H⁰(U) there are only finitely many composition vectors, all of strictly positive slope. Their minimum c is positive if the generator is nonzero. Every quotient of a finite sum of this generator is filtered by quotients of individual copies, by taking successive images of partial sums. Its slope is a weighted average, hence at least c. If the generator vanishes there are no positive stable slopes. Dually, by intersecting with partial sums in a power of H⁻¹(νU), all negative stable slopes are at most −c′ for some c′>0. These are the claimed gaps. Replacing θ by θ−tr shifts S by −t and proves the theorem.

## Real and rational numerators

A finite-dimensional algebra over a field has complete real fan exactly when it is τ-tilting finite, equivalently brick-finite. Thus every brick-infinite algebra supplies a missing real θ. The two sequences above have lengths tending to infinity after choosing distinct slopes, since only finitely many classes have bounded length. For finitely many selected modules, strict stability and the strict ordering of their slopes persist near θ: only finitely many submodule classes are involved. The neighborhood contains a rational θ′, which may also be positively scaled to an integral weight while preserving the slope order and signs. [Aoki–Higashitani–Iyama–Kase–Mizuno, version 4, source lines 1649–1662, citing Asai's Theorem 4.7](https://arxiv.org/abs/2203.15213v4); [Demonet–Iyama–Jasso, Theorem 4.2](https://arxiv.org/abs/1503.00285v6).

Finally take rational r>0. In an E-finite algebra the plane spanned by r and any rational θ has a finite cover by silting cones, by the [positive-plane proof](2026-11-10-235550-rational-planes-and-zero-dimensional-missing-directions.md) and its [arbitrary-field bisection input](2026-11-22-090115-arbitrary-field-rank-two-bisection-and-bilateral-wall-bending.md). In particular the line θ−tr meets no missing point. All slopes lie between the minimum and maximum of θ(Sᵢ)/r(Sᵢ), so an infinite set of slopes would have an accumulation point on that line. Conversely, a missing rational θ gives an infinite set of slopes by the theorem. We have proved, for fixed positive rational r,

- E-finiteness is equivalent to finiteness of S for each rational θ.
- Brick-finiteness is equivalent to a uniform finite bound on |S| over rational θ. It is also equivalent to finiteness of S for every real θ.

The common real slope function strengthens the varying-weight conclusion of [Pfeifer, Stable Brauer–Thrall I](https://arxiv.org/abs/2308.09576v1). An accumulation sequence of different slopes does not yet give the infinitely many bricks at a single integral King weight needed for the general conjecture.
