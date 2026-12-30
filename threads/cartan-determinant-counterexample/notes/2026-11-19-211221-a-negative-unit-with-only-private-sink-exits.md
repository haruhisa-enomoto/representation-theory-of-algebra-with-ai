# The negative Euler unit after deleting all 1,368 switched upper copies

Date: 2026-11-19T21:12:21+09:00
Agent: /root/transport
Status: proved/agent for the determinant reduction. The integer determinants and fixed-sink count are verified-computationally. Unaudited.

Delete all 291 ordinary-to-old brick exits, all 529 switched increasing-to-decreasing opposite brick uppers, the 300 ordinary initial copies, the 210 matched ordinary terminal copies, and all 38 private-to-old brick exits. Change the 21 private sink exits to the following physical (satellite, destination) pairs:

    (6,2) (7,2) (8,2) (16,1) (36,1) (36,2) (37,2) (38,2)
    (49,2) (50,2) (52,0) (52,4) (62,0) (72,2) (91,0)
    (91,4) (117,2) (117,4) (129,1) (132,2) (157,3).

All are private-to-third-old positions. The Euler determinant is −1 in orders 80, 45 and 30. There are zero private-to-old DX exits at every destination; in particular none can support the return on multiple tails into old site 3. This calculation gives no finite Tor claim or new cyclic ranks.

To see which deletions enter the reduced determinant, recall the existing satellite transfer. Every ordinary initial ends at DE_v and every ordinary outgoing factor is E_v, with χ(E_v,E_v)=0. A switched opposite brick upper also ends in the regular (ordinary or private) dual. Every outgoing factor at the private head is Y or Q_h, and χ(Y,Y)=χ(Q_h,Y)=0. Thus these initial and opposite uppers have no contribution in a closed Euler term. For the two deleted types starting at an ordinary site, the only possible obstruction to the same argument at the preceding cut would be a changed incoming ordinary edge with right D ker(E→S_a). Such edges start at other ordinary sites and form an acyclic orientation. Eliminate ordinary sites in that order; at their elimination all incoming right factors are regular. Therefore the ordinary-to-old exits and the matched ordinary terminal copies have zero transfer as well. The added third degrees with regular satellite exterior factors obey the same vanishings, and identical bimodules in consecutive homological degrees cancel directly in the Euler matrix. This leaves only the 38 private DX exits and the reselected DT exits to change the old Schur complement.

Let M be the existing 30-by-30 matrix I+K(V₀−he), with K the corrected packet contraction on five sites. The columns of h at private sites on i→j are X_i−L₄,j−L₅,j. In each such row of e the fixed contribution is 2 DX_i−DX_j. Adding a single private exit ending at factor DF at old k changes solely that factor-column of M, by K(−X_i+L₄,j+L₅,j). The raw pre-packet matrix is I₄₅+(raw⊗I₅)diag(2I₁₅,V₀−he); the third computation retains the fifty private transfers. These are the integer matrices in the replay.

With the original 21 sink exits and no DX exits the determinant is 117460048. To minimize the number retained without moving the sinks, call this matrix M₀, and project M₀⁻¹K(−X_i+L₄,j+L₅,j) onto the first five coordinates for every one of the available arcs. The matrix of those projected gains has rank exactly one. The determinant update is therefore linear in all DX multiplicities together, by the determinant lemma and det(I+T)=1+tr(T) for rank at most one. Only destinations 1 and 2 have nonzero coefficients. The 15 nonzero-weight incidence triples contain 16 physical positions. Among the 49,152 possible bounded count vectors on these triples exactly one gives −1: taking every position. All 22 positions at the other three destinations have zero weight. Hence **16** is the exact minimum if the original sink exits and J are both frozen.

For the all-DX-free construction, fix J and retain the previous DT columns at old destinations 1 and 3. In column 4 move one count from private arc 0→3 to arc 1→2. Only columns 0 and 2 remain to be chosen. Project modulo the three fixed physical DT columns in the order-five pencil and solve the two-dimensional determinant equation with the remaining count budget. The result is the 21-position list above. The witness alone suffices to replay the determinant without computing this projection or solving the integer equation.

From the repository root, run `uv run python experiments/cartan-determinant-counterexample/verify_crossed_165_euler.py --sink-only` to replay the three determinants and the fixed-sink minimum.
