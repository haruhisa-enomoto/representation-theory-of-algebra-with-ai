# Two Kronecker pencils prove Asai for every seven-term cubic

Date: 2026-11-18T14:37:27+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

**Theorem.** Let A be a finite-dimensional algebra which, over the algebraic closure of its field, has a four-layer acyclic quiver presentation with a single cubic relation from the unique source to the unique sink. If the relation has at most seven path terms in some geometric arrow bases, every bicompact torsion pair for A is functorially finite. In the cubic test for the unrestricted conjecture a counterexample consequently needs at least eight terms in every geometric arrow basis.

The [seven-term support theorem](2026-11-18-143420-seven-cubic-terms-in-positive-characteristic-and-four-normalized-tensors.md) settles positive characteristic and leaves four normalized tensors in characteristic zero. The following criterion for a tensor on three spaces of dimension three also applies beyond the support bound.

## A rank-two marked slice

Choose one axis of a trilinear tensor to be the middle arrows. By the [equivalence of arithmetic openness under cyclic cuts](2026-11-18-143029-cyclic-cuts-of-a-cubic-tensor-and-seven-terms-with-two-repeated-arrows.md#the-same-matrix-on-neighboring-cuts), any axis will do. In this criterion each axis consists of three used parallel arrows. Let A₀,A₁,A₂ be their three scalar matrices on the other two arrow spaces. Choose bases so that A₀=diag(1,1,0). Write F(u)=u₁A₁+u₂A₂, a matrix of linear forms on a projective line. Assume its bottom row spans the two-dimensional space of linear forms. With v=(v₁,v₂) the coordinates of a second projective line, form the matrix

    H(u,v) = [ F(u)[:,3]  |  F(u)[:,1] v₁ + F(u)[:,2] v₂  |  (v₁,v₂,0)ᵗ ].

Columns are numbered starting at one. The determinant defines a curve C of bidegree (2,2) in the product of the lines. Either of the following conditions suffices for uniform arithmetic openness of the representation schemes in characteristic zero, in the sense of one arithmetic localization for all dimensions.

1. C is smooth and geometrically integral and the two involutions of its degree-two projections generate a finite group.
2. C is the union of the graphs of two projective isomorphisms f,g, with f⁻¹g of finite order greater than one. The matrix H has rank two at their intersection points.

These conditions are imposed over the geometric field. The proof spreads the data over a finitely generated subring of this field. All unused arrows give free matrix factors.

To see what H measures, write Y=(A,B;X₁,X₂) for the two unmarked middle maps from A to B. Substitute X₁,X₂ for u₁,u₂ in F and denote its resulting rows by F_i:A³→B. Put H₀=ker F₃, and on a second Kronecker quiver take the representation D(Y) with spaces H₀ and A⊕B and arrows

    w ↦ (w_i,−F_i w),   i=1,2.

For the marked map G:A→B the middle relation matrix is F(X)+diag(G,G,0). Its kernel K sits in H₀. Take J to be the span of the images of K under the two displayed arrows. It lies in the graph of G. Conversely, for a subrepresentation (K,J) of D(Y), require J to be spanned by the two incoming images and its projection to A to be injective. Extending the resulting map from its projected subspace to all of A allows arbitrary affine choices. The condition that the middle matrix have kernel exactly K is open. The outer arrows over a constant middle rank are given by choosing an image subspace, a surjection, a lift and an annihilating map. These choices cover all points of the cubic representation schemes. [The simultaneous middle-kernel construction](2026-11-18-142707-simultaneous-middle-arrow-kernels-prove-asai-for-all-six-term-cubic-pairs.md#shared-middle-arrows-in-several-endpoint-relations)

It suffices to parametrize the maps from any auxiliary Kronecker module Z=(S,T;z₁,z₂) to D(Y) in families through every given pair of modules and maps. Vertexwise injectivity then gives their subrepresentations on an open set. An auxiliary morphism has vertex maps S→H₀ and T→A⊕B. Write the latter as (h,b) and the third coordinate of the former as a. Its first two coordinates must be hz₁,hz₂. The remaining equations on a:S→A, h:T→A and b:T→B are

    F_i3 a + F_i1 h z₁ + F_i2 h z₂ + b z_i = 0,   i=1,2,
    F_33 a + F_31 h z₁ + F_32 h z₂ = 0.

Here F_ij is the corresponding linear combination of X₁,X₂. This is the evaluation of H on Y and the dual Kronecker module Zᵛ=(T*,S*;z₁*,z₂*). In particular its kernel splits as a direct sum over every pair of indecomposable summands, one from each module. The bottom-row assumption gives im F₃=X₁(A)+X₂(A). The dimension of this image is fixed on each Kronecker type, independently of the field. The image is B except on the simple at B, where it is zero. Thus H₀ also has constant rank on the families below.

## Cohomology gives the block ranks

Use the following realizations of the indecomposable Kronecker modules on a projective line. For a sheaf E on the line the two arrows are multiplication by its homogeneous coordinates from Hʲ(E(−1)) to Hʲ(E). Take E=O(n), j=0 for dimensions (n,n+1), and E=O(−n−1), j=1 for dimensions (n+1,n), for n≥0. For a regular block of length l take E to be the structure sheaf of the length-l thickening of its parameter point, with j=0. In the monomial bases for sections and their duals the two line-bundle models give the consecutive inclusions and projections. On the affine chart of a parameter the two maps on its thickening are the identity and multiplication by a scalar plus a single nilpotent Jordan block, in either order according to the chart. These are all blocks by Kronecker normal form. [Szántó and Szöllősi, §2](https://arxiv.org/abs/1309.4710v1)

On the product surface H defines a two-term complex, in degrees −1,0,

    O(−1,0) ⊕ O(−1,−1) ⊕ O(0,−1) → O³.

The map is injective as a sheaf since its determinant is nonzero. At every smooth point of C it has rank two, since corank at least two makes the determinant and all its first derivatives vanish. Condition 2 imposes the same rank at the two intersections. In either situation a unit two-by-two minor reduces the map locally to diag(1,1,det H) up to units. The cokernel is a line bundle L on C, pushed forward to the product. Its Euler characteristic is 3 by the displayed resolution.

Let E and E′ correspond to indecomposable summands of Y and Zᵛ with cohomology degrees j,j′. Tensor the displayed complex with their exterior product. Each term has cohomology only in degree j+j′ by the product formula, and the induced map there is exactly the three-row evaluation system. Its kernel dimension is the dimension of hypercohomology in degree j+j′−1. This determines the nullities in arbitrary dimensions as follows.

* For two line bundles O(d), O(e) use the ordinary cohomology of L(d,e) on C. On a smooth C of genus one its degree is 3+2(d+e), always nonzero. Riemann–Roch and duality give h⁰=max(3+2d+2e,0), h¹=max(−3−2d−2e,0). In condition 2 let the two restrictions of L have degrees a,b. The two copies of the projective line meet at the two distinct fixed points of f⁻¹g, transversally in characteristic zero. The normalization sequence gives a+b=3. The twisted component degrees are a+d+e,b+d+e. To impose agreement at the two intersections, the image of the sections from a component in the two fibres has dimension zero, one or two according as its degree is negative, zero or positive. The only possibility for dependence on the gluing constants would be both degrees zero, which their odd sum excludes. Thus h⁰ and h¹ are again determined by the degrees. The component degrees persist on one arithmetic open.
* For a regular block of length l on one axis and a line bundle on the other, each projection of C is finite flat of degree two. For condition 1 this follows from a finite degree-two map of smooth curves. For condition 2 it follows from the equation of bidegree (2,2) with no fibre component and its constant fibre length. Multiplication by the local parameter of either base line is a nonzero divisor on L. Consequently restricting the resolution to a thickened fibre introduces no negative cohomology sheaf. Its cokernel is a sheaf of length 2l with all cohomology in degree zero. The desired nullity is 2l if j+j′=1 and zero otherwise.
* For two regular blocks of lengths l,m use the coordinates x,y vanishing at their two parameters. The local restriction has source and target of equal finite dimension 3lm over the field. The kernel consequently has the length of the cokernel L/(xˡ,yᵐ)L there. This is zero off C. At a smooth point of C it is min(l e₁,m e₂), where e₁,e₂ are the two projection indices there, by taking orders in its discrete valuation ring.

At a crossing in condition 2 identify the lines using f. The two branches are the identity graph and the graph of ρ=f⁻¹g. In a local parameter x at the common fixed point, the completed local ring is the pairs of series in x with equal constant terms. The parameter y on the second line has leading coefficients 1 and q on the branches, choosing the same local coordinate on both lines. Here q is the derivative of ρ at the fixed point and has finite order. The colength of (xˡ,yᵐ) is 2 min(l,m) for l≠m: dividing the higher power by the lower gives zero constant term on both branches and so gives an element of the local ring. For l=m the colength is 2l when qˡ=1 and 2l−1 otherwise. Indeed (y/x)ˡ then either belongs to the local ring with nonzero equal residues or spans the whole normalization together with the local ring, whose codimension is one. This computation treats arbitrarily thick blocks at the intersections after a single localization preserving the orders of the two derivatives.

## Lifting all regular parameters together

In condition 1 let σ and τ be the involutions of the projections. Spread the curve, its finite double covers, the finite group Γ they generate and its action, after one localization. The fibres may be taken smooth and all distinct group elements and their relations persist. In characteristic zero the fixed scheme of each nonidentity element is finite and reduced or empty. Indeed a nonidentity finite-order automorphism of a smooth curve fixing a point cannot have derivative one there: the first nonzero higher coefficient in its power-series expansion would be multiplied by the order on iteration. Identity on the completed local ring forces identity as a map. By properness and spreading, the finitely many fixed points may be taken as disjoint étale sections, after adjoining their coordinates and localizing; all stabilizers on these sections stay constant. The complement in the relative smooth curve has trivial stabilizer throughout. Invert two so ramification on each double cover is exactly its involution's fixed set, with index two.

For a given geometric module pair choose on C a point over each regular parameter, on the corresponding projection. Partition the chosen points into Γ-orbits. Pick one representative per orbit, writing the chosen points as its prescribed translates. Take representatives with nontrivial stabilizer on their sections; allow the others to move on the complement. Use the open subset of the product where distinct representatives have disjoint orbits. These smooth families pass through every specified configuration. Equalities of projected coordinates and membership of a cross-axis pair in C are constant throughout the family. Indeed the fibre of each projection over a geometric coordinate consists of one point and its involution translate. An incidence occurs precisely when these two finite fibre sets meet. Each such equality is determined by the representatives' orbits and stabilizers, as are the two indices at every incidence. In condition 2 one applies the same construction directly on the projective line to the finite cyclic group generated by ρ. A pair belongs to the graphs exactly when its two coordinates, after identification, are equal or related by ρ. Their simultaneous membership is the fixed-point condition.

Over these parameter spaces the line blocks and the families of point thickenings furnish the Kronecker modules locally in frames. By the preceding calculations all block nullities and the rank defining H₀ are constant. The parameter spaces are smooth over a reduced arithmetic base, so constant geometric rank gives kernel vector bundles by the minor charts. Taking direct sums and changing frames now covers every pair Y,Z. The Hom bundle covers every specified map, and the open conditions and affine choices for the marked map and the outer arrows described above cover all geometric representations. Every chart is universally open over the same base. A union of such charts covering geometric points after every base change proves universal openness of the projections in every dimension. [Arithmetic specialization for Asai](../CLAIMS.md#46-quadratic-relation-quivers-and-arithmetic-specialization-give-every-field-cases)

## The four normalized tensors

Use the order and zero-based labels of the [four-support table](2026-11-18-143420-seven-cubic-terms-in-positive-characteristic-and-four-normalized-tensors.md#two-eigenbasis-gradings-and-the-four-characteristic-zero-possibilities). For each take the first word as middle axis. The marked label in the four cases is respectively 1,1,1,2. In each case take the other two labels in increasing order for the two entries of u. Use row orders 021,021,021,120 and column orders 021,012,012,120 on the second and third axes. These permutations put the marked slice into diag(1,1,0). On the affine chart u=(u,1), v=(v,1), direct substitution gives

| Case | Matrix H, by rows | det H |
|---|---|---|
| 1 | (0,u,v), (u,1,1), (1,uv,0) | u²v²+u−v |
| 2 | (u,0,v), (1,u,1), (0,uv+1,0) | −(u−v)(uv+1) |
| 3 | (0,u,v), (1,uv,1), (u,1,0) | u²(1−v²)+v |
| 4 | (u,uv,v), (1,0,1), (0,uv+1,0) | −(u−v)(uv+1) |

The bottom rows of F span both linear forms, as seen also from the first two entries of the bottom row of H in homogeneous coordinates. For case 1 an affine singularity in characteristic zero would require v=−u and both u³=−2 and u³=−1/2. At u=∞ the equation in t=1/u is v²+t−t²v, and at v=∞ the equation in s=1/v is u²+us²−s. Both points are smooth and there is no point at (∞,∞). Put w=1/(uv) on the dense torus. Exchanging the root on the first projection replaces v by w, while on the second projection it replaces u by −w. Their consecutive application sends (u,v,w) to (−v,w,−u) and has order three. Thus the group has order six.

In case 3 the affine partial in u is 2u(1−v²). The only possible affine singular point on the equation is (0,0), where the partial in v is one. The chart at u=∞ gives 1−v²+t²v and that at v=∞ gives u²(s²−1)+s, with smooth points on both boundaries and no common infinity. Both smooth curves are geometrically integral: neither projection has a whole fibre, and distinct components dominating both lines would intersect by their positive bidegrees. The two changes on case 3 are v↦−1/v and u↦−u. They commute and generate a group of order four. These establish condition 1.

Cases 2 and 4 have the identity graph and v=−1/u. The relative involution has order two and has fixed points u=v=±i with derivatives −1. At either point the first two rows of H are independent, by the middle entry u in the second row of case 2, or uv in the first row of case 4. The bottom row vanishes. Thus condition 2 holds in both.

Each of the four normalized tensors has the asserted arithmetic openness, which transfers to the original cyclic cut. The specialization theorem gives Asai for every pair on these geometric characteristic-zero algebras. Geometric equivalence to a normalized tensor suffices by [scalar descent](../CLAIMS.md#5-algebraic-scalar-extension-preserves-bicompact-pairs-and-reflects-functorial-finiteness). Together with the support theorem this gives the stated seven-term result over every field.
