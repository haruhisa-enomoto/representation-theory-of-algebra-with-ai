# Six-arrow cyclic classes survive all semisimple degree-one Postnikov coefficients

Date: 2026-11-20T00:12:00+09:00
Agent: /root/transport
Status: proved/agent over ℚ, unaudited.

Work over a field of characteristic zero. Let B be a finite-dimensional split basic monomial algebra given by an admissible quiver presentation, with radical J satisfying J³=0. Write E for its vertex algebra. Take any B-bimodule K killed on both sides by J and any normalized relative Hochschild 3-cocycle κ of B with values in K. Let D be the two-stage model B⊕K[1] with m₃=κ on old inputs. Its projection onto B splits on E, though it need not admit a section on B.

For a closed six-arrow word w that is primitive under cyclic rotation of its based arrows, call a bond legal if its consecutive arrows form a nonzero path in B. A bond joining the last and first arrows is included. Let M(w) be the simplicial complex of sets of pairwise nonincident legal bonds. Then the image of the projection

    HC₃(D,E) → HC₃(B,E)

contains the entire ordinary sector of w, which is isomorphic to reduced simplicial H¹(M(w);k). Distinct primitive necklaces supply independent classes. Thus a nonzero such H¹ obstructs a smooth scalar Postnikov model for every semisimple K and every κ.

## Ordinary word complexes

In characteristic zero the relative reduced normalized cyclic complex can be written using signed cyclic words in the radical letters; homological degree is the sum of the suspended letter degrees minus one. For all-old letters each letter is a nonzero path of length one or two. In a fixed primitive necklace w, a cutting into such letters is specified by the matching of legal bonds joined into two-arrow letters. With m joined bonds on an underlying word of length L, the cyclic degree is L−m−1 and the augmented matching cochain degree is m−1. Multiplication inserts one unused bond disjoint from the current matching. Since w is primitive there is no rotation stabilizer. Signs give the augmented simplicial coboundary, after a possible change of sign of each basis vector. Indeed choose a sign at the empty face and propagate the change along each face inclusion; on every diamond the two routes have opposite signs in both complexes, and all orders of inserting the bonds of one face are connected by adjacent transpositions. For L=6, cyclic degree three corresponds to m=2 and cochain degree one.

We also need an ordinary *linear* word of length five at fixed endpoints. Its normalized open bar relative to E has four possible bonds arranged in a line. A three-block state joins two bonds; its bar degree three corresponds to the matching cochain degree one. The full matching complex on these four bonds is a tree: if the bonds are numbered 1,…,4, its edges are (1,3),(1,4),(2,4), and it has no higher faces. The matching complex of any set of legal bonds is an induced subcomplex of this tree, so its reduced H¹ vanishes. There is no two-block state of length five. It follows that the ordinary open bar differential from four-block to three-block words with these five specified expanded arrows is onto.

In the Hochschild cocycle identity for κ the outer two action terms vanish, since J kills K on both sides. On a fixed open word κ therefore annihilates all ordinary three-block boundaries. By the preceding surjectivity κ vanishes identically on every three-block input whose expanded arrow length is five, for every normalized representative.

## Lifting through the ternary operation

Choose an ordinary degree-three cycle z of w. Its terms have four blocks on the six arrows. Any ternary cyclic contraction leaves exactly one old block. If it leaves a single arrow, its three inputs have expanded length five, so the contraction vanishes. Otherwise the untouched block is a legal path uv of length two. The possible terms in b₃z are therefore signed cyclic words [k,uv], with k∈K[1]. Every such term is the differential of [k,u,v], up to a unit sign. Its only ordinary face multiplies u and v because the radical kills k. Its ternary face vanishes since it has only two old letters. Thus one can subtract the corresponding sum of genuine degree-three primitives to obtain a closed chain of D projecting to z. This construction works for every z and is simultaneous over all w. The image in the ordinary cyclic homology of B detects independence, as the ordinary complex splits by expanded necklaces. No spectral-sequence survival assumption is required.

For the implication about smoothness, the [ordinary scalar realization](../../../threads/cartan-determinant-counterexample/notes/2026-11-19-234613-an-ordinary-scalar-vertex-for-every-two-degree-postnikov-class.md) identifies its perfect category with a triangular gluing of the D block and a field. Cyclic homology is additive for this gluing. If D were smooth, that ordinary realization would have finite global dimension. The mixed-complex theorem for split finite-global-dimension algebras then gives zero odd cyclic homology. Also HC₃(E)=0. Hence a nonzero class detected above excludes smoothness.

## The five-site algebra gives one hundred classes

Number the sites by ℤ/5. There are two colors on each step +1 and −1. A pair of equal signs is legal precisely when its colors differ, a pair +− is always legal, and a pair −+ is always forbidden. All paths of length three are zero. A six-step return has three pluses and three minuses: no other even signed displacement in [−6,6] is divisible by five. There is at least one forbidden bond.

For any proper subset of the six cyclic bonds, its graph of neighboring legal bonds breaks up into consecutive runs. The matching complex is the independence complex of that graph, thus the join of the independence complexes of the runs. A single run of one or four bonds has contractible independence complex. Runs of two and three have the reduced homology of S⁰. A run of five gives a single H¹: it has five vertices, six independent pairs and one independent triple, its 1-skeleton is connected and the single 2-simplex has nonzero boundary. These observations exhaust the proper subsets; with six cyclic positions, the only run lists giving H¹ are (5) and (2,2), each of dimension one. For (2,2) the two missing bonds must be opposite.

- For (5) there is one change −+, hence the cyclic sign pattern is +++---. All equal-sign neighbors must have different colors. Fixing one of the two initial colors in each of the two runs gives four colorings once the unique positive run is marked. Its initial site has five choices, giving 20 necklaces.
- For (2,2), a single −+ change would give the previous sign pattern with the opposite missing bond at +−, which is always legal. Hence both opposite missing bonds are −+ changes. Each three-step segment following such a bond consists of a positive run followed by a negative run. Balance requires the two positive run lengths to be 2 and 1, giving one cyclic sign pattern, ++-+--. The four run beginnings have independent colors, and the remaining two colors are forced. Mark the unique positive run of length two. There are five choices for its initial site, giving 80 necklaces.

The distinguished run in each case prevents a nontrivial rotation fixing the sign word, so these are primitive based-arrow necklaces. The matching-sector contribution from primitive six-arrow words is therefore exactly 20+80=100 in the ordinary HC₃, and all one hundred survive in HC₃(D,E). This proves a lower bound on total HC₃ and makes no count of other word lengths or nonprimitive sectors.
