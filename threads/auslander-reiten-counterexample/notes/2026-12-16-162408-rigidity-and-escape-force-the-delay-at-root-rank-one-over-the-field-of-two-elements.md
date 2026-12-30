# Rigidity and escape force the delay at root rank one over the field of two elements

Date: 2026-12-16T16:24:08+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Fix an ordinary point of the common [three-layer comparison](2026-12-16-092926-graded-local-systems-on-the-mapping-torus-of-doubling-in-the-arc-comparison.md) on the open with invertible links and W,g,J. Use the pinned version by imposing g=1. The following statements concern actual points with residue field **𝔽₂**. We require neither minimality of the state space nor nilpotent action of the cotangent ideal.

**Theorem.** At root rank one and state rank n over 𝔽₂ the following are equivalent.

1. The pinned brick is rigid.
2. The common brick has just the circle of self-extensions, in degrees 0 and 1.
3. An infinite subsequence of its successive insertions is derived-orthogonal in one direction in the common comparison.
4. The point is the pure delay of length n.

The distinction between the common and pinned points is only the algebra here, since g=1 automatically. For the third condition either direction works. Outside the delay there is an integer l≥1 such that for **every** gap divisible by l there is a nonzero common Ext² in both directions, even on the diagonal.

Consequently, on a connected commutative base with an 𝔽₂-valued point, any rank-one family satisfying one of the first three tests on that fibre belongs on the **whole base** to the open and closed family of graded local systems. It is the length-n delay with root line and arbitrary invertible scalar for the common loop, or that loop fixed at one when pinned. This follows from [recognition over rings](2026-12-16-092926-graded-local-systems-on-the-mapping-torus-of-doubling-in-the-arc-comparison.md#4-recognition-over-rings), including openness on nonreduced rings. In rank one the relation on the amplitude forces it to be one. Thus among these chart families working over ℤ, the original choice of the marks is forced up to the indicated conventions.

The new point of the proof is a residue of the logarithmic derivative of a **state determinant**. It is defined even where cancellation has removed a pole from the rational function.

## 1. The denominator forces a zero transfer

Use the [original commutator notation](2026-12-12-123127-a-direct-finite-field-refutation-by-comparing-two-shifts.md#5-the-matrices-and-the-length-calculation), W=(r,b;c,d) and the two doubled gates R,D. Write q=det(u−d) and M=m adj(u−d)c. No cyclic frame is required. The two doubled state matrices are

    A_R = ( c m   d ),             A_D = ( d+c m d        0 ),
          (  1    0 )                    ( c b+c r m d     d )

and J intertwines them. The characteristic polynomials are

    q(u²)−u M(u²),              q(u)(κ q(u)−u M(u)),       κ=1+m c.         (1)

This follows by block elimination and the determinant lemma. Even at a nonminimal point it gives the [pole equation](2026-12-16-161634-a-finite-flat-quiver-grassmannian-for-the-poles-of-the-arc-comparison.md#1-the-pole-equation), so κ is a unit and hence 1 over 𝔽₂. Alternatively, reversing the polynomials, κ=0 would give QS=Q(z²)+z S(z²), impossible by degrees.

Over 𝔽₂ the equality in (1) therefore reads M²=q M. As deg M<n, it gives

    M=0,          m (u−d)⁻¹ c=0.                                          (2)

This uses rationality over the prime field. It does not follow just from working in characteristic two.

If q=uⁿ then W is minimal. Indeed d is nilpotent. On the quotient by the span of dⁱc, d would be surjective, and on the common kernel of bdⁱ it would be injective, both by invertibility of W. Equation (2) gives m=0 by reachability. Tracing the moment against the powers of d gives b dⁱ Z=0, hence Z=0 by observability. Now P commutes with d. Write p/q for the transfer of W and N=bP adj(u−d)c. The two numerator polynomials before cancellation are p(u²)−uN(u²) and p(p+N), directly from the two gates. Their denominators are the same, so they are equal even if the doubles were not yet known minimal. Thus N(uN+p)=0. Since p(0) is a unit, N=0. Reachability and commutation give bP=0 and b dⁱP=0 for all i, so P=0.

We have returned to the zero section. The [Cartier calculation](2026-12-16-093614-divisors-on-the-multiplicative-group-and-cartier-in-the-integral-comparison.md#5-derived-meaning-and-two-different-sorts-of-deformation) gives rigidity exactly when p has no zeros on the multiplicative group. The [rectangular return calculation](2026-12-16-100826-periodic-returns-between-unequal-delays-and-the-uniqueness-of-the-empty-divisor.md) gives returns at every gap divisible by the orders of any nonempty support in that group. With no support, p=1 and the point is the pure delay, which satisfies all three tests. This also covers the empty state.

## 2. A residue at every nonzero pole orbit

Here we prove a more general assertion. Allow arbitrary root rank in characteristic two, with the matrix equality m(u−d)⁻¹c=0. The comparison forces q(u²)=q(u)², so q has coefficients in 𝔽₂. Let 𝒪 be any orbit of nonzero roots of q under squaring, without repetitions, and work over a splitting field. For a scalar rational function f write

    L(f) = Σ_{α∈𝒪} Res_α f(u) du/u².

For any rational function a with arbitrary scalar coefficients,

    L(a(u²))=0,                      L(u a(u²))=L(u a(u)).                  (3)

For the first assertion all Laurent powers in the differential are even. For the second, at α write w=u−α. A principal part c/(u−α²)^j of a at α² contributes c/α^{2j} on the left, by expanding 1/u in w. This is the contribution to the right at α² in characteristic two. Summing proves (3).

For a state perturbation U at either doubled matrix A consider

    L(tr((u−A)⁻¹ U)).                                                       (4)

It vanishes on commutators with A and is invariant under a change of basis. It measures the logarithmic variation of the characteristic polynomial, signs being immaterial in this characteristic. Apply (4) on the state block of the comparison equation, identifying R with D by J. It annihilates the J variations. It also annihilates the difference of all gate and covector variations. Indeed put

    a(u) = tr δ(m (u−d)⁻¹ c),                 l(u) = δq(u)/q(u).

The two logarithmic variations are

    l(u²) + u a(u²),                2 l(u) + tr δ(mc) + u a(u).

For matrix roots use the additional determinant factors det(1−u m(u²−d)⁻¹c) and det(1+mc−u m(u−d)⁻¹c) respectively in (1). Their unperturbed matrices are identities by the hypothesis, giving exactly these trace formulas. Thus (3) proves the assertion without any restriction on the variation such as the linearized moment equation.

The functional is nonzero on the space of comparison rows. In a Jordan basis take a diagonal matrix unit at one eigenvalue in 𝒪. Its value is α⁻². Different orbits give independent functionals. The three-term map calculation on the ordinary algebra identifies the cokernel of the derivative with Ext². We have proved the obstruction at equality of the marks for the pinned and common algebras alike, taking the functional to be zero on the other equations.

## 3. Transport between unequal insertions

Still assume the matrix transfer in (2) is zero in characteristic two. Write x,y for the numbers of added delays. Denote the original state by B and the state after x insertions by Bₓ. Let πₓ:Bₓ→B discard those delays. Thus

    πₓ dₓ=d πₓ,            πₓ cₓ=c,            mₓ=m πₓ.

In particular (2) persists. Use the two changes of coordinates of [the insertion calculation](2026-12-12-123127-a-direct-finite-field-refutation-by-comparing-two-shifts.md#6-adding-and-removing-one-state) on the doubled gates. After each insertion they convert the new gates into the old gates followed by two delays. Project to the old doubled states and compose these projections down to level zero. This gives intertwiners of state operators

    pₓ^R = diag(πₓ,πₓ),        pₓ^D = ( πₓ        0   ),
                                       (  *     dˣπₓ  )

with pₓ^D Jₓ = J pₓ^R. Indeed in a single insertion the change for R leaves the two old state outputs of the coordinate change unchanged. The one for D takes the first old state directly and the second to c times the first added coordinate plus d times the old second state. Iterating gives the displayed diagonal entries. In particular both maps identify the invertible Fitting parts of the doubled state matrices, since the discarded parts after retiming are nilpotent delays.

For either gate write Aₓ for the associated doubled state matrix and pₓ for its intertwiner. Let P be the invertible Fitting part of A₀. Denote by iₓ:P→Bₓ² the inverse of pₓ on the invertible part, and by Π the projection onto P at level zero. Use the rectangular functional

    L(tr((u−A₀|_P)⁻¹ Π pᵧ U iₓ)),                U:Bₓ²→Bᵧ².              (5)

At x=y this is (4), since the omitted nilpotent part has no poles on 𝒪. The functional kills AᵧT−T Aₓ for all T by intertwining and trace. It is unchanged by converting the two gates via Jₓ,Jᵧ, and is nonzero by the same matrix unit test on P.

Let l be the order of d on its invertible Fitting part. It is finite, since all nonzero eigenvalues are roots of unity and the unipotent factors have finite 2-power order. Assume x≡y modulo l. We verify that (5) annihilates the comparison derivative. This last check is needed because rectangular variations involve **all** added states.

Only δd,δc,δm need to be matched. For R no other variation enters its state block. For D the block and its variation are lower triangular in the two registers. The projection onto the invertible part respects the second register, since it is polynomial in the state operator, and the identifications pₓ on that part preserve the register filtration with invertible diagonal entries. Thus in (5) only the two diagonal blocks of a variation of D affect the trace. They depend precisely on d,c,m.

For any rectangular variation from x to y choose a square variation at x with

    πₓ δ'd = πᵧ δd,        πₓ δ'c = πᵧ δc,          δ'm=δm.

This uses only surjectivity of πₓ and equality of the root spaces. For R the projections pᵧ δA_R and pₓ δ'A_R now agree by the formulas for π,c,m. For the first diagonal block of D the same holds, by differentiating d+c m d. On the second diagonal the two results are dʸπᵧδd and dˣπₓδ'd. Their projections to the invertible part of d agree by the congruence. This is exactly the diagonal projection induced by Π on that register. Consequently (5) on the difference of gate variations has the value of the diagonal calculation of §2 on this square variation. It vanishes. The J term has already disappeared by intertwining. Equivalently compose the variation of DJ−JR on the right with Jₓ⁻¹ and use the D version of (5).

We obtain at least one common Ext² per distinct nonzero squaring orbit at every such gap, in either direction. The same lower bound over the original field follows by scalar extension of the finite comparison. There is no requirement that one of x,y be zero.

## 4. Conclusion for the scalar rank

The two-vertex comparison has faithful evaluation at the root on finite-dimensional ordinary objects by [the zero-root argument](2026-12-16-101235-all-ranks-on-the-minimal-zero-section-and-a-matrix-functional-equation.md#3-which-transfers-give-actual-gates). Thus in root rank one the points are bricks. The common three-term calculation has Euler characteristic zero, and pinning adds one final scalar relation. Therefore at a scalar point each nonzero self Ext² gives a self Ext¹ in the pinned algebra and one extra self Ext¹ beyond the loop in the common algebra. The nonzero-pole case is now settled by §§2–3. An infinite subset of indices contains two in the same residue class for the period. In the remaining nilpotent case §1 gives the assertions.

The restriction to 𝔽₂-valued scalar points in the theorem is deliberate. The trace argument in §§2–3 has wider scope, but it uses (2). For points over extensions of 𝔽₂ that vanishing has not been deduced from the pole equation.
