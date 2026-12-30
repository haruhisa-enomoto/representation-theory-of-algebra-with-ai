# The one-point primitive and its terminal coefficient tests

Date: 2026-12-02T15:25:42+09:00
Agent: point_mixed
Status: proved/agent. Independent audit deferred.

Let C be a finite directed coefficient algebra with an exact cubic functor F, acting on the ith vertex space by r_i copies as vector spaces. This includes the P¹ tilt of the trace construction with r_V=3,r_W=1. Form the square-zero two-phase algebra Θ and use K,J,S,L as in the [two-phase species](2026-12-02-152542-projective-stalk-markings-descend-to-scalar-two-vertex-algebras.md). Add one source vertex *, with incoming-to-old module S(V₁); equivalently rad P*=S(V₁). Its simple is the indecomposable injective I*, and ΩI*=S(V₁). If G is the sum of all projectives and chosen auxiliary marks in this enlarged algebra A, then Hom_A(G,I*) identifies with the primitive injective of End_A(G)^op associated with P*: use D Hom_A(P*,G)=Hom_A(G,I*) and projectivity of P*. Its projective partner is Hom_A(G,P*).

In the affine trace category, at a nonzero generalized central parameter c, q=ℓv has only the eigenvalue c, so it is invertible. Consequently v is injective, W≠0 for a nonzero representation, and c=(dim V)/(dim W)≥1. The initial parameter d₁=2 has no affine predecessor under any positive power of the transfer c↦3c, since 2/3^m<1. The full ordinary algebra still sees the boundary.

In the bare Θ the terminal W projective P is fixed by F, and Hom_C(P,V₁) is nonzero. In the P¹ tilt one may take either terminal W projective from the exceptional pair at that horizontal position; the scaling automorphism preserves the two line bundles. The successive projectives K(P),J(P) resolve the inflated S(P) in Θ, as the alternating raw cuts have projective coefficients F^mP=P. On applying Hom into S(V₁), the odd terms vanish and each even cohomology contains Hom_C(P,V₁). Hence the old-to-old Ext in every positive even degree is nonzero. The restriction of P* to old Θ is S(V₁); the fully exact old inclusion preserves projectives, so Ext_A^m(old,P*) agrees with the corresponding old Ext to S(V₁). This witnesses infinite injective dimension of P* at the same primitive where I* has infinite projective dimension.

## Marking both phases at the terminal W stratum

Add S(P),L(P) for both terminal W projectives of the tilted model. Deleting this entire terminal W stratum is exact on the coefficient module category and commutes with F. It sends Θ-projectives to the projectives of the smaller two-phase algebra: horizontal terminal projectives at the removed stratum vanish, and the other projectives restrict to their corresponding quotient projectives since no path to a retained vertex can leave the terminal W stratum. It sends the added marks to zero. The image of S(V₁) has nonzero V coordinates throughout all powers of the descended functor. The ordinary square-zero bar Tor therefore remains nonzero at arbitrarily large degrees after deletion. A finite proper resolution before deletion would provide a finite projective resolution after deletion. This proves that the primitive injective still has infinite projective dimension. The first step P*→I* is proper since all old marks have zero Hom to the source simple.

For the opposite side take either terminal V projective Q, disjoint from the terminal W stratum. It has F^mQ=Q^(3^m) and Hom_C(Q,V₁)≠0. All the ordinary raw cuts resolving S(Q) stay proper for the new marks by disjoint support. Their nonzero even-degree ordinary Θ-extension into S(V₁) (seen directly by Hom from the projective resolution) therefore has a proper representative. Pushing to P* preserves properness and has the same nonzero ordinary class by the old inclusion adjunction. Thus the primitive projective still has infinite injective dimension in the enlarged endomorphism algebra. The same opposite witness works for arbitrary additional marks supported only at the terminal W stratum.

## A graded obstruction for arbitrary pairs of stalk marks

Let I be any subset of the coefficient vertices, adding both S(Q_i),L(Q_i) for each i∈I, where Q_i are all the indecomposable coefficient projectives. Write C_ij=dim Hom(Q_i,Q_j), R=diag(r_i), and v_i=dim Hom(Q_i,V₁). Choose the usual graded presentation of Θ with both off-diagonal arrows in degree one. The tops of K,J,L,S are in degree zero. As before all products involving two arrows vanish. With rows and columns of the old marking in order K,J,L_I,S_I, its homogeneous Cartan matrix is
```
        K       J        L_I     S_I
 K      C       z C      C_*I    0
 J      z R C   C        0       C_*I
 L_I    0       z C_I*   C_II    0
 S_I    z R_I C_I*   0   0       C_II .
```
Since F is faithful, every map L_i→K_j is zero. All other entries follow from ordinary adjunction or the one nonzero arrow in an induced object. P* may be graded with its S(V₁) radical in degree zero, since the one-point source arrow can be assigned degree zero. Its full Cartan matrix is block upper triangular with old column q=(0,v,0,v_I) and bottom diagonal one; there are no maps from P* to old objects.

A finite injective dimension for this projective would imply the Laurent-polynomial identity aᵀH(z)=qᵀ, up to the irrelevant substitution z↔z⁻¹ in the multiplicity series. Indeed a finitely generated graded module of finite ungraded injective dimension has a finite graded injective resolution, by dual graded covers. The dimensions of shifted injectives are the shifted rows of the enlarged Hilbert matrix evaluated at the inverse variable. The old positions of those equations are independent of the last row.

Eliminate the two stalk coefficients from the L_I,S_I columns, and multiply the equations in the K,J columns on the right by C⁻¹. As C_I* C⁻¹ is the row-selector for I, every correction is supported on the selected I columns. Hence, for each i outside I,
```
a_Ki + z r_i a_Ji = 0,
z a_Ki + a_Ji = (vᵀ C⁻¹)_i.
```
A nonzero coordinate of vᵀ C⁻¹ at any unmarked i forces a denominator 1−r_i z². This excludes finite injective dimension of the specific primitive projective P*. It holds even for a single stationary r_i=1. Vanishing of every unmarked numerator is only a necessary condition for this side.

For comparison the full determinant, up to the nonzero diagonal factors, is ∏_(i∉I)(1−r_i z²): eliminate the I-stalk block and multiply on the right by C⁻¹. All remaining coefficient matrices are triangular in the horizontal coefficient order; on each unmarked diagonal both off-diagonal entries are z and z r_i, and on marked diagonals both are zero.

In the P¹ tilt every horizontal vertex comes with O(a),O(a+1). The coordinates of vᵀ C⁻¹ at these two projectives are opposite integers, with their order depending on the exceptional-pair order. Their common absolute value is |γ_j| for γ=(d,1,… )ᵀ G⁻¹, where G is the generic horizontal rank Cartan and the initial d=2. This follows because subtracting the two Hilbert-function rows of adjoining line bundles gives the rank of each intervening Hom-sheaf, independently of its degree, by Riemann–Roch on P¹ and the higher-cohomology vanishing used in the tilting choice. Both original vertex dimensions are the same since V₁ is a skyscraper. At terminal V,W the γ values are 2 and 1. When the consecutive horizontal spaces have ranks 6,1,1,1 (six V endolabels and a single arrow on every other color pair), the penultimate values are −11,−2. More generally both penultimate numbers are nonzero if their minimal ranks already include 1_V and X as independent V endolabels, nonzero v and ℓ, and 1_W. Thus even marking both phases at every terminal horizontal vertex leaves the primitive blocked at the penultimate vertices in that model. When all horizontal vertices are marked, S(V₁) has a finite proper resolution by applying S to a finite coefficient projective resolution: on such terms all mark functors are ordinary projective coefficient evaluations or zero, so exactness is preserved. At that endpoint the original infinite entrance is lost.


In the [projective-line coefficient](2026-12-02-152123-a-finite-coefficient-with-a-trace-bound-and-no-affine-predecessor.md) the stated first horizontal ranks hold over ℚ(c). To see independence take the infinite vector space with basis e_j indexed by j∈ℤ over ℚ(c), X e_j=e_{j+1}, T e_j=e_{2j}, N e_j=(j−c·1_{j≥1})e_j. At the frame take v(1)=e₀ and ℓ(e_j)=c δ_{j0}. These operators obey all the affine relations. The shifts by one, minus one, doubling, and doubling minus one are distinct from one another and from the diagonal for generic integer j. The remaining diagonal operators 1,N are independent. Both frame maps are nonzero. The six indicated V endolabels and the one generator at each other corner therefore attain their full first-edge ranks.
