# The ninth simple Tor of the ordered deformations

Date: 2026-11-20T06:53:34+09:00
Agent: /root
Status: proved/agent, unaudited.

Use source rows and compose paths from left to right. Write Tₙ(i,j) for the dimension of the (i,j) summand of the relative simple Tor of the split semisimple vertex algebra S. It counts copies of the j-th projective in degree n of the minimal resolution of the i-th right simple. All ranks below hold over every field.

For the twelve-rule law, its seven additional switches, the twenty-two-rule law and both laws with exchange-invariant first and second radical layers, all ninth Tor groups vanish except T₉(0,1)=96 and T₉(1,1)=288. All groups in higher degrees vanish. Each algebra has global dimension nine. The whole eight-parameter socle deformation of the twelve-rule law, including its geometrically ungradable fibers, has exactly the same simple Betti matrices in every degree as the twelve-rule law.

## The integral complex

Keep all 39 old labels, including the four shortcut labels that become decomposable. In the ordered monomial algebra the increasing composable words give the positive normal basis. The normalized bar complex over S decomposes by the flattened word. Within a word, the cuts at descents are compulsory. A cut at an ascent is optional. The monomial differential deletes optional cuts, with sign (−1)ⁱ for merging blocks i and i+1 counted from zero. For any word with an ascent, insert the cut at its first ascent, with the sign for deleting that cut, if the cut is absent. Set the homotopy to zero when the cut is present. Deletion at the selected ascent gives the identity and all other terms cancel in pairs. The surviving complex before perturbation consists of the strictly decreasing words with all singleton blocks, together with the four vertices in degree zero. Denote its inclusion and projection by i and p, and the cut homotopy by h.

At a deformed point the additional differential δ merges a descending boundary and uses the deformed normal product. Solving for the lifted inclusion i′=i−hδi′ gives the differential pδ(1+hδ)⁻¹i. For completeness, if d₀ is the monomial differential, then d₀h+hd₀=1−ip. From i′=i−hδi′ and (d₀+δ)²=0 one obtains (1+hδ)(d₀+δ)i′=ipδi′, so i′ is a chain map for that differential. The original contraction lifts by the finite perturbation series, with projection p(1+δh)⁻¹ and homotopy h(1+δh)⁻¹. The identities follow by multiplication by 1+hδ and 1+δh. These sums terminate because an ordinary replacement decreases its indicated positive auxiliary weight, and h only cuts words. The program checks every old cubic overlap, including those with one zero branch.

For the eight-parameter law, there is the additional summand δₛ when two inputs are primitive singleton basis elements. Its twenty marked normal outputs comprise eight independently varied products. The twelve-rule grading in the verifier gives each marked output strictly greater weight than its two inputs. All ordinary reductions preserve that grading. In a fixed bar degree the total graded weight is bounded, since there are finitely many normal blocks. At fixed graded weight the ordinary reductions decrease the auxiliary weight. This again makes the series finite. A nonzero coefficient involving a deformation parameter must use a marked transition on a path from a critical word to another critical word. The replay branches at every such transition, even when coefficients might cancel. No marked path reaches the projection, starting from any decreasing word. Thus the equality of differentials is coefficientwise over the polynomial ring in the eight parameters.

The verifier computes the full integer boundary in each endpoint pair, checks its square and performs elimination using only unit pivots. The largest possible decreasing length is nine. In each degree the Betti number is the dimension of the corresponding chain group minus the ranks of its outgoing and incoming differentials. For example the total boundary ranks in degrees 0 to 9 at the twelve-rule point are 0,0,10,42,154,388,600,632,384,128. At the twenty-two-rule point they are 0,0,10,46,170,450,660,680,384,128. The proof makes no assumption of quadraticity of the repaired balanced law.

## Deformations that preserve a filtration

Let an irreducible family with a split, labeled vertex augmentation and fixed Peirce ranks carry a descending, locally split multiplicative filtration. Require the filtration on the special fiber to be the weight filtration of the displayed grading, with constant ranks for all filtered pieces. Filter the normalized bar complex by total weight. At the special fiber the differential preserves the weight exactly. In particular, for a fixed threshold k the complex of total weight at least k and its quotient are complexes of vector bundles in each degree. After specialization the quotient has zero tenth homology. This vanishing persists at the generic point. Hence ninth homology of the truncated subcomplex injects into the full ninth homology there. At specialization the dimension of the ninth homology of the subcomplex can decrease by at most its eighth homology dimension: any rank increase at its tenth boundary is zero since its tenth homology already vanishes. More explicitly, simultaneous rank gains at the two boundaries of a group can sum to at most its old homology dimension. Apply this first in degree ten and then in degree eight.

Consequently the generic ninth Tor in each endpoint pair is bounded below by the largest, over thresholds k, of the special ninth Tor dimension of weight at least k minus the special eighth Tor dimension of weight at least k. The table gives the lower bounds at the two nonzero endpoint pairs with their respective thresholds in parentheses.

| Special fiber and grading | (0,1) | (1,1) |
| --- | ---: | ---: |
| Twelve rules | 96 (13) | 288 (13) |
| Twenty-two rules | 96 (25) | 288 (25) |
| Two balanced layers | 56 (18) | 120 (19) |
| Two balanced layers and four additional leaf products | 48 (20) | 54 (23) |

At the twelve- and twenty-two-rule points these are all the ninth classes. At every displayed point the two exchanged pairs (1,0) and (0,0) have zero ninth homology, an open condition. No generic law preserving the indicated filtration can have exchange-invariant Betti data. A general family of algebra laws need not carry this filtration.

## Arrow losses without a filtration

Let V be the matrix of generic primitive dimensions and let R be the matrix of generic second radical layers. Let Bₙ be the special simple Betti matrices, and write H₂ for the special second radical layer. Suppose the generic data are invariant under the exchange g. The coefficient spaces of the first two differentials of the relative bar complex are fixed. The increase of rank of its degree-two boundary equals the matrix u=B₁−V. The generic second Tor thus has dimension at most B₂−u. Since the kernel of multiplication of pairs of primitive arrows into the second radical layer is a quotient of the minimal relation space, V²−R is at most this second Tor. Explicitly, in a minimal tensor-algebra presentation project a minimal generating space of the ideal to its quadratic part. Its image is the kernel of that multiplication. Also the dimension of the radical square grows by u, and dimensions of the radical cube cannot decrease generically, so R≤H₂+u. When B₁ is already invariant, u is invariant. Taking the two orbitwise minima separately therefore yields the entrywise bound

    V² ≤ min(B₂,gB₂g⁻¹) + min(H₂,gH₂g⁻¹).

For the twelve- and twenty-two-rule laws set a,b equal to the primitive counts from either leaf to 2,3, respectively, d equal to the count from 2 to 3, and f equal to the count from 3 to 2. The two orbit minima at the entries from a leaf to 2 are 1 and 2. Thus bf≤3. The corresponding minima into 3 give ad≤4. The last step in a path ending at 2 gives 102≤43a+143f. Since a≤2 and f≤1, this forces f=1 and b≤3. At least two primitive arrows from each leaf to 3 must disappear. The balanced laws realize precisely b=3. Here “generic” means the generic point of an irreducible family through the special law. Realization of the primitive counts and of the two radical layers leaves the exchange question open.

The [exact calculations](../../../results/cartan-determinant-counterexample/2026-11-20-ordered-radical-layers-and-bar-resolutions.md) specify the rules, weights, complete matrices and replay commands. The [eight-parameter socle family](2026-11-20-062805-a-smooth-four-vertex-algebra-with-only-trivial-geometric-nonnegative-gradings.md) uses the same ordered labels. The [twenty-two-rule construction](2026-11-20-065334-two-residual-second-layer-discrepancies-with-isomorphic-leaf-corners.md) verifies its leaf tables.
