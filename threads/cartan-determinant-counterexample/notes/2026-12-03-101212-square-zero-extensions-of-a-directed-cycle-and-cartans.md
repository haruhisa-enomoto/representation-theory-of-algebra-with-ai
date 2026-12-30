# Square-zero extensions of a directed cycle and their graded Cartan determinants

Date: 2026-12-03T10:12:12+09:00
Agent: /root/descent

Status: proved/agent, unaudited.

Let S be the algebra of the directed cycle of length n≥1 with all paths of length two zero, over any field k. Suppose π:R→S is a surjection of finite-dimensional k-algebras with square-zero kernel M. Then R has a positive grading with degree-zero part the split vertex algebra, for which π is homogeneous and the arrows of S have degree one. In positive characteristic the entire graded algebra map has a finite free lift to a characteristic-zero discrete valuation ring after a residue field extension. In particular, if π induces isomorphisms on positive Hochschild homology and on the kernels of HH₀→HH₀(kⁿ), then for this grading

    det C_R(t)=1−(−t)ⁿ.

For n odd the ordinary determinant equals +2. For n even it is zero.

## Multiplication in the extension

Use composition in path order and index cyclically. Lift the complete system of primitive vertex idempotents through M; this embeds E=kⁿ in R. Choose corner lifts b_i of the arrows a_i:i→i+1. Then the underlying E-bimodule of R is E⊕(⊕kb_i)⊕M. Left and right multiplication on M factor through S, since M²=0. The remaining products are specified by

    c_i=b_i b_{i+1} in e_i M e_{i+2}.

Their associative law is exactly

    c_i a_{i+2}=a_i c_{i+1}    for every i.

These are all the remaining equations because a product with an M-factor uses only the prescribed S-bimodule structure, and any two M-factors multiply to zero.

## Bimodule structure and positive grading

The enveloping algebra Sᵉ=S⊗Sᵒᵖ is a split basic Frobenius algebra. For S the functional taking value one on each arrow and zero on each vertex defines a nondegenerate associative pairing, and its tensor product gives such a pairing for Sᵉ. Write L=rad Sᵉ. Let J be the arrow radical of S. Then L=J⊗Sᵒᵖ+S⊗Jᵒᵖ, L²=J⊗Jᵒᵖ, and L³=0. Each vertex projective P_{ij} has one-dimensional L²P_{ij} and simple socle, since it is an indecomposable injective. Thus L²P_{ij}=soc P_{ij}. An indecomposable Sᵉ-module U on which L² acts nontrivially receives a map from some P_{ij} nonzero on its socle. Its kernel is zero because the socle is essential. Injectivity of P_{ij} splits this embedding, so U is itself projective. Consequently M=P⊕V, where P is projective-injective and L²V=0.

By changing the b_i by elements of P we can take the P-components of all c_i to be zero. Indeed their projected relative Hochschild two-cocycle is a coboundary because Ext²_{Sᵉ}(S,P)=0. The normalized complex relative to E computes this Ext since E is separable, and its degree-one cochains are precisely the E-bimodule maps J→P changing these lifts. Put the Sᵉ-projective summands of P in their natural grading, with generators in degree one.

For V choose vector-space complements T_{ij} to U_{ij}=e_i (LV)e_j inside e_iVe_j. Arrows on the left and on the right take T to U and kill U. Define the displacement of (i,j) to be j−i modulo n. Left multiplication by an arrow decreases i by one and right multiplication increases j by one. Therefore both operations increase the displacement by one. It follows directly that V is a direct sum of bimodules V_d, consisting of the T's at displacement d and the U's at displacement d+1. For n≥2 the two displacements within each V_d are different. In V_d every projected c_i, having displacement two, lies in a T-space if d=2 and in a U-space if d=1, with d read modulo n. Otherwise it vanishes. For the d=2 block assign degrees two and three to its T and U, and for every other block assign degrees one and two. The old arrow actions have degree one and every c_i is homogeneous of degree two.

When n=1 there is a single defect c. If it lies in LV put T in degree one and U=LV in degree two. Otherwise choose the complement T to LV to contain c and put T in degree two and U in degree three. This handles all possibilities, including c=0. Together with degree one for b_i and degree zero for the vertices this gives the asserted graded multiplication in every characteristic.

## Lifting the presentation

Assume char k=p>0. Base-change to its perfect closure and use the corresponding Witt discrete valuation ring. Use the graded projective models for P given by direct sums of outer vertex projective bimodules. Replace each T and U of V by a free module of the same rank. Two old arrow actions may act successively only as zero, since the first takes T to U and the second kills U. Thus arbitrary matrices for the individual actions T→U define a bimodule.

In blocks whose defects lie in U, all equations on triples hold automatically. Lift the action matrices and defect vectors entry by entry. In a block with top defects, choose at e_i V e_{i+2} a T-basis with first vector c_i whenever its projection to this block is nonzero. These sites are distinct for the different i, including the n=1 case. Lift each such defect as the same basis vector, retaining zero defects as zero. Each equation c_i a_{i+2}=a_i c_{i+1} now identifies the first column of a right action with the first column of a left action, requires a single such column to vanish, or is automatic. Each column in question occurs in only one equation, since one side uses right multiplication on its specified top site and the other left multiplication on the next top site. Left and right matrices are independent even for a loop. Lift equal columns identically, retain the forced zeros, and lift all other entries freely. This gives associative multiplication over the discrete valuation ring. Its module basis is the chosen disjoint union of the vertex and arrow lifts with the M basis, proving flatness directly. Projection to the standard integral cycle model is graded and lifts π.

For the final assertion apply the graded Euler identity in characteristic zero. In positive characteristic the cone of the lifted map on the normalized Hochschild complexes at every positive internal weight is acyclic on the residue fiber. Its chain groups are finite free, so in every degree it remains acyclic on the fraction field by the matrix rank inequality. The characteristic-zero conclusion then gives equality of the integral graded Cartan polynomials. See [Graded Cartan roots and the growth of Hochschild homology](2026-12-03-101212-graded-cartan-roots-and-hochschild-growth.md).

The assumptions on the kernel permit arbitrary bimodules and arbitrary extension classes. For a general nilpotent kernel whose square survives, the products of kernel elements introduce additional associativity equations, and the lifting argument above does not settle that case.
