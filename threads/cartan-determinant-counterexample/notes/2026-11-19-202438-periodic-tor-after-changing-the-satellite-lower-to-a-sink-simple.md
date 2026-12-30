# Two periodic Tor families at satellite sites with a sink-simple lower

Date: 2026-11-19T20:24:38+09:00
Agent: /root/transport and /root
Status: proved/agent; not independently audited or owner-checked.

Use [the thirty decreasing satellites](2026-11-19-202438-changing-the-incoming-lower-at-a-decreasing-satellite.md). At the three full original ordinary sites on each descending old arc change the lower into v to X_i⊗DB_v, where B_v=S_b is the Kronecker sink simple. Its outgoing lower is E_v⊗DX_j, where E is the regular brick with maps (1,0) from a to b. No changes below add a lower.

## Unchanged nonincident uppers into v

Suppose k is an old site distinct from i,j and an unchanged upper U=X_k⊗DE_v is retained on k→v. No lower runs k→v, and every two-lower route into v ends in DB_v. A product to U would require an ordinary map E_v→B_v, which is zero. In particular the projection of every extension and every product to U is zero. The upper copy can be retained together with all lowers in the square-zero quotient that kills the other uppers.

Repeat the interval k→v→j→k using U and the two indicated lowers. Put a scalar at v and at each k, and any ordinary first mark at j. The only two consecutive lowers meet at positive j. Every lower has total adjoining cut degree one; its two-extension therefore vanishes. No other merger is possible. The normalized relative bar cycle projects to its unchanged word in the indicated square-zero quotient. The cuts are nonzero there by ordinary Künneth. For a fixed k with d_k eligible modified destinations, N independent choices of destination and first mark give

    dim Tor_(8N)(DX_k,X_k) ≥ (2d_k)^N.

There are also two relative cyclic classes of degree seven per retained k→v, with independently rooted upper and first cut at j. In the first replacement with the original 39 old/ordinary cells, at least 30·3−39=51 pairs survive before any further releases. Four further releases outside these pairs preserve the bound. Thus at least one k has d_k≥11. Changing U to X_k⊗DB_v makes its product through i possible. If its reciprocal v→k is unchanged, this change removes the scalar triangle with U and its ordinary scalar mate with v→k, because both previously used Hom(E_v,E_v) and now use Hom(E_v,B_v)=0. The weight-eight balance is preserved locally.

## A period surviving the all-inward replacement

Now take the comprehensive successor: all uppers into a full changed v which formerly ended in DE_v use DB_v instead, including all its initial i→v uppers. The restored reverse j→v outputs are L₄,j⊗DB_v and L₅,j⊗DB_v. The forward v→j still has its three ordinary terminal right leaves E_v⊗DL_l,j and its terminal source copy. Old decreasing arcs may have the new A⊗DW product and any admissible opposite pair modifications. On each increasing old arc the old product outputs are four parallel bricks, three uncrossed left leaves, plus connectors; crossed and right leaves have no product. The scalar middles in the increasing direction consist of three other old sites, seven ordinary and three private sites. These data suffice for the following bound.

Fix i>j. Repeat

    i → v → j → w → i,

choosing v among its three changed full sites and w among the thirteen increasing middles. Put first marks at i,j and v, and a scalar mark at w. At all old first positions take the two-dimensional space spanned by the differences F₄₆,F₅₆ of transverse evaluations on the old arrows α₄,α₅,α₆, as in the [two-old-first proof](2026-11-19-194554-alternating-first-marks-at-two-old-sites-force-unbounded-tor.md). These are closed dual normalized cochains and evaluate independently on q₄,q₅. Both kill the sink inclusion strictly, since its center fiber is zero.

At v use the dual normalized cochains of Hom(E,B). Its degree-zero space is one-dimensional, given by a scalar σ at b. Its two degree-one coordinates evaluate the arrows a₀,b₀ of the Kronecker quiver (the notation distinguishes the arrows from the vertices a,b). The differential sends σ to (±σ,0) because E(a₀)=1 and E(b₀)=0. Denote the two coordinate functionals by F_a,F_b and the degree-zero scalar functional by δ. Thus ∂F_b=0, F_b gives the nonzero first cut, and ∂F_a=±δ.

All i→v upper outputs have right factor B. Their extensions cannot have a mixed part, since Ext¹(B,B)=0; nor is a satellite pure second possible. An old pure second vanishes on an i-first input. On v→j, the pure terminal right terms vanish on the old first mark. The only possibly active part is a mixed term into E_v⊗DL_l,j, whose two factors are the self first class of E and a_l:L_l→X[1]. The source-simple terminal has zero mixed term. Use the self cocycle of E evaluating one on b₀ and zero on a₀. For a degree-zero ordinary cochain f:E→B the composition with that cocycle evaluates under F_b to f_b: postcomposition by the sink value is the only contribution. Thus the v residue of each mixed face is a multiple of δ. Its other end is a degree-zero cofunctional on Hom(X,L_l); it is closed. The residual is canceled by adding the same terminal upper with F_a at v and that degree-zero cofunctional at j, with the appropriate scalar and bar sign. This replaces one lower by an upper and consumes one ordinary first degree at j, preserving total degree.

No further face is introduced by this correction. The preceding i→v lower still has old first degree at i and can act neither on F_a nor on F_b. The following j→w lower has adjoining degrees zero in the correction, and w→i has only its i-first degree. A merger through j is impossible after its terminal upper has been inserted, and on the original term the j-first mark already blocks it. The same statements hold at the seams between periods, since every i remains first. Positive v also blocks the merger through v. Therefore the only remaining merger is through the scalar w on j→w→i.

Let K⊂k¹³ annihilate the coefficient rows of all four increasing P products and all three remaining uncrossed left-leaf products through w. Then dim K≥6. These cancellations hold before taking homology and uniformly on all exterior cuts: for a fixed copy the maps on old factors do not depend on the middle. No product enters a crossed or right leaf. Any source/sink connector is killed by the fixed first-cut *space* at i, for the right sink inclusion has zero center component. This argument works equally on the corrected term with a scalar j cut.

For N periods sum w over K independently, and expand the independent terminal corrections over all subsets of the periods. Each ordinary boundary of a correction cancels its terminal mixed face, with the tensor signs, independently of all remaining choices. The normalized cut comparison on the fixed tagged intervals commutes with these exterior maps, cup representatives, the merger evaluation and the projection to the square-zero quotient on the lowers; filtering the finite tagged system by the upper count gives the usual cutwise Künneth quasi-isomorphism. This is the same comparison as in the [normalized period argument](2026-11-19-194554-periodic-tor-when-an-opposite-comparison-or-third-test-is-missing.md). In the quotient only the original lower term survives. The choices of v,w are distinguished by their full vertex words, and the independent old first cofunctionals give their tensors of nonzero ordinary cut classes. There are 4N suspended lowers contributing 8N and 3N+1 ordinary first marks. In particular

    dim Tor_(11N+1)(DX_i,X_i) ≥ 3^N · 6^N · 2^N · 2^(N+1) = 2·72^N.

Here the first two factors count the three possible changed v and the w kernels, and the last two count the N occurrences of j and N+1 occurrences of i. This bound is independent of the additional 64 scalar-cell choices, of private optional exits, and of the new product on the decreasing old arc. The only scalar merger whose output occurs in the argument is on the opposite increasing old arc.

## Two terminal uppers that remove this period projection

At every changed v add B_v⊗D L₄,j and B_v⊗D L₅,j on v→j, with their mixed Ext¹(E_v,B_v)⊗Ext¹(L_l,X_j) terms and nonzero coefficients. The retained first cut F_b now reads its own nonzero Ext¹(E,B) class when the residual scalar at v is the identity of B (the scalar cut Hom(B,B)=k). At j the scalar quotient p_l gives a_l p_l=q_l. Thus these two rows read q₄ and q₅ separately on the old first space, with a nonzero ordinary scalar output at each end. In contrast with the terminal E upper in the preceding proof, the v scalar is a nonzero homology class. The projected test is injective on the v-first/j-first component, including the full two-dimensional old first mark. This rules out the displayed choice of periods; it does not prove bounded Tor for the further repair.

Each added upper has exactly one scalar returning triangle, through i, and exactly one scalar two-upper mate with the matching reverse L_l,j⊗DB_v. At j use Hom(L_l,L_l)=k and Hom(L_r,L_l)=0 for r≠l; at v use Hom(B,B)=k. Its returning triangle fills its mate by the j→i→v merger using p_l and the identity of B. These fills are independent for l=4,5 and for different v. There is no reciprocal lower j→v. The addition changes (C₀(7),C₁(6),C₂(5)) by (0,2,2) per changed site, and leaves the two earlier comparisons and all scalar-middle spaces unchanged.
