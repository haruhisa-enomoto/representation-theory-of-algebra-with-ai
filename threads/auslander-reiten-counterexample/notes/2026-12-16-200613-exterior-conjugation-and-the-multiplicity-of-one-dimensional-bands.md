# How many copies of a band are visible to the exterior differential

Date: 2026-12-16T20:06:13+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

This supplies the change of variables for the vanishing half of the theorem on [the cubic of a graph](2026-12-16-200513-bilinear-forms-on-a-graph-and-the-insertion-differential.md). It is a statement about conjugating one matrix with even exterior coefficients. A Jordan block of length greater than one does not count toward the multiplicity in the result.

## 1. Statement and use on an even cycle

Let k be algebraically closed of characteristic p>0. Write M for an invertible square matrix in Jordan form, with the off-diagonal ones above the diagonal. Let x,y be columns of disjoint exterior letters of the corresponding length, and β=xᵀ M y. As before put H(β)=1−exp(−β) with exterior divided powers.

Suppose for each eigenvalue λ the number m_λ of Jordan blocks of size **one** at λ is at most 2p−2. Then a composition of substitutions

    x ↦ Pᵀ x,            y ↦ P⁻¹ y,

with P an even matrix reducing to the identity at x=y=0, carries H(β) to β times an even unit with constant one.

To apply this, take the band summand on an alternating even cycle. At any chosen edge use scalar changes of bases to place all monodromy on it, in Jordan form. Indeed transport along all the other edges. Changing the chosen edge replaces the similarity class by itself or its inverse, up to transpose for a change of convention. This preserves the multiplicity condition. The complementary path has odd length, so the substitutions extend by alternating Pᵀ and P⁻¹ along it, preserving all other pairings and thus also their H. Conjugate the substitutions back by the chosen basis changes. Treat the edges one after another. Previously treated terms stay unit multiples of their pairings. Finally rescale each edge letter independently to remove its unit. Section 2 of [the graph calculation](2026-12-16-200513-bilinear-forms-on-a-graph-and-the-insertion-differential.md#2-paths-and-intervals) handles the string summands.

## 2. A linear calculation with weights

Within each block use indices 1,…,l in order, writing i(a) for the index within the block of a matrix position a. Assign weights

    wt(x_a)=−i(a),          wt(y_a)=i(a).

Call an expression balanced if each monomial has equally many x and y letters from each block separately. Its order r is its number of x letters when homogeneous in this number. Define

    L(r)=floor((r−p)/(p−1))            for r≥p.

**Linear step.** Every balanced expression h of order r≥p and weights ≥−L(r) is of the form

    h = xᵀ [Q,M] y + c β,                                                (1)

where c is balanced of order r−1 and weights ≥−L(r). The entries Q_{ab} have bidegree (r−1,r−1) in x,y. Their block counts compensate those of x_a y_b, and

    wt(Q_{ab}) + i(b) − i(a) ≥ −L(r)−1.                                   (2)

Moreover each contribution to xᵀ[Q,M]y has weight ≥−L(r). Weight bounds on sums mean the bounds on all nonzero monomials.

To prove this, first work modulo the bilinear commutator expressions, with coefficients in the exterior algebra. A matrix unit E_{ab} gives the relation

    (λ_b−λ_a)x_a y_b + x_a y_{b+1} − x_{a−1} y_b = 0,                       (3)

where a missing letter across a block boundary is zero. In different eigenvalues the first term can be eliminated in favor of terms with weight higher by one. This terminates, so any monomial involving more than one eigenvalue is zero in the quotient if it is balanced. Indeed choose x and y from two such blocks. The use of (3) preserves their respective block labels. No lower weights were used. For equal eigenvalues we can transfer one step from either index to the other at unchanged total weight. Each such relation with coefficients is realized with Q satisfying (2), since the off-diagonal terms have weight one greater than x_a y_b. All uses are homogeneous for the difference of x and y counts in each block.

For precision, at a common eigenvalue keep a fixed ordering of x slots followed by y slots. Define the distance of an x at index i from its last position to be l−i, and that of a y from its first position to be i−1. Relation (3) moves one unit of distance between any x and any y slot. Moving to a slot already at its capacity l−1 gives zero. Signs do not change when keeping the same slots. A repeated exterior letter also makes the term zero. With two x slots in one block, increase the index of the smaller until it coincides with the larger, transferring the distance to any y slot. This proves vanishing, and the analogous argument works with two y slots. Thus in a surviving balanced term there is just one pair per participating block.

The total distance d of a surviving term is at most the smallest l−1 among its participating blocks. Indeed transfer all distance to any chosen slot, routing a transfer between slots of the same type through an opposite slot. A failed transfer gives zero by the boundary case of (3). Equivalently one can first empty the opposite slots into the chosen slot and then use any of them for the intermediate transfers. Thus the weight satisfies

    wt = d − Σ_blocks (l−1) ≤ min_blocks(l−1) − Σ_blocks (l−1).             (4)

If all r blocks have length ≥2 this is at most −(r−1), strictly below −L(r). If there is a size-one block, every distance must be zero. If s of the blocks have size one, (4) gives r−s≤L(r). Since L(r)≤r−p, this requires s≥p.

It remains to use the term c β in (1). Fix the eigenvalue, the longer blocks with their letters at distance zero, and the required s≥p. Write T_i=x_i y_i on each of the m=m_λ size-one blocks, now using i to index these blocks. In order s on their square-zero commutative monomials every product of s distinct T_i is divisible by Σ_i T_i in the sense of ideal membership. Here is a direct proof. Put t=m−s≤p−2. Among the m indices retain all t outside the desired set and t+1 from within it. Fix the remaining s−t−1 factors in the multiplier. On the 2t+1 retained indices give every t-set with j outside entries a coefficient c_j determined by

    (t+1−j)c_j + j c_{j−1} = [j=0],              0≤j≤t.

All the leading coefficients are invertible. Multiplying by the sum of the letters gives exactly the desired (t+1)-set by counting its predecessors. The fixed factors kill all additions at the other indices.

Multiply these coefficients by the product from the longer blocks and divide by λ. Replacing λ Σ_i T_i by β introduces only terms already killed by (3). Different eigenvalues were handled first. A diagonal entry on a longer block adds positive distance in the presence of at least one size-one block, or repeats a block. A superdiagonal entry also has positive distance or repeats a block. Those terms have weights at least that of the original expression. This constructs c and all the corrections Q with the bounds of (1)–(2).

## 3. Removing all higher terms

First divide H(β) by the unit

    Σ_{1≤j<p} (−1)^{j−1} β^{j−1}/j!.

The result is β plus balanced terms of orders r≥p and weights ≥0, since β has weights zero and one. Allow multiplication by units throughout. A substitution takes a unit with constant one to another such unit, so at the end all these factors may be collected into a single unit.

Inductively suppose the first remaining order r≥p has term h and all remaining terms in order q have weights ≥−L(q), with balance. Apply (1) to h. Take P=I−Q and multiply the result of the substitution by 1−c. The β term changes before this multiplication by

    xᵀ(P M P⁻¹−M)y = −xᵀ[Q,M] (I−Q)⁻¹ y.

Thus the term of order r vanishes. This identity also controls all higher orders. In any slot the use of an additional Q increases order by r−1 and decreases weight by at most L(r)+1, by (2). It preserves the differences of the block counts. The same bounds apply to multiplication by c. A contribution from the first commutator starts with weight ≥−L(r) by construction. A term from −cβ satisfies that bound too. Finally for q≥p,

    L(q+r−1) ≥ L(q) + L(r) + 1,

by the floor formula. Thus all new errors satisfy the induction bounds. The inverse matrix is a finite geometric series in positive exterior degrees. Finitely many steps suffice since the number of letters is finite. This proves §1.

The use of weights matters in this argument. The whole space of balanced polynomials modulo commutators and β can have terms involving long blocks. The corrections generated by the exterior exponential and the successive conjugations cannot reach the problematic negative weights.
