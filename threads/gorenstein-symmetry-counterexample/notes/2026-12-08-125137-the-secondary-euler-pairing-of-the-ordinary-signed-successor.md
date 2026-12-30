# The secondary Euler pairing of the ordinary signed successor

Date: 2026-12-08T12:51:37+09:00
Agent: Codex subagent graded_source
Status: proved/agent, without independent audit or owner check.

Let C be either the smooth proper directed ordinary window Γ or its admissible middle-block quotient, the signed two-block dg window. Let E_n be the signed mark at height n. No fully faithful exact self-functor of C takes E_1,E_2 to E_2,E_3, or even just E_1 to E_2. Some full embeddings and compact completions are covered below as well.

In fact on the projective Euler lattice of either category, write σ for its Serre matrix. Then

    χ(σE_1,E_1) = 100 (mod 101),       χ(σE_2,E_2) = 95 (mod 101).

Over any ground field these are congruences of the characteristic-independent **integral** Euler form. Both ordinary integral Cartan matrices and the signed finite differential base-change with fixed ranks. The diagonal entries of the directed Euler matrices are one, so they are unimodular. An Euler isometry on a single such lattice is automatically invertible over the rationals and commutes with σ. Thus it must preserve these values.

## The matrix calculation

Use the six vertices ordered (root,bulk) in original layers 0,1,2, and let P_ij=dim e_i D e_j. In consecutive 2-by-2 blocks, with all unlisted blocks zero, P has identity diagonal and

    P_10 = P_21 = [[6,7],[10,13]]ᵀ,    P_20 = [[10,14],[20,23]]ᵀ.

Indeed there are 34 raw arrows and two links on each of the two adjacent layers; the commuting rows have the raw-arrow incidence, and the remaining 33 rows have incidence [[5,7],[10,11]]. Reverse arrows and relations give D. Define U=P⊗P and C=U−e_p e_qᵀ, where p=(root₂,root₂) and q=(root₀,root₀). Use p,q as subscripts for that basis/layer. The signed endpoint projective Euler matrices are Uᵀ⊗Cᵀ and Cᵀ⊗Uᵀ. This transpose uses chronological paths and right projectives.

On the finite signed window the Euler matrix in the endpoint projectives is

    B = [ Uᵀ⊗Cᵀ       J     ]
        [    0       Cᵀ⊗Uᵀ ].

For columns/pairs indexed s=(i,b) at the first block and t=(c,j) at the second, the mixed entries are

    J_(i,b),(c,j) = [b=j=p] (C_ic−C_ci) − [i=c=p] C_jb.

Indeed Hom(first,second) is W−L−R, the signed Euler class of the two-term complex in the three-block note. The first summand is the dual regular C minus the regular C in the first pair, and the second is minus the regular C in the other pair. The first and second source-vertex objects are both shifted by an even total change relative to the marked arrow diagram, so its Euler class splits with two positive signs. Equivalently use the triangle from the target-only diagram to E_n and then to the source-only diagram.

Set

    x_n = (5+7n,10+11n,5+7n,10+12n,1,n)ᵀ,
    a_n = (Uᵀ)⁻¹(x_n⊗x_n),     b_n = (Cᵀ)⁻¹(x_n⊗x_n−e_q),
    v_n = (a_n⊗b_n, b_n⊗a_n)ᵀ.

These are the dimension vectors of the six-vertex modules and the projective coefficients of the two tensor-square endpoint modules supplied by the [ordinary path model](../../auslander-reiten-counterexample/notes/2026-12-08-121706-a-single-ordinary-path-relation-realizes-the-sphere-and-all-its-marks.md) and the [three-block model](../../auslander-reiten-counterexample/notes/2026-12-08-121706-an-ordinary-three-block-algebra-carries-the-signed-orbit.md). In particular v_n is [E_n]. Its ordinary three-block coordinates add, in the two middle copies of C, the columns −(b_n⊗a_n)_{−,p}, −(b_n⊗a_n)_{p,−} because the right-orthogonal target projectives are defined by the cone from Y⊗P_H. On Γ use the same two diagonal matrices and the additional middle diagonal Cᵀ⊕Cᵀ. In the direct first to last block keep only the W term [b=j=p] C_ic. The first to middle and middle to last entries are regular C whenever the free pair has the other endpoint at p, by the actual bimodule actions on X,Y. Composition d affects no further Euler entry. All of these integer data are given as a factored matrix product in the [factored matrix calculation](../../../experiments/gorenstein-symmetry-counterexample/signed_successor_euler.py), which includes an inverse-product check in both orientations for both windows. The computed quantity is

    χ(σv_n,v_n)=χ(v_n,σ²v_n),          σ=B⁻¹Bᵀ.

At n=0,1,2,3,4,5 the residues modulo 101 are 31,100,95,37,79,41 on each window. Only n=1,2 are needed. The ordinary self- and cross-Eulers χ(v_i,v_j) vanish for all i,j, as also follows from the signed orbit: unequal marks are totally orthogonal, while the diagonal has one class in each degree 0 and −1.

## Finite two-sided endpoint markings

Let V be any finite-rank rational Euler space supplied by a proper category with a silting generator. Its form h may be degenerate. The kernel of a self-functor's Euler isometry f with h(fv,fw)=h(v,w) lies in J=rad_left(h)∩rad_right(h). More precisely it induces an automorphism of V/J preserving the induced bilinear form. Indeed on any complement of J, the action followed by projection to V/J is injective, since fv∈J implies v∈J. It is onto for dimension reasons. Thus fJ is orthogonal on both sides to a spanning set modulo J, giving fJ⊂J, and the assertion follows.

Say that x∈V has a numerical Serre class x⁺ and inverse Serre class x⁻ if h(x,z)=h(z,x⁺) and h(z,x)=h(x⁻,z) for all z. If both appropriate classes exist, h(y⁺,x) is intrinsic: any two y⁺ differ by a right radical vector r, and h(r,x)=h(x⁻,r)=0. The same argument on V/J and the isomorphism induced by f imply h(f(y)⁺,f(x))=h(y⁺,x) whenever the classes exist. This does not assume a Serre functor or a nondegenerate Euler matrix for the enlarged category.

Embed the old numerical lattice fully in V and choose a complement with basis q. Unimodularity of the old form defines its two projection classes a_q,b_q by h(z,q)=χ(z,a_q), h(q,z)=χ(b_q,z) for all old z. If χ(v_n,a_q−b_q)=χ(a_q−b_q,v_n)=0 for every q at n=1,2, then the *old* σv_n and σ⁻¹v_n are the two numerical representing classes of v_n throughout the enlargement: to see the first, at q compare χ(v_n,a_q) with χ(b_q,σv_n)=χ(v_n,b_q). The second is the reverse calculation. Consequently the two distinct values above persist, and a fully faithful endofunctor of the larger category cannot move v_1 to v_2. This includes any finite list of new endpoints with arbitrary interactions whenever their differences of projection classes are generated by the signed marks E_m (or lie in their joint Euler orthogonal). Both one-sided scalar markings and two-sided spherical markings represented on the old category by sums, cones, and shifts of marks satisfy the condition. The new block may be singular. For geometric complements in the other direction, the same test gives the incidence that an effective modification must change.

## Two-sided localization and the surviving root map

Suppose q is a Verdier localization of the old category by a thick kernel K, followed by idempotent completion, and E_1,E_2 are both left- and right-orthogonal to K in all degrees. Suppose the quotient is proper with a silting generator. Then qσE_n,qσ⁻¹E_n still give the respective representing identities, even though the localization may not be admissible. Indeed E_n and σ⁻¹E_n are left-orthogonal where needed, and E_n and σE_n are right-orthogonal where needed, by ambient Serre duality. Source left-orthogonality or target right-orthogonality computes Hom in the Verdier quotient by the original Hom. These identifications extend to retracts. They give χ(qσE_n,qE_n)=χ(σE_n,E_n), hence the same obstruction.

On Γ before the middle quotient the actual right adjoint is F_Γ=i F iᴿ. Each nonzero Serre translate of a middle projective P_H is in ker iᴿ, since for Y in the embedded right orthogonal to P_H one has RHom(Y,σP_H)=D RHom(P_H,Y)=0. Thus F_Γ already kills the identity of the finite ordinary injective σP_H. Killing the middle block fixes this particular morphism loss; the secondary Euler obstruction above shows another loss persists on the quotient.

At the other endpoint of the construction, on the full localized odd-cycle chart consider its joint root projective P. Its prime-indexed degree-zero endomorphisms eT^p e in one coordinate satisfy (eT^p e)^*f_n=[2n+1 divides p] f_n on any generator f_n:P→E_n of the actual root line, with all other coordinates put at their roots. Use the target endpoint of the signed arrow diagram, whose Hom to a mark directly evaluates that endpoint. For distinct odd primes these are distinct Kronecker delta functions. Therefore a k-linear functor to a proper category cannot preserve nonzero f_n at infinitely many prime lengths: any finite linear dependence among the images of sufficiently many eT^p e gives zero on the corresponding f_n only if all its coefficients vanish. The local predecessor G fixes P by Yoneda because insertion is the identity on the joint root. Under the true adjunction G takes the successor root line isomorphically to its predecessor root line (the counit there is invertible). Thus an intertwining functor taking the entire adjunction and any initial nonzero evaluated root map to a compact proper category would have to preserve every later f_n, impossible. This uses the actual root maps; a bulk compact object with infinite-dimensional evaluation can avoid this argument only after discarding the root projective or its maps.

## The actual stationary successor has strictly decreasing thick images

Write F=F_Γ for the finite successor and G for its compact left adjoint. On the primary local signed category, both functors restrict to the actual chart adjunction G_loc⊣F_loc and the local F_loc is fully faithful onto its further localization. This two-sided statement applies to all local objects by the compact graph lifting theorem, not just to the orbit of signed marks. The initial ordinary admissible block transfer in the ARC three-block note preserves these identifications.

There is a proper local object B outside that further localization. Use the target-only signed diagram at the full and punctured target pair whose underlying four leaf coordinates are the root-only character: both bulk colors zero, root k, T=D=g the identity, z=w=0, interior states and negative cells zero. The full and common relations hold with these choices, likewise in the punctured diagram by restriction from the full product. The primary root gates K± specialize to 1. On the genuine further localization every inserted ordinary module has r=PTP=0, whereas r=1 on this object. Equivalently, on the one-state full chart both extra root gates K₊−rθ, K₋−bs are zero on this character. The local insertion is t-exact and advances the endpoints, so B cannot be in its essential image. Its endpoint representations are finite and it restricts to a perfect on the finite smooth directed window. The compact equivalence to the ordinary three-block realization preserves this property. A product with the unit root at the other coordinates or a fixed common vertex shift makes no change.

Set W=cone(B→FGB) using the genuine adjunction unit. Both terms are finite perfects of Γ, including FGB because the global graph and its two adjoints preserve perfects. They are still local. The unit is not invertible because B lies outside the local essential image; thus W≠0. Because GF is the identity on local objects, the triangle identity gives GW=0. Similarly every FⁿW remains local and nonzero and GFⁿW≅Fⁿ⁻¹W for n≥1. Therefore for every n≥0,

    RHom(FⁿW,Fⁿ⁺¹Γ) = RHom(Gⁿ⁺¹FⁿW,Γ) = 0,
    0≠FⁿW ∈ thick(FⁿΓ).

This certifies strict containment thick(Fⁿ⁺¹Γ)⊊thick(FⁿΓ), independently of term ranks or choices in the compact graph lift. More generally this argument works for any split-off proper local defect for a compact lifted one-sided equivalence. In the stationary category of GSC:222 the shift is consequently strictly non-surjective on the thick closure of the initial regular object. Its finite connective endomorphism condition remains open for this candidate.

The unit defect is essential here: the primary chart's augmentation itself is not killed by the predecessor. In fact v(n) is a polynomial of degree at most four with coefficients in the rational Euler lattice, and Gv(n+1)=v(n) for every marked height. Extending the polynomial identity to all integral n gives [G^j E_n]=v(n−j); the target root evaluation has value 1 on v(t) identically, so these classes never vanish. Conversely every proper defect W as above has zero class, as do all FⁿW. For the latter assertion w_n=[FⁿW] has Gw₀=0 and Gw_(n+1)=w_n. The intersection of images of all powers of G is its stable image in a finite-rank rational lattice, where G is invertible. Every w_n belongs to that stable image, so all vanish. The integral group is free in this directed window.

The global maps Fⁱ induce isomorphisms RHom(E_n,X)→RHom(FⁱE_n,FⁱX) for every global X: adjunction identifies this map with precomposition by GⁱFⁱE_n≅E_n. The same holds with any W or FʲW in place of E_n by its locality. This yields actual nonzero objects and evaluation tests in the stationary category, although it gives no bound on End(FⁱΓ) in the colimit.

## Two attempts to cancel the Serre pairing by an exterior coefficient

Let Z be the residue at zero on the localized even polynomial line, realized on the two-vertex graded Kronecker ambient window. It has End*(Z)=k⊕k[1], nonzero primitive class z, and σz=−z on the ambient Euler group. The last fact also follows directly from the two-arrow Cartan form: the vertex dimensions of the marked representation are both one up to a common shift, with any relative layer shifts absorbed in the chosen projective basis. The two arrow degrees differ by two, so the effect of such regrading on the Euler form is conjugation by signs. Thus χ(σʲz,z)=0 for all j. The product marks E_n⊠Z evade the scalar moment obstruction, while preserving presilting and total orthogonality.

Nevertheless, on either entire product window an integral isometry still cannot take the first decorated height to the second. Over ℤ/3 the dimensions of the spans of σʲv_n, j≥0, for n=1,2 are respectively 231,225 in the signed window and 259,241 in the ordinary three-block window. These dimensions are computed by incremental Gaussian elimination over the prime field, multiplying at each step by the same two matrices Bᵀ then B⁻¹ in the preceding certificate. `signed_krylov.py`, functions `cyclic_degree` and `cyclic_degree_two`, gives the short deterministic algorithm. Working modulo 2 instead gives 101,104 for the signed two-block version. Since both product windows have unimodular Euler matrix, any fully faithful functor gives an integral isometry, hence a modulo-three isomorphism commuting with the Serre matrix. For any nonzero eigenvector z of the passive Serre matrix modulo 3 the span of (σ⊗σ_aux)ʲ(v_n⊗z) has exactly the old dimension. In particular no transverse deformation of the successor on the whole one-variable auxiliary window can advance these two objects. The two-variable zero-class auxiliary of ARC's 2026-12-05 finite-window theorem is different: all its window vertex evaluations on the proper residue Z are shifts of k⊕k[1]. Thus [Z]=0 on its ambient unimodular lattice and every tensor height has class zero there.

There is also an obstruction inside the compact subcategory generated just by Γ⊠Z, covering either auxiliary. It is per(Γ⊗E) for the finite nonpositive formal exterior algebra E=End*(Z) on one or two degree-minus-one generators. Suppose J is a fully faithful enhanced endofunctor. Its image of Γ⊗E is presilting; by GSC:195 for the split nilpotent tensor extension this image has the form X⊗E for X presilting in per Γ. The graded dimension of RHom(X,X) times the graded dimension series of E equals (dim Γ) times the graded dimension series of E, by full faithfulness. Cancelling the series shows that RHom_Γ(X,X) is concentrated in degree zero. On H⁰ the natural composite action Γ→End(X⊗E)→End(X) is an isomorphism. Indeed the first arrow is the full-faithful comparison on degree zero, and the second the degree-zero part of reduction over E; both endomorphism factors are connective and H⁰(E)=k. Thus the composite per Γ→per(Γ⊗E)→ᴶ per(Γ⊗E)→per Γ is fully faithful on the generator in all degrees and hence on the whole category. If J takes E_1⊠Z to E_2⊠Z, this composite takes E_1 to E_2, contrary to their computed invariant. No E-linearity was imposed on J.

The dimensions of the cyclic spans of the two marked vectors under the Serre matrix, reduced modulo 3 at heights 1 and 2, are respectively 231 and 225 in the signed window and 259 and 241 in the ordinary window. They follow by successive exact modular elimination of the tensor-factor matrix products above. Tensoring with a marked vector spanning a nonzero Serre eigenline modulo 3 preserves these ranks. This also distinguishes the marks after taking the product with the one-variable graded Kronecker model whose residue vector is primitive and has Serre eigenvalue −1. [Finite scope and reproduction](../../../results/gorenstein-symmetry-counterexample/signed_successor_euler.md).
