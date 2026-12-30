# A second orthogonal ray over the Gaussian integers in characteristic zero

Date: 2026-12-16T10:25:47+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

The [criterion for the nilpotent cotangent ideal](2026-12-16-101640-a-criterion-for-wandering-under-insertion-when-the-cotangent-ideal-is-nilpotent.md) does not extend to all ordinary systems. We study the [active lift of the simple pole](2026-12-16-093614-divisors-on-the-multiplicative-group-and-cartier-in-the-integral-comparison.md#5-derived-meaning-and-two-different-sorts-of-deformation). Let ρ²=−1, μ=ρ−1, and use the common comparison with g=1. In state and root rank one take

    r=0,    c=1,    b=1/ρ,    d=ρ,       m=μ,   P=0,   Z=ρμ.

Here d is the state entry only in this display. Below d denotes a positive delay gap. Call this module G₀ and its successive insertions Gᵢ. These are defined integrally over ℤ[i] with ρ=i. In every odd characteristic the cotangent ideal already contains the identity of the root on G₀ through the nonzero product mc.

* Over characteristic zero the Gᵢ are pairwise orthogonal circles in the common comparison. Thus there is a second ray with the same derived mapping table as the pure delays, despite a nonzero cotangent vector.
* In odd characteristic, from shorter to longer at gap d the only failure of vanishing is characteristic 5 with ρ=3 and d≡1 mod 4. In this direction there is a single explicit scalar test.
* From longer to shorter the determinant after unit pivots is a Gaussian integer of valuation exactly one at 1+i for **every** d. At gap four in odd characteristic, vanishing fails exactly in characteristic 29 with ρ=17. This also distinguishes the two directions in finite characteristic.

The assertions are for fields containing ρ. The common algebra at the prime over two has the pole returns of the [zero-section calculation](2026-12-16-100826-periodic-returns-between-unequal-delays-and-the-uniqueness-of-the-empty-divisor.md). In particular this example cannot replace the pure delays uniformly.

## 1. The inverse-transfer calculation

Work with u=1/z. We use inverse transfer because at these particular systems it is polynomial. For an invertible gate W as in the [cotangent chart](2026-12-16-092511-the-cotangent-bundle-of-based-rational-maps-and-the-two-doublings.md), write bars for the blocks of W⁻¹ and put

    A=(u−d_W)⁻¹,       B=(1−u d̄_W)⁻¹,         h=r+bAc,        Q=h⁻¹,
    L=m B c̄,          N=w B c̄,                T=b̄ B V,         S=b̄ B Z.

For now these may all be matrices. Backwards solution gives Q=r̄+u b̄ B c̄, AcQ=B c̄ and Q bA=b̄ B. From [the four-function identity](2026-12-16-100034-multiplication-by-a-fixed-filter-and-the-independence-of-multiplicities.md#1-four-transfer-functions-of-a-covector) we obtain

    L+T Q=S+Q N.                                                         (1)

Writing α=1+mc, the inverse transfers of the two doubles are

    R*=(Q(u²)−uL(u²))(1−uN(u²))⁻¹,
    D*=(α+αT−m B V)⁻¹ (αQ−uL) Q.                                      (2)

For the last identity use A−AcQbA=−B d̄_W. Indeed the left side gives the state response to an added state input at zero output, which is the right side on solving backwards. Thus m d_W A V−u(mAc)T=−m B V. The two [transfer formulas](2026-12-16-100034-multiplication-by-a-fixed-filter-and-the-independence-of-multiplicities.md#1-four-transfer-functions-of-a-covector) give (2).

At G₀ and its insertions use the abbreviations

    Q=1+ρu,        R=1+u,       L=ρμ=−(1+ρ),       G=QR=Q(u²)−uL.

The mark Gᵢ has the four entries Qᵢ=uⁱ Q, Lᵢ=uⁱ L, Nᵢ=Tᵢ=0, with α=ρ, V=w=0. Indeed at G₀ this is immediate, and [insertion](2026-12-12-111932-one-commutator-compares-the-lengths-over-every-field.md#adding-a-delay) multiplies h by 1/u while mAc and bAZ stay unchanged. The two inverse doubles equal u^(2i)G by (2), and Qᵢ−u Lᵢ/ρ=uⁱR. The original and doubled systems are minimal: the scalar transfers have constant unit numerators and full-degree denominators with unit leading coefficients. This also gives the comparison integrally in the cyclic frames.

At equality in odd characteristic the pinned object has no first extension. At G₀ this follows even over dual numbers. The first root test forces r=0, the next output forces P=0, and normalization gives c=1. Comparing the monic denominators gives d_W=−1/α and α²=−1, then the numerators force b=1/α. Thus all first-order variations are gauges, and the comparison is determined by the gate. Euler characteristic gives the pinned self-map table k in degree zero. Unpinning allows the scalar loop variation, giving k in degrees 0 and 1. Simultaneous insertion preserves these tables and the mixed ones at g=1 by the [relative calculation](2026-12-12-111932-one-commutator-compares-the-lengths-over-every-field.md#the-same-four-root-entries-split-the-relative-complex). Hence assume in the rest that the source index i and target index j have min(i,j)=0 and d=i+j>0.

## 2. All rectangular variations

Put x=i+1, y=j+1. The inverse state matrices d̄_W on these marks are nilpotent shifts of the respective lengths, by the scalar formula for det(1−u d̄_W) and cyclicity, or by solving the delay backwards. Eliminating state gauges leaves X=δQ an arbitrary polynomial through degree x+y. This follows by the input and output column test applied to W⁻¹ in the variable u, exactly as for the [rectangular gate derivative](2026-12-16-100826-periodic-returns-between-unequal-delays-and-the-uniqueness-of-the-empty-divisor.md#1-a-rectangular-identity). Divide it as

    X=Q H + e,           deg H≤d+1,        e=X(ρ).

Use δN=N₁ and δT=T₁ of degrees <x and <y, respectively. The remaining covector coordinates have the form

    δL=L H+M,                 δS=L H+Z₁,            deg M<x, deg Z₁<y,
    M+T₁ Qᵢ=Z₁+Qⱼ N₁.                                                  (3)

Here is the high-coefficient check. On each mark m=μ b̄(1−ρ d̄_W)⁻¹. This follows either by the appended string or by pairing with B c̄: the right side gives μ(Qᵢ(u)−Qᵢ(ρ))/(u−ρ)=Lᵢ. Reachability determines the row. Likewise Z=μ(1−ρ d̄_W)⁻¹ c̄ since S=L on the mark. Thus

    (u−ρ)m B=μu b̄ B−ρm

and the transposed column identity hold. In (u−ρ)δL−μX the factors with the target resolvent cancel by this identity, leaving degree at most x from the source resolvent, including variations of m and b̄. Explicitly the surviving terms are

    ((u−ρ)δm−μu δb̄) Bᵢ c̄ᵢ − ρmⱼ(δc̄+u δd̄_W Bᵢ c̄ᵢ) − μδr̄.

This proves the formula for δL. Using the column identity on the source gives the bound y for the corresponding expression for δS. Equation (1) gives the last line of (3). With gate fixed this parametrization is injective by reachability, observability and the moment equation, as in the rectangular calculation. The following full solution of (3) has x+y free slots, the dimension of the moment kernel, so it is exact also when varying the gate. Use constants a,b₁ and deg U<d.

    i=0 :   M=a,         N₁=b₁,           Z₁=a+Q U,     T₁=uᵈ b₁+U,
    j=0 :   M=a+Q U,     N₁=uᵈ b₁+U,     Z₁=a,         T₁=b₁.

Finally δα=[uⁱ]M/ρ since δ(mAc)=(M−μ e/(u−ρ))/Qᵢ and its coefficient of 1/u at infinity gives δ(mc). Also

    W(T₁) := T₁−ρ⁻¹mⱼ Bⱼ δV
            = T₁−(μ/ρ)(u T₁(u)−ρ T₁(ρ))/(u−ρ).

This last triangular operator has diagonal 1/ρ.

## 3. From the shorter to the longer system

Differentiating (2) gives

    δR* = G H(u²) + e − u M(u²) + u^(2j+1) G N₁(u²),
    δD* = G(uⁱ+uʲ)H + e(uⁱQ+uʲR)
          − (u^(i+1)Q/ρ)(M−μ δα uⁱ) − u^(2i) G W(T₁).

For instance the change of the second Q in D* contributes uʲR X and that of the first gives uⁱQ X. The L H part of δL then changes one Q to R. The two terms containing δα combine using Q−R=μu.

The residual comparison is δR*−δD*+τ G(u^(2i)−u^(2j)) for variation τ of the root loop. The target is all polynomials through degree 2d+4, by the inverse gate argument for the doubles. The root gauge adds a multiple of uⁱ−uʲ to H without changing the other variables. Set [uᵈ]H=0. There is no Hom, so acyclicity is equivalent to invertibility of this remaining square matrix.

For i=0 the residual equals

    G[H(u²)−(1+uᵈ)H+u^(2d+1)b₁+W(T₁)+τ(1−u^(2d))]
        + e(1−Q−uᵈR) − u a(1+Q).

At the two distinct roots ρ,−1 of G this gives

    e(1−ρᵈ(1+ρ))−ρa,            ρe+(2−ρ)a.

Their determinant in e,a is 1−ρ−(3+ρ)ρᵈ. In order d≡0,1,2,3 mod 4 its values are −2(1+ρ), 2−4ρ, 4, 2ρ. The block on the other variables is invertible. In the quotient after dividing by G, read degrees 2d+2, 2d+1, 2d to solve for [u^(d+1)]H, b₁, τ. Descend in degrees d+k for k=d−1,…,0 to solve for [uᵏ]H, since 2k<d+k. The bottom d slots now see just W on U, an isomorphism. This proves the forward test, with one line each in degrees 1 and 2 at the exceptional parameters.

## 4. From the longer to the shorter system

Now j=0. Work over ℤ[i] with ρ=i. We test a zero residual. The top two degrees 2d+4 and 2d+3 first eliminate [u^(d+1)]H and b₁. The constant term then gives τ=0. Degree 2d+2 gives [u^(d−1)]U=0, since [uᵈ](M−μ δα uᵈ)=(ρ−μ)[u^(d−1)]U and ρ−μ=1. These are unit pivots. Put A=uU. The remaining map, into polynomials supported in degrees 1,…,2d+1, is

    G[H(u²)−H] − L A(u²) − u(e+a) − uᵈ Q J,                              (4)
    J = R H − (u−ρ)A + e + ρu a.

Here deg H, deg A<d, A(0)=0. These formulas include d=1. In particular the reverse test involves only a dilation recurrence with a boundary equation.

Reduce modulo π=1+ρ. Then G=(1+u)², Q=R=1+u, L=0. Evaluation at 1 forces e+a=0, and division by G gives

    H(u²)−H = uᵈ(H−A+e).

The degrees below d force H constant, and the rest gives A=0 and H=e=a. This gives one kernel line. Lift by H=1, e=−1, a=1, A=0. Its value in (4) is −π u^(d+1) Q. After dividing by π and reducing, this has a simple zero at 1. Yet every polynomial in the reduced image vanishing at 1 is divisible by (1+u)², since the evaluation first forces e+a=0. Therefore this line does not lift to a kernel element modulo π². Over the localization at π all but one Smith factors are units and the last has valuation exactly one. This proves the characteristic-zero statement for all d.

## 5. An odd prime in the reverse test

Take d=4 and write H=Σ hᵢuⁱ, A=Σ aᵢuⁱ. Suppose 2 is invertible. Degrees 1,2,3 in (4) give

    e+a=−h₁,          L a₁=−ρh₁−h₂,           h₃=h₁+Lh₂.

Degrees 9,8 give a₃=h₃ and [u³]J=h₃, hence a₂=h₂+ρh₃. Evaluation at ρ gives L(−a₁+a₂−h₃)=ρh₁. Thus a₂=h₃−h₂/L and h₃=ρh₂/2. Degree 7 gives [u²]J=h₃, or h₁+ρh₂=0 on substituting the above. Together with h₃=h₁+Lh₂ this says

    (2+5ρ)h₂=0.

Degrees 4 and 5 now determine h₀,e since the two columns up to common sign and the shift are Q[(1+u)h₀+(1−ρu)e], with determinant −(1+ρ) on those first two coefficients. Degree 6 is automatic by evaluation at ρ. Thus there is a one-dimensional kernel precisely at 2+5ρ=0, that is, at characteristic 29 and ρ=17. The cokernel then also has dimension one.

These two elementary prime tests illustrate a limitation of the geometric description near zero covectors. The active ray evades the obstruction of one-way returns there. Its two directions have genuinely different arithmetic, even with identical loops and all state dimensions differing just by insertion.
