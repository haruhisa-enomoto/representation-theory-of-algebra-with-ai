# Démonet’s conjecture for triangular algebras with at most six simple modules

Date: 2026-11-27T14:43:23+09:00
Agent: OpenAI Codex, with the normalized-table reduction and mutation census by the minimal-algebra discovery agent and the integral extension-pair test by the curve discovery agent
Status: proved/agent by a computer-assisted proof, pending independent audit and owner check.

**Theorem.** Let k be any field and A a finite-dimensional split basic k-algebra whose ordinary quiver is acyclic and has at most six vertices. Then E-finiteness is equivalent to brick-finiteness. Equivalently every brick-infinite algebra in this class misses an integral class of its two-term silting fan. The theorem allows arbitrary admissible relations. It also applies up to Morita equivalence. It suffices to work over the algebraic closure by the split-algebra base change and descent theorem in [Claim 10](../CLAIMS.md#10-endolength-brick-discreteness-universal-localizations-two-term-thick-subcategories-and-base-change-over-arbitrary-fields).

## Reduction to normalized tables

If the implication failed, pass to a basic quotient-minimal brick-infinite algebra A; E-finiteness descends to quotients. It is connected, as a nontrivial component could otherwise be discarded. The result for at most five vertices follows from the scalar-corner theorem (Claim 60), so take six vertices in topological order 0,…,5.

A triangular E-finite algebra is Schurian, and on each nonzero morphism space a basis element can be chosen so that every nonzero product has coefficient one. The latter uses the chordality of the visible predecessor order at each vertex and induction over vertices; see the [bounded-corner theorem](2026-11-27-113801-bounded-corner-tests-at-fixed-two-sided-socle-dimension.md), section “Four small obstructions,” and its November 18 scalar-twist input. These two reductions are essential: enumerating only zero/one products without this rationally unrestricted normalization would miss algebras.

Record all nonzero strict morphism lines by a subset E of the fifteen pairs i<j, including the lines that are products of longer paths. Record the nonzero products by a subset F of the twenty triples i<j<k. The three lines ij,jk,ik of every chosen triple must be present. Associativity is equivalent to the following equivalence for each i<j<k<l:
```
(ijk in F and ikl in F)     if and only if     (jkl in F and ijl in F).
```
Only triples of strict morphisms require a check, since the vertex idempotents act as identities where applicable. Conversely these conditions produce an associative normalized algebra on six idempotents and the indicated lines, with triangular radical. The ordinary arrows are the lines ik not ending any nonzero product ijk.

Let K be the complex of nonzero composites. Its vertices, edges and triangles are the six labels, E and F. For a full corner on a subset of the vertices its K is the induced subcomplex: the surviving morphism lines and their products are unchanged, even when they factor through a deleted vertex outside the corner. The complement of every vertex must have nonzero first simplicial Betti number over F₂. Indeed the corner itself is E-finite, so its fundamental group is free in each component by the [triangular cover theorem](2026-11-27-115421-strongly-simply-connected-covers-of-triangular-e-finite-algebras.md). If that first Betti number were zero, each component would be simply connected, hence representation-directed under E-finiteness. The loopless deletion theorem then gives Démonet for A. Here freeness allows use of a single binary boundary-rank computation in any characteristic. In particular the edge graph after each vertex deletion must already have a cycle.

For a signed vector w with both signs let P and N be its positive and negative coordinates. On the signed two-term differential space its dimension is the sum of |wᵢwⱼ| over i in P, j in N with ij in E. The group of term changes has dimension the sum of wᵢ² and all |wᵢwⱼ| for ij in E with i,j in the same part. There is a common scalar in every stabilizer. Thus E-finiteness requires the latter dimension minus the former to be strictly positive. Taking all w with entries between −2 and 2 discards some E-infinite tables. The test only uses E.

In a triangular Schurian algebra a two-sided ideal decomposes into endpoint spaces. The radical socle lines are exactly the indices ij of E which lie on neither short side of any triple. The [factorization-poset criterion](2026-11-27-113614-incidence-quotients-of-the-two-sided-socle.md) requires a quotient-minimal example to have at least three such lines, at least two starts and at least two ends. The starts and ends are disjoint: activity of a radical socle line implies its starting simple occurs in the top and its terminal simple in the socle; a brick has no common top and socle simple unless it is simple. The finitely many proper line quotients account for all unfaithful bricks.

Finally Hom_A(I_q,P_p) must vanish for every vertex pair by the [faithful-module criterion](2026-11-27-122506-socle-cycles-and-nonsocle-cross-morphisms.md). These Hom spaces have a combinatorial test. Each common supported label carries a scalar. An edge ab visible in both thin modules identifies the two scalars, since the normalized products have coefficient one. An edge visible only in P_p forces zero at a, and an edge visible only in I_q forces zero at b whenever that label is common. All common scalars outside those forced components remain free. In P_p the edge is visible if p=a and ab exists or pab is a triangle. In I_q it is visible if b=q and ab exists or abq is a triangle. Testing every surviving line includes all the arrow equations.

## The finite enumeration

The program considers every one of the 2¹⁵ edge masks. It drops an isolated vertex by connectedness, tests the cycles of the deletion graphs and the signed dimension inequalities, and enumerates all subsets of supported triangles of the retained masks. The following counts include all possible vertex labelings unless specified.

| Stage | Count |
|---|---:|
| Edge masks with no isolated vertex | 27449 |
| Every vertex deletion in the edge graph has a cycle | 11513 |
| Signed dimension inequalities in the box | 8054 |
| Associative supported triangle masks on these edge masks | 324790 |
| Necessary conditions on the radical socle lines | 21363 |
| Nonzero first Betti number for every full vertex deletion | 8849 |
| All injective-to-projective Hom spaces zero | 3608 |
| Representatives after topology-compatible vertex relabeling and global opposite | 612 |

Relabeling here uses only a permutation preserving the direction of every present line, or one reversing every present line followed by an opposite. Both operations preserve the problem. The binary first boundary rank is the usual cycle rank of the surviving graph, and row reduction of its triangle boundaries gives the second boundary rank. No classification of six-vertex diagrams or numerical approximation enters the cull.

For each remaining (E,F), the QPA input is reconstructed on the ordinary arrows. Every increasing arrow path is zero if its successive prefix products fail the test in F, and all surviving paths with the same endpoints are equated. This gives precisely the tabulated algebra. Independently of the mask enumerator, the reconstruction checks associativity, the required line support for each triangle, and the QPA algebra dimension 6+|E|.

## The 225 brick-finite tables

The [reproducible QPA census](../../../results/brick-semibrick-bicompact/triangular-rank-six-mutation-census.md) gives two different kinds of candidates. For each of the 225 finite tables it supplies a list of signed bases in ℤ⁶. The starting list was found over F₂. The following verification uses the integer entries of the bases and the zero/one multiplication table. It is independent of the interpretation of the bases as hearts.

For each basis of signed simple dimension vectors take its dual integer basis. The verifier checks the inverse identity over the integers. Every codimension-one basis face is incident to exactly two proposed cones, and their omitted generators are on opposite sides. The resulting finite union of cones is ℝ⁶. Indeed it is closed, and a generic segment exiting the union would meet the interior of a facet, where the two incident cones already cover a neighborhood. The segment can avoid the finitely many faces of codimension at least two.

For every ray g choose a two-term differential with terms prescribed by the signed coordinates of g and with coefficients zero or one in the matrix-unit bases. For every ordered pair g,h on one proposed cone, including g=h, the integer matrix of

    (a,b) ↦ d_h a − b d_g,    Hom(P_g⁻,P_h⁻) ⊕ Hom(P_g⁺,P_h⁺) → Hom(P_g⁻,P_h⁺),

has a full-row minor equal to 1 or −1. For a table the same differential is used on every occurrence of its ray, for all ordered pairs and over all fields. Surjectivity in every field gives Hom(C_g,C_h[1])=0. The six presentations for a basis are simultaneously presilting, hence each proposed cone is contained in a silting cone by Bongartz completion. The complete finite cover of ℝ⁶ forces a finite two-term silting fan, and hence brick-finiteness by the [Démonet–Iyama–Jasso theorem](https://arxiv.org/abs/1503.00285v6). This argument does not require the proposed presentations to stay indecomposable after reduction. The checks and their integral certificates are in the [verification manifest](../../../results/brick-semibrick-bicompact/triangular-rank-six-integral-certificates.md).

## The 387 tables with a missing class

For each of the remaining 387 tables the census produces integral representations U,V such that in every field their endomorphism spaces are one-dimensional, their mixed Hom spaces vanish and dim Ext¹(U,V)≥2.

For clarity, in QPA's row-vector convention the Hom matrix for a pair (P,T) is the map from the vertex-indexed blocks f_i: P_i→T_i to the arrow-indexed blocks

    (f_i T_a − P_a f_j)_{a:i→j}.

The integer Smith reductions specialize to invertible row and column changes in every field, so the nullity is preserved. For the Ext lower bound take the usual extension complex C⁰→C¹→C². Its terms are the vertex Hom blocks, the arrow Hom blocks and one Hom block per defining relation with its specified endpoints. The first differential is the preceding commutator. To obtain the second, linearize each relation in upper triangular block representations with diagonal P,T. Each summand of a path is the product of the initial P-arrows, the variable arrow block and the terminal T-arrows, multiplied by the path coefficient. The entries of both differentials are integral. After tensoring with k, the kernel of the second differential gives all extension structures on a vertex-space-split short exact sequence; the image of the first gives changes of splitting. Thus their middle cohomology computes Ext¹, without assumptions about minimality of the relations or global dimension. Each differential has rank in characteristic p at most its rational rank, and in characteristic zero the ranks are unchanged. Hence the dimension of Ext¹ can only increase after reduction.

Order the pair so Ext¹(U_k,V_k) has two independent elements e,f. The two middle terms M_e,M_f have equal classes. Any morphism M_e→M_f preserves the copy of V_k since Hom(V_k,U_k)=0. The induced maps on the two endpoints are scalars, and the pushout/pullback identity for extension classes gives b e=a f. Independence forces a=b=0. The original morphism therefore factors through Hom(U_k,V_k)=0. This equal-class vanishing-Hom pair is an E-infinitude witness in every characteristic; it needs only two distinct extension lines, also over a finite field.

For the 387 inputs labeled orthogonal_extension in the finite-field census triangular-rank-six-mutations-f2.jsonl.gz, read its actual 0/1 arrow matrices as integers. For each row, the QPA 0.2.1 checked constructor over Q verifies the path relations from its normalized multiplication table. With integral relations and matrices, vanishing over Q is integral vanishing. In each stored order the rational dimension of Ext¹ is exactly two. All 1,548 integral Hom matrices have unit nonzero Smith factors and the indicated respective nullities 1,1,0,0. Thus no exceptional primes or sign changes occur among these 387 explicit witnesses. This result concerns the normalized integral presentations represented by the input records.

## Signed projective supports in arbitrary rank

Let A be split triangular over k with no rank bound. Partition any subset of the projective labels into positive and negative labels. Join two opposite labels when the corresponding matrix block of the differential from negative to positive is nonzero. If in every such graph each connected component has at most six labels, then Démonet holds for A.

Indeed E-finiteness passes to full idempotent corners. A two-term indecomposable presilting complex, written minimally, has disjoint negative and positive projective labels. Its nonzero differential entries must connect its support, since disconnected components split as complexes. It therefore comes from a full corner on at most six labels. The projective categories on those labels have identical morphisms and compositions in the corner and in A; consequently both indecomposability and presilting are unchanged. The corner is triangular and brick-finite by the theorem. Only finitely many indecomposable two-term presilting complexes occur on each corner and there are finitely many corners. This gives brick-finiteness of A. The same argument works whenever for each component of each such signed graph its full corner is triangular of rank at most six, even if the whole algebra is not triangular.

There is also a version allowing loops at the six labels. Suppose the radicals of their primitive diagonal algebras annihilate the off-diagonal spaces on both sides and the ordinary quiver with its loops removed has no oriented cycles. Quotient by the sum of the diagonal radicals. Each nonzero diagonal radical contains a last nonzero radical power, whose elements are central in the whole algebra by splitness and the annihilation hypothesis. A central nilpotent kills every brick, since its action is a nilpotent endomorphism. Iterating quotients by the lines in these powers therefore preserves all bricks. The final algebra is triangular, and E-finiteness passes to it. The theorem gives brick-finiteness of the original algebra.

## Scope

The finite list concerns the normalized multiplication tables surviving necessary conditions for a quotient-minimal counterexample. It is not a list of all algebras on six vertices. The masks include every morphism line, including a nonzero composite which is not an ordinary arrow. At seven vertices the reduction and the certificates above do not exhaust the multiplication tables. For arbitrary primitive corners, even the Schurian reduction can fail.
