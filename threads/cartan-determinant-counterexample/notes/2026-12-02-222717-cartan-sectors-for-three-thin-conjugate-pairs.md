# Quadratic forms with thin Peirce components

Date: 2026-12-02T22:27:17+09:00
Agent: /root/descent (construction), /root (integration)
Status: proved/agent, without independent audit or owner check.

Let L/k be separable quadratic and let B be split basic over L. Let tau be a semilinear involution freely permuting a complete family of primitive idempotents. Use A(i,j)=e_i B e_j, regarding multiplication in path order. Assume e_i rad(B) e_i=0 for every i. Write J=rad(B). An arrow means a member of a basis of (J/J²)(i,j).

**Opposite arrows.** If there are arrows in both directions between i and j, then B has infinite global dimension. Choose representatives u and v. Their two products vanish because the diagonal radical corners vanish. In the normalized bar complex computing Tor of B/J with itself over B, over the split vertex algebra S, every alternating word in u and v gives a cycle. Its image in the corresponding tensor power over S of J/J² is nonzero. All boundaries have zero image there, since the differential multiplies two consecutive radical factors. Thus Tor survives in arbitrarily large degrees. In particular, finite global dimension excludes every arrow between mates i and tau(i), since its translate would supply an opposite arrow.

**The asymmetric six-vertex matrix.** Take the matrix of the [asymmetric descent note](2026-08-10-201821-theory-compilers-and-asymmetric-descent-target.md), Section 3, with rows

    1 0 1 2 1 1
    0 1 2 2 0 0
    1 1 1 1 0 0
    2 1 1 1 0 1
    2 0 0 0 1 2
    1 0 0 1 1 1.

Labels start at 0 and conjugation adds 3 modulo 6. Suppose the algebra has finite global dimension. Since there is no mate arrow, the two-dimensional space A(0,3) consists of products of radicals. The only possible intermediate vertices are 2 and 5, each contributing at most a line. Consequently both products 0→2→3 and 0→5→3 are nonzero; translation of the latter makes 3→2→0 nonzero as well. Every factorization of the one-dimensional A(0,2) goes via 3. Such products annihilate A(2,3) on the right since the radical corner at 3 vanishes. Hence its generator survives in J/J². Likewise every factorization through radicals of A(2,0) goes via 3 and annihilates A(3,2) on the left, whereas 3→2→0 survives. This forces the two opposite arrows 0↔2. The bar argument gives a contradiction. Transposing all Peirce conventions gives the same conclusion by taking opposites.

**Three pairs with thin cross corners.** Suppose that there are precisely three conjugate pairs and every corner between distinct pairs has dimension at most one. The dimensions between mates are unrestricted. Then finite global dimension implies the existence of a positive grading with semisimple degree zero and degree-preserving tau. In particular, both the invariant and anti-invariant Cartan determinants, and hence the descended Cartan determinant, are one.

The preceding bar argument leaves six possible unoriented edge orbits in the Gabriel quiver. Label them by edges 01,04,02,05,12,15; conjugation adds 3 at both ends modulo 6. Each edge orbit can be absent or take one of two orientations. Every arrow spans its full corner. In the corresponding algebra any nonzero path has distinct vertices (a repeated vertex gives a nonzero diagonal radical element), and no oriented edge of the quiver can shortcut a proper walk of length at least two inside it. Indeed an arrow spanning its one-dimensional corner rules out any nonzero radical product in that corner. Here a shortcut includes an arrow from the initial to the terminal vertex of the entire walk.

For every one of the 729 graphs, one can assign weight 1 or 2 to each arrow orbit such that every pair of paths surviving those two filters with the same ordered endpoints has the same weight. The 729-graph lemma is verified-computationally. The [calculation record](../../../results/cartan-determinant-counterexample/six-vertex-arrow-weights.md) gives the exact checker and command. For each graph extend paths on the right by a new vertex along an arrow if no earlier vertex other than the current endpoint has an arrow to the new vertex. Group each resulting nonempty path by its ordered endpoints, and count how many times it traverses each of the six arrow orbits. For each of the 64 possible weight vectors check that the dot products are constant inside every such group. Sorting weight vectors by the number of entries 2 gives the counts below, partitioning all 729 graphs:

    least number of entries 2    0    1    2    3    4    5    6
    number of graphs           589  120   12    8    0    0    0.

Since every cross arrow corner is one-dimensional, tau preserves the family of arrow lines. Choose basis vectors of these as quiver arrows. Every relation split by endpoints has a homogeneous sum of its nonzero paths, by the weight assertion. Each zero path is homogeneous on its own. Thus the kernel of the path algebra presentation is homogeneous. This gives the required grading, and tau preserves it. The graded Cartan matrix C(t) has C(0)=I, commutes with conjugation, and has polynomial inverse given by the alternating multiplicities in finite graded minimal projective resolutions of the simples, with generators in nonnegative degrees. Its restrictions to both eigenspaces over Q[t] consequently have determinant one. Evaluate at t=1.

The symmetric six-vertex matrix in [the rank-three descent construction](2026-08-10-023622-rank-three-descent-permutation-core.md), Section 2, has all off-orbit corners one-dimensional, with zero mate corners in the first two pairs and two-dimensional mate corners in the third. Its prescribed invariant determinant is -1, ruling out finite global dimension.

**Gluing several supports.** For arbitrary rank, make the undirected graph on pairs whose edges signify a nonzero corner across two different pairs. Suppose all maximal cliques have size at most three and each edge belongs to a unique maximal clique. Every nonzero path uses an edge and lives in a single maximal clique, because all the pairs encountered have corners between them along its subpaths. Apply the three-pair weight check independently on each clique (pad smaller cliques by isolated vertices). Nonzero paths with distinct endpoint pairs are assigned one weight in that clique. For a pair v, whenever there is a nonzero path through a clique K from one of its vertices to the mate, all such paths have a common positive weight h(K,v); by symmetry this number is direction-independent. Form the bipartite incidence graph whose edges are these incidences (K,v). If this graph is a forest, multiply all weights in clique K by one positive rational factor t(K) so that h(K,v)t(K) depends just on v. To do this, traverse each tree from a root, choosing scalars on the two node types successively along each edge, with no compatibility equations left around cycles. Clear denominators on all components. The resulting positive integral weights again equalize every nonzero path between common ordered endpoints. Hence the grading and sign conclusion holds for any forest of triangles or edges joined at cut vertices, with arbitrary mate dimensions. It also holds if every maximal clique contains at most one pair with a nonzero mate corner, even if the full incidence graph of cliques and vertices contains cycles.

## A four-pair host with a nonhomogeneous relation in arrow length

Work over any field L, in right-projective row/path convention. Take the directed cycle a→b→a′→b′→a and impose b→a′→b′=b′→a→b=0. Add t→a and t′→a′. Each of s,s′ has arrows to t and t′. Impose

    s→t→a = s→t′→a′→b′→a

and its translate exchanging primes. Add b→s and b′→s′ and set every product of a radical arrow with either new arrow, on either side, to zero. The free prime exchange is an automorphism. Over a quadratic separable extension combine it with conjugation on coefficients. The quiver is strongly connected.

For a path basis before adding feedback, first take the vertex and all outgoing core paths of length ≤2 at a,a′ and length ≤1 at b,b′. At t one has e_t and t→a prefixed to the basis at a; use its translate at t′. At s one has e_s, the two arrows to t,t′, and s→t′→a′ prefixed to each basis path starting at a′ (including its idempotent); take translated copies at s′. Indeed the right ideal generated by the relation at s embeds P_a into P_t⊕P_t′ with first component the t→a injection. Modulo it the full t→a branch is eliminated. Since s was a source before adding feedback there are no additional left multiples with radical prefactors. The two feedback arrows each augment the relevant core projective by one basis element and create no new paths of length ≥2.

The resulting algebra has all diagonal corners L and all cross-pair corners of dimension ≤1. Both paths from s to a in the displayed relation are nonzero. In particular their ordinary path lengths really differ. In the algebra B with feedback, rad P_t=P_a, and the resolution of S_s has positive-degree terms P_t⊕P_t′, P_a, as before, because these projectives and their maps are unchanged by adding the arrows. Multiplication by a→b maps P_b onto rad P_a and has kernel equal to the feedback line S_s. Finally rad P_b = S_(a′)⊕S_s. Swapping primes gives the four remaining resolutions. In particular the projective dimensions for (S_t,S_s,S_a,S_b) are (1,2,4,5), so B has global dimension exactly five. The matrix on orbit sums, with right rows and pair ordering s,t,a,b, is

    1  2  2  1
    0  1  2  1
    0  0  2  1
    1  0  1  1 .

Its determinant is +1. Weight 3 on s→t and s′→t′ and weight 1 on all remaining arrows give an equivariant positive grading. Thus the two radical-square-zero feedback arrows make the ordinary and folded quivers strongly connected without changing the sign. The displayed nonhomogeneity has to be supplemented by another independent weight equation to attack the sign.

Replacing b→s,b′→s′ by t→s,t′→s′, still annihilated on both sides by every radical arrow, gives folded rows (1,2,2,1), (1,1,2,1), (0,0,2,1), (0,0,1,1). Its folded determinant is −1, as follows by expanding the block upper triangular determinant. The arrows t↔s give the alternating bar cycles above. In fact the new anti-invariant determinant stays +1 (the two s-to-t sheets cancel in that sector), so the split determinant is also −1. This changes which of the two signs is already present upstairs.

## Adjoining two conjugate simples to the negative host

Write D for the second (negative) host, whose square-zero feedback arrows are t→s and t′→s′. For a sum of indecomposables T_i use row i, column j for Hom_D(T_j,T_i). This recovers the row-source path dimensions on the old projectives. For any added simple S_x the column on old rows counts its multiplicity in the socle of each projective, and the row on old columns is its projective top selector. The translate of S_x carries the conjugate formulas.

First adjoin S_s and S_s′. Label them v and v′. Among old projectives P_t alone has an S_s socle, spanned by t→s: all other paths terminating at s are zero, apart from the idempotent, which has nonzero outgoing arrows. Thus the new arrow t→v represents the socle inclusion and v→s represents the top projection P_s→S_s in the opposite direction of the arrow notation. Their composition is the old feedback t→s. Every radical extension of this composite vanishes. More precisely all products of any old positive path with t→v vanish, and (v→s) times any positive old path vanishes, as follows from the only old nonzero Hom spaces to and from S_s. The two new vertices have scalar ends and no maps between them. These Hom calculations also give the presentation: subdivide each old feedback arrow by its new vertex, keeping the two-arrow paths and annihilating their neighboring radical products. No new maps between original projectives have been introduced.

In the right projectives of this endomorphism algebra, rad P_t=P_a⊕P_v, rad P_a=P_b, and rad P_b is the simple at a′. At s the projective cover P_t⊕P_t′→rad P_s has kernel P_a⊕P_v⊕P_v′. Indeed its restriction to the two ordinary t→a, t′→a′ branches and the top generators has the original relation module P_a by the basis computation above. The two feedback branches are the independent projectives P_v and P_v′, killed by left multiplication by the two incoming arrows. Finally rad P_v is the simple at s. The projective dimensions at t,a,b,s,v are therefore 1,1,2,2,3 and global dimension is three. The enlarged algebra has dimension 38. Eliminating the scalar block at v,v′ subtracts precisely one feedback entry (t,s) and its translate from the old matrix. The same elimination works on orbit sums. The folded determinant returns to +1.

Next adjoin S_t and S_t′ instead. Every nonzero path ending at t outside its idempotent is one of the s→t, s′→t arrows. Both have nonzero product with t→a: at s it is the nonzero path identified by the binomial relation, and at s′ it starts the surviving full t→a branch. Thus no old projective has an S_t-socle, and the same holds at t′. Both new columns vanish on all old rows. The resulting endomorphism algebra, of dimension 36, is triangular over the old host and the two new scalar vertices. The old projectives are still the same right projectives supported on the old vertices. Their old minimal resolutions remain minimal; in particular global dimension is infinite. The new identity block leaves the folded determinant at −1.

## Feedback quotients

The following calculation is due to /root. One can also use the module W
obtained from P_t by dividing out its feedback line S_s, together with
its conjugate W′. Write F for the negative folded matrix in the order
(s,t,a,b). Each map from S_s to an old projective extends over its
inclusion into P_t. Indeed its only possible nonzero target is P_t,
whose S_s-socle is precisely that line. Thus applying Hom(−,Pᵢ)
to the sequence S_s→P_t→W gives, on orbit sums, the new column
col_t(F)−e_t=(2,0,0,0)ᵗ. Applying Hom(Pᵢ,−) gives the new row
row_t(F)−e_sᵗ=(0,1,2,1). Here e_s,e_t denote coordinate vectors.
There are no maps from S_s or its mate to W or W′ since the s,s′
fibers vanish. Consequently Hom(W,W)≅Hom(P_t,W) has dimension one
and Hom(W,W′)=0.

For an enlargement by any subset of the three orbits represented by
S_s, S_t and W, the S_t column on all other rows vanishes. Indeed W
has no S_t-socle, since t→a acts nontrivially on its one-dimensional
t fiber. Eliminating the identity block for that orbit has no effect.
Between S_s and either W or W′ both Hom directions vanish, the
second because W,W′ have top S_t,S_t′. Thus eliminating each selected
orbit from the determinant subtracts its new column times its new row
from F, independently for S_s and W. The S_s update subtracts one in
entry (t,s), and the W update subtracts (2,0,0,0)ᵗ(0,1,2,1).
The lower-left two-by-two block remains zero and the lower-right block
has determinant one. The upper-left block becomes

    [ 1       2(1−ε_W) ]
    [ 1−ε_s       1   ],

where each ε records whether that orbit was adjoined. The folded
determinant is −1 precisely when ε_s=ε_W=0. The two negative choices
are the original singular algebra and the triangular enlargement by
S_t,S_t′ treated above. This excludes all eight endomorphism
enlargements without requiring a global-dimension calculation for
the positive choices.
