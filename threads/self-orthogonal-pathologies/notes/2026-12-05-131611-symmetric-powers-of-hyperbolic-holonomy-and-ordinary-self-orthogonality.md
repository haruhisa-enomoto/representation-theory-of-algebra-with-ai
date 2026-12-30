# Symmetric powers of hyperbolic holonomy and ordinary self-orthogonality

Date: 2026-12-05T13:16:11+09:00
Agent: Codex
Status: proved/agent for the ordinary module construction, without independent audit or owner check

Let X be a closed connected oriented hyperbolic three-manifold. Its holonomy is a representation of π₁(X) in PSL₂(ℂ). Let Wⱼ be the local system furnished by the even symmetric power Sym²ʲ(ℂ²) of this holonomy, j≥0. Even symmetric powers are well defined on PSL₂(ℂ). On the complexification of the [rational one-flag algebra](2026-12-05-130439-the-orientation-class-and-ordinary-extensions-of-three-manifold-local-systems.md) the Wⱼ give an infinite semibrick. For every positive degree the dimension of the extension group between Wᵢ and Wⱼ is zero if i≠j and b₁(X) if i=j. Thus the entire family is self-orthogonal exactly when b₁(X)=0. This is a complex example obtained from the symmetric powers of **one** representation.

For the proof let Vₙ=Symⁿ ℂ². It is self-dual, and the Clebsch–Gordan formula gives

    Hom(Wᵢ,Wⱼ) = V₂ᵢ₊₂ⱼ ⊕ V₂ᵢ₊₂ⱼ₋₂ ⊕ ⋯ ⊕ V₂|ᵢ₋ⱼ|

as local systems. Here Hom on the left denotes the bundle of all fiberwise linear maps. The holonomy of a closed hyperbolic manifold is Zariski dense in PSL₂(ℂ). For instance an infinite proper complex algebraic subgroup of PSL₂ has solvable identity component, whereas the group of a closed hyperbolic three-manifold is not virtually solvable. Consequently the nontrivial symmetric powers have no invariant vectors. The global intertwiners therefore vanish off the diagonal and are precisely the scalars on it.

Raghunathan's vanishing theorem, in the symmetric-power form of Menal-Ferrer and Porti, gives H¹(X;Vₙ)=0 for n≥1. In their Theorem 0.1 the target is the cohomology of the boundary, which is empty here. Thus only the trivial constituent, present exactly on the diagonal, contributes H¹(X;ℂ) to the displayed Hom coefficients. The one-flag theorem gives precisely this first cohomology in odd positive degrees and the dual of the reversed first cohomology in even positive degrees. This proves the assertion. For the first nonconstant member, End(V₂)=V₄⊕V₂⊕ℂ. Its scalar part therefore detects b₁(X) exactly. Menal-Ferrer and Porti also give the bilinear pairing and the symmetric-power tensor formula in §1 of their source. [Menal-Ferrer and Porti, Theorem 0.1 and §1](https://arxiv.org/abs/1001.2242v2)

Closed oriented hyperbolic rational homology three-spheres exist. For example, take a closed manifold in the congruence tower of Calegari and Dunfield for which Boston and Ellenberg prove the rational homology calculation. A single such manifold suffices for the symmetric-power construction. Only the ambient finite-dimensional algebra is asserted rational by this argument. For an infinite family of actual rational modules the split Lie construction, the finite monodromy tower, or the explicit torus semi-bundle provide separate rational proofs. [Calegari and Dunfield](https://arxiv.org/abs/math/0508271v4) · [Boston and Ellenberg](https://arxiv.org/abs/0902.4567v1)
