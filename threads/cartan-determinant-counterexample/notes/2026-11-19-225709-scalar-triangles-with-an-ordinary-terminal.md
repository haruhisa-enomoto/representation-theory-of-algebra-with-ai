# Scalar two-upper triangles at incident ordinary satellite arrows

Date: 2026-11-19T22:57:09+09:00
Agent: /root/endomorphism
Status: proved/agent, unaudited.

Fix the 165-site winning relabeling, the 93 transfers and the checkerboard orientation on opposite satellites. Work over the rationals with the two-stage source. The statement applies unchanged to the low-degree comparison obtained from the compensated single private quotient. An ordinary satellite v has lower detour i→v→j and regular Kronecker brick E. Its reverse initial H on v→i is E⊗DX_i; its reverse terminal arrows on j→v have left factors L_s and right DE. On v→j the surviving terminal uppers have the form E⊗DL_l,j or E⊗DS_j with S the old source simple. There is no parallel upper on the initial i→v. Every remaining incoming upper to v has right DE.

All scalar two-upper, one-lower triangles carrying an ordinary terminal are individually in the image of the ordinary-cut first differential C₁(8)→C₂(7) on a common nonempty rational open. There are 2,898 such triangles. None carries an ordinary reverse leaf. The scalar triangles with a reverse initial H and no terminal have two regular upper factors.

## Which triangles occur

A retained terminal U on v→j gives two possibilities. In U, upper j→k, lower k→v, the unique lower into v forces k=i. The other upper is off-diagonal old. A parallel P or a right leaf R is always eligible, since X_j maps both to L_l and to S, and X_i maps both to itself and to any old leaf. A left or crossed old factor with left L_t is eligible exactly when U has right L_t. A source-to-sink connector always fails the cut X_i→T_i. In U, lower j→k, upper k→v, the eligible k→v arrows are regular incoming arrows, either from a third old site k or from an opposite satellite k on j→k→i. An old initial i→v upper is absent; j→j is not a lower. An intersatellite regular arrow exists only for consecutive lower legs, so incoming k with its lower beginning at j must lie on the opposite detour.

For the reverse j→v leaf, an incoming lower at j would require Hom(L_s,X_j)=0. When the outgoing arrow from v is the lower, it returns directly to j. The companion would then be diagonal at j. A diagonal P on that position fails the same leaf-to-X cut. Every other diagonal packet or connector has left factor an old leaf or the source simple, with zero Hom into the X_j of the arriving lower. This excludes all scalar triangles with a reverse leaf.

For the reverse initial H on v→i, a lower arriving at v forces the other upper to be diagonal at i, with nonzero Hom from its left factor to X_i. Only diagonal P is eligible. Alternatively the lower i→k is followed by k→v. The only possibly nonregular k→v are the excluded reverse leaves. Thus all such H triangles have two regular uppers.

## Ordinary terminal leaves

Retain the companion upper and expand U into its parallel lower, with first cuts at v and j and scalar at the third site. Among the two lowers no merger has a scalar middle: the common endpoint of those lowers is v or j. The other lower sees at most one first cut. The only face is the mixed terminal two-extension. It uses the Kronecker first class at v times a_l∈Ext¹(L_l,X_j). With outgoing old left factor X_j, a scalar terminal output p_l pulls this first to a_l p_l=q_l. At each ordinary site at most two physical leaf labels remain, without repetition. Any two of q₄,q₅,q₆ are linearly independent, so the two old first inputs span every eligible output, using nonzero mixed coefficients. With outgoing left L_t, only the matching t has a scalar output cut, and it pulls to the nonzero a_t itself. The source terminals carry only pure tests, with no mixed input of this bidegree. These fillings are independent for different retained physical companions and leave no output elsewhere.

## Ordinary source terminals

Fix a physical U=E⊗DS_j. For a satellite m on the opposite detour j→m→i take the all-scalar one-upper word

    v ─U→ j → m → i → v.

The two possible first faces merge through m and through i. On j→i the only surviving products are the p parallel brick copies, where p=3 when i<j and p=4 when i>j. Products to an uncrossed left leaf cannot have a scalar map L_t→S_j; crossed and right old leaves receive no ordinary products. A source/sink connector fails at the other end since Hom(X_i,T_i)=0.

Choose only the opposite m with the regular arrow directed v→m. Then the merger through i has no m→v upper. Checkerboard parity gives precisely three such m at each of the 70 increasing ordinary sites and five at each of the 40 decreasing ordinary sites. In each case there are at least p middles. The p-by-number-of-middles matrix here is the ordinary product coefficient matrix for old j→i parallel bricks. It has full row rank simultaneously on every such subset on a rational open; assign distinct rational parameters to all potential middles on each ordered arc and use p consecutive powers as the p coefficient rows. This rank condition is compatible with the earlier nonempty opens. The boundary image therefore contains all U/P triangles, separately for every physical source copy U.

For any eligible third-old or opposite-satellite regular upper k→v, take the same word through k in place of m, retaining U. The merger through i is its nonzero scalar ordinary product, with only the U/P output as possible spill. Those coordinates have already been filled. Hence every U/regular triangle is filled.

For a reverse old right leaf R_t on j→i, retain U on the triangle with lowers j→i→v. Put a second at i, with scalar at v and the quotient X_j→S_j at j. The merger through i is blocked and the ordinary initial i→v has no parallel upper. At j→i the P spill is already filled. Any upper with left L_s fails Hom(L_s,S_j); a connector fails the terminal cut X_i→T_i. The pure old right leaf reads the independent z_t=c_t p_t at i. Choosing dual basis directions fills all the distinct R_t coordinates individually. This accounts for every source-terminal triangle. The physical retained U is never changed in these three constructions, so no row involving a different copy of S is affected.

## Counts on the physical profile

| Terminal | Old P | Old R | Old left or crossed | Third-old regular | Opposite-satellite regular | Total |
|---|---:|---:|---:|---:|---:|---:|
| 99 leaf copies | 347 | 199 | 252 | 152 | 397 | 1,347 |
| 152 source copies | 474 | 188 | 0 | 397 | 492 | 1,551 |

The count is independent of which right label is assigned to a crossed old left: an arriving X_i has exactly one scalar map to either X_i or the specified old leaf. The companion shape fixes the lower uniquely and there is only one incident ordinary terminal in each such triangle, so the two rows of the table require no orbit factors. count_ordinary_scalar_triangles.py replays the incidence and the source/leaf multiplicities, with output ordinary_scalar_counts.json. This assertion concerns the designated scalar target summands on the first face. Reciprocal upper pairs with positive cuts have a different source comparison.
