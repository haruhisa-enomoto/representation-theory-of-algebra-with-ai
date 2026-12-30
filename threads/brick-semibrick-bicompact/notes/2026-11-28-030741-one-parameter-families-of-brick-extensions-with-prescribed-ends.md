# One-parameter families of brick extensions with prescribed ends

Date: 2026-11-28T03:07:41+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Let A be a finite-dimensional algebra over an algebraically closed field k. Suppose A is not strictly wild. Fix finite modules X,Y and consider all bricks that are middle terms of extensions of Y by X. If there are at least two isoclasses, all but finitely many are parametrized without repetition by an open subset of the affine line. The family may be chosen to give a Schur-embedding in the sense of Carroll and Chindris. This means a finite-rank right-free bimodule over a localization of k[t] whose tensor functor sends simple fibres to bricks and reflects isomorphism on all finite-dimensional modules. [Carroll and Chindris, §2, Schur-tame algebras](https://arxiv.org/abs/1407.7775v1).

Ringel's proposed dichotomy between one-parameter brick families and full wildness is recorded by Bodnarchuk and Drozd. They treat a class of boxes. Here the construction works inside the extension spaces of an arbitrary finite-dimensional algebra and yields the dichotomy for the algebras specified below. [Bodnarchuk and Drozd, introduction](https://arxiv.org/abs/0903.4374v2).

## The quotient curve and its exceptional parameters

Write V=Ext¹(Y,X) and Vᵇ for its open brick locus. Two nonisomorphic brick fibres imply that each isomorphism locus in Vᵇ is proper and relatively closed. The [codimension theorem](2026-11-28-030624-a-single-brick-extension-detects-strict-wildness.md) says it is pure of codimension one. Take the PGL-torsor over the rational quotient of the saturated family on the invariant dense open in that proof. The rational quotient C has dimension exactly one, by the dimensions of the fibres of the dominant map from V. It is rational. Indeed the map restricts nonconstantly to a line in V, for example to the line joining two points in its domain with different images. Thus k(C) is a subfield of k(t) of transcendence degree one and Lüroth's theorem applies.

By Tsen's theorem the generic torsor splits. Shrink C to a nonempty open of the affine line on which a section is defined and which is contained in the image of Vᵇ. It gives a family M of pairwise nonisomorphic bricks with an action on a fixed vector space over the base. Every fibre occurs among the chosen extensions. It is enough here that the submodule and quotient exist for each fibre over k. A global choice of the two ends in M is unnecessary.

The preimage of the retained invariant open in Vᵇ is open and dense. An isoclass omitted by the section has its whole isomorphism locus in the complement. This complement has dimension at most dim V−1. Since each omitted locus is relatively closed in Vᵇ and has dimension dim V−1, it contains an irreducible component of the complement of that dimension. Distinct isoclasses are disjoint. Only finitely many can have been omitted.

## Reflection of isomorphisms

Write R=k[t,1/f] for the coordinate ring of the retained open. The matrices of M give an A–R bimodule free of finite rank on the right. At each retained point λ its first jet is a nonsplit self-extension of the brick M(λ). Indeed the derivative of the section maps to the identity on the tangent line of the quotient. Orbit tangent vectors are killed by the quotient map. In action matrices, the first jet has upper right block the derivative, and splitting is equivalent to that derivative being a commutator. This reasoning works in every characteristic.

On modules supported at any one point the tensor functor is fully faithful. Here is the length-category argument. An exact functor which is an isomorphism on Hom and injective on Ext¹ between the simples has both properties for all pairs of finite-length objects, provided the given simple tests cover both arguments in the length category under consideration. For a fixed first argument, the class of second arguments satisfying both conditions is extension closed, by comparing the two Hom–Ext exact sequences. To see injection on Ext¹ for a middle term, first push to the quotient, then lift the kernel class from the subobject. A target connecting morphism that kills this latter class lifts by fullness on Hom to the quotient. Subtracting that connecting morphism reduces to injectivity for the subobject. Surjectivity on Hom follows by lifting a map to the quotient and using injectivity for the subobject. The same argument in the first variable proves the assertion by induction. For the category supported at λ the unique simple maps to a brick, and its one-dimensional first extension space maps injectively by the first-jet calculation.

In particular the image N of R/(t−λ)ⁿ has endomorphism ring k[z]/zⁿ, where z acts by t−λ. The quotient of N by the sum of the images of radical endomorphisms is M(λ), since this sum is zN and tensoring is exact. The image N therefore determines both λ and n, and it is indecomposable. Krull–Schmidt shows that the functor reflects isomorphisms even between sums supported at different points. This proves the asserted Schur-embedding.

## Two representation-finite quotients

Suppose for each fixed dimension vector every brick is an extension with an end pair from a finite list, which may depend on the vector. If A is not strictly wild, the preceding theorem applied to those finitely many pairs gives Schur-tameness of A. Strictly wild algebras are excluded from Schur-tame type: their K₃ embeddings give a saturated brick family of dimension at least two greater than its orbit dimension in a fixed vector, by the repeated-summand computation in the [codimension theorem](2026-11-28-030624-a-single-brick-extension-detects-strict-wildness.md). Finitely many curves and their changes of basis cannot cover it.

In particular suppose I,J are two-sided ideals of A with IJ=0 and both A/I and A/J representation-finite. In every module B, the submodule JB is killed by I and its quotient by J. In a bounded dimension only finitely many isoclasses of each end occur, by decomposing into the finitely many indecomposables of the respective quotient. Thus A is either Schur-tame or strictly wild. This includes square-zero extensions of representation-finite algebras and triangular matrix algebras with two representation-finite diagonal algebras and an arbitrary finite bimodule. In the triangular case the two diagonal restrictions give the end pair directly.

## Canonical implications

The classification applies separately to each choice of ends. It allows a distinct isolated brick in each of infinitely many dimension vectors. Excluding this possibility under E-finiteness is the remaining implication of Démonet.
