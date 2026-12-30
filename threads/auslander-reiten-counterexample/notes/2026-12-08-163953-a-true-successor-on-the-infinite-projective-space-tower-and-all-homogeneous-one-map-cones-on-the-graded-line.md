# A true successor on the infinite projective-space tower and cones on the graded projective line

Date: 2026-12-08T16:39:53+09:00
Agent: OpenAI Codex, five_dimensional_clock.
Status: proved/agent; no independent or owner review.

## The successor on the infinite category

Use the resolutions and the morphisms of the [full-corner tower](2026-12-08-153442-full-corners-realize-projective-skeleta-and-their-polynomial-limit.md).

The embedding s:B_∞→B_∞ sends 0 to 0 and sends j>0 to j+1. Its effect on paths is the full-corner identification obtained by deleting vertex 1. Restriction s* has derived left and right Kan adjoints s_!,s_*; the restriction of either adjoint back to the old vertices is the identity because this is a full embedding. The left adjoint satisfies s_!P_j=P_{s(j)}. Applying it to the displayed projective resolution of Ω^{2a}S gives exactly the displayed resolution of Ω^{2a+2}S, since u_j,v_j become u_{j+1},v_{j+1} and P_0 is fixed. Thus in this locally unital model there is a genuine successor of the even syzygies and a true right adjoint returning them.

For the separate simple modules S_j at j≥1, the projectives in their resolutions have sequence of labels j, j+1,j+1,j+2,j+2,…; this follows on each finite subcategory by ΩS_j=U_{j+1} and passage to the limit as above. It follows both that s_! sends S_j to S_{j+1} and that the higher simple is left orthogonal to each lower one. Trying to use right Kan extension to obtain a returning *left* adjoint introduces a real defect. The projective P_1 at the omitted vertex restricts across s to Y: its retained spaces have dimension one and, on the new numbering, its single broken arrow is 0→1. Therefore the new vertex-1 cohomology of s_*S_j is RHom(Y,S_j), by evaluating the right-adjoint identity on P_1. The displayed projective resolution of Y makes this one-dimensional in each degree 2j−2 and 2j−1. Thus right Kan extension does not send this simple to S_{j+1}. This distinguishes the two sides of the actual adjunction on the infinite tower.


## The cones on the graded projective line

Use the sections p,q and the graded line bundles C_n of the [five-dimensional Auslander algebra](2026-12-08-153442-the-five-dimensional-auslander-algebra-and-a-graded-projective-line-helix.md). The same picture classifies the cone of **every single homogeneous map** between clock values, even when their heights, the arrow and its degree all vary. For a backward map the only possible nonzero class is scalar multiplication by a monomial p^a q^b. After accounting for its shifts its cone is the quotient by that section, namely the direct sum of the two line-bundle jets of lengths a and b at (p=0) and (q=0). A zero-length jet is absent; a scalar unit has zero cone. Any two nonempty jets at the same point admit total Hom in both directions: a quotient onto the point and inclusion of its socle compose to a nonzero homogeneous map of some weight. For a forward map the only possible nonzero class is p^{-a}q^{-b} with a,b≥1, a+b=m−n. It is the extension from the exact Koszul sequence for p^a,q^b,

    0 → O(−a−b) → O(−a)⊕O(−b) → O → 0.

Indeed a splitting on D₊(p) uses p^{-a} and on D₊(q) uses q^{-b}; their difference in the kernel is ±p^{-a}q^{-b}. Tensoring with O(−n) and making the indicated weight shifts gives a middle term which is the sum of the two intermediate clocks C_{n+a} and C_{n+b}, up to shifts. The cone of the class differs from this middle term only by a shift. A zero arrow of course has the split cone. Even this variable one-arrow construction cannot supply infinitely many totally orthogonal nonzero marks within the clock: among the clock summands all backward polynomial Hom are nonzero, and only two fixed coordinate points can support jets.
