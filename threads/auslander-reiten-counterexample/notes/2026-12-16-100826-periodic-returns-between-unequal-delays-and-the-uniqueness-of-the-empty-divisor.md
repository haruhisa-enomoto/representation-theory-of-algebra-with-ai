# Periodic returns between unequal delays and the uniqueness of the empty divisor

Date: 2026-12-16T10:08:26+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

The zero-section equation in characteristic two has many solutions besides the ARC delays. Could one pick any of them and just keep adding delays? The answer is governed by a local arithmetic test at each zero and pole. The empty divisor is exceptional even if one only requires vanishing in one direction.

Let h=p/q in u=1/z be a [minimal scalar zero-section point](2026-12-16-093614-divisors-on-the-multiplicative-group-and-cartier-in-the-integral-comparison.md) over 𝔽₂, with q monic of degree n, deg p≤n and p(0)=1. Write D for its divisor on the multiplicative group. Use the common three-layer algebra over a field k of characteristic two. Write Mᵢ(λ) for the module at h/uⁱ, with scalar comparison loop λ∈kˣ. For f in the support of D put s_f=1 for a zero and −1 for a pole. Given Δ=j−i, **omit f** exactly when

    a^(2Δ) = 1 + a^(−s_f),                     f(a)=0.                 (1)

One root or every root gives the same test. Then RHom(Mᵢ(λ),Mⱼ(μ)) has the following cohomology.

* If i=j and λ=μ add one line in each of degrees 0 and 1.
* For every factor f **not omitted** with (μ/λ)^deg f=1 add one line in each of degrees 1 and 2.
* There are no other classes.

For a fixed loop and distinct delays, vanishing is therefore either impossible or occurs in a single nonzero congruence class modulo the least common multiple of the multiplicative orders of the support roots, when D is nonempty. It cannot occur in both directions on any pair. There is **no infinite subsequence** with all maps in the backward direction acyclic. The same impossibility holds with varying scalar loops in a finite field. At the empty divisor all distinct delays are orthogonal, over every characteristic by the [graded local systems calculation](2026-12-16-092926-graded-local-systems-on-the-mapping-torus-of-doubling-in-the-arc-comparison.md).

## 1. A rectangular identity

We give details since the zero set in (1) depends on the order of the two objects. A common initial delay can be absorbed in h without changing its divisor. For unequal indices suppose therefore that one of i,j is zero, and put d=i+j>0. The state ranks are x=n+i, y=n+j. Use qₓ=uⁱ q and qᵧ=uʲ q for the two denominators. The source and target transfers are hₓ=p/qₓ and hᵧ=p/qᵧ.

Compute the [vertex, arrow and relation complex](2026-12-16-092926-graded-local-systems-on-the-mapping-torus-of-doubling-in-the-arc-comparison.md#2-the-rectangular-complex) at this pair. Eliminating the state bases gives an arbitrary gate variation A/(qₓ qᵧ) with deg A≤x+y. Indeed the derivative is the target output row (1,bᵧ(u−dᵧ)⁻¹) times the variation times the source input column (1,(u−dₓ)⁻¹cₓ)ᵗ. The factors after clearing denominators give bases through degrees y and x by minimality. Their products span through degree x+y and the kernel consists exactly of the injective state gauge by dimensions. The same argument eliminates the state comparison on the doubles.

For a covector block in this direction use polynomials M,N of degrees <x and Z₁,T₁ of degrees <y, defined by

    M/qₓ = m(u−dₓ)⁻¹cₓ,            N/qₓ = w(u−dₓ)⁻¹cₓ,
    Z₁/qᵧ = bᵧ(u−dᵧ)⁻¹Z,           T₁/qᵧ = bᵧ(u−dᵧ)⁻¹V.

As in [the four-function identity](2026-12-16-100034-multiplication-by-a-fixed-filter-and-the-independence-of-multiplicities.md#1-four-transfer-functions-of-a-covector) they satisfy

    pM + qᵧN = pZ₁ + qₓT₁.                                              (2)

The map from the moment kernel is injective: if all polynomials vanish, then m,Z vanish, and dᵧP=P dₓ, bᵧP=0 give P=0. Its dimension is x+y by duality with state-gauge elimination on the reverse block with the root entry fixed. The solutions of (2) have exactly this dimension, as one sees from the following parametrization. Use M₀,N₀ of degrees <n and U of degree <d.

    i=0 :   M=M₀, N=N₀,   Z₁=M₀+qU,  T₁=uᵈN₀+pU,
    j=0 :   M=M₀+qU, N=uᵈN₀+pU,   Z₁=M₀, T₁=N₀.

This follows by coprimality of p and q and includes n=0. Thus no covector restrictions have been lost.

## 2. Principal parts

Write

    X=A/(p q),         a₀=M₀/q,          b₀=N₀/p.

Normalize the target residual by multiplying the transfer difference by (qₓ qᵧ)²/(p q)². The two derivatives in these coordinates are

    R₁=X(u²) + u a₀(u²) + u^(2d+1) b₀(u²),
    D₁=(1+uᵈ)X + u^(i+1) a₀ + u^(i+d) b₀ + E,
    E=U if i=0,       E=u^(d+1)U if j=0.                                 (3)

Indeed before the final division by (p q)² the alternating numerator is A(u²)+u(pM+qᵧN)(u²). In the cascade the two gate inputs give p(qₓ+qᵧ)A. The feedback and first-state terms give u p² qₓ M and p qₓ² T₁ respectively. This follows by reading the just-updated state for feedback and sending V through the second gate. Substitution of (2) proves (3).

The last differential is μ R₁−λ D₁ plus the loop-variation column 1+u^(2d). The root gauge 1 gives X=1+uᵈ, zero covector and loop variation λ−μ. The target consists of rational functions with denominator (p q)² and numerator degree at most 2(x+y). Decompose into the polynomial part, the parts at zero, and the principal parts at each nonzero Frobenius orbit. This decomposition can be taken over an algebraic closure for the calculation.

We check that zero and infinity contribute an acyclic subcomplex. A pole at zero can only be in X and a₀. For pole order m≥1 their leading slots in R₁ have orders 2m and 2m−1, whereas D₁ has orders at most m and m−1 on these inputs. Eliminate descending in m, with a triangular pair even at m=1. The polynomial part has

    deg X≤d+e,      deg b₀<e,       a₀=0,       deg U<d,      e=n−deg p,

and output degree ≤2d+2e. For e>0 use the top two rows on the highest slots of X,b₀. In D₁ these columns only reach degrees d+(d+e) and i+d+e−1 respectively. This is again a triangular pair of unit pivots from R₁. Reducing to e=0 leaves precisely (3) with h=1, the complex of two unequal monomials with the root gauge and the loop column. It is acyclic by the [unequal-weight calculation](2026-12-16-092926-graded-local-systems-on-the-mapping-torus-of-doubling-in-the-arc-comparison.md#2-the-rectangular-complex). This proves the assertion, including possible spillover of principal parts into polynomials.

## 3. One closed point

In the quotient only the nonzero principal parts remain. At an orbit f write Y=a₀ for poles and Y=b₀ for zeros. The pair X,Y can have poles up to the multiplicity m of f. In the two derivatives at that orbit the only terms are

    X(u²)+uᵏY(u²),             (1+uᵈ)X+uˡY,
    (k,l)=(1,i+1) for poles,    (k,l)=(2d+1,i+d) for zeros.

For m>1 use the rows of orders 2m,2m−1 at each a. In R₁ these receive the leading slots at a² by the triangular matrix with rows (1,aᵏ) and (0,a^(k−1)), since k is odd. D₁ has order ≤m. Elimination leaves only the simple poles. This explains directly why multiplicity does not occur.

Let C_a,B_a be the simple-pole coefficients of X,Y at a. The double-pole rows give C_{a²}=aᵏ B_{a²}. After eliminating them the simple rows are

    μ a^(k−1) B_{a²} − λ ((1+aᵈ)(√a)ᵏ + aˡ) B_a.                      (4)

If the parenthesis vanishes it does so on the whole orbit and these rows are an isomorphism. For poles its vanishing says 1+aᵈ+aⁱ√a=0. For zeros it says 1+aᵈ+aⁱ/√a=0. Dividing by aⁱ and squaring gives (1), in either ordering.

Otherwise all factors in parentheses are units with product 1, since they are Frobenius conjugates over 𝔽₂. The same holds for the a^(k−1). The cyclic recurrence (4) therefore gives a kernel line exactly when (μ/λ)^deg f=1. It gives the same cokernel dimension. This is valid also when the orbit length is even. All dimensions descend to k. For equal indices (1) never omits a factor and the assertion is the [twisted Cartier calculation](2026-12-16-093614-divisors-on-the-multiplicative-group-and-cartier-in-the-integral-comparison.md#5-derived-meaning-and-two-different-sorts-of-deformation).

## 4. Consequences for the choice of ARC orbit

A root a of order m lies in a finite field of characteristic two, so m is odd. If (1) is soluble it prescribes exactly one residue class of Δ modulo m. This class is nonzero, since a is a unit. In particular a=1 makes (1) insoluble. For a fixed loop, orthogonality at unequal lengths requires **every** test to be soluble simultaneously. For nonempty support this yields the assertion about a congruence class, and excludes both Δ and −Δ being solutions. Taking a multiple of the common period brings back every factor. In an infinite set of indices two always agree modulo this period, and one can also arrange agreement of the scalar loops in a finite field. Thus there is no infinite one-way orthogonal sequence among the delays of this h.

For instance at a zero with a²+a+1=0, (1) reads a^(2Δ)=a and hence Δ≡2 mod 3. At a pole of the same orbit it reads a^(2Δ)=a² and gives Δ≡1 mod 3. These are two opposite directions of vanishing in the same characteristic.

The assertion concerns delays of a single minimal zero-section transfer with the specified loops. It gives a second reason for choosing the empty divisor, independent of the single-object rigidity test. No condition on the size of a scalar field can produce a finite return at the empty divisor.
