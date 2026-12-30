# The two-length residues force a torsion-free middle simple

Date: 2026-11-20T01:29:43+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent and owner checks are pending.

Let M,N be finite compatible rational modules on the infinite-order rational elliptic graph passing general two-length residue bricks on infinitely many good geometric fibres of unbounded translation order. If N has zero middle socle, there is a nonzero finite rational common orthogonal. Consequently any failure on these residues places the middle simple in the torsion-free class. Its incoming generator is source-generated, and its outgoing generator has a nonzero middle socle. This statement assumes no particular summands of either generator.

### The endpoint bound on full fibres

Work geometrically and suppose there is no finite common orthogonal. The source simple is a quotient of the residue modules, so it has no map to N (and likewise after lifting). Vanishing of the middle socle therefore makes N sink-cogenerated. Write its middle as a subspace J⊂W*⊗B_N and its sources as actual tuples in C*⊗B_N for the four corners C. Put K={t:W*⊗t⊂J}. For every subspace R₀⊂K of dimension r₀, the number of actual sources with all corner values in R₀ is at most 5r₀/4. Indeed these sources, full middle W*⊗R₀ and sink R₀ form a coinduced endpoint module inside N. The [coinduced quotient theorem](2026-11-19-183915-three-last-arrows-and-coinduced-quotients-of-the-elliptic-bricks.md#a-quotient-with-the-full-coinduced-middle) gives a quotient of the endpoint restriction of M of dimensions (x,y) with 4y>11x, using the zero middle socle. If r₀>0 and the coinduced submodule has s≥5r₀/4 sources, its endpoint Euler pairing xs+(y−4x)r₀ is positive, also for x=0. This gives a forbidden map to the submodule by adjunction. The asserted weak bound suffices.

Write u,v for the incoming and outgoing short ratios. The [strict short bounds](2026-11-19-222828-all-mixed-cyclic-elliptic-points-are-torsion-free.md) and the [short criterion](2026-11-19-163018-exact-source-ratios-for-finite-witnesses-on-the-short-block.md) give 3<u<4 and v>u. Choose a space L of old maps from the short H to N realizing v=d/c, with d=dim L and c the rank of its six slot evaluations modulo actual sources. This is the [short adjoint formula](2026-11-19-165859-joint-injectivity-of-the-y-corners-forces-a-short-witness.md#estimating-submodules-of-the-induced-outgoing-test); the maximum is attained among finitely many dimension ratios. The residue outgoing vanishing at ratio five gives v≤5, hence c>0. Write B for the three-dimensional short sink. By the [amplified embedding bound](2026-11-20-012717-amplified-short-embeddings-force-a-full-middle-fibre.md#embeddings-after-taking-direct-sums) there must exist a nonzero U⊂B with

    dim L(U) / dim U ≤ c/(6−u).

We rule out the three possible dimensions of U.

### Scalar projections and projections onto two sinks

For a subspace D⊂B let L_D consist of maps vanishing on D at the sink. Maps are determined by their sink components. For a plane D they factor through a scalar quotient of B, whose short middle projects onto the whole four-space. Thus their sink values lie in K and form a space of dimension dim L_D. On this scalar quotient the six short slots project to a row space of dimension at least three: the two Y slots are independent since every direction of I₃ is onto, and the jointly spanning X slots give a nonzero independent pure X row. Evaluating over L_D gives the tensor product of this fixed row space with its sink value space. At most 5 dim L_D/4 of these source dimensions can be actual, by the endpoint bound. Hence

    dim L_D ≤ 4c/7                         (dim D=2).

For a line D, project H to B/D. Its middle has dimension at least seven by the [fibre-line bound](2026-11-19-181647-fibre-lines-exclude-a-last-cut-preinjective.md). If its dimension is seven, the normal is injective because every scalar projection of H fills the scalar middle. Its normal image is a Y ruling plane: I₃ loses at most one slot on a line, so the projected hyperplane has at least three Y slots. As in the [full-point argument](2026-11-20-012717-amplified-short-embeddings-force-a-full-middle-fibre.md#what-happens-without-full-fibres), all admissible slots come from the original six. In particular two chosen lifts give the two slots of an elliptic point on a fixed line in B/D. Requiring their evaluations to be actual costs at most 2c conditions on L_D. A remaining map nonzero on that fixed line would embed the full point in N, which is impossible by [ordinary-fibre finite detection](2026-11-19-195437-ordinary-fibre-testers-force-finite-detection-on-the-two-length-residue-route.md). The surviving space lies in the subspace of L killing the inverse image of that line, a plane in B, of dimension at most 4c/7. Thus dim L_D≤18c/7.

If the projected middle is full of dimension eight, the projected Y slots span the entire four-slot Y space on B/D. In fact the two first directions on the original four Y slots fill eight of the nine short middle dimensions. With at most three projected slots their first span would have dimension at most six, and the extra old dimension could give at most seven. The maps in L_D now take their sinks into K. Let ρ be their joint sink image dimension. Their Y slot evaluations span 2ρ dimensions by the full four-slot statement. Evaluation on the two original X inputs together detects any such map because their X corners span B. The dimension of the X slot evaluation span is hence at least dim L_D/2. The pure-colour spans are disjoint before quotient by actual sources, of which there are at most 5ρ/4 over this full image. Since dim L_D≤2ρ, this gives

    c ≥ (dim L_D)/2 + 3ρ/4 ≥ 7 dim L_D/8.

In both cases dim L_D≤18c/7 for a line. It follows that dim L(D)≥(v−18/7)c on a line. This is strictly greater than c/(6−u), since u−18/7−1/(6−u) is increasing on [3,4] and positive already at three. On a plane U, evaluation into Hom(U,L(U)) has kernel L_U, so dim L(U)/2≥(d−4c/7)/4>c/2. This too exceeds c/(6−u).

### The whole short sink

Set R=L(B), r=dim R, r₀=dim(R∩K), and let L₀ be the maps whose sink image lies in K, of dimension d₀. The middle modulo W*⊗K has no full fibre: any full fibre in the quotient lifts because the middle already contains the entire kernel W*⊗K. Every nonzero old map from H to this quotient on the last cut has sink rank at least two since every scalar projection of H fills its middle. The induced space of sink matrices has dimension d−d₀ and takes values in dimension r−r₀. The projective rank-one locus bound used in the amplified embedding note therefore gives

    d−d₀ ≤ 2(r−r₀).

This weaker inequality also covers zero image. For the part in K let ρ≤r₀ be the joint sink image dimension of L₀. The evaluations of the two X slots span at least d₀/2 dimensions since together they detect every map. The Y slot evaluations span at least ρ: one Y arrow on the I₃ inputs is onto the short sink, so projection to this one coordinate already spans the joint sink image. Subtracting the full-fibre bound on actual sources gives c≥d₀/2−ρ/4. Also d₀≤3r₀. Consequently

    d₀−2r₀ ≤ min(r₀, 2c−3r₀/2) ≤ 4c/5,
    r/3 ≥ (v−4/5)c/6.

The last number is strictly greater than c/(6−u). Indeed v>u and (u−4/5)(6−u)>6 on [3,4], by concavity and its two endpoint values. Thus the full sink fails the necessary inequality as well. This proves finite detection, and a finite geometric witness descends by restriction of scalars.

In a failure the middle simple must therefore have a nonzero map into N, and lies in the torsion-free class. The sink simple is torsion-free as well by the residue submodule test. Any nonzero quotient of a torsion module by the submodule generated by its sources would have a middle-simple or sink-simple quotient. Hence M is generated at its source. The existing [source-generated bounds](2026-11-19-211306-six-short-blocks-force-the-mixed-cyclic-points-to-be-torsion-free.md) apply. In this remaining case a last-cut morphism can have zero sink map and a nonzero middle map. The evaluation estimate above uses determination at the sink, and the coinduced bound used the zero middle socle hypothesis.

### A test on the remaining source-generated generator

There is a dual dimension test on just the nine-dimensional short middle. For a failure choose a source quotient Q of M and set x=dim Q_source and A=Hom(Q,P), where P is the full short module. Take a maximizing quotient in the [incoming short formula](2026-11-19-191728-source-extensions-detected-by-a-gap-between-short-block-ratios.md#source-maps-for-the-full-short-block), so dim A=(6−u)x. For a subspace U of H_middle* write A*(U) for the span in Q_middle* of its images by the dual middle maps. Then

    min over 0≠U⊂H_middle* of dim A*(U) / dim U ≤ x/v.

Indeed apply the array incidence proof of the amplified embedding bound to the dual middle maps, with input dimension nine in place of three. The argument permits a kernel in the parameter space A: independently chosen entries still impose exactly the stated evaluation rank. If the displayed minimum were larger, some array of morphisms Qᵃ→Pᵏ with k/a>x/v would surject onto all k short middle copies. The last arrows span the short sink, so its image has the full old part Hᵏ, with at most ax actual sources in the six slots per copy. It is a short attachment and a torsion quotient of Qᵃ. It passes the outgoing test and therefore has ratio at least v, whereas ax/k<v. This contradiction proves the test (a zero source would also give outgoing vanishing after freely adding source slots). It is an obstruction to check on the remaining generator; its numerical inequality alone does not rule out that placement.
