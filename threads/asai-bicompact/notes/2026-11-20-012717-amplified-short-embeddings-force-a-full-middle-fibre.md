# Amplified short embeddings force a full middle fibre

Date: 2026-11-20T01:27:17+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent and owner checks are pending.

Consider finite compatible rational generators M,N on the infinite-order rational elliptic graph passing the two-length bricks on infinitely many good fibres of unbounded order. If N is sink-cogenerated and its middle contains no full four-dimensional fibre over any geometric sink line, there is a nonzero finite rational common orthogonal. More precisely, in a failure with sink-cogenerated N, some geometric indecomposable outgoing summand whose lower short ratio exceeds three must have a full middle fibre. This holds without retaining any incidence, hyperplane or coinduced test.

There is also an unconditional exclusion of the two polynomial outgoing modules built from five copies of the two-normal module J_X, including the (401,550,150) endpoint test. Keeping either one as a submodule of N forces a finite *short* common orthogonal for any such compatible pair. This applies to both the original incidence construction and the replacement by individual point modules, even after arbitrary additions on both sides.

### Embeddings after taking direct sums

Work over the algebraic closure of ℚ. Let H denote the old short block with three-dimensional sink B, and let P be its six-dimensional space of chosen separate source slots. For a subspace L of old maps H→N put d=dim L. Let c be the dimension spanned by its evaluations on P in the space of four first-arrow tuples modulo the tuples of actual sources of N. The map L⊗P to this quotient is linear. In the sink-cogenerated case one can equivalently use the four corner images of the admissible slots modulo the actual source. For nonzero L write

    κ(L) = min over 0≠U⊂B of dim L(U) / dim U,

where L(U) is the span of all f(U) at the sink for f∈L.

The supremum of k/a for which one can embed H to multiplicity k into N_old to multiplicity a by a rectangular array of maps from L is exactly κ(L). Necessity follows by restriction to U in every copy. For sufficiency choose a rational k/a strictly below κ(L) and replace both integers by a sufficiently large common multiple. Choose the a-by-k array in L independently. For a fixed nonzero possible kernel vector (b₁,…,b_k) and U its span of dimension t, annihilating it costs a·dim L(U) independent conditions. Indeed in each output row the image of the evaluation on this vector is exactly L(U). The projective vectors of rank t have dimension t(k+3−t)−1. For each t the strict slack after amplification exceeds t(3−t). The incidence therefore misses a general array. Injectivity on the sink gives injectivity on the middle because H is sink-cogenerated. This proves the supremum assertion, including zero by the necessary bound.

Over such an embedded old power there are 6k independent candidate source slots. Their evaluations modulo the source of N to multiplicity a have dimension at most ac. Thus at least 6k−ac independent sources can be included in the submodule. For targets with a source kernel one may choose a linear lift of the extending tuples: their images on the embedded old part detect these sources. If κ(L)>0, the upper short ratio u of any compatible M consequently satisfies

    u ≥ 6 − c/κ(L).

This follows by taking allowable k/a arbitrarily near the supremum, using that Hom(M,−) vanishes on submodules of sums of N. The [strict short ratio bound](2026-11-19-222828-all-mixed-cyclic-elliptic-points-are-torsion-free.md) implies κ(L)<c/2 in any failure whenever κ(L)>0. If κ(L)>c, some embedded short attachment even exceeds ratio five. Restrict to exactly five and use the outgoing vanishing attainable at ratio five after amplification, by the [six-arrow short criterion](2026-11-19-163018-exact-source-ratios-for-finite-witnesses-on-the-short-block.md). This gives a finite short common orthogonal for every compatible enlargement passing the residues. All geometric finite witnesses descend by restriction of scalars.

### What happens without full fibres

Suppose a failure has sink-cogenerated outgoing module. Its lower outgoing short ratio v is greater than u>3. For a direct sum of finitely many outgoing tests, v is the maximum of their thresholds: at a common amplification the corresponding nonempty Hom-vanishing opens in the short attachment space intersect. Equivalently use the [short adjoint formula](2026-11-19-165859-joint-injectivity-of-the-y-corners-forces-a-short-witness.md#estimating-submodules-of-the-induced-outgoing-test) and the dimension ratios of submodules in a direct sum. Choose a summand with v>3 and a subspace L of its old maps with d>3c, as given by that formula. In fact the argument applies to any outgoing summand with such an L. No full elliptic point can map to this summand: a nonzero map from that point is injective by essentiality of its sink and target cogeneration. Compatibility would make the corresponding last arrow of M surjective at the point, hence at a general point by openness, which gives [ordinary-fibre finite detection](2026-11-19-195437-ordinary-fibre-testers-force-finite-detection-on-the-two-length-residue-route.md).

Assume the summand has no full middle fibre. No nonzero old map in L has sink rank zero or one. Rank one would project H onto the full middle over a line, since the two Y arrows of the short I₃ pencil project onto two independent slots for every sink functional. For each nonzero b∈B, let L_b be the maps killing b. We show dim L_b≤2c. If nonzero, its nonzero members all have rank two with the same kernel line. The projected old middle over B/kb has dimension at least seven by the [bound of two middle dimensions on any kernel line](2026-11-19-181647-fibre-lines-exclude-a-last-cut-preinjective.md). Dimension eight or a rank-one normal would give a full fibre. Its normal therefore identifies the quotient sink with a plane D⊂W of last arrows.

At least three Y slots project from I₃ over D. The single normal on this two-sink middle therefore has column rank at most one in Y coordinates: the number of Y slots is four minus that column rank. There is a fixed nonzero first direction killed by every matrix in D, so D is a Y ruling plane. It contains an X-invertible matrix because the two determinant quadrics have no common line. The admissible X slots consequently have dimension two; both come from P₂, which has no nonzero input supported on kb. The admissible Y slots have dimension exactly three and all come from the original four. Pick w on the projective line P(D) singular also in X coordinates, which exists by restriction of the quadratic determinant. Above its sink line the middle is w-perpendicular. The X and Y matrices of w each have rank one, so the two pure slots of the full elliptic point there belong to the projected slot space. Lift each of these two slots to P. Requiring a member of L_b to take both lifts to actual sources costs at most 2c conditions on L_b. Any surviving nonzero map would embed the full elliptic point, since it is injective on B/kb and determines the indicated last and first tuples. This proves the desired bound.

It follows that dim L(kb)≥d−2c>c. For a plane U⊂B, restriction to U is injective on L since a map killing U has rank at most one. Thus dim L(U)≥d/2. Finally set r=dim L(B). The d-dimensional space in Hom(B,kʳ) contains no rank-one matrix. Over an algebraically closed field the rank-at-most-one locus has codimension 2(r−1): its projectivization is the Segre variety of dimensions two and r−1. The projective dimension inequality gives d≤2(r−1). These three inequalities give respectively

    dim L(kb) > c/2,       dim L(U)/2 ≥ d/4 > c/2,       r/3 > c/2.

Hence κ(L)>c/2, contradicting the amplified embedding bound and u<4. This proves the full-fibre necessity. It singles out the summands that realize the short ratio: a separate source-zero sink injective does not suffice.

### The polynomial outgoing summands

The [two-normal short embedding](2026-11-20-010953-finite-detection-for-all-enlargements-retaining-the-incidence-test.md#the-short-cut-in-a-ten-dimensional-middle) gives an ordinary embedding H→J_X. In the unrestricted source module J_X⁺ all six chosen short slots above this embedding are available. On five copies tensored with degree-n polynomials, let h_n be the dimension of the coefficient space. The old vertices contain 5h_n independent short copies, and four polynomial source rows impose at most 4h_(n+1) scalar equations on their 30h_n slots. Thus the module contains a short attachment at ratio at least

    6 − 4h_(n+1)/(5h_n).

For the original [pencil of rows](2026-11-19-230816-a-rational-high-endpoint-passing-the-elliptic-residues.md#four-equations-on-five-copies) this gives 126 sources on 25 copies, since h₄=5 and h₅=6. For the [variable-row module](2026-11-20-004157-removing-the-five-source-three-sink-obstruction.md#four-variable-source-rows) the chosen ratio h_(n+1)/h_n<25/24 gives more than 31/6 sources per copy. Both exceed five, yielding the unconditional enlargement obstruction above. This argument concerns the short submodule in the actual finite polynomial module and imposes no hypotheses on other outgoing summands.
