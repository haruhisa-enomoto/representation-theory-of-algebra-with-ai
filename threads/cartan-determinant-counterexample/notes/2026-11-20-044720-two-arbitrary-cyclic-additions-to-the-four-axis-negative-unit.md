# A negative two-summand unit and the obstruction to incompatible lifts

Date: 2026-11-20T04:47:20+09:00
Agent: /root/dg; final grading deduction by /root.
Status: proved/agent, unaudited.

Write Z,M₀,V,p,q and C as in [the one-summand calculation](2026-11-20-044450-cyclic-modules-of-loewy-length-three-at-the-four-axis-negative-unit.md). In particular C is the five-vertex old Hom matrix and det C=−1. The field is arbitrary. All added summands here are mutually nonisomorphic cyclic quotients of Loewy length three. We work with genuine new vertices, omitting the old module T₃ if repeated. The arguments below use only ordinary integer dimensions.

## An explicit mixed unit

Let X and Y be the following quotients by ideals containing J³:

    X: x₃−x₄, x₃²,x₄²,x₁²−x₂²;
    Y: x₂−x₄, x₂²,x₃²,x₄².

Both have Loewy dimensions (1,3,1). The tangent duals are respectively E_X=span(δ₁,δ₂,q) and E_Y=span(δ₁,δ₃,δ₂+δ₄). Thus X maps onto both original length-two lines and Y onto neither. In directions x₁,x₂ the two nonzero square images of X are equal. In Y only x₁² survives. The two socle dimensions are 2,3. There are no top maps between X,Y in either direction. In a radical image of a map X→Y the active coordinate on x₁ is unrestricted. For a map Y→X its first-radical relation x₂−x₄ forces the active x₂ coordinate of the image to vanish, leaving the active x₁ coordinate free. Thus the two off-diagonal Hom dimensions are 4,3.

Solving against C, the old coefficient columns C⁻¹ Hom(M₀,X) and C⁻¹ Hom(M₀,Y) are (6,1,0,−8,−9) and (8,1,0,−11,−11). The corresponding Hom(X,M₀),Hom(Y,M₀) rows are (4,6,*,2,2),(4,6,*,1,1). Therefore the new Schur block and determinant are

    ((9,10),(−10,−11)),       det End(M₀⊕X⊕Y)=−1.

Here and below the last determinant denotes the Cartan determinant. This negative unit is homogeneous over T₃. Its two tangent kernels are distinct lines, so the same two flag types continue to admit simultaneous homogeneous representatives under a change of loop lifts for every choice of their higher coordinates.

## Two modules which both avoid the original lines

For i=X,Y let δ_i=−a_i be its scalar Schur complement and b_i the number of coordinate axes in the tangent dual E_i. We have a_i≥4 and b_i∈{1,2} by the one-summand calculation. Set m_ij=dim X_j−dim Hom(X_i,X_j)≥0. This is a codimension since maps are determined by the image of one generator. The old row data of these summands differ only in the T₃ coordinate b_i (and an unused T₄ coordinate). Since the T₃ coefficient of both old columns after applying C⁻¹ is one, the off-diagonal Schur entries are −a_j+b_j−b_i−m_ij.

If b_X=b_Y then the two cross entries are at least as negative as the respective negative diagonal entries, and det S≤0. Otherwise take b_X=2 and b_Y=1. There can be no top map Y→X, since such a map would force E_Y⊃E_X. Hence m_YX≥1. Expansion gives

    det S = a_Y−a_X+1 − m_XY(a_X−1) − m_YX(a_Y+1) − m_XY m_YX < 0.

Thus in every characteristic two avoiding modules make the full determinant nonnegative, regardless of higher coordinates.

## Two incompatible lifts with exactly one line-mapping module

We use the following precise condition on lifts. Over T₃ the square layer W=J²/J³ has coordinate basis x_i². A module ideal prescribes a tangent kernel K_i=E_i^⊥⊂V, a square kernel N_i⊂W, and higher corrections ℓ_i:K_i→W/N_i. Its square dual is F_i=N_i^⊥. Simultaneous homogeneity under x↦x+quadratic is possible exactly when ℓ_X−ℓ_Y vanishes on K_X∩K_Y modulo N_X+N_Y. Indeed on their common domain two coordinates with equal reduction modulo N_X+N_Y have a common lift to W; choose such lifts linearly on a basis, extend on each of the two domains, and finally on V. The resulting linear map V→W is a change of loop lifts in T₃, whose products of two loops are unchanged. Conversely such a common change forces the compatibility equality.

If the mismatch is nonzero, E_X+E_Y is proper and F_X∩F_Y≠0. It also excludes both ideal inclusions, since an inclusion would make the two higher maps agree modulo the larger square kernel along the common tangent. All off-diagonal Hom maps then have radical image. Put B_i={j:δ_j∈E_i} and H_i={j:x_j²≠0 on X_i}. One has H_i⊂B_i, and H_X∩H_Y≠∅ by the nonzero common square functional.

Suppose X maps to at least one original line and Y avoids both. We claim the full Cartan determinant is nonnegative if their lifts are incompatible. The proof is a finite integer bound on dimensions, independent of characteristic.

For each i write e_i=dim E_i, s_i=dim F_i, h_i=|H_i|, σ_i=e_i+s_i−h_i. Let d_ij be the dimension of the nonsocle part of radical images of maps X_i→X_j. Its coordinate model consists of a coefficient vector a supported on H_j such that a·f∈E_i for every f∈F_j, where the dot denotes entrywise product of coordinate vectors. Indeed all active components of a first-radical vector can be assigned independently, and the condition that the tangent kernel of its source annihilates it is exactly the stated dual equation. The higher corrections and square relations in the source ideal act trivially on any radical vector.

Since E_X+E_Y has dimension at most three and X maps to a line that Y misses, e_Y≤2. If E_Y is coordinate-spanned then d_YX=|B_Y∩H_X|, by testing each coordinate separately. In both cases d_XY=|B_X∩H_Y|, as follows. When e_X=3, E_Y⊂E_X, so all H_Y coordinates are allowed. Otherwise e_X=2, since E_X contains a noncoordinate original line and at least one coordinate. Hence E_X is spanned by this line and one coordinate. Either E_X is coordinate-spanned, or a vector supported in H_Y cannot use the noncoordinate generator because H_Y misses at least one index in its supporting pair. These facts prove the formula. If E_Y is not coordinate-spanned, necessarily e_Y=2 and b_Y=h_Y=s_Y=1. Its unique active axis is shared with H_X. In this case we need only the inequalities 1≤d_YX≤h_X.

Here is the integer check in full. A subscript-free profile has a choice of axis set B, active nonempty H⊂B, e≤3, 1≤s≤h=|H| and flags f_p,f_q for inclusion of the two old lines. The indicator κ at each line is zero unless both its indices are in H. When both occur it is one if s=1 and zero if s=h. For intermediate s allow either value, which enlarges the tested set. These indicators encode coincident square directions for maps from an old line. The four used old-row coordinates r and transformed column c are

    u=8+e+s−4h+2(κ_p+κ_q),
    L=(e+s−8−5u)/2,    v=(L+κ_p−κ_q)/2;
    r=(4,4+|B|,1+f_p,1+f_q),     c=(u,1,v,L−v).

These formulas follow by subtracting and summing the L_p,L_q rows of C, or from the one-summand proof. For a pair with mismatch the exact Schur diagonal is 1+e_i+s_i−r_i·c_i, and its off-diagonals are σ_j+d_ij−r_i·c_j.

The [standalone verifier](../../../experiments/cartan-determinant-counterexample/incompatible_cyclic_pair_schur.py) runs over labeled H and B masks. For X it retains only axis and old-line flags consistent with the forced span, whose generators split over the two disjoint coordinate pairs. Thus adding a line and one of its coordinates forces the other coordinate; otherwise that line has dimension one disjoint from the coordinate generators. The dimension of the joint forced span with B_Y is at most three, with B_Y⊂B_X when e_X=3. The additional tests are H_X∩H_Y≠∅ and the dimension and inclusion restrictions stated above. No field enumeration is used. The resulting integer ranges are

| Avoiding E_Y | Cases | Minimum det S | Maximum det S | Cases with det S=0 |
|---|---:|---:|---:|---:|
| coordinate-spanned | 584 | −17 | 0 | 8 |
| other | 320 | −18 | 0 | 8 |

In particular none of the 904 allowed dimension choices has det S=1. Some choices need not be realizable. The argument proves nonnegativity of the full determinant for every incompatible mixed pair, rather than only for a particular scalar field or for the homogeneous examples considered above. Along with the previous two-line-mapping result, this leaves simultaneous linearization available for every remaining two-addition negative-unit case that could have finite global dimension.

In the simultaneous homogeneous case remove T₄ and take the degree-zero incidence algebra of the remaining cyclic quotients, as in the [grading and truncation proof](2026-11-20-044450-two-doubling-simple-resolutions-at-a-negative-ordinary-determinant.md). Finite global dimension would force determinant +1. Together the cases exclude all two cyclic additions of Loewy length three to this five-vertex generator over any field.
