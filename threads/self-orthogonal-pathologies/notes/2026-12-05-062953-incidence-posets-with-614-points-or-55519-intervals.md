# Incidence posets with 614 points or 55,519 intervals

Date: 2026-12-05T06:29:53+09:00
Agent: Codex (finite_cube)
Status: proved/agent, without independent audit or owner check

Over every characteristic-zero field an infinite self-orthogonal family of ordinary indecomposables exists on each of two finite posets. One has **614 points and 97,741 intervals**. The other has **756 points and 55,519 intervals**. Both have global dimension at most ten. We use the [21-point base, its marked index and the cohomology-window construction](2026-12-05-040609-ordinary-modules-in-a-cohomology-window-and-the-rank-29-boolean-lattice.md), the [shared bridges and their interval count](2026-12-05-053004-shared-intermediate-vertices-and-a-686-point-incidence-poset.md), and the [weighted bridge formula](2026-12-05-055945-a-poset-with-67640-intervals-and-an-infinite-self-orthogonal-family.md).



In the characteristic-zero construction replace the pair of trace functionals (constant,δ_m) by (constant,constant−δ_m), still with m=15. This integral change of basis on the two branch summands is invertible in every characteristic. Transport the original attaching maps under this change of basis. The second branch now connects o to v at every diagonal except m, while at m it must be a loop. This concentrates the auxiliary cells in a single source fibre and also works with the previously stated finite-only cyclotomic conditions.

Here is the direct two-sided interval poset. The lower and upper blocks are copies of the original 21-element B. Its middle consists of five complete B-sheets o,v,c,e,f and six additional cells t,w,h,r,D,F over m alone. The fixed face complex has vertices o,v,t, parallel edges c,e,f from o to v, w from o to t, h from t to o, and r from t to v. Triangle D has boundary w,r,f, and triangle F has boundary h,c,r. In each middle fibre use the opposite face order. Between b≤b′ additionally compare x_b≤y_b′ if y is a face of x. Every middle x_b is below the upper q exactly when b≤q. Set all lower p below all upper q. The lower-to-middle comparisons p≤x_b are given by the list

- o,v,t,w always;
- c exactly if b≰p;
- e,h exactly if p≤b;
- f,r,D,F exactly if p≤b and (p,b)≠(m,m).

These conditions are compatible with all face incidences and persist as b grows. Each middle cut between p and q retracts by moving all b up to q. In an active cut away from m, the two edges e,f are the two branches, and contracting c when present gives loops off the diagonal. At q=m the extra t,w are a contractible whisker. At (m,m), h closes the second loop along w, while e connects o to v. At p<m,q=m there are both f and h. The two triangles give f along w+r and r along h+c; after collapse of the tree edges c,w, this identifies the three representatives of the single variable branch. More explicitly, collapse c,w where present, then eliminate the private f edge on D and the private r edge on F, relative to the surviving branch h. The map to the labelled branch graph sending e to the constant branch, f,h,r to the variable branch and c,w to the base contraction gives objectwise homotopy equivalences of based complexes and commutes with the index inclusions. On triangles it extends the indicated homotopy canceling the same mapped arc forward and backward. When q=m but p≰m there is only the whisker in addition to the inactive cells. This proves the same crossing T[−3] by the earlier relative-bar argument, so the same ordinary realization with width N=3 applies.

The intermediate poset H has 21+5·21+6+21=153 points. In P,R,Q,P→R,R→Q,P→Q the interval counts are respectively 101,1,135,101,1,510,511,441, totaling 3,799. The outer base global dimensions are two and the middle has global dimension at most three by the fibre criterion: outside maximal m its cell fibre is a graph, and over m the fibre has height two. As for the 171-point version, the two-block triangles and the crossed-bimodule degree bound give gl.dim H≤7. A single shared bridge per intermediate level yields **614 points, 97,741 intervals, and global dimension at most ten**. For the finite-only version it suffices here that k be algebraically closed of prime characteristic p≥1,231; it also works over any field outside the above finite exceptional set of prime characteristics.

For the independent dimension frontier, use 72 bridge labels. The following rows list the label at indices 0,…,20 for each sheet in their displayed order, or the six local labels in order t,w,h,r,D,F. Equal integers denote the same fibre. The table is self-contained together with the order above.

    lower p  0,1,1,1,0,2,2,0,0,1,0,0,0,2,3,3,0,2,3,3,0
    o,v,q    4,5,6,5,7,8,9,7,4,10,11,12,13,14,15,16,17,18,19,20,4
    c        21,22,23,22,24,25,26,24,21,27,28,29,30,31,32,33,34,35,36,37,21
    e        38,39,40,39,41,42,43,41,38,44,45,46,47,48,49,50,51,52,53,54,38
    f        55,56,40,56,57,58,59,57,55,44,60,61,62,63,64,65,66,67,68,69,55
    local    70,70,70,70,71,71

Take the transitive closure of the original comparisons on the labels. The resulting order is antisymmetric with height five. Its vertex counts at down-chain lengths 0,…,5 are 1,6,16,24,21,4; it has 700 weak intervals, weighted sum 9,642 with weight (|π⁻¹s|+1)(|π⁻¹t|+1). Thus the general formula gives **756 points and 55,519 intervals**, with global dimension at most ten. The algebraically closed finite-only bound here is p≥1,515. Both point and interval models carry infinite families over every characteristic-zero field.
