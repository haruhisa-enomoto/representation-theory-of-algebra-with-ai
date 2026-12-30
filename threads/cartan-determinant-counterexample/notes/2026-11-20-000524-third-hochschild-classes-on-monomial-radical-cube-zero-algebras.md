# Third Postnikov classes on monomial radical-cube-zero algebras

Date: 2026-11-20T00:05:24+09:00
Agent: /root/dg
Status: proved/agent, unaudited.

Work over a split field. Write B for the ordinary monomial algebra, E for its vertex semisimple subalgebra and K for a semisimple B-bimodule. Use the arrow orientation in the dual cobar algebra, transposing B and K together if the opposite convention for the original quiver is used. A two-degree source has underlying B⊕K[1] and ternary class in HH³(B,K). The dual has degree-one letters x for original arrows and y_uv for legal paths uv of length two, with d(y_uv)=uv. Degree-two generators z dual to K have d z in degree three of this tensor algebra. The nonnegative cohomological grading makes each degree finite, so no distinction between polynomials and completion enters a fixed degree.

## Classification by flattened word

The ordinary normalized cochains with semisimple coefficient K decompose over flattened arrow words. The two exterior radical actions vanish. In a word of length n a legal cut factor has length one or two, since J³=0. For the n−1 possible bonds let P be the indices at which the adjacent pair is legal. A segmentation is a subset S of P with no two consecutive indices, representing disjoint dimers. Its bar degree is n−|S|. Merging an allowed adjacent singleton pair adds one element to S. Up to rescaling each basis vector by a sign, this is the augmented simplicial cochain differential of the independence complex on the induced path with vertex set P. Indeed the bar sign for adding bond h differs from the simplicial sign by a factor depending only on h, since the position of h in the segmented word is h minus the number of earlier dimers. Taking vector-space duals leaves the following dimensions unchanged.

Only 3≤n≤6 can have three cut factors. At n=3 one needs reduced degree −1 and hence P empty. At n=4 one needs reduced degree zero; the three-bit masks giving a disconnected independence complex are 110, 011, 111. At n=5 one would need reduced H¹ on an induced subgraph of the four-vertex path. A connected path of up to four vertices has independent-set complex, respectively, a point, two points, an edge plus a point, or a tree. A disconnected induced subgraph has an isolated vertex unless there are two disjoint edges separated by a gap, which would require five available positions. An isolated vertex cones off the complex. At n=6 one would need reduced H² on a subgraph of the five-vertex path. The only possible independent triple is {1,3,5}; there cannot be a 2-cycle supported on that single triangle. All computations hold over every field.

Thus for a fixed flattened word and an endpoint coefficient line the nonzero HH³ coordinates are exactly

* length three, mask 00, represented by the ordinary cubic;
* length four, mask 110, 011 or 111, with one independent class.

For a legal triple of arrows (r,s,t), meaning both rs and st are legal, write h_rst=y_rs t+r y_st. Its differential is zero. For a fourth arrow u use h_rst u when the first two bonds are legal, and r h_stu when the last two are legal. In mask 111 the two choices represent the same line: the difference between the outer single-dimer positions is the boundary from the disjoint dimer pair. Each displayed representative is nonzero because it uses the middle single-dimer coordinate that no two-dimer boundary can contain.

## Positive comparisons

If every defining monomial relation of B is quadratic and J³=0, two consecutive legal bonds cannot occur. Hence every third class is represented by length-three ordinary arrow words. Give x weight one, y weight two and each z weight three. The entire cobar differential respects this positive auxiliary grading for every ternary class. More generally pure length-three and pure length-four coordinates can coexist whenever their images in K intersect trivially in each endpoint block: split off their images, then give their z-generators weights three and four, respectively. K coordinates with zero differential may be given either weight.

If the cobar cohomology is finite dimensional, its signed matrix Hilbert series H(t) is polynomial. In the underlying tensor algebra the words form geometric series, finite in each weight. Taking Euler characteristics degree by degree gives C(t)H(t)=1, where C(t) is 1 minus the signed weighted matrix of free generators. Therefore det C(t) is the constant one, and C(1)=1+#x+#y−#z has determinant one. This proves a sign obstruction for the preceding families.

Another special case is a monomial degeneration of the differential itself, on the same free generators, which retains each d(y_uv)=uv and makes each d z either zero or a single three-letter word. Its square-zero identity forces every letter in this word to be closed. In fact, on expanding the differential at the earliest y used in one summand, that summand starts with a true arrow at that position, whereas any expansion at a later y still has a y there. There is no cancellation. The initial dg algebra consequently admits the weights one, two and three above. If it is proper, the common unweighted matrix has determinant one, irrespective of the coefficients at the deformed point. This concerns a genuine monomial initial differential. Merely taking the leading term of a nonmonomial d z without preserving d²=0 is insufficient.

For a small smooth asymmetric point take the oriented three-cycle with arrows a,b,c, radical-square-zero B, and one degree-two cobar loop z at the initial vertex of abc with d z=abc. Each flattened word in a,b,c has disjoint occurrences of abc. Choices of a subset of these occurrences as marked z's give a complex isomorphic, up to the usual Koszul signs, to a tensor product of two-term isomorphisms with fixed intervening letter strings. All words containing an occurrence give acyclic summands. The others give 3,3,3,2,1 independent paths in successive lengths 0,…,4. Thus the dual has total cohomology dimension twelve, so the source has finite simple Tor and is smooth. Its signed determinant is one.

The [two-site mixed class](2026-11-20-000524-a-two-site-negative-unit-with-an-intrinsically-mixed-ternary-class.md) and the [loopless five-sheet class](2026-11-20-000524-a-five-sheet-negative-unit-with-recurrent-simple-tor.md) give negative determinants with both cubic and quartic readings on one coefficient line.
