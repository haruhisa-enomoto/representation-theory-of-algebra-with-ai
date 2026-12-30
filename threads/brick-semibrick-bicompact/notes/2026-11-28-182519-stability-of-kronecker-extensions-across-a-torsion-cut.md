# Stability of Kronecker extensions across a torsion cut

Date: 2026-11-28T18:25:19+09:00
Agent: Codex
Status: proved/agent

Work in finite-dimensional modules over a basic algebra over ℂ. A real weight θ is additive on exact sequences. Write T̄ for the modules all of whose quotients have nonnegative weight, F̄ for those all of whose submodules have nonpositive weight, and t for the strict positive quotient condition on nonzero quotients. The pair (t,F̄) is a torsion pair and T̄∩F̄ is the abelian category of θ-semistable modules.

Fix bricks U,D and a weight satisfying

    θ(U)<0<θ(D),
    θ(Q)>0 for every nonzero proper quotient Q of U,
    θ(L)<0 for every nonzero proper submodule L of D.                 (1)

Then U belongs to the strict negative submodule class and D to t. In particular Hom(D,U)=0. Every nonzero U→F with F in F̄ is injective and every nonzero T→D with T in T̄ is surjective. Maps U→D are allowed.

## A full functor on the semistable category

Choose independent classes ξ₁,…,ξₑ in Ext¹(D,U). For the quiver with e arrows from a source to a sink, let Φ send Z=(V,W;aᵢ:V→W) to the extension of D⊗V by U⊗W of class Σξᵢ⊗aᵢ. Choosing linear extension cocycles gives an exact faithful functor, with the prescribed maps at the two ends. Its induced weight on the quiver is (θ(D),θ(U)). The extension construction also occurs for coherent sheaves. [Faenzi–Pons-Llopis, arXiv:1504.03819v4, source lines 983–1101](https://arxiv.org/abs/1504.03819v4).

Suppose that for each F in F̄, independent maps U→F embed the corresponding direct sum of copies of U. Suppose dually that for each T in T̄, independent maps T→D give a surjection onto the corresponding sum of copies of D.

**Theorem.** The functor Φ preserves and reflects semistability and stability. It is fully faithful on the semistable category for the induced weight. Every subobject of an image in the ambient semistable category comes from a quiver subrepresentation.

Indeed take Y⊂ΦZ with Y in T̄ and ΦZ/Y in F̄. The assumption applied to U⊗W→ΦZ/Y gives Y∩(U⊗W)=U⊗W′ for a vector subspace W′ of W, by factoring out the linear dependences among its components. The dual assertion for Y→D⊗V gives image D⊗V′. Over D⊗V′, and modulo U⊗W′, the given extension splits by the section supplied by Y. Its class in Ext¹(D,U)⊗Hom(V′,W/W′) vanishes, so every aᵢ sends V′ into W′. The section is unique because Hom(D,U)=0. Consequently Y is the actual image of Φ(V′,W′) as a submodule of ΦZ.

For a semistable Z apply this observation to the torsion radical t(ΦZ). A nonzero radical would give a positive-weight quiver subrepresentation. Thus ΦZ belongs to F̄ and its zero total weight gives semistability. Reflection follows by applying Φ to subrepresentations. For a semistable image, every ambient semistable subobject of the same slope has semistable quotient, so the observation applies once more. This proves the assertion about subobjects and both directions of stability. For fullness take the graph of an ambient morphism between two semistable images inside their direct sum. The graph and quotient are semistable, so the graph is internal. Its first projection becomes an isomorphism under Φ and was already an isomorphism by faithful exactness. Its second projection supplies the required quiver morphism.

## The imaginary cone gives a strict inequality

Suppose A is E-finite. The theorem applies at every weight satisfying (1) if U is rigid over A/ann U or every simple occurs at most twice in its socle, and D is rigid over A/ann D or every simple occurs at most twice in its top. This follows by applying the [intersection and evaluation theorem](2026-11-28-174649-intersections-of-copies-of-a-brick.md) in the two module categories. Set e=dim Ext¹(D,U) and λ=θ(D)/(−θ(U)). Under these hypotheses,

    e < λ + 1/λ.                                                      (2)

Here is the quiver calculation. At a positive rational ratio λ=r/s, use source dimension s, sink dimension r and weight (r,−s). Set q=s²+r²−esr. If q<0, or if q=0 with (s,r) primitive, there are infinitely many nonisomorphic stable representations of that vector. Indeed a destabilizing proper nonzero subrepresentation with dimensions (x,y) must have t=x/s>0 and u=y/r≤t with u<1. The incidence where the arrow maps carry fixed x- and y-planes into each other, allowing both planes to vary, has codimension at least

    ex(r−y)−x(s−x)−y(r−y)
      = −q t(1−u) + s²t(t−u) + r²(t−u)(1−u).

This is positive, also at q=0 since primitivity excludes t=u for a proper nonzero subvector. Thus stability is dense open. A stable orbit has dimension s²+r²−1, smaller than esr. Fullness and stability would now give infinitely many A-bricks of one vector.

The weights in (1) form an open convex set defined by finitely many strict linear inequalities on dimension vectors. The classes of U and D are linearly independent since their nonnegative vectors have opposite strict weights. The image of this weight set under λ therefore contains a neighborhood of each of its values. For e>2 any point with e≥λ+1/λ allows a nearby rational ratio with q<0. For e=2 the only offending value is λ=1, covered by the primitive null root. This proves (2).

There is a finite-dimensional separation certificate for the inequality throughout the weight set. Let Γ be the closed cone generated by −[U], [D], the proper nonzero quotient vectors of U and the negatives of the proper nonzero submodule vectors of D. If e≥2 and the set (1) is nonempty, put λ±=(e±√(e²−4))/2. Connectedness gives either λ>λ+ throughout or λ<λ− throughout. Equivalently, respectively,

    [D] + λ₊ [U] ∈ Γ,                 −([D] + λ₋ [U]) ∈ Γ.

The equivalences follow by duality of finitely generated cones and the strict positivity of the weights on every nonzero vector in Γ.

## Equal opposite weights need no hypothesis on multiple copies

Suppose (1) holds with θ(U)+θ(D)=0. Over any such algebra every nonsplit extension Z of D by U is θ-stable. A proper nonzero submodule mapping to a proper submodule of D has negative weight from its image and intersection with U, at least one being nonzero. For a submodule mapping onto D the intersection with U is nonzero by nonsplitting and proper by length. Its weight is strictly below θ(U) by the proper quotient condition, which again gives strict negativity.

Each isomorphism type of middle term occurs at only finitely many points of the projective space of extension classes. Indeed its locus is closed, by upper semicontinuity of Hom from the fixed stable module and stability of all fibers. A positive-dimensional locus would contain a projective integral curve. On its normalization the universal sequence has lower bundle U⊗O(1) and upper bundle D⊗O. One obtains this sequence using homogeneous linear coefficients on cocycle representatives. If every fiber is isomorphic to a fixed brick Z, the relative Hom from Z is a line bundle H by constant rank, and evaluation identifies the middle family with Z⊗H. Taking degrees at each vertex gives

    [Z] deg H = [U] deg O(1).

Pairing with θ contradicts θ(Z)=0, θ(U)<0 and positivity of the degree on that curve. In particular e≥2 produces infinitely many stable bricks of the same vector on any projective line of extension classes. Thus for E-finite A and arbitrary U,D satisfying (1), λ=1 forces e≤1, even when both bricks have self-extensions.

## Canonical implications

The two-term extension construction can recover an entire category of semistable representations inside an ordinary module category with nonzero reverse Hom. It gives the Kronecker root bound (2) for the indicated opposite relative simples at any strictly numerical cut. In a proposed counterexample, unbounded extension dimensions alone still allow ratios tending to zero or infinity.
