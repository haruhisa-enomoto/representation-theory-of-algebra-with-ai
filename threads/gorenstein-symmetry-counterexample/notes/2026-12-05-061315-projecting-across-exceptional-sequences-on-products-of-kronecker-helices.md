# Projecting across exterior exceptional sequences on two Kronecker helices

Date: 2026-12-05T06:13:15+09:00
Agent: asymmetric_projector
Status: proved/agent. Independent audit deferred. Owner check pending.

Let K_m and K_l be the path algebras of the m- and l-arrow Kronecker quivers over a field, m,l≥2. Denote their complete preprojective helices in the bounded derived categories by (E_i) and (D_j), indexed over all integers including the shifted preinjective part. Consecutive pairs are full exceptional, and the helix triangles are E_i→E_(i+1)^m→E_(i+2)→E_i[1], with the analogous triangles for D. These are the reflection sequences, continued as triangles across the projective boundary. They can equivalently be constructed by mutating the projective pair. Let U be a product of helix shifts, acting up to cohomological shift by E_i⊠D_j↦E_(i+u)⊠D_(j+v), where u,v are arbitrary integers. In D=per(K_m⊗K_l), project across the thick hull W of any finite exceptional sequence of exterior helix objects, in the order H=R_W U of [the admissible projection criterion](2026-12-05-050451-the-counit-for-projection-across-an-admissible-subcategory.md). Then the two actual adjunction tests agree. Both factors may be wild, and the boundary itself may be wild hereditary (for instance the two diagonal adjacent terms give the ml-arrow Kronecker algebra).

## The exceptional pair

Indeed the backward total Hom of an exceptional pair of exterior helix objects vanishes in at least one factor by Künneth. The Euler number χ(E_i,E_j) is A_(j−i+1), with A_0=0,A_1=1,A_(n+1)=m A_n−A_(n−1). Its only zero occurs at index 0, by the recursion and m≥2. The positive-index values strictly increase and A_(−n)=−A_n. Write B for the sequence with l in place of m. By translating the origins and exchanging the two factors if necessary, the boundary takes the form

    X=E_0⊠D_0,      Y=E_p⊠D_1.

If p=0 it is thick(E_0)⊠per(K_l). Its coevaluation projection is the external product R_(E_0)⊠Id, by the projection triangles checked on exterior generators. The two adjunction tests reduce to those of the scalar projector R_(E_0) times the first helix shift: the other factor of H is an autoequivalence. Counterexample claim 73 gives symmetry.

Suppose p≠0. Let V=K₀(D)⊗ℚ, W₀=span([X],[Y]) and J={}^⊥W₀ for the Euler pairing. The Euler matrix of the exceptional pair is triangular with diagonal one. Hence V=W₀⊕J, and the projection P=(R_W)_* is projection to J along W₀. The map P U_*:J→J is invertible precisely when U_*⁻¹W₀∩J=0, or equivalently when the matrix of pairings from U_*⁻¹[X],U_*⁻¹[Y] to [X],[Y] has nonzero determinant. Its determinant, ignoring harmless signs from cohomological shifts, is

    (A_(u+1) B_(v+1))² − A_(u−p+1)A_(u+p+1) B_v B_(v+2)
    = A_(u+1)² + A_p² (B_(v+1)²−1).

Here A_(s−h)A_(s+h)=A_s²−A_h², and likewise for B; this follows from the characteristic-root formula or induction and remains valid for m=2 when A_s=s. Call this determinant Δ.

Suppose the finite-side condition H^a W=0 holds with a>0. If Δ≠0 then P U_* is invertible on J. As P U_* maps all of V into J, (P U_*)^a W₀=0 implies P U_*W₀=0 and hence U_*W₀=W₀. In the two-plane spanned by e₀⊗d₀, e_p⊗d₁, these are the only two decomposable tensor lines: the pairs e₀,e_p and d₀,d₁ are separately linearly independent, so a combination with two nonzero coefficients has tensor rank two. The first independence follows also from the helix recurrence, since det(e₀,e_p) is A_p times det(e₀,e₁). Thus the translated pair must permute the original two tensor lines. Helix indices have distinct projective class lines, since det(e_i,e_j)=A_(j−i)det(e_i,e_(i+1)) for i≠j and likewise in the other factor. A translation permuting a finite nonempty subset of ℤ² is zero. Hence u=v=0, the boundary is preserved, and both tests hold. No deduction from the vanishing of an individual object's class to vanishing of that object is needed.

If Δ=0 and v=−1, then |u+1|=|p|, hence u=p−1 or u=−p−1. In either case u≠−p since p is integral. The positive orbit has two distinct marks on a common second-coordinate row: the first mark at time zero has second coordinate 0, and the second mark at time one also has second coordinate 0, with distinct first coordinate p+u. Two distinct helix terms in a Kronecker factor generate its entire perfect category. To prove this, project the second term across the first. The projection is nonzero by independence of their classes and lies in the left perpendicular to the first, which is the scalar category of its next helix term by the full consecutive exceptional pair. The projection triangle puts this next term in the two-object hull. Thus the positive orbit contains the whole row per(K_m)⊠D_0; applying U gives the adjacent row, and these two rows generate D.

If Δ=0 and v≠−1, B_(v+1)²≥1. The displayed sum forces u=−1 and B_(v+1)²=1, so v=0 or −2. The first coordinates of the two marks can be made equal at two nonnegative times: take times n and n+p, with n≥max(0,−p). The second-coordinate difference is 1+pv, nonzero for either v. Thus the positive orbit contains a whole column E_(−n)⊠per(K_l). Its U-translate is an adjacent column, and again the positive orbit generates D.

One of these families has an exact finite test even when the helix shifts have rapidly growing orbits. If u=−p−1 and v=−1 then H³=0. Write X_i=U^iX,Y_i=U^iY and W_i=U^iW. The individual projections in R_(W_0)R_(W_1)R_(W_2) act in the order X_2,Y_2,X_1,Y_1,X_0,Y_0 because each W_i is the exceptional pair (X_i,Y_i). The terms Y_2 and X_1 are an ordered consecutive first-factor exceptional pair on row −1, at first coordinates −p−2 and −p−1. Similarly Y_1 and X_0 give the ordered consecutive pair on row 0 at first coordinates −1 and 0. The associated two scalar projections in each pair compose to the projection across the entire row, by semiorthogonality. These two successive row projections compose to zero because the rows −1 and 0 form a full semiorthogonal decomposition in the given order. Thus the middle four individual projections already have zero composite. The outer projections and the trailing U³ do not affect the conclusion.

Under H^aW=0 the entire positive U-orbit hull equals T=thick(W,UW,…,U^(a−1)W) by the projection triangles of claim 73. In the determinant-zero cases T=D, so the inverse-translate criterion gives the opposite test. The proof establishes the implication in this orientation. For the other orientation pass to D^op and use U⁻¹ and U⁻¹W as in claim 73. Duality identifies each opposite Kronecker category with that of the opposite Kronecker quiver, and the helices stay of the indicated form after reversing the indices. The same argument applies.

## Sequences of all remaining lengths

An exceptional sequence has length at most four because its Euler matrix is triangular with diagonal one and K₀(D) has rank four. The empty and full boundaries are immediate, and the one-object result is [the admissible projection criterion](2026-12-05-050451-the-counit-for-projection-across-an-admissible-subcategory.md).

Every exceptional triple of exterior helix objects has scalar admissible complement. If two of its grid marks share a first coordinate, their second-factor terms generate the entire Kronecker factor by the two-term generation argument above. Thus the triple contains a full column E_i⊠per(K_l). It cannot have all three marks in that column by rank. Projecting the third external object through the column gives a sum of shifts of E_(i+1)⊠D_j, since its first factor lies outside thick(E_i) and the first-factor left perpendicular is scalar. In the quotient by the column, which is per(K_l), this object generates thick(D_j); the further quotient is scalar. As the triple is admissible, its left and right perpendiculars are equivalent to this quotient. The same proof works when two second coordinates coincide.

Otherwise the three first coordinates are pairwise distinct and the three second coordinates likewise. For each ordered pair the backward graded Hom is zero, so at least one coordinate increases by exactly one. Color the three edges of the ordered triple by a choice of such a coordinate. Two edges get the same color. They cannot share a source or a target, since that would repeat the corresponding coordinate. Hence the edges from the first to the middle and from the middle to the last have the same color, and the edge from the first to the last must have the other. After exchanging axes and translating indices the marks have the form (0,0),(1,b),(2,1). Insert (1,b+1) immediately after (1,b). The resulting list is exceptional by the same one-step orthogonality. Its middle column is full, and in the quotient by that column the two outer objects generate thick(D_0,D_1)=per(K_l), as both first factors project to nonzero sums of the same scalar exceptional. Thus the four-term collection is full. Mutating the inserted exceptional past the last term moves it to the end of a full collection whose other three terms are the original triple, proving the scalar-complement assertion.

Any four-term exceptional sequence is full: its last term belongs to the scalar left perpendicular to the first three and generates it. Finally, for any autoequivalence at all, a projector whose image is a scalar category has stabilizing kernels. If its restriction to its scalar image vanishes then its square vanishes. Otherwise every nonzero object of the scalar category, being a sum of shifts of its one simple, remains nonzero under the restriction, so ker H^n=ker H for n≥1. The kernel-stabilization implication of claim 73 now gives the opposite test under the finite-side hypothesis. Its right adjoint has scalar image too when the boundary is a triple, so the same proof works oppositely. Thus the conclusions for triples and quadruples do not require a restriction on the autoequivalence.

## Exchanging identical factors

The same conclusion holds when m=l and U acts on the grid by (i,j)↦(j+u,i+v). Put s=u+v, so U² translates by (s,s). If s=0 the complete orbit of the boundary is finite. If m=2, identify the factors with per(P¹). The square of the standard factor-exchanging helix shift is tensor by O(s,s) up to shift (more generally the induced action on the specific helix products is the same). The acyclic Koszul complex for O(|s|,|s|) implies that each boundary object lies in the thick span of its strictly positive U²-translates and likewise for U⁻². If the U-forward orbit hull is invariant forwards, these identities give inverse invariance; the zero s case has already been treated. This argument only needs the prescribed action on the helix objects. For m≥3 it suffices to handle the pair with s≠0. When p=0 the positive orbit already contains two distinct full columns, separated by the translation U², so it generates D. Assume p≠0.

The determinant of the same matrix of pairings from U⁻¹W to W is now

    Δ=A_(v+1)A_(u+1)A_(p+v)A_(u−p+2) − A_(p+v+1)A_v A_(u+2)A_(u−p+1).

The identity A_(h+1)A_k−A_hA_(k+1)=A_(k−h) gives

    Δ=A_p[A_vA_(p+v+1)+A_(u+2)A_(u−p+1)+A_p].

If Δ≠0, invertibility on J would force U to permute the two decomposable lines, as before. Its square is a nonzero translation, ruling this out under a finite test. If Δ=0, choose z>1 with z+z⁻¹=m and write L_n=z^n+z^(−n). Multiplying the bracket by (z−z⁻¹)² and using A_n=(z^n−z^(−n))/(z−z⁻¹) gives

    L_(2v+p+1)+L_(2u−p+3)=L_(p+1)+L_(p−1).

Each sum determines the unordered pair of absolute indices. In fact L_(j+1)>2L_j for j≥1 by the recurrence and m≥3. A sum whose largest index is positive also exceeds 2L_0 in the only remaining comparison, since L_1+L_0≥5>4. The largest index must therefore agree and subtraction gives the smaller one. Reading off the signs gives exactly these two lists of possibilities:

    (I)   v∈{0,−p−1},  u∈{p−2,−1};
    (II)  v∈{−1,−p},   u∈{p−1,−2}.

The positive marks are translates of A=(0,0), B=(p,1), A′=(u,v), B′=(u+1,v+p) by nonnegative multiples of (s,s). Two marks with an equal coordinate and different other coordinate provide a full row or column. For marks with different values of j−i, it therefore suffices for their first coordinates to agree modulo s; translating forward to a common first coordinate is always possible.

In (I) with v=0, A and A′ share their second coordinate and differ because s≠0. With v=−p−1 and u=−1, A and B′ share their first coordinate and have second coordinates 0 and −1. The remaining case has v=−p−1,u=p−2 and s=−3. Here B,B′,A′ have first coordinates p,p−1,p−2; exactly one is 0 modulo 3. Its difference j−i is, respectively, 1−p, −p, or 1−2p. The first value cannot vanish when p≡0 modulo 3; the second and third cannot vanish for the corresponding integral p≠0. Align this mark with A.

In (II) with v=−p, A and B′ share second coordinate zero, with nonzero first-coordinate difference u+1=p or −1. With v=−1 and u=p−1, B and B′ have the same first coordinate and second coordinates 1,p−1; equality would imply s=p−2=0. Finally v=−1,u=−2 gives s=−3. The marks A,A′,B′ have first coordinates 0,−2,−1 and differences j−i equal to 0,1,p. Align B, whose difference is 1−p, with the corresponding residue. If p≡0 then 1−p≠0, if p≡1 then 1−p≠1, and always 1−p≠p. Thus a whole row or column lies in the positive orbit in all cases. Its U²-translate is distinct, so the orbit generates D. Claim 73 again gives the opposite adjunction test whenever the finite one holds, and the opposite factor-exchanging action is of the same form.
