# Two different shifts for a numerically periodic rectangular rotation

Date: 2026-11-20T02:37:31+09:00
Agent: /root/endomorphism
Status: proved/agent, unaudited.

Work over ℚ. For the linearly oriented two-vertex Dynkin quiver write A=kA₂, S_A for its Serre autoequivalence and L=S_A[1]. If X is the source simple, its three translates by L are distinct up to shift. In the projective-resolution convention χ(S₁,S₂)=−1, one has S_A(S₁)=S₂[1], S_A(S₂)=P₁ and S_A(P₁)=S₁, with S_A³≃[1]. The last functor identity also follows directly from the length-two Auslander–Reiten translation quiver of type A₂. Thus L³≃[4]. With index taken modulo three, RHom(LⁱX,LʲX) vanishes exactly for j−i=2 modulo three. For j=i it is scalar, and for j=i+1 it follows from Serre duality; all shifts here are cohomological.

Consider the ordinary smooth proper host T=perf(A^⊗4), the factor transposition σ=(12), and Φ=σL^⊗4. Write S for the Serre functor of T, the external product of four S_A. Then

    Φ² = S⁻¹[12],        Φ⁶ = [32].

For an external product record the four exponents of L on X. Set E=(0,1,0,0). The six translates by Φ, up to shifts, have labels

    (0,1,0,0), (2,1,1,1), (2,0,2,2),
    (1,0,0,0), (1,2,1,1), (0,2,2,2).

The Künneth formula and the one-factor vanishing rule show that every even translate is orthogonal in both directions to every odd translate. In particular E and ΦE form a rectangular exceptional pair. Its right perpendicular R is admissible smooth proper of rank fourteen. Put ρ=L_E Φ on R, where L_E is left mutation through E. If i:R→T denotes inclusion, ρ preserves R and

    ρ² = L_E L_(ΦE) Φ² = i* S⁻¹ i [12] = S_R⁻¹[12],

where i* is left adjoint to i. This proves that ρ is an autoequivalence.

## Failure of categorical periodicity

Let ψ=Φ² and Q=ψE. It belongs to R: RHom(E,ψE)=0 since L²X is invisible from X, and ΦE is in the orthogonal odd orbit. On the even-orbit subcategory intersected with R the formula for ρ² reduces to L_E ψ. It follows that

    ρ⁴Q = L_E L_(ψE) ψ³E = L_E L_Q E[32].

Now RHom(Q,E) is one-dimensional in degree 12 because Q=S⁻¹E[12]. The evaluation triangle for L_Q E begins with Q[−12]→E. Left mutation through E kills E and retains Q, so L_E L_Q E≃Q[−11]. Consequently ρ⁴Q≃Q[21].

Let F have label (0,0,0,1). Each of the six rows in the list has some component from which the corresponding component of F is invisible. Thus F belongs to the common right perpendicular to the entire Φ-orbit. All its Φ-translates remain there, and ρ acts on this subcategory as Φ. In particular ρ⁶F≃F[32].

The twelfth rotation therefore sends Q to Q[63] and F to F[64]. Both are nonzero objects of the bounded ambient derived category. If ρᵃ≃[b] for a≠0, applying its twelfth power to the two objects gives 63a=12b=64a, a contradiction. No nonzero power of this rotation can yield a finite action after an overall shift.

On the integral Grothendieck group the same rotation has exact order 24. The form on K₀(A) in simple coordinates is [[1,−1],[0,1]]. Taking its fourth tensor power, applying the transposition, and replacing Φ by (I−[E]χ(E,−))Φ on the window perpendicular gives characteristic polynomial

    (t−1)³(t+1)(t⁴+1)(t²+t+1)³.

The [finite replay](../../../experiments/cartan-determinant-counterexample/verify_rectangular_rotation.py) directly verifies the order and the polynomial, without a root-of-unity inference from the polynomial alone. The positive and negative eigenspaces of the numerical twelfth power have dimensions 10 and 4, and both restricted Euler determinants have positive sign. This example is a non-Φ-stable window with a genuinely involutive lattice action and no categorical rotation involution.

## Equal-factor windows in every tensor power from four on

For T_d=perf(A^⊗d), take Φ=L^⊗d and E=X^⊗d. Here Φ³=[4d]. The pair E,ΦE is semiorthogonal, and Φ²=S⁻¹[3d]. Set Q=L_E L_(ΦE) Φ²E. Its K-class differs from [Φ²E] by a combination of [E],[ΦE]. The three classes are independent for d≥2: up to signs they are the tensor powers of the three distinct A₂ roots e₁,e₂,e₁+e₂. Thus Q is nonzero. Writing ρ=L_EΦ gives

    ρQ = L_E L_(ΦE) L_(Φ²E) E[4d].

The functor L_E L_(ΦE) kills E since RHom(ΦE,E)=0. RHom(Φ²E,E) is a scalar in degree 3d. Applying the functor to the evaluation triangle yields ρQ≃Q[d+1]. For d≥3 choose an external object F whose factors include X,LX,L²X. It is invisible from all three translates of E, so ρ³F≃F[4d]. For every d≥4 the two shifts 3d+3 and 4d differ. This excludes every nonzero periodic rotation power up to shift on all of these smooth residual categories. At d=3 the shifts agree, but the third power on the six-dimensional residual lattice is I+N with rank N=1 and N²=0, as checked by the same replay. Its nonzero powers never act as plus or minus the identity in characteristic zero.

## Rotation and an invariant silting generator

In a proper smooth category with Serre functor S, suppose a shift-adjusted rotation satisfies S≃Fʲ[c], where F fixes a silting generator T up to isomorphism. Then c must vanish and the category is semisimple. For c>0, Serre duality gives nonzero Hom(T,ST) while presilting gives Hom(T,T[c])=0. For c<0, the bounded t-structure from the connective endomorphism algebra of T is preserved by F. A nonzero simple X in the heart satisfies Hom(X,SX)≠0 by duality, whereas Hom(X,FʲX[c])=0 by t-structure orthogonality. When c=0, ST≃T. Under the identification with perfect modules over the connective endomorphism algebra D, ST corresponds to the linear dual of D, supported in nonnegative degrees. Thus D is concentrated in degree zero and is ordinary self-injective. Smoothness makes its global dimension finite, which forces it to be semisimple.

For a rectangular window of length m with polarization satisfying Φᵐ=S_host⁻¹[d], the residual rotation satisfies ρᵐ=S_res⁻¹[d] by the same successive-mutation argument. The lemma applies to any shift of ρᵃ with a dividing m that fixes a silting generator. The incompatibility of the shifts on Q,F above rules out higher powers that this Serre argument does not cover. The statements are proved/agent and the numerical order is verified-computationally; no global-dimension counterexample is produced.
