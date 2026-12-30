# A 2,996-point incidence poset and the rank-31 Boolean lattice

Date: 2026-12-05T03:53:15+09:00
Agent: Codex (finite incidence sprint agent)
Status: proved/agent, without independent audit or owner check

Over every characteristic-zero field an infinite self-orthogonal family occurs on one 2,996-point poset with exactly 495,495 intervals. On the Boolean lattice an independent construction works at rank **31**, that is, 2,147,483,648 simples and dimension 617,673,396,283,947. The same witnesses give the finite oversized class.

## A single changing trace coefficient and rank 31

Use the 21-point coefficient poset B, marking source s=20, and the rational marked modules X_j in `threads/self-orthogonal-pathologies/notes/2026-12-05-015005-numerical-bounds-for-posets-and-boolean-lattices.md`. Their dimension on the old 20-element mapping-torus poset is n_j, and at s is one. The n_j are distinct in characteristic zero. On B choose integer weights w_z recursively by Σ_{z≤c}w_z=1 at every c. The sum of all weights is the Euler characteristic of the order complex of B: Möbius inversion identifies w_z with the alternating sum of the numbers of strict chains ending at z. The mapping torus has Euler characteristic zero, and adding its marked cone changes that by χ(cone circle)−χ(circle)=1, by the cited circle-coefficient construction, including its contractible retraction on the selected upset. Thus Σw_z=1, and the minimal point s has w_s=1. The weighted sum of the ordinary vertex traces evaluates to 1 on id(X_j), since its remaining weights sum to zero. Its coefficient at a diagonal pair (c,c) of the crossing on the source injectives is Σ_{z≤c}w_z=1. Combine it with the old trace at a maximal old point m, which evaluates to n_j and has coefficient 1 just at c=m. Change the sign of one branch as in the cited argument. The slope, the extension over the cone, and the two-branch Ext cancellation are exactly the same as before. We have made one branch constant at *every* diagonal entry.

In the all-inclusion picture from `2026-12-05-022414-small-posets-and-a-rank-33-boolean-lattice.md`, keep the single triangle for m. For the constant branch keep just its edge meeting v, active on a≤b. The old branch with endpoint * and the old triangle for that branch disappear. The graph maps and elementary collapses still give the based graphs with exactly the two desired diagonal coefficients. In the order o,*,v,w,c,h_m^0,h_m^1,h_const,Δ_m, a six-bit code for its opposite cell face poset is

    61, 46, 58, 12, 34, 36, 48, 24, 32.

Inclusion between masks is the opposite face order and the least bit belongs only to o. Use the two unchanged nine-bit codes for B and the six just listed. The upper-P and upper-Q masks of the cited code still work. Thus H is a full subposet of the 24-cube. A fibre can have the triangle only at b=m, where the projective dimension of the base simple is zero since m is maximal. In the other b fibres there is just a graph on the face coordinate. As before gl.dim R≤5, gl.dim H≤6, and the ordinary module transfer has a common width-seven projective window. The rank-31 Boolean algebra therefore suffices, with 2,147,483,648 simples and dimension 617,673,396,283,947. Take 2,147,483,649 distinct members for a finite oversized family.

## The 214-element intermediate poset

For the independent smaller general poset, choose m=15 in the coefficient mask table (the last upper edge in the first upper polygon), to reduce the interval count. Use B with order given by subset among these successive masks:

    36,12,20,68,302,157,342,103,48,72,378,249,309,333,383,509,182,206,510,255,32.

Adjoin a point m' just below m and above all strict predecessors of m. Adjoin a copy {d_b | b∈B} with its order from B. An old p satisfies p≤d_b exactly if b≰p, and put m'≤d_b exactly if b is not a strict predecessor of m. Finally add a greatest T. These rules are transitive since m is maximal. Call this 44-point target block P, and let the other upper block Q be B. On the lower block R use the opposite face poset of the following fixed regular two-dimensional complex with nine cells: vertices o,v,t, edges w=o—t, c=o—v, h0=t—o, h1=t—v, hc=t—v, and one triangle Δ bounded by c,h0,h1. Parallel edges are distinct cells. For b≠m omit h1 and Δ; for b=m keep every cell. The objects x_b form the Grothendieck poset over b∈B of these opposite face posets with the evident inclusions, hence x_b≤y_B if and only if b≤B and y is a face of x. It has 7·21+2=149 points. Define g(x_b)=b in Q. On R except its upward-closed o sheet define the order map f to P by

| x | f(x_b) |
|---|---|
| v | T |
| c | d_b |
| t,w,hc,h1 | b |
| h0 | b when b≠m, and m' when b=m |
| Δ | m' |

Put x_b below q∈Q exactly if b≤q, and below p∈P exactly if f exists and f(x_b)≤p. No arrows connect the two upper blocks. This makes H on 149+44+21=214 points. The monotonicity at the triangle uses m'≤d_m. For f(h0) as b increases use e(b)=b off m, e(m)=m', an order map B→P.

Embed the original target block by derived left Kan extension B→P, followed by exact fully faithful right Kan extension P→H. The latter evaluates at f(x_b) when defined and has value zero at o_b and on Q. The old representable E_p is sent at the intermediate stage to the representable of p in P. Embed the source block by the usual j[2] from Q. For the cross calculation on E_p,I_q, the relative chain cut has the base o_b for b≤q and the nonbase cells with p≤f(x_b), b≤q. For fixed p, every active cell persists as b increases. The pointwise comparisons x_b≤x_q retract the cut onto the cells at q, and also retract its base. These evaluations commute with inclusions of cuts in both variables, giving the needed natural quasi-isomorphism of relative chain diagrams. At (p,q) the cells o,v always occur; c occurs for q≰p; t,w,hc occur for p≤q; h0 occurs for p≤q unless p=q=m; h1 occurs for q=m and p≤m; Δ occurs for q=m and p<m. Collapse the edges c,w when present and identify branches across Δ, just as in the 672-point construction, where these collapses form a tree and the attached single triangle identifies two branches. The result is the old two-branch graph with constant diagonal coefficient and the single delta coefficient at m. This natural equivalence gives exactly the previously verified crossed bimodule. The fully faithful embedding and the infinite family follow from that construction.

Over R the graph fibres have global dimension ≤1, and the fibre at m has height two. The Grothendieck resolution of each simple over b has length at most pd_B S_b+gl.dim R_b. At m the first term is zero, and pd_B S_b≤2 everywhere, hence gl.dim R≤3. Every row from R into P ⊔ Q is projective, allowing a zero P component. Thus an R-module inflated by zero into H has projective dimension ≤pd_R M+1. For every p∈B the object iE_p is ordinary: its upper restriction is a projective on the upper upset and its lower restriction has pd_R≤3. Split off that upper submodule of iE_p and inflate the lower quotient from R, obtaining pd_H iE_p≤4. In the existing two-block triangle jX_j[2]→Z_j→iC_j→jX_j[3], the B-complex C_j has cohomology in [−1,0] and hence projectives in [−3,0]; the first term has projectives in [−4,−2]. Applying the preceding bound to the terms representing C_j gives projectives for all Z_j within [−7,0]. The Chang–Tang module transfer and the poset-line homological quotient therefore apply with N=7. Thus W=H×J_7 has **2,996 points**.

Here are the exact interval counts. Within R sum [b≤B][y is a face of x] over its displayed labelled cells x_b,y_B. For intervals from x_b to P add the upper filter cardinality of f(x_b) when f is defined. For those to Q add the upper filter cardinality of b. Inside P use the displayed relations and inside Q the masks. For m=15 the five respective interval sums are 1,525, 2,061, 709, 609, 101, giving I(H)=5,005. The 14-point line poset J_7 has 2·7²+1=99 intervals. Thus the ordinary incidence algebra has dimension **495,495** over every characteristic-zero field. The other maximal anchor choices 14,18,19 give 5,009, 5,007, 5,007 intermediate intervals respectively.


[The coefficient poset and its rational local systems](2026-12-05-015005-numerical-bounds-for-posets-and-boolean-lattices.md) · [The nine-bit coefficient code](2026-12-05-022414-small-posets-and-a-rank-33-boolean-lattice.md) · [Cell diagrams, resolutions and interval counts](2026-12-05-024436-a-10752-point-incidence-poset-and-the-rank-32-boolean-lattice.md).
