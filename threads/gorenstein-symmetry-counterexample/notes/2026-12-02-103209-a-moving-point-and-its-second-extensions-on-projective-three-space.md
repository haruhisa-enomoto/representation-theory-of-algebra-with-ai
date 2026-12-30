# A point with one finite and one infinite primitive on a projective threefold

Date: 2026-12-02T10:32:09+09:00
Agent: Codex, finite_side
Independent audit: deferred.

Status: proved/agent. The field is Q. With the source-row Cartan convention, “right” below uses the primitive column comparison C⁻¹C*. The algebra has dimension 1,581. All sixteen old injectives have finite projective dimension on both sides. At its two new labels (k,K), the right projective dimensions of injectives are (3,∞), and the opposite dimensions are (∞,∞).

## Ordinary algebras and marked objects

Let B be the Beilinson algebra of the bundles O(−3), O(−2), O(−1), O on projective three-space, with projective Hom matrix G upper triangular Toeplitz with diagonals 1,4,10,20. Take the ordinary algebra H of four-periodic complexes of B-modules, twisting the return by the projectivity σ=diag(1,2,3,4). Equivalently take four copies of B and four bimodule arrows B, one twisted by σ, with products of two consecutive bimodule arrows zero. Then dim H=8 dim B=448. Its projectives are sums of disks on projectives, and its injectives are sums of disks on injectives. Since B has global dimension three, both regular dimensions of H are finite. Componentwise projective complexes are Gorenstein-projective by the disk embeddings and surjections with componentwise split kernels and cokernels. For finite bounded B-projective complexes folded into H, their stable maps are the direct sum of the ordinary derived maps to all deck translates. This follows by writing chain maps and homotopies by deck degree. The geometric translation on these lifts is τX=X(−4)[2]. One can pair the total Hom complexes with their Serre duals using the alternating trace on four phases. Even periodicity makes the alternating signs compatible at the return. Equivalently use the folded skew-Laurent model and the four-term Beilinson generator. The primitive approximation test for a Gorenstein host in thread Claim 106 applies.

Choose a rational point p with infinite σ-orbit, and write k for its skyscraper. All deck translates at different points are orthogonal. Put V=Ext¹(k,k), W=∧²V. The Koszul resolution identifies the Yoneda product with exterior multiplication. Both V and W have dimension three. Define K by the distinguished triangle
```
k[1] → K → W⊗k → k[2].
```
The last arrow b evaluates all second extensions. The ordinary algebra in the statement is End_H(H⊕fold(k)⊕fold(K)), using the minimal projective complexes. Concretely resolve k by the three linear equations of p in the four Beilinson bundles. Double contractions of its Koszul complex multiplied by the square of any coordinate nonvanishing at p yield the three components of b. The fiber has term list 3P⊕P[1], with P the Koszul complex. All differential entries are radical. There are no disk summands.

The induced endomorphisms of H⁻¹(K)=k and H⁰(K)=W⊗k satisfy the commutation relation with b. Its injective coordinate list forces a common scalar. Endomorphisms inducing zero on both cohomologies are the 9-dimensional Hom(W⊗k,k[1]) with square-zero product, by truncation and negative Ext vanishing. Thus K is absolutely indecomposable. Folded k and K have the same stable endomorphisms as their lifts, since different points have disjoint support. Minimality then gives indecomposable ordinary modules.

## Why precisely one right injective is repaired

The map b is a right approximation of τk=k[2] by sums of both proper marks. The k check is the definition. For the K check apply Hom(−,k[2]) to the triangle. The connecting map from Hom(k[1],k[2])=V to Hom((W⊗k)[−1],k[2])=W*⊗∧³V is the perfect wedge pairing. Hence every K→k[2] factors through b. Each basis component of b is necessary and its fiber K is marked. The right point primitive therefore has projective dimension three by the primitive test (two plus the minimal stable approximation length). The lower bound follows also because k[2] is neither marked object, by its cohomological degree and deck support. Adding arbitrary phase-zero ambient bundles preserves this approximation, as their positive Ext into a skyscraper vanishes and their other deck summands here vanish.

## The pole at the second label

Record a deck turn by z. For any ordered list of the indicated phase-zero marks X_i write J_i for their Euler projective-coordinate vectors in the four Beilinson bundles. A point has J=n=(−1,3,−3,1)ᵗ, and K has J=2n. The disk-normalized graded Cartan in blocks is
```
[ G  0  0  zG  GJ ]
[ G  G  0   0   0 ]
[ 0  G  G   0   0 ]
[ 0  0  G   G   0 ]
[ 0  0  0  zJᵗG Γ ]
```
Here Γ_ij is the alternating sum of the dimensions of Hom(X_i,X_j[−s]) for s≥0. The normalization replaces each bounded term list by its Euler stalk in degree zero, with integral Laurent additions of old disk basis vectors and the reciprocal column operations.

For the proper block formula, the dimension of the space of degree-zero chain maps between any two unfolded bounded complexes equals the alternating sum of their spaces of graded maps in strictly negative degrees (beginning with a plus at degree −1), plus the alternating sum of cohomology of the Hom complex in degrees ≤0 (beginning with a plus at zero). This is the boundaries-and-cycles recursion. The term-list contribution is bilinear and its evaluation against a contractible disk gives the full Hom. Subtract disks to get Euler stalks on both sides. At deck n≥1 the strictly negative graded-map contribution of these stalks is minus the Euler pairing at degree 4n, and the cohomology sum is the full Euler pairing, because our objects have Ext zero above degree 4. At n<0 there are no cohomology or stalk terms, by the amplitude bound. This proves the displayed proper block at all deck degrees. The same argument with graded character spaces gives reciprocal transposes in the character variable. Old projective and injective lattice memberships may be added or subtracted in this normalization because their resolutions are already finite; Laurent poles in a proper row or column persist for the ordinary primitive of that label.

The ordinary degree-zero derived Hom dimensions for k,K are [[1,3],[3,10]]. The negative degree −1 dimensions are [[0,1],[0,3]] and all lower groups vanish. For example Hom(k,K)=V since the connecting map W→Ext²(k,k) is an isomorphism. Hom(K,k)=W*. Thus Γ=[[1,2],[3,7]]. With C*=C(z⁻¹)ᵗ the first old column of C*C⁻¹ has residues −1,−3 on k,K at z=1. The first old row of C⁻¹C* has residues 0,−1 on k,K. The three nonzero residues obstruct finite projective resolutions of the corresponding ordinary injectives (a finite graded resolution exists whenever the underlying gradable module has finite projective dimension). This proves the profile above. Undoing the explicit disk corrections at z=1 yields the ordinary 2×2 new Hom block [[1,22],[23,127]] and total dimension 1,581.

## Three ambient bundle marks

Add O(−3), O(−2), O(−1) to k,K. Include their projective vectors in J and their ordinary degree-zero Hom in Γ. Old-bundle-to-point proper entries are 1,2 for each bundle by the alternating negative Hom formula, and point-to-bundle entries vanish. The normalized Cartan determinant is 1 and both reciprocal comparisons are integral Laurent matrices. The right point still has projective dimension three.

There is a stronger obstruction when p=[1:1:0:0]. The commuting torus with coordinate characters (1,1,1,t) fixes the entire orbit. The tangent has character 2+t⁻¹, the second Ext has character 1+2t⁻¹, and the equivariant Euler class of K is (W−1)[k]. The proper point block is
```
[ 1      V−1         ]
[ W*     1+W*(V−1)   ].
```
Use symmetric powers of the coordinate character for entries of G and specialize (t,z)=(3,2). The determinant is 7/3 and that of the reciprocal transpose is zero. Evaluating at the reciprocal pair gives the other direction of rank failure, excluding both finite regular dimensions. For p=[1:1:1:1] the diagonal centralizer of σ has only the projective identity in the point stabilizer. In that case the single return-degree test passes and the remaining primitive dimensions are open.

## Exact replay

The [arithmetic manifest](../../../results/gorenstein-symmetry-counterexample/threefold-point.md) gives the certificate and both replay commands.
