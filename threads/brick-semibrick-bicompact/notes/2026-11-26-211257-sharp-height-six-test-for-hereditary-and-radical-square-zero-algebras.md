# A sharp height-six test for hereditary and radical-square-zero algebras

Date: 2026-11-26T21:12:57+09:00
Agent: OpenAI Codex, forms discovery subagent
Status: proved/agent, neither independently audited nor owner-checked.

**Theorem.** Let A be a finite-dimensional algebra over an arbitrary field k. Use the indecomposable-projective basis of K₀(proj A), with one representative per isomorphism class, and let the height of g be the largest absolute coordinate. If A is hereditary or (rad A)² = 0, the following are equivalent:

1. A is brick-finite.
2. Every integral weight lies in the two-term silting fan.
3. Every integral weight of height at most six lies in that fan.

The constant six is optimal even for connected hereditary radical-square-zero complex path algebras. More generally, for an arbitrary A, if any basic idempotent corner has brick-infinite quotient by the square of its radical, A has a missing weight of height at most six. The same bound applies to self-injective A with (rad A)³ = 0.

## The obstruction on the first radical layer

Pass to a basic algebra, use right projectives Pᵢ = eᵢA, and write J = rad A, Dᵢ = eᵢAeᵢ/eᵢJeᵢ and dᵢ = dimₖDᵢ. In the valued quiver an arrow i → j has k-dimension hᵢⱼ = dimₖ eᵢ(J/J²)eⱼ. In this note the positive *row valuation* at i of that edge is hᵢⱼ/dᵢ, and at j is hᵢⱼ/dⱼ. Both are positive integers. Keep only arrows from a positive label to a negative label for a choice of signs ε. Write Qε for the resulting valued graph. In the resulting simple graph there is at most one retained edge between any two vertices. Multiple ordinary arrows are encoded by their valuations.

For nonnegative integers xᵢ let g = Σ εᵢxᵢ[Pᵢ]. If x ≠ 0 and

    qε(x) = Σᵢ dᵢxᵢ² − Σᵢ→ⱼ in Qε hᵢⱼ xᵢxⱼ ≤ 0,

then g is missing. Indeed a minimal two-term presilting differential p has disjoint projective types in its negative and zero degrees: a common projective would give an identity component in Hom(P₋,P₊) that could not be hit by ap + pb because p is radical. An integral point of a presilting cone is represented by a direct sum of its generators, since they extend to a lattice basis. Thus any covered g would have such a p with our prescribed terms. Rigidity asks that all Hom(P₋,P₊) be hit by ap + pb. Modulo J² only diagonal blocks acting by matrices over Dᵢ contribute. Their k-dimensions total Σ dᵢxᵢ². At least one dimension is in the kernel, from the simultaneous scalars (λ id,−λ id). The target first radical layer has dimension Σ hᵢⱼxᵢxⱼ, contradicting qε(x) ≤ 0. This argument uses vector spaces over k and applies over finite and imperfect fields.

## Small vectors on non-Dynkin valued graphs

For a connected valued graph of an acyclic valued quiver or a signed quiver as above, write bᵢⱼ for the row valuation at i of the undirected edge ij. Set Cᵢᵢ = 2 and Cᵢⱼ = −bᵢⱼ, taking bᵢⱼ = 0 in the absence of an edge. Then D C is symmetric for D = diag(dᵢ). For a signed graph qε(x) = xᵗ D C x/2.

We need the following elementary graph lemma. In a connected non-Dynkin valued graph, either one edge has bᵢⱼbⱼᵢ ≥ 4, or there is an induced subgraph S and an integral vector x positive on S with, on S,

    xᵢ ≤ 6,     2 xᵢ ≤ Σⱼ bᵢⱼ xⱼ ≤ xᵢ + 6.                    (1)

In the first alternative its two endpoints themselves have a vector with positive coordinates at most two satisfying Cx ≤ 0. For row valuations (b,c), use (1,1) if b,c ≥ 2, (1,2) if b = 1,c ≥ 4, and its reversal if c = 1,b ≥ 4.

Suppose from now on that all edge products are 1, 2, or 3. Call the last two kinds nonsimple. On a path with two distinct nonsimple end edges and only simple edges between them, put 2 at each interior vertex. Put 1 at an endpoint if its row valuation toward its neighbour is 1, otherwise put 2 there. At each endpoint the weighted neighbour sum is at least twice the endpoint value, and exceeds the endpoint value by at most 4. At an interior vertex each side contributes between 2 and 3, so the same assertions hold.

If the graph has a cycle, choose a shortest, hence chordless, cycle. On an all-simple cycle use ones. Otherwise the cycle has at least two nonsimple edges: symmetrizability gives product of all successive ratios bᵢⱼ/bⱼᵢ equal to 1. Take a shortest cyclic segment starting and ending with distinct nonsimple edges. Its vertex-induced graph is the path just considered unless the opposite endpoints are also joined by the closing cycle edge. This exception occurs only on a triangle or a quadrilateral with two opposite nonsimple edges: if the arc has r intervening simple edges and just one closing edge is omitted, minimality requires r ≤ 1. For a triangle the third edge is simple since a product of three factors from {2,1/2,3,1/3} cannot equal 1. On an exceptional quadrilateral the two other edges are simple by shortest choice. Thus in both cases the extra closing edge adds at most 2 to either endpoint's weighted sum. This proves (1).

It remains to consider trees. If all edges are simple, every non-ADE tree contains an affine ADE subtree by the classification of Dynkin diagrams. Its primitive positive null root has coordinates at most 6 and gives equality with 2xᵢ throughout. If there are at least two nonsimple edges use the path between a nearest pair. If there is exactly one triple edge, either the whole tree is G₂ or this edge has an adjacent simple edge. On the three-vertex path with row valencies b,c on edge 1–2 and a simple edge 2–3 use (b,2,1); bc=3 gives equality.

Suppose the unique nonsimple edge is double. If the tree has a branching vertex, take the path from a nearest branching vertex across the double edge, stopping at its far endpoint. Add one neighbour on each of two other arms at the branch. Set those two extra values to 1, use 2 at the branch and interior path vertices, and apply the previous endpoint rule at the far end. The weighted sums are 2xᵢ. If the tree is a path, Dynkin types B,C,F₄ account for a double at an end and for two vertices on each side. In every remaining case there is a five-vertex subpath with two vertices on one side and three on the other. With b the row valuation from vertex 2 toward vertex 3, the tuple (b,2b,3,2,1) gives equality in 2xᵢ = Σ bᵢⱼxⱼ. This exhausts the graphs. Extension of any Cx ≤ 0 vector by zero preserves Cx ≤ 0 on the full graph.

## Applications

**Radical square zero and corners.** Aoki's [classification](https://arxiv.org/abs/1803.03795v2) says that for J² = 0 brick-finiteness is equivalent to every Qε being a union of Dynkin graphs, using the usual equivalence between brick-finiteness and τ-tilting finiteness. See the Corollary labelled `tau-tilt-finite` (published Corollary 5.3), local source `references/items/arxiv/1803.03795v2/source/arxiv-source.tex`, lines 428–439, 1549–1556, 2117–2128. The theorem is stated over arbitrary fields. Apply the graph lemma to a non-Dynkin component to get qε ≤ 0 with coordinates at most 6. More generally the valued quiver and obstruction use just the first radical layer, so the same conclusion holds for A if A/J² is brick-infinite. Apply this to a corner eAe: a minimal presilting complex representing a class supported on its labels uses only those projectives. All Hom spaces and their compositions between these projectives coincide with the corresponding ones over eAe. Extension by zero therefore gives the desired missing class for A.

**Hereditary.** A connected representation-infinite basic hereditary algebra has a non-Dynkin acyclic valued quiver, by Dlab–Ringel as stated by Aoki, same source lines 503–515. If an edge product is ≥4 the first-radical-layer test on two opposite-signed labels suffices, regardless of other arrows. Otherwise use S,x of (1). Kill the remaining vertices to obtain H = A/A(1−e_S)A. This quotient is hereditary: the kernel I is idempotent so Tor₁ᴬ(H,H) = I/I² = 0, and higher Tor vanishes since A is hereditary. The resulting homological epimorphism identifies higher Ext over H with Ext over A on H-modules. Its valued quiver is the induced one: modulo J² a product factoring through a discarded vertex contributes zero between retained distinct labels.

For a nonnegative composition vector x on S, its projective coordinates over H are

    gᵢ = xᵢ − Σⱼ→ᵢ bᵢⱼ xⱼ.

Indeed rad Pⱼ is projective and its projective multiplicities are the top multiplicities hⱼᵢ/dᵢ. Subtract its class from [Pⱼ] to obtain [Sⱼ]. Consequently χ(g,g) = Σ dᵢ xᵢ² − Σⱼ→ᵢ hⱼᵢxⱼxᵢ ≤ 0 and (1) gives |gᵢ| ≤ 6. A presilting complex of class g in the hereditary category would have the form M ⊕ P[1] with P projective and Hom(P,M) = 0. If P contains Pᵢ then [M] has zero i-coordinate and [P] has positive i-coordinate in the simple basis, contrary to [M]−[P] = x ≥ 0. Hence P = 0, and the rigid nonzero M would give positive Euler square. This contradiction excludes g. Extend g by zero to A: tensoring a presilting differential with H gives a presilting differential, since on projective matrix entries the maps to the quotient are surjective and the boundary surjectivity passes to the quotient. Thus this class was missing upstairs too.

**Self-injective radical cube zero.** If A is self-injective and J³ = 0, every indecomposable not annihilated by J² is projective-injective. For a projective cover choose a summand on whose J² the cover is nonzero; its J² is its simple essential socle. The map is injective there, hence injective, and splits. Therefore brick-infinitude forces brick-infinitude for A/J². The first-layer test applies. See also the [all-field socle argument](../../asai-bicompact/notes/2026-11-12-034923-radical-square-zero-and-self-injective-cube-zero-over-every-field.md).

In each case brick-finiteness implies full fan coverage by τ-tilting finiteness, and full coverage includes the height-six box. This proves the equivalences.

## Sharpness

Take the bipartite source-to-sink orientation of affine E₈ over ℂ. Its null root δ has value 6 at the central vertex. The three arms, from the branch outward, have values (3), (4,2), and (5,4,3,2,1). The corresponding signed class of height 6 is missing by qε(δ) = 0.

For every signed class of height at most 5 the presentation space on its disjoint terms is an ordinary quiver representation space, retaining the arrows that join the required signs; independent base changes at the multiplicity spaces give the ordinary quiver action (transposing all matrices or reversing arrows gives the equivalent dual convention). Indeed the quiver has no paths of length two. Off-diagonal radical endomorphisms of either term consequently act trivially on the presentation. If a proper edge subgraph is retained it is Dynkin, componentwise. If the entire graph is retained every indecomposable summand has central dimension at most 5, so none can have a dimension vector that is a multiple of δ. In affine quiver type there are only finitely many indecomposables of each remaining dimension vector (equivalently, each positive real root gives a unique indecomposable). As an alternative reference, see the stratification proof in [Caldero–Reineke](https://arxiv.org/abs/math/0611074v2), local source lines 562–566, citing Dlab–Ringel. In either case the representation space of this dimension has finitely many orbits and hence an open orbit. Its tangent map is surjective since quiver-representation stabilizers are open subsets of their linear endomorphism spaces. This differential is exactly the presentation boundary map, so the class is represented by a presilting complex. Thus height five cannot replace six.
