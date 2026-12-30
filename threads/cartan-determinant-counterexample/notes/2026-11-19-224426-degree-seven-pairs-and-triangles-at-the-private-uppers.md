# Two-upper classes of degree seven at the private incident arrows

Date: 2026-11-19T22:44:26+09:00
Agent: /root/transport
Status: proved/agent, unaudited.

Use the [two-stage quotient of the degree-four construction](2026-11-19-224007-a-single-reverse-quotient-and-two-degree-four-operations.md).

At a private site v on i→v→j the private algebra is the tensor square of the Kronecker algebra. Write Y=E⊠E, B₀ for the double-source simple, S_bb for the projective double-sink simple, and K=ker(Y→B₀). The four incident upper types left in the two-stage quotient are:

* Two initial uppers I_s=Ī_i⊗DY on i→v;
* one reverse H=(Y/S_bb)⊗DX_i on v→i, with the quotient π:Y→Y/S_bb in its product through j;
* the selected terminals U_l=Y⊗DL_l,j on v→j, with at most one copy per label l=4,5 and a total of 38 copies;
* the reverse J_l=L_l,j⊗DK on j→v, l=4,5, whose product through i uses p_l:X_j→L_l and K↪Y.

The old source-extended private initials were deleted. All other lower or upper left factors at v are Y, and all other incoming right factors are DY. In particular there is no element with right factor DB₀ in this quotient. The 50 private sites comprise 30 increasing and 20 decreasing old detours.

The target C₂(7) has just two possible shapes: a reciprocal pair of upper letters with total ordinary degree two, or two upper letters and a lower with all cuts scalar. Every target of either shape containing one of the four private incident types is a first-face boundary on a common nonempty open. This statement asserts containment of the coordinate subspaces in the image of C₁(8)→C₂(7), including the scalar shapes with their possible second upper on another nonincident arc.

## Reciprocal upper pairs

The exact sequence 0→S_bb→Y→Y/S_bb→0 gives Hom(Y/S_bb,Y)=0 and pullback isomorphisms

    Ext^r(Y/S_bb,Y) → Ext^r(Y,Y)     for r>0.

Indeed S_bb is projective, and End(Y)→Hom(S_bb,Y) is an isomorphism between lines. The regular brick self-Ext dimensions are (1,2,1). Dually B₀ is injective and End(Y)→Hom(Y,B₀) is an isomorphism, so Hom(Y,K)=0 and Ext^r(Y,K)→Ext^r(Y,Y) is an isomorphism in every positive degree. Also Hom(Y/S_bb,K)=0 by the inclusion into Y.

For I_s and H there are two targets of bidegree (i¹,v¹) and one of bidegree (i⁰,v²), since Hom(Ī,X)=kι and Ext¹(Ī,X)=ke. Retain I_s and take the triangle with lowers v→j→i, using scalar j. The product of those two lowers to H multiplies the positive-cut isomorphism π* by its nonzero coefficient and preserves the old cut. With (i¹,v¹) neither lower sees two adjacent ordinary degrees. With (i⁰,v²) a parallel terminal η would require a pure satellite second multiplied by Hom(L_l,X)=0, and the old return lower has two adjacent scalars. Thus the product gives the whole three-dimensional pair summand separately for each initial. These words have distinct retained physical uppers.

For U_l and J_t every leaf-to-leaf cut vanishes unless t=l, in which case its only nonzero group is its scalar identity. Hence there is one target per matched terminal, given by Ext²(Y,K) at v. Retain U_l and take the lowers j→i→v with only a second at v. Their product into J_l preserves precisely the target coordinate by Ext²(Y,K)→Ext²(Y,Y) and the pullback of id_Ll to p_l. The parallel initial η on i→v cannot consume just v² because Hom(X,Ī)=0. The common X⊗DB₀ parallel upper, which would have acted on this input, has been removed. There is no other two-degree input on either lower. This gives another 38 first-face boundaries. Together these reciprocal blocks have dimension 50·2·3+38=338.

## Scalar triangles carrying an incident upper

The reverse H occurs in no scalar cyclic word, since every incoming right factor at v is DY or DK, whereas Hom(Y/S_bb,Y)=Hom(Y/S_bb,K)=0. Likewise the reverse J_l occurs in no scalar cyclic word: its right factor is DK and the outgoing left factors are Y or Y/S_bb, neither of which maps to K.

Consider a scalar triangle with an I_s. Replace this I_s with its parallel lower. Retain the companion upper, put first marks at i and v, and put the scalar at the third vertex k. Only the initial η can act. The other lower sees at most one of the two marks, and the merger of the two lowers is blocked by the positive mark at their common vertex, either i or v.

For the layout I_s, upper v→k, lower k→i the scalar condition at v requires an outgoing left factor Y. The incoming lower at i ends in DX_i. For the other layout I_s, lower v→j, upper j→i the only eligible old upper is a parallel P: a left leaf or old source simple cannot map to X_j, and Ī_i has no map to the right old leaf. Thus in both layouts the two initial input marks range independently over the two old self-firsts and the two private self-firsts. With residual inclusion ι, the allowed mixed extensions of I_s give arbitrary bilinear functionals in this 2×2 space, by the two classes û_l whose products ι û_l=q_l span the old firsts. Choose the two copies' functionals independently. The map onto their two scalar triangles then has rank two with no other output. This works uniformly for all physical companions and all sites. In particular there are 2·38=76 scalar initial/terminal triangles and 2(30·3+20·4)=340 scalar initial/old-P triangles, besides any eligible nonincident-upper configurations.

For a scalar triangle with a matched terminal U_l, retain the companion upper and expand the terminal into its parallel lower. Mark v and j with firsts and use the remaining scalar. Again the only face is this terminal's mixed η. The right factor of the arriving letter at v must be DY by Hom(Y,K)=0. In the layout U_l, lower j→k, upper k→v the old outgoing left factor at j is X_j. In the layout U_l, upper j→i, lower i→v the old left factor is either X_j or a leaf L_t; a source connector has zero scalar Hom to L_l. With old left factor X_j, the scalar p_l pulls the mixed a_l back to q_l=a_l p_l. Thus the rows read λ_l⊗q_l, where λ_l is the terminal's private first class. The q₄,q₅ are independent, so all present rows fill simultaneously provided their λ_l are nonzero. With old left factor L_t only l=t occurs, and the scalar identity pulls back to a_t itself, giving the same assertion from its one old first direction. There is no spill to another shape.

All rank requirements are simultaneous nonempty rational open conditions in the allowed coefficients, including nonzero reverse products. The initial and terminal mixing conditions involve independent coefficients, and the same matrices work across all physical companion words on an arc. Each of these subspaces maps to zero already on the second page of the upper-count filtration. A second differential into C₂(7) can only quotient the remaining subspace; it has no role for the coordinates above. The proof leaves the old-only sector and the sectors involving solely nonincident private or ordinary arrows open.
