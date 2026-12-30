# A single private reverse quotient at negative Euler determinant

Date: 2026-11-19T22:40:07+09:00
Agent: /root/endomorphism (reverse quotient), /root (degree-four operations, projection, and comparison)
Status: proved/agent, using the previously certified finite-field minor. Independent audit deferred.

The [checkerboard source](2026-11-19-222908-a-rational-rank-bound-on-the-checkerboard-comparison.md) has at least [two seventh classes at each private vertex](2026-11-19-223659-two-seventh-cyclic-classes-at-each-private-satellite.md). Change all fifty private sites as follows. The resulting algebra has signed Euler determinant −1 and vanishing relative HC₆ on a nonempty rational open. In its two-stage quotient, the one-upper part of HC₇ has dimension at most five. Projection off the new degree-four letters preserves the *whole* relative HC₇. The dimension of its two-upper part is open.

## The quotient of the private brick

Use the two Kronecker factors at a private v on i→v→j. Let Y=E⊠E, where E is the regular (1,1) Kronecker brick. Let S_bb be the simple at the double sink and B₀ the simple at the double source. The latter is also the common quotient of Y. Replace Q₁⊗DX_i and Q₂⊗DX_i on v→i by H⊗DX_i, with H=Y/S_bb. Use the quotient π:Y→H times the old identity as the product on v→j→i, with nonzero scalar coefficient. Remove the common X_i⊗DB₀ on i→v, retaining both Ī_i⊗DY initials, their two-extensions, and the reverse leaves ending in DK_v on j→v.

The simple S_bb is projective and restriction End(Y)→Hom(S_bb,Y) is an isomorphism. The quotient sequence gives Hom(H,Y)=0 and π*:Extʳ(H,Y)→Extʳ(Y,Y) an isomorphism for each r>0. The new reverse thus tests the two private firsts separately and the private second once. The previous two Q_h tested the firsts separately and each tested the same second. More precisely, each pullback from Q_h has image the ideal of the h-th exterior generator in Ext*(Y,Y). The quotient product through j is the sole operation into a reverse upper. After rescaling by its nonzero coefficient, its two sets of first rows are the former rows. Its second rows are any one of the two old copies. This holds with arbitrary exterior decorations at i.

## The first three strands and the checkerboard bound

In weight eight, at each v remove the second-at-v reverse row with scalar i that duplicates the other reverse row. Remove also the common scalar triangle at that site. It reads the same input, with scalar i,j and second v, because the sole two-extension into the common initial is its pure private test. Hence incoming ranks do not change. The removed scalar upper-pair rows are precisely the two common/Q_h pairs: Q_h→B₀ has one scalar and Q_h→Y none. The earlier comparisons have their same scalar and first tests. The 460 remaining scalar upper-pair rows, all old, retain their earlier fillings. The initial comparisons therefore have ranks 340 and 1270, followed generically by the exact strand 5680 → 6140 → 460.

In weight nine the same argument removes two duplicate second-at-v reverse rows per site, one for each old first at i. Remove also four common-initial triangle rows, with first at i or at the returning old middle j. The first two test the scalar-j, second-v inputs already detected by the surviving reverse H with first at i. The last two test the scalar-i, second-v, first-j inputs independently detected by the two reverse leaf products L₄⊗DK and L₅⊗DK. The equalities follow from the unique two-lower return for each reverse letter and the common initial's pure-private extension. They hold on the full matrix, including all other input sectors. Thus deleting six rows per private site leaves the incoming rank unchanged wherever these products are nonzero.

For the following map the old 1874 marked pairs retain their fillings. At each private site the two surviving initials Ī_i⊗DY against H⊗DX_i give four firsts at v and no scalar at v. Holding either initial and expanding the reverse via j fills both firsts since π* is an isomorphism. The 76 terminal/leaf firsts at the 38 matched terminals retain their separate fillings. The [outgoing comparison](2026-11-19-221905-all-first-marked-reciprocal-upper-pairs-are-boundaries.md) for the old profiles gives the details for the unchanged blocks. In all there are 2150 independent outgoing targets, a decrease of four per private site. The strand is now

    18,510 → 19,747 → 2150.

The rational incoming minor of size 17,592 survives by row-span equality. The [single-reverse replay](../../../results/cartan-determinant-counterexample/2026-11-19-single-reverse-orientation-ranks.md) also computes this rank directly on the new rows. All the rank-open conditions intersect, so the middle homology dimension is at most 19,747−2150−17,592=5. No later differential enters or leaves the one-upper term in degree seven. In degree six exactness follows as in the earlier three-filtration comparison.

## Degree-four compensation with nonzero operations

At each private v add X_i⊗DB₀ on i→v and B₀⊗DX_i on v→i, both in homological degree four. There is a short exact sequence of ordinary private modules

    0 → H → Q₁⊕Q₂ → B₀ → 0.

Indeed H is the image of the two coordinate quotients of Y together, with kernel S_bb, and it is their fiber product over the double-source quotient. Since degrees two and four are both even, every entry of the signed Euler matrix is now exactly as in the original checkerboard. This gives determinant −1 with its existing connector and sink multiplicities.

Use two higher operations on these new letters, taking their positive input actions to be zero. For the initial letter choose the external four-extension on the parallel lower consisting of a nonzero old self-second at i times the private generator ξ∈Ext²(B₀,Y). In a normalized ordinary bar this is a cocycle on two ordinary inputs at i, the lower, and two ordinary inputs at v. Its application to an old second and private second has nonzero scalar residuals: the maps are the old identity and the double-source quotient, which pulls ξ back to the exterior product in Ext²(Y,Y).

For the reverse letter take a normalized ordinary two-cocycle z representing any nonzero old self-second of X_j. On the lower v→j, two ordinary inputs b,b′ at j, and the lower j→i, use the cochain

    (y⊗f, b, b′, x⊗g) ↦ f(z(b,b′)x) · p(y)⊗g,

where p:Y→B₀ is the quotient. Its equation on the interior ordinary interval is precisely the cocycle equation of z, and p is a module map. The operation acts nontrivially, for example on a dual old second at j and a private second exterior cut, since ξp represents the nonzero private self-second. Both cochains are defined on the square-zero positive quotient retaining the ordinary algebra and lowers and pull back to the two-stage source. They vanish on inserting any new output. The Hochschild cocycle equations are therefore the only additional identities for the square-zero extension. Their arities and input degrees give outputs of degree four.

Let K′ be the kernel on relative cyclic complexes of the projection forgetting both high letters. Through degree seven every word in it has exactly one high letter. A high reverse with reciprocal lower needs ordinary cut Ext*(B₀,Y), concentrated in degree two, and has minimum degree eight. A high initial has no reciprocal lower. Two returning lowers likewise cost at least eight. In degree seven the high reverse has no reciprocal scalar upper, since Hom(B₀,Y)=0 for the two ordinary initials there. The high initial has one scalar reciprocal upper, precisely H⊗DX_i: the quotient H→B₀ spans Hom(H,B₀). This is the only kernel coordinate through degree seven at that site, on the ordinary-cut page. Its scalar triangle in degree eight with the high initial held fills it by the low reverse product through j, since Y→H→B₀ is the nonzero quotient. Two high letters have minimum degree nine. Thus H_t(K′)=0 for t≤7, and projection is an isomorphism on relative cyclic homology in this range. Smoothness and finite total simple Tor remain open for this degree-four extension.
