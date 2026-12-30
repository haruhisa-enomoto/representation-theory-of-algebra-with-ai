# A perfect parity section inducing a Kronecker point costs at least 32 dimensions

Date: 2026-12-05T19:44:47+09:00
Agent: single-factor sprint agent
Status: proved/agent. Independent audit and owner check are outstanding.

Let B be the two-arrow Kronecker algebra with arrows x,y, let K=B[a;σ]/(a²) with σ(x)=qx and σ(y)=y, for q of infinite multiplicative order, and let Z be the radical-square-zero two-cycle. Fix an ordinary Kronecker point V with x=1 and y=λ for λ≠0, viewed over K with aV=0. Use one of the two simples S of Z. Put E=K⊗Z. Suppose D is an E–J bimodule for a finite-dimensional ordinary algebra J and v is a finite left J-module, with

    D perfect as a left E-module,      D⊗ᴸ_J v ≃ V⊠S.

Then dim D≥32. In particular any two-parity arm for the four-point construction with the two equal parity sections and these properties has dimension at least 64, independently of its right coefficient algebra or its cubic presentation. The two-coordinate-point arm in the [192-dimensional example](2026-12-05-184210-two-transverse-kronecker-coefficients-give-a-192-dimensional-arc-algebra.md) gives equality.

Put H=(k[a]/a²)⊗Z and let h=rad H. This is a Frobenius subalgebra of E, and E is free as a left H-module by the skew presentation. Restriction carries perfect E-modules to perfect H-modules. A finite H-module of finite projective dimension is projective, so D is projective over H. Each of the two indecomposable H-projectives has k-dimension four, since each cycle projective and the dual numbers both have dimension two. Consequently

    dim D = 4 dim D̄,      D̄ = D/hD.

The quotient E₀=E/(a,rad Z) is B⊗k². As a right E-module it is (H/h)⊗_H E, and E is free on the left over H. Thus E₀⊗ᴸ_E D=D̄, including the left E₀ and right J actions. Associativity gives

    D̄⊗ᴸ_J v ≃ E₀⊗ᴸ_E (V⊠S).

On either Z sheet the right side contains infinitely many pairwise distinct Kronecker point modules among its ordinary cohomology summands. In fact the relative right resolution of B over K uses successive copies of K with differential multiplication by a and the corresponding σ twist in the left B action. Tensoring with V kills the differentials and leaves the ordinary B-points of slopes q^{±m}λ in degrees −m, m≥0, with one fixed convention for the exponent sign. The usual cycle resolution reaches the original and opposite sheets in even and odd degrees, respectively; reduction to Z/rad Z kills those differentials too. For either sheet choose respectively cycle degree zero or one. Every skew degree m then occurs as a direct summand of some cohomology group on that sheet.

For comparison take a projective J-resolution of v on the left side. In either sheet its terms are in add(D̄_j) as ordinary B-modules, where j denotes that sheet. We show that dim D̄_j≤3 makes the preceding infinite set impossible.

For a Kronecker representation of dimension at most three, if both arrows are zero, all its summands and their complexes are semisimple. If the two arrows are independent, its dimension vector is (1,2) or (2,1), and it is an indecomposable with scalar endomorphisms. Thus the cohomology of any complex in its additive closure consists of copies of this same module. If the arrows are dependent and some arrow is nonzero, a fixed nonzero linear combination of x,y vanishes on the entire representation. The same linear combination annihilates the terms and the cohomology of any complex in its additive closure. This excludes all ordinary points except the single slope determined by that combination. These cases exhaust the possibilities over any field. Thus dim D̄_j≥4 on each sheet, so dim D≥4(4+4)=32.
