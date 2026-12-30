# A finite flat quiver Grassmannian for the poles and an integral family of ARC comparison bricks

Date: 2026-12-16T16:16:34+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

The fixed point equations in [the scalar cotangent chart](2026-12-16-161419-two-grassmannians-in-the-fibre-of-the-cascade-at-a-delay.md) separate the poles from the zeros. We solve the resulting finiteness problem for poles of arbitrary degree, including all nonzero cotangent directions. Every solution gives a genuine brick with no zeros on the multiplicative group. Their compactification is a quiver Grassmannian of degree binom(2n+1,n) over ℤ. Its entire ring has a basis of monomials independent of the characteristic. **The degree counts the boundary too.**

## 1. The pole equation

Use state dimension n≥1 and the notation p,q,h,ℓ,M,N,κ of the factorization. We are in the scalar chart where W and both doubles are minimal and invertible. Equality of transfers is necessary and sufficient for the comparison with root map 1, and the state isomorphism is unique, by the cyclic basis. Monic denominators agree before any cancellation. Thus

    q(u) ℓ(u) = q(u²)−u M(u²),          ℓ(u)=κ q(u)−u M(u).

Pass to z=1/u and set Q(z)=zⁿq(1/z), S(z)=zⁿℓ(1/z). We obtain a closed system just on the poles and one scalar,

    Q(0)=S(0)=1,         deg Q, deg S ≤ n,
    Q(z) S(z) = (1−κ z) Q(z²) + z S(z²).                                  (1)

Conversely its top coefficient gives ℓ(0)=κ q(0), so M exists. The relation in (1) imposes the full denominator equality. We will prove κ must always be a unit.

Every solution of (1) then gives an actual fixed point. Take

    p=κ⁻¹,            h=1,            N=0.

Indeed the numerator condition is p(u²)−u N(u²)=p h, and the recovery equation q h=p t+N ℓ holds with t=κ q. The constant unit numerators guarantee all minimality and invertibility conditions. These solutions are exactly the points of this chart with constant p and N=0, since then h=κ p by the same recovery equation and comparison forces κ p=1. The core scalar representation is a brick on each field fibre. Any endomorphism is determined by its scalar at the root since the states are reached by the successive columns dⁱc. The same construction works over a general commutative base using the companion basis and the free pole polynomials. In particular it defines families on the ordinary pinned comparison algebra.

Increasing n by one without changing Q,S,κ is insertion. It multiplies q,ℓ,M by u, and preserves constant p,h and N=0. Equivalently this follows from the transfer identities of [the insertion calculation](2026-12-16-092511-the-cotangent-bundle-of-based-rational-maps-and-the-two-doublings.md#3-insertion-as-extension-by-zero-on-two-normal-directions). The solution Q=S=1, κ=1 is the pure delay. Orthogonality of all insertions is an additional question. It is not automatic, as seen for [the Gaussian solution](2026-12-16-102547-a-gaussian-ray-of-orthogonal-circles-and-directional-odd-prime-returns.md).

## 2. The projective scheme

Let Q,S now have constant terms A,B respectively, not fixed. In ℙⁿ_Q × ℙ^{n+1}_{S,κ} impose the 2n+1 bilinear equations of positive powers z¹ through z^{2n+1} in

    Q(z) S(z) = (B−κ z) Q(z²) + A z S(z²).                                (2)

The constant identity is automatic. Call the resulting projective scheme Zₙ. It is also the quiver Grassmannian for the Kronecker quiver with 2n+1 arrows. The representation has dimensions (n+1,n+2). View each bilinear equation as a linear map on Q to the dual of the second coordinate space. A subrepresentation of dimensions (1,n+1) is a line in the first space and a hyperplane in the target containing all its images. Its incidence equations are exactly (2), over ℤ.

**Theorem.** Zₙ is finite flat over ℤ. The coordinate κ never vanishes. Set it equal to 1 on the projective scheme, writing s₀,…,sₙ for the scaled coefficients Sᵢ/κ. The ordinary monomials of total degree ≤n in these n+1 coordinates form an integral basis of the ring of Zₙ. The scheme of (1) is the open s₀ invertible, with original parameter 1/s₀. The geometric boundary points are exactly

    A=B=0,         κ=1,         S(z)=−z Q(z²)/Q(z),                         (3)

where Q is taken up to scale, 1≤deg Q≤n−1, Q(0)=0 and Q(z) divides z Q(z²).

**Proof.** Work first on geometric points. When A=0 and B≠0 the two sides of (2) have distinct orders at zero. If both vanish then κ must be nonzero and (3) follows. Its possibilities are finite, since every nonzero root of Q has all its successive squares in the same finite set of roots. There are only finitely many solutions to the corresponding bounded list of preperiodicity equations, also in characteristic two.

For A≠0 set A=1. If B=0 then κ cannot be zero, by the order at zero. Scale to κ=1 and put S=−z T, with T(0)=1 by (2). Then

    Q T = Q(z²) + z² T(z²) = P(z²),             P=Q+zT.

This is impossible. If deg T < deg P then deg Q ≤ deg P, so the product has degree <2 deg P. Otherwise Q=P−zT has degree 1+deg T and the product has degree >2 deg P.

Thus A and B are simultaneously nonzero or simultaneously zero. In the first case normalize both to 1. If κ=0, the right side of (1) has degree max(2 deg Q, 1+2 deg S), always larger than deg Q+deg S. This proves the claim about κ. It proves also that κ is a unit in (1) over arbitrary base rings.

The projective scheme lies in the affine chart κ≠0 in the **second** factor. Its image there in each field fibre is finite by properness. Fixing S,κ, the first coordinates are a projective linear space cut out by (2). This space is finite at B=0 by (3) and otherwise lies in the affine chart A≠0, hence has dimension at most zero. Thus Zₙ is quasi-finite and proper, hence finite over ℤ.

Over each field the 2n+1 equations have the expected codimension on the smooth product of dimension 2n+1. They are a regular sequence locally at their zeros. The same holds integrally with each residue prime added to the sequence, so multiplication by that prime on the integral intersection is injective, by the regular sequence criterion in regular local rings. This proves flatness. Twist the Koszul resolution by 𝒪(0,n). Every term at step j>0 is a sum of

    𝒪(−j,n−j).

For 1≤j≤n the first factor has no cohomology. For n<j≤2n+1 the second factor has none. Consequently sections of 𝒪(0,n) on the product map isomorphically to the sections on Zₙ. Dividing by κⁿ gives the stated basis. In particular the rank is binom(2n+1,n). The open and boundary assertions follow from the geometric tests, without asserting reducedness on the boundary.

There is a determinantal presentation in the n+1 coordinates. With κ=1 take the (2n+1) by (n+1) matrix of (2) in the coefficients of Q. Impose its maximal minors. Every geometric point of this determinantal scheme has rank exactly n, because the projective kernel is a nonempty finite linear space. On the open of any nonzero n-row minor, solve for n coordinates in terms of the remaining one. The remaining equations on that line are exactly the maximal minors up to units and combinations. This proves the presentation scheme-theoretically.

## 3. Exact pole degrees

Back in (1), call d the maximum of the two degrees. There is a decomposition into **open and closed** subschemes for d=0,…,n. Indeed at the top we have

    Sₙ = κ Qₙ,               Qₙ(Sₙ−1)=0,

so Sₙ is idempotent. On the branch with Sₙ=0 the two polynomials have the smaller degree bound and the identical equation. On the other branch Sₙ=1 and Qₙ=κ⁻¹. Repeat. This is a decomposition over ℤ with scheme multiplicities. The primitive pole data in degree d can be used with any number of additional delays.

* At d=0 there is just κ=1. At d=1 we have Q=1+κ⁻¹ z, S=1+z and κ²=−1. This recovers the Gaussian ray.
* At d=2 we have a finite free scheme of rank six over ℤ. With Q=1+xz+κ⁻¹z², S=1+yz+z² the remaining equations are

      x+y=1−κ,          (κ²+2κ−1)x=−(κ−1)²,         κ x²+κ² x=1+κ.

  To see the rank integrally, Z₂ has rank ten. Its only geometric boundary is Q=z, S=−z², κ=1 in the projective coordinates. On the open where S₂ and S₂−B are units, (2) gives Q₂=0 and A=0 by its two highest coefficients. Thus Q=z after scaling and S=(B−z)z, forcing B=0. This entire open is a section, hence also closed. Subtract this unit rank and the affine d=0,1 summands from ten.
* Outside two, the d=2 parameter κ alone gives the algebra of the monic polynomial

      κ⁶+5κ⁴+4κ³+κ²−4κ+1.

  Indeed substitute the second equation for x into the third. The denominator κ²+2κ−1 can vanish on the resulting polynomial only if κ=1 or κ=0, both excluded there outside two. In characteristic two the polynomial becomes (κ+1)⁶, but **there are two points**, x=0 and x=1 with y=x, of lengths two and four. Write e=κ−1. The second equation is e²(x+1)=0. The last equation has derivative κ² in x. Near 0 the second equation therefore cuts out e²=0. Near 1 the last equation evaluated at x=1 is e², so x+1 equals e² times a unit and one obtains e⁴=0. This distinguishes the repeated linear pole and the irreducible quadratic pole.

In every degree (2) supplies finite arithmetic data. Removing the boundary is essential before interpreting any count as a count for comparison bricks.
