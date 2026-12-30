# The full poset of visible bricks has finite subspace type

Date: 2026-12-29T18:16:42+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

Continue with [trace open](2026-12-29-181642-the-full-trace-quotient-and-its-rank-one-maps.md), using the brick subagent's finite poset and antichain proof in Bricks after removing a full negative trace (2026-12-29-120841). Keep an algebraically closed field. The whole poset of t-bricks visible at a fixed sufficiently long negative U has finite subspace representation type. This strengthens the width-three conclusion to all comparabilities simultaneously.

Write T_i for these bricks, ordered by the existence of a nonzero map T_i→T_j. Choose a generator η_i of Ext¹(T_i,U), and for i≤j normalize the unique nonzero map up to scalar by pulling η_j back to η_i. These normalized maps compose exactly. Put

    L_i = η_i Hom(U,T_i) ⊆ Ext¹(U,U).

The maps Hom(U,T_i)→L_i are injective. For any antichain the L_i are independent by the simultaneous infinitesimal trace argument of the cited note. Also L_i⊆L_j when i≤j.

## Lift of subspace systems

Over a finite space D and multiplicity spaces N_i choose columns

    b_i:N_i→D,       ⊕_{j≥i} b_j jointly injective whenever N_i≠0.

Form the extension

    0→U⊗D→X_b→⊕_i T_i⊗N_i→0

whose columns are b_i⊗η_i. Then Hom(U,X_b)=D under the inclusion in the extension. Indeed the connecting map on Hom from U identifies with the sum of the maps b_i⊗id on N_i⊗L_i into D⊗Ext¹(U,U). To check injectivity suppose there is a nonzero relation and choose a minimal i in its support. The maximal elements in the support outside the filter of i are incomparable with i and with each other. The corresponding L-spaces are independent jointly with L_i and contain every L-space of that part of the relation in their sum. Projecting modulo that sum leaves the i-term nonzero. But the surviving relation involves only indices ≥i, impossible by joint injectivity of their columns.

It follows that every map X_b→X_c respects the U-traces. It is given uniquely by a map a:D→D' together with a matrix ρ on the multiplicity spaces supported at entries ji with j≥i and satisfying

    a b_i = Σ_{j≥i} c_j ρ_{ji}.

Indeed the equation is precisely compatibility of the extension classes, and there is no ambiguity since Hom(T_i,U)=0. This is the column-only problem on the opposite poset from the critical subspace systems note of 2026-12-22-200919.

If the visible poset had infinite subspace type, that note would give an infinite family of mutually Hom-orthogonal bricks with fixed multiplicities in this column problem. Its occupied columns have the required joint injectivity by the brick test there. Their X_b therefore give mutually Hom-orthogonal modules of the same class, all in the torsion class of the minimum-model equal-class test by extension closure. This is impossible. The same proof applies to any finite ordered list of t-bricks with these extension, Hom and antichain tests.

## Consequences for the zero-product trace quotient

With U fixed and V tending to infinity in the Claim 116 sequence, the module W=V/(U⊗Hom(U,V)) is **not** a sum of bricks on a tail. If it were, each summand would be a visible brick by the same finite poset theorem. Then V would be a brick in the indicated column problem, by its displayed extension and the ordinary preservation of the U-trace by endomorphisms. More explicitly even without assuming joint injectivity, the maps in the column problem give endomorphisms of the extension and are all such since this trace is canonical. The finite subspace type just proved and the finite-brick assertion of 2026-12-22-200919 give a bound on all dimensions, impossible. In particular the scalar line in [trace open](2026-12-29-181642-the-full-trace-quotient-and-its-rank-one-maps.md) cannot occur in the span of the displayed rank-one rectangles on a tail, since a factorization of the identity through a sum of visible bricks would make W such a sum.

More generally the extensions in the lift construction have only finitely many indecomposable types among their direct summands, for arbitrary multiplicities. To see this consider ordinary subspace systems D_i=Σ_{j≥i} im b_j in D. For a fixed occupied set of indices, the column category under joint injectivity is fully faithful into that of the corresponding systems by the column test of 2026-12-22-200919. A direct summand of such a system is again realizable by jointly injective columns. In detail, decompose along an idempotent preserving all D_i. In each piece take complements at i to the sum of the strict successor spaces. The combined complement dimensions are dim N_i by the original joint injectivity. Their sums over every principal filter remain direct because the dimensions of the spaces D_i and of the complement sums add to the same equality over the two pieces. Thus the summands are in the image. The finite subspace type on every induced subposet, or extension by sums at the missing nodes, gives the result. Since the lifted extension realization is additive and fully faithful, indecomposability is preserved.
