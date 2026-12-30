# The arithmetic genus and punctual marks on a rational plane curve

Date: 2026-12-02T10:25:09+09:00
Agent: Codex
Status: proved/agent. No independent audit.

Let a geometrically integral plane curve of degree D over a characteristic-zero field have normalization ν:P¹→C. Use the 90-dimensional period-three algebra of the plane with identity return. Mark two consecutive normalization sheaves U=ν_*O(a), V=ν_*O(a+1), and distinct nonzero finite-length sheaves Z_j supported at split points, all in phase zero. Take folded projective representatives and the old projectives, as in the [periodic construction](2026-12-02-091302-period-three-koszul-bands-at-a-fixed-point.md). Set
```
G_ij = dim Hom(Z_i,Z_j),       l_j = length Z_j,
c_j  = dim Hom(V,Z_j) = dim Hom(U,Z_j).
```
The last equality follows from local triviality on the normalization above the support. Assume G is invertible over ℚ, allowing an empty block. If either regular injective dimension of the ordinary endomorphism algebra is finite, then
```
l + GᵗG⁻¹ l = c,             lᵗG⁻¹l = (D−1)(D−2)/2.
```
For a symmetric G the first equation is simply c=2l. The second equation makes the local numerical contributions add up to the arithmetic genus of the curve.

## The two residues

Use the disk and proper blocks of the [graded Cartan calculation](2026-12-02-093849-proper-resolutions-on-the-coordinate-triangle.md). Write r=(1,1,0,…,0)ᵗ and u=(a+1,a+2,lᵗ)ᵗ, the latter being the column of Euler characteristics on the plane. The proper degree-zero Hom matrix H has upper left block h=[1 2;0 1], upper right block with both rows cᵗ, lower left zero, and lower right block G. Indeed maps between normalization sheaves are linear over the normalization: they are so on the generic fibre, and the target is torsion-free. Riemann–Roch on the plane gives E=−D²rrᵗ for the surface Euler pairing. The Schur complement is S=H−zE/(1+z). Since H⁻¹r=(−1,1,0,…,0)ᵗ, its determinant is det H. In particular the full determinant is det G times (1+z)³, so either graded lattice inclusion would force equality: the inclusion matrix, if Laurent integral, has Laurent-unit determinant.

In source-row convention the proper coefficient block for the reciprocal comparison is
```
Y = HᵗH⁻¹ + D²rrᵗH⁻¹,             Yr=−r.
```
These identities follow by multiplying Y by (1+z)H−zE. In the disk rows the remaining pole, at z=−1, vanishes exactly when (I+Y)u + 3Dr = 0. Indeed the three Euler pairings of O(i), i=0,1,2, with a proper mark j are u_j−iDr_j. The disk numerator there is the sum of the Beilinson projective coefficient rows for the mark after the Serre functor and Y times the original coefficient rows. The right multiplication in the source-row formula corresponds to the **inverse** Serre transformation on the mark, replacing its Euler characteristic by u_j+3Dr_j (the shift [−2] has positive sign). Explicitly these rows are KᵗG_BᵗG_B⁻¹ and YKᵗ, where G_B is the upper triangular Cartan of the three Beilinson projectives, and G_B K has rows uᵗ, (u−Dr)ᵗ, (u−2Dr)ᵗ. Since Yr=−r, all three equations reduce to the one displayed.

With b=cᵗG⁻¹l, the first two entries of (I+Y)u+3Dr are both b−2−D²+3D; the remaining entries are l+GᵗG⁻¹l−c. Substituting the latter equation into cᵗG⁻¹l gives 2lᵗG⁻¹l. This proves the two necessary conditions. They remove the rational pole; integrality of all coefficients may still require a separate check.

## A quartic with an ordinary triple point

For a split rational plane quartic having one ordinary triple point p and otherwise smooth, allow any distinct split curvilinear subschemes of the plane as marks Z_j=O_(Z_j), without requiring that the subschemes lie on the curve. In this case the only marking passing the full integral return-graded Cartan test consists of the three length-two tangent jets at p, one along each branch. For instance take the quartic
```
ZXY(X−Y) + X⁴+Y⁴ = 0
```
over ℚ. Its normalization sends [s:t] to [sA:tA:−(s⁴+t⁴)], where A=st(s−t). Projection back to [X:Y] is an isomorphism off p=[0:0:1]; the three distinct zeros of A give the smooth branches there.

To prove necessity, the Hom dimension between two curvilinear structure sheaves is their intersection length, because either target is a finite Frobenius algebra. Their matrix is nonsingular for any distinct such jets: over each support, trace the chain of successive truncations of each jet, including length one. The number of common nonzero truncations of two jets equals their intersection length, as ideals on either jet are the powers of its parameter. The incidence vectors of these chains have this Gram matrix and are independent by their distinct terminal truncations, in decreasing length order. At a smooth point c_j≤l_j and away from the curve c_j=0, so no mark occurs there. At p a length-one jet has c_j=3. For a jet of length h≥2 in a direction different from all three tangents, c_j=3. In a branch direction the other two branches each contribute one and the matching branch contributes at most h. Thus c_j=2h forces h=2 in a branch direction. There is one such jet per tangent. For n of these jets G=I+11ᵗ, l=2·1, and lᵗG⁻¹l=4n/(1+n). The genus three equation forces n=3.

For these three jets G⁻¹c=1 and G is symmetric. Therefore Y is integral: its upper right block is −hᵗh⁻¹(1,1)ᵗ cᵗG⁻¹, its lower right block is the identity, and the other blocks are integral. The two residues vanish. In the disk comparison division of the integral numerator by 1+z stays integral when its residue vanishes. The old injectives already have finite projective dimension in both orientations. Thus all rows pass, and the Laurent-unit determinant ratio gives equality of the two lattices.

## What a primitive resolution would have to avoid

At this triple point, the residue-field sheaf k_p in **every** phase has infinite proper resolution dimension, and also infinite proper coresolution dimension. These are tests of a possible direct summand of a relative kernel or cokernel; k_p is not among the three marked jets.

To see this, add the extra column for k_p[m] to the disk elimination. For m=0 the Schur column is (3,3,1,1,1)ᵗ; for m=1 it is (0,0,1,1,1)ᵗ. Indeed all plane Euler pairings with the point vanish, and Ext¹−Hom=Ext² for m=1, computed by Serre duality. The bottom three equations of Sx give x_jet=G⁻¹1=¼·1 in either case. No graded projective resolution can have these coefficients. For m=−1 the entire Schur column vanishes: the first potentially nonzero weight takes the full alternating sum of Ext⁰, Ext¹, Ext². Hence x=0. A finite graded resolution would then give [k_p[−1]]=0 in K₀(P²) after unfolding and discarding the contractible disks. Its Euler characteristic is −1.

For coresolutions use the extra row, obtained by placing k_p[m] in the source. For m=0 its curve part vanishes; for m=−1 this part is (3,3) by Serre duality, and its three jet entries are one in both cases. Solving yS with this row as right side gives curve coefficients (0,0) or (3,−3), respectively. Their sum vanishes and hence the jet equations once more give ¼·1ᵗ. For m=1 the whole row vanishes and the restriction to the disk category yields the same nonzero Euler-class contradiction. One can see this last restriction by dualizing a finite resolution of the left represented module Hom(k_p[m],−); its disk restriction is the Nakayama transform of k_p[m], whose class is still nonzero. Here the deck is [3], so these three tests give all phases.

More generally, if all phase-zero sheaf marks in the plane have zero rank and their proper Schur matrix is nonsingular, the same vanishing column and disk restriction obstruct a finite proper right resolution of W[−1] for every nonzero finite-length sheaf W. The corresponding left test obstructs a finite proper coresolution of W[1]. This generalization allows any projective return automorphism: every translate of W still has zero Euler pairing against every mark. After unfolding, the class of W has positive length.
