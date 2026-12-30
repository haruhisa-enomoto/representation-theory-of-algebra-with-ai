# Every rigid join has a finite ordinary path cover

Date: 2026-12-16T15:49:57+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check.

Let Vᵢ be nonzero finite right modules over finite-dimensional k-algebras Aᵢ for i=1,2. Form their usual join (T,X) by deleting the common source in the tensor product of their one-point extensions. Let Eᵢ=Ext*_{Aᵢ}(Vᵢ,Vᵢ) and let Ēᵢ denote the vector-space quotient by k·1.

**Theorem.** Over any field the following conditions are equivalent.

1. There is a finite-dimensional algebra surjection P→T for which the inflation of X is exceptional.
2. Ext¹_T(X,X)=0.
3. At least one End_{Aᵢ}(Vᵢ) is k.

When these hold, one can realize the canonical fibre F=X⊗ᴸ_P T, with H⁰F=X and all other cohomology in add X. Its dg endomorphism algebra over T is the free algebra with zero differential on the graded dual of Ē₁⊗Ē₂. Thus each pair of reduced basis classes in degrees a,b gives a letter in degree −a−b. This includes unbounded self-Ext on either arm. If k has a unit of infinite order, a finite surjection onto T can also make X itself exceptional of infinite grade, with this same fibre. No bounded-dual or Hochschild-lift hypothesis is needed on either input.

The [ordinary join formula](2026-12-05-212508-the-derived-endomorphism-algebra-on-the-join-of-two-modules.md) gives the equivalence of 2 and 3: X is a scalar brick and

    REnd_T(X) ≃ k ⋉ (Ē₁⊗Ē₂)[−1],                                       (1)

with zero products on the shifted part. Thus the claim on the fibre algebra follows from [the path fibre as the regular module over the Koszul dual](2026-12-16-154445-the-canonical-path-fibre-is-the-free-module-over-the-koszul-dual.md#3-words-on-a-wedge-including-the-single-cubic). Inflation along a surjection is fully faithful on modules and reflects splittings, giving 1⇒2. We prove 3⇒1 by producing a single rigid simple and an exact functor inducing the self-Ext isomorphism. The [transfer theorem](2026-12-16-154611-a-finite-surjection-is-equivalent-to-representing-the-canonical-fibre-by-a-derived-tensor.md) then gives the ordinary surjection with the prescribed fibre and the stated regular correction.

## 1. A simple carrying all the extensions between two modules

Take any finite-dimensional algebra B and finite right B-modules M,Y. Put N=DY with D the k-dual. Use two idempotents p,e with diagonals

    R = [ k      M           ].
        [ N      B ⊕ (N⊗ₖM)  ]

Use the given module actions, put MN=0 and keep the product NM as the indicated tensor. This is the [construction retaining one order of products](2026-12-14-054636-one-first-kernel-realizes-every-arc-comparison-on-the-regular-module-of-its-endomorphism-algebra.md#freeing-one-product) with the zero pairing. Alternating words of length three vanish. The ideal RpR is Rp⊗ₖpR by multiplication, and R/RpR=B. Write a bar for inflation from B. With S the simple at p we have

    0 → M̄ → pR → S → 0,             0 → N⊗ₖpR → eR → B → 0.

Tensor the latter sequence on the left with M in the derived category over B, using the displayed B subalgebra of eRe. Mapping the resulting triangle into S kills its middle term by adjunction, since Se=0. Applying the first sequence as well gives

    Hom_R(S,S)=k,       Ext¹_R(S,S)=0,
    Ext^{n+2}_R(S,S) ≅ Extⁿ_B(M,Y)       (n≥0).                           (2)

These calculations work in the bounded-above derived category. In particular M⊗ᴸ_B N may be unbounded to the left.

Here is a relative form that specifies the image of every class. Fix a target algebra T, a finite B–T-bimodule K projective on the left, and the following data over T:

    U=M⊗_B K,           0→U→Z —p₀→ X→0 of class r,
    η∈Ext¹_T(Y⊗_B K,Z).

There is a k-linear exact functor from mod R to mod T carrying S to X, with the image of the class for g∈Extⁿ_B(M,Y) in (2) equal, up to the shift sign, to

    X —r→ U[1] —g⊗K→ (Y⊗_B K)[n+1] —η→ Z[n+2] —p₀→ X[n+2].            (3)

To construct it, the tensor–Hom adjunction identifies η with the class of a B–T-bimodule extension

    0 → N⊗ₖ Z → H₀ → K → 0.

Indeed RHomₖ(Y,Z)=N⊗ₖZ and Y⊗ᴸ_B K=Y⊗_B K. Use an R–T-bimodule H with pH=Z, eH=H₀. The N action is the inclusion in this sequence. The M action on H₀ goes by the quotient to K, then by U→Z. This gives MN=0 and the required action of NM. On the left H is projective. Choose a B-linear splitting at K and a k-linear splitting at X. They give

    H ≅ (Re⊗_B K) ⊕ (Rp⊗ₖX)

as left R-modules, where the U summand lies at p and its N multiples are N⊗U in H₀. This can also be checked by the two projection maps onto K and X. Thus −⊗_R H is exact. It takes the first sequence to the one defining r and the second to the extension defining η. In the derived triangle for M the new connecting map is therefore

    M⊗_B K → (M⊗ᴸ_B N)⊗ₖ Z[1].

Pairing M⊗ᴸ_B N with g, by g⊗N followed by evaluation Y⊗ᴸ_B N→k, gives η after g⊗K. This is naturality of the connecting map and precisely the adjunction defining η. Following with p₀ gives (3). In particular the calculation controls the map induced by the exact functor, not just the two lists of dimensions.

## 2. Discarding chosen degree-zero maps

We use a small observation that applies to any pair L,Q of finite right modules over a finite algebra C. For any subspace D₀⊂Hom_C(L,Q) one can pass to a triangular extension C′ of C and modules M′,Y′ restricting to L,Q, so that

    Extⁿ_{C′}(M′,Y′) → Extⁿ_C(L,Q)

is an isomorphism for n>0 and injective onto a complement of D₀ for n=0.

Choose a basis of the dual of D₀ among the functionals f↦ℓⱼ(f(xⱼ)) with xⱼ∈L and ℓⱼ∈DQ. This is possible since such evaluations separate maps. Use one independent sink per chosen functional and a copy of the left regular C as the column into each sink. Thus a module consists of an old module with k-linear maps of its underlying space into the sink spaces. For M′ use L→L/kxⱼ, and for Y′ use ℓⱼ:Q→k. The derived maps are the fibre of

    RHom_C(L,Q) ⊕ ⨁ⱼ Homₖ(L/kxⱼ,k) → ⨁ⱼ Homₖ(L,k),

where the component map in degree zero is ℓⱼ f minus the functional from the quotient. Indeed the induction at the old vertex surjects to M′ with kernel the lines kxⱼ on the sinks, giving the same fibre after cancellation of the quotient terms. The columns are free on the left. The difference map is onto on H⁰, and the kernel projects isomorphically onto the common kernel of the evaluations. This proves the assertion. The new freedom relative to the [one-vertex injective test](2026-12-16-144047-killing-all-positive-self-extensions-when-a-brick-is-generated-on-one-dimensional-components.md#1-one-extra-vertex-before-the-square-zero-extension) is that *both* modules in this auxiliary pair can change. No idempotent with a one-dimensional component is required.

## 3. Application to the overlap

Relabel to have End(V₁)=k. Write A₀=A₁⊗A₂, L=V₁⊗V₂ and denote by i₀ the exact induction from A₀ to T, supported on the overlap. Use i₁,i₂ for the other two inductions. The [cartesian presentation](2026-12-14-214144-mayer-vietoris-for-cartesian-modules-and-the-overlap-in-a-join.md#the-gluing-theorem) is

    0 → i₀L → Z=i₁V₁ ⊕ i₂V₂ —p₀→ X → 0.                             (4)

On the overlap its maps are the signed diagonal and the sum. Use r for its extension class. Write j:i₀L→Z for the inclusion into just the first overlap component. Thus p₀j is the ordinary inclusion of the overlap into X. By applying derived maps into X to (4), composition with r after p₀j takes

    Ext*_A₀(L,L) = E₁⊗E₂  →  Ext^{*+1}_T(X,X)

onto the positive groups, with kernel E₁⊗1 + 1⊗E₂. For the surjectivity, the difference map from the arms into E₁⊗E₂ is injective in every positive degree. In particular (4) factors every positive class through the same r and all the reverse products are zero since r p₀=0. This already gives the [single-period criterion](2026-12-16-153741-a-reverse-yoneda-product-and-a-seven-dimensional-universal-cubic.md#1-cutting-at-the-boundaries) for a join which is a sphere.

To do all degrees together, take an injective embedding on the first arm

    0 → V₁ → I → Q → 0,                 class α.

Use §2 on the pair V₁,Q, removing D₀=im(Hom(V₁,I)→Hom(V₁,Q)). Call the resulting algebra and pair B₁,M₁,Y₁. By restriction and composition with α we get isomorphisms

    Extⁿ_{B₁}(M₁,Y₁) ≅ Ext^{n+1}_{A₁}(V₁,V₁)               (n≥0).

Use §2 also on the second arm with the pair V₂,V₂, removing the scalar line. Call the result B₂,M₂,Y₂. Restriction followed by projection modulo the scalars identifies Ext*_{B₂}(M₂,Y₂) with Ē₂.

Take B=B₁⊗B₂, M=M₁⊗M₂, Y=Y₁⊗Y₂. Use for −⊗_B K the exact functor of restriction to A₁⊗A₂ followed by i₀. This functor is implemented by the indicated old idempotent column followed by the overlap row, so K is projective on the left. Hence M⊗_B K=i₀L and Y⊗_B K=i₀(Q⊗V₂). Take

    η = j[1] i₀(α⊗1) ∈ Ext¹_T(i₀(Q⊗V₂),Z).

By external product of resolutions and the two isomorphisms just proved, the map (3) is an isomorphism onto the reduced part of (1). Indeed on a homogeneous external tensor it takes the restrictions, composes with α on the first side, includes through the first overlap component and applies the cartesian boundary, up to the tensor sign. These are the two reduced tensor factors exactly once, since Ē₁ consists of the strictly positive groups. Degree zero takes the identity to the identity and degree one is zero on both sides. This is the required exact functor. The theorem follows.

## 4. What repeats on the handbook cubic

For two scalar circles write v₁,v₂ for their self-extensions. In (4) put U=i₀L and

    b=(p₀j)[2] i₀(v₁⊗v₂) : U → X[2].

The cartesian computation gives b r=c₃ up to scalar, and r b=0 already through p₀. One may lift b by using j alone. For the dual-number circles in the handbook, U has dimension four, Z has dimension twelve and X has dimension eight. The two-extension of L by L is just the tensor splice of the two circle sequences, induced at the overlap and pushed out along j. This gives the seven-dimensional universal cubic of the [reverse-product theorem](2026-12-16-153741-a-reverse-yoneda-product-and-a-seven-dimensional-universal-cubic.md#2-the-universal-finite-model) without taking a resolution of X. No Hochschild class is used in this explanation of the path itself. The [144-dimensional ordinary realization](2026-12-14-082941-a-two-extension-on-one-side-contracts-a-join-with-a-circle.md#the-example-on-the-two-dual-number-circles) is particularly economical in this case.

As a different example take as arms the simples of two radical-square-zero cycles of lengths l,m≥1. Each has polynomial self-extensions with period the length of the cycle. The theorem applies, with one letter for every pair of strictly positive powers. The series of fibre multiplicities in nonnegative homological degrees is

    1 / (1 − z^{l+m}/((1−zˡ)(1−zᵐ))) = (1−zˡ)(1−zᵐ)/(1−zˡ−zᵐ).

For l=m=1 this gives multiplicity 2^{n−2} for every n≥2. All these letters and their products are accounted for by one finite surjection over every field. The theorem does not claim that the ordinary join inputs in this example are pure boundary.

## Canonical implications

Every rigid join, including those with unbounded self-Ext and no specified Hochschild lifts, admits a finite ordinary surjection realizing its word fibre. On fields with an infinite-order unit the regular correction gives ARC on the original X. The mixed-group construction of §1 also describes how to carry a whole family of factorizations by one exact functor.
