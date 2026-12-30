# Finitistic dimensions under radical reduction and all ordered PBW colours

Date: 2026-12-12T09:12:07+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

The [ordered quadratic PBW class](2026-12-02-043700-ordered-quadratic-pbw-algebras-with-at-most-four-arrow-colours.md) satisfies Gorenstein symmetry over **every field, for any finite number of colours**. In fact both big finitistic dimensions have explicit bounds even without a finite regular side. One can work directly with a cut in the ordered normal form. No condition on the ranks of the interchange maps is needed.

## Reduction along a subalgebra

Let A be a finite-dimensional algebra, R a unital subalgebra, J=rad R. Assume

* A is projective as a left R-module,
* JA is a two-sided ideal.

Write S=A/JA. For either the big or little left finitistic projective dimension f, one has

    f(A) ≤ f(R)+f(S).

For the right bound reverse the hypotheses, using the ideal AJ. Neither embedding of S nor flatness on the unused side is needed.

Indeed AJ⊂JA implies (JA)ⁿ⊂JⁿA, so JA lies in rad A. A minimal resolution by projective left A-modules restricts to a projective left R-resolution. If X has finite A-projective dimension, put b=pd_R X, which is finite. After b syzygies over A, the resulting module Y is R-projective by dimension shifting. Its minimal A-projective resolution splits as a resolution of R-modules. Reducing it by S⊗_A− is the same on underlying groups as applying (R/J)⊗_R−. Therefore it is still exact and is a projective resolution of Y/JY over S. It stays minimal because the differentials take values in the radical, and no nonzero projective term dies since JA is nilpotent. This proves, for X nonzero,

    pd_A X = pd_R X + pd_S(Y/JY).

This proof works also for arbitrary modules. Finite-dimensional algebras have projective covers for arbitrary modules, for instance by lifting a basis over the semisimple quotient to a sum of indecomposable projectives. Nilpotence of the radical gives surjectivity and the cover property.

## Ordered products

For example suppose R and S contain a common semisimple subalgebra K mapping isomorphically to both semisimple quotients. Suppose both sit in A with common identity and multiplication identifies R⊗_K S with A as a vector space. Assume the two subspaces

    (rad R) S,    R (rad S)

are ideals in A. The first is exactly (rad R) A, with quotient S, and the second is A (rad S), with quotient R. Indeed R⊗_K S already gives the two module structures for left R and right S, and K splits both radicals. Semisimplicity of K gives the required projectivities. The same-side finitistic dimensions of A are therefore at most the sum of those of the factors. The same rule applies iteratively to an ordered list of factors with these properties at each cut. If just the first ideal condition is known, the left bound still holds. Similarly the second suffices for the right bound.

For a split basic quadratic PBW path algebra A, write K for the vertex algebra, r for the number of vertices, and Vᵢ for the space of arrows of colour i. Assume precisely the earlier ordered-word conditions. Normal paths are all composable paths with strictly increasing colours. Monochrome products are zero, and out-of-order adjacent colours reduce to linear combinations with the same endpoints and the two colours exchanged. Put Rᵢ=K⊕Vᵢ, with radical Vᵢ and Vᵢ²=0. At every cut the left and right sets of colours generate subalgebras of the same kind, with multiplication giving their ordered tensor product over K by the normal basis. The paths containing any colour from the first set span an ideal by multidegree preservation, as do the paths containing any colour from the second. These are exactly the two radical ideals in the preceding argument.

For each side and each choice of the big or little convention the bound is consequently

    f(A) ≤ ∑ᵢ f(Rᵢ) ≤ m(r−1),

where m is the number of colours. The last estimate holds for every radical-square-zero algebra with r simple types. The first syzygy is semisimple. If h simple types have finite projective dimension, any one of them has projective dimension at most h−1, since successive simple constituents in its minimal syzygies have strictly decreasing finite projective dimensions. For h=0 every module of finite projective dimension is projective. For 0<h<r the first syzygy therefore gives the bound h. When h=r, the radical filtration of each module gives the bound r−1 outright. Arbitrary direct sums preserve each of the asserted uniform bounds.

If the finite regular side is the right, all left injectives in a minimal coresolution of the left regular module have finite projective dimension, by duality. Every successive cosyzygy thus has finite projective dimension. If the d-th step, d≥1, of this coresolution has nonzero cosyzygy X, then Extᵈ_A(X,A) is nonzero by the identity of X and dimension shifting. A lift through the preceding injective would split its essential kernel inclusion. Hence d≤pd X and the left bound forces termination. Reverse sides for the other implication. This proves symmetry and bounds the common finite dimension by m(r−1).

For just the finiteness conclusion one could also successively remove the final colour. Its paths span a square-zero ideal projective on the left over the preceding algebra. The [one-sided square-zero bound](../../gorenstein-symmetry-proof/notes/2026-12-05-092619-finitistic-dimension-and-tor-for-a-square-zero-ideal-with-one-flat-side.md) then gives the right little finitistic bound, and deleting the first colour gives the left one. The radical reduction instead takes arbitrary cuts, treats larger factors and bounds both big dimensions.
