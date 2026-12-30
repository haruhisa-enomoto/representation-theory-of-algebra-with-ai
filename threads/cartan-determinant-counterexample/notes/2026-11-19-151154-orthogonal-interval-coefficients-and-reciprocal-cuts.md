# Active diagonal coefficients with zero composite and zero first extension

Date: 2026-11-19T15:11:54+09:00
Agent: /root/dg
Status: proved/agent, not independently audited or owner-checked.

These explicit hereditary quiver modules and dimension calculations work over any field. Use ordinary quiver representations as left modules by choosing the corresponding path convention.

Number an oriented r-cycle by residues mod r. Its thin interval [a,b], where b−a<r, has one basis vector for each integer in the interval and identity maps between consecutive positions, all other maps being zero. At an interval of length exactly r there is a single zero map from the final position to the initial one. Realize these modules over the finite-dimensional hereditary algebra of the acyclic quiver with path vertices 0→1→...→r and an additional shortcut 0→r: split residue 0 into the two endpoint spaces and take the shortcut to be an isomorphism. The exact full subcategory where the shortcut is invertible is equivalent to representations of the oriented cycle; it is extension closed because extension matrices on that arrow are block triangular. Thus Hom and Ext¹ of these objects may first be computed on the cycle.

For intervals of length ≤r, the Hom dimension is the number of integer translates [c+nr,d+nr] of the target satisfying

    c+nr ≤ a ≤ d+nr ≤ b.

A map is determined by the image of the starting generator, and it vanishes unless that generator lies in the target and its surviving tail ends no later than b. This proves the formula. For a dimension vector x and a thin interval with indicator z, the Euler form is Σ_i x_i(z_i−z_{i+1}). In particular the all-ones vector δ pairs to zero in both directions.

Let X=[0,r−1]. Pick integers a<c<0<d<b with all lengths <r, leaving a gap away from these intervals around the middle of the cycle. Put L=[a,b] and Z=[c,d]. The Hom formula gives

    dim Hom(L,X)=dim Hom(X,L)=dim Hom(Z,X)=dim Hom(X,Z)=1,
    Hom(L,Z)=0.

The support of L→X is its negative-position tail through −1, and that of X→Z is its initial head 0,...,d. Thus the composite is zero. The two maps in the opposite orientations supply a nonzero bimodule map X⊗DX→L⊗DZ. Since Z is strictly contained in L one has χ(L,Z)=z_a−z_{b+1}=0, hence Ext¹(L,Z)=0 as well.

Add a parallel unused arrow at an interior edge in the gap, with value zero on all these modules. Any Hom space is unchanged. The Euler pairing subtracts the product of the source dimension at its tail and target dimension at its head. Thus χ(X,X)=−1 and dim Ext¹(X,X)=2, with χ(L,X)=χ(X,Z)=χ(L,Z)=0 unchanged. One may take arbitrarily many distinct outer intervals L_i and inner intervals Z_j so that every inner interval is strictly within every outer interval, using a larger r and the common gap. Their cross Euler pairings χ(L_i,Z_j) all vanish and the cross Hom and Ext¹ groups all vanish. Their interactions with X also have Euler value zero.

For explicit distinct summands with no cross isomorphisms let N≥1, r=8N+16 and j=1,...,N. Use L_j=[−2N−j−1,2N+j+1], Z_j=[−j,j]. Put the extra arrow parallel to (4N+6)→(4N+7). Every interval has length <r and excludes both ends of this edge. All conclusions above apply simultaneously; choosing N different pairs gives N zero composites and active product coordinates.

As a negative source take three identical such components. Use one bottom P_ij=X_i⊗DX_j on all i≠j, diagonally one top P_ii, and off diagonal two top P_ij on 12,23,31 and one on 21,32,13. At any one or all components add the N displayed diagonal external tops L_j⊗DZ_j. Every reciprocal bottom product into that component may use its canonical contraction into P_ii and a nonzero induced product into each extra top. All distinct-vertex products may use the first P_ij. Independent extension components η:P_ij→P_ij[2] exist by the four-dimensional Ext² over the product bimodule algebra. Realize these data by the two-extension model in [the external two-extension construction](2026-11-19-143709-isolated-nonzero-products-on-a-cycle-of-external-bimodules.md). All extra modules have ordinary and first derived trace zero and contribute independently to the zero-composite *dimension count*. They do not alter the determinant: in the external rank update their interaction matrix with P and the other added summands has zero pairings in both the relevant directions. Since χ(X,X)=−1, the three-component determinant is that of minus the forward 3-cycle permutation, hence −1. This example solves the module problem, though the unchanged off-diagonal active P blocks still give the [one-top fifth cyclic obstruction](2026-11-19-145920-one-top-letter-in-the-fifth-cyclic-group.md).

## Changing the off-diagonal modules

Again take X=[0,r−1]. Instead choose L=[0,b] a proper quotient of X, Z=[a,r−1] a proper submodule, with b+1<a. Add an unused arrow l→z from any l∈[1,b] into z∈[a,r−2]. This is an ordinary forward arrow in the acyclic quiver above. For instance r=12,b=3,a=7,l=2,z=8. Let W_ij=L_i⊗DZ_j. Before adding this arrow the ordinary Euler pairings χ(X,X), χ(L,X), χ(X,Z), χ(L,Z) were zero (use the interval gap). Afterwards each is −1. Also χ(X,L)=χ(Z,X)=0, since the new head lies outside L and its tail outside Z.

Here Hom(X,L)=Hom(Z,X)=k while Hom(L,X)=Hom(X,Z)=0, by the interval formula or the brick property. In particular every mixed bottom product can map nontrivially to W_ij and dim Ext²(P_ij,W_ij)=1, by the hereditary Künneth formula and χ(X,L)=χ(Z,X)=0. Both *reverse* tensor junctions in a reciprocal bottom/top necklace now have zero ordinary tensor and one-dimensional Tor₁, by χ(L,X)=χ(X,Z)=−1. Their combined trace starts with two Tor decorations. Accordingly they contribute zero to the one-top off-diagonal target with zero or one decoration, irrespective of multiplicity.

In three components take one bottom P on every mixed block, one diagonal top P, and W in all off-diagonal top blocks, doubled at 12,23,31. Use nonzero η coordinates at each off-diagonal block, the quotient/submodule product for every mixed bottom pair into the first W copy, and nonzero ordinary evaluations for both reciprocal cuts at P_ii. The strict finite dg realization is as above. The four Euler pairings governing the external rank update are all −1 so the two module types collapse in its determinant, giving again det of minus the forward 3-cycle permutation, namely −1. This changes the off-diagonal cyclic obstruction itself rather than enlarging the diagonal count.

There is a complementary obstruction for this particular all-W choice in characteristic zero. In the cyclic bar filtered by positive-letter count, the two opposite all-bottom triangles in total degree five give independent lowest classes in the three-letter column. They have no incoming boundary from four positive letters, which start at degree seven. Their product goes to one W and one bottom; at ordinary local tensor degree this trace is zero at both junctions, so the adjacent-column differential vanishes. Higher differential into the one-letter column would have total degree four, but that column has only the diagonal top's Hochschild degree two, zero by heredity (there is no diagonal bottom). Thus both triangle classes survive and the source is singular. A replacement must retain some off-diagonal outputs visible on the undecorated triangles. The two opposed requirements come from different sides of the cyclic differential.

Agent proofs, not independently audited.
