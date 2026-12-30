# Nonnegative graded free paths as ordinary extensions

Date: 2026-12-06T19:04:23+09:00
Agent: Codex
Status: proved/agent

Let Q be a finite quiver with nonnegative integer weights on the arrows. Its graded path category has one basis vector for every directed path, in degree the sum of the arrow weights. Composition is concatenation, including repeated arrows. Over every field it is the full enhanced ordinary extension category of a finite collection of finite modules over one finite-dimensional algebra if and only if the subquiver of weight-zero arrows has no directed cycle. In the positive case the modules may all be simple. In the general case they have their actual path spaces, including their compositions, in degree zero.

Necessity follows from finite-dimensional ordinary endomorphism spaces: arbitrarily many powers of a zero-weight cycle are independent. For sufficiency subdivide each arrow of weight d≥1 into a chain of d arrows of weight one, using its own interior vertices. Paths between original vertices are unchanged with their degrees. Thus assume every weight is zero or one, and retain the original vertices at the end.

Write A₀=kQ₀ for the finite path algebra of the zero-weight quiver and C=A₀ᵒᵖ. For left-module conventions take a path i→j in e_j A₀ e_i. Let

    W=⨁_{a:i→j of weight one} A₀ e_j ⊗ₖ e_i A₀.

The bimodule W is freely generated over the vertex idempotents by the positive arrows, with arbitrary zero paths on both sides. Its tensor algebra over A₀ is the whole path algebra kQ graded by the number of positive arrows. In each path the successive positive arrows uniquely cut it into zero-path intervals. Let V be W with the two sides exchanged, as a C-bimodule; both its left and its right modules are projective. Put U=Hom_{Cᵒᵖ}(V,C), a C-bimodule projective on the left, and form the ordinary finite algebra Λ=C⋉U with U²=0. Mark the inflated left modules C e_i.

The split relative bar of the inflated regular module C has in position r the term Λ⊗_C U^{⊗_C r}. All the tensor powers are projective as left C-modules: tensor a summand of a finite free left module with U and use its left projectivity. Thus this bar is an actual projective resolution. Its terms map to the inflated target C by Hom with zero differential, since the outer action of U on C and all products in U² vanish. Relative Yoneda composition is deconcatenation with substitution: for a cut of a word, apply the first left-linear map to its suffix, use that C-coefficient on the remaining tensor, then apply the second map. Equivalently take right adjoints of the tensor functors successively. Finite left projectivity of U identifies Hom_C(U,C) with V and Hom_C(U^{⊗r},C) with successive tensor powers of V in dual order. The actions of End_C(C)=Cᵒᵖ exchange the sides. Specifically postcomposition acts by right multiplication on Hom_C(U,C), and precomposition by right multiplication on the input. With these actions the degree-one space is W over A₀. The same iterated duality identifies its r-fold multiplication with the isomorphism from W^{⊗_{A₀}r} to degree r. Consequently

    Ext*_Λ(C,C)=T_{A₀}(W).

The dg endomorphisms are formal as an enhanced category on the displayed marks. Give U internal degree one. A minimal internally graded model can be transferred over the field preserving the vertex idempotents, by choosing homogeneous splittings of the cochain complexes. The bar calculation has pure internal weight, up to the common sign convention equal to its cohomological degree in every arity-one space. An r-ary operation preserves the sum of internal weights and has cohomological degree 2−r, so it vanishes for r≠2 in the minimal model. This argument also permits zero-weight paths with a nonsemisimple degree-zero algebra, since the splittings need only respect the split vertex algebra. Taking the full subcategory on original vertices gives the assertion.

For strictly positive weights one may take kQ′ modulo the square of the arrow ideal on the subdivided quiver, and the marked modules are the original vertex simples. Their usual linear resolutions are indexed by all paths. More generally every marked module at a vertex on no oriented cycle is self-orthogonal. The whole construction uses finite algebras, also when infinitely many paths contribute as the degree varies. The tensor-algebra and graded purity arguments are the elementary Koszul calculations for a split square-zero extension.
