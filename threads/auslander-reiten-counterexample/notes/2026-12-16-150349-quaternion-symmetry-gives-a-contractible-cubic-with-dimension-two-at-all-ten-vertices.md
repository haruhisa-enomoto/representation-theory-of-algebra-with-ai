# Quaternion symmetry gives a contractible cubic with dimension two at all ten vertices

Date: 2026-12-16T15:03:49+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check.

Let k have characteristic different from two and contain a unit q of infinite order. The following example works over ℚ and over 𝔽ₚ(t) for all odd p. There is a split basic algebra A of dimension 200 and a pure-boundary cubic X of dimension 20 with dimension two at every vertex. The [injective linear test](2026-12-16-144047-killing-all-positive-self-extensions-when-a-brick-is-generated-on-one-dimensional-components.md) fails both for X and for its dual. Nevertheless a finite surjection exists making X itself exceptional of infinite grade. We use the [repeating complex construction](2026-12-16-145307-a-repeating-complex-gives-a-finite-ordinary-contraction.md) and no previously supplied counterexample.

Here is the divisibility obstruction to the linear test. For any scalar rigid brick X over a split basic algebra, suppose all vertex dimensions are multiples of b>1. For any finite injective I, the dimension of Hom(X,I) is a multiple of b by decomposition into indecomposable injectives. In the notation of that test,

    dim D₀ = dim Hom(X,I¹) − dim Hom(X,I⁰) + 1 ≡ 1 mod b,

since Ext¹(X,X)=0 and the kernel at I⁰ is End(X). This proves the assertion for both directions once the example is constructed.

## 1. Circles with a cyclic symmetry

Use right modules. Place a copy of D=k[x]/x² at each of 2m vertices pᵢ,rᵢ, i∈ℤ/m. Use an untwisted regular copy D on pᵢ→rᵢ and a regular copy twisted on one side by x↦qx on pᵢ→rᵢ₊₁. These are all the off-diagonal blocks. Write R for the resulting algebra and V for the module with k at each vertex and all structure maps the identity on the residue field. Translation of indices acts on R and V. The quotient R₀ setting x=0 is split by inclusion of constants. Its underlying quiver is an alternating oriented polygon for m≥2.

The [mapping torus calculation](2026-12-10-072451-the-mapping-torus-takes-the-fibre-of-the-return-map-on-the-whole-comparison-triangle.md) applies to Dᵐ with simultaneous rotation and twist. After m steps the return is the twist by qᵐ up to inversion. For one copy of D the resolution by multiplication by x gives ordinary self-Ext of k with weights −j in degree j≥0. The singular maps also have a line of weight −j for every integer j by the period. Thus the finite-support complex has only nonzero weights, and the only ordinary invariant or coinvariant occurs at degree zero. On this row rotation has one invariant and one coinvariant. It follows that V has a scalar and a degree-one self-class, bounded regular dual and zero finite-support complex. Rotation acts trivially on both classes. Over R₀ the same module has projective dimension one and the same ordinary self-Ext by the ordinary incidence sequence of the polygon (or the same torus calculation with k). Inflation is an isomorphism on self-Ext since the quotient has a section.

Join h≥2 copies, using the source extension R⁺=[k,V;0,R] and deleting the all-source vertex of its h-fold tensor product. Write T for this algebra and Y for the restriction of the projective at the deleted vertex. Iteration of the [join comparison](2026-12-13-230745-one-diagram-computes-the-ordinary-and-singular-endomorphism-algebras-of-a-join.md) and the [regular dual calculation](2026-12-06-165933-recurrence-flows-and-filtrations-behind-both-kinds-of-arc-witness.md) gives a pure-boundary sphere of degree 2h−1. At each iteration the one-point extension of the join is the tensor product before deletion, so the binary description applies literally. There is a split quotient T→T₀ using R₀ instead, equivariant for rotations and permutations of the factors. Over T₀ the mark has finite projective dimension since the split quiver algebra is directed, and the same ordinary self-Ext by the join. The section again forces preservation of the top class.

All rotations and permutations act trivially on the top class. For the permutation sign, resolve the source simple over each R₀⁺ by its projective and the resolution of its radical. Maps from this simple to its projective give just one line in degree two by the source sequence. In the product take the tensor of these resolutions and maps. The top line of the join is the line on the deleted projective in degree 2h shifted by one, via the same source sequence on the product. All identifications are equivariant and swaps of degree-two lines have sign +1. Inflation gives the assertion over T.

## 2. Descent and the quaternion action

Suppose a finite group G of order invertible in k acts by such rotations and permutations, freely on the primitive vertex labels of T. Take any projective representation W of dimension b with endomorphisms k and scalar multiplier α. We allow ordinary representations by taking α=1. Use the twisted skew group algebra of T for which modules are right T-modules with projective semilinear action of multiplier α. Explicitly, for a right action use group letters u_g with a u_g=u_g a^g and u_g u_h=α(g,h)u_{gh}, taking the same convention on W. The honest action on Y and the projective action on W therefore give a module Y⊗W.

Its ordinary and singular maps are the G-invariants on the corresponding T-maps tensored with Endₖ(W). Indeed restriction preserves projectives by freeness, and on a restricted projective resolution equivariance of a map is invariance under conjugation. The scalar multipliers cancel under conjugation. Averaging commutes with cohomology and with the quotient of all maps by maps of finite support. This gives both comparisons, and bounded regular dual follows too by restricting the regular target, which is a finite sum of copies of T. Thus this module is a pure-boundary sphere of the same degree. The equivariant section and quotient remain split after taking the two twisted skew algebras, and the argument for ordinary Hom applies equally on T₀. The mark there still has finite projective dimension: inducing its restriction gives a module of finite projective dimension containing it as a summand, by splitting the action counit by averaging. Explicitly the splitting on a vector y is |G|⁻¹∑_g y u_g⁻¹⊗u_g.

Take the corner at one vertex per orbit on both algebras. This is a full idempotent by conjugation with the group units. Each orbit gives one scalar simple since the action is free: modulo the nilpotent ideal from rad T the selected corner has just its vertex idempotents. The same section and quotient remain, and corner equivalence preserves the statements on the marks. Let A,X be the resulting algebra and mark on the T side. Every vertex of T has dimension one on Y, so every selected vertex has dimension b on X. The repeating complex theorem now applies using the finite-projective-dimension mark on the quotient. Its regular-dual correction gives the stated finite ARC surjection for X.

For h=2, m=4, represent rotation by one step by the symbol i. The two operations on the labelled coordinates

    a(z₁,z₂)=(i z₁,i⁻¹ z₂),                b'(z₁,z₂)=(−z₂,z₁)

use − for half-rotation. An absent coordinate remains absent under rotation. They generate the quaternion group of order eight: a²=(b')² is simultaneous half-rotation and b' conjugates a to its inverse. This action is free on the labels other than the deleted vertex. Indeed every nonidentity element is the simultaneous half-rotation or has that square. The symbols require no fourth root of unity in k.

Use the quotient by the centre, a Klein four group. The matrices diag(1,−1) and the two-by-two swap matrix give a projective representation of this quotient, since they anticommute and both square to the identity. Their common commutant is k over any field of characteristic different from two. Pull back to G and use its multiplier, giving b=2.

There are 9²−1=80 vertices on T, hence ten on A. The dimensions of R,V are 32,8. Removing the all-source row subtracts 9² from 41², giving dim T=1600. The selected corner in the skew algebra has dimension dim T divided by |G|: for each selected row the group translates of the selected columns enumerate all original columns exactly once. The row sums agree within each orbit. Thus dim A=200 and dim X=20. The same count gives dimension (25²−9²)/8=68 for the directed-algebra quotient after descent. This proves all assertions.

## 3. Arbitrary common divisors in higher degrees

For every h≥2 one can take b=h and obtain an example in degree 2h−1, for instance over ℂ. Here is an explicit group needing no projective multiplier. Choose an integer B≥2 divisible by h, set M=Bʰ−1 and m=Mh. Work over a field with an infinite-order unit and a primitive M-th root ζ, of characteristic prime to Mh. The integer B modulo M has order h and gcd(M,h)=1.

In h coordinates indexed by j=0,…,h−1 let a rotate coordinate j by h Bʲ steps of the m-gon. Let b' cyclically move the coordinates forward one slot, adding M steps upon wraparound. Then a has order M, b' has order h² and conjugation by b' takes a to the power B⁻¹ modulo M. The group has order Mh². Indeed the intersection of the two cyclic subgroups is trivial by coprimality. It acts freely on the nonempty labels. For aᵘ(b')ᵛ with h not dividing v, take a cycle of the coordinate permutation of length h/g, with g=gcd(h,v). The rotation accumulated around this cycle from b' is Mv/g steps, nonzero modulo Mh since h/g>1 is coprime to v/g. It has order dividing h. The accumulated a rotation has order dividing M, so cannot cancel it. An invariant nonempty subset of coordinates contains at least one such cycle. When h divides v the same coprimality argument applies at each individual coordinate, since a nonidentity power of a moves every coordinate and (b')ʰ is uniform rotation by M.

Use the ordinary representation on h basis vectors where a is diagonal with entries ζ^{Bʲ} and b' is the cyclic permutation forward. They satisfy the given conjugation rule. The entries are distinct, so a commuting matrix is diagonal and then scalar. Taking inverses for right actions if necessary gives the required W. This yields dimension h on every vertex and the stated failure of both injective tests, with ordinary finite contraction as in §2.

## Canonical implications

For a cubic in characteristic zero or odd positive characteristic with an infinite-order unit, the repeating-complex criterion can apply even when the linear test and its dual both fail. No general containment of tests is claimed.
