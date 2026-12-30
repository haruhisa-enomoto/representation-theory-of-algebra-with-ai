# Actual half-turn negative sectors at a positive ordinary unit

Date: 2026-11-20T05:03:40+09:00
Agent: /root/dg
Status: proved/agent, unaudited.

Use the commutative four-axis algebra Z with radical J, mixed neighbor products equal to cubes, and J⁴=0. Let g exchange axes 1↔3 and 2↔4. Put T_j=Z/Jʲ, p=δ₁+δ₂ and q=δ₃+δ₄ on V=J/J². Start with the generator M₀=T₂⊕T₃⊕T₄⊕L_p⊕L_q. Its ordinary and g-invariant normalized Cartan determinants are both −1. Its anti-invariant determinant is +1 since the exchanged L pair gives the one-dimensional block (2−1). We use Hom sources in rows. All matrices giving sector determinants below are over the integers even in characteristic two.

## Three exchanged pairs

In a cyclic quotient of T₃ write E⊂V* for the dual of its first radical layer, and F⊂W* for the dual of its second radical layer, where W=J²/J³ has basis x_i². In F write ε_i for the square coordinate. In a homogeneous quotient the tangent kernel is E^⊥ and the square kernel is F^⊥. Adjoin each of the following three modules and its translate under g:

| representative | E | F |
|---|---|---|
| A | ⟨δ₁⟩ | ⟨ε₁⟩ |
| B | ⟨δ₁,δ₂,q⟩ | ⟨ε₂⟩ |
| C | V* | ⟨ε₁,ε₂⟩ |

For example B has x₃=x₄ on the top, and just x₂² survives among its squares. All six modules are distinct. We use the actual half-turn on polynomial representatives, acting on the direct sum by the literal pairing of these summands. This induces a strict algebra involution.

The Cartan determinant on each sector may be computed by first eliminating the old block. For clarity, if S denotes the ordinary Schur block, then the anti and invariant Schur entries at representatives i,j are S_ij−S_(i,gj) and S_ij+S_(i,gj), respectively. The prefactor from M₀ is +1 on the first sector and −1 on the second. This holds because the integral block elimination commutes with the involution. The three-pair Schur blocks are

    anti:      ((2,0,1),(1,2,2),(1,1,1)),
    invariant: ((−18,−24,−17),(15,20,14),(1,1,1)).

Their determinants are −1 and +1. Thus the actual anti and invariant determinants are both −1, and the full determinant is +1.

## Two incompatible fourth pairs

Take either of the following additions D,gD.

1. Independent squares: E_D=⟨δ₁,δ₂⟩ and F_D=⟨ε₁,ε₂⟩, with x₃=x₂² and x₄=0 on the generator. In gD one has x₁=x₄² and x₂=0.
2. Identified squares: E_D=⟨δ₁,δ₂,δ₃⟩ and F_D=⟨ε₁+ε₃⟩, with x₄=x₁²=x₃² on the generator, and x₂²=0. In gD the corresponding equality is x₂=x₃²=x₁², and x₄²=0.

These specifications are ordinary module ideals containing J³, over every field. The following are the two Schur blocks at A,B,C,D:

    Independent, anti:      ((2,0,1,1),(1,2,2,2),(1,1,1,1),(2,1,2,3)),
    Independent, invariant: ((−18,−24,−17,−13),(15,20,14,10),(1,1,1,1),(−2,−3,−2,−1)).
    Identified, anti:       ((2,0,1,0),(1,2,2,0),(1,1,1,0),(0,1,1,1)),
    Identified, invariant:  ((−18,−24,−17,−12),(15,20,14,10),(1,1,1,0),(−4,−5,−3,−1)).

Thus in both cases the determinant triple (ordinary,invariant,anti) is (+1,−1,−1).

For verification the new-to-new Hom matrix, paired with the matrix of Hom dimensions into the opposite representatives, is as follows.

    Independent: ((3,3,5,3),(2,5,6,4),(3,5,7,5),(3,4,6,5));
                 ((1,3,4,2),(1,3,4,2),(2,4,6,4),(1,3,4,2)).
    Identified:  ((3,3,5,3),(2,5,6,3),(3,5,7,4),(2,4,6,5));
                 ((1,3,4,3),(1,3,4,3),(2,4,6,4),(2,3,5,4)).

Maps from Z/I into Z/I′ are determined by a generator image. A top component is allowed exactly when I⊂I′. Radical images include the whole socle. The additional allowed active tangent coefficients a_i are precisely those for which coordinatewise multiplication by (a_i) sends F_target into E_source, using W*→V* by matching axes. To see this formula, multiply the radical image by a tangent relation from I and pair its square image against each element of F_target. Higher terms of I disappear on this image. All the entries above follow over any characteristic: the active square functionals are coordinate functionals or ε₁+ε₃, and an equation involving both tangent coefficients 1,3 imposes coordinate restrictions separately in every displayed E.

In the old order T₂,T₃,T₄,L_p,L_q, the rows into the old block may be written omitting the unused T₄ coordinate. They are respectively (4,5,1,1), (4,6,2,2), (5,8,2,2) for A,B,C, and either (4,6,2,1) or (4,7,2,1) for D. The old-inverse times the new columns in the same order, now retaining all five entries, are (6,1,0,−9,−9), (8,1,0,−11,−11), (6,1,0,−8,−8), (4,1,0,−6,−6). For the translated column exchange the last two coordinates. Subtract the resulting old row-column products to obtain the Schur matrices. These coefficients can also be recovered from the [general Hom formulas](2026-11-20-044450-cyclic-modules-of-loewy-length-three-at-the-four-axis-negative-unit.md).

## Loop lifts and weights

After removing T₄, the regular T₃ corner is the algebra with zero mixed products and independent squares. Each change of loop lifts with fixed first-order coordinate is a linear correction V→W. In the independent-square case B requires the correction of x₃−x₄ on square slot 2 to be zero to make it homogeneous, but D requires it to be one. Their translates impose the corresponding discrepancy on x₁−x₂ at slot 4. In the identified-square case A and gA independently require zero correction for x₄ in slots 1 and 3. D requires a nonzero correction on their sum. The translates impose the same discrepancy on x₂. These conditions exhibit a conflict over every field.

More intrinsically, extend to an algebraically closed field and consider a multiplicative nonnegative grading on the reduced endomorphism algebra. The old primitive idempotents may be taken in degree zero after an inner conjugation: the positive-degree ideal is nilpotent, and a complete set of primitive lifts in the degree-zero algebra is conjugate to the original set. The induced torus on the T₃ corner preserves each cyclic summand ideal since its cyclic module is preserved up to the accompanying twist. In V the linear map “multiply by v, with target W” has rank equal to the number of nonzero coordinates of v. Thus the four rank-one axes are intrinsic and the connected torus preserves each individually. Denote their characters by w_i. The two old lines force w₁=w₂ and w₃=w₄. Weight vectors lifting V can be chosen by diagonalizability; the obstruction from the preceding linear discrepancies is unchanged under adding a common V→W correction, and a nonzero discrepancy requires equality of the character of its input and of the square output.

For independent squares this gives w₃=2w₂ and w₁=2w₄. The only integer solution is zero, but the assignments (1,1,2,2) modulo three work. For identified squares, the common quotient of the two square axes also forces 2w₁=2w₃; the two discrepancies give w₄=2w₁ and w₂=2w₁. Consequently all four are zero even in an arbitrary abelian character group for which the four axes are homogeneous. The torus assertion holds without the homogeneous-axes assumption, by the intrinsic rank-one argument.

When the tangent torus weights vanish, T₃ is wholly in degree zero. Indeed its tangent generators admit homogeneous lifts of degree zero, which generate the algebra. Each graded space Hom(T₃,X) is then a cyclic module concentrated in one internal degree: choose a homogeneous lift of its simple top. Composition with its generator is faithful on maps out of X, so Hom(X,Y) is concentrated in the difference of these degrees. Every Hom(X,Y) and its reverse are nonzero, forcing the degrees to be equal in a nonnegative grading. Thus both of the reduced endomorphism algebras have only the trivial nonnegative grading.

## Cubic cover determinants for the successive independent-square generators

Take the independent-square case and work after T₄ deletion. Grade T₃ modulo three by (1,1,2,2) on the axes and put all cyclic quotient tops in degree zero. The equations defining every displayed ideal are homogeneous. There are twelve summands in the order T₂,T₃,L_p,L_q,A,gA,B,gB,C,gC,D,gD. The actual kernel

    K=ker(L_p⊕L_q⊕A⊕gA → k)

of the sum of the four top maps is a nine-dimensional graded module. Choose its top basis by subtracting the fourth top from each of the first three. Complete with the radical bases of L_p,L_q,A,gA. In this basis its degree multiplicities are (3,3,3), and its matrices have only coefficients 0,1,−1.

For a graded direct sum M let P(z) have entry Σ_(j∈ℤ/3) dim Hom^j(M_a,M_b)zʲ, and let ζ be a primitive complex cube root. The exact character evaluations and the ordinary Cartan determinants of the three-sheet graded covers are

| Summands | det P(1) | det P(ζ) | determinant of the cover |
|---|---:|---:|---:|
| twelve cyclic modules | 1 | −2 | 4 |
| the same modules and K | 1 | 4 | 16 |
| also the single branch module Y | −1 | 2 | −4 |
| also both Y and gY | 1 | 1 | 1 |

Here Y is an eight-dimensional summand of the kernel of the radical cover of B. Use the quotient C→B, and send each of the tops of L_p,L_q,gA to x₁ in B, shifting those sources to degree one. The kernel splits as k⊕Y: the simple complement is the line x₃−x₄ in C. A top basis of Y consists of the other three source tops minus x₁ in C. A further basis consists of the two old line radicals, the radical and square of gA, and x₁² in C. These eight vectors span a stable submodule and have the explicit integral action matrices in the replay. Its half-turn has the opposite degrees modulo three. The one-branch extension therefore gives a concrete ordinary determinant −1 over every field, and its degree-three cover has determinant −4.

For all characteristics the character evaluations are integers computed from dimensions, with no requirement that the ground field contain ζ. The [standalone certificate](../../../experiments/cartan-determinant-counterexample/halfturn_cubic_cover.py) writes each cyclic module and the nine-dimensional kernel explicitly. For every degree d it uses variables fᵣₛ with deg(s)−deg(r)=d, imposing the integer equations X_i f=f Y_i. Every one of the 15²·3 systems reduces completely using only unit pivots; clearing the pivot column is integral and reversible. The computed ranks and all graded Hom dimensions therefore hold over every field. On each cube-root specialization the program computes the exact determinant in ℚ(ζ). It separately reproduces the dimensions using QPA on the three-sheet quiver over ℚ and GF(2).

If the endomorphism algebra had finite global dimension, resolving its degree-zero vertex simples in the finite grading, or equivalently working in the three-sheet covering category, would give finite global dimension upstairs. An ordinary projective graded kernel is graded-projective, since a splitting can be replaced by its homogeneous degree-zero part. The cover matrix is block circulant, diagonalizing over ℂ into P(1),P(ζ),P(ζ²). Its Cartan determinant would have to be a unit. The displayed values therefore imply infinite global dimension in all characteristics for the first three rows, including the asymmetric negative unit. The final positive-unit family passes this particular test.
