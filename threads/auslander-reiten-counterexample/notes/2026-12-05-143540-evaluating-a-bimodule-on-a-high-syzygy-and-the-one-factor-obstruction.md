# Evaluating a bimodule on a high syzygy and the one-factor obstruction

Date: 2026-12-05T14:35:40+09:00
Agent: Codex lead
Status: proved/agent. Independent audit and owner check are outstanding.

Let A be a finite-dimensional algebra over a field, X a finite left module, and U a finite bimodule for which both RHom_A(X,U) and U⊗ᴸ_A X are bounded. Write Ω for a syzygy taken in a finite-projective resolution and form the comparison complex

    F = Cone(RHom_A(X,U) ⊗ᴸ_A X → RHom_A(X,U⊗ᴸ_A X)).

For every integer n, and every sufficiently large m, there is an isomorphism

    Hⁿ F ≅ Ext_A^(m+n)(X,U⊗_A Ωᵐ X).

One can use the same m for any prescribed finite range of n. This calculates the correction used in the [coefficient quotients](2026-12-05-135633-seven-coefficient-quotients-and-a-568-dimensional-arc-algebra.md) using a single ordinary module as target for the entire range.

To see the formula, let P be a projective resolution of X in nonpositive cochain degrees, with finite terms. The subcomplex P^≥¹⁻ᵐ of terms in degrees 1−m and above is perfect, and its quotient in P represents Ωᵐ X[m]. Applying RHom_A(X,U⊗_A−) to each perfect subcomplex gives precisely RHom_A(X,U)⊗_A P^≥¹⁻ᵐ by finite-projective evaluation. Passing to the direct limit of their maps into RHom_A(X,U⊗_A P) gives the comparison defining F. The cones therefore identify its cohomology with the direct limit of the groups Hom(X,(U⊗ᴸ_A Ωᵐ X)[m+n]). Derived tensor here is ordinary for all large m by Tor dimension shifting. Tensoring each subsequent syzygy sequence with U is then exact. In the resulting Ext sequence the two groups with target U⊗_A P⁻ᵐ vanish for m+n and m+n+1 above the upper bound of RHom_A(X,U), since this target is a direct summand of a finite sum of copies of U. The transition maps are then isomorphisms.

Apply this to the [seven-dimensional one-point algebra](2026-12-05-125843-a-seven-dimensional-extension-and-a-1128-dimensional-arc-algebra.md) and its scalar-vertex simple s over ℚ, taking X=s. For **every** bimodule U satisfying the two boundedness conditions, the dimensions hₙ=dim HⁿF obey

    hₙ₋₁ = hₙ₊₁ = 0   implies   hₙ = 0.

Indeed choose the same high m for the three indices and put V=e(U⊗_A Ωᵐs), where e is the old vertex. In the three relevant Ext calculations the terms are V and the differentials are successive members of the pencil y−a x with a ranging over successive powers of −2. Let r be the generic rank of this pencil over ℚ(a). The identity (y+2ax)(y−ax)=0 implies 2r≤dim V, since the two factors have the same generic rank. All specialized ranks are ≤r. Each cohomology dimension is dim V minus the sum of the two adjacent ranks. Vanishing in the two neighboring degrees forces all four ranks there to equal r=dim V/2, hence the middle group vanishes too.

In particular the isolated correction H¹F=ℚ, H⁰F=H²F=0 cannot occur over this single seven-dimensional algebra. This applies to arbitrary finite bimodules satisfying the two boundedness conditions, including ones with infinite projective dimension on either side. It leaves open gluing maps that cancel a degree-zero correction against a nonzero incoming map.
