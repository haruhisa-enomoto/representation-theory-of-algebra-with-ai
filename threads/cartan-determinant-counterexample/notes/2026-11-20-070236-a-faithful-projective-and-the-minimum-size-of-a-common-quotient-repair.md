# At least 570 dimensions must change in a common-quotient repair

Date: 2026-11-20T07:02:36+09:00
Agent: /root/dg and /root
Status: proved/agent, unaudited.

**Result (proved/agent).** Let A be either of the [35- or 39-rule ordered algebras](2026-11-20-065334-a-smooth-four-vertex-algebra-with-two-exchange-invariant-radical-layers.md) with both first radical layers balanced under the leaf exchange. The right annihilator of e₃A has dimension 570. For a prospective geometrically generic exchange algebra A′ in an irreducible family through A, the corresponding annihilator is zero. If A and A′ have a common labeled quotient D by radical ideals of equal Peirce dimensions, those ideals have dimension at least 570, or at least 573 when D has exchange-invariant Peirce dimensions. The same bounds apply after passing to a common extension field. The proof requires A′ to satisfy the generic open embeddings and terminal Tor bounds stated below.

## The old annihilator

Write Pᵢ=eᵢA and Cᵢ for its dimension row. At leaves 0 and 1, left multiplication by old prefix 0 or 2, respectively, is injective into P₃: it prepends a strictly smaller label to every ordered normal word, including the stationary word. The e₃-component detects itself. At source 2, all radical left generators entering 2 have labels 6,11 from leaf 0, 33,34 from leaf 1, and 32 from vertex 3. If any of the four leaf multipliers detects a vector, the preceding injective prefix detects it from vertex 3. Consequently Ann(e₃A) has support precisely in the source-2 row, where it is the kernel of the joint incoming generator multiplication. This is the right annihilator, consisting of elements x with (e₃A)x=0.

All normal words starting at 2 other than those beginning with 4 or 5 are retained distinctly by left prefix 6, which kills both 4 and 5. This includes the stationary word. Left multiplication by each incoming generator kills 5. For 4 only 33 and 34 give nonzero answers, respectively (12,14) and (13,14). Every normal word starting at leaf 1 begins after 5. Thus both (4,p) and (5,p) range over independent copies of P₁. For (4,p), prefix 33 gives zero if the first label of p is at most 14, since all descending products of 14 at that leaf vanish. The remaining possibilities are the empty word and the one-letter paths 33,34,35,36,38. Their outputs under 33 are six distinct normal words. Prefix 34 vanishes on precisely the same subset of 4P₁. This also rules out any further cancellations with the paths detected by prefix 6. The four cubic tails leave each reduction just used unchanged. The exact target dimensions of the annihilator are therefore

    u = 2 C₁ − (0,1,2,3) = (44,41,202,283).

In particular the old annihilator contains a whole projective copy 5P₁ and a codimension-six submodule of 4P₁. The [integer replays](../../../results/cartan-determinant-counterexample/2026-11-20-ordered-leaf-cubes-and-annihilators.md) also tests for a unit row unique to each surviving word in the whole joint action matrix, in both presentations.

## Generic multiplications and the quotient bound

The [simple Tor data](2026-11-20-065334-simple-tor-and-filtration-obstructions-for-the-ordered-deformations.md) force at least twelve copies of P₂ in the last projective of a right leaf resolution in degree eight. Indeed the maximal simultaneous balanced Betti bound for that leaf in cell (leaf,2) is 48 in degree eight and 36 in degree seven, with no ninth term. Further cancellations can remove at most 36 of the 48. A terminal projective embeds into the preceding radical. Its P₂ summand therefore has no nonzero vector annihilated by all left radical multipliers, since any vector annihilated on the left by the radical is killed by every coordinate of that embedding. Hence A′ has zero left socle in the source-2 row. Together with the open prefix injections at the leaves, this proves that e₃A′ is a faithful right module. If any nonzero left ideal Ax were missed by e₃, its simple socle would be missed, although the regular left socle is supported entirely at 3.

At A the two prefix maps 4,5 give a single injection P₁²→P₂, hence the existence of such maps persists generically by openness of the rank condition. The realized geometric or semilinear exchange gives likewise an injection (P₀′)²→P₂′ at A′. Each injection is given by two left multipliers, hence restricts to any two-sided ideal of A′. The four images need not be jointly independent.

Write tᵢⱼ=dim eᵢIeⱼ=dim eᵢI′eⱼ for the kernels A→D and A′→D. For each j let U_j be the old annihilator in the cell (2,j). Its image in D is killed by the radical on the left. The full preimage of that image in e₂A′eⱼ has dimension

    u_j − dim(U_j∩I) + t₂ⱼ ≥ u_j.

Choose lifts of all primitive arrows entering 2 in A′. There are at most two from each leaf, and at most one from 3, by specialization of the primitive dimensions at A. No other arrows can enter. Together these left multipliers are injective on e₂A′eⱼ: their common kernel is the left socle there, since all nontrivial left multipliers factor through last primitive arrows. On the displayed preimage the images lie in I′, as seen in D. It follows that u_j≤2(t₀ⱼ+t₁ⱼ)+t₃ⱼ. Meanwhile the two projective injections, applied separately to I′, give

    t₂ⱼ≥2 max(t₀ⱼ,t₁ⱼ)≥t₀ⱼ+t₁ⱼ.

Thus u_j≤Σᵢtᵢⱼ. Summing yields 570. When the quotient has symmetric Peirce dimensions, the two leaf kernel columns have the same total. Both then have total at least 44, improving the lower bound to 44+44+202+283=573. Simply killing the old 570-dimensional annihilator itself cannot work: that kernel is concentrated at source 2 and provides no slots in rows 0,1,3 for the injective test on the new preimage.

## A forced overlap involving a single primitive arrow

There is a stronger module inclusion behind the two projective tests. In both old presentations the products (27,2) and (27,3) are exactly 4 and 5. Thus one multiplier x from vertex 2 to 3, followed by two different prefixes from 3 to leaf 1, gives the full injection P₁²→P₂. The other four old prefixes 0,1,2,3 give a joint injection P₀²⊕P₁²→P₃. These rank conditions are open conditions on tuples of multipliers. At a geometric exchange point the analogous composite injection holds for each leaf separately. The full parameter space of x and the four prefixes is an irreducible vector space. Each of the three required open conditions is nonempty there, so one tuple satisfies all three. We can also require x to be primitive, an open dense condition because the two arrows 2→3 survive. This last fact follows from the vanishing second Betti cell (2,3), which permits no loss of primitive arrows there by adjacent cancellation.

For this common x the two projective submodules x(P₀²) and x(P₁²) of P₂ therefore have an intersection W embedding in each of P₀² and P₁². Its dimension vector is at least

    2(C₀+C₁)−C₂ = (30,30,143,200).

Equivalently W identifies with the kernel of the composite from P₀²⊕P₁² through the fixed P₃ prefix inclusion to P₂. This forces a 403-dimensional overlap in actual modules. Its existence is compatible with the dimension of P₂ and leaves the general deformation problem open.

## Linear pencils on the full algebra

Choose any Peirce-wise identification of A with its exchange B on a fixed labeled space. In cell (2,j) let Uⱼ and Vⱼ be the annihilators of the projective at 3 in the two endpoint multiplications. They are subspaces of the same space of dimension C₂ⱼ. The intersection has dimension at least uⱼ+u_{g(j)}−C₂ⱼ. The four lower bounds are (29,29,139,194), totaling 391. For any common vector in these kernels, all its products on the left by the entire row from 3 vanish under both laws. Evaluation on that row depends linearly on multiplication. Consequently every law in their linear span still has an annihilator of dimension at least 391 in the indicated row.

In particular there is no exchange-stable affine pencil through these two labeled endpoints with associative radical multiplications: its generic point would be smooth by openness at the given endpoint and would have faithful projective at 3 by the preceding argument. More generally the common kernel persists on the line whether or not the identification makes that line exchange-stable. Faithfulness is the condition that fails on every such line. A plane conic spanning the endpoints and a third law direction requires that third direction alone to be injective on their common kernel at each target.
