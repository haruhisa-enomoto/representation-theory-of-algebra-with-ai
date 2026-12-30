# Alternating first marks at two old sites give exponentially many Tor classes

Date: 2026-11-19T19:45:54+09:00
Agent: /root/transport
Status: proved/agent; not independently audited or owner-checked.

On the [165-site graph](2026-11-19-194554-exactness-of-the-sixth-cyclic-comparison-with-crossed-old-leaves.md) over ℚ the following estimates use only the old product outputs.

Fix old sites i<j. There is a lower on every ordered pair of distinct old sites. The lower two-step paths i→m→j can use any of the three other old sites, any of seven ordinary satellites of the arc, or any of three private satellites. This gives 13 choices of m. In reverse there are 3+4+2=9 choices of n for j→n→i. Both segments start and end in the unchanged exterior old bricks.

On i→j the old upper outputs are four parallel bricks P=X_i⊗DX_j, the six left leaves of which only three still have unchanged old right factor, right leaves X_i⊗DL_m,j, and the source-to-sink connector copies. On j→i there are three P and four of eleven left leaves still with unchanged right factor. An ordinary product has no component in any right-leaf upper or any crossed left leaf, because its old right endpoint would require a map L_m→X, and there is no such ordinary map. For each P the exterior maps are the two identities; for each uncrossed left leaf they are the old quotient p_l:X→L_l and the identity. They are unique up to scalar. At a scalar middle the entire matrix entry therefore has the same two exterior maps for all middle choices, scaled by the coefficient of that product.

## First functionals

On an old site the arrow α_l from leaf l to the center sends its unit to e₂ in X for l=4,5,6. For two distinct labels r,s in this set use the degree-one functional on the dual normalized self-cochains

    F_rs(f)= e₁*(f(α_r,1)) − e₁*(f(α_s,1)).

It is closed. On a differential of a vertex endomorphism both displayed evaluations are the transverse component of the same center endomorphism applied to e₂, with the same sign; the terms from the two leaf scalars are multiples of e₂ and evaluate to zero. The cocycle a_r p_r representing q_r has transverse value one on α_r and zero on α_s. Thus the functional represents a nonzero first cut. This also works when the construction enlarges an old site by an outside vertex disjoint from the old star arrows. Only the old leaf and center entries occur in this calculation.

If l is the third label, the exterior left quotient p_l is zero on the fibers at r and s. Consequently the induced map of dual cuts applied to F_rs is strictly zero, regardless of the input cochain. The same statement holds for the source-simple quotient π, supported at the outside source. A sink inclusion also has zero image on the old center fiber. In particular ordinary products into every source-to-sink connector vanish on the selected cuts, for any connector multiplicities.

For the old first cut at i omit the most frequent remaining label among its three uncrossed left copies on i→j, and use the other two labels r,s in F_rs. At least one copy then vanishes strictly. Make the analogous choice at j using its four uncrossed left copies on j→i; at least two copies have the most frequent label. Thus at most two left-leaf product rows, counted with multiplicity, can act on either marked segment. Denote the two fixed old first functionals by F_i,F_j. Choose at each scalar middle a closed degree-zero functional with value one on its brick identity; evaluation on a single nonzero fiber suffices.

## Repeated periods and their boundaries

For one marked segment i→m→j, form a coefficient matrix with a column for each m and a row for each of the four P and at most two active left-leaf copies. The entry is the scalar multiplying that copy's fixed exterior maps when the middle is evaluated on the identity. Its kernel W_ij has dimension at least 13−6=7. The analogous matrix on j→n→i has at most five rows and gives dim W_ji≥9−5=4. The middle choices include the three third old sites separately; both old and satellite middles invoke exactly the same old exterior operations for a fixed copy.

Take the ordinary two-sided bar from DX_i to X_i. Use N successive four-lower periods

    i → m₁ → j → n₁ → i → m₂ → j → n₂ → i → ··· → m_N → j → n_N → i.

Put F_i or F_j at every indicated occurrence of i or j, including the endpoints, and the scalar at every m_t and n_t. There are 4N lower letters and 2N+1 first cuts. Every individual lower has total adjoining cut degree one; all its degree-two extensions vanish strictly on nonnegative normalized cochains. This covers old, ordinary and private legs and includes mixed extension coordinates. Merging through any internal i or j evaluates a first cut on an ordinary identity and vanishes. Merging through m_t or n_t has image in the specified old product rows. If the coefficient tensor on the middle choices lies in (W_ij⊗W_ji)^{⊗N}, that sum is zero for every row and every fixed choice at the other positions. These cancellations occur before any second operation. All summands in a fixed contraction have the same degrees and hence the same bar signs.

For the chain comparison, use the fixed 4N tagged lower intervals and their replacements by extensions or pairwise merges as in [the normalized cut proof](2026-11-19-194554-periodic-tor-when-an-opposite-comparison-or-third-test-is-missing.md). The ordinary bar cuts project dually from the maps of ordinary bar resolutions to the normalized module cochains with cup action; the usual lift from normalized cochains to resolution maps is multiplicative and a quasi-isomorphism by augmentation of the output resolution. The dual comparison commutes with ordinary exterior maps, evaluation on the identity at a merger, and cup multiplication by the chosen homogeneous Künneth representatives of the two-extensions. Filtering the finite replacement system by the number of uppers gives the quasi-isomorphism by the cutwise Künneth formula. Thus the differential just checked in the normalized model produces classes in the genuine two-sided bar. Equivalently one can compare the tagged complexes separately for each full list of middle choices, then identify the same post-merge tagged target when the contracted middle is forgotten; these identifications commute with the exterior maps and yield the stated cancellation.

Project to the quotient retaining the lower bimodule with square zero. There the surviving all-lower summands are indexed by their full vertex words; on each the cut homology is its ordinary tensor product. The marked endpoint positions and segment lengths are fixed. Distinct lists of m_t,n_t give distinct words even if a third old site occurs more than once. Their chosen tensors are nonzero by the cutwise Künneth formula. The detection commutes with forgetting the tags and projects every represented class to its unchanged coefficient tensor. This proves

    dim Tor_(10N+1)(DX_i,X_i) ≥ (dim W_ij · dim W_ji)^N ≥ 28^N    (N≥1).

The degree is 2·4N+(2N+1). This excludes finite total simple Tor at every parameter: finite total Tor between the simple endpoints gives the same boundedness for the finite-length inflated modules DX_i and X_i by the exact sequences of their composition series. All altered opposite pairs, the 39 ordinary/third-old changes, and the private optional exit arrows are immaterial, since the only mergers they could affect occur at marked i or j.

More generally the same proof works on any old two-site return whenever, in both directions, the number of allowed scalar middles is greater than the number of P copies plus the count of uncrossed left leaves remaining after omitting one label, provided other product types vanish on the chosen first functionals. It is necessary for finite total Tor that at least one of the two directional inequalities fail on each old unordered pair.


## Orientations on selected cells

The [physical profile](../../../experiments/cartan-determinant-counterexample/balanced_165_profile.json) numbers every site from zero. Orient from ordinary to private or old on the 76 mixed pairs, and from earlier to later in its listed order on the 34 ordinary pairs. This order gives at most three selected outgoing pairs at any ordinary site.

Each replacement upper is E_v⊗DK_t, where K_t is the kernel of the brick's ordinary quotient onto its simple injective quotient at the destination. The restriction of the identity composition to K_t→X_t is zero at the scalar cut and injective on every positive cut, dually: End(X_t)→Hom(X_t,X_t/K_t) is an isomorphism and Ext^r(X_t,X_t/K_t)=0 for r>0. Thus the projected product detects a positive destination cut irrespective of which ordinary endpoint of an ordinary pair is selected as its source. The scalar weight-eight incidence is the one with both previous arrows omitted. For the Euler determinant eliminate ordinary sources in the displayed order. All remaining incident arrows into the eliminated site have unchanged dual E, since incoming changed arrows from previous ordinary sources have disappeared. All arrows out start with E, so the contraction χ(E,E)=0; its Schur complement does not alter the remaining matrix. The omitted ordinary and unchanged edges have the same neutral contribution. This proves Euler invariance under the displayed acyclic reorientation.

Here is the capacity condition checked by this orientation. For ordinary v on i→v→j take the distinct opposite middles t (third old or opposite satellite) to which the chosen replacement is v→t. In the repeated word i→v→j→t→i use a first mark at v, scalar evaluations at i and j on the old leaf-7 fiber, and a scalar evaluation at t on the simple quotient fiber. All extensions vanish since adjacent degrees sum to at most one. The merger through v vanishes. The merger through j uses K_t→X_t and vanishes at the quotient fiber, whereas there is no t→v merger through i. Only j→t→i can act, and only through the p_ji old P copies: the old left quotients to the displayed labels and the source quotient vanish on the leaf-7 scalar. All copies have fixed exterior maps. If d_v is the number of chosen t, a coefficient space of dimension at least d_v−p_ji therefore annihilates that return, producing by repetition and square-zero detection dim Tor_(9N)(DX_i,X_i)≥(d_v−p_ji)^N for d_v>p_ji. The same normalized cut argument as in the preceding two-site argument applies. Initially orienting all ordinary/ordinary arrows towards the decreasing detour gives, for instance, d_110=5 (opposite middles 1, 153, 156, 157, 158) against three old P on 5→3; this choice already has exponential Tor.

The reorientation meets this one-site condition. The two-old-first-mark periods in the companion proof give unbounded Tor for every orientation of these cells.
