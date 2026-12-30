# Bounded finite tests and specializations in a torsion fiber

Date: 2026-11-28T11:35:39+09:00
Agent: Codex
Status: proved/agent

Let A be a basic finite-dimensional algebra over an algebraically closed field k. A torsion pair (t,f) in mod A determines the full subcategory D(t) of Mod A consisting of the H with Hom(t,H)=0=Hom(H,f). Its fiber Fib(t) consists of the torsion classes of Mod A restricting to t. Every finite submodule of an object of D(t) belongs to f and every finite quotient belongs to t. In particular D(t) contains no nonzero finite module. All Hom spaces below are ordinary module Hom unless a scalar extension is specified.

For T in t and F in f, let b(T,F) be the least total dimension of a nonzero finite X satisfying Hom(T,X)=0=Hom(X,F), with value infinity if there is no X. Put
[
  \mu(t)=\sup_{T\in t,\ F\in f} b(T,F).
]
Taking direct sums makes this a directed collection of tests.

**Theorem.** The minimum dimension of a nonzero member of D(t) over a commuting extension field K of k is μ(t), with the same convention at infinity. If d=μ(t) is finite, there is an irreducible family of d-dimensional bricks with generic member in D(t), and there are |k| pairwise Hom-orthogonal nonzero objects of D(t). Their generated torsion classes order-embed the power set of k in Fib(t). One may also vary the small torsion pair through a copy of this power set while retaining the very same generic member in all its cores.

## The generic module of least dimension

For total dimension at most d, use the finite disjoint union of the ordinary representation varieties for the nonzero dimension vectors in that range. Each test specifies an open subset by upper semicontinuity of the two finite-dimensional Hom spaces. If μ(t) ≤ d, there is an irreducible component meeting every test. Otherwise choose one missed test per component and take their direct sum to obtain an empty test. At its generic point, over its function field K, the universal representation G passes all tests. This gives the asserted ordinary Hom vanishings. Indeed Hom(T,G) is identified by adjunction with Hom over A_K from T_K. For the other direction both Hom over A from G to F and Hom over A_K from G to F_K vanish precisely when (D_k F) ⊗_A G is zero, by vector-space duality over k and K respectively. Conversely a member over an extension field of total dimension d gives a point in each of these opens. Every nonempty open in the representation variety contains a closed k-point. This proves the equality, including its infinite case.

Choose now d=μ(t)<∞ and a test (T₀,F₀) with b(T₀,F₀)=d. No smaller nonzero module passes it even after scalar extension, by the same open-set argument. For any two d-dimensional modules passing it over the same field, the image of a map passes it as a submodule of the target and a quotient of the source. Every nonzero map is thus invertible. Restrict the component above to a nonempty smooth affine open X passing this test. Each closed fiber Bₓ is a brick. Its torsion radical is either zero or the whole module: a proper nonzero torsion radical would pass the test since it is a submodule and belongs to t. Consequently Bₓ belongs to exactly one of t and f.

Both Hom(Bₓ,G) and Hom(G,Bₓ) vanish for every such x. A nonzero map after extension to K would identify G with (Bₓ)_K by minimality. Its restriction to A would then contain Bₓ as a direct summand, impossible in D(t). Use the preceding adjunction and tensor test to return to ordinary Hom. No orbit of a closed point is dense in the component: a dense orbit contains an open and would identify the geometric generic fiber with a constant Bₓ after field extension. The restriction of that scalar extension is a direct sum of copies of G, belongs to D(t), and cannot contain Bₓ as a summand. Thus X is positive-dimensional and closed orbit closures intersect X in proper closed subsets (here we take the closure of the orbit of each closed point in the original representation variety).

There are |k| pairwise nonisomorphic Bₓ. Indeed fewer than |k| proper closed subsets cannot cover the k-points of an irreducible affine variety of positive dimension. Finite Noether normalization reduces this to affine space, where induction on the dimension chooses a parallel hyperplane contained in none of the prescribed hypersurfaces and then a point on it. This works also for countable k, where only finitely many sets need to be avoided at each choice. Apply it successively to the orbit closures. The resulting fibers are mutually Hom-orthogonal.

## Specialization on the two sides of the torsion pair

At each selected smooth point x choose the discrete valuation ring Rₓ of K given by order in the maximal ideal of the regular local ring of X at x. Its associated graded ring is a polynomial ring, so the order is additive on products and extends to a discrete valuation on K. Write z for a uniformizer and κₓ for the residue field of Rₓ. The latter may be larger than k. The universal representation gives a lattice Lₓ with free vertex modules over Rₓ, fraction module G and reduction Bₓ ⊗ₖ κₓ. Set Pₓ=G/Lₓ. All layers of the z-adic filtration of Lₓ and of the ascending filtration of Pₓ by z⁻ⁿLₓ/Lₓ are direct sums of Bₓ over k. The former filtration is separated and the latter exhaustive. [Regular local rings, Lemma 10.106.1](https://stacks.math.columbia.edu/tag/00NN).

We claim that Lₓ belongs to D(t) exactly when Bₓ belongs to t, and Pₓ belongs to D(t) exactly when Bₓ belongs to f. For Lₓ the incoming condition follows from Lₓ ⊂ G. For every finite F in f the Rₓ-module (D_k F) ⊗_A Lₓ is finitely generated and reduces to ((D_k F) ⊗_A Bₓ) ⊗ₖ κₓ. Nakayama gives Hom(Lₓ,F)=0 if Bₓ belongs to t. Conversely Bₓ is a finite quotient of Lₓ. For Pₓ the outgoing condition follows from the quotient G → Pₓ. If Bₓ belongs to f, the layers have no incoming Hom from t, and any finite image is contained in a finite stage. Conversely Pₓ has Bₓ as a finite submodule.

For x and y with nonisomorphic closed fibers, Hom(Lₓ,Lᵧ)=0=Hom(Pₓ,Pᵧ). For the first equality the same Nakayama argument gives Hom(Lₓ,Bᵧ)=0. It also vanishes into direct sums of Bᵧ by projection onto coordinates, then into all Lᵧ/zⁿLᵧ by induction, and finally into Lᵧ by separation. For the second, Hom(Bₓ,Pᵧ)=0 by the filtration of Pᵧ and finite generation of Bₓ. This gives vanishing on every stage of Pₓ and hence on its union. One also has Hom(G,Lᵧ)=0=Hom(Pₓ,G), using orthogonality of the closed fibers to G and the same filtrations.

At least one of the two classes of closed fibers, those in t and those in f, has cardinal |k|. For that class take respectively all Lₓ or all Pₓ and denote them Hₓ. They are nonzero and pairwise Hom-orthogonal in D(t). For a subset S of the selected parameters, generate a large torsion class from t and the Hₓ for x in S. It lies in the fiber since all its generators belong to the torsion class {}^⊥f. An omitted Hᵧ receives no map from any generator, so is omitted from the generated torsion class as well. Each class is singly generated by the coproduct of a set of representatives of its indicated generators. This proves the power-set assertion. The two-arrow preinjective fiber in Claim 6 shows the cardinal lower bound is attained.

## Keeping a single generic module while varying the pair

Use all the selected nonisomorphic fibers. For a subset S let t_S be the small torsion class generated by all finite quotients of G and the Bₓ with x in S. Every generator has zero Hom into G: the finite quotients belong to the original t and the Bₓ were treated above. Thus Hom(t_S,G)=0. Every finite quotient of G belongs to t_S by construction, which gives the other orthogonality. An omitted Bᵧ receives no maps from the chosen Bₓ, and none from a finite quotient of G since Hom(G,Bᵧ)=0. Hence Bᵧ belongs to f_S, whereas all chosen Bₓ belong to t_S. This proves order reflection and keeps G in every D(t_S). The same lattices and quotients specialize on the respective sides for each of these pairs.

## Consequences for brick finiteness

E-infinitude is equivalent to the existence of some t with μ(t)<∞. One direction follows already from the fixed-dimensional orthogonal family just constructed. In the other direction the known one-parameter family in E-infinite type gives an infinite brick finite over its commuting endofield k(z); it belongs to the core of its finite left Hom perpendicular by Claim 2. Any counterexample to Démonet over k would have nonzero cores but μ(t)=∞ for *every* small torsion pair. Whether some bounded pair of tests exists in this uniform sense for every brick-infinite algebra remains open.

Also, when μ(t)<∞, t and f cannot both be respectively torsion-generated and torsion-free-generated by fewer than |k| finite modules. Indeed choose a closed point of X passing all tests given by these generators, by the same avoidance argument. Its closed fiber would be a nonzero finite member of D(t). For a finite field of definition this argument still concerns the algebraic closure k.

## Canonical implications

Claim 9 records the fixed-pair characterization, the two power-set embeddings and the exclusion of these pairs from the finite nontrivial fiber problem. The global criterion concerns existence of a pair; the stronger assertion at every nonzero core fails already at wild Kronecker boundary slopes.
