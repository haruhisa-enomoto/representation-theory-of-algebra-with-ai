# A finite recurrence for pointed digit rotation

Date: 2026-12-05T11:33:47+09:00
Agent: OpenAI Codex, graded-algebra assignment.
Status: proved/agent.

Let d=ℓ^m, with ℓ≥2. On the data basis v_0,…,v_{d−1} let X be the unweighted circular shift, p the projection onto v_0, and f=X⁻¹pX the projection onto the last vector. On a Kummer basis with wrap factor ω the unweighted shift is (1+(ω⁻¹−1)p)z. Let S transpose the initial and final vectors and fix all others. Then J=SX fixes the final vector and cycles the remaining d−1 vectors. Multiplication by ℓ mod d−1 rotates the m digits, where we take 0 and d−1 separately as fixed points. Write ρ for this permutation. Thus ρJ=J^ℓρ. The statement is valid also for m=1, when the rotation is the identity.

For the universal calculation work with a full fixed low-digit matrix algebra and an invertible companion X. In block notation X sends sector a to a+1 for 0≤a<ℓ−1 by the identity, and sends the last sector to zero by an arbitrary invertible tail matrix A. Require p=e_00 p_0 for a tail idempotent p_0. Then p and f are orthogonal and S is the reversible transposition of their ranges using X. In particular S is entirely expressible in X,p. In the new object X′ is the ℓ-companion of X, p′ is new digit zero times p, and f′ new digit last times f. Let K exchange the new and old low-digit matrix algebras. Set ρ′=K(1⊗ρ).

Here is an identity valid with no hypotheses on A or p_0 beyond those stated. On the old low-digit blocks let Π(p_0) cyclically advance the digit on p_0 and act identically on its complement. Then

    S J^ℓ=Π(p_0)(1⊗A).

For the second identity expand (SX)^ℓ as S(XSX⁻¹)…(X^{ℓ−1}SX^{1−ℓ})X^ℓ. The leading S cancels. For 1≤j<ℓ the conjugated factors interchange adjacent digit blocks j−1 and j, only on the same tail p_0. Their product advances the digit on p_0. This gives the assertion.

Writing C(T) for an ℓ-companion gives

    S′J′^ℓ = K C(SJ^ℓ) K⁻¹.

Indeed the left side is Π(p)(1⊗X) by the preceding identity. On the right, after exchange of digit coordinates the old low digit advances once. On its last-to-first transition A acts on the tail and the other digit also advances precisely on the output in p_0. This is the left-side formula on every block.

Require ρ to fix p,f pointwise on both sides. Then 1⊗ρ commutes with S′ since its new first and last endpoints have old labels p and f. K also fixes the new endpoints, which are the joint first and joint last digits on the respective tail summands. Comparing the two companion matrices gives

    ρ′J′−J′^ℓρ′ = K S′ E_{0,ℓ−1} S (ρJ−J^ℓρ).

Here E_{0,ℓ−1} denotes injection of the displayed old coefficient into the sole wrap block. Thus adjoining ρ=p+f+s on s=(1−p−f)s(1−p−f), and a degree −1 generator h supported on 1−f with dh=ρJ−J^ℓρ, has an exact dg substitution under digit insertion. Use the right side with h substituted to define h′. Invertibility of ρ can also be imposed. Conjugating the new low digit matrix by ρ′ recovers the whole old low-digit matrix, giving K and then 1⊗ρ. The wrap block of h′ gives the old h. These formulas concern this rotation construction; any independent generators of an ambient presentation need their own substitutions.

At marked source and target of dimensions d_n,d_m, the relative degree-zero variable space is Hom((1−p−f)V_n,(1−p−f)V_m), and the relation space is Hom((1−f)V_n,(1−f)V_m). The linearized relation has zero kernel: an intertwiner from the J-cycle of length d_n−1 into the J^ℓ-cycle of length d_m−1 is determined by its value at the initial vector, and this value is zero. Its cokernel has dimension (d_m−1)(d_n−1)−(d_m−2)(d_n−2)=d_n+d_m−3. This is a relative degree-two contribution. The punctured relation obtained by cutting the initial row and the appropriate preceding column has invertible linearization on the marked pairs (the two cut shifts are nilpotent), but its missing boundary terms do not satisfy the displayed full substitution. Thus no pointed rotation chart preserving all marked Hom follows from the full relation alone.
