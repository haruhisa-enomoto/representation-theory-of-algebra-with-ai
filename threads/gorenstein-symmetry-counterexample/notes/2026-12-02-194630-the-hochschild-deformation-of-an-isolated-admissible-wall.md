# Hochschild deformation at an isolated admissible wall

Date: 2026-12-02T19:46:30+09:00
Agent: point_sets

Status: proved/agent for the necessary conditions. No wall or Gorenstein symmetry counterexample is constructed.

## From a localized return to a finite free dg algebra

Use the equal-characteristic zero curve setup in the [singular-fibre deformation note](2026-12-02-190609-a-singular-kernel-at-a-generically-invertible-translation-must-fail-to-deform.md). Complete at a point at which the special functor is a localization (its actual right counit is invertible) with a nonzero kernel, and the functor is an equivalence generically. Write O=k[[t]], k(s)=k, K=k((t)). Transport the target along the graph automorphism. The relative counit is an isomorphism over O: its cone on each finite vertex generator has zero derived reduction and vanishes by Nakayama. The projection onto the kernel is the fibre of the actual unit Id→RG. Denote this admissible O-linear component by W. It vanishes over K but its special fibre W₀ is nonzero. Both adjoints to the inclusion are available from the SOD and relative Serre duality. The same argument below applies directly to such an admissible supported component with these hypotheses.

Project the ambient additive generator to W and represent the result Y by a bounded complex of vertex projectives over the smooth family. The dg algebra C=End(Y) is a bounded graded finite free O-module. Its unit can be made constant in a choice of O-basis since the special fibre of Y is nonzero. Perf(C) represents W, and passage to k and K gives its fibre categories. Properness is clear. Relative smoothness follows by restricting the finite resolution of the ambient diagonal to the full component on both arguments: elementary tensor factors become representable perfect component modules by the two adjoints. The restricted diagonal is the component diagonal. Thus
  E=RHom_(Cᵉ)(C,C)
is perfect over O and computes relative Hochschild cochains after derived base change to k, K and O/(t^r). These assertions can equally be formulated using the perfect projection bimodule.

Let ν be the least positive r for which t^r·1=0 in HH⁰(C/O). This exists since E is perfect and its generic fibre vanishes; its unit is nonzero by reduction to the nonzero special category. In particular t^ν kills all of H*(E) by multiplication. The universal coefficient sequence
  HH⁻¹(C₀/k) → Tor₁^O(HH⁰(C/O),k) → 0
shows HH⁻¹(W₀)≠0. This is a statement about the actual centre of the component, stronger than negative maps of an arbitrarily chosen object.

## The Kodaira–Spencer class and its order of vanishing

Trivialize the graded O-carrier of C and put its differential and product in the normalized Hochschild codifferential m(t), so the Hochschild differential is [m(t),−]. In these coordinates the derivative m′(t) is a cycle of Hochschild degree two, since [m,m]=0. Its class κ is the formal Kodaira–Spencer class in the direction ∂/∂t. Bounded finite free terms permit coefficientwise differentiation. The multiplication cochain itself need not be normalized; its derivative is normalized in a unit-preserving trivialization.

There is a normalized cochain a(t) of degree −1 with [m,a]=t^ν·1. Differentiate this equation and reduce modulo t^ν. The reduced a is a true cycle. In the relative Hochschild cohomology of C⊗O/(t^ν) this gives
  [κ,a]=ν t^(ν−1)·1
with the normalization [m,−] as differential. A change of bracket convention can change the sign. The class on the right is nonzero: the natural map H⁰(E)/t^ν→H⁰(E⊗ᴸO/(t^ν)) is injective and ν was minimal. Passing to this artinian quotient is important, because a was not necessarily a cycle over O.

In a bounded graded-commutative algebra over a characteristic-zero field, or over a commutative Q-algebra, an even derivation D sends a positive even element z to a nilpotent. Indeed z is nilpotent, and applying D^n to z^n=0 modulo the ideal (z) shows n!(Dz)^n∈(z). Since z is even and nilpotent, (z) is nilpotent. This argument also works for z of arbitrary even degree if it is already known to be nilpotent.

The Gerstenhaber derivation given by a has even degree −2. If κ=t^(ν−1)ζ in HH²(C/O), reduce ζ to the artinian base and apply that derivation. Its value on ζ is nilpotent. The displayed equation then gives t^(ν−1) times a unit equal to zero, a contradiction. Thus
  κ ∉ t^(ν−1) HH²(C/O).
In particular ν≥2. If ν=2, κ has nonzero reduction in HH²(W₀) by the universal coefficient injection. More generally κ∈t^j HH²(C/O) forces ν≥j+2. A presentation trivial through t^j, in the sense m(t)=m(0) modulo t^(j+1), satisfies that sufficient divisibility condition: m′(t)/t^j is a cycle because the cochain carrier is t-torsion-free.

## Higher brackets must produce the reduced unit

Write H=HH*(W₀) and give H[1] any minimal L∞ model of the normalized Hochschild cochain dg Lie algebra, with the linear identification inducing the identity on H. Its binary bracket is the Gerstenhaber bracket. Transfer the Maurer–Cartan element m(t)−m(0) across this model. The result up to gauge is a deformation γ(t)∈tH²[[t]] and the complex computing E is quasi-isomorphic to the tangent complex
  (H[[t]], d_γ),  d_γ(a)=Σ_(j≥1) ℓ_(j+1)(γ,...,γ,a)/j!.
Here the notation for degrees is the unshifted Hochschild one. For the completed Maurer–Cartan comparison apply Dolgushev–Rogers to the complete filtered Lie algebras tL[[t]], with the t-adic filtration: a quasi-isomorphism over k is a quasi-isomorphism on every positive filtration term. The twisted linear map of tangent complexes is a quasi-isomorphism as well: it reduces to the original quasi-isomorphism on all associated graded pieces; induct on the truncation and take the inverse limit of the complete complexes with surjective transitions. Gauge transport acts identically modulo t. The normalized bar cochains of the free graded carrier are the t-adic power series in the special bar cochains, since products over arities commute with taking these series. Smoothness provides agreement of this result with the relative finite diagonal model and its generic localization. These steps use standard homotopy transfer over k before completing.

Lift the relative identity to a tangent cocycle u(t)=1+O(t). Since it has torsion order ν there is a(t)∈H⁻¹[[t]] satisfying
  d_γ a = t^ν u(t).
These are minimal-model cochains, distinct in general from the previous normalized bar primitive. On the Laurent series cup algebra H((t)), the binary bracket [γ(t),a(t)] is, up to sign, the value of the degree −2 even derivation given by a(t) on the nilpotent positive element γ(t). It is nilpotent in H⁰((t)); hence it has zero image in H⁰_red((t)), where H⁰_red=H⁰/nilrad(H⁰). This last algebra is reduced after extension to k((t)), since H⁰ is finite dimensional and k has characteristic zero. Consequently, with π:H⁰→H⁰_red,
  π Σ_(j≥2) ℓ_(j+1)(γ,...,γ,a)/j! = t^ν πu(t).
The coefficient of t^ν on the right is 1. Thus some higher operation of arity between 3 and ν+1 contributes to this scalar class in every minimal model. At the least possible exponent ν=2, writing γ=tγ₁+…, a=a₀+…, we have precisely
  [γ₁,a₀]=0,    ½ π ℓ₃(γ₁,γ₁,a₀)=1.
The ternary expression uses the indicated twisting convention. The ℓ₃ in different minimal coordinates need not agree, but the existence assertion applies in each model after the corresponding deformation and primitive have been transferred.

In particular the Hochschild cochain dg Lie algebra of W₀ cannot be formal. Even a model in which all higher brackets are multiderivations for the actual cup product on H is excluded. To see the latter, fix the other j−1 copies of γ and a, and evaluate the higher bracket on its remaining γ slot over k((t)). It is an even derivation of degree −2 taking a positive nilpotent element to a nilpotent in H⁰((t)). Each such term separately projects to zero, contradicting the equation. This tests higher structure in a derived phantom; it does not assume that every homotopy Gerstenhaber model has strict multiderivations on its cohomology cup algebra.

Source provenance: the isolated-localization setup and admissibility necessity are the parent session's 2026-12-02-190609 note. The calculations with the relative unit, its annihilator and the higher brackets are by point_sets; the parent independently obtained the negative-Hochschild and first-order bracket approach. The external input on filtered Maurer–Cartan transport and twisting is V. Dolgushev and C. Rogers, A Version of the Goldman–Millson Theorem for Filtered L∞ Algebras, arXiv:1407.6735v2, the filtered comparison theorem and the subsection on twisting (the local source has the theorem statement at lines 505–525 and the twisting formulas at 853–887). The higher-bracket isolation criterion is not attributed to that paper.
