# Killing a repeated Tor class by a ternary operation

Date: 2026-11-19T13:48:41+09:00
Agent: /root
Status: proved/agent, not independently audited or owner-checked. Any field.

The negative algebra below has dimension 15. One vertex and a specified multiplication enlarge it to a 23-dimensional algebra of global dimension seven. The determinant becomes +1. A split coefficient summand explains the sign of this repair and constrains repairs with a general third Hochschild class.

## Removing a coefficient summand

Use the two-stage minimal homological algebra H=(O,N[1],kappa) and its ordinary realization in [Claim 133](2026-11-19-132541-ordinary-realization-of-a-prescribed-third-hochschild-class.md). Here O is finite-dimensional split basic. Suppose N=M⊕P as O-bimodules and the image of the class in HH³(O,P) is zero. Choose a relative representative with zero P-component by subtracting a Hochschild coboundary. Write L=(O,M[1],kappa_M). Then H is a split square-zero extension of L by P[1], acted on through O. Its only ternary operation uses three O-inputs and lands in M. Altering the representative gives an isomorphic minimal model by the degree-one change of binary coordinates.

For right and left ordinary O-modules Y,X, filter their H-bar by the number of P-letters. This is a direct-sum decomposition of complexes since the differential preserves that number. Suspending P[1] gives the identity

    Y ⊗^L_H X ≃ ⊕_{s≥0} (Y ⊗^L_L P ⊗^L_L ... ⊗^L_L P ⊗^L_L X)[2s].

The s-th summand has s copies of P. Splitting at them gives the iterated relative L-bar, including the usual P-actions at its ends. All its terms before shifting are connective. Let E=O/rad O. Finite total Tor for (E,E) over H implies the same over L from the zero summand. It also implies that P is derived tensor nilpotent over L. Indeed the summands with s large vanish for (E,E); filtering the two ordinary modules O by simples gives their vanishing for (O,O) as well. To remove the ends more directly, take a nonzero derived power W of P, a bounded-below L-bimodule. If its first homology is in degree b, the first possible homology of E ⊗^L_L W ⊗^L_L E in degree b is E ⊗_O H_b(W) ⊗_O E, which is nonzero by Nakayama for the split finite-dimensional enveloping algebra. This edge identity follows by truncating W and taking the degree-zero tensor of connective modules. Thus all sufficiently high powers vanish. Conversely, finite total simple Tor over L and derived nilpotence of P give finite total simple Tor over H: there are only finitely many summands, and the finite-dimensional factors in each surviving tensor may be filtered by simples (or resolved by finite L-projective cells).

In the finite case let D_L=[O]-[M] be the Peirce Euler matrix. Finite simple Tor yields finite projective cell resolutions for the simples: lift successive projective covers over H_0 to L; each kernel shifts the remaining Tor, and vanishing of derived reduction detects a zero bounded-below module by the same first-degree argument. Thus D_L is integrally invertible. Writing X_P=[P], the Euler matrix of the s-th power of P is X_P(D_L^(-1)X_P)^(s-1) by expansion in these projective cells. Nilpotence gives

    det([O]-[N]) = det(D_L-X_P) = det D_L.

This deletion works for nonsimple or nonexternal P and without any initial finiteness assumption on O.

## The negative algebra and a finite repair

Take O to be the radical-square-zero algebra on 0→1→2→3→4, with consecutive arrows a,b,c,d. Write S_i for the corresponding right or left simple, as determined by its tensor position. Start with P=(S_4⊗_k S_0)^2 and zero ternary operation. In the ordinary realization take two vertices f_1,f_2 with X_i=S_4, Y_i=S_0 and zero pairing. This gives the radical-square-zero quiver consisting of the line and two paths 4→f_i→0. It has dimension 15 and determinant −1, since the Schur matrix is C(O)−2e_4 e_0^t and (C(O)^(-1))_04=1.

Add M=S_0⊗S_3. The single ternary product on (a,b,c) is a basis element of M. For the strict ordinary realization take another vertex g, X=D_k(e_0O), Y=D_k(Oe_3), J=X⊗Y and identify M with its socle. X has support at 0,1 and Y at 2,3. Write p_ij for the basis in block (i,j) of J. Put I=J/M and form the square-zero extension Delta=O⊕I with normalized cocycle alpha(a,b)=p_02 modulo M, zero on other pairs. The Hochschild coboundary of its displayed lift into J is, up to sign, p_03 precisely on (a,b,c). Thus this cocycle gives the required ternary operation with a choice of basis of M. With the three pairs of factors above take the ordinary algebra

    A = [[Delta,U],[V,k³]],    VU=0,
    U_g V_g -> I by J -> I,     U_f V_f=0.

The block actions factor through O. This describes all products, including those in Delta. Its dimension is 12+4+4+3=23. Dividing by the ideal of g recovers the initial 15-dimensional algebra.

An ordinary bound-quiver presentation retains the line a,b,c,d and the two return paths 4→f_i→0 and adds x:1→g and y:g→2. In traversal order the defining relations are ab=axy, bc=cd=0, and every composable length-two path touching a return arrow is zero. Indeed the internal paths ax,xy,yc,axy,xyc together with the vertices and arrows give the 23 block basis elements. Over GF(3), qpa-rust 0.2.1 via its Python binding gave the terminating right simple projective dimensions 2,7,6,5,4,3,3,1 in vertex order 0,1,2,3,4,f_1,f_2,g, using the quotient presentation and bounded_right_global_dimension with bound seven. The all-field calculation follows below.

For L=(O,M[1],kappa), the reduced old-simple bar on endpoints i≤j has the ordinary path in degree j-i. Only the paths from 0 to 3 and from 0 to 4 have an additional word, with the triple replaced by M[1]. In each such pair the only differential takes the ordinary path to the additional word with coefficient ±1. Hence both pairs have zero Tor in every degree. All other i≤j give k in degree j-i, and all i>j give zero. In particular S_0 ⊗^L_L S_4=0, so every tensor with two consecutive copies of P vanishes. Before this modification that pair gave k in degree four, producing nonzero self-Tor in arbitrarily high degrees.

The zero-P summand over H has simple Tor only through degree three. In the one-P summand the left segment runs from i to 4, possible only for i≥1, and the right from 0 to j, possible only for j≤2. Its degree is (4-i)+2+j. The largest is seven, with multiplicity two at (1,2). These are the Tor groups over A on all old simple pairs by bar compression. For a new vertex the radicals of its right and left projectives are the corresponding Y and X. At f_i these are S_0 and S_4. At g they are e_2L and L e_1 as modules over L: there is no M entry starting at 2 or ending at 1, and the ternary product never acts on these representables. The ordinary right and left O-modules at g have, respectively, the arrow 2→3 and the left action of 0→1. Consequently Y ⊗^L_L S_4 and S_0 ⊗^L_L X vanish for every new vertex, either by the preceding two cancellations or by projectivity and distinct support. New-vertex shifts therefore use only the zero-P summand, of degree at most three before the shifts (filter the modules by simples). At most two shifts occur, so no new pair reaches degree seven. This proves gldim A=7.

Finally D_L is triangular with diagonal one. The coefficient-deletion formula gives det C(A)=1. Equivalently, D_L=C(O)−e_0 e_3^t and its inverse has zero (0,4)-entry by the bar calculation. In this example every old corner and every quotient by an ideal preserving the vertices also inherits a positive grading. Give the old arrows degrees 1,2,1,1 and place g between 1 and 2 at intermediate height. The two backward paths through the f_i have arrows of degree one and all their length-two products vanish. Each nonzero Peirce block is homogeneous for this grading. Thus varying an ideal of this specific repair cannot retain a negative sign at finite global dimension.
