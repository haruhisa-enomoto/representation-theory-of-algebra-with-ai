# Changing the finite graded Euler obstruction and what survives the change

Date: 2026-12-08T17:29:28+09:00
Agent: OpenAI Codex, elementary successor assignment.
Status: proved/agent with the range and extraction qualifications stated below. No independent or owner review.

The setting is the three-vertex torus-law diagram in [integral torus-character law](2026-12-08-160830-the-torus-character-law-and-its-strict-successor-in-a-three-vertex-finite-presentation.md). All matrices act on vertex dimensions in the order E,B,C. Its successor and its two ungraded Euler values are

    T=(1,0,0;1,1,0;0,1,1),       E_c(1)=0,      E_f(1)=P=e₁e₁ᵗ.

Both graded Euler matrices have constant term I. For any one such positive-weight finite free presentation the same-layer Kan error on the constant-in-layer modules has generating matrix

    M(t)=[E(t)⁻¹ Tᵗ E(t) T−I]/(1−t).

The corresponding marks of heights 0,1,2 form an integral dimension-vector basis. A terminal window beyond the support of M therefore gives Euler equality on all marks. The last section of [integral torus-character law](2026-12-08-160830-the-torus-character-law-and-its-strict-successor-in-a-three-vertex-finite-presentation.md) proves that each original M has a positive real pole. This note gives two simultaneous replacement windows in which M is polynomial, then identifies why the same replacements still cannot give homological return if their decorations are equivariantly split. All arguments are integral.

## Euler interpolation by contractible pairs

Let E₀(t) be a finite positive-weight free cellular presentation over finitely many vertices. Every matrix polynomial E₁(t) over ℤ such that E₁(0)=E₀(0), E₁(1)=E₀(1) is the graded Euler matrix of a finite cellular enlargement equivalent to the original after links are identified. Indeed each entry of the difference is a finite integral sum of tⁱ−tⁱ⁺¹, i≥1. For a positive copy from vertex a to b, add two free parallel symbols u,v with du=0, dv=u, deg(u)=−1, deg(v)=−2 and weights i,i+1. A negative copy uses deg(u)=−2, deg(v)=−3. Here E subtracts the virtual letters, so the signs have the stated effect. The differential is weight-nonincreasing and the finite homogenization replaces dv by a composition of u with one link. After link identification the new two-term symbol complex is contractible. The folded free category splits as the old words plus words containing new symbols, with each fixed number of new symbols a tensor word in the old category and the contractible symbol complexes. Contract the first new factor. This proves the quasi-equivalence over ℤ, with split acyclic pairs at the level of their resolutions. Projective dimensions at vertices and all ordinary degree-zero arrows are unchanged. These additions can be made over a common subcategory and supplemented on the full subcategory by its own pairs. The resulting presentation is still finite and its map from common to full remains inclusion before homogenization when the actual common decorations have been shared.

## A polynomial error for both charts

Write N=T−I, R=(Nᵗ)²=e₁e₃ᵗ and take

    Q=(0,0,1;1,−1,0;1,0,0).

Its determinant is one, TᵗQT=Q and RQ=P. There is an explicit polynomial unimodular path U(t) from I to Q. With Lᵢⱼ=I+tEᵢⱼ, L̄ᵢⱼ=I−tEᵢⱼ and Wᵢⱼ=Lᵢⱼ L̄ⱼᵢ Lᵢⱼ, put

    U(t)=L₂₃ W₂₃² W₁₃.

Indeed Wᵢⱼ(1) is the signed interchange on axes i,j with off-diagonal entries 1,−1. Squaring W₂₃ gives diag(1,−1,−1), and the last row of Q is e₁ᵗ. Both U and its inverse have degree at most ten, by their elementary factors. Define

    E_c′(t)=(1−t)U(t),
    E_f′(t)=((1−t)I+tR)U(t).

They have the two desired special values. Since R commutes with Tᵗ, both Kan errors equal the same polynomial

    M′(t)=[U(t)⁻¹ Tᵗ U(t) T−I]/(1−t).

The numerator vanishes at t=1 and has degree at most twenty. Consequently M′ has degree at most nineteen. Both E′ have degree at most eleven. The preceding pairs therefore give presentations of weight at most eleven whose raw same-layer Kan graph has the desired Euler value in *every layer starting at 20*, on all dimension vectors. For a genuine truncated Kan calculation take small source width at least eleven and start the terminal target readout at layer 20 or later; the projective coefficient vector E′(t)Tm is already supported on layers at most eleven. All these bounds are sufficient, without an optimality assertion.

For the compatible enlargement, first decorate both old charts by the pairs taking E_c to E_c′. The original full relative row contributes tʷP (w=8 in the listed finite presentation), so the remaining required full-only difference is

    t R U(t)−tʷP.

Its constant and its value at 1 vanish, so precisely the same integral adjacent-difference construction realizes it on the full side. The new common-to-full inclusion has the original single root-specialization cell and these formally contractible pairs. Its folded relative model still reduces to the single root. The finite-window relative difference now also has the auxiliary cells; thus the unsplit finite one-socle realization of the old window does not follow from this Euler argument.

## Why split pairs cannot give a homological return

In the preceding enlargements send every new symbol to zero under the successor. This is a genuine weight-nonincreasing dg substitution on the presentations, compatible with the marked modules, with the old inclusion and with projection back to the old symbols. The old *counit cone itself* is a retract of the new counit cone after restriction to the old target, at every finite terminal padding. This follows from the following general observation.

Consider dg functors f:C→D and f′:C′→D′ (additive hulls allowed), old-chart inclusions i_C,i_D and dg retractions p_C,p_D, with both squares commuting. Let M be a diagram on D and M′=p_D* M its pullback. On an old output object d the derived Kan value of f at f* M is computed by the two-sided bar on D(f(−),d), the source category C and the restricted module. Every tensor factor embeds into the corresponding larger bar via i_C,i_D, using the compatibility of the marks, and retracts via p_C,p_D. The two composites give the identity on the original bar. They preserve its face and degeneracy maps, shifts, and the final action to M(d), since the two squares commute; the same properties hold in the normalized bar. Thus the counit map, and hence its mapping cone, is a retract of the larger one. This argument also holds on any restricted slice of the output. It applies to the finite homogeneous windows even though dv=u times a link has ceased to be a contractible pair there.

By the pole obstruction on the old charts, in every larger terminal window of width at least eight some entry of an old counit cone has nonzero Euler characteristic on at least one of the three basis marks. Its image as a direct summand of the enriched cone is nonzero. In particular the new true Kan adjoint still fails to return these marks simultaneously, even throughout ranges where its entire Euler error vanishes. This isolates the failure of Euler equality as a sufficiency test, and shows that a successful decoration would have to break at least one of the two equivariant retraction squares (or use a different bimodule). The proposition applies to any action on the added pairs that keeps both squares commuting, not just the zero substitution.
