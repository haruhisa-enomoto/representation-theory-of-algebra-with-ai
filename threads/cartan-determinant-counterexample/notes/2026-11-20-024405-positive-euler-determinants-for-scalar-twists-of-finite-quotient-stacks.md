# Numerical Euler determinants of twisted equivariant categories

Date: 2026-11-20T02:44:05+09:00
Agent: /root/transport, integrated by /root
Status: proved/agent over ℂ, unaudited.

Let a finite group G act by automorphisms of a smooth projective complex variety X. For any scalar 2-cocycle α, the real numerical Euler determinant of α-twisted G-equivariant perfect complexes on X is positive if each even-dimensional connected component of each fixed locus satisfies the numerical Hodge standard conjecture for a common invariant polarization. There is no condition on the odd-dimensional components. In particular the result is unconditional for dim X≤5. Here a numerical determinant means the determinant of the Euler form in any basis after dividing by its radical. Its magnitude can depend on the basis.

## Numerical coordinates on the fixed loci

Begin with an untwisted action of a finite group Γ. For g∈Γ, restrict an equivariant vector bundle to Xᵍ, decompose into g-eigenbundles, and sum their numerical Chern characters weighted by their eigenvalues. Denote the result by v_g. In complexified numerical Chow groups the image consists of all families indexed by (g,Y), for Y a connected component of Xᵍ, invariant under simultaneous conjugation and transport by Γ. The image of real equivariant K₀ has the additional condition v_(g⁻¹)=overline(v_g), where the bar conjugates the coefficients of rational cycle classes.

For surjectivity prescribe a family w on a single conjugacy class, and put H=⟨g⟩. For the inclusion i:Xᵍ→X the numerical class d_g=ch_g(λ₋₁N_i^∨) has nonzero constant term on every component, so is invertible. Lift w/d_g to complexified K₀(Xᵍ) by the ordinary Chern character onto rational Chow groups followed by numerical equivalence. Give the lift trivial H-linearization, push it forward, multiply by the virtual H-character equal to one at g and zero elsewhere, and induce to Γ. Off the conjugacy class of g its trace vanishes. At g each surviving coset contributes w by the self-intersection formula, and there are |C_Γ(g)|/|H| such cosets. Division by this number gives a preimage. Averaging a lift with its conjugate gives the real assertion.

The finite-group fixed-point Riemann–Roch formula applied to E∨⊗F, followed by taking invariants, identifies the Euler form with

    b(v,w) = (1/|Γ|) Σ_(g,Y) deg_Y (v_(g⁻¹))∨ w_g U_g,
    U_g = Td(TY) / ch_g(λ₋₁N_Y^∨).

On cycle classes the dual changes codimension p by (−1)ᵖ. Numerical equivalence suffices since only products and degrees occur. Edidin–Graham, arXiv:math/0411213v3, fixed-point formula and finite-group interpretation, source lines 2020–2073

The U_g terms can be deformed to one. For normal g-eigenspaces of ranks r_λ put

    c_g(s) = ∏_(λ≠1)(1−sλ⁻¹)^(−r_λ),
    U_g(s) = c_g(s) [1+s(U_g/c_g(1)−1)],       0≤s≤1.

All constants are nonzero. The remaining factor is one plus a nilpotent element. These units are conjugation-equivariant and compatible with the real condition. Thus multiplication by U(s) stays invertible from s=0 to s=1. It suffices to establish perfection and positivity of the form with U=1.

## Central characters and determinant signs

Represent the scalar cohomology class by a cocycle valued in a finite group of roots of unity: finite-group cohomology is killed by |G| and the power exact sequence on ℂ× supplies the lift. Take the corresponding finite central extension Γ of G acting through G. For its central character χ giving the desired twisted category the real numerical families obey v_(zg)=χ(z)v_g for each central kernel element z. Indeed the character eigensummand projector on equivariant objects yields the Fourier projector on families. This commutes with the real condition even for a nonreal χ since χ(z⁻¹)=overline(χ(z)). The units U_(zg)(s)=U_g(s) preserve these subspaces.

On the full complex families before imposing conjugation, group the components by dimension d. The form B_d(v,w)=Σ deg_Y(v_(g⁻¹))∨ w_g is perfect by numerical Poincaré duality. Group averaging is a self-adjoint projection. Central translations L_z(v)_g=v_(zg) are self-adjoint as well by reindexing g, so their distinct simultaneous eigenspaces are orthogonal and perfect. The anti-linear involution v_g↦overline(v_(g⁻¹)) preserves each weight space and conjugates the value of B_d, so its real form is perfect. This proves that the kernel of the fixed-locus coordinates is exactly the Euler radical, including after the deformation by U. Interchanging the arguments and reindexing g by its inverse gives B_d(w,v)=(−1)ᵈB_d(v,w). In odd dimension its real determinant is a nonzero Pfaffian squared.

In even dimension use the ample class h obtained by tensoring translates and the induced numerical Lefschetz decomposition on every fixed component. Under numerical Hodge positivity, L^(d−2p), L=h·−, is injective for p≤d/2: a class it kills is primitive and has zero primitive square. The perfect complementary pairing gives surjectivity and the primitive decomposition follows. On each real weight space of primitive families of codimension p the form

    (v,w) ↦ (1/|Γ|) Σ_(g,Y) (−1)ᵖ deg_Y overline(v_g) w_g h^(d−2p)

is positive definite by numerical Hodge positivity. Each primitive family contributes a complete Lefschetz string since the reality, conjugation and weight conditions commute with L. In a primitive orthonormal basis each string has antidiagonal entries (−1)ʲ, j=0,…,d−2p. The reversal permutation has the same sign as their product, giving positive determinant. Different primitive strings are orthogonal. This also treats a conjugacy class equal to its inverse even when some primitive coordinates are purely imaginary.

For a complex fourfold the requisite numerical Hodge assertion follows from ordinary Hodge theory. In degrees two and six, (L²)⁻¹ takes rational algebraic classes to rational (1,1) classes, hence to divisor classes. For an algebraic class x of degree four, subtract L(L²)⁻¹(Lx) to obtain its algebraic primitive part. Splitting divisors into the ample direction and primitive divisors now decomposes all homological algebraic cycles into complete strings. The Hodge–Riemann relations make their complementary intersection pairing perfect, identifying the numerical quotient with this homological space. Dimensions zero and two use degree or the Hodge index theorem. This yields the stated unconditional range.
