# A dimension defect in the balanced sixth cyclic comparison

Date: 2026-11-19T19:07:36+09:00
Agent: /root
Status: proved/agent; no independent audit or owner check.

On the [single-copy 130-component source](2026-11-19-183125-a-negative-source-on-five-old-and-125-kronecker-components.md) over ℚ, the first cyclic differential C₀(7)→C₁(6) has kernel of dimension at least 103. Consequently the previously reported square map of order 1150 is singular for every choice on the common comparison open. The sixth relative cyclic homology has dimension at least 103 throughout the family. In the seventh group the zero-upper contribution alone has dimension at least 103 on the open; the [two reciprocal one-upper families](2026-11-19-190736-seventh-cyclic-classes-on-old-source-and-submodule-outputs.md) add another 120 independent dimensions there.

Write i<j for increasing site indices. At each old site E denotes the two-dimensional dual first self-extension space. In the dual second space put Y=ann(z₄,z₅,z₆), of dimension three, and V=ann(z₄), of dimension five. In the dual third space put D=ann(d₄), of dimension two. These definitions refer to the [framed-star cochains](2026-11-19-164041-source-side-second-cuts-and-arbitrarily-long-old-paths.md), with q₄,q₅ a basis of the first self group and q₆=−q₄−q₅. Every product of positive self-cohomology classes is zero. Let P be an unchanged old upper brick, N the upper with source simple at its tail and unchanged brick at its head, L_l an old left leaf, and R_l an old right leaf.

## A subspace with at most 422 output coordinates

Take the direct sum of the following components of C₀(7), with scalar decorations at every unmentioned cut.

* For the ten reciprocal pairs i<j, use V_i⊗Y_j and D_i⊗E_j. The dimensions are 15 and 4 at each pair, giving 190. The site labels distinguish the chosen orientation in cyclic coinvariants.
* For each directed old triangle with one marked vertex a, take V_a if its incoming old edge decreases, Y_a if it increases. Each of the 20 directed old edges occurs as that incoming edge with three choices of the remaining old site. The sum is 30·5+30·3=240.
* For each decreasing edge i→j take its original exceptional satellite v with the single reverse leaf at 4. Use the triangle i→v→j→i and put V at j, or first marks at v and j with the j mark killing q₄. These give 10·(5+1)=60.
* Use the 30 cyclic arrangements of four distinct old vertices, with scalar cuts throughout.

The dimension is 520. For identity exterior maps the cut values are unchanged. The left leaf quotient on a second mark tests z_l; its mixed extension on a third mark tests d_l. A pure right leaf on a second or third mark likewise tests z_l or d_l, and a mixed right leaf requires a first self-class on the left. In particular the designated old reciprocal pairs have zero right-leaf projection: on the side with all three labels the second marks kill all z, and on the other side the second and third marks kill z₄ and d₄. No old scalar right-leaf triangle arises from the chosen old triangle inputs, since each mark kills every right leaf of its incoming edge. No source-to-submodule or source-to-sink upper has a degree-six old reciprocal or scalar triangle. These facts and ordinary degree preservation under products give the following bounds.

| Output coordinates | Dimension at most |
|---|---:|
| Old reciprocal P, second mark at tail | 80 |
| Old reciprocal P, second mark at head | 92 |
| Old reciprocal N, second mark at tail | 100 |
| Old reciprocal left leaf, second mark at tail | 40 |
| Scalar triangles with a P on an old edge | 70 |
| Scalar exceptional terminal triangles with source or right leaf | 40 |

For the first row the remaining mark is measured by the reverse incoming edge: it lies in V on ten edges and in Y on the other ten. For the second row every mark lies in V, and a head at site five always lies in Y since every incoming old edge to five increases. This gives 16·5+4·3. The exceptional satellites have their free second mark at the smaller head and obey these bounds. For the N row apply the source quotient to the same tail space as for P. The target has degree-two dimension four. On increasing edges there is one N and the tail input is in V. On decreasing edges there are two N and the input is in Y. The bound is 10·4+20·3.

The only surviving reciprocal leaf slots are the two copies of each of the left labels 5 and 6 on an increasing edge, each with a single residual second coordinate. Indeed a second mark at the tail of a decreasing contracted edge comes from an increasing incoming edge and lies in Y. On a reciprocal pair the possible mixed left-leaf term tests d_l on the smaller site's third mark and a first self-class at the larger site. It also gives only the listed two labels. An unchanged P pure extension can retain a second mark at either end, while its positive self products cannot turn the chosen (3,1) into any residual first/first coordinate.

Each all-old scalar P triangle has a distinguished upper on one of its three directed edges, giving 60. The exceptional triangles supply another ten scalar P coordinates on their old return. At v the reverse brick merger through j is zero because j is positive. The unique reverse leaf at label 4 has no image, because the j-second mark kills z₄ and the first mark kills q₄. A scalar terminal right leaf can survive at labels 5 and 6, or in the two terminal source copies, giving the last 40. No initial projective term can act on a scalar old tail and a satellite cut of degree at most one. These arguments exhaust both extensions and mergers on the selected words. Their rank is therefore at most 422.

## Five additional dimensions from repeated scalar vertices

There are another 40 old scalar words of length four with a repeated vertex. At site i use a symmetric four-by-four array X_i indexed by its old neighbors k,l for the word i→k→i→l→i. When k=l put twice its cyclic coefficient on the diagonal. An off-diagonal variable has a unique repeated site i. A two-period variable is shared by the arrays at its two ends. The equal factors of two account for both equal contractions of the even suspended lower letters, and are invertible over ℚ.

Let U_i be the two-by-four matrix of ordinary product coefficients into the two P copies on the i-diagonal. To kill every diagonal scalar output it suffices to impose U_i X_i=0. Such symmetric arrays have dimension at least three at each i, since they contain the symmetric square of a kernel of dimension at least two. The ten equalities on shared diagonal entries leave total dimension at least five. Every other scalar product with all exterior lowers unchanged can land only on P. A packet or source-to-sink output has zero ordinary cut against the neighboring unchanged lower, and no product enters an old right leaf. Once the diagonal terms vanish, any remaining output is among the 60 already counted old directed scalar P triangles. This adds five independent source dimensions with the same target bound, giving nullity at least 525−422=103.

On the common comparison open the [rank formula](2026-11-19-183125-a-negative-source-on-five-old-and-125-kronecker-components.md) identifies this nullity with dim HC₆ and places the entire zero-upper kernel in the associated graded of actual HC₇. The one-upper degree-seven classes proved separately have a different filtration degree. Upper semicontinuity of the actual finite-degree homology in the fixed operation family extends both lower bounds to all coefficients, as in the [cyclic specialization argument](2026-11-19-183125-five-seventh-cyclic-classes-in-the-three-swap-source.md). In particular dim HC₇≥223.

A smaller test applies to varying old N multiplicities on this same lower core. Take just the 90 Y⊗Y reciprocal inputs, the 180 old triangle inputs with one Y, the 30 distinct old scalar four-words and the five-dimensional repeated-word space just constructed. These 305 dimensions can reach only 120 reciprocal P coordinates, 60 scalar P triangles and at most three reciprocal coordinates per N. No satellite occurs. Thus if N_tot is the total number of old source-simple/unchanged uppers, the zero-upper first kernel has dimension at least 125−3N_tot. The estimate assumes one parallel P per off-diagonal and the given old leaf and packet types; source-to-submodule outputs with no such degree-six reciprocal do not alter it. This bound explains the switch to several independent old parallel bricks.
