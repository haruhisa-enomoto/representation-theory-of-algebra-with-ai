# Exponential simple Tor through five distinct old sites

Date: 2026-11-19T23:23:07+09:00
Agent: /root (cycle construction and directed graphs), /root/transport (bar representatives and bounds)
Status: proved/agent over ℚ, unaudited.

Let R be the winning relabeled model with the three-quotient initial completion induced over R₀, including its reverse quartics, and all the proposed old diagonal socles of degrees seven, eight and nine. Write B for its degree-zero algebra and E for its split semisimple quotient. For every n≥1, put r=2·9⁴=13,122. Then

    dim Tor^R_(25n)(E,E)   ≥ (5/4) rⁿ,
    dim Tor^R_(25n+1)(E,E) ≥ (5/2) rⁿ.

These estimates hold for every choice of the allowed coefficients. They remain true on adjoining further simple diagonal outputs of positive degrees at most 21, provided the operations with old outputs on the original letters are preserved. In particular R cannot have finite total simple Tor.

## Two lowers with a first mark at their initial site

Fix 3≤m≤5 and distinct old sites a₀<a₁<⋯<aₘ₋₁. Repeat the directed cycle on these sites in ascending order, with its single decreasing closing arc. In place of each arc x→y use the two actual degree-one lowers x→v→y. Let D_xy be the set of ordinary or private satellites belonging to that directed arc. Its cardinality is ten in the increasing direction (seven ordinary, three private) and six in the decreasing direction (four ordinary, two private). No third old site is used as a middle. At v, fix a degree-zero cycle in the ordinary cut evaluating the middle brick identity to one. Evaluation on any one occupied one-dimensional coordinate suffices.

Let X_x be the framed old brick at x. At each x take the two-dimensional space F_x in the linear dual of the normalized degree-one self-cochains of X_x. For r,s among 4,5,6, its representatives are spanned by

    F_rs(f) = e₁*(f(α_r,1)) − e₁*(f(α_s,1)),

where X_x(α_l) sends the leaf unit to e₂ at the center. In the coboundary of a vertex endomorphism the two transverse e₁-components coincide, so each F_rs is a cycle. The evaluations of F₄₆,F₅₆ on the transverse old classes q₄,q₅ are the identity matrix. For a quotient p_l from X_x to the simple at leaf l, the image of F_x in the changed cut has rank at most one **on these chains**. Indeed only the evaluation at α_l can survive precomposition with p_l. The outside-source quotient annihilates the three evaluations.

Define T_xy⊂F_x⊗ℚ[D_xy] to consist of sums annihilated by merging the two lowers through v, with the old x-cut included. For each parallel brick output P the exterior maps are the identities. Its coefficient row on the middles imposes at most two equations, one for each of the two first coordinates. Each uncrossed left leaf output uses p_l and the identity at the other end, imposing at most one equation. The right leaves and crossed left leaves have no ordinary product because the required old leaf-to-brick homomorphism is zero. The old source-to-sink outputs vanish on F_x by the outside-source quotient. These are all the old outputs of the indicated merge. Every nonzero output just described carries the old y endpoint identically. Thus the vanishing in T_xy is independent of the cut at y, including a first mark there. With four brick copies and three uncrossed left copies on an increasing arc, and three brick copies and four uncrossed left copies on a decreasing arc, this gives

    dim T_xy ≥ 2·10 − 2·4 − 3 = 9     (x<y),
    dim T_xy ≥ 2·6  − 2·3 − 4 = 2     (x>y).

The estimate counts physical copies and permits repeated uncrossed labels. The signs in a fixed merge are common to all choices of v and to both first coordinates. The representative and exterior maps here are those of the [old first-mark calculation](../../../threads/cartan-determinant-counterexample/notes/2026-11-19-194554-alternating-first-marks-at-two-old-sites-force-unbounded-tor.md).

## The open bar and all diagonal operations

Use the two-sided bar with inflated modules D_kX_a on the right and X_a on the left, rooted at any one of the m old sites a. Concatenate n copies of the cycle. Place a first mark at the start of every two-lower segment, including the initial endpoint at a. The terminal endpoint, also a, has its own scalar on the identity of X_a. The endpoints are distinct positions in this open bar. On the mn segments take the tensor product of their indicated T_xy spaces. Every summand has 2mn suspended degree-two lowers and mn ordinary degree-one inputs. Its total degree is 5mn. There is also a separate degree-5mn+1 construction, in which the final scalar is replaced by an independent F_a.

The ordinary cut differentials vanish. A merge through an internal marked old site is zero since it evaluates an identity on a first cut. The merges through scalar middles cancel in each T_xy while the other factors are held fixed. Each single lower sees at most one adjoining ordinary input, which is insufficient for its two-extension. The high initial operation needs a second at the old exterior and a second at the private exterior. The reverse quartic operation needs a second at the old interior of a two-lower interval. These components vanish on the chosen representatives. The right-module actions introduced by induction over R₀ require a high initial input. In the strict pullback presentation the initial creation on pure lowers retains the same four-extension lifted through the joint kernel. Thus the full right completion adds no other face on these all-lower chains.

A nonzero operation into a simple diagonal bimodule must begin and end at the same component site, even if its outer ordinary cuts are split. Among any 2m successive lower steps, the m marked old sites are distinct in cyclic order and the m directed arc labels are distinct. A physical satellite belongs to just one of these directed arcs. Consequently a positive-length interval of lowers with equal endpoint sites contains at least 2m lowers, whether it starts at an old site or at a satellite. In any such interval at least m−1 old sites are **strictly interior**. Their degree-one ordinary inputs cannot be lost by splitting the two boundary cuts. Thus its suspended input degree is at least

    2·(2m)+(m−1) = 5m−1.

A bar component with output in homological degree h requires suspended input degree h+2, since the output is suspended and the coderivation lowers degree by one. Hence an operation producing a diagonal output of degree h≤5m−4 vanishes. An interval with no lower contains at most one ordinary input and also cannot contribute. This applies to arbitrary cocycles of the stated degrees and diagonal support, including all 1,200 socle positions. It works with either of the two endpoint decorations, which never reduce the interior lower bound.

For the genuine bar comparison in this argument one can work with tagged physical lower intervals and the normalized ordinary two-sided bar cuts of their exterior factors. The comparison with cuts between resolutions commutes with ordinary exterior maps, evaluation at the scalar middle, and the cup action of the normalized extension representatives. Filter the finite system of replacements for fixed length by replacements and apply cutwise Künneth on the associated graded, as in the [normalized comparison](../../../threads/cartan-determinant-counterexample/notes/2026-11-19-194554-periodic-tor-when-an-opposite-comparison-or-third-test-is-missing.md). The new diagonal faces vanish on these chains by support and suspended degree, irrespective of which normalized cochain defines them. For the socle cocycles pulled back from the square-zero lower quotient this is also direct on that quotient. The coefficient modules are inflated, so their only endpoint actions are ordinary ones already included in the end cuts.

## Independence and simple endpoints

Project to B with the lower bimodules square-zero, killing the uppers, induced letters and socles. The normalized bar there decomposes over ordered physical lower words. For each word its homology is the tensor product of the ordinary homologies of its cuts, since the lower bimodules are external tensors and the field is ℚ. At the fixed old positions F_x injects into ordinary cut homology, and each chosen satellite scalar and the terminal scalar are nonzero. Distinct expanded middle lists give distinct open words. The resulting map on the tensor product of the T_xy is injective, being the tensor product of their inclusions into the first-coordinate and middle-choice spaces followed by these cutwise inclusions. The additional final first also injects with its two independent coordinates. The original cycles therefore give actual Tor classes in both degrees.

Set r_m=2·9^(m−1). For any starting old site a of this cycle we have

    dim Tor^R_(5mn)(D_kX_a,X_a)   ≥ r_mⁿ,
    dim Tor^R_(5mn+1)(D_kX_a,X_a) ≥ 2r_mⁿ.

Three sites already give r₃=162 with all diagonal output degrees through eleven allowed. On the full cycle 0→1→2→3→4→0, r₅=13,122 and the cutoff is 21.

Let E_a be the sum, once each, of the ordinary simples at the old site a, viewed on the respective sides. Every composition multiplicity in X_a and its dual is at most two, the largest fiber dimension. Successive long exact Tor sequences at a fixed degree t give

    dim Tor^R_t(D_kX_a,X_a) ≤ 4 dim Tor^R_t(E_a,E_a).

The five rooted versions of the full cycle use disjoint summands of Tor^R_t(E,E). Their sum gives the two asserted bounds. In particular some fixed pair of simples has unbounded Tor along a subsequence, without requiring the same pair to realize the estimates in every degree.

## How many old arcs must change

For each ordered old pair x,y keep an arc in a directed graph when the corresponding protected space T_xy of two-lower paths is nonzero. Consider repairs for which the segment cancellations survive on those spaces and no additional off-diagonal operation acts across a join or on a longer interval of these inputs. Allow arbitrary diagonal simple outputs in degrees at most eleven. On any directed cycle with m≥3 distinct sites, the proof above gives at least one class in Tor in degree 5mn for every n. This uses the bound 5m−4≥11 and remains true when the cycle has more than one descending arc.

A directed graph on five vertices with no such cycle has at most twelve arcs. Every arc internal to a strongly connected component lies on a simple directed cycle, so its reverse must occur. The underlying connected undirected graph of that component is a tree because an undirected cycle in a bidirected graph gives a directed cycle of the same length. Thus a component of size s has 2(s−1) arcs. Between components of sizes s,t there are at most st arcs by acyclicity of the component order. The total is at most ten plus the sum of 2(s−1)−s(s−1)/2 over components. For sizes 1 through 5 these excesses are 0,1,1,0,−2. At most two positive excesses can occur, and components of sizes 2,2,1 attain twelve arcs with all cross edges directed along their order. Starting with all twenty ordered pairs, at least eight must therefore lose their protected space under this restricted kind of repair.
