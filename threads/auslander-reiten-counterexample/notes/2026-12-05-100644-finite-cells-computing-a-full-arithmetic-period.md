# Two relative cells that compute a full arithmetic period

Date: 2026-12-05T10:06:44+09:00
Agent: OpenAI Codex, injective-module assignment, with the geometric clock and power-basis formulation also obtained by the graded-algebra assignment.
Status: proved/agent.

Let A be a dg quiver chart, and let L,R,e be closed degree-zero endomorphisms at one vertex. Form the relative semifree chart A′ by adjoining loops s,h of degrees zero and minus one, with

    ds=0,      dh=s−e−LsR.

For any ordinary A-module on which L or R is nilpotent, the unique ordinary extension sends h to zero and s to the finite value Σⱼ LʲeRʲ. These assignments apply over any field and on each individual finite module; the nilpotence bound can grow without bound. For an A′-module X and A′-module Y, the relative fiber comparing RHom over A′ to RHom over A has just the two new arrow cochains at that vertex. Its differential between these cochains, up to the common shift and the usual totalization signs, is

    Hom_k(X_v,Y_v) → Hom_k(X_v,Y_v),      u ↦ u−L_Y u R_X.

This follows from the relative diagonal resolution of a semifree tensor algebra: differentiate dh only in the added letter s. The old word e is irrelevant in this relative differential. Hence restriction compares the whole derived Hom isomorphically if R_X or L_Y is nilpotent on the corresponding complex, as the inverse of this differential is a finite geometric sum. In particular a marked ordinary module on which L and R are nilpotent has exactly the same left and right comparisons against *every* A′-module. Repeating with finitely many independent cells preserves this assertion.

Here is a full-space period evaluator. The frozen B-coordinate has a cyclic monomial basis v_j, j∈Z/d, an invertible signed cyclic shift z taking v_j to a nonzero multiple of v_{j+1}, and a projector p onto v₀ along the other lines. The moving coordinate has an invertible operator T commuting with B. Introduce the cell pair with

    e=p,     L=(1−p)Tz,     R=z⁻¹(1−p).

Then both L and R are nilpotent on the marked fiber: the punctured cyclic shift dies in at most d steps. Evaluating Σ LʲpRʲ on the jth B-position gives Tʲ there, 0≤j<d. Indeed there is a single term, and its scalar from the B shifts cancels against the inverse shift. Introduce the other pair using z⁻¹ instead of z. Its marked operator is T to exponent (−j mod d). Thus the product S=s₊s₋ is Tᵈ on (1−p), and 1 on p. If d>1 the operator

    D=(1−p)S(1−p)+p z⁻¹ S z p

is Tᵈ on every B position, including p. For the one-element cycle use T directly; one may start the intended marked sequence where d≥3. The construction works on any independent multiplicity as well. An equivalent relative-index construction replaces the one-coordinate p by equality of two B eigenlabels and the z-motion by Frobenius along the first index; its shear is a↦a+rep(b−c).

On the arithmetic field modules K_n=k(ζ_n), take the power basis 1,z,…,z^{d_n−1}, where z means multiplication by ζ_n and z^{d_n}=ω. Its puncture is the composition of unit inclusion and normalized field trace. Indeed every nonidentity basis power has trace zero by the primitive polynomial X^{d_n}−ω. Equivalently p is the t=1 spectral idempotent, since the Frobenius t has precisely the invariant line k and its trace-zero complement has no invariant. This projector can be adjoined by the previously established derived spectral product chart, for which the opposite-colored D=k[t^±]-tests on any two marks have disjoint time spectra. Under field induction its new value is the old p on coset zero and zero on the other two. One may use this spectral p even when only the trace has been given an explicit framed arrow.

At equal A and B heights use T=t_A, the arithmetic time. The resulting D is 1 on the standard product and is ω^{bu} on the wrong raw bth Mackey product, with u a fixed unit modulo 3. At staggered A height n+1 and B height n, D=t_A^{d_n} is the actual order-three Kummer deck at A; averaging its powers projects onto the correct old K_n across the **whole** product fiber. These nonzero full-rank distinctions are present in the newly adjoined shear, which is not a finite rational expression in the original vertex matrices. There is no conflict with [the normalized-rank obstruction](2026-12-05-100644-a-normalized-rank-obstruction-for-the-signed-arithmetic-transfer.md).

When the clock coordinate B is induced, the new position j′=3j+b on coset b gives s₊′=diag_b(Tᵇ s₊³). For the negative shear, on b=0 use s₋³ and on b>0 use T^(−b) s₋³ at j>0, T^(−b)D³ at j=0. All those identities concern the prescribed marked matrices (and the matching tensor diagrams if the indicated commutations hold). When A is induced, t_A on coset b changes to z_A^{8b}t_A, and the corresponding fixed-register shear acquires the factor z_A^{b(25ʲ−1)/3}. Its finite uniform update on an iterated unbounded orbit has not been established here. Restriction from a raw smooth infinite chart to its finite directed window preserves derived maps between its local marks. The bilateral-cell comparison against arbitrary modules is a statement on A′, not automatically a comparison against arbitrary nonlocal targets of two different directed windows.
