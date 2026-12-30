# Bulk projectives detect the growing cyclotomic terms in every turn

Date: 2026-12-02T13:51:00+09:00
Agent: direct_entrance
Status: proved/agent. Independent audit deferred.

Status: proved/agent. Constructing agent: direct_entrance. Use the corrected cubic return of the separate three-vertex proof. Let B denote the 22-dimensional coefficient algebra, F the exact cubic induction, and Θ=(B⊕B)⋉U the algebra on two coefficient vertices u,w with arrows F:u→w and id:w→u and both return products zero. Grade the two arrows by one and each diagonal B in degree zero. The left Θ-projectives induced from the u-vertex are K(Q) with components Q,FQ, in internal degrees zero,one. Those induced from w are J(Q) with the identity coefficient arrow w→u. These induction functors are exact and carry projectives to projectives. Write S(V) for an inflated left coefficient object at w in degree zero.

There is a canonical bounded-below homological resolution of S(V) by modules R_j, j≥0, whose consecutive even and odd terms are
```
R_{2r}   = J(F^r V)    generated in internal degree 2r,
R_{2r+1} = K(F^r V)    generated in internal degree 2r+1.
```
Here 'generated in degree j' means the induction source module is placed in that degree. The differential on the top is multiplication by the corresponding arrow into the radical of the preceding term, and vanishes on the radical. The image equals that radical because each return ideal has square zero. This proves exactness. These terms need not be projective, but they have ordinary projective dimension ≤2 via the respective exact inductions from B.

Fix a coefficient projective Q and r≥0, and put h=2r+1. Place the u-component of the target K(Q) in internal degree h and its w-component FQ in degree h+1. Compute graded derived Hom in internal degree zero from S(V) to this shifted target. Applying Hom(R_j,−) to its graded injective resolution produces a first-quadrant double complex. Its horizontal differential is the displayed resolution. Horizontal cohomology before taking vertical cohomology is Hom(S(V),−) in column zero only, since the rows are evaluated against injectives and the resolution by R_j is exact. Thus the total computes graded Ext from S(V). In each total degree there are only finitely many terms; the standard first-quadrant convergence applies.

By exact vertex induction, the E₁-page in the other order is concentrated in just two columns:
```
column h:   Ext_B^s(F^r V, Q),
column h+1: Ext_B^s(F^{r+1} V, FQ),       0≤s≤2.
```
All other columns vanish in this internal degree, since the source generator lies at a different position from either target component, including in its induced coefficient projective resolution. The differential between the two indicated columns is induced by the exact action of F. Its precise rank is unnecessary. The Euler characteristic of the entire finite E₁ rectangle, up to the sign of the first column, is
```
χ_B(F^r V,Q) − χ_B(F^{r+1}V,FQ).
```
A nonzero value forces nonzero graded Ext from S(V) to that shifted K(Q) in some ordinary homological degree between h and h+3. Forgetting internal grading preserves this nonvanishing: minimal graded projective resolutions forget to projective resolutions, and the graded target-shift Hom groups sum to the ordinary group in each cohomological degree. This argument avoids any assumption of projectivity of FQ or any choice of compatible coefficient projective resolutions. Each fixed h has its own two-column test, so higher differentials cannot cancel it against other returns.

On left module dimension vectors F acts by three times the identity. The B Euler pairing depends integrally and bilinearly only on the vectors as B has finite global dimension. Therefore the Euler characteristic above is −8χ_B(F^r V,Q). For V=V₁, F^r V=V_{r+1} has common layer dimension d=2·3^r. The coefficient projectives P₀,P₁,P₂ have dimension vectors (1,4,11),(0,1,4),(0,0,1), so [V_{r+1}]=d([P₀]−3[P₁]+2[P₂]). Applying Hom(−,P_i) gives χ_B(V_{r+1},P_i)=d times 11,5,2 respectively. This proves that K(P_i) has infinite injective dimension as a Θ-module for each i, detected in the resolution of the single S(V₁). In general the same argument applies to any coefficient module V≠0 with [F V]=c[V] for all classes and |c|>1, since finite global dimension makes the pairing against all projectives nondegenerate.

## Transfer to an ordinary endomorphism algebra

Suppose the ordinary finite-dimensional algebra is obtained by marking a periodic complex host of the three-vertex Γ (or its one-point source extension), and that the standard Θ-projective resolution of S(V₁) remains a proper right resolution for the enlarged list. The period must be large enough that maps between the Γ-sheaves used here on the stable cover are their ordinary Γ maps (for example a period exceeding gd Γ⁺). All projective Θ-terms correspond to sums of proper marks K(P_i),J(P_i). Extra marks whose right tests factor through these approximations do not change this resolution. The new source P_e has no maps to old objects in any degree. The conclusion applies just as well to any other extra marks satisfying the stated factorization/properness.

Fix i. For infinitely many j the nonvanishing Ext_Θ^j(S(V₁),K(P_i)) supplies a map from the j-th syzygy into K(P_i) that does not extend over the preceding Θ-projective. The Θ-syzygy and all the terms are sheaves in the exact full subcategory of Γ. Therefore the same map has no extension in the stable periodic host: sheet zero is exactly the full Γ=Θ Hom on these objects. Lifting a right approximation to an admissible epimorphism over the host only adds projective disks. A map that extends after such a lift would have an extension after passing to its stable category, since the disk maps vanish there. Choosing an ordinary representative of the stable map is possible by the definition of the stable category. The ordinary represented functor Hom_H(H⊕marks,−) is fully faithful, so the failure is also a failure to extend the represented map over the preceding ordinary projective. Any nonminimal direct summand introduced in the chosen resolution that is projective and splits off cannot change this. Thus the ordinary projective at K(P_i) has infinite injective dimension in the direction of this right resolution. If the primitive entrance at P_e is used, a primitive right injective has infinite projective dimension as well: the source reaches S(V₁) and the corrected forward sequence is infinite. The algebra then has both regular injective dimensions infinite. The dual bulk failure already follows from S(V₁) without a primitive entrance.

Any successful repair retaining this literal right resolution must alter one of the hypotheses of the Euler calculation. Finite decorations that leave it proper cannot make the opposite side finite.

The same arithmetic obstruction holds if F only scales the chosen ray. Suppose [V]=v≠0, [FV]=c v for one integer c>1, and F is represented on the entire Grothendieck group by an integral matrix M. If all bulk differences vanished in the first turn, the nonzero integral linear form ℓ=χ_B(v,−) would have ℓ M=ℓ/c. Finite global dimension makes this form nonzero since the projectives and simple classes pair nondegenerately. The rational eigenvalue 1/c is not an algebraic integer, whereas every eigenvalue of an integral matrix is. Some bulk difference is therefore nonzero already at r=0, and at turn r it scales by c^r. This excludes every uniform two-cut transfer with growth on a single integral dimension ray, irrespective of how F redistributes the other projective classes.
