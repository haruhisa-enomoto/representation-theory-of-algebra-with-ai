# A radical-square-zero complement forces a truncated corner to have length at most three

Date: 2026-12-03T04:07:40+09:00
Agent: /root/wild (stable maps and trace), /root (base change and integration)
Status: proved/agent, without independent audit or owner check.

Let A be split basic and finite dimensional, e primitive, O=eAe≅k[x]/(x^l) and H=A/AeA. If the radical of H has square zero and A has finite global dimension, then l≤3. No restrictions on the number of complementary vertices, the arrow multiplicities, an action on the labels, or the crossing dimensions are needed. In fact for l≥4 the element x survives in A/[A,A].

## A cyclic functional on maps factoring through free modules

For a finite O-module V and an endomorphism g of V factoring through a finite free O-module, choose g=vu with u:V→O^r, v:O^r→V. Set

    α_V(g) = coefficient of x in tr_O(uv).

Here tr_O is the ordinary matrix trace on free O-modules. For l≥3 this number is independent of factorization. Indeed write V=⊕_{j=1}^l S_j^{m_j} with S_j=O/(x^j). On an individual string, maps out to O land in x^(l−j)O, and the forward product obtained by rotating the two factors around the string is the reduction of the reverse scalar product modulo x^j. This gives the coordinate formula

    α_V(g) = Σ_{j≥2} [x] tr(g_jj).

A length-one string contributes nothing to the free trace since l−1≥2. Also each diagonal block g_jj for 2≤j≤l−2 is divisible by x². Consequently the displayed sum can start at any index between 2 and l−1. Factorization shows α is independent of the chosen coordinates and invariant under conjugation. It also gives

    α_V(h a) = α_W(a h)

for a:V→W arbitrary and h:W→V factoring through free O: writing h=vu, both sides use the same free trace of u a v.

## Two opposite stable maps

Suppose l≥4 and a:V→W, b:W→V have both ba and ab factoring through free O. Then

    α_V(ba) = α_W(ab).                                              (1)

Write Δ for the difference. Replacing either arrow by another representative of its stable class preserves Δ by the cyclic identity just proved. Simultaneous independent O-basis changes in V,W preserve it as well. Dropping free summands preserves Δ: the components to and from them factor through free, so first replace these components of each arrow by zero. Under direct sum of pairs Δ is additive.

In the stable category of O, the two maps form an actual two-periodic complex. Its projective strings have disappeared. Cancel every isomorphism component between equal-length nonprojective strings. Concretely, elementary row and column operations turn such a component of one differential into a direct identity block with zero entries beside and below it. Both composites vanish stably, hence the corresponding row and column of the opposite differential vanish stably. This splits an identity/zero contractible complex. The basis operations on nonprojective sums lift to O-module automorphisms: elementary additions and permutations lift directly, and a stable unit on S_j has nonzero constant and lifts to a unit in k[x]/x^j. Stable-zero off-blocks can be represented by zero by the previous paragraph. The isolated identity/zero pair has Δ=0. The operation decreases the total number of strings, so it terminates with a representative pair on smaller modules having **zero constant matrices on all equal-length diagonal blocks**. The two composites still factor through free O. We now compute Δ on this pair.

Label the two sites by ε=+ and − and use d^+=a, d^−=b. On an individual block S_j→S_i the map is a polynomial divisible by x^max(i−j,0), interpreted in S_i. Write C_j^ε for the coefficient of x in d^ε from length j to j+1, and B_j^ε for the constant term from length j to j−1; these are rectangular multiplicity-space matrices. In d^(−ε)d^ε on length 2, the coefficient of x is zero because this component factors through O and l−2≥2. Only intermediate lengths 1 and 3 can contribute: length 2 has both constant blocks zero and a longer detour has valuation ≥2. It follows that

    T^ε = B_3^(−ε) C_2^ε = −C_1^(−ε) B_2^ε.                          (2)

In the component of that composite from length 1 to 3 the coefficient of x² is zero: any factor through O is divisible by x^(l−1), hence gives zero on S_3. The only possible contribution is through length 2. The diagonal constants at lengths 1 and 3 vanish, and passage through length ≥4 contributes degree ≥3. Thus

    C_2^ε C_1^(−ε) = 0,                                              (3)

using the composite starting at site −ε. Combining (2) and (3) gives (T^ε)²=0 for each ε separately. In particular tr T^ε=0 in any characteristic.

Finally compute α_V(ba) and α_W(ab) by the coordinate formula starting at length 3, which is allowed for l≥4. Contributions involving lengths ≥3 on both sides cancel in the difference by ordinary cyclicity of the leading product traces: for j,i≥3, both cyclic orders have the same coefficient of x since reduction modulo either string length discards no term of that degree. Contributions involving a length below 3 on the other side vanish when the length difference is ≥2. The only surviving pair of lengths is 2 and 3, giving Δ=±(tr T^+−tr T^−) by rectangular trace cyclicity. Both terms vanish. This proves (1).

## Application to the ordinary algebra

For each complementary primitive f_i let V_i=eAf_i, viewed as a left O-module, and let D_ij=f_iAeAf_j. Use the right action of A on eA, so an element of f_iAf_j gives an O-linear map V_i→V_j. An element d∈D_ii acts through a finite free O-module by its product expression.

Define a k-linear functional on A by zero on off-diagonal Peirce blocks, by [x] on O, and on each D_ii by d↦α_(V_i)(right multiplication by d). Extend these last functionals arbitrarily on a complement inside each f_iAf_i. This functional annihilates every commutator. It suffices to compare the two orders of a pair of composable elements going around a two-site cycle, allowing both sites equal. For a pair through e, right multiplication on O gives the reverse product as an ordinary scalar and the forward map on V_i factors through that O, so this is exactly the defining trace identity. The e,e case uses commutativity of O. At two distinct complementary vertices both factors map into rad H, so their two products belong to D at the respective sites. Apply (1) on V_i,V_j. At the same complementary vertex subtract the scalar component from each element before taking the commutator, which is possible since A is split basic. The two radical products again map to zero in H; use (1) with two copies of V_i. Thus the claim also permits loops in the square-zero quotient. The functional evaluates to one on x.

If A had finite global dimension, every radical element would vanish modulo commutators. Indeed the Hattori–Stallings trace of left multiplication by such an element on the regular right A-module is its class in A/[A,A]. The map preserves the radical filtration and is zero on every successive quotient. Additivity of trace on these perfect modules gives zero (use lifts to finite projective resolutions and the horseshoe construction). This contradiction proves l≤3.

In particular a split three-site realization with a pair of conjugate complementary vertices and two arrows in each direction is impossible for l=5, even before prescribing the crossings 16 and 18. More generally the [localization bound](2026-12-03-035412-connes-differentials-at-a-truncated-corner.md) l≥t²+1 for t arrows in each direction gives t=1 in this setup; the separate two-cycle obstruction then excludes the desired opposite signs. No finite-global-dimension candidate survives to a higher dimension. The Auslander algebra of k[x]/(x³) with e at its free summand illustrates the length-three boundary: its complementary quotient is the stable Auslander algebra, with one arrow between the two nonprojective strings in each direction and zero radical square.

The proof also works if O=eAe is arbitrary and merely **surjects** onto R=k[x]/(x^l), with l≥4. Replace every V_i by R⊗_O eAf_i and the module at the e site by R⊗_O O=R. Tensoring sends the factorizations of all returns through finite free O to factorizations through finite free R; exactness is unnecessary. On O take [x] after projection to R, which kills its internal commutators. Between e and the other sites, the reverse multiplication on R is multiplication by the image of the ordinary reverse product, so the same trace comparison applies. A lift of x in rad O exists for a surjection of finite-dimensional algebras, and belongs to rad A since rad(eAe)=e(rad A)e. This gives the same contradiction. Here e may be any idempotent orthogonal to the selected complementary primitive vertices, even if O has several simples.
