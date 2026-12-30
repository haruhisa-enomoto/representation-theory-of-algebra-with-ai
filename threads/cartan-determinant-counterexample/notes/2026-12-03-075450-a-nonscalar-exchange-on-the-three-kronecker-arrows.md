# A nonscalar label exchange on a three-arrow top quotient at degree −1

Date: 2026-12-03T07:54:50+09:00
Agent: /root/wild (flags and exchange on arrows), /root (four-vertex quotient)

Status: proved/agent, unaudited.

Use the split four-site return algebra over k=F₂₉, and use the same color line l and complementary color m for both modules. An N-module takes a coefficient space W at each y_i generator and at each matched a_i generator. At both branches choose the same transfer D and flag K⊂W, so the two defining relations are Y_j(w)t_j(l)−X_i(w)b_i(l)=Y_i(Dw)q_i(m,m) and Y_i(K)q_i(m,l)=0. The literal exchange of corresponding generator symbols implements the label involution.

For the first module take W₁=k⁹ with coordinates numbered 1,…,9, D₁ diagonal with entries 1,…,9, and K₁=k(1,…,1). For the second take W₂=k¹³, with transfer diagonal entries

    1,2,3,4,−5,−6,−7,−8,−9,10,11,12,13.

Let K₂ be the kernel of the matrix whose c-th column is (1,c,c²)ᵀ for 1≤c≤13. Thus (n₁,k₁)=(9,1), (n₂,k₂)=(13,10). The squared eigenvalues c² are pairwise distinct in k since none of 1,…,13 are equal or negatives modulo 29. Every three columns of the check matrix are independent by the Vandermonde determinant.

A map on the generator tops is given by matrices F_i at the two Y-sites; at X_i the map is F_j. The two transfers entail D_tF_j=F_iD_s at both sites, while F_iK_s⊂K_t. These conditions are necessary by comparing the linear and q(m,m) parts, and they suffice via the corresponding pure generator map. In particular F_i can be nonzero only between coordinates of identical squared eigenvalue. At those coordinates F_j equals F_i times the sign ratio of the two transfer eigenvalues. Literal exchange interchanges F_i and F_j.

On one module alone F_i=F_j is diagonal. Preservation of the all-ones line forces a scalar on the first module. For the second, a diagonal map preserving the kernel of the check matrix induces an endomorphism of its three-dimensional column quotient which has every check column as an eigenvector. A linear dependence among any four distinct columns has nonzero coefficients on all four and spans the full relation space among them. Applying the induced endomorphism shows the four diagonal coefficients agree. Varying the four coordinates gives a scalar on all 13. Thus each pure-top endomorphism ring is k. The maps killing the module top are a nilpotent ideal (their products successively lower the radical filtration), and each of the chosen modules is split indecomposable.

From module one to module two write F as the sum of its diagonal vectors on the positive shared coordinates 1,…,4 and negative shared coordinates 5,…,9. Both F and its sign change must send K₁ to K₂. Since the characteristic is not two, this is equivalent to each of the two coefficient vectors separately lying in K₂. On the four positive coordinates this kernel has dimension one, and on the five negative coordinates it has dimension two. Exchange acts as +1 on the former and −1 on the latter. In the reverse direction both support parts of any top map must send K₂ into K₁. No nonzero vector of K₁ is supported in either proper part, so both maps must annihilate K₂. The flag K₂ has nonzero projection onto every coordinate, as is witnessed by any four-column relation containing that coordinate. Each diagonal coefficient is zero. In the source-row convention the pure-top Hom matrix is therefore

    1 3
    0 1

and the three-dimensional arrow space carries a nonscalar exchange with eigendimensions one and two. The induced automorphism of this two-vertex path algebra is outer, because an inner automorphism fixing the idempotents acts by a scalar on the arrow space (and arbitrary inner automorphisms induce the same scalar action modulo radical square after accounting for the idempotent lifts).

The rank-one correction to the invariant determinant uses the integer

    n₁(n₁+k₁)+n₂(n₂+k₂)−3n₂(n₁+k₁)
       =9·10+13·23−3·13·10=−1.

A general version starts with the same all-ones line on n₁ distinct eigenparameters and a Vandermonde kernel on n₂ parameters with d independent Vandermonde rows. If r₊,r₋ shared coordinates have the indicated signs, the forward eigendimensions are max(0,r₊−d) and max(0,r₋−d). The same reverse vanishing follows whenever both supports are proper and the check kernel has full coordinate support. The construction above takes d=3 and (r₊,r₋)=(4,5).

With the [heredity deletions](2026-12-03-075450-a-three-simple-negative-form-by-heredity-deletions.md), the resulting algebra has dimension 2,101. Its fixed Cartan matrix has rows (3,17,16), (36,325,471), (52,468,677), giving determinant −1. The difference eigenvalue is −1, so the full determinant is +1. All flags are covered and both top endomorphism rings are scalar, giving zero radical image in the ordinary cocenter and no simple self-Ext¹ after quadratic descent. The quotient by the two moved vertices is exactly the three-arrow algebra just computed. The graded construction has infinite global dimension; [the multiplication through the exchanged pair](2026-12-03-075450-square-zero-deformations-of-the-two-flag-tables.md) also excludes the symmetric square-zero deformations with the same graded pieces.
