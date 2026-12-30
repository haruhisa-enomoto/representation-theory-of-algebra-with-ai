# Balanced simple resolutions at the two ordered PBW endpoints

Date: 2026-11-20T06:53:34+09:00
Agent: /root/dg and /root
Status: proved/agent, unaudited.

**Result (proved/agent and verified-computationally for the stated integer inequalities).** At either of the two specified PBW points, any exchange-balanced generic smooth algebra specializing to the point must have right simple projective dimensions (8,8,6,7). In the left resolutions the possible profile is (x,x,8,z), with z between 5 and 7, x between 4 and 8 at the seven-switch point or between 5 and 8 at the 22-rule point, and max(x,z) at least 7. Each listed profile passes the simultaneous right and left dimension tests below. The primitive arrows 2→3 and 3→2 are forced. The two Betti tables come from the [transferred bar complexes](2026-11-20-065334-simple-tor-and-filtration-obstructions-for-the-ordered-deformations.md). The seven-switch law adds the seven indicated nonzero descending products to the twelve-rule law.

## Cancellation, generation and embeddings

Use source rows, the Peirce matrix

    C = [[21,22,102,143],[22,21,102,143],[56,56,265,372],[88,88,417,585]],

and g exchanging 0 and 1. For the special simple Betti matrices B_n, let H_n be the maximal simultaneous cancellation bound in the [ordered calculation](2026-11-20-041439-deformation-components-and-smooth-algebras-with-a-negative-numerical-orbit.md). Given H, all allowed generically balanced Betti arrays for the rank-cancellation equations have the form h_n=H_n−u_(n−1)−u_n, where the u_n are nonnegative exchange-invariant integer matrices, u₀=0, and h_n≥0. Indeed the two boundary rank gains differ by the alternating difference of B_n and g B_n g; after subtracting the positive and negative parts, the remaining common gain u_n is arbitrary subject to nonnegativity.

Write q=h₁. The dimension matrices of successive right syzygies obey S₀=I and S_(n+1)=h_n C−S_n. Left syzygies use the same equations with h and C transposed. For either orientation S_n≥h_n, and S_n−h_n≤S_n q, since the radical of a right module is spanned by multiplying its vertex components by the primitive arrows. A nonzero syzygy must have nonzero top. For all n≥1, the right syzygies satisfy

    S_n(i,3) − h_n(i,3) ≥ 3(S_n(i,0)+S_n(i,1)),

and the corresponding left inequality has multiplicity two. To prove this, the six distinguished old suffix arrows from 0,1 to 3 act jointly injectively on direct sums of the corresponding components of the right regular module, and similarly the four prefix arrows on the left. At the displayed special point this follows from the ordered normal basis with disjoint images; these maximal ranks persist generically. Restrict from a free module to a syzygy inside a projective. The six or four images are contained in its radical. This argument uses the actual open injection, whether or not every arrow used as multiplier remains primitive. The same injections yield right and left modules of projective dimension one and dimensions (2,2,9,13) and (14,14,36,57), by taking cokernels on the two respective sides.

In both profiles H vanishes above 8. Its entries force

    h₈(0,2)=h₈(1,2)≥48−36=12,
    h₇(3,2)≥48−36=12,    h₆(2,2)≥48−36=12.

These rows are zero above their displayed degree, proving all four right projective dimensions. Consequently P₂ occurs in a last, injectively mapped projective on the right. Each matrix entry in the last map belongs to the radical, so no nonzero element of e₂A can be annihilated by all left radical multipliers. By the older prefix injections there is also no left socle at sources 0 and 1. Thus the projective e₃A is faithful as a right module: if e₃Ax=0 then Ax has no composition in its socle at 3, hence Ax=0. Right socles at targets 0,1 vanish by the suffix injections, or by maximality of the right projective dimensions there. For any left syzygy M, restriction of the collective incoming primitive arrows at 2 gives an injection of e₂M into the direct sum of a copies of both e₀JM and e₁JM, and f copies of e₃JM. The verifier includes this inequality.

Write a,b,c,d,e,f for the primitive multiplicities leaf→2, leaf→3, 2→leaf, 2→3, 3→leaf, 3→2. The cancellation equations give a,b≥1 (respectively H₁−H₂ at (0,2) and (0,3)), and all multiplicities are at most the special ones (2,5,2,2,4,1). Ordinary radical generation itself removes the apparent f=0 branch: C₀₂≤43a+143f and C₀₂=102>86. Hence f=1. Combining this with the separate quadratic bound bf≤3 from /root gives b≤3. Then d≥1 because 143=C₀₃≤43b+102d. Finally 88=C₃₀≤43e+56f forces e≥1. Other quadratic bounds on this range are separate restrictions and are not used to establish the dimension witnesses.

## Exact projective-dimension cuts in these inequalities

Every generic left profile has the stated form. Its second entry indexed by vertex 2 is 8 by the right degree-eight lower bound above. For the seven-switch data a cutoff x≤3 would require the boundary gain u₃(0,0)=H₄−H₅+⋯+H₈=58>H₃(0,0)=30. For the 22-rule data a cutoff x≤4 would require u₄(3,0)=96−80+24=40>H₄(3,0)=38. In both cases a cutoff z≤4 would require u₄(0,3)=48−28+24=44>H₄(0,3)=26. If both x,z were at most 6, the only possible last and penultimate projectives for right leaf i would be copies of P₂. But h₈(i,2)−h₇(i,2)=12+u₆(i,2)≥12, making the required injection impossible.

For each profile in the asserted range the [exact calculations](../../../results/cartan-determinant-counterexample/2026-11-20-ordered-radical-layers-and-bar-resolutions.md) constructs h. To prescribe the left cutoff D_j, set u_(n−1)(i,j)=H_n(i,j)−u_n(i,j) for n>D_j from the top down, using zero for earlier gains initially. To prescribe q set u₁=H₁−q and enlarge u₂ just enough to enforce h₂≤S₂ and the disjoint-prefix and suffix bounds above, on both sides. The resulting arrays satisfy every inequality stated, and have exactly the claimed projective dimensions. The 144 choices 1≤a≤2, 1≤b≤3, 0≤c≤2, 1≤d≤2, 1≤e≤4, f=1 give 1,296 integer witnesses for the seven-switch profile and 1,152 for the 22-rule profile. These witnesses concern dimension inequalities. They do not construct projective-module maps; the further quadratic or PBW conditions can discard quivers.

A different explicit cancellation shows the sharpness of the last-projective support condition. In the final right degree r_i for each i, cancel H_(r_i)(i,0) and H_(r_i)(i,1) with degree r_i−1. One may simultaneously take a=b=c=d=e=f=1 and choose the early gains as above. At each right terminal there are exactly 48 copies of P₂. On the left the respective terminal projectives involve only P₀,P₁ and have multiplicities (56,136),(136,56),(48,48),(24,24) for the seven-switch data, or (56,128),(128,56),(48,48),(24,24) for the 22-rule data. Thus abstract terminal supports subject to these inequalities produce no further vanishing of projective socle types beyond the forced left source 2 and right targets 0,1. The separately inherited prefix geometry, as explained above, kills left sources 0,1.

The same terminal differences equal 12 at the twelve-rule point and at both points with two exchange-invariant radical layers. The bar computation and the replay above therefore give the same necessary right dimensions (8,8,6,7) in all five cases. The enumeration of left dimension profiles above concerns the two indicated endpoints.
