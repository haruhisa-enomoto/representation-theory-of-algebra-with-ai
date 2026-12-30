# Seventh cyclic homology after changing all incoming bricks at thirty sites

Date: 2026-11-19T20:24:38+09:00
Agent: /root/dg (dimension proof), /root (successor and old product assignment), /root/transport (matched terminals)
Status: proved/agent for the bounds; verified-computationally for the specified finite incidence census. No independent audit or owner check.

Use [the 165-site profile](2026-11-19-194554-exactness-of-the-sixth-cyclic-comparison-with-crossed-old-leaves.md) and its 110 oriented positive replacements. On each of the thirty full original decreasing ordinary sites v on i→v→j change the right factor of the incoming lower and all incoming unchanged upper right factors from D E_v to D S_b,v (the Kronecker sink simple). Restore the two reverse old-leaf uppers as L₄,j⊗D S_b,v and L₅,j⊗D S_b,v. Keep the old forward terminal leaves and source; in addition put S_b,v⊗D L₄,j and S_b,v⊗D L₅,j there. On each of the ten decreasing old arcs add one positive upper A⊗DW with W=ker(X→S_o) and with A the indecomposable complementary quotient with its sink framing. Change 64 further ordinary/third-old or opposite-satellite reciprocal cells, avoiding the thirty altered sites, to one positive upper with ordinary regular left factor and right factor the dual kernel of the indicated quotient at the destination. Write r for the number of new ordinary/ordinary pairs.

The dimensions C₀(8), C₁(7), C₂(6) on the ordinary cut page are

    15480, 22305+r, 4832+r.

Thus HC₇(R relative to B) has dimension at least **1993** for every choice of these cells and every specialization of the operations. If A denotes the entire quotient X/Ī, including its separate summand S_o, the middle dimension increases by 80, and the lower bound is **2073**. Indeed incoming and outgoing first faces can remove at most the two outside dimensions. A later differential cannot enter one upper, and a later outgoing target would have at least three uppers in total degree six, below the minimum eight. The bound is independent of the earlier rank tests and the Euler determinant. In characteristic zero it excludes finite total simple Tor.

## Cuts at the changed sites

Start from the [weight-nine census of the 165-site profile](2026-11-19-194554-a-dimension-defect-in-the-next-cyclic-comparison.md), with dimensions 18510,26462,5510. Write O=1+x for the ordinary Kronecker self-cut polynomial and H=1+2x+6x²+3x³ for the old X. At the changed sites the relevant substitute for O is x, the polynomial of Ext(E,S_b). The map E→S_b is zero and the first group is one-dimensional by the hereditary Kronecker Euler form. The cut from S_b to itself has polynomial 1. A two-lower triangle with one upper and a reverse lower path has outside polynomials f,g and middle polynomial h; its dimension here is [x]fgh. A reciprocal upper/lower word uses the coefficient of x³, while reciprocal upper pairs use x.

In C₀ the triangle through each changed v loses [x³]H²=30. In each four-lower word through v, replacing O by x loses precisely the first marks at its other three sites. There are three possible third old sites k, each costing six. Opposite v there are seven ordinary and three private satellites, costing five and six respectively. Thus the change per v is −30−18−35−18=−101. No such word contains two altered sites since both would belong to decreasing detours. This gives 18510−3030=15480.

For C₁ and C₂ first omit the pairs between v and unrelated old or opposite-satellite sites. The following are the changes per v.

| Family | ΔC₁(7) | ΔC₂(6) |
|---|---:|---:|
| Reciprocal upper/lower words on the two legs | −3 | 0 |
| Old return upper, reverse lower path through v | −31 | 0 |
| Three initial uppers with left Ī | −9 | −3 |
| Three old right terminal leaves and one source terminal | −11 | 0 |
| Two new matched S_b terminal leaves | +6 | 0 |
| Total | −48 | −3 |

For the reverse upper brick v→i, the reciprocal-lower polynomial changes from HO to Hx, losing three degree-three terms. Each of the two reverse old leaves now has cut polynomial (x+x²)x instead of (x+x²)O against the terminal lower, so its degree-three coefficient is unchanged. The newly added terminal uppers have no reciprocal lower.

At the old increasing return j→i the four parallel P have first exterior dimensions four each, the three right leaves three each, and the six crossed or uncrossed left leaves one each. These are exactly the decreased terms when the intervening O becomes x. The old connector contributes none. For each of the three initial uppers Ī⊗D S_b the cut against the returning unchanged E_v starts in degree one, losing one old Ī first mark and the two old middle choices. Its reciprocal upper mate loses the old Ī first mark, while the satellite first mark remains. For each E_v⊗D L_l terminal the changed incoming lower eliminates one head first and two middle firsts; E_v⊗D S_o loses just the two middle firsts. In an old matched terminal/reverse pair the leaf cuts are scalar only, so changing the other cut from O to x preserves its first coefficient. Each new terminal S_b⊗D L_l has its own scalar cut against the arriving lower, gives one head first and two old middle firsts, and has no first cut at either end of its new scalar reciprocal mate. The unmatched reverse leaf and the old source terminal give no further marked mates.

## Incident unchanged and previously released cells

For each changed v the remaining cells lie at three unrelated old sites and ten opposite satellites. None meets two changed v. For the other site t put e equal to its first self dimension, either 1 (ordinary) or 2 (old or private). If the two original regular uppers are present, each of their two one-upper triangles loses the e outside marks and two old middle marks when its v cut changes from O to x. The marked reciprocal upper pair loses the e marks at t. Thus the cell change is (−2(e+2),−e) in C₁,C₂.

If the old one-sided positive upper points v→t, its original terminal kernel had no scalar cut and first dimension e. The scalar v slot disappears, so (−e,0) is the change. If the positive upper points t→v, then t is an ordinary satellite and that upper already ends in D S_b,v. Its returning lower starts at E_v and this first cut stays as it was. Both changes are zero.

Reading the original 110 cells and the ordinary orientation order gives the following multiplicities. The [integer census](../../../results/cartan-determinant-counterexample/2026-11-19-thirty-sink-satellites.md) reads the canonical profile directly.

| Old status at v | e=1 | e=2 |
|---|---:|---:|
| Two unchanged uppers | 186 | 150 |
| Positive upper pointing out | 9 | 30 |
| Positive upper pointing in | 15 | 0 |

So these cells contribute (−2385,−486). With the previous thirty local rows this gives (15480,22637,4934) before adding the products on the decreasing old arcs and before the 64 new releases.

## Old positive endpoint product

Let A be the indecomposable summand of X/Ī with old part the complementary line module and with the sink framing. The old [quotient calculation](../../../threads/cartan-determinant-counterexample/notes/2026-11-19-192139-four-first-marked-triangles-and-a-single-reverse-upper.md) gives Hom(A,X)=0, dim Ext¹(A,X)=2 and dim Ext²(A,X)=3. From 0→W→X→S_o→0, the isomorphism End(X)→Hom(X,S_o) and injectivity of S_o give Hom(X,W)=0 and Extᵈ(X,W)≅Extᵈ(X,X) for d>0. Hence the new reciprocal upper/lower dimension in degree seven is 2·6+3·2=18 per copy. There is no first one-upper triangle because both exterior scalar cuts vanish.

For reciprocal marked upper pairs with this new copy, its opposite old increasing arc has three R_l and three crossed leaves. Against each R_l one gets Hom(A,L_l)⊗Ext¹(X,W), of dimension two: A has the leaf quotient to L_l and scalar Hom(X,W) vanishes. Against each crossed L_s⊗D L_l one gets Hom(A,L_l)⊗Ext¹(L_s,W), of dimension one. The latter first group agrees with Ext¹(L_s,X) by the W sequence and RHom(L_s,S_o)=0. Hom(L_s,W)=0 because it embeds in Hom(L_s,X)=0. The ordinary parallels and uncrossed left leaves consequently have no total-first mate. A connector would require a scalar Hom(A,T) or Hom(S_o,W); both vanish, from the onto sink framing of A and the absent old source in W. This gives exactly nine new marked upper pairs per decreasing arc.

If the full quotient A⊕S_o is used, Ext²(S_o,X) has dimension four and its lower groups vanish. It adds 4·2=8 to the one-upper count for each arc. It adds nothing in total first for opposite upper pairs, since the old possible right factors X, L_l and T receive no ordinary map from S_o and the opposite left factors X,L_l,S_o admit no Hom into W. The old positive addition therefore gives (15480,22817,5024) for indecomposable A and (15480,22897,5024) for the full quotient before the last 64 choices.

## Final releases

All new choices have unchanged lower exterior factors. An ordinary/ordinary cell changes the two higher dimensions by (−7,−2), whereas an ordinary/private or ordinary/old cell oriented from the ordinary end changes them by (−8,−3). This follows by deleting both ordinary upper triangles (each has the two old middle firsts and the exterior firsts), then restoring a single triangle with just the one or two first cuts at its kernel destination. The opposite upper mate disappears. All three types change the middle excess by −5. For r ordinary/ordinary cells the respective total changes are −512+r and −192+r, proving the asserted dimensions.

In fact this exclusion covers every number of further permitted releases. Before them the indecomposable case has excess 2313, and there are only 424 eligible cells. Among the 80 unaffected ordinary sites their three unrelated old sites yield 240 cells, 24 already released. Per old unordered pair there are 7 unchanged ordinary/ordinary opposite choices and 17 ordinary/private choices before prior releases. Ten of the 70 former cells and 22 of the 170 latter cells have already been released, leaving 216+60+148=424. Converting all 424 still gives HC₇ of dimension at least 2313−5·424=193. The full-quotient bound is larger by 80.


## The old two-site product on this family

There are six scalar middles on a decreasing arc after the three full ordinary sites lose their scalar cut. The three old parallel upper bricks may each test a different middle and the new A⊗DW tests both first marks on a fourth. The four uncrossed leaf copies have either multiplicities (2,1,1) up to permutation or (2,2,0), as read directly from the physical profile. Assign one pair of distinct labels to each of the remaining two middles. The two old first forms selected this way are independent. This makes the decreasing product injective on all 24 first/first inputs, independently on each of the ten decreasing arcs. The additional matched terminals detect the period with a first mark at the changed satellite, as proved in the [period calculation](2026-11-19-202438-periodic-tor-after-changing-the-satellite-lower-to-a-sink-simple.md). These local maps coexist on a nonempty rational open. The higher cyclic dimension bound nevertheless excludes every specialization.
