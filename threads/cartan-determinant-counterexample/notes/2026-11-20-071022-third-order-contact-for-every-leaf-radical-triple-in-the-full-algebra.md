# Scheme-theoretic order at least three for the full leaf-0 radical cube

Date: 2026-11-20T07:10:22+09:00
Agent: /root/transport and /root
Status: proved/agent, unaudited.

Status: proved/agent, over every field, with exact integral coefficient identities. Let A be the 39-rule smooth law with the four cubic tails in the [balanced construction](2026-11-20-065334-a-smooth-four-vertex-algebra-with-two-exchange-invariant-radical-layers.md). In every flat augmented vertex deformation over a commutative local Artin k-algebra with maximal ideal m satisfying m³=0 and residue field k, the leaf-0 augmentation kernel has zero cube. In particular, along any formal one-parameter family specializing to A the cube lies in t³ times the algebra. Whether order three can occur is open. The factorization through the 400 pair products is due to /root.

Take lifts of the arrows and the resulting normal basis as in the [first-derivative calculation](2026-11-20-070236-the-universal-first-derivative-of-the-leaf-radical-cube.md). First consider k[t]/(t³), and write the correction on the descending relation r as tα_r+t²β_r. For positive normal leaf words x,y, decompose their binary product in lifted normal coordinates as

    P(x,y) + t L(x,y) + t² [Q(x,y) + Dβ(x,y)].

Here P denotes the old product, L the sum over a single α insertion, and Q the sum over two successive α insertions along the old reductions. Dβ is the linear single-insertion expression with β in place of α. The linearized diamonds on α have 23,223 nonzero scalar equations with 13,974 unit pivots. Substitution in L leaves 26 nonzero pair arrays among the 400 possible. The four nonzero old pair products are x₀ y with x₀=(6,21) and y=(17,19),(17,20),(18,19),(18,20). Their four outputs are distinct.

Expanding (xy)z gives the part quadratic in the first-order parameters,

    Q(P(x,y),z) + L(L(x,y),z) + P(Q(x,y),z).

Pair operations are extended linearly over the displayed coefficient polynomials. The first summand needs Q only on the 80 pairs with one of the four old outputs in the left slot. The last summand needs just the x₀-coordinate of Q(x,y), since P vanishes on every other left factor. The replay stores these data and multiplies the two linear polynomials of the middle term in commuting variables over the integers. This avoids computing a full two-substitution expansion separately for each triple.

The uneliminated β part is Dβ(P(x,y),z)+P(Dβ(x,y),z). On all 8,000 triples the replay checks that these expressions vanish except for the same sixteen triples and unit coefficients as in the [first-derivative calculation](2026-11-20-070236-the-universal-first-derivative-of-the-leaf-radical-cube.md). On exactly those sixteen triples the quadratic α part above is nonzero before the remaining order-two equations are used. Over their normal output coordinates it has 48 monomials in total. Each surviving β coefficient is β((u,s),21) with u=25,26 and s=19,20. The two-branch reduction of (u,s,17) in coordinate 25 determines that coefficient as Q_right−Q_left, by its known unit linear equation. Substituting these four identities kills all 48 remaining monomials. No further second-order assumptions and no divisions by nonunits occur. Direct two-insertion reduction gives identical raw coefficients on all 43 triples consisting of the sixteen displayed triples and the twenty-seven triples in the span of (6,22),(6,23),(6,24).

For a general local Artin base as above, choose a k-linear section of m/m² into m. In each relation coefficient separate its correction into α in this section and β in m². The first-order linear identities hold in the section itself. All products of such α entries land in m², and all products of an element of m with a β entry are zero. The same integral polynomial substitutions therefore apply. The twenty positive basis words span the leaf augmentation kernel over the base, so their 8,000 triple identities prove the assertion. In the local ring of the framed augmented law scheme, apply it to the universal family modulo the cube of the maximal ideal. Every leaf-cube coordinate belongs to that cube of the maximal ideal.

The [exact replays](../../../results/cartan-determinant-counterexample/2026-11-20-cubic-leaf-contact-and-smooth-isomorphic-corners.md) check the polynomial identities. In particular the [64-dimensional subalgebra pencil](2026-11-20-070236-an-exchange-pencil-for-the-leaf-corners-and-their-common-annihilating-spaces.md) cannot extend to a full flat family even modulo t³ under an unramified parameter change. On an affine line each triple product in fixed coordinates is a polynomial of degree at most two in the line parameter. Its third-order vanishing forces it to vanish identically. Thus every full augmented law pencil through the repaired point keeps the first corner radical cube zero. An exchange-stable line through that point could not contain its exchange, whose first corner radical cube has dimension four.
