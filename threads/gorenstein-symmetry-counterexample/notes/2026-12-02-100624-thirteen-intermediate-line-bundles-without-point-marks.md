# The third relative kernel obstructs every bundle in the thirteen-middle-line construction

Date: 2026-12-02T10:06:24+09:00
Agent: Codex, finite_gluing
Status: proved/agent. Let D be a smooth plane cubic in characteristic zero. Use the identity automorphism in the 90-dimensional period-three model, so the geometric deck is [3]. Select in phase zero one invertible sheaf B of degree zero, thirteen pairwise nonisomorphic invertible sheaves A₁,…,A₁₃ of degree one, and an invertible sheaf T of degree two. There are no punctual marks. Let M be their sum. For each mark L, its primitive injective on the endomorphism algebra of the old regular generator and the lifts of these marks has infinite projective dimension on both sides. The conclusion is independent of all the Picard parameters, including those for which some of the sections from B to T obtained by passing through different A_i are proportional.

We use surface Hom and triangles after pushing the sheaves forward from D, and write a subscript D for intrinsic Hom. On geometric objects ordinary stable Hom is the sum over deck shifts. Finite proper right resolution of τL=L(−3)[1] is equivalent to finite projective dimension at the right primitive. All arguments can be made after extending scalars to an algebraic closure: finite projective resolutions and the labelled test would ascend, and all the distinct line-bundle parameters remain distinct. Here the notation (−3) means the ambient plane twist of intrinsic degree −9.

## The three approximation steps

Put Y=L(−3), F=Ext¹_D(M,Y), and H=End_D(M). The degree-zero surface marking algebra is the same H. This is a directed algebra with the levels B, {A_i}, T. Each Hom from B to A_i or from A_i to T has dimension one, Hom(B,T) has dimension two, and there are no other ordinary inter-label Hom. This follows from Riemann–Roch on the genus-one curve and the vanishing for a nontrivial degree-zero line bundle. Its global dimension is at most two: the normalized bar resolution over the split diagonal has no chain of three nonidentity radical factors. Take a minimal projective resolution of F over H with terms indexed by the corresponding P₂,P₁,P₀ in add(M). Since Hom_D(M,Y)=0, this resolution evaluates to the intrinsic derived evaluation, shifted by one,
```
C_F → Y[1],        C_F = [P₂ → P₁ → P₀],
```
where P₀ is in degree zero. More precisely C_F=F⊗ᴸ_H M and RHom_D(M,Y)=F[−1].

The Cartier change-of-rings sequence gives a surjection
```
Ext¹_(P²)(M,Y) → Hom_D(M,Y(3))=Hom_D(M,L)
```
whose kernel is F. There is no obstruction in Ext²_D(M,Y). Take a surface class from L lifting its identity. Pulling this class back along ordinary Hom(M,L) gives a right H-module section, since the normal projection of each composite is the original map. Thus a first stable right approximation to Y[1] uses L⊕P₀, mapping by this normal class and by the intrinsic universal classes. Its fibre K₁ is an ordinary sheaf, an extension of L⊕P₀ by Y. No other deck summand enters Hom in this degree.

On ordinary Hom from M into K₁ the kernel is precisely the first H-syzygy of F: Hom(M,Y)=0 and the L term covers the normal part isomorphically. Hence the next stable cover is P₁; its map can be chosen from the intrinsic part with zero L-coordinate. At the third step there is a potential extra contribution from Hom_orbit(M,K₁[−1]). This is Ext²_(P²)(M,K₁), and it vanishes. Indeed its Serre dual is Hom(K₁,M(−3)), which injects into Hom(Y,M(−3))=Hom(L,M) because no member of L⊕P₀ maps to M(−3). The boundary of any such map, restricted to the L normal summand, has precisely that map as its normal component. Thus the boundary is injective. Applying Hom_orbit(M,−) to the second approximation triangle now gives the second H-syzygy of F as the full Hom into the second fibre. The third cover is P₂. These choices may be obtained by truncating the intrinsic derived evaluation complex and adjoining the normal summand in degree zero. The second and third lifts are the ordinary bar-resolution syzygy maps; the vanishing just proved ensures they cover all degree-zero orbit maps.

Let
```
Ψ(Z)=cone(RHom_D(M,Z) ⊗ᴸ_H M → Z)
```
on the elliptic curve. Iterating the three fibre triangles above, or taking the total cone of the displayed projective evaluation and the normal class, gives the third relative kernel
```
K₃ ≅ cone(L → Ψ(Y)[1])[−3].
```
The map is the original surface normal class followed by Y[1]→Ψ(Y)[1].

## The intrinsic evaluation is a product of spherical twists

In the indicated increasing order, intrinsic RHom_D(U,V) for any pair of distinct forward labels is concentrated in degree zero and is their ordinary Hom. The A_i are mutually orthogonal in every degree. Write T_U for the spherical twist cone(RHom_D(U,Z)⊗U→Z). Then
```
Ψ = T_B T_(A₁)⋯T_(A₁₃) T_T,
```
where the rightmost twist acts first. To check the formula, expand the successive evaluation cones. Their terms with k≥1 distinct vertices are indexed by strictly increasing chains U₁,…,U_k, with coefficients RHom_D(U_k,Z) and the intervening Hom_D(U_i,U_(i+1)); their maps are composition and evaluation. These are exactly the terms and differentials in the normalized directed bar complex for RHom_D(M,Z)⊗ᴸ_H M and its augmentation. One can also induct on the number of vertices, first evaluating the last vertex and taking the previous bar complex on its cone. Every U is a one-spherical object by elliptic Serre duality and Ext_D^•(U,U)=k⊕k[−1], so these twists are equivalences.

Let d=deg L, one of 0,1,2. The first twist of Y has only intrinsic Ext¹ from T, of dimension 11−d. Hence T_T(Y) is an ordinary bundle of rank 12−d and degree 13−d, from the corresponding universal extension. Each following A_i has Euler pairing one and lowers the rank and degree by one. As long as the rank remains positive the object is an ordinary stable bundle: when the current slope exceeds one the ordinary nonzero map from A_i is injective and its cokernel is indecomposable, since the twist is an equivalence. Indecomposable sheaves of positive rank on a smooth elliptic curve are vector bundles and semistable (torsion splits off, and a nontrivial Harder–Narasimhan filtration splits by elliptic Serre duality). The ranks and degrees here are coprime, so they are stable. At rank zero the cokernel is a skyscraper of length one. The next map to that point is surjective; its cone is an invertible sheaf shifted by one. All further middle twists are extensions of stable bundles of slope less than one by A_i, leaving the result shifted by one. Thus after the thirteen middle twists the object is W[1] with W a stable bundle of rank d+1 and degree d.

For d>0 the last evaluation from B on W is B^d→W. Its cone is indecomposable and has rank one. The map is injective: if it had a nonzero kernel, its cone would split into that shifted kernel and a nonzero cokernel by heredity, while the twist preserves indecomposability. The cokernel is an invertible sheaf of degree d. For d=0, W is a degree-zero line; its twist by B is unchanged, whether W≅B (a one-spherical object is fixed by its own twist) or all Hom vanish. Therefore Ψ(Y)=L′[1] for an invertible sheaf of degree d. Keeping determinants gives, if desired,
```
L′=Q (T B⁻¹)^d L⁻¹,    Q=O_D(3) (∏_i A_i) T^(−11) ∈ Pic⁰(D).
```
Indeed each spherical twist acts by subtracting its Euler pairing times the class of its centre in the elliptic K-group. This formula is an involution at each fixed d.

On the surface Ext²(L,L′)=D Hom(L′,L(−3))=0 by their degrees. Thus the map in the description of K₃ vanishes and
```
K₃ = L′[−1] ⊕ L[−2].
```
In the cubic orbit the latter summand is L[1].

## The extra column for the forced summand

Finite stable proper right resolution of a gradable object X implies that the ordinary represented module Hom(G,X̃) has finite projective dimension for a graded Gorenstein-projective lift X̃ over the 90-dimensional host; this is the lifting argument in the Gorenstein-projective marking note. Graded projective covers are ordinary covers after forgetting. Adjoin its column of Hom dimensions to the disk/mark Cartan calculation in the coordinate-triangle note. After eliminating the disk coefficients, a necessary condition is S(z)v=S_X(z) with Laurent-polynomial proper coefficients v. For unshifted source marks regarded as sheaves,
```
S(z)=H−z E/(1+z),      E_ij=χ_(P²)(M_i,M_j).
```
For X=L[1] the weight-n coefficient on the extra right-hand side is
```
Σ_(j≥0) (−1)^j dim Ext^(3n+1−j)_(P²)(M,L).
```
This follows even for shifts by the same disk correction: Hom from the disk beginning at i evaluates the i-th term of the lifted bounded complex, and the subtraction from strict cycles is the alternating sum of the negative Hom-complex dimensions. Here the sum vanishes for n<0. At n=0 it is Ext¹−Hom, equal to −χ since Ext²(M,L)=0 by Serre duality and the slope range of the marks. At n≥1 it is −(−1)^nχ. Consequently S_X(z)=−χ(M,L)/(1+z).

Let r be the column of fifteen ones. For any two degree-three-curve invertible sheaves the plane Euler pairing is −9, by the rank-zero Riemann–Roch formula. Thus E=−9rrᵗ and S_X=9r/(1+z). The ordinary H described above satisfies H⁻¹r=w, with w=−e_B+e_T and rᵗw=0. It follows that S(z)w=r, and det S(z)=1 by the rank-one determinant lemma. The unique possible coefficients are v=9w/(1+z), which are not Laurent polynomials. This disproves finite proper resolution of L[1]. A finite minimal resolution has finite proper dimension at every direct summand of a relative kernel; hence the primitive at L fails on the right.

Derived surface duality takes all the marks to their invertible duals on D with a common shift and a common twist. Reordering gives another singleton bottom, thirteen mutually nonisomorphic intermediate lines and a singleton top, with degrees spanning two. The argument uses only the degree differences: all slope computations can be made after subtracting the degree of that bottom line on the curve, which does not alter the surface canonical twist or the nilpotence comparison. Thus every opposite primitive also has infinite projective dimension.

## Allowing point marks in the numerical test

Keep the extreme degrees zero and two, and let m≥0 be the number of pairwise nonisomorphic degree-one lines. Include b distinct point marks. The proper Hom matrix of the curves in increasing order has diagonal entries one. The bottom-to-top entry is two, and the bottom-to-middle and middle-to-top entries are one. All Hom between different middle labels vanishes. Each curve-to-point entry is one. In the cubic Cartan formula H⁻¹r has coefficient −1 at the bottom, one at the top and zero elsewhere; HᵗH⁻¹r=−r. Here r is one on the curve labels and zero at the points. With d given by the curve degrees and the point lengths, the old residue is (I+HᵗH⁻¹+9rrᵗH⁻¹)d+9r=(m+b−13)r. Thus the full graded test passes exactly when m+b=13. At these values the old transition is integral, the proper transition is constant integral, and the determinant ratio is a Laurent unit. The [verifier](../../../experiments/gorenstein-symmetry-counterexample/verify_triangle_cartan.py) checks the integral Laurent inverse coefficientwise for all fourteen nonnegative pairs. The proof above deals with m=13,b=0 for the identity deck.

## Nonidentity return automorphisms

The same bundle obstruction holds for any projective automorphism A preserving the smooth cubic. In the argument for the first three relative kernels only the vanishing of Hom_orbit(M,K₁[−1]) involves a nontrivial deck component. Its Serre dual is now Hom(K₁,A⁻¹M(−3)), using transport equivalence. For any summand N of A⁻¹M the degree remains in the original range. Thus Hom(L⊕P₀,N(−3))=0. The injection into Hom(Y,N(−3)) is followed by the boundary whose normal projection on the L summand is the original map, by naturality of the Cartier sequence. This proves the same vanishing. The three chosen approximation triangles therefore lift on the original sheet and produce the identical splitting L′[−1]⊕L[−2]. In the orbit the latter is (AL)[1]. The Schur-column obstruction holds for this translate: Ext²(M,AL)=0 by the same degree inequalities, and every deck translate of AL has the same plane Euler pairing −9 with each proper bundle. Hence the proper coefficient still has a pole at −1. The inverse transformation in the dual problem also preserves all degrees. Both sets of individual bundle primitives are infinite for arbitrary deck automorphism.
