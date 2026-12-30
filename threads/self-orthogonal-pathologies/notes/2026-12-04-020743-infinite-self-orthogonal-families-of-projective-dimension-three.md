# An infinite self-orthogonal family of projective dimension three

Date: 2026-12-04T02:07:43+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

**Theorem (SOP-001).** There is a finite-dimensional complex algebra A of global dimension at most six and a positive integer c with mutually self-orthogonal indecomposable right modules Mₙ of dimension cn and projective dimension exactly three, for every n≥1. In particular the bound on the number of summands fails in projective dimension three, and this is the least possible projective dimension. The theorem also gives an infinite mutually presilting family of four-term projective complexes, one term beyond the three-term summand bound.

We change the levels and the window in the finite ordinary realization of the sl₂ family. Write T for its two-vertex dg quiver and Zₙ for its strict diagrams, with the n-dimensional simple at both vertices. These are pairwise distinct, have local derived endomorphism rings and have zero mutual positive derived Hom. [Construction of T and Zₙ](2026-12-04-005911-linear-growth-from-truncated-lie-cochains.md#a-triangular-dg-algebra-with-vanishing-positive-extensions)

## Weights on the generators

Use the following names for generators of T. On either diagonal there are x of degree zero and r of degree −1. On each of the two branches of the one-form resolutions there is a crossing generator p₀ of degree zero, one pₓ of degree −1 for each x, and one pᵣ of degree −2 for each r. The shifted dual resolution contributes crossing generators cᵣ of degree 1, cₓ of degree zero and c₀ of degree −1. Every crossing goes from the first vertex to the second.

Here are the differential properties we use. The diagonal relation differential uses only x's. The differential of pₓ uses p₀ and x. Each word in d pᵣ contains either p₀ with at most one r, or pₓ with degree-zero letters. This follows by differentiating the quadratic-linear diagonal relations. On the twisted side f(r) is a sum of words each with exactly one r and otherwise x's. In the flipped dual, cᵣ is closed, d cₓ uses cᵣ and degree-zero diagonal letters, and d c₀ uses cₓ with x or cᵣ with r, as well as the two initial p₀ generators from the cone map. Thus the differential of a generator of nonnegative degree uses only nonnegative degrees, and every word in the differential of a negative-degree generator contains at most one negative-degree letter. No differential word contains a pᵣ. A word containing a c can occur only in the differential of a c and contains just one such crossing.

Give each generator g a weight in ℕ³. Choose positive integers j(g) in differential order, each strictly larger than the sum of the j's in every word of dg. Fix R greater than all these integers. Set

    w(g) = (j(g) + R·1_{|g|<0},  1_{g is pᵣ},  1_{g is a c}).

The weight of each differential word is bounded coordinatewise by w(g) and is strictly smaller in the first coordinate. Take S to be the union of the boxes [0,w(g)] in ℕ³. It is a finite order ideal. No point has first coordinate ≥2R or has both final coordinates positive. A word of total weight in S therefore contains at most one negative-degree generator. If it contains a pᵣ, no level at or beyond its endpoint in S can have its third coordinate positive.

## Diagrams on the finite level set

Use the level construction over S. Its base B is one incidence category of S at each vertex of T. Over an interval α≤β the base transition is unique and the structure maps of a constant diagram are identities. For each generator g from v to v′ put a copy at each source (v,α) with target (v′,α+w(g)) in S. Require commutation with base transitions and fill out each differential word to w(g) by its terminal base transition. The resulting finite dg category E has a basis of words in the original generators followed by a base transition. The order-ideal condition puts every intermediate level in S. Equivalently its graded algebra is the tensor algebra over B of the bimodules having a copy of the field from (v,α) to (v′,β) for β≥α+w(g), with the indicated transition actions. The finite one-form resolution from the linear-growth proof applies with this base. [Level resolution and minimality](2026-12-04-005911-linear-growth-from-truncated-lie-cochains.md#a-finite-directed-dg-quiver)

In detail the base restriction of a constant diagram is projective, generated at level zero. Tensoring it with the bimodule for g gives a base projective generated at w(g). The relative one-form sequence resolves the constant diagram by the semi-free dg module Lₙ with generators

- at (v,0) in degree 0, one for each basis vector of Zₙ(v);
- at (v′,w(g)) in degree |g|−1, one for each basis vector at the source of g.

Its underlying graded module is free on these projective generators. Its generator differential strictly increases level in its coefficients, since each differential word had smaller numeric weight. Applying Hom into another constant diagram gives the original one-form Hom complex, with every base transition acting as identity. Hence the Lₙ inherit the derived Hom calculation. Modulo the nilpotent ideal increasing level their differential is zero, so none has a nonzero contractible strict summand. Their local derived endomorphism rings then imply strict indecomposability, as in the cited proof. Their underlying graded dimensions are n times those of L₁.

## A window with three-step projective resolutions

Ordinary diagrams for strict dg modules have vertices (p,h), where p=(v,α) is a horizontal vertex and h is the cohomological degree. A homogeneous horizontal word of degree d changes h by d. The extra differential arrow increases h by one, squares to zero and satisfies Leibniz. At each p let m(p) and l(p) be the largest and smallest degrees in L₁(p). Every horizontal vertex is occupied, by the base transition on the initial generator. Define

    u(p) = max { m(q) − deg W : W is a horizontal basis path from p to q }.

Identity paths are allowed. The same supports work for every n. Along a horizontal path W from p to q of degree d we have u(q)≤u(p)+d, by concatenation. Also l(q)≤l(p)+d: the lowest-degree basis vector at p is a word on a free generator of L₁, and its concatenation with W is a basis vector of L₁ at q. Both inequalities hold for the differential arrow of degree one at a fixed p. Thus the finite window l(p)≤h≤u(p) is convex. Points above its upper edge are closed under successors, and points at or above its lower edge are closed under successors. The window contains every Lₙ. Its ordinary algebra A has acyclic quiver, since a sufficiently large positive multiple of the sum of the horizontal level coordinates plus h strictly increases along every nonidentity arrow. Use the opposite if needed for right modules.

We bound u(p) at the displayed generators of Lₙ. All their degrees are at most zero. The only positive-degree letter is cᵣ, and a path can cross at most once. Hence m(q)≤1 everywhere, and m(q)≤0 if the third coordinate of q is zero. A path containing pᵣ has degree at least −2 and ends at third coordinate zero. All other paths have degree at least −1 since only one negative-degree letter can occur. Consequently u(p)≤2 everywhere. When the first coordinate at p is at least R, future paths contain no negative-degree letter, so u(p)≤1 there. If in addition its second coordinate is one, the third coordinate stays zero and u(p)≤0.

For each projective generator at (p,h₀) this gives

    u(p)−h₀ ≤ 3.

Indeed h₀≥−1 for the initial and nonnegative-letter generators. A degree −1 letter gives h₀=−2 at first coordinate at least R. A degree −2 letter is pᵣ and gives h₀=−3 at first coordinate at least R and second coordinate one.

In the full ordinary category the projective disk resolution of Lₙ has in term j a sum of representable disks on its graded projective generators translated from (p,h₀) to (p,h₀+j). This follows by splicing the contractible disk onto the dg module with kernel its downward cohomological shift. The disk is freely generated by the indicated underlying graded projectives. All these generators start above the lower edge. Restriction to the window is exact, takes each full projective to the window projective at its generator or to zero above the upper edge, and preserves its Hom into supported diagrams. The displayed bound kills every term j≥4. Positive ordinary Ext between the Lₙ agrees with positive dg Hom up to homotopy by the same disk resolution. Thus their ordinary modules have projective dimension at most three and all positive mutual Ext vanish. Their Hom and strict indecomposability are preserved by the window.

For any pᵣ choose p at its target level w(pᵣ). The simple at (p,0) lies in the window, by the initial generator and its base transition there. In Hom from Lₙ to that simple the cochain differential is zero: the simple has zero differential and all coefficients on the generator differentials strictly increase horizontal level. The generators in degree −3 at p give nonzero third cohomology. The disk comparison applies also with this simple as target. This proves pd Lₙ=3 for every n. The known bound for projective dimension at most two gives sharpness. [Low projective dimension](../../boundedness-counterexample/CLAIMS.md#85-independence-for-self-orthogonal-modules-of-projective-dimension-at-most-two) · [Three consecutive terms](2026-12-04-002823-three-term-presilting-and-one-sided-approximations.md#three-consecutive-projective-terms)

## Bound on global dimension

For any p in the horizontal category choose a word on a generator of L₁ giving its smallest degree l(p). The inequality for u along that word implies u(p)−l(p)≤3. More generally for every horizontal path from p to q of degree d,

    u(q) − (h+d) ≤ 3     whenever h≥l(p).

We bound the projective dimension of the ordinary simple at (p,h). The base B has a projective resolution of each vertex simple of length at most two. In fact S is an order ideal in the product of a finite chain with the three-point poset having incomparable points (1,0),(0,1) above (0,0). The two incidence algebras of the factors are hereditary. Tensor their vertex-simple resolutions over the field and restrict to the order ideal. Restriction sends projectives to the corresponding projectives or zero, and each generator appearing is a base successor of the original vertex.

For the dg category B with zero differential, combine this horizontal resolution with the disk resolution of a stalk over the field. Its jth vertical term is a projective disk generated j degrees above the stalk. The total tensor resolution is exact by Künneth, and its degree is the horizontal resolution degree plus j. Induction from B to E is exact and takes these projectives to projectives. Indeed, in each row at a terminal level β, a normal word of weight w supplies a right base representable on the levels ≤β−w when β≥w. Thus E is graded-projective on the tensoring side. The underlying graded induction preserves exactness, and the disk adjunction gives preservation of projectives.

Finally the simple inflated to E has the exact relative one-form presentation in the abelian category of dg diagrams. The middle term is induced from its base restriction. Its kernel has a finite filtration by generator order, with successive quotients induced from the bimodule for one letter g tensored with the base simple. This is the usual kernel of the action E⊗_B M→M for a tensor algebra, with derivative differential. On its filtration quotients the attaching terms from dg disappear. For the simple at (v,α,h) the base tensor for g is a stalk at the target (v′,α+w(g),h+|g|), or zero. Indeed the contravariant base representable at β−w(g) evaluates that simple. This proves the assertions about both the filtration and its generators without using a resolution of the dg simple in place of an abelian resolution.

Induce the base-stalk resolutions for the middle term and these filtration quotients and restrict to the window. Their disk generators occur at q reached by a base path or by one g and a base path, in vertical degree h+d+j for d the path degree. They start at or above the lower edge. Terms with j≥4 are zero by the inequality above. Thus all these induced pieces have projective dimension at most 2+3=5 after restriction. Extensions preserve the upper bound for the kernel, and the one-form presentation adds at most one to the projective dimension of the simple. All simples have projective dimension at most six, proving the global bound.

## Canonical implications

SOP-001 has a negative answer to Boundedness and an affirmative answer to an infinite family at projective dimension three. The remaining ambient global-dimension threshold is between three and six inclusive. Four terms are sharp for the existence of an infinite family of mutually presilting projective complexes over some algebra. The ambient global-dimension-two question of SOP-003 remains open.
