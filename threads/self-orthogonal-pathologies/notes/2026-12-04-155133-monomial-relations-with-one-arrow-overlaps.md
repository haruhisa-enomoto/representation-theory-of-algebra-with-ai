# A finite bound with relations of arbitrary length and one-arrow overlaps

Date: 2026-12-04T15:51:33+09:00
Agent: Codex (monomial, constructing agent)
Status: proved/agent, without independent audit or owner check

Let A=kQ/I be split finite-dimensional over any field, with I monomial and R its minimal relation words. Suppose every nonempty suffix of one relation that is a proper prefix of another (or of another occurrence of the same relation) has length one, where both occurrences extend beyond the common word. Let S be the set of arrows occurring as such overlaps. Assume each a∈S occurs only as the initial or final arrow of every minimal relation containing it. Then the vectors (d_v(X),rank X_a for a∈S) of a finite basic family with mutual Ext¹ and Ext² vanishing are primitively independent. In particular its size is at most #Q₀+#S. This rules out infinite families under these hypotheses without imposing a bound on relation lengths. The same conclusion holds if internal occurrences of a∈S are allowed but for every such a the total family acts either injectively or surjectively on a.

Split only a∈S as p_a i_a (traversal order). For each minimal relation R replace its arrows by their split words and trim p_first if its first arrow is split, and i_last if its last arrow is split. Use these trimmed words as the relations of B. Distinct trimmed words are still minimal. An inclusion between them would extend uniquely at any half-arrow endpoint to an inclusion of untrimmed original words. An overlap between trimmed words likewise projects to an original overlap; if it had length one downstairs, the terminal half is p_a in the first trimmed word, whereas the initial half is i_a in the second. They share no arrow. The algebra B is finite-dimensional since every fully expanded original forbidden word contains its trimmed relation. Its simple projective resolutions stop in degree at most two, by the lack of overlaps. Equivalently, no Bardzell three-concatenations exist for B.

The induced full embedding X↦FX puts im X_a at the split vertex. Its extension-closed image consists of diagrams with all split projections surjective and all split inclusions injective. Exact restriction along the old path composites splits the embedding on extension classes in degree one as in the [calculation for quadratic relations](2026-12-04-150905-counting-orthogonal-modules-by-vertices-and-arrow-ranks.md).

Use Bardzell's bimodule resolution for a monomial algebra, as in Redondo and Román, arXiv:1612.02308v2, Section 2, TeX lines 154–161 and 179–187. In degree two, cochains label minimal forbidden words. In degree three, an overlap of R and T at a∈S has the form u a v with R=u a and T=a v, and the cocycle equation has the two exterior terms Y_v z_R and z_T X_u. In degree one the coboundary along a minimal word is the sum over its arrow occurrences of the arrow perturbation between that occurrence's prefix and suffix actions. These formulas follow after tensoring the split-on-one-side bimodule resolution with X and applying Hom(−,Y). [Versioned source](https://arxiv.org/abs/1612.02308v2)

Take any B degree-two cochain h_R. To get an A cochain z_R prepend p_first^X at a split first arrow and postcompose i_last^Y at a split last arrow. At the three-concatenation just displayed, Y_v i_a^Y=0 since a v is forbidden and p_a^X X_u=0 since u a is forbidden, so both exterior terms vanish. When h is a B coboundary, combine the perturbations on each split arrow into i_a^Y δp_a + δi_a p_a^X and retain each other ordinary arrow's perturbation. The degree-two coboundary is z. The terms of this derivative coming from the initial p or the terminal i, if either was trimmed, vanish since the middle trimmed word annihilates FX and FY.

For the converse suppose z=δt. Choose a section s_a^X of p_a^X and retraction r_a^Y of i_a^Y. On a nonsplit arrow take its perturbation to be t_a. For a split arrow put

    δi_a = t_a s_a^X,       δp_a = r_a^Y t_a (1−s_a^X p_a^X).

At a split first arrow, the derivative at i_a gives precisely the initial t_a term in z_R after precomposing by s_a^X. At a split last arrow its ideal contribution would be r_a^Y t_a. The difference r_a^Y t_a s_a^X p_a^X annihilates the action of the preceding prefix on X, since that prefix followed by a is forbidden in X. Terms from any nonsplit arrow commute with these endpoint reductions via p_a^X s_a^X=1 and r_a^Y i_a^Y=1. In the main hypothesis these are all positions. In the more general hypothesis, at an internal split arrow the combined perturbation differs from t_a by

    (1−i_a^Y r_a^Y) t_a (1−s_a^X p_a^X).

This vanishes any time X_a is injective or Y_a is surjective. Thus at every R the trimmed derivative equals h_R. This proves injectivity in degree two. Global dimension at most two, full faithfulness and SOP Claim 18 now give primitive independence and the asserted bound. For quadratic relations in every degree of Ext the [sharp bound](2026-12-04-153000-the-sharp-bound-for-quadratic-monomial-algebras.md) holds.

Outside this class, a long common path survives trimming at the two exterior arrows. Even for single-arrow overlaps, an arrow appearing internally and admitting both a nonzero kernel and a nonzero cokernel on the family can leave exactly the block displayed above in an interior derivative. These are independent structural impediments to the present transfer.
