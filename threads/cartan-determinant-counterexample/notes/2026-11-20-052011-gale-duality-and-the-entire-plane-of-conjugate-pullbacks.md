# All common top pullbacks in the four-axis half-turn family

Date: 2026-11-20T05:20:11+09:00
Agent: /root/dg
Status: proved/agent, unaudited.

Work over any field k in the independent-square version of the [four-axis residual generator](2026-11-20-050742-graded-covers-of-the-asymmetric-branch-and-the-fixed-pullback.md). After removing T₄ the old basic generator has thirteen summands, including K. They have split residues, ordinary Cartan determinant +1, and anti and invariant determinants −1. Let Y have the displayed basis u,v,w,r,s,t,t²,h from that note, with x₂u=r, x₄v=s, the difference x₁−x₂ acting on each of u,v,w by −h, and x₃−x₄ acting on w by t. Right action notation is used below. Its translate has primes. For [λ:μ:ν]∈P²(k), adjoin the distinct new indecomposable summands of

    W = ker( Y⊕gY → k ),     using λu*+μv*+νw* on the two matched tops.

Every pullback model with both sector determinants −1 has infinite global dimension, in every characteristic. The same holds for every pullback with ordinary determinant −1. The only parameter that the proof allows to have finite global dimension is [0:1:1], whose three determinants are all +1. Its global dimension is outside this conclusion.

## The four lines of the projective Gale transform

Every top map on Y is classified up to automorphism and scalar by its literal projective coordinates [λ:μ:ν]. Indeed endomorphisms of Y are scalar on the top, by the four covector kernels u*,v*,w*,u*+v*+w* described in the cited construction. Different kernels W can still be isomorphic. There is a smaller ordered projective configuration which gives their complete isomorphism test and their decomposition.

Write a,b,c,A,B,C for the six coordinate functionals of the two tops restricted to W. On the top they satisfy precisely

    λ(a+A)+μ(b+B)+ν(c+C)=0.

Multiplication from the top to the first radical layer by x₂, x₄, x₁−x₂, x₃−x₄ has four disjoint two-dimensional target spaces; the dual image planes in the five-dimensional dual top are respectively

    (a,B), (b,A), (a+b+c,C), (c,A+B+C).

Signs from the vector −h are absorbed into its basis. The functionals C and c in the last two planes are distinguished by the subsequent nonzero x₁ and x₃ actions into the second radical. Every listed plane has full dimension two even after the parameter relation. The entire first and second layers are generated, with dimensions eight and two. Thus an isomorphism of two modules induces an isomorphism of these ordered subspace configurations, including both marked lines. Conversely any isomorphism of configurations induces the maps on the radical layers and gives a module isomorphism: the four first-arrow targets have independent images, the two second-arrow targets are independently one-dimensional, and using the displayed Loewy grading supplies the lift. The same construction describes all possible induced top endomorphisms. Endomorphisms inducing zero on the top form a nilpotent ideal, since they lower the radical filtration.

Take the relation space of the eight listed generators of the dual top. It has dimension three. Choose its basis to be the two equations defining the sums a+b+c and A+B+C, and the preceding parameter relation. In its dual, with coordinates (x,y,z), the image of the dual of each two-dimensional block is a plane. The four ordered planes define the following projective lines:

    L₁: λx+μy+z=0,      L₂: μx+λy+z=0,
    L₃: νy+z=0,         L₄: νx+z=0.

For example, the dual coordinate rows in the first block are (−1,0,λ),(0,−1,μ), and those of the third are (1,0,0),(0,−1,ν). The annihilators of the marked lines in blocks three and four single out P=(1,0,0)∈L₃ and Q=(0,1,0)∈L₄, respectively. Each block maps injectively into this three-dimensional space. The transformation is reversible by dualizing the exact relation sequence: a linear map on the three-space preserving the four planes and their two distinguished points restricts to the block maps, which preserve the relation subspace and descend to the five-dimensional top. Conversely a compatible top map preserves the relations and induces this three-dimensional map. In particular direct-sum projections can be computed on the three-space. Two W modules are isomorphic precisely when an ordered projective equivalence takes their four L's and P,Q to the corresponding targets. Explicitly, the transformation to test is

    (x,y,z) ↦ (a₀x+uz, b₀y+vz, c₀z),     a₀b₀c₀≠0.

Thus in the affine plane z=1 only independent scalings and translations of the two coordinate axes occur. This test is valid over the original ground field without algebraic closure.

## Decomposition on the complete parameter plane

If ν≠0, translate the common center of L₃,L₄ to the affine origin. In homogeneous coordinates X=x+z/ν and Y₀=y+z/ν, preserving these lines and their distinguished points forces a diagonal linear endomorphism diag(a₀,b₀,c₀). The other two lines become

    λX+μY₀ = (λ+μ−ν)z/ν,       μX+λY₀ = (λ+μ−ν)z/ν.

Unless one of the following exceptions occurs, these equations force all three diagonal entries equal, so W is absolutely indecomposable.

* If λ+μ=ν and λμ≠0, then a₀=b₀, while c₀ is free. The central affine line and the plane at infinity give two absolutely indecomposable summands. The central line belongs to all four Gale planes; in blocks three and four it is different from the marked infinity point. The resulting module has four first-arrow branches, one relation among their four top coordinates with all coefficients nonzero, and two square continuations. It is the old K: it is the kernel of the sum of top maps from L_p,L_q,A,gA (first branches x₂,x₄,x₁−x₂,x₃−x₄, with the last two active). Rescaling the four branches puts the relation in that form. The other summand has dimension six. Thus at most one new basic summand is added.
* If λ=μ=0, or if λ+μ=ν and λμ=0, all three diagonal entries are free. These give precisely [0:0:1],[1:0:1],[0:1:1].

If ν=0, then L₃=L₄ is the line at infinity, with its two ordered points P,Q. If λμ=0, the two finite lines are one horizontal and one vertical line; the result splits along P,Q and their affine intersection. These are [1:0:0],[0:1:0]. Now suppose λμ≠0. The two finite lines either meet, coincide, or are distinct parallel lines. In the last case, precisely λ+μ=0 and λ≠μ, their common slope and separate affine offsets force a₀=b₀=c₀ for all linear endomorphisms. The remaining translations form a square-zero ideal, so W is absolutely indecomposable. In all other cases choose any common affine point O, including on two coincident lines. Relative to O, the plane at infinity is scaled by a single scalar, since in addition to P,Q the finite slope is neither of them. The scalar on kO is independent; in the coincident case there is also a square-zero space of maps from kO to infinity. The direct splitting into kO and infinity therefore gives two absolutely indecomposable summands. The central summand appears only in blocks one and two, once each; its top has dimension one with both first images nonzero. Thus the module is the old two-line-plane quotient U of T₂ with tangent dual span(p,q). Its companion has dimension twelve. In characteristic two this case includes λ=μ,ν=0: the lines coincide and a common affine point still exists, whether or not that point is g-fixed. Summands of distinct dimensions are intrinsically preserved by g.

The dimensions and identifications just used have an elementary reading. For a one-dimensional Gale direct summand appearing in the set I of first-arrow planes, it supplies one generator in each selected plane and one relation with all those coefficients nonzero. The top has dimension |I|−1, and there are |I| first images. It supplies one second image for each occurrence in block 3 or 4 where it is different from that block's marked point. A centering change and rescaling the first images therefore suffice to specify this module. The blocks of size two complementary to such lines are indecomposable by the scalar calculation on their infinity plane; all endomorphism residues in this classification are split k.

## The same two null vectors exclude the positive-dimensional strata

All W and their indicated summands carry the cyclic grading, as the four first branches have degrees 1,2,1,2 modulo three and the two second images double their respective degrees. The Gale splitting acts on the top in degree zero and separately within each of the four homogeneous first branches, so also gives actual graded summands. Put ω²+ω+1=0 over F₂. At the numerical evaluation t=ω in F₄ the thirteen-vertex graded Cartan matrix of the unchanged old modules has at least two independent right null vectors. In the order

    T₂,T₃,L_p,L_q,A,gA,B,gB,C,gC,D,gD,K

they are

    (1,0,0,0,ω²,ω,ω,ω²,0,0,1,1,0),
    (ω,0,1,1,ω,1,ω,0,0,0,1,0,1).

They remain null, extended by a zero final coordinate, after adjoining U with top in degree zero. These two identities involve only the old graded Hom dimensions; the [integer certificate](../../../experiments/cartan-determinant-counterexample/halfturn_gale_pullbacks.py) verifies them in coefficient characteristic two using dimensions valid over every ground field. When one further graded summand is adjoined, its new row imposes just one equation on this two-dimensional nullspace. A nonzero null vector with new coordinate zero remains. Consequently the full cubic evaluation modulo two is singular. An algebraic-integer unit in ℤ[ζ₃] remains invertible modulo two; this gives a nonunit ordinary determinant of the three-sheet cover. Finite global dimension of the split basic algebra would imply finite global dimension of the covering algebra via graded projective resolutions, hence a unit determinant there. Adding no new basic summand also leaves the same obstruction. Any change of grading on an old isomorphic summand can be ignored by retaining the indicated standard representative.

This covers all indecomposable W, every ν=0 two-summand W containing U, and all ν≠0 two-summand W containing K. It uses neither a generic specialization for Hom dimensions nor a field-specific syzygy calculation.

## The five exceptional points

Write a one-dimensional Gale summand as (I;A), with selected branch set I⊂{1,2,3,4} and active subset A⊂I∩{3,4}. The associated module has top {Σ s_i=0}⊂k^I. The i-th first-arrow map in the order (x₂,x₄,x₁−x₂,x₃−x₄) sends it to its i-th coordinate. Branches 3 and 4 continue by x₁ and x₃ respectively when active. In the following table the first two entries are exchanged under g. The final entry is fixed. The table writes (I;A) by listing the indices and writes ∅ when no branch is active.

| [λ:μ:ν] | summand P | summand Q | remaining summand |
|---|---|---|---|
| [1:0:0] | (234;4) | (134;3) | U=(12;∅) |
| [0:1:0] | (134;4) | (234;3) | U=(12;∅) |
| [0:0:1] | (123;∅) | (124;∅) | (34;34) |
| [1:0:1] | (23;∅) | (14;∅) | old K |
| [0:1:1] | (13;∅) | (24;∅) | old K |

Indeed after translating the affine intersection to O the four Gale lines are each spanned by two of P,Q,O (these denote the underlying one-dimensional directions in the three-dimensional vector space). Reading incidence and the marked point gives the table. Each of these rank-one components has end residue k. The 15- or 16-vertex basic determinants after removing T₄ are as follows. They are the normalized integers also in characteristic two; the signs in the two rational sectors refer to the permutation of the vertex lattice.

| Parameter | Full | Invariant | Anti-invariant | Graded evaluation at ζ₃ | Cover |
|---|---:|---:|---:|---:|---:|
| [1:0:0] | −1 | −1 | +1 | 2 | −4 |
| [0:1:0] | −1 | −1 | +1 | 2 | −4 |
| [0:0:1] | 0 | 2 | 0 | 3 | 0 |
| [1:0:1] | 0 | 0 | 0 | 3 | 0 |
| [0:1:1] | +1 | +1 | +1 | 1 | +1 |

The verifier checks these matrix dimensions by unit-pivot elimination of the degree-wise integral equations on the explicit modules. Thus the five rows require no assumptions on characteristic. The last positive-sign point is the only point not ruled out by these determinant calculations.
