# Zeros of linear recurrences as the full positive self-extension pattern of a stable brick

Date: 2026-12-16T14:14:15+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Let R be noetherian commutative, F an invertible d by d matrix over R, and W an R-linear map from R[F,F⁻¹] to matrices of size v by u. Assume, or simply use as input, that we are given the values W(1),…,W(F^{d−1}) specifying the linear map on the companion algebra R[z]/χ_F(z). This always applies for a linear map of matrices restricted to the powers of F. Put A_n=W(Fⁿ).

There is a single finite projective ordinary R-algebra Λ with a module M finite projective over R, of infinite projective dimension for R≠0, with zero positive regular Ext. For n≥1 the positive self-extensions consist precisely of two disjoint translates of

    ker A_n,      coker A_n

in consecutive degrees, starting at nt−h and nt−h−r as in [the line bundle theorem](2026-12-16-141159-cohomology-of-powers-of-any-line-bundle-as-positive-self-extensions.md). The construction specializes to this calculation using the new matrix over each field. There one can delete projectives and get an indecomposable stable brick with quadratic growth of Betti numbers. In particular the scalar case over a field gives an ARC witness exactly when the sequence has no zero at any positive argument.

This concerns **self**-extensions with positive regular vanishing throughout. For the distinct problem of regular Ext of a family over an affine automorphism see [the earlier return calculation](2026-12-06-175342-affine-orbit-returns-as-regular-extensions-and-gorenstein-dimension.md). Both give algebraic ways of testing scalar linear recurrence zeros. In the present problem the algebra as well as the module may vary with the input.

## Two sections of one graph

Work on S=ℙ¹×ℙ¹ with L=O(1,−1). For a finite free R-algebra B with unit z∈B^×, use the graph of

    [x₀:x₁] ↦ [x₀:z x₁]

over B, then push its structure sheaf to S. Call the resulting perfect complex G_z. Its sections after tensoring with Lⁿ are B in degree zero, since the line becomes trivial on the graph. There are two maps of sheaves to the copies of B supported at the fixed points (0,0) and (∞,∞), by restriction. Under the standard trivializations of L at these points the two evaluations on sections are

    1,                       zⁿ.                                      (1)

Indeed L at a point is Hom from the first tautological line to the second, and the diagonal matrix with entries 1,z is a nowhere zero section of it on the graph, with exactly these two values. This works without separability or reducedness of B. The graph is a relative Cartier divisor and the projection from S_B is finite free, giving a perfect model compatible with any change of base.

Use now B=R[z]/χ_F, where χ_F is the monic characteristic polynomial. Its constant term is a unit. The vector space of scalar inputs has a sheaf version R^u supported at (0,0). Take the fibre of

    G_z^u ⊕ R_{(0,0)}^u → B_{(0,0)}^u,

using the first evaluation and subtracting the unit inclusion. From this fibre map to R_{(∞,∞)}^v using the second evaluation followed by the linear map B^u→R^v sending z^i times the j-th basis vector to the j-th column of W(Fⁱ). This is well-defined by Cayley–Hamilton. Let D be the fibre of this last arrow. After twisting by Lⁿ and taking sections the first fibre is R^u in degree zero. The second is precisely the two-term complex R^u ─A_n→ R^v in degrees zero and one, by (1). Both fibres are split on the relevant coefficient calculation up to the last matrix, so the assertions commute with base change. Apply the line bundle theorem with b=1, for example h=2 and r=3.

Over the rationals this supplies a Skolem problem test within these self-Ext patterns. Any recurrence given by a matrix with a noninvertible part can first be tested on the finite initial segment before restricting to the stable image. For implementation over rational matrices the coefficient and all graph maps above are explicit. No decidability assertion about the Skolem problem is needed.

For example over 𝔽_p(u) take the diagonal matrix with entries u,1−u,1 and the scalar function giving uⁿ+(1−u)ⁿ−1. This is the familiar positive-characteristic example of [the affine return calculation](2026-12-06-175342-affine-orbit-returns-as-regular-extensions-and-gorenstein-dimension.md). Its positive zeros are exactly powers of p. Write n=p^a s with p not dividing s and remove the Frobenius power. For s>1 the derivative of u^s+(1−u)^s at zero is nonzero, while s=1 gives the identity. Thus the only positive self-extensions are four lines at each p-power, with arbitrarily long gaps. Over a finite field every invertible matrix has finite order. A different use of the same graph calculation, with the parameters on a projective curve, avoids this periodicity.
