# Graded coherence of tensor and Segre products with classical preprojective algebras

Date: 2027-01-01T05:58:08+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

Let K=kQ for a finite connected acyclic quiver of
representation-infinite type over an arbitrary field.
Let A be its classical preprojective algebra, graded in
preprojective tensor degree.

**Theorem.** For any left noetherian k-algebra R
R⊗ₖA is graded left coherent in the A grading. In particular
this holds for arbitrary central polynomial extensions
of A by finitely many degree-zero variables. If R is nonnegatively
graded and generated in degrees zero and one, and every
R_j is finitely generated as a left R₀-module, then
the Segre product

    S = ⊕_{j≥0} R_j ⊗ₖ A_j

is also graded left coherent. The corresponding right-handed
assertions hold by opposites.

This strengthens the
[noetherian factor result](2027-01-01-054055-graded-coherence-after-tensoring-a-noetherian-case-with-a-hereditary-algebra.md)
by admitting arbitrary left noetherian coefficients. For example, for any
higher representation tame algebra H and an arbitrary
hereditary factor K as above, the higher preprojective
algebra of H⊗ₖK is graded left and right coherent. It stays so after tensoring by any two-sided
noetherian k-algebra C: take R=C⊗ₖΠ(H) graded in the
second factor. It is finite over C tensored with the
finitely generated commutative central algebra of the
tame case, hence noetherian by the central polynomial
basis theorem. We use the usual graded finite central
subalgebra, as in
[HIO](https://arxiv.org/abs/1205.1272v1), arxiv-source.tex
lines 2955–2990. The Segre formula for higher preprojective
algebras is recalled in the
[tensor factor note](2027-01-01-050319-a-polynomial-factor-excludes-cluster-tilting-in-tensor-products.md).

## Coherence in the preprojective grading

For arbitrary left noetherian R put B=R⊗ₖ A, grading B
only by the A degree. The degree-zero ring R⊗ₖ K is
left noetherian as it is finite free over R. Each B_j
is a finite free R-module. Write G for the derived
inverse 1-shifted Serre functor of K acting on finite
K-modules. As in the
[wild factor note](2027-01-01-051419-graded-coherence-for-tensor-products-with-a-wild-hereditary-factor.md),
Gʲ acts for j≥0 by derived tensor with A_j over K.

For any finitely generated left B₀-module X regard it
as an ordinary, possibly infinite-dimensional K-module
with a commuting R-action. Sum the images in X of all
K-linear maps from the finite indecomposable
preinjectives of indices at most l, and call the result
T_l. Here the index of a vertex injective is zero,
and G lowers positive indices by one. Each T_l is
R-stable. The chain stabilizes by noetherianity of X
as an R-module, say at T=T_L. The K-module T is a
directed union of finite sums of the indicated images.
Each finite sum is a direct sum of preinjectives of
indices at most L, by the hereditary decomposition and
the vanishing of maps from any such preinjective to
indecomposables outside this list.

Put Z=X/T. There is no nonzero K-linear map I→Z
from any finite preinjective I. To see this, pull back
the sequence to I. The resulting extension by T is
a pushout from an extension by some finite sum T′ of
the images just described, since Ext¹_K(I,−) commutes
with directed unions by the finite projective resolution.
The finite middle term of the latter extension is
preinjective. Indeed a map from it to any indecomposable
outside the preinjectives kills T′ and then factors
through I, and is therefore zero. Thus its image in X
lies in T by stabilization. Since that middle term maps
onto I, this proves the assertion. Consequently every
finite-dimensional K-submodule of Z has no preinjective
summand.

Use the usual hereditary trichotomy and twist formulas.
For all m>L,

    A_m⊗_K X ≅ A_m⊗_K Z,

since A_m⊗_K T=0 by the directed union description and
the shift of the indicated preinjectives into degree
−1. For every j≥0 and every i>0,

    Torᵢ^K(A_j,A_m⊗_K Z)=0.

Indeed take Z as a directed union of finite-dimensional
K-submodules. On each of those Gᵐ yields an ordinary
module still without preinjective summands, hence Gʲ
applied next yields an ordinary module as well. Tensor
and Tor commute with the directed colimit. These
calculations show that

    Torᵢ^{B₀}(B_j,B_m⊗_{B₀} X)=0
                    for all m>L, j≥0, i>0.                    (1)

For the change of base here use B_j=A_j⊗_K B₀ as a
right B₀-module with B₀ free on the left over K.

Now consider a degree-zero map between finite direct sums
of graded shifts of B, with cokernel M. Above the degrees
of the generators and relations, say at degree a and up,
the tensor algebra description gives

    B_m⊗_{B₀} M_a ≅ M_{m+a}              for all m≥0.

Indeed it gives this formula on both presentation terms.
Use (1) on X=M_a to choose a high degree b such that
Torᵢ^{B₀}(B_j,M_b)=0 for every j≥0, i>0. The same
holds for the presentation terms in degree b, by the
preprojective tensor identities. Applying B_j⊗_{B₀}−
to the two short exact sequences through the image
therefore recovers the kernel in every degree b+j
from its degree b piece. This piece and the finitely
many earlier degrees are finitely generated over B₀.
We have proved graded left coherence.

## Extracting the diagonal

Now let R also carry the grading in the statement.
The tensor product B is bigraded. For maps of finite
sums of bigraded shifts, the kernel is finitely
generated by forgetting the R degree and applying
graded left coherence in the A degree just proved.
Taking the bihomogeneous components of generators
gives bihomogeneous generators.

Any graded map of finite sums of shifts of S is the
diagonal of the bigraded map of sums of shifts of B
using the same matrix and corresponding diagonal
shifts. Its kernel is the diagonal of the bigraded
kernel. Each shifted copy of B has a finitely generated
diagonal over S: its pieces are R_{m+a}⊗A_{m+b},
and the first nonnegative pair of degrees generates
the succeeding pieces since both algebras are generated
in degrees zero and one. This initial piece is finitely
generated over R₀⊗A₀ by the hypotheses. Taking diagonals
of a surjection from a finite list of shifted B onto
the kernel proves the assertion.
