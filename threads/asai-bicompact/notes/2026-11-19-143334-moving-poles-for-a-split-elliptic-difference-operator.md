# Moving poles for a split elliptic difference operator

Date: 2026-11-19T14:33:34+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Work geometrically with K=k(E) and a nontorsion translation automorphism τ; use S f=τ(f)S. Suppose x∈K is nonconstant. Let P be a skew polynomial of order r with invertible constant term and with a full k-basis u₁,…,uᵣ of solutions in the standard module K, where S acts by τ. Assume these functions are linearly independent over k(x). With U their k-span, let G be the monic operator annihilating U+xU of least order. The following finite-subspace property holds for

    J_λ = G(x−λ)P⁻¹.

Every finite k-subspace of a simple Laurent module of finite K-rank admits a scalar λ for which J_λ is injective on that subspace. This applies also to the opposite convention.

Indeed the 2r functions uᵢ,xuᵢ are k-independent. Their Casoratian is invertible: if the first h rows of shifts on h independent functions were singular, some order at most h−1 operator would kill all h. The dimension bound for a difference equation follows either from its semilinear companion system or by successively factoring after each nonzero solution. Here the invariant field of τ is k. Consequently G exists of order 2r. Right division by P and by P x⁻¹ shows that G P⁻¹ and Gx P⁻¹ lie in the skew polynomial ring. Both divisors have full scalar solution spaces U and xU, respectively. Thus J_λ has order r.

For each constant λ the r functions P(uᵢ/(x−λ)) lie in the kernel of J_λ in the standard module. They are independent over k: if u/(x−λ) belonged to U for u∈U, then u=(x−λ)v with v∈U, impossible for v≠0 by the assumed k(x)-independence of the uᵢ. Thus these solutions form a full basis. Any simple left module on which J_λ has a nonzero kernel must be the standard one. In fact an order-r operator with a full scalar solution space factors into order-one operators each having a nonzero scalar solution. Factor off a right factor given by a solution, and apply it to the full solution space to obtain r−1 independent solutions of the remaining factor. The cyclic quotient by the left ideal of the operator therefore has only standard simple composition factors. A kernel vector in a simple module induces a surjection from this cyclic quotient.

It remains to prove the finite-subspace property on K. If J_λ were noninjective on a fixed finite subspace for all λ, the finite matrix from that subspace to the sum of the two coefficient images would have a nonzero polynomial kernel vector v(λ)∈K[λ] by its generic rank. Over K(λ) with τ fixing λ the full solution basis found above still works; the invariant field is k(λ), by the pole-divisor argument on E over the algebraic closure of k(λ). Hence v(λ) is of the form

    P(Σᵢ bᵢ(λ)uᵢ/(x−λ)),       bᵢ(λ)∈k(λ).

At λ=x its order-zero term has a pole. Indeed the nonzero tuple of coefficients bᵢ is defined there and Σ bᵢ(x)uᵢ≠0 by k(x)-independence. The other shift terms have poles only at λ=τʲ(x) or at constant poles of the bᵢ. No nonzero power of the nontorsion translation fixes x. Thus no other term cancels the pole at x. This contradicts polynomiality and proves the property.

## The three-term source change

Take the [order-two operator on the elliptic graph algebra](2026-11-19-142540-an-elliptic-source-change-detected-by-a-third-commutator.md#an-order-two-change-where-the-last-pencil-argument-fails) with standard action s=γ and kernel span(1,t²). Write tᵢ=γⁱ(t), b₀=t₁²−t², b₁=γ(b₀). The monic operator is P=(s−b₁/b₀)(s−1). On the opposite standard module sᵒᵖ acts by τ=γ⁻¹ and Pᵒᵖ acts as (τ−1)(τ−b₁/b₀). It has the two independent solutions 1/b₁ and t₁²/b₁. Indeed τ−b₁/b₀ sends them to zero and −1 respectively.

These solutions are linearly independent over k(z). The deck involution of t₁ has elliptic group-law parameter a−2δ, and that of z has parameter d=a+δ. If t₁² belonged to k(z), both involutions would preserve t₁², whereas their product is translation by ±3δ. A nonconstant rational function cannot be preserved by that translation. This proves the independence.

In the reflection (ker F,O,Z) take the first Laurent realization, before the middle change of frame by P. Its neutral first arrows, up to signs, are P⁻¹H and P⁻¹zH, where H is a common right multiple clearing the two denominators; the last arrows are (1,t). Choose Hᵒᵖ to be G from the moving-poles theorem for the operator Pᵒᵖ and the coordinate x=z. This is a valid lattice: the positive first entries rH,uH and the last entries are Laurent. In the opposite diagram the two last arrows are G(Pᵒᵖ)⁻¹ and Gz(Pᵒᵖ)⁻¹. Thus a last combination is injective on each finite middle space, and the neutral first arrows include the identity. If primal thin points were in T, this would give nondecreasing dimensions in the opposite neutral diagram and contradict numerical disjointness exactly as in the [two choices of lattice](2026-11-19-142540-an-elliptic-source-change-detected-by-a-third-commutator.md#the-second-laurent-realization-excludes-the-other-placement).

A failing pair admitting this three-term division diagram therefore requires **all three placements**: the original middle simple belongs to F, all thin points in the reflected diagram (ker F,O,Z) belong to F, and the reflected middle simple belongs to T. The last condition follows from the codimension-one calculation [for the other lattice](2026-11-19-142540-an-elliptic-source-change-detected-by-a-third-commutator.md#the-middle-simple-after-the-three-term-change). Whether any compatible pair with these placements fails remains open.
