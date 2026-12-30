# The full regular category and the projective Kronecker pencil

Date: 2026-11-28T02:27:47+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Over an algebraically closed field, E-infinitude is equivalent to the existence of a k-linear fully faithful exact functor from the finite-dimensional k[t]-modules to mod A. One may use the entire category of finite regular Kronecker modules in place of the k[t]-modules. Both functors can be chosen to have fixed output dimension on the regular simples. Nevertheless, requiring an exact fully faithful functor on the precise source in Bongartz's theorem, the Kronecker modules without a simple injective summand, is already too strong. The obstruction occurs in the arrow into k[x]/(x⁴).

## Reindexing the homogeneous tubes

The [two-brick construction](2026-11-28-000955-two-bricks-detect-e-infinitude-by-pullback-of-extensions.md) embeds finite-dimensional modules over k[t,1/p] fully and exactly for some nonzero polynomial p. The finite-dimensional modules over k[t] split canonically as their primary summands, with zero Hom and Ext¹ between different summands. Choose a bijection from k to the nonzero locus of p, and on each primary summand translate the eigenvalue accordingly, preserving its nilpotent operator. This gives a k-linear exact equivalence of the two finite-dimensional module categories. For the whole regular category use P¹(k) for the set of indices, including a nilpotent operator in a local coordinate at infinity. Both index sets have the same cardinality as the nonempty affine open. The composite multiplies ordinary k[t]-module dimension, or the sum of the quasi-lengths in the regular category, by a common positive integer. Conversely the distinct simple images of any fully faithful functor on these categories form an infinite semibrick, which [implies E-infinitude](2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md). The reindexing establishes an abstract exact functor on finite modules. It does not give a polynomial family in the original parameter.

## The affine parameter of every varying brick family in the example

Let A be the quiver 1→2 with x⁴=0 at the loop on vertex 2. Retain R=k[x]/(x⁴) and T_λ=(span(1,x+λx³)⊂R). In any fixed dimension vector other than (2,4) there are only finitely many bricks. Indeed for a mixed brick V⊂W, with fixed Jordan profile of W and v=dim V, the integer q=dim End_R(W)−v(dim W−v) is zero or one by the [balanced-brick calculation](2026-11-28-022106-four-kronecker-bricks-without-a-fully-faithful-additive-image.md). If q=1, a brick orbit in the irreducible Grassmannian Gr(v,W) has its full dimension and is open, since the stabilizer has dimension one. There is at most one such orbit for each of the finitely many profiles. If q=0 all four block counts equal v/2. The only mixed bricks with that profile have v=2, W=R, and are exactly the T_λ.

Every algebraic family of T_λ over a reduced variety has a regular parameter function with values in A¹. To see this locally in the vector bundles at the two vertices, choose an R-generator of the target bundle by lifting a generating fibre vector and shrinking to where its first four powers under x give a frame (the vector itself and its images under x,x²,x³). Choose a local section of the source whose arrow image is a unit in this frame. Divide by that unit. Now the image plane contains 1, and locally one can choose its second section with zero constant coefficient and coefficient 1 at x. It is x+p x²+q′x³ for regular functions p,q′. The unique isoclass parameter is λ=q′−p² by the change of generator in the classification. It therefore agrees on overlaps as a regular function, since the base is reduced. In particular any family consisting of bricks of one dimension vector over an integral projective variety has constant isoclass. At (2,4) the parameter is a global regular function. At the other vectors the finitely many brick orbits all have the same dimension in the fixed representation variety, so each is open and closed relative to the brick locus.

## Adding two projectives forces algebraic dependence on the parameter

In the two-arrow Kronecker category let P₀ be the sink simple, P₁ the source projective, and Rₓ the regular simple at x∈P¹. The fibre sequences

    0 → P₀ → P₁ → Rₓ → 0

use every line in the two-dimensional space of maps P₀→P₁. Suppose a k-linear functor sends these sequences to short exact sequences and sends the Rₓ to pairwise nonisomorphic bricks. On P¹ the corresponding pencil gives a vector bundle map

    O(−1)⊗FP₀ → O⊗FP₁.

It is injective on every fibre. Its cokernel is locally free, with its induced A-action and fibres FRₓ. This would give a projective family of pairwise nonisomorphic bricks of a fixed dimension vector in the example, contrary to the preceding calculation. Thus even this collection of exact sequences is impossible there. In particular [Bongartz's restricted Kronecker source](https://arxiv.org/abs/1611.02017v5) cannot embed fully and exactly, because P₀,P₁ and all the displayed sequences belong to it. The example does admit a full exact family over the entire affine t-line with fibres T_λ by the explicit length-four construction.

## Canonical implications

The open set of regular parameters in the [simultaneous functor](2026-11-28-022408-a-kronecker-functor-full-on-both-transjective-components.md) cannot in general be replaced by P¹ while preserving the short exact Kronecker pencils. This is distinct from the [four-object additive obstruction](2026-11-28-022106-four-kronecker-bricks-without-a-fully-faithful-additive-image.md), which uses both vertex simples and needs no exact sequences.
