# Divided Frobenius exhibits the filtered circle at every first zero

Date: 2026-12-16T15:19:00+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

A first vanishing quantum integer has a geometric meaning for the [groupoid of the paths](2026-12-16-151722-the-rees-ring-of-quantum-integer-valued-polynomials-is-a-path-groupoid.md). The affine line of endpoints covers another affine line by a power map. On this second line the remaining isotropy forms the **filtered Hilbert additive group**, whose relative classifying stack is the filtered circle. This works also in the inseparable case. There the isotropy is constantly the divided-power group.

We use the polynomial form of the divided Frobenius of Gros, Le Stum and Quirós. The underlying special-case ring isomorphism and compatibility with the diagonal are already in [Twisted divided powers](https://arxiv.org/abs/1711.01907v1), local `references/items/arxiv/1711.01907v1/source/TwistedDividedPowers.tex`, propositions `frobis` and `comdlef`, lines 1835–1855 and 1937–1986. See also [Twisted differential operators and q-crystals](https://arxiv.org/abs/2004.14320v4), local TeX lines 332–354, and [Twisted differential operators of negative level and prismatic crystals](https://arxiv.org/abs/2010.04433v2), local `references/items/arxiv/2010.04433v2/source/Twisted_differential_operators_of_negative_level_and_prismatic_crystals.tex` lines 268–292. Below we give a direct proof by integration in the word basis, keep the two parameters independent and relate the result to descent and the filtration in ARC. No completion or δ-structure is needed.

## 1. Power maps of the groupoids

Write G(a,b) for the affine groupoid of [(1)–(3)](2026-12-16-151722-the-rees-ring-of-quantum-integer-valued-polynomials-is-a-path-groupoid.md#1-a-groupoid-over-the-line), over any commutative ring R. Its source x and target y satisfy

    y=x+b e₁,          y e_i=qⁱ x e_i+b[i+1]_q e_{i+1},         q=1+ab.

For every integer h≥1 there is a groupoid map

    G(a,b) → G(a,b[h]_q)                                                 (1)
         x ↦ x^h,       y ↦ y^h

where the images describe points. On functions, writing U=x^h,V=y^h, it takes the new n-th basis element to

    Φ_n = ∏_{j=0}^{n−1}(V−q^{hj}U) / ((b[h]_q)^n [n]_{q^h}!).             (2)

This quotient is notation for a universal polynomial in the word basis, including when its displayed denominator is zero. It multiplies cohomological weights by h. It is a morphism of the algebraic groupoids, with no assertion of a degree-changing map on ordinary singular cohomology induced by a continuous map.

Here is its integral construction. On functions of arrows define D(e_i)=e_{i−1} for i≥1 and D(1)=0, linearly over R[x]. With a,b indeterminate and over the field of fractions, the arrow algebra is polynomial in y over the polynomials in x. The operator there is b times the Jackson derivative in y. Indeed the factorial expression for e_i follows by successively applying the displayed rule for y, and taking the q-difference cancels the common i−1 factors. The chain rule on a polynomial f(V) then gives

    D f(y^h)=b[h]_q y^{h−1} (∂_{q^h}f)(y^h).

In particular Φ₀=1, and for n positive

    D Φ_n = y^{h−1} Φ_{n−1},           ε Φ_n=0.                           (3)

Both equations are solved at once by multiplying by y^{h−1} and then increasing every basis index by one. This proves integrality without dividing by a single integer. Generically the assignment is a map on pair groupoids by (2). All its identities including preservation of the diagonal

    ΔΦ_n=Σ_{i+j=n}Φ_i⊗Φ_j

hold universally since the rings of composable arrows are free over the source. The same argument proves that the power maps compose by multiplying h, using [hr]_q=[h]_q[r]_{q^h}. At a=q−1,b=1 the successive p-powers on the right use exactly the parameters of negative levels in the above sense. The [ordinary realization](2026-12-16-151423-filling-the-mapping-torus-at-its-homotopy-fixed-points.md#3-all-these-marked-diagrams-occur-over-ordinary-finite-algebras) gives the corresponding extension differentials at every level.

## 2. The first vanishing integer

Assume b is a unit, h>1, [h]_q=0 and all [j]_q for 1≤j<h are units. Then q^h=1. In particular the target of (1) is G(a,0) on the U-line. Its two endpoints agree. It is the group H_{aU} with coordinate algebra free on w_n over R[U], with the multiplication of the scaled binomials

    w_n=(aU)^n binom(T,n),                  Δw_n=Σ_{i+j=n} w_i⊗w_j.         (4)

This means base change of the ordinary Rees Hopf algebra of integer-valued polynomials along the assignment of its variable to aU. In particular it uses the free basis even if a=0. The identification follows by putting q=1 in the multiplication formula. This is the [filtered Hilbert additive group](2026-12-16-151722-the-rees-ring-of-quantum-integer-valued-polynomials-is-a-path-groupoid.md#2-the-parameter-of-the-filtration-is-the-first-endpoint) on that line.

Moreover **G(a,b) is precisely the pullback groupoid** along x↦U=x^h. The map on functions of arrows is

    R[x,y]/(y^h−x^h) ⊗_{R[U]} O(H_{aU})  →  O(G(a,b)),
                            w_n ↦ Φ_n,         U ↦ x^h.                    (5)

Indeed V=U by the target relation in (1). To see that (5) is an isomorphism, filter on the right by the e index. By (3) the coefficient of the highest index e_{hn} in Φ_n is

    b^{n(h−1)} ∏_{r=0}^{n−1} ∏_{j=1}^{h−1} [rh+j]_q
            = (b^{h−1}[h−1]_q!)^n.

This is a unit. For 0≤i<h, multiplication by y^i increases that index by i with leading coefficient bⁱ[i]_q!, again a unit. The resulting triangular basis is (5). Compatibility with composition is already part of (1). The cover R[U]→R[x] is finite free and faithfully flat. Therefore the quotient stack for descent in this groupoid is the relative classifying stack of H_{aU}. Indeed (5) presents the Čech pullback of the one-object groupoid over the U-line, and its objects lift after the indicated faithfully flat cover. This is the filtered circle with parameter aU, pulled back in its filtration coordinate. The comparison respects the grading with U of weight h.

On normalized descent the class w₁ gives the surviving odd form. In fact (3) shows its image Φ₁ has e₁ coefficient x^{h−1}. Thus on the two-column complex of the ARC extension

    U ↦ t^h,                  w₁ ↦ c t^{h−1}.

The inclusion of the closed subalgebra generated by these classes is a quasi-isomorphism. Its even generator is central since q^h=1, the odd one has square zero, and all other weights have invertible differential b[n]_q. This is the same calculation as the ordinary cohomology of a divided difference at a root of unity. The groupoid explains the whole ring of composable paths behind the two generators.

## 3. The arithmetic of the loops

For q=1 in characteristic p take h=p, b=1, a=0. The endpoint relation is (y−x)^p=0. The group H₀ is the additive divided-power group, and the first class of its coordinate ring pulls back to the integral polynomial (y^p−x^p)/p written in divided powers, then reduced modulo p. Thus (5) is effective even though the ordinary derivative of x^p is zero.

For q a nontrivial root in a field of characteristic p use its order h. Then b,a are units. Off x=0 the group in (4) is the group of p-adic integers in the following algebraic sense. Its functions are the locally constant k-valued functions on ℤ_p with coproduct given by addition. To see this, the ordinary binomials binom(T,i) for i<p^r give a basis of the functions on ℤ/p^r. They factor through that finite quotient by expansion of (1+t)^{p^r}, and their evaluation on 0,…,p^r−1 is triangular with diagonal one. The coproduct follows by binomial addition. At x=0 the same integral group degenerates to divided powers.

Accordingly off x=0 the path groupoid is the action by step count

    lim_r ℤ/(h p^r)   acting on   𝔾_m by x↦q^N x.

The first component N modulo h specifies the endpoint and the p-adic component specifies the arrow of H_{aU}. The two coordinates are independent by the Chinese remainder theorem. To check the normalization, at N successive second-section steps the pullback of e_i is (a x)^i q^{i(i−1)/2}G(N,i). By (2) the pullback of Φ_n is (a x^h)^n (q^h)^{n(n−1)/2}G_{q^h}(N,n), hence exactly (a x^h)^n binom(N,n). Both identities are polynomial by (3). This recovers the finite and p-adic coordinates of [Harman and Hopkins' field points](https://arxiv.org/abs/1601.06110v1), local `references/items/arxiv/1601.06110v1/source/main.tex` lines 706–715 and 733–763, and also describes their composition and degeneration. Their coordinate for the higher digits uses the quotient of the count after removing its residue modulo h, so one changes coordinates by N=h⌊N/h⌋+(N mod h).

There are therefore two independent pieces at a first zero, the finite return of an endpoint and the remaining filtered circle. The latter survives even over a finite field. It accounts for the higher digits responsible for the [ordinary finiteness obstruction on the path fibre](2026-12-16-150741-a-finite-algebra-realizes-the-gluing-space-even-when-it-cannot-realize-its-paths.md). At the exceptional contraction q=0 the corresponding groupoid is simply the pair groupoid of the line. There is no residual isotropy.
