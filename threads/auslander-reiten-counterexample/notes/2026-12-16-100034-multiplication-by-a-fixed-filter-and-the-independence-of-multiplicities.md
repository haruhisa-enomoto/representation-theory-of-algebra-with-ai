# Multiplication by a fixed filter and the independence of multiplicities

Date: 2026-12-16T10:00:34+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

In characteristic two the [formal return](2026-12-16-095939-every-scalar-divisor-gives-a-return-on-a-free-formal-algebra.md) at a scalar transfer h depends, up to conjugacy, only on its **colored reduced support** on the multiplicative group. Keep the set of zeros and the set of poles, separately, and forget all multiplicities and delays. This gives equivalences of the corresponding extension categories with their loop and their evaluation at the root, including the derived comparisons of the common algebra.

Compare the [arithmetic lifting result](2026-12-16-093614-divisors-on-the-multiplicative-group-and-cartier-in-the-integral-comparison.md#2-the-actual-ring-of-each-point). The common 2-divisibility of the multiplicities controls the precise thickness of the point on the zero section over ℤ. After passing to characteristic two and allowing the covector, even the full noncommutative return forgets those multiplicities. The proof constructs a map of the two comparison problems **before** taking the invariant formal graph.

## 1. Four transfer functions of a covector

Use u=1/z and column vectors as in the [two doublings](2026-12-16-092511-the-cotangent-bundle-of-based-rational-maps-and-the-two-doublings.md). Denote the root entry by r. Keep the root as a variable space of any rank. Work formally near any minimal scalar point, so matrix entries specialize to scalar multiples of the identity. Put A=(u−d)⁻¹, h=r+bAc and

    a=mAc,        l=wAc,        t=bAV,         s=bAZ.

All four are strictly proper functions of the central variable u. The moment equation implies

    t = s h + l − h a.                                                   (1)

In fact A P−P A=A(Zb−cm)A. Multiply on the left by b and on the right by c, then use V=Zr+Pc, w=rm+bP. This order of factors matters.

Conversely (1) characterizes the available quadruples (m,w,V,Z) in this neighborhood. Given m,w the [formal moment calculation](2026-12-16-095939-every-scalar-divisor-gives-a-return-on-a-free-formal-algebra.md#1-a-free-chart-in-the-noncommuting-variables) produces one V,Z. For uniqueness, on the residual scalar system a difference satisfies

    b A δV = b A δZ · h.

Both functions on the left and before h on the right have denominator q and numerator of degree <n. Since h=p/q has coprime numerator and denominator, the right numerator before h must be divisible by q, hence zero. Observability gives δZ=δV=0. This injective linear test on the residual point persists by induction on powers of the ideal, entry by entry. The argument also works with any commuting coefficient parameters. This proves the converse.

For the alternating double and the cascade, their transfers are

    H_R = (h(u²)−u l(u²))(1−u a(u²))⁻¹,
    H_D = h [ h(α−u a)⁻¹(α+m d A V) + t ],       α=1+mc.                 (2)

Indeed the first register of R at frequency u has value u A(u²)c on the feedback-corrected input. For the modified first gate of the cascade let e′ be the corrected input. The state is A(c e′+V e). Substituting it in e′=e+m(ce+d state) gives (α−u a)e′=(α+m d A V)e. The second gate is unmodified. These identities use no exchange of matrix coefficients.

## 2. Multiplying by a passive scalar gate

Let h₀=p₀/q₀ be a scalar system of state rank b₀, with monic q₀, acting on each root component by the same scalar transfer. Suppose at the scalar base point that the product h₀h is minimal of rank n+b₀. This is precisely the absence of cross-cancellation. In particular p₀ and q are coprime, as are q₀ and p. Use a passive gate (r₀,b₁;c₁,d₁) for h₀. Put it **after** the original gate. The new state data are

    d′=(d,0;c₁ b,d₁),          c′=(c,c₁ r)ᵗ,          b′=(r₀ b,b₁),
    r′=r₀ r,                    m′=(m,0),              V′=(V,0)ᵗ.

Write A₁=(u−d₁)⁻¹. The new input column and output row at u are

    A′c′=(A c, A₁c₁ h)ᵗ,                   b′A′=(h₀ b A, b₁ A₁).

Consequently

    h′=h₀h,        a′=a,         t′=h₀ t,        m′d′ A′ V′=m d A V.

We will realize s′=s and l′=h₀ l. Since h₀ is scalar, (1) will then imply existence of the required covector.

To realize s′ take Z′=(Z₁,Z₂)ᵗ and choose

    Z₁=p₀(d)⁻¹ q₀(d) Z.

The inverse exists at the scalar point by coprimality and hence formally. The numerator q₀ b A Z−p₀ b A Z₁ is a polynomial of degree less than b₀. Indeed commuting the scalar polynomials past b and subtracting their evaluations at d cancels the resolvent. So b₁ A₁ Z₂ can supply s−h₀ b A Z₁, by observability of the scalar gate.

To realize l′ use the inverse gate blocks with bars. Solving the original state equation backwards gives

    A c h⁻¹ = (1−u d̄)⁻¹ c̄.

One can read this as an identity after multiplying by h on the right. For a polynomial a₀ of degree ≤b₀ put a₀^∨(x)=x^(b₀)a₀(1/x). Take w′=(w₁,w₂) with

    w₁=w p₀^∨(d̄) q₀^∨(d̄)⁻¹.

Here the inverse exists because det(1−u d̄)=p(u)/p(0) on the scalar system, by taking the determinant of W minus u times the state projection. The polynomial

    (p₀(u) w − q₀(u) w₁)(1−u d̄)⁻¹ c̄

has degree <b₀, since all coefficients of order at least b₀ vanish by the definition of w₁. Choose w₂ A₁ c₁ to equal this polynomial divided by q₀, using reachability. Multiplying by h on the right gives w′A′c′=h₀ l as desired.

We have proved the formal multiplication law. Inserting in (2) gives

    H_R′(u) = h₀(u²) H_R(u),            H_D′(u) = h₀(u)² H_D(u).          (3)

This is valid without a commutative coefficient algebra for the original gate. The scalar multiplier commutes with all coefficients. In particular adding delays is the case h₀=1/u.

## 3. Passing to the formal return

For a multiplier defined over 𝔽₂ in characteristic two the two scalar factors in (3) coincide. All normalized systems concerned are determined by their transfers. To see this with noncommuting infinitesimal coefficients, choose the power basis of the input, then recover the output row from the first n coefficients after the constant one. The recurrence for the last state column is determined by the next n coefficients through the invertible observability matrix. The same argument applies to the doubles.

Thus multiplication by h₀² in the first-double coordinates intertwines the two substitutions Ψ from the [free chart](2026-12-16-095939-every-scalar-divisor-gives-a-return-on-a-free-formal-algebra.md#1-a-free-chart-in-the-noncommuting-variables). Repeated application shows that it induces a map of the invariant formal graphs. Equivalently the pullback on functions carries the contracting ideal into the contracting ideal. Its derivative on points is injective, since it multiplies a rational variation by the nonzero h₀². In Cartier coordinates it takes N,M to p₀N,q₀M on the respective odd parts and hence preserves the old rational differentials. It therefore includes the old residue variables on the tangent spaces. This also follows by intersecting the images of the iterated linearizations.

When no new point is added to the support the two graphs have the same number of variables. The induced map has invertible linear part and so is a formal isomorphism, intertwining the automorphisms. With larger support the map is a formal closed embedding, by extending its coordinate functions to variables using their independent linear parts on the source. Composites of multiplications have the expected functoriality by (3).

Finally reduce each multiplicity to one with its original sign and choose the least possible state rank for that divisor. Given any original multiplicities with these signs, after adding enough delays to the original transfer the quotient by this reduced transfer is proper at infinity, has numerator nonzero at zero and has no cross-cancellation. Indeed the nonzero finite factors are already of the desired signs, and additional delays only put u in denominators. Apply (3), then undo the isomorphisms for the added delays. This proves the assertion. With a single zero at 1 the formal action is therefore the identity for every positive multiplicity. With a single pole there it is the [infinite-order series with cubic local field](2026-12-16-094324-the-ramification-breaks-of-the-root-loop-and-a-cubic-local-field.md) for every negative multiplicity.
