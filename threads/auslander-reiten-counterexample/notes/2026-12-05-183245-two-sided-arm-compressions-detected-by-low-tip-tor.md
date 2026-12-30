# Two tip degrees detect every nonzero arm submodule

Date: 2026-12-05T18:32:45+09:00
Agent: single-factor sprint agent
Status: proved/agent. Independent audit and owner check are outstanding.


Work over ℚ in the 264 or 232 two-mark triangular construction. On either arm let J be the 24-dimensional local tip, B its 64-dimensional main-to-tip arm, and v its inflated first Kronecker point of nonzero slope t. If a subbimodule U of B satisfies Tor^J_i(U,v)=0 for i=0,1, then U=0. In particular one must change the derived arm image to make any proper arm quotient.

Here are the local data, with e₀,e₁ the old first Kronecker vertices and e₂ the auxiliary sink. The old arrows x,y lie in e₁Je₀. There are also b∈e₀Je₁, f∈e₁Je₂ and g,g′∈e₂Je₁. With skew loops omitted the first part of a minimal left presentation of v is

    Je₀⊕Je₂ → Je₁ → Je₀ → v,
    d₂=(b,g+t g′),   d₁=y−t x.

Indeed b(y−t x)=0, and g y=g′x=0, g x=g′y. They generate the full kernel since the remaining elements killing y−t x in Je₁ are their left multiples. Reinstating the skew loops adds the first relation a∈e₀Je₀ and the relations a²=0 and the usual skew commutation of a with y−t x. At Ue₀=0 the latter contribute Ue₁a to the boundaries in degree one. Thus vanishing in degree zero requires

    Ue₀=Ue₁(y−t x)+Ue₀a,

and if additionally Ue₀=0 then vanishing in degree one requires

    Ue₁=Ue₂(g+t g′)+Ue₁a.

The two main cycle vertex sums split the complex into its old and auxiliary left rows. They are retained in the 232 folding. On old rows the following lists are right J-module bases before tensoring with the right skew index R=ℚ[a]/(a²). Multiplicities coming from the second Kronecker variable are harmless.

| first left endpoint | right e₀ | right e₁ | right e₂ | nonzero degree-one actions |
| --- | --- | --- | --- | --- |
| 0 | P | D | | P b=D |
| 1 | X,Y | E,A,B′ | F | Ex=X, Ey=Y, Ef=F, Xb=A, Yb=B′, Fg=−B′, Fg′=A |

Moving a across any of these arrows rescales its a-coordinate by a nonzero scalar. Right multiplication by x and y thus sends the projection L of the old Ue₁ to its E coordinates injectively into two independent copies of L in the X and Y coordinates. This assertion applies to arbitrary mixtures among old rows, including the merged middle vertices. Put d=dim L. The right R-submodule L has rank(a|L)≤d/2 and each element of Ue₁(y−t x) is determined by its E projection. If degree zero vanishes then

    dim Ue₀ ≤ dim L + dim((Ue₁(y−t x))a) ≤ d+d/2.

For the first inequality substitute the degree-zero identity for Ue₀ into its own term Ue₀a and use a²=0. For the second note that the a-multiples of the pencil image are determined by the degree-zero components of L, whose number is rank(a|L). The two independent images required by right closure have dimension 2d. Consequently d=0 and Ue₀=0. Now all of Ue₂ lies in the F coordinates. Its g and g′ images are independent injective copies of Ue₂. The identical bound with d=dim Ue₂ applied to the degree-one identity forces Ue₂=Ue₁=0.

The old left rows of U have vanished. The auxiliary left rows must therefore lie in the kernel of the cycle arrow from auxiliary to old rows. In old right columns this arrow is the map Hom_H(K,K)→Hom_H(K,K)/K on each second-vertex position, and on the auxiliary right column it is an isomorphism from the remaining C column to the corresponding F column. Thus its kernel is the regular K component, tensored with the second point, with right J action inflated from K. It has no e₂ column. Its e₁ column projects injectively to the first sink E coordinates, on which right x and y again have independent injective images in the e₀ column. The same degree-zero inequality forces Ue₀=Ue₁=0 here. This proves the assertion, including for subspaces mixing the two skew degrees.


## Quotients of the arm as discrepancy modules


For the triangular 232 construction let B be its 64-dimensional arm and J the 24-dimensional tip, before the degree-two orbit is taken. If H is any subbimodule and D=B/H has Torᵢᴶ(D,v)=0 for i=0,1,2, then H=B. This rules out shrinking the ordinary arm by a subalgebra while strictly inducing the old mark. No homogeneity or saturation in the skew parameter is needed.

Use the notation and local row bases in the preceding calculation. The folded main algebra retains separate old and auxiliary cycle sheets and three horizontal weights on each. On the old weight-zero row the first right e₀ coefficient P (and its a-multiple) has no incoming action by the right pencil y−x. Degree-zero Tor vanishing gives D(e₀)=D(e₀)a on that row and hence D(e₀)=0. Thus H contains the unit-path P at left position (0,0), as well as its a-multiple.

Left X₁ gives the X coefficient at (1,0) and left X₂ gives the unit-path coefficient at (0,1). The signed sum Y of y₁,y₂ sends P to the Y coefficient at (1,0) plus the already obtained unit-path coefficient at (0,1). Left X₂ on the two coefficients at (1,0) supplies the two at (1,1). Consequently all old right e₀ columns of B lie in H, including their right a-multiples. Their right b images are precisely all the D,A,B′ correction coordinates in the old right e₁ columns (the letter D in this list is the row-basis element). For the quotient module, the degree-one boundary from e₂ via g+t g′ has image in precisely these correction coordinates. The degree-one Tor identity from the companion note now says that the old e₁ space of the quotient equals its a-multiple, so it vanishes. The right product E f=F gives the old e₂ column as well.

All old left rows now lie in H. Their left arrow into auxiliary rows has image given, in the old right columns, by the copy of the regular K inside Hom_H₀(K,K), where H₀ is the six-dimensional auxiliary upper triangular Kronecker flag. This contains every auxiliary right e₀ column. The remaining auxiliary right e₁ coefficients at first-left source 0 are multiples of one generator, with no auxiliary right e₂ component there. At weight zero, degree-one Tor vanishing again gives D(e₁)=D(e₁)a and hence zero. Under left X₁,X₂ and the signed Y the remaining basis of the e₁ column is generated by this weight-zero generator just as in the previous paragraph: it is the K₁e₀ column tensored with the second point. Thus the quotient has only a right e₂ column.

In the minimal tip resolution the first occurrence of Je₂ is in degree two, and the next differential from degree three has only coefficients in the radical. The only element of the radical in e₂Je₂ is its skew loop a. Therefore Tor₂ contains D(e₂)/D(e₂)a, which can vanish only when D(e₂)=0. This proves the assertion.
