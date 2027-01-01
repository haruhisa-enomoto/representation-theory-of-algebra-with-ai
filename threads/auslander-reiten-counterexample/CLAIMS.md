# Auslander–Reiten counterexamples

See the [ledger](LEDGER.md) for a short route through the constructions and the
[question status](STATUS.md) for open cases. The [implication map](../homological-implications/MAP.md)
records universal comparisons with the Nakayama and Tachikawa conjectures.

- [Witnesses and size bounds](#witnesses-and-size-bounds) (1–6)
- [The two vanishing conditions](#the-two-vanishing-conditions) (7–14)
- [Why the last extension works](#why-the-last-extension-works) (15–23)
- [Circles and joins](#circles-and-joins) (24–31)
- [Paths and the characteristic obstruction](#paths-and-the-characteristic-obstruction) (32–38)
- [Which modules admit a finite contraction](#which-modules-admit-a-finite-contraction) (39–45)
- [Returning orbits and ordinary syzygies](#returning-orbits-and-ordinary-syzygies) (46–53)
- [The integral construction from weights to witnesses](#the-integral-construction-from-weights-to-witnesses) (54–63)
- [What can occur on ARC witnesses](#what-can-occur-on-arc-witnesses) (64–72)
- [Restrictions on counterexamples](#restrictions-on-counterexamples) (73–76)
- [Orders over Cohen–Macaulay bases](#orders-over-cohenmacaulay-bases) (77)
- [Infinite grade from representation theory](#infinite-grade-from-representation-theory) (78–81)
- [Diagrams and extensions](#diagrams-and-extensions) (82–88)
- [Fields and families](#fields-and-families) (89–94)
- [Exact functors on periodic complexes](#exact-functors-on-periodic-complexes) (95–104)
- [Cellular embeddings](#cellular-embeddings) (105–106)

Algebras are finite-dimensional over k and modules finite left modules unless
specified otherwise. Tensor formulas use the indicated sides. Write D for
k-duality and S(X) for the derived endomorphisms in the singularity category.
The grade is the least i≥0 with Extⁱ_A(X,A)≠0, or ∞ if none exists.
The regular dual is U(X)=RHom_A(X,A), the interior is I(X)=U(X)⊗ᴸ_A X
(reverse factors for right modules), and infinite grade means U(X)=0.

An ARC witness is nonprojective with Extⁱ_A(X,X⊕A)=0 for all i>0.
An ARC brick has Type II if I(X)=0 and Type I otherwise. A scalar brick
has End(X)=k. A rigid module has Ext¹(X,X)=0. An exceptional object has
graded self-maps k in degree zero only. A circle or d-sphere has self-Ext
one-dimensional in degrees zero and 1 or d respectively and zero elsewhere.
A pure-boundary module has zero interior. Write [X,Y] for graded derived
maps, I(X,Y)=U(X)⊗ᴸ_A Y and top for the largest nonzero cohomological
degree (−∞ for zero). GARC means generalized Auslander–Reiten, which
requires finite pd if Extⁱ(X,X⊕A)=0 for all i>c≥0.
A line means a one-dimensional component at an idempotent. A finite contraction is a finite algebra surjection making the module exceptional by inflation. Write [n]_q=1+q+⋯+qⁿ⁻¹ for n≥1.

## Witnesses and size bounds

### 1. An integral scalar ARC witness over every field

Status: proved/literature + Lean-verified (`PALOMAR-2026-12-24-000158`) for the integral ARC and symmetric Tachikawa assertions (`hexagon:2612.03817v1` Theorems A & C); `proved/agent` for the final nonnegative-grading nonexistence assertion

Statement: One finite free augmented ℤ-algebra Δ has, over every nonzero commutative ring T, an augmentation line M with infinite projective dimension, RHom(M,Δ_T)=0 and RHom(M,M)≃T over Δ_T. The same line inflated to the symmetric trivial extension has infinite projective dimension and RHom(M,M)≃T. Over fields these are one-dimensional simple ARC witnesses of Types II and I respectively, with M injective over Δ_T. No field fibre of Δ has a nonnegative grading with degree-zero part of finite global dimension.

Evidence: [`hexagon:2612.03817v1`](https://hexagonmath.org/2612.03817v1) (Theorems A & C); `integral-arc-formalization` (`PALOMAR-2026-12-24-000158`); [Two polynomial rings, the integral construction, grading and symmetric transfer](notes/2026-12-12-101932-two-polynomial-extension-rings-give-a-type-ii-witness-over-every-field.md); [The integral polynomial input](notes/2026-12-08-105133-mixed-complexes-inside-an-ordinary-algebra-and-the-path-fibration-of-the-sphere.md).

Dependencies: 16.

### 2. A symmetric integral order with a rank-two witness

Status: proved/agent

Statement: One finite free symmetric ℤ-order E and a rank-two lattice X yield a nonprojective indecomposable right module over every field, including 𝔽₂, with all positive self-Ext zero. Its ordinary and stable end rings are k[δ]/δ², and its Tate dg end is Λ(u₋₁)⊗k[δ]/δ², |δ|=0. Positive ordinary vanishing, the ordinary dual-number end ring, and infinite projective dimension hold after every nonzero commutative base change.

Evidence: [A central socle line gives the rank-two lattice](notes/2026-12-08-105133-a-central-socle-extension-and-a-two-dimensional-symmetric-counterexample.md). [Single-sphere Tor, symmetric induction and the integral lattice](notes/2026-12-08-104133-a-symmetric-algebra-from-one-sphere-over-every-field.md).

Dependencies: 1.

### 5. A 760-dimensional example over fields with a unit of infinite order

Status: proved/agent

Statement: Over any field containing a unit of infinite order, a split basic algebra of dimension 760 with six simples admits an ARC witness with singular self-maps k in degrees 0,−1 only. A version of dimension 808 admits such a witness of dimension 2132 and gives an algebra of dimension at most 32340 with an infinite-grade character of self-Ext k[u₂].

Evidence: [The coefficient comparison, field-uniform relative resolution and bounds](notes/2026-12-16-151402-a-coefficient-in-degree-one-and-a-760-dimensional-example-over-fields-with-an-infinite-order-unit.md).

Dependencies: 7, 36.

### 6. Rational examples with a Gorenstein-projective witness

Status: proved/agent

Statement: A split basic rational algebra of dimension 1,832 with sixteen simple types and two-sided injective dimension at most eleven admits a nonprojective Gorenstein-projective ARC witness.

Evidence: [The sixteen-simple construction](notes/2026-12-05-115126-trace-on-a-syzygy-and-deletion-of-two-marked-vertices.md).

Dependencies: none.

## The two vanishing conditions

### 7. ARC in the singularity category with bounded regular dual

Status: proved/agent

Statement: For a finite-dimensional algebra A, let D_bd consist of the objects X of Dᵇ(mod A) with Hom(X,A[j])=0 for all sufficiently large j. ARC fails for A exactly when D_bd/perf(A) contains a nonzero object Z with Hom(Z,Z[i])=0 for every i>0.

Evidence: [Frame, syzygy bound, classifications, no-go statements and the table](notes/2026-12-08-193024-koszul-duality-in-the-singularity-category-organizes-the-auslander-reiten-witnesses.md).

Dependencies: none.

### 8. Negative singular self-maps of an ARC brick

Status: proved/agent

Statement: Let M be an ARC witness over A with D=End_A(M) a division ring, and put M*=Hom_A(M,A). Its singular endomorphism ring in degree zero is D, its positive singular self-maps vanish, and its singular self-maps in degree −(j+1) are Torⱼᴬ(M*,M) for every j≥0. Thus the entire singular self-map complex is concentrated in degree zero exactly when M*⊗ᴸ_A M=0.

Evidence: [Dual telescopes, Fatou–Cartan series obstructions, and black-box Type I seeds](notes/2026-12-06-202459-dual-telescopes-fatou-series-obstructions-and-black-box-type-i-seeds.md), Theorems 1.1 and 1.2.

Dependencies: none.

### 9. When ordinary and singular self-maps coincide

Status: proved/agent (the Serre form machine-checked on four module pairs over ℚ in degrees 0 to 6)

Statement: Let A be a finite-dimensional algebra over a field, I(X,Y)=RHom_A(X,A)⊗ᴸ_A Y on Dᵇ(mod A) and νX=DA⊗ᴸ_A X. Then D I(X,Y)≅RHom_A(Y,νX), the left kernel of I is the class of objects of infinite grade and the right kernel is zero. An object X has empty interior, I(X,X)=0, if and only if RHom_A(X,νX)=0, if and only if I vanishes on thick(X). For X with bounded dual this holds if and only if thick(X) maps fully faithfully to the singularity category. The class of such objects is the union of the thick subcategories on which I vanishes and is in general not closed under direct sums or cones. It is zero for symmetric A. For A local or commutative there is no nonzero object of infinite grade and no nonzero object with bounded dual and empty interior, so every ARC witness M over such A has Hom_A(M,A)⊗_A M≠0.

Evidence: [Serre form, isotropy, the top-degree test, objects with perfect dual and the reading for ARC-Q04](notes/2026-12-10-093257-the-empty-interior-locus-is-the-isotropic-cone-of-the-pairing-of-perfectly-factoring-maps.md). [Exact rational checks](../../results/auslander-reiten-counterexample/empty-interior-serre-form.md).

Dependencies: none.

### 10. Changing the regular test while preserving the singularity category

Status: proved/agent

Statement: Adding a scalar source with radical M preserves both enhanced singularity categories and cuts the regular-bounded loci by eventual left orthogonality to M and DM, respectively. Taking M=A/rad A forces every infinite-projective-dimension module on either side to have nonzero regular Ext in every degree ≥2, a sharp threshold.

Evidence: [One new projective, both sides, and independent tests on an orthogonal family](notes/2026-12-06-173249-how-one-projective-changes-regular-extensions-in-a-fixed-singularity-category.md).

Dependencies: none.

### 11. Simple modules of infinite grade and their corners

Status: proved/agent

Statement: Let S be a simple right module of a basic finite-dimensional algebra B, with primitive idempotent e_S, and put e=1−e_S. Then Extⁱ_B(S,B)=0 for all i≥0 exactly when B→RHom_{eBe}(Be,Be) is an isomorphism. In that case e_SBe is an indecomposable nonprojective ARC witness on the corner, and the minimal resolution of S is never eventually periodic.

Evidence: [The per-algebra equivalence, the lemmas and the atlas with literature labels](notes/2026-12-08-192254-an-atlas-of-features-forced-on-an-algebra-with-a-simple-of-infinite-grade.md).

Dependencies: none.

### 12. Koszul duality between a witness and the simple of infinite grade

Status: proved/agent

Statement: For a nonprojective scalar-endomorphism brick M over a finite-dimensional k-algebra A with Extⁱ_A(M,M⊕A)=0 for i>0, put B=End_A(A⊕M) and take the right simple S supported on M, using right A-modules. RHom_B(S,B)=0, and RHom_B(S,S) and the enhanced singular endomorphisms of M are Koszul dual to one another in both directions. The first positive self-extension of S occurs two degrees after the first nonzero Tor of M with Hom_A(M,A) and is its linear dual. If all these Tor groups vanish S is exceptional.

Evidence: [Coinduction, the derived quotient and the first surviving bar term](notes/2026-12-08-093821-a-simple-of-infinite-grade-and-its-koszul-dual-singular-endomorphisms.md).

Dependencies: 8, 11.

### 13. Transfer to a symmetric trivial extension

Status: proved/agent

Statement: Let Λ be a finite-dimensional k-algebra and N a finite left Λ-module with Extⁱ_Λ(N,Λ)=0 for i>d, RHom_Λ(N,N)≃k, and RHom_Λ(N,Λ)⊗ᴸ_Λ N≃0. Put M=ΩᵈN, A=Λ⋉DΛ and M̃=A⊗_Λ M. Then Extⁿ_A(M̃,M̃)=0 for all n≥1 and stable End_A(M̃)≅k (so M̃ is a nonprojective symmetric Tachikawa II witness with graded stable endomorphism algebra k[t]/(t²), |t|=−1).

Evidence: [Non-Gorenstein symmetric transfer and its consequences](notes/2026-12-05-220421-symmetric-transfer-non-admissibility-and-conceptual-mechanism-of-the-192-arc-example.md). [Finite rational verification](../../results/auslander-reiten-counterexample/arc-192-symmetric-transfer.md).

Dependencies: none.

### 14. Every finite-dimensional algebra is a homological quotient of a symmetric algebra

Status: proved/agent

Statement: Over every field, every finite-dimensional algebra R is a surjective homological image via q of a finite-dimensional symmetric E with Ann_E(ker q)⊂ker q. One can take dim E = c dim R with c independent of R and of the field. Every nonzero projective R-module becomes a nonprojective self-orthogonal E-module and all maps between inflated modules survive stably.

Evidence: [All fields and the annihilator condition](notes/2026-12-12-101932-two-polynomial-extension-rings-give-a-type-ii-witness-over-every-field.md#two-consequences-of-the-vanishing). [Symmetric transfer](notes/2026-12-07-201604-homological-quotients-of-symmetric-algebras-and-infinite-self-orthogonal-generators.md). [Graded realization and finite-dimensional constructions](notes/2026-12-08-142549-positively-graded-symmetric-algebras-as-homological-quotients-over-every-field.md).

Dependencies: 1.

## Why the last extension works

### 15. Why a polynomial scalar point cannot supply an exceptional object

Status: proved/agent

Statement: Suppose RHom_B(S,B)=0 and Ext*_B(S,S)=k[t] with |t|=2, and put Z=cone(t:S[−2]→S). For every finite-dimensional k-algebra C, let 𝒯 be the thick subcategory of Dᵇ(mod B⊗C) generated by S⊗N for N∈Dᵇ(mod C). Every X∈𝒯 with Hom(X,X[2])=0 is isomorphic to Z⊗N for some such N. Consequently 𝒯 contains no exceptional object.

Evidence: [Formality, the two-term resolution and the consequences](notes/2026-12-08-192254-objects-built-from-the-infinite-grade-scalar-are-free-over-the-circle-and-never-give-a-stable-brick.md).

Dependencies: none.

### 16. From a polynomial simple to the two axes and an exceptional simple

Status: proved/agent

Statement: There is a finite free integral algebra with a right character S which over every commutative base T has zero regular dual and REnd(S)≃T[z], |z|=2. Over a field, given any character of infinite grade on an r-dimensional algebra with self-Ext k[z], |z|=2, there are modules X,Y of infinite grade over one algebra with self-Ext rings k[x], k[y] (both generators of degree two), RHom(Y,X)=0 and Ext*(X,Y)≅(k[x,y]/(xy))·a, |a|=1, by pre- and postcomposition. The extension with class a has exceptional middle term C of infinite grade. Adjoining a source with radical C gives a one-dimensional injective simple ARC witness of infinite grade in dimension 48r²+133r+4.

Evidence: [The integral mixed complex](notes/2026-12-08-105133-mixed-complexes-inside-an-ordinary-algebra-and-the-path-fibration-of-the-sphere.md). [Restriction to the two-cycle, the four-extension and the new source](notes/2026-12-12-101932-two-polynomial-extension-rings-give-a-type-ii-witness-over-every-field.md).

Dependencies: none.

### 17. Gluing two copies of any self-extension algebra along a line

Status: proved/agent

Statement: Let M be a finite right R-module with Me a line at an idempotent e. Write E=Ext*_R(M,M), augmented by evaluation at e. An ordinary finite algebra has modules X,Y with both self-Ext rings E, RHom(Y,X)=0 and Ext*(X,Y) equal to E×ₖE raised one degree, with its two natural E-actions. The extension at the common unit is exceptional of grade at least grade M. For a character with dim R=r the subsequent source algebra has dimension 13r²+8r+4. The extension construction also works for finite projective inputs over a commutative base with Me invertible.

Evidence: [The two arms and their comparison, auxiliary injectives and the last source](notes/2026-12-16-153307-the-two-axes-are-a-wedge-of-arbitrary-derived-endomorphism-algebras.md).

Dependencies: 16.

### 18. From a module of infinite grade to an injective simple ARC witness

Status: proved/agent

Statement: Given a nonzero finite module N of grade g over any finite-dimensional algebra over a field, there is an explicit ordinary finite algebra over that field with a one-dimensional exceptional injective simple of grade ≥g+1, including g=∞. In the latter case the simple is an ARC witness. Over a nonzero commutative base, for A,N finite projective over the base with N of constant positive rank, the output is finite projective with exceptional augmentation line. A grade bound ≥g on N at all maximal residue fields gives grade ≥g+1 on the line after arbitrary base change.

Evidence: [Preserving grade by divided powers, the exterior resolution and the wedge](notes/2026-12-16-153518-a-determinant-and-a-wedge-turn-any-strong-nakayama-witness-into-a-scalar-arc-witness.md).

Dependencies: 17.

### 19. A quadratic divisor controls existence and uniqueness of the exceptional extension

Status: proved/agent

Statement: For X,Y as in claim 16 with the same self-rings and zero reverse maps but arbitrary mixed Ext, exceptionality of an extension forces Ext*(X,Y)≅(k[x,y]/F)·a with a the degree-one extension class and F a nonzero binary quadratic. In this cyclic case thick(X,Y) contains an exceptional object iff every positive power map [x:y]↦[xⁿ:yⁿ] embeds the divisor F=0. It is then the indicated extension, unique up to shift. All F occur in one integral family. Over algebraic extensions of finite fields the test for F=αx²−βxy+γy² is β≠0 and αγ=0.

Evidence: [Necessity, ordinary realization, base change and the determinants](notes/2026-12-16-112956-a-length-two-divisor-on-the-projective-line-governs-the-last-arc-step.md). [Perfect projections, localized maps and torsion lengths](notes/2026-12-16-113423-uniqueness-of-the-exceptional-object-in-the-category-of-two-polynomial-points.md).

Dependencies: 16.

### 20. One q-de Rham algebra for the axes and the cubic path construction

Status: proved/agent

Statement: For F=(r y−x)(y−s x) in the family of claim 19 over any commutative base R, put q=rs. The derived endomorphisms of the middle term have dg model Ω_q=R⟨t,c⟩/(tc−qct,c²), |t|=2, |c|=3, dt=c, dc=0. Thus d(tⁿ)=[n]_q c tⁿ⁻¹. The axes r=s=0 give q=0. The same model holds for a unital dg algebra with exhaustive increasing multiplicative filtration starting at zero, associated graded cohomology the displayed graded algebra with t,c in filtration 1,0 respectively and first differential t↦c. This includes the twisted cubic path calculation with return q.

Evidence: [Multiplicative comparison, recognition from the filtered cochains and Cartier calculation](notes/2026-12-16-131903-the-integral-axes-and-the-cubic-path-fibration-have-a-common-q-de-rham-model.md).

Dependencies: 19, 21.

### 21. A symmetric order with first self-extension in degree 2p+2 at every prime

Status: proved/agent

Statement: For F=(y−x)(y−q x) the source line inflated to the symmetric trivial extension of the source algebra of the family in claim 19 has augmented dg endomorphisms the free tensor algebra on the two-term complexes of multiplication by 1+q+⋯+q^(n−1) in degrees 2n+2,2n+3 for n≥2, over every commutative base. At q=1 it violates ARC over ℚ and has first positive self-extension in degree 2p+2 over every 𝔽ₚ. Its integral self-Ext has ℤ/n as a direct summand in degree 2n+3. Over Spec 𝔽ₚ[q,q⁻¹] its ARC locus is exactly the generic point.

Evidence: [Orders, torsion and nonconstructible loci](notes/2026-12-16-113525-integers-quantum-integers-and-units-as-regular-ext-differentials.md). [The bar decomposition at the new vertex](notes/2026-12-16-112756-the-symmetric-trivial-extension-of-a-source-freely-recovers-its-regular-obstruction.md).

Dependencies: 19.

### 22. The join of two circles reappears in the last extension

Status: proved/agent

Statement: For integers r,s let Z be the homotopy quotient of S³=S¹∗S¹ by the two-torus acting through the characters a b⁻ʳ and b a⁻ˢ. Put B=BS¹. In the family F=(x−r y)(y−s x) the extension has derived endomorphisms the associative cochains of P_{r,s}=B∪ʰ_Z B via the two projections, over any commutative coefficients. P_{r,s}≃P_{1,rs}. The axes give a contractible space, and P_{1,1} is the 3-connected cover of S³.

Evidence: [The torus action, comparison of marked generators and integral clutching](notes/2026-12-16-145600-the-same-three-sphere-at-the-two-ends-of-the-integral-arc-construction.md).

Dependencies: 16, 19, 20, 55, 57.

### 23. A compactified Jacobian describes the integral axes and the cubic path calculation

Status: proved/agent

Statement: On the projective cubic y²−(1−q)xy=x³ over ℤ[q], let Fₙ consist of pairs of sections on the normalization and the singular section glued by f|_{s(s−(1−q))=0}=(1−s)ⁿg in normalization coordinate s. The unit together with RΓ(Fₙ) raised by 2n for n≥1 gives Ω_q of claim 20 under multiplication. At q=0 all these positive weights use the same acyclic pushforward of O(−1).

Evidence: [Simultaneous flat gluing and the product on sections](notes/2026-12-16-140005-a-compactified-jacobian-behind-the-integral-axes-and-the-cubic-path-calculation.md).

Dependencies: 19, 20.

## Circles and joins

### 24. The mapping torus takes the fibre of the return map on ordinary, singular and perfectly factoring self-maps

Status: proved/agent (five cases machine-checked over ℚ in finite degree ranges)

Statement: Let A be a finite-dimensional algebra, W a finite bimodule projective on both sides, Φ=W⊗_A−, and T the triangular algebra with diagonal blocks A, A and corner A⊕W. For an A-module M with an isomorphism φ:ΦM→M let Z=(M,M,1,φ) and let θ be the induced endomorphism f↦φΦ(f)φ⁻¹. Each of RHom_T(Z,Z), RHom_T(Z,T)⊗ᴸ_T Z and the singular self-maps of Z is the fibre of θ−1 on the corresponding complex of M over A, compatibly with the comparison maps. If M has bounded regular dual, RHom_T(Z,T)⊗ᴸ_T Z=0 exactly when θ has no eigenvalue 1 on the cohomology of RHom_A(M,A)⊗ᴸ_A M, and Ext¹_T(Z,Z)≠0 for M≠0.

Evidence: [Correction on invertibility of θ](notes/2026-12-13-230542-the-cone-of-the-structure-map-tests-bounded-duals-in-a-triangular-algebra.md#an-endomorphism-at-a-fixed-point). [Triangle, criterion, graded form and examples](notes/2026-12-10-072451-the-mapping-torus-takes-the-fibre-of-the-return-map-on-the-whole-comparison-triangle.md). [Exact rational checks](../../results/auslander-reiten-counterexample/mapping-torus-wang-triangle.md).

Dependencies: none.

### 25. Graded self-injective algebras supply circle modules

Status: proved/agent

Statement: Let k have characteristic 0 and q∈k* infinite order. Let Λ₀≠k be a finite-dimensional self-injective algebra graded in non-negative degrees with degree-zero part k and generated in positive degrees, h the automorphism a↦q^{deg a}a, M_h the triangular algebra with diagonal blocks Λ₀, Λ₀ and corner Λ₀⊕Λ₀ʰ, and Z=(k,k,1,1). Then End(Z)=k, Ext*(Z,Z)=k⊕k[−1], RHom(Z,M_h) is bounded, the ordinary-to-singular comparison on self-extensions of Z is an isomorphism in all degrees, and the class of degree one is the value of a class in HH¹(M_h,M_h).

Evidence: [Recurrence, flows and filtrations](notes/2026-12-06-165933-recurrence-flows-and-filtrations-behind-both-kinds-of-arc-witness.md).

Dependencies: none.

### 26. Self-extensions and the regular dual of a join

Status: proved/agent

Statement: Let V₁,V₂ be nonzero finite modules over finite-dimensional k-algebras R₁,R₂. Adjoin a scalar source with projective radical Vᵢ to each Rᵢ. Remove the double source from their tensor product to form T, and restrict the radical X of its projective to T. Write Ēᵢ=Ext*(Vᵢ,Vᵢ)/k·1. Then RHom_T(X,X) is formal, with cohomology k⊕(Ē₁⊗Ē₂)[−1] and square-zero reduced summand. Thus input classes of degrees p and q give join classes of degree p+q+1. For Uᵢ=RHom(Vᵢ,Rᵢ), the regular dual of X as a k-complex is (U₁⊗U₂⊕U₁⊗Ē₂⊕Ē₁⊗U₂)[−1]. If both inputs have zero interior then so does X.

Evidence: [The interval resolution and finite-support comparison](notes/2026-12-05-212508-the-derived-endomorphism-algebra-on-the-join-of-two-modules.md). [Recurrence, flows and filtrations](notes/2026-12-06-165933-recurrence-flows-and-filtrations-behind-both-kinds-of-arc-witness.md), Proposition 7.4 and Corollary 7.5; [exact rational checks](../../results/auslander-reiten-counterexample/singular-join-formula.md).

Dependencies: none.

### 27. The singular self-maps of a join

Status: proved/agent (earlier group formula machine-checked over ℚ on twenty pairs in finite degree ranges)

Statement: For the join X of claim 26 let ℓᵢ:Eᵢ→Sᵢ be ordinary-to-singular dg localization for Vᵢ and use bars for cones of the units. Then ℓ̄_X≃(ℓ̄₁⊗ℓ̄₂)[−1] as an arrow of complexes, without bounds on self-Ext or regular duals. If neither input is perfect, the whole dg algebra arrow ℓ_X is formal and acts by the shifted tensor of the reduced maps between square-zero ideals over k. Then X is indecomposable and aperiodic in the singularity category. If V₁ is perfect then S(X)≃S₂ as dg algebras and ℓ_X factors through k up to quasi-isomorphism. With bounded duals and bounded self-Ext of both inputs, S₁≃k by the unit suffices for a high syzygy of X to violate ARC.

Evidence: [One diagram for both dg algebras and their comparison](notes/2026-12-13-230745-one-diagram-computes-the-ordinary-and-singular-endomorphism-algebras-of-a-join.md). [Recurrence, flows and filtrations](notes/2026-12-06-165933-recurrence-flows-and-filtrations-behind-both-kinds-of-arc-witness.md), Lemma 8.5, Theorem 8.6, Corollary 8.7, Remark 8.8 and Example 8.9; [exact rational checks](../../results/auslander-reiten-counterexample/singular-join-formula.md).

Dependencies: 26.

### 28. The exact Hochschild characteristic image on a join

Status: proved/agent (signs not tracked)

Statement: For a nonzero module V over R put Q(V)=coker(HH*(R)→Ext*_R(V,V)) as graded spaces. In the join of claim 26 the connecting map induces Q(X)≅(Q(V₁)⊗Q(V₂))[−1]. Thus the top class of a join of two ordinary spheres has a Hochschild lift iff at least one input top class has a lift. For right modules, replacing R by [[k,V],[0,R]] and extending V by zero at the new source preserves its ordinary and singular self-maps and their comparison but kills every positive characteristic value.

Evidence: [Recurrence, flows and filtrations](notes/2026-12-06-165933-recurrence-flows-and-filtrations-behind-both-kinds-of-arc-witness.md), Proposition 7.3. [The image formula, converse and unframed examples](notes/2026-12-14-003519-a-join-has-a-hochschild-lift-exactly-when-at-least-one-sphere-does.md).

Dependencies: 26.

### 29. Gluing joins along a common sphere realizes pure-boundary multi-wedges

Status: proved/agent

Statement: Over any field, a bounded-dual pure-boundary d-sphere module (d≥1) yields, for every r≥2, a finite ordinary algebra with a bounded-dual brick whose ordinary and singular derived endomorphisms are formal with square-zero positive part of dimensions r−1 in degree d+1 and r in degree 2d+1. For d=1 and r=2 there is an 18-dimensional brick over a 248-dimensional algebra over ℚ and every 𝔽_p(t).

Evidence: [Common-arm construction and proof](notes/2026-12-11-130015-gluing-joins-along-a-common-arm-realizes-pure-boundary-wedges.md).

Dependencies: 26.

### 30. The periodic quotient and the exact syzygy test for joins of spheres

Status: proved/agent

Statement: For every finite-dimensional algebra T over a field and η∈HHᵈ(T,T), d≥3, there is an ordinary finite-dimensional quotient presentation L→T with a periodic projective resolution of T of period t=d−1. In T⊗ᴸ_L T the only homologies are T in nonnegative multiples of t, with adjacent d-extensions (∑_{i=0}^{r−1}(−1)^{it})η at rt. For inflated right modules X,Y one has Extⁿ_L(X,L)≅Ext^{n+d−2}_T(X,T) for n≥1 and I_L(X,Y)≃(Y⊗ᴸ_L T)⊗ᴸ_T RHom_T(X,T)[d−2]. For an iterated join of s≥2 ordinary spheres Vᵢ over Rᵢ of dimensions aᵢ≥1 and bounded regular heights hᵢ=sup{j : Extʲ(Vᵢ,Rᵢ)≠0} (sup ∅=−∞), assume d=Σ(aᵢ+1)−1 is odd and at least one top class lifts. Take any η lifting the join generator. In characteristic zero Ωʲ of the inflation violates ARC iff H^{≥aᵢ}I(Vᵢ)=0 for every i and j≥2+max_{∅≠A⊆{1,…,s}}∑_{i∈A}(hᵢ−aᵢ).

Evidence: [The auxiliary directed algebra, signed insertion and the tests for an iterated join](notes/2026-12-14-002149-ordinary-periodic-quotients-for-hochschild-classes-of-every-degree-at-least-three.md). [A two-layer quotient of the bar and spheres of unequal dimensions](notes/2026-12-14-075306-the-first-return-and-the-exact-criterion-for-joins-of-unequal-spheres.md). [Relative bar insertion, the regular dual and recognition of the coefficient](notes/2026-12-13-230032-inserting-a-relation-in-an-ordinary-resolution-gives-the-path-fibration.md).

Dependencies: 26, 27, 28.

## Paths and the characteristic obstruction

### 32. Recurrence after exterior Hochschild deformation in positive characteristic

Status: proved/agent

Statement: In characteristic p>0 let R have geometric Loewy length m. Inflate any nonzero finite R-module to an exterior-linear deformation by compatible odd regular Hochschild classes of degrees ≥3. For any one of their degrees q+1 and every a≥0, some deformed self-Ext is nonzero in a degree j with q pᵃ≤j≤3(q+1)(p^(2m)−1)pᵃ+1. No finite generation of the original self-Ext is required.

Evidence: [Projection to a finite block of high digits and its augmentation resolution](notes/2026-12-16-134641-positive-self-extensions-recur-after-an-exterior-hochschild-deformation-in-characteristic-p.md). [Divided insertions, the cobar comparison, and the characteristic-p computation](notes/2026-12-06-113456-divided-powers-and-hochschild-transgression-in-positive-characteristic.md).

Dependencies: none.

### 33. An ordinary periodic quotient with the regular coefficient has no ARC inflation or syzygy in positive characteristic

Status: proved/agent

Statement: In characteristic p>0 let T=L/LeL for an idempotent e and let cone(Le⊗ᴸ_{eLe}eL→L) have just two cohomology groups, T in degree zero and the regular T-bimodule in degree 1−t for t≥2. Alternatively let L→T be a square-zero extension by the regular bimodule. Every nonzero finite inflated T-module has unbounded self-Ext and no syzygy is an ARC witness. This includes the periodic quotients of claim 30.

Evidence: [The derived quotient, translation at an odd or even generator, and dimension shifting](notes/2026-12-16-134854-no-syzygy-of-an-inflation-along-the-regular-periodic-quotient-can-witness-arc-in-positive-characteristic.md).

Dependencies: 30, 32.

### 34. Divided powers obstruct finite ordinary realization

Status: proved/agent

Statement: Let q≥2 be even and char k=p>0. The divided power algebra Γₖ(z_q) on a generator of degree q cannot be the graded endomorphism ring in the derived category of a bounded complex of finite modules over any finite-dimensional k-algebra.

Evidence: [Triangular twists, the cost of borrowing digits and the cellular cochains of a finite cover of a torus](notes/2026-12-16-133815-the-graded-divided-powers-alone-exclude-ordinary-realization-in-positive-characteristic.md).

Dependencies: none.

### 35. When the paths of the gluing space have a finite ordinary realization

Status: proved/agent

Statement: Put P_q=P_{1,q} as in claim 22 for integral q. Each of C*(B×ʰ_{P_q}B;k) and C*(∗×ʰ_{P_q}B;k) occurs as the derived endomorphisms of a bounded finite complex over an ordinary finite-dimensional algebra exactly when char k=0 or char k divides q. In the positive cases one module of infinite grade suffices. C*(P_q;k) itself always has such a realization.

Evidence: [The extra first digit, circle action, descent of a diagonal bound and the positive models](notes/2026-12-16-150741-a-finite-algebra-realizes-the-gluing-space-even-when-it-cannot-realize-its-paths.md). [The word model, changes in Chern class, operators and descent](notes/2026-12-16-150151-twisted-divided-powers-are-the-cohomology-of-paths-in-the-arc-gluing-space.md).

Dependencies: 16, 22, 34.

### 36. A Hochschild class and two twists give the polynomial loop algebra from one sphere

Status: proved/agent

Statement: Over a field with a unit of infinite order let X over A have bounded regular dual and bounded self-Ext. Suppose η∈HHᵈ(A), d≥3, acts by c≠0 in H=Hom*(X,X) in D_sg(A). An ordinary finite algebra admits a bounded object of bounded regular dual with singular self-algebra k⊕(H/kc)[d−2], with square-zero second summand. For H=k·1⊕kc this gives an ARC witness and a finite endomorphism algebra with a simple of infinite grade having derived self-algebra k[u], |u|=d−1. The single 112-dimensional handbook cubic works over 𝔽ₚ(t), without a returning orbit or a previously supplied counterexample.

Evidence: [The two weights, the characteristic map at the constant term, and the polynomial extension](notes/2026-12-16-141306-from-a-hochschild-sphere-to-one-polynomial-generator-by-two-twists.md).

Dependencies: 7, 12, 24, 27, 28.

### 37. The fixed path fibre of the handbook cubic admits both zero and unbounded regular Ext

Status: proved/agent

Statement: For the 112-dimensional join T of the two dual-number circles and its eight-dimensional module X over any field with a unit of infinite order there is a finite free family of surjections Lₐ→T over the affine line, made from this marked join without a prior counterexample. The inflation Nₐ of X is exceptional, and T⊗ᴸ_{Lₐ}T is constant in D(Tᵉ). The series of Extⁱ(Nₐ,Lₐ) is (4+8z³/(1−z²)) times the sum of z^(2m+1)+z^(2m+2) over all positive m with [m]ₐ=0. Thus Nₐ is an ARC witness of infinite grade for a=0, a of infinite order, or a=1 in characteristic zero. Otherwise the regular Ext is unbounded.

Evidence: [One two-cycle with an extra vertex, the source and the homological epimorphism](notes/2026-12-16-142228-the-same-eight-dimensional-mark-and-path-fibre-with-a-variable-regular-dual.md).

Dependencies: 16, 20, 36.

### 38. A polynomial character gives twisted two-spheres and wedges of infinite grade

Status: proved/agent

Statement: Given an r-dimensional algebra with an infinite-grade character of polynomial self-Ext on a degree-two generator, for any n≥1 there is an algebra of dimension 26r²+(19+2n)r and a brick of dimension 4r+3 of infinite grade with positive self-Ext only kⁿ in degree two. All invertible linear changes on that space are realized by twists fixing the brick, and evaluation of HH² with each such twisted regular coefficient is onto. All diagonal braidings occur. A common scalar of infinite order contracts the wedge in one ordinary square-zero extension with infinite grade retained. The handbook cubic supplies the polynomial input over every field with an infinite-order unit.

Evidence: [The extra arrows, simultaneous lifts and the reversal proof for the word operators](notes/2026-12-16-150115-twisted-two-spheres-from-arrows-acting-by-zero-in-the-polynomial-comparison.md).

Dependencies: 36, 37.

## Which modules admit a finite contraction

### 39. The canonical path fibre and its Koszul dual

Status: proved/agent

Statement: For a rigid scalar brick X there is a unique augmented F→X in D⁻(mod A) with cohomology in add X, H⁰F=X, zero positive cohomology, augmentation inducing the identity and RHom(F,X)≃k. Put B=REnd(F), E=REnd(X), W=RHom(F,X). RHom(F,−) induces a t-exact equivalence from the bounded-above category on add X cohomology to bounded-above degreewise finite dg right B-modules, taking F to B and X to k. Also Bᵒᵖ≃REnd_{left E}(W). For formal E with square-zero positive part the fibre endomorphisms form the free algebra with a generator of degree 1−d per degree-d positive basis element.

Evidence: [The equivalence, two dg comparisons and multiplication on words](notes/2026-12-16-154445-the-canonical-path-fibre-is-the-free-module-over-the-koszul-dual.md). [Universal layers, two-extension test, singular maps and regular target](notes/2026-12-14-064929-the-fibre-of-a-rigid-brick-and-a-finite-square-zero-contraction.md).

Dependencies: none.

### 40. Any ordinary contraction can be made canonical and transfers by exact functors

Status: proved/agent

Statement: A rigid scalar brick X over A admits a finite surjection making it exceptional iff its canonical augmented fibre is V⊗ᴸ_C J for some finite-dimensional C, a finite right C-module V and a finite C–A-bimodule J. One may then arrange for X⊗ᴸ_L A to be exactly that fibre. Contractibility transfers along a k-linear exact functor inducing an isomorphism on the self-Ext of the mark.

Evidence: [Two cone changes, the added injective and realization of an arbitrary tail](notes/2026-12-16-154611-a-finite-surjection-is-equivalent-to-representing-the-canonical-fibre-by-a-derived-tensor.md).

Dependencies: 39, 43.

### 41. Every rigid join has a finite ordinary path cover

Status: proved/agent

Statement: For the join X of two nonzero finite modules over finite-dimensional k-algebras, a finite surjection making X exceptional exists exactly when at least one input has scalar endomorphisms, equivalently Ext¹(X,X)=0. The canonical fibre can be realized and has free dg endomorphisms on the graded dual of the tensor product of the reduced input self-Ext spaces, with zero differential. There is no boundedness requirement. If k has an infinite-order unit the same mark can have zero full regular dual as well.

Evidence: [The auxiliary simple, separating functionals and all overlap classes at once](notes/2026-12-16-154957-every-rigid-join-has-a-finite-ordinary-path-cover.md).

Dependencies: 26, 37, 39, 40.

### 42. A finite contraction when a rigid brick is generated on components of dimension one

Status: proved/agent

Statement: Over any field, let X be a rigid scalar brick with injective copresentation 0→X→I⁰→I¹→Y→0. If a map Y→I to a finite injective identifies the image of Hom(X,I¹)→Hom(X,Y) with Hom(X,I), there is a finite surjection onto A making X exceptional by inflation. Generation on components of dimension one suffices. The dual test also suffices. For a pure-boundary sphere of degree d≥2 over a field with an infinite-order unit, either test gives a finite surjection making X exceptional of infinite grade, without a supplied ARC witness or a Hochschild lift on X.

Evidence: [One extra vertex, the two-extension, and the correction in every period](notes/2026-12-16-144047-killing-all-positive-self-extensions-when-a-brick-is-generated-on-one-dimensional-components.md).

Dependencies: 16, 26, 27, 28, 36, 37.

### 43. A repeating complex suffices for an ordinary finite contraction

Status: proved/agent

Statement: Let X be a rigid scalar brick. A bounded-below eventually periodic complex F of finite modules with H⁰=X, no negative cohomology and RHom(X,F)=k in degree zero gives a finite surjection making X exceptional with all Tor layers in add X. This holds for any sphere of degree d≥2 obtained by an exact functor from a sphere of finite projective dimension preserving the top class. Equivariant data with group order invertible give simultaneous contraction for all coefficient representations. For such a pure-boundary sphere over a field with an infinite-order unit the full regular dual can be made zero as well.

Evidence: [The two cones, quiver of a repeating complex and finite equivariant resolutions](notes/2026-12-16-145307-a-repeating-complex-gives-a-finite-ordinary-contraction.md).

Dependencies: 42.

### 44. An ordinary finite stage represents the vanishing of a Hochschild class

Status: proved/agent

Statement: For a bounded complex K of finite A-bimodules in nonpositive degrees and η:A→K[2] in the derived bimodule category there is a finite ordinary surjection L→A such that Y∈D⁻(mod A) is W⊗ᴸ_L A for some W∈D⁻(mod L) iff η_Y:Y→Y⊗ᴸ_A K[2] is zero, equivalently iff the base change counit splits at Y.

Evidence: [A radical-square-zero line, the first mark and all framed lifts](notes/2026-12-16-161808-lifting-through-an-ordinary-finite-stage-for-a-hochschild-class.md).

Dependencies: 39.

### 45. One returning coefficient contracts a bounded scalar brick exactly on a sphere

Status: proved/agent

Statement: Let S=−⊗ᴸ_A M for a finite bimodule M, S(X)≃X, End(X)=k and Ext*(X,X) bounded. For t≥1 and η∈HH^{t+1}(A,M) use the construction of claim 44 with K=M[t−1]. Inflation of X is exceptional iff Ext*(X,X)=k·1⊕k·c with c=η_X≠0 and all [n]_q nonzero for q=(−1)^t λ, where S(c)=λc under the identification.

Evidence: [The lifting derivation, ordered generators, bar truncation and the boundedness obstruction](notes/2026-12-16-162729-a-single-returning-coefficient-contracts-a-bounded-scalar-brick-only-on-a-sphere.md).

Dependencies: 39, 44.

## Returning orbits and ordinary syzygies

### 46. An exact orbit criterion for ARC over a square-zero extension of a smooth algebra

Status: proved/agent

Statement: Let B be a finite-dimensional algebra of finite global dimension over a field, K a finite B-bimodule, F=K⊗ᴸ_B−[1] on Dᵇ(mod B) and F^L its left adjoint. ARC fails for B⋉K if and only if there is a nonzero X in Dᵇ(mod B) such that the counits F^L F^{i+1}X→FⁱX are isomorphisms for all i≥0, Hom_B(FⁱX,X[n])=0 for all i≥0 and n>0, and Hom_B(X,FʲX[n])=0 for all j>0 and n>0. For K=DB this says that RHom_B(FⁱX,X) has cohomology only in degrees −1 and 0 for every i≥0.

Evidence: [Orbit formulas, the return condition and the recurrence form of the Euler law](notes/2026-12-06-165933-recurrence-flows-and-filtrations-behind-both-kinds-of-arc-witness.md).

Dependencies: none.

### 47. The initial condition for a strict one-way orbit

Status: proved/agent (the weight decomposition of the dual is machine-checked over ℚ for a semisimple base on two complete strata)

Statement: Let B be a finite-dimensional algebra of finite global dimension over a field, K a B-bimodule, Λ=B⋉K, F=K⊗ᴸ_B−[1] with left adjoint F^L, and X in Dᵇ(mod B). Then RHom_Λ(X,Λ)=0 if and only if F^L X=0 and all counits F^L F^{i+1}X→FⁱX are isomorphisms. A sequence Xᵢ=FⁱX₀ with X₀≠0, F^L X₀=0, returning counits and Hom_B(X_a,X_b[n])=0 for n>0 is the same as a nonzero complex of B-modules X₀ with RHom_Λ(X₀,Λ)=0 and Extⁿ_Λ(X₀,X₀)=0 for n>0.

Evidence: [Dictionary, shape of the orbit, module-theoretic form, the ungraded source and the open existence question](notes/2026-12-10-103553-one-way-returning-orbits-are-the-self-orthogonal-complexes-of-infinite-grade.md). [Exact QPA check of the weight formula for radical-square-zero algebras](../../results/auslander-reiten-counterexample/zero-dual-square-zero-extension.md).

Dependencies: 46.

### 48. Two-term presilting complexes have a sharp bound on strict returns

Status: proved/agent

Statement: For a finite-dimensional algebra B of finite global dimension with r simple module types and an exact adjunction G ⊣ F on Dᵇ(mod B), let Xᵢ = FⁱX₀ with GX₀ = 0 and GXᵢ₊₁ ≅ Xᵢ along the given segment. A nonzero integral class [X₀] permits at most r−1 returns, a sharp bound even for a presilting segment and F induced by an ordinary bimodule followed by shift [1]. On an infinite segment with X₀ nonzero, every [Xᵢ] vanishes and the total cohomology dimensions tend to infinity. No presilting member of such a segment is a two-term complex of projectives up to shift.

Evidence: [Sharp return bound and cohomology growth](notes/2026-12-11-221114-two-term-complexes-cannot-start-strict-one-way-orbits.md).

Dependencies: none.

### 49. Strict one-way returning orbits exist over every field

Status: proved/agent

Statement: Over each field k there is an ordinary finite-dimensional algebra B₀ of finite global dimension, an ordinary finite bimodule L and a perfect X with F=(L ⊗ᴸ_{B₀} −)[1], G ⊣ F, GX=0 and GFⁿ⁺¹X → FⁿX invertible for every n≥0. The iterates are mutually orthogonal with derived endomorphism algebra exterior on four degree −1 generators. On Γ=B₀ ⋉ L the inflated X has zero regular dual and, normalized to highest cohomology 0, all sufficiently high syzygies Mₙ are graded ARC witnesses with pd_{Γᵒᵖ} Hom_Γ(Mₙ,Γ)=n−1.

Evidence: [Testing the origin on two blocks and preserving it on the ordinary line](notes/2026-12-16-155548-a-strict-one-way-orbit-over-an-ordinary-pair-in-every-characteristic.md).

Dependencies: 47, 54.

### 50. A smooth base with a wandering shifted Serre orbit over every field

Status: proved/agent

Statement: There is a finite free integral algebra ∇ such that over every field k, B=∇⊗k has finite global dimension and its symmetric trivial extension B⋉DB fails ARC. Thus the shifted Serre functor on Dᵇ(mod B) admits an orbit as in claim 46.

Evidence: [Line quiver construction and correction to the triangular proof](notes/2026-12-12-063439-a-line-of-square-zero-arrows-turns-a-returning-complex-into-an-ordinary-arc-algebra.md).

Dependencies: 46.

### 51. Orthogonal circles with a forward shift but no ambient return

Status: proved/agent

Statement: A rank-18 free ℤ-algebra on three vertices with seven arrows and four quadratic relations has global dimension at most two on every field fibre. Two explicit sequences of integral module lattices suffice so that, in each characteristic, one entire sequence has zero derived Hom between distinct members and self-cohomology equal to the circle algebra over the ground field. A rank-22 integral algebra on three vertices, eight arrows and five quadratic relations carries explicit right-free bimodules of ranks 3 and 5. Each advances its corresponding cyclotomic family integrally and is fully faithful on the thick subcategory generated by the family in each good field fibre. On the seven-arrow algebra the same advances lift to perfect integral bimodule complexes. The backward shift on the thick subcategory cannot extend to an ambient triangulated endofunctor on either algebra. Their classes satisfy [Vₙ₊₁]=ℓ[Vₙ]≠0 for ℓ=3 or 5.

Evidence: [Chebyshev successor matrices and adjoints](notes/2026-12-11-193642-chebyshev-pullback-advances-the-orthogonal-circles.md). [Seven-arrow presentation and proof](notes/2026-12-11-122101-seven-arrows-for-orthogonal-circles-over-every-field.md).

Dependencies: none.

### 52. Ordinary Ext on a finite line and a direct ARC module

Status: proved/agent

Statement: Let B be a finite nonpositive dg algebra, J a finite dg bimodule and P a finite projective cell module without positive self-maps. Put V=J⊗ᴸ_B− and Eₙ=VⁿP. Assume all Eₙ are nonzero perfect, RHom_B(Eₙ,P)=0 for n>0 and V induces isomorphisms on graded maps Eₙ→B for n≥0. For widths w,b of J,P take B supported in [−d,0] with d≥2w+b+1. Shift J,P to start at −d,−d+w respectively. Over the ordinary algebra of dg B⋉J-modules in [−d,0], P with zero ideal action has infinite projective dimension and satisfies both ARC vanishings.

Evidence: [The gap, the shift correction and direct witness](notes/2026-12-12-163836-placing-the-square-zero-ideal-below-the-starting-resolution-gives-the-module-directly.md). [The high Ext comparison, fixed syzygy and dual kernel](notes/2026-12-12-152303-a-finite-line-compares-high-ext-and-uses-the-dual-kernel-directly.md).

Dependencies: none.

### 53. Actual ordinary syzygies and their Betti numbers in a returned family

Status: proved/agent

Statement: Let F be a perfect tensor endofunctor over a finite directed dg algebra, G its left adjoint and Eₓ nonzero perfect objects with cohomology in a common finite interval. Assume FEₓ≃E_{f x} and the counits GFEₓ→Eₓ are invertible. For each sufficiently large t one finite ordinary algebra has modules Mₓ without projective summands, of infinite projective dimension with zero positive regular Ext and ΩᵗMₓ≅M_{f x}. For n≥0 their degree-n maps Mₓ→Mᵧ (stable at zero) are ⊕_{r≥0} Hom(E_{fʳx},Eᵧ[n−rt]). The n-th minimal projective count is uniformly comparable to total cohomology dimension of E_{f^⌊n/t⌋x}.

Evidence: [Syzygy translation, singular maps and projective counts](notes/2026-12-16-104150-ordinary-syzygies-translate-the-marks-and-betti-numbers-read-the-size-of-the-iterates.md).

Dependencies: 52.

## The integral construction from weights to witnesses

### 54. Comparing substitution and squaring by a cotangent equation

Status: proved/agent

Statement: The integral comparison of H(z²) with H(z)² has a six-vertex three-layer presentation. For minimal systems H(z)=r+zb(1−zd)⁻¹c modulo changes of state basis, dP−Pd=Zb−cm presents the relative cotangent bundle with r fixed. Insertion of a delay preserves the tautological form. Over every field the delays zⁿ, n≥0, give mutually orthogonal circles. Fixing the root loop makes them exceptional with a single degree-two line of derived maps between distinct weights. Insertion advances n by one.

Evidence: [The commutator, the first two powers and their inverses, and the quadratic presentation](notes/2026-12-12-111932-one-commutator-compares-the-lengths-over-every-field.md). [The cotangent calculation, rational self-map and derivative pencil](notes/2026-12-16-092511-the-cotangent-bundle-of-based-rational-maps-and-the-two-doublings.md).

Dependencies: none.

### 55. The delays are graded local systems on the mapping torus of doubling

Status: proved/agent

Statement: In the common three-layer algebra of claim 54, of rank 316, the delay functors from representations of π=⟨a,h | ha=a²h⟩ at each nonnegative weight induce mutually orthogonal fully faithful embeddings on bounded derived categories of all modules over a field, preserving finite-dimensional cohomology. Delay insertion raises the weight by one. Over ℤ the finite locally free sums form an open and closed substack on the chart with links and W,g,J invertible. This substack is the disjoint union by weight ranks of products of π-representation stacks. Pinning g on the constant lines fills the vertical loop on a single weight and contributes one degree-two class between different weights.

Evidence: [Rectangular comparison, local systems, recognition and deformation over rings](notes/2026-12-16-092926-graded-local-systems-on-the-mapping-torus-of-doubling-in-the-arc-comparison.md).

Dependencies: 54.

### 56. Rigidity or escape forces the scalar delay over 𝔽₂

Status: proved/agent

Statement: In the invertible commutator chart at root rank one over 𝔽₂ the pure delay is characterized equivalently by pinned rigidity, by common circle self-cohomology, or by an infinite subsequence of insertions orthogonal in one direction. On a connected base with such an 𝔽₂ fibre any root-rank-one family satisfying one of these tests on that fibre belongs to the graded family of claim 55 over the entire base.

Evidence: [The logarithmic determinant and its transport to rectangular variations](notes/2026-12-16-162408-rigidity-and-escape-force-the-delay-at-root-rank-one-over-the-field-of-two-elements.md).

Dependencies: 55.

### 57. The missing faces of a simplicial complex determine orthogonality

Status: proved/agent

Statement: For a simplicial complex K on [d] let Z_K be the union in (D²)ᵈ of products having disk factors on a face and circle factors elsewhere. In the diagram of common and pinned comparisons over K, the marks x∈ℕᵈ have derived maps x→y given over any commutative base by the ideal v_S R_K in the cellular moment-angle dg algebra R_K of Z_K. Here S={i : xᵢ≠yᵢ} and v_S is the product of the disk orientations there. Composition is multiplication. Cohomology vanishes for nonfaces and equals H*(Z_{link_K S}) raised by 2|S| for faces, retaining all remaining indices.

Evidence: [Coherent disk diagram, composition, link formula and generation](notes/2026-12-16-095021-relative-cochains-on-a-moment-angle-space-compute-the-multiweight-category.md).

Dependencies: 54, 55.

### 58. Two restrictions reflect positive degree q to degree 2−q

Status: proved/agent

Statement: Let r,s:𝒯→𝒞 be enhanced exact functors with compatible root evaluations er≃es. Suppose rYᵢ≃Nᵢ≃sYᵢ agree on a root line, and both proper families are totally orthogonal at distinct indices with connected nonnegative self-cohomology. If r_*−s_* is invertible on positive self-cohomology from Yᵢ to Nᵢ, a triangular dg category has orthogonal objects with formal endomorphism algebra k⊕D Ext⁺(Nᵢ,Nᵢ)[−2] and square-zero reduced part. For smooth proper 𝒞 and root evaluation e:𝒞→perf(k), the root trace defines K(N)=fib(N→𝕊N) with 𝕊 the Serre functor. The defect Q(X,N)=RHom(X,K(N)) satisfies D Q(N,X)≃Q(X,N)[1]. In any finite acyclic quiver gluing by t-exact functors on Dᵇ(mod_fl k[[t]]), every nonzero object has a positive odd self-map.

Evidence: [Root compatibility](notes/2026-12-12-064639-take-the-root-component-before-dualizing-the-two-readings.md). [Reflection by two restrictions](notes/2026-12-08-212103-two-restrictions-of-the-punctured-cube-give-the-signed-orbit.md). [Serre splitting, relative Calabi–Yau defect, Euler and acyclic-quiver circle no-go theorems](notes/2026-12-10-082444-why-degree-reflection-shifts-by-two-and-cannot-reflect-a-circle-directly.md). [Exact QPA checks across characteristics](../../results/auslander-reiten-counterexample/degree-reflection-q05.md).

Dependencies: none.

### 59. An integral orbit on one punctured square

Status: proved/agent

Statement: The commutator construction of claim 54 gives an orthogonal sequence with a single integral kernel on a 25-vertex directed dg diagram consisting of one punctured square with additional arrows. Its right adjoint advances the marked family and its tensor functor returns it with invertible counit on every field fiber. There are just two self-map degrees, 0 and −1, with dimension one in each. Finite lists of paths and elementary matrix operations suffice without compact approximation, extra windows or an auxiliary factor. One integral ordinary algebra and module then refute ARC over every field.

Evidence: [Finite path lists](notes/2026-12-12-133009-a-finite-field-arc-construction-using-only-words-derivatives-and-finite-cones.md). [The signed square](notes/2026-12-12-141425-a-signed-orbit-inside-one-square.md).

Dependencies: 54, 58.

### 60. An integral construction from graphs on the projective line

Status: proved/agent

Statement: On the eight-vertex projective-line diagram the graphs of zⁿ are mutually orthogonal circles. Pinning leaves exceptional objects with a degree-two line between distinct weights. Coordinate multiplication shifts n by one. Joining two copies with the interchange relation omitted gives a finite free ℤ-algebra and representation with infinite projective dimension and both ARC vanishings over every nonzero commutative base. After deleting projective summands over fields its Betti growth is quadratic.

Evidence: [Join, transport of the filtered diagonal, finite adjunction and ordinary realization](notes/2026-12-16-124815-a-join-and-a-finite-arc-module-from-the-projective-line.md). [Extending a section and dividing at two points](notes/2026-12-16-124226-one-extension-of-a-section-compares-pullback-and-composition-in-both-orders.md).

Dependencies: 53, 58.

### 61. A module violates ARC exactly when every positive iterate changes a nonface

Status: proved/agent

Statement: Let K be a simplicial complex containing all d vertices, D∈K, and f(x)=σx+a for σ∈Aut(K) preserving D and a∈ℕᵈ. For all sufficiently large t one finite free integral algebra gives on each field fibre indecomposables Mₓ of infinite projective dimension with ΩᵗMₓ≅M_{f x} and zero positive regular Ext. Positive self-extensions occur in disjoint bands indexed by exactly those r>0 with {i : (fʳx)ᵢ≠xᵢ}∈K. For translations every Mₓ violates ARC iff supp(a) is a nonface. For K={∅,{1},{2}}, D=∅ and f(x₁,x₂)=(x₂+1,x₁+1), even b=|x₁−x₂| gives ARC and odd b gives first and last positive self-Ext in degrees bt−2 and bt+5.

Evidence: [The criterion, the sharp bound and prescribed finite patterns](notes/2026-12-16-104941-missing-faces-control-arc-and-the-exact-times-of-self-extensions.md). [Graded links, coordinate lines, the integer slopes and realization](notes/2026-12-16-104808-the-returned-motions-of-a-grid-are-exactly-translations-and-simplicial-permutations.md).

Dependencies: 53, 57.

### 62. A grid of ordinary ARC witnesses with extensions prescribed by faces

Status: proved/agent

Statement: For every simplicial complex K containing all d vertices, one finite free integral algebra has a family of modules indexed by ℕᵈ which over every field, up to projectives, are pairwise nonisomorphic indecomposable ARC witnesses. At distinct x,y positive Ext is nonzero exactly when their change set S is a face. Every finite graph is a positive Ext graph on pairwise stably orthogonal such witnesses.

Evidence: [Two readings on tuples and the common ordinary realization](notes/2026-12-16-095401-links-of-faces-govern-mixed-extensions-on-a-grid-of-ordinary-arc-modules.md).

Dependencies: 52, 57, 58, 59.

### 63. Polynomial Betti growth of every integer degree at least two over every field

Status: proved/agent

Statement: For each p≥2 one finite free integral algebra and one symmetric order have over every field indecomposable ARC witnesses with n-th Betti number comparable to (1+n)ᵖ. The ordinary ones have singular self-maps in degrees 0,−1 only, a line in each, and the symmetric ones have stable endomorphisms the dual numbers.

Evidence: [The square, Kronecker shifts, symmetric induction and the lattice obstruction](notes/2026-12-16-104536-quadratic-growth-on-the-integral-square-and-a-lower-bound-for-product-orbits.md).

Dependencies: 53, 59.

## What can occur on ARC witnesses

### 64. Graded tensor presentations characterize ordinary derived endomorphism algebras

Status: proved/agent

Statement: Over any field k, a nonzero unital dg or A∞ algebra occurs as the derived endomorphisms of a bounded finite complex over a finite-dimensional ordinary algebra of dimension r+1 exactly when it has a dg model whose underlying graded algebra is End_k(V)⊗T(W), with V finite graded and W of dimension r in degree one. Every square-zero degree-one derivation on this graded algebra is allowed. The least r counts the minimum ambient dimension minus one.

Evidence: [Graded presentation and reconstruction proof](notes/2026-12-11-124412-recognizing-ordinary-derived-endomorphisms-from-the-underlying-graded-algebra.md).

Dependencies: none.

### 65. All ordinary-to-singular comparison maps with finite cohomology

Status: proved/agent

Statement: Over any field, a unital dg algebra map U→E of finite total cohomology occurs up to arrow quasi-isomorphisms as the full comparison on a finite ordinary ARC counterexample iff HⁱU=0 for i≠0, HⁱE=0 for i>0, H⁰E≠0 and H⁰U→H⁰E is onto. One may take the regular right H⁰U-module inflated along an algebra quotient. In particular every proper connective algebra of nonzero cohomology occurs as singular endomorphisms, on an indecomposable precisely for local H⁰.

Evidence: [Realization on projective complexes, a finite model with prescribed degree zero and the disk construction](notes/2026-12-14-023710-all-ordinary-to-singular-comparison-maps-with-finite-cohomology.md).

Dependencies: 66.

### 66. Every proper connective scalar dg algebra occurs on a one-dimensional simple ARC witness

Status: proved/agent

Statement: Over any field k a unital dg algebra E with finite total cohomology is realized as the enhanced singular endomorphisms of a one-dimensional simple right ARC witness iff H^{>0}E=0 and H⁰E=k by the unit. More generally every finite nonpositive dg algebra C with d C⁻¹=0 occurs on a witness inflated from the regular module of S=C⁰ with ordinary endomorphism ring S, provided S≠0. For S=kʳ this simultaneously prescribes mixed singular maps between r pairwise distinct one-dimensional simples with all positive ordinary extensions between them zero. A given finite free nonpositive dg algebra over ℤ with C⁰=ℤʳ and d C⁻¹=0 has a single finite free ordinary realization working in all field fibres.

Evidence: [A finite model, a line with only one end relation, triangular gluing and a multiplicative proof on disks](notes/2026-12-14-013300-every-proper-connective-scalar-dg-algebra-occurs-on-a-one-dimensional-simple-arc-witness.md).

Dependencies: 1.

### 67. Arbitrary finite two by two algebras parametrize comparisons without a cohomology bound

Status: proved/agent

Statement: Take a finite-dimensional k-algebra G, complementary idempotents e,f and S=fGf with S/fGeGf≠0. Adjoin h=ehe of degree −1 and dh=e. The arrows S→fG⟨h⟩f are exactly the ordinary-to-singular dg comparisons of ARC counterexamples up to equivalence over any field. Every such comparison occurs on the regular right S-module via an ordinary algebra surjection, preserving all compositions for any splitting of f. In particular every ARC brick with End=k admits a one-dimensional simple representative with the same singular dg algebra. Nonzero dg quotients by a single idempotent give precisely the possible singular dg algebras.

Evidence: [A first kernel gives the regular module realization](notes/2026-12-14-054636-one-first-kernel-realizes-every-arc-comparison-on-the-regular-module-of-its-endomorphism-algebra.md). [One triangular algebra, a pair of rows and induction of a bar resolution](notes/2026-12-14-054254-every-two-by-two-algebra-gives-a-comparison-on-an-ar-orthogonal-module.md).

Dependencies: 1.

### 68. All negative singular dimensions on a one-dimensional simple

Status: proved/agent

Statement: Over any field the sequences (dim H^{−1−n}S_A(M))_{n≥0} for modules with bounded regular dual are precisely the sequences (dim Torₙ^R(V,U))_{n≥0} on arbitrary finite pairs over finite-dimensional algebras. Every such sequence occurs on a one-dimensional simple ARC counterexample with formal singular dg algebra and square-zero negative part. This includes all sequences of nonnegative integers that are eventually quasipolynomial and every walk-count sequence aCⁿb with nonnegative integral data.

Evidence: [Correcting the tensor product and prescribing the dual at a new source](notes/2026-12-14-045343-tor-series-are-exactly-the-negative-singular-dimensions-on-one-dimensional-arc-witnesses.md).

Dependencies: 1, 8.

### 69. The singular dg algebras obtained by taking paths on joins of circles

Status: proved/agent

Statement: For the characteristic-zero construction of claim 30 on s≥2 ordinary circles yielding an ARC witness, put t=2s−2 and bᵢ(z)=Σ_{n≥0} dim H^{−1−n}S(Vᵢ) zⁿ for inputs Vᵢ. The series D(z) of extra singular dimensions in degrees −n, omitting the unit, equals (∏ᵢ(1+z² bᵢ(z))−1)/(z²(1−zᵗ)). The possible series are precisely B(z)/(1−zᵗ) where B is any Tor series as in claim 68. Every output is formal with square-zero complement to k, so the series determines the entire singular dg algebra. Every allowed series occurs with first ARC witness at the second syzygy.

Evidence: [Counting by degree, a circle from two pairs of points, and the converse for any period](notes/2026-12-14-045510-the-exact-series-of-singular-dimensions-after-joining-circles-and-taking-paths.md). [Factorization through arbitrarily far shifts of the overlap and coherent primitives for products of every length](notes/2026-12-14-052001-the-overlap-forces-formality-and-zero-extra-products-on-every-successful-path-construction.md).

Dependencies: 27, 28, 30, 68.

### 70. An infinite self-orthogonal semibrick over every field

Status: proved/agent

Statement: A finite free integral algebra supports finite free modules M_i for i≥0 with RHom(M_i,M_j)=δ_ij k over every nonzero commutative base k. They have infinite projective dimension and a line at a common idempotent. One may also require infinite grade or, separately, a symmetric integral algebra with ordinary maps surviving stably. In particular one symmetric algebra has an infinite semibrick of mutually positive-Ext-orthogonal ARC witnesses even over 𝔽₂.

Evidence: [The integral bar and the two versions of the transfer](notes/2026-12-16-175644-an-infinite-self-orthogonal-semibrick-over-every-field-from-the-integral-comparison.md).

Dependencies: 1.

### 71. Which module categories are extension closures of ARC bricks

Status: proved/agent

Statement: For a split basic finite-dimensional R over any field, mod R is the exact extension closure of pairwise Hom-orthogonal ARC bricks iff its vertex simples have no self-Ext in degrees 1 and 2, equivalently no loops or minimal relations returning to the same vertex. Three-dimensional bricks suffice over one symmetric algebra or at infinite grade. All ambient Ext of filtered objects vanish above degree two in this realization. Two such bricks give an alternating Massey product excluding zero at any prescribed odd length ≥3.

Evidence: [Three levels, the relation space and the dg comparison](notes/2026-12-16-172855-which-module-categories-are-extensions-of-a-family-of-arc-bricks.md).

Dependencies: 14.

### 72. All bounded-dimensional cochains over one symmetric algebra

Status: proved/agent

Statement: For each d one symmetric integral algebra has over every field a sequence of ARC bricks for each finite simplicial complex Y of dimension ≤d. On each sequence the derived maps are k on the diagonal, zero backwards and C*(Y;k) on all strictly increasing pairs with composition given by cup product, up to dg equivalence on all finite subsequences. Distinct sequences may be taken mutually orthogonal.

Evidence: [The top of a projective interval and a cone at that point](notes/2026-12-16-193342-one-symmetric-algebra-carries-the-cochains-of-every-space-of-bounded-dimension.md). [Tuples of labels over the faces of a simplex](notes/2026-12-16-192538-orthogonal-arc-modules-encode-all-finite-categories-of-bounded-height.md).

Dependencies: 70.

## Restrictions on counterexamples

### 73. Self-orthogonal modules over symmetric algebras of dimension at most eight over finite fields

Status: proved/agent, with a verified-computationally finite input (integral Hom bases and projective resolutions for the ten summands of the nodal cubic socle-quotient generator)

Statement: Over any algebraic extension of any finite field, every self-orthogonal finite module over a symmetric algebra of dimension at most eight is projective. It suffices that each geometric basic block have dimension at most eight. In the eight-dimensional nodal cubic algebra every nonprojective finite module has a nonzero self-extension by degree 21 over any field.

Evidence: [The complete reduction, including the binary quartic and the ternary cubic](notes/2026-12-08-044019-self-extensions-over-symmetric-algebras-of-dimension-at-most-eight-over-finite-fields.md). [The ten-summand generator and integral projective resolutions](notes/2026-12-08-044019-a-ten-summand-generator-of-the-nodal-cubic-socle-quotient.md). [All characteristics, including filtered cubics in characteristic two](notes/2026-12-08-052813-symmetric-algebras-of-dimension-at-most-eight-over-every-finite-field.md).

Dependencies: none.

### 74. Self-extension bounds for radical-cube-zero algebras

Status: proved/agent

Statement: Let rad³A=0 with A/rad A a product of r matrix rings over division algebras Dᵢ and separable over k. Write r̄=Σᵢ[Z(Dᵢ):k]. For M with zero positive regular Ext, projectivity is equivalent to vanishing of self-Ext in degrees 1 through min(2r+1,2r̄), or min(2r+1,2r̄−1) for symmetric A. In the split case the extremal bound lies between 2r−1 and 2r and equals 2r−1 in the split weakly symmetric class.

Evidence: [The separated-quiver comparison](notes/2026-12-08-144924-projective-factorizations-vanish-on-both-layers-in-the-separated-quiver.md). [The two-layer bound](notes/2026-12-08-144924-two-radical-layers-bound-the-first-self-extension-by-twice-the-simple-count.md). [Duality and the separable radical-cube-zero bound](notes/2026-12-10-141212-simple-fixing-anti-involutions-cellular-thresholds-and-nonsplit-radical-cube-zero-bounds.md).

Dependencies: none.

### 75. Simple-fixing duality excludes certain covers but allows symmetric witnesses

Status: proved/agent

Statement: Over every field containing a unit of infinite
multiplicative order, ARC fails for a split basic Graham–Lehrer
cellular algebra with 32 simples, even with semisimple cell
modules. The doubled-arrow construction before the cellular
extension has the same simple count, a nonsingular Cartan
matrix and a simple-fixing k-linear anti-involution.
Over the same fields there is also a symmetric split basic
example with 16 simples, a simple-fixing anti-involution
preserving the symmetrizing trace, and a nonprojective
self-orthogonal module. Its Cartan matrix has rank eight.
One can impose symmetry and Graham–Lehrer cellularity
together, with 2048 simples, semisimple cell modules and
an invariant symmetrizing trace.

Every characteristic-zero field also admits a
187489-dimensional split basic algebra with thirteen simples
and a simple-fixing k-linear anti-involution where ARC fails.
A witness is the second syzygy of an eight-dimensional
exceptional module. More generally the ordinary one-vertex
cubic removal respects split basic simple-fixing involutions
and gives ARC failure in characteristic zero whenever the
original mark has regular Ext bounded by two, scalar self-Ext
in degrees zero and three only and the cubic is a characteristic
value. In characteristic different from two, existence of
a cellular counterexample is equivalent to existence of a
split basic simple-fixing example with nonsingular Cartan
matrix. Equivalently one can require that the modules
orthogonal in positive Ext from the witness both before
and after duality span the rational Grothendieck group.
Such a spanning class closed under sums and containing
projectives and injectives allows a cellular square-zero
extension using outer squares from the class and having
semisimple cell modules.

For a Type II ARC brick M with End(M)=k, the cover End_A(A⊕M)ᵒᵖ admits no simple-fixing anti-automorphism.

Evidence: [Symmetric and cellular together](notes/2027-01-01-074706-a-symmetric-cellular-algebra-violating-tachikawa-ii.md),
[the symmetric split basic construction](notes/2027-01-01-073024-a-symmetric-split-basic-auslander-reiten-counterexample-with-a-simple-fixing-anti-involution.md),
[the cellular counterexample](notes/2027-01-01-065324-the-auslander-reiten-conjecture-fails-for-cellular-algebras.md),
[cellular square-zero extensions](notes/2027-01-01-063901-when-a-square-zero-extension-can-be-made-cellular.md) and [the split basic construction and transfer](notes/2027-01-01-063144-a-split-basic-auslander-reiten-counterexample-with-a-simple-fixing-anti-involution.md) (Codex /root, no independent audit or owner check). [Duality and the separable radical-cube-zero bound](notes/2026-12-10-141212-simple-fixing-anti-involutions-cellular-thresholds-and-nonsplit-radical-cube-zero-bounds.md).

Dependencies: 9 for the cover obstruction. The thirteen-simple proof uses the punctured square and
one-vertex bar construction. The cellular counterexample uses
7, the finite-support formula and the one-arrow method.

### 76. Finite monodromy on a circle already gives a point

Status: proved/agent

Statement: If a finite-order automorphism and a compatible finite-order semilinear bijection on a nonzero module of bounded regular dual give a mapping torus circle with empty interior, the same module over a finite skew group algebra has bounded dual, empty interior and ordinary self-cohomology a finite étale algebra in degree zero. Splitting and tensor descent give a scalar point. An ordinary circle alone gives an ARC witness on the skew group algebra if the vertex module is nonprojective with positive regular Ext zero. An empty-interior circle of this form is impossible if the vertex algebra geometrically has a nonnegative grading with finite global dimension in degree zero, regardless of compatibility. It is also impossible for any symmetric vertex algebra over 𝔽₂.

Evidence: [Finite cyclic invariants, a trace-one projection, gradability and the adjoint of the return](notes/2026-12-14-022127-finite-monodromy-on-a-circle-already-gives-a-point.md).

Dependencies: 24.

## Orders over Cohen–Macaulay bases

### 77. Infinite CM-dominant dimension without a Gorenstein order

Status: proved/agent

Statement: One finite free ℤ-algebra Γ gives an R-order B = C ⊗_ℤ Γ for every commutative Noetherian Cohen–Macaulay local ring R with canonical module K, taking C = R for Gorenstein R and C = R ⋉ K otherwise. Its canonical module has infinite projective dimension on both sides. If B is semiperfect, in particular for complete R, both CM-dominant dimensions are infinite. Over a non-Gorenstein R no nonzero finite free R-order admits a nonzero projective CM-injective module.

Evidence: [Coresolutions over the order, minimality and the canonical module](notes/2026-12-16-223711-infinite-cm-dominant-dimension-without-a-gorenstein-order.md).

Dependencies: 1.

## Infinite grade from representation theory

### 78. Ordinary realization and the transfer from infinite grade

Status: proved/agent

Statement: Let R be a proper connective dg algebra over a field k. From any nonzero
proper left module M with RHom_R(M,R)=0 one can construct an ordinary
finite-dimensional k-algebra with a one-dimensional injective simple S such that
RHom(S,regular)=0 and RHom(S,S)≃k. Moreover, for Q proper with cohomology in [−d,0]
and H⁰(Q)≠0 there is an ordinary realization A with at most d additional simple
labels and a fully faithful enhanced D(Q)→D(A) on the left inflating cohomologies
along A↠H⁰(Q) and inducing an equivalence on proper complexes of infinite grade. The
right categories of infinite grade are equivalent too. For a vertex e with
dim H*(eQ)=1 its left simple stays one-dimensional and injective.
For X proper with proper regular dual, ordinary realization also
preserves these two properties and the cone of evaluation
RHom(X,Q)⊗ᴸ_Q X→RHom(X,X). If this cone is nonzero and connective,
a high syzygy gives an ordinary ARC witness. If also proper it
gives S as above over a further algebra.

Evidence: [Evaluating either of two factors and building the free module](notes/2026-12-24-112254-any-nonzero-complex-of-infinite-grade-gives-an-ordinary-injective-simple.md)
· [Ordinary realization and the two perpendicular categories](notes/2026-12-24-125944-keeping-the-whole-category-of-infinite-grade-in-an-ordinary-realization.md)
· [Derived tensor tests and the two-arm construction](notes/2026-12-24-102903-a-derived-tensor-product-of-dimension-one-removes-all-self-extensions.md)
· [Dimension shifting, a single comparison and preservation of the source](notes/2026-12-25-113249-a-single-comparison-removes-self-extensions-and-keeps-the-source.md)
· [The cone of evaluation and the passage to a module](notes/2026-12-25-143954-one-positive-self-extension-on-the-orbit-over-every-field.md#4-returning-to-ordinary-modules)

Dependencies: 7, gorenstein-symmetry-counterexample:186.

### 79. Ordinary Morita equivalence on two open sets as input for ARC

Status: proved/agent

Statement: Suppose a finite quiver presentation of R has confluent quadratic
reductions decreasing a multiplicative length-first order, with a finite bound
h≥2 on the length of paths whose adjacent pairs are all forbidden. Take two
right-flat epimorphisms specified on modules by matrix invertibilities and a
k-linear Morita equivalence from the first module category to the second. A ray of
nonzero finite modules obtained by iterating this equivalence gives an ordinary
injective simple of infinite grade over a finite-dimensional algebra if the second
localization kills every module passing a common set of matrix invertibility tests
satisfied by the initial module. The initial finite directed algebra needs only h+1
layers. The same conclusion holds for a quadratic presentation if the path-length
associated graded algebra has a finite graded bimodule resolution of its diagonal
by free vertex pairs with generators in weights 0 through h.

Evidence: [An ordinary finite window and the test on modules](notes/2026-12-25-001249-ordinary-localizations-and-morita-equivalence-suffice-for-arc.md)
· [The graded diagonal criterion](notes/2026-12-25-110518-the-coxeter-functor-of-any-non-dynkin-quiver-gives-a-missing-predecessor.md#4-the-finite-layers)

Dependencies: 78, representation-at-infinity:52.

### 80. Central parameters and the Kronecker reflection

Status: proved/agent

Statement: Data of 79 with both charts inverting elements of a common finitely
generated commutative central parameter algebra, and with localized parameter
actions identified by an isomorphism under the equivalence, exist exactly over
fields not algebraic over finite fields. This covers central localizations of
finitely generated algebras with finitely generated center. In the positive case the
doubled Kronecker reflection gives dimensions (n+1,n) starting at a vertex simple,
with four layers and a returning adjunction on 24 vertices before ordinary
realization. In characteristic zero the parameter advances by one. More generally,
in 79 if the second localization inverts a central t with tᵈ∈ReR for d≥1 and a
sum of vertices e killing the initial module, the adjunction uses just one copy
of the layered algebra tensored with the three-vertex auxiliary of representation-at-infinity:52.

Evidence: [The orbit of a character and the finite subfield bound](notes/2026-12-25-002342-the-field-obstruction-for-finitely-many-central-parameters.md)
· [The two open sets and the generic obstruction](notes/2026-12-25-001333-a-doubled-kronecker-reflection-gives-the-origin-for-arc.md)
· [The intermediate localization and the compact lift](notes/2026-12-25-002010-inverting-the-parameter-at-one-vertex-suffices-for-a-single-copy.md)

Dependencies: 79.

### 81. Coxeter functors and infinite order on the Grothendieck group

Status: proved/agent

Statement: Over a field with a unit of infinite order each finite connected
acyclic non-Dynkin quiver Q with n vertices gives representation-at-infinity:52 from any source simple by
multiplicative middle convolution. In characteristic zero the additive version
gives 79 with 3n(n+3) vertices and ordinary Coxeter dynamics on Q. Two copies
with trace parameters also suffice for Q with an unoriented cycle, including
parallel arrows. In characteristic zero any finite-dimensional split directed
algebra with n vertices and an invertible derived bimodule of infinite order
on K₀ gives the conclusion of 78. This includes all such Q. The adjunction
uses ≤6n² vertices. An alternative using a Kronecker pencil needs no lift.
For Q with the Serre functor it gives ≤4n+8 simple labels in the final ordinary
algebra over a field defining the pencil, including the original field in
Euclidean type.

Evidence: [Ordinary Coxeter functors and the additive proof](notes/2026-12-25-110518-the-coxeter-functor-of-any-non-dynkin-quiver-gives-a-missing-predecessor.md)
· [Finite directed models for diagrams with equations](notes/2026-12-25-110848-finite-directed-models-for-diagrams-with-central-parameters-and-equations.md)
· [Multiplicative middle convolution](notes/2026-12-25-111005-multiplicative-middle-convolution-from-any-non-dynkin-quiver.md)
· [The hyperplane construction](notes/2026-12-25-113414-cutting-off-one-fibre-of-an-orbit-by-clearing-denominators.md)
· [The two hereditary blocks and weighted reflections](notes/2026-12-25-113707-two-hereditary-blocks-and-the-trace-of-a-coxeter-iterate.md)
· [A matrix test in characteristic zero](notes/2026-12-25-113852-an-infinite-orbit-on-the-grothendieck-group-suffices-in-characteristic-zero.md)
· [The Kronecker pencil and the ordinary bound](notes/2026-12-25-115911-a-kronecker-pencil-removes-the-lifting-step-in-characteristic-zero.md)
· [A moving exceptional object](notes/2026-12-25-115112-a-moving-exceptional-object-gives-infinite-grade-without-lifting-a-predecessor.md)

Dependencies: 78, 79, 80, representation-at-infinity:52.

## Diagrams and extensions

### 82. When all maps of diagrams survive in the singularity category

Status: proved/agent

Statement: For an ordinary finite acyclic quiver of exact k-linear functors between
module categories, choose vertex families preserved by the functors.
Require bounded [U,V] and [U,R] and I_R(U,V)=RHom_R(U,R)⊗ᴸ_R V=0
on each family over R. For each arrow F:R-mod→S-mod require bounded
[V,F(R)] from the target family. Given an auxiliary module with a line
satisfying the vertex hypotheses, there is an exact functor from diagrams
to modules over an ordinary Γ. On the bounded derived subcategory with
entries in the thick closures, it preserves all derived maps even into
D_sg(Γ) and gives bounded maps to Γ. For the original diagram algebra
itself these conclusions hold iff every path F has the arrow bound
and RHom_S(V,F(R))⊗ᴸ_R U=0 on the endpoint families. For a star of
arrows L⊠F into a common target, L satisfying the vertex hypotheses,
one may keep the star shape using one-point coextensions at the sources.
The S-modules V with assigned targets L⊠V need only the three bounds
on [V,V′], [V,S], [V,F(R)], and L need have no specified line.

Evidence: [Gluing categories, the path test and two realizations of a star](notes/2026-12-25-215848-gluing-categories-whose-maps-survive-on-high-syzygies.md)
· [Nakayama orthogonality and a single gluing triangle for ARC](notes/2026-12-26-101812-a-presilting-object-by-gluing-along-a-single-morphism.md)

Dependencies: 7, 9.

### 83. Diagrams of partial injections and local systems

Status: proved/agent

Statement: For dim eM=1 and Ext*_R(M,M)=k⊕k[−1], label a finite directed algebra
by nonempty sets I_i and partial injections on arrows respecting products.
Use R^{⊗I_i} on each diagonal and keep matched factors, apply e on lost
ones and insert M on new ones. Inductions of M^{⊠I_i} have formal derived
map category with a summand Λ(k^{I_j}) in degrees starting at zero from j
to i per arrow f:i→j, and (f,b)∘(g,c)=(gf,g_*(b)∧c). If RHom_R(M,R)⊗ᴸ_R M=0
their singular dg category uses the same rule deleting arrows of rank zero.
With bounded regular Ext for M, a finite cone gives an ARC witness by high
syzygy iff its image is nonzero and has no positive self-maps. For shifts
in [u,v] the criterion needs only top of that tensor ≤u−v−max_i |I_i|.
Without rank-zero arrows, if |I_i|≤2, replacing entries V_i by M^{⊠I_i}⊗V_i
in any nonzero bounded derived object gives a self-map in degree 1 or 3.
There is a fixed poset and a complex V on it with self-map dimensions
1,2,1 in degrees −2,−1,0 alone. For each r≥2 it has labels of sizes
r through 3r with ranks ≥r−1 such that for any M with dim eM=1 this
replacement preserves all derived maps on the thick subcategory generated
by the cohomology modules of V. If self and regular Ext of M are bounded
and top(RHom_R(M,R)⊗ᴸ_R M)<0, high syzygies of the resulting complex
violate ARC for sufficiently large r.
For f_ij:P_j→P_i a contravariant diagram of finite posets on a finite
poset, take the total poset ordered by i≤j, x≤f_ij(y). On bounded complexes
locally constant in cohomology on each P_i, pullback then replacement
without rank-zero comparisons can preserve all derived maps for every
M with dim eM=1 iff each component of each |P_i| has Euler characteristic
zero. If the tensor above is zero the maps are preserved also in D_sg.

Evidence: [Partial injections and exterior algebras](notes/2026-12-25-182111-a-diagram-of-partial-injections-computes-the-maps-between-high-syzygies.md)
· [A fixed poset and an obstruction from marking a position](notes/2026-12-25-195310-one-complex-on-a-fixed-poset-for-different-input-algebras.md)
· [Euler zero and covers by convex sets](notes/2026-12-25-212134-covering-a-finite-space-when-its-euler-characteristic-vanishes.md)
· [Local systems, arbitrary diagrams and the two cup products](notes/2026-12-25-212536-euler-characteristic-zero-realizes-diagrams-of-local-systems-inside-singularity-categories.md)

Dependencies: 7, 9, representation-at-infinity:35.

### 84. From generalized Auslander–Reiten to Auslander–Reiten by a period

Status: proved/agent

Statement: Over every k, from any finite Z of infinite pd over R with
Extⁱ_R(Z,Z⊕R)=0 for i>c≥0 one obtains an ARC witness over a further
ordinary finite-dimensional k-algebra. It is any nonsplit extension
of Ω^{n+4}U by ΩⁿV for the two constructed modules, unique up to
isomorphism, with n=8(c+1)+7. More generally a proper nonperfect object
with proper self and regular derived Hom over a proper connective dg
algebra suffices. Every such Z also supplies a pair X,Y over another
algebra A with bounded self and regular Ext, Ext*(X,Y)=k in degree d
alone, d≥1, and top(RHom_A(X,A)⊗ᴸ_A Y)≤d−1. Conversely X of any such
pair contradicts GARC. Given a unit q of infinite order a direct
construction from the pair gives an ARC witness by a nonsplit extension
of Ω^{s+d}U′ by ΩˢV′, unique up to isomorphism, with s above the four
bounds. With q of finite order m this last extension has nonzero
self-Ext in degrees ml and ml+1 for the chosen period l.
In characteristic zero take two modules M_i over R_i with
End(M_i)=k, Ext¹(M_i,M_i)=k, no higher self-Ext and no positive regular Ext.
If one first extension lifts to a bimodule self-extension of its algebra,
an ordinary algebra Γ and module C can be constructed with Ω²C violating ARC.
Over any field, given ends with Ext rings k[s,x]/(x²), k[r,y]/(y²)
with x,y of degree one and s,r of degree two, an exceptional diagram
of exact tensor functors with arrows f,1 and y f x≠0 forces characteristic
zero and the graded comparison f s=r f+y f x up to rescaling.
In characteristic zero one nonprojective scalar brick over a self-injective
algebra with τM≃M and stable Hom(M,ν^i M)=0 for all i≠0, ν Nakayama,
supplies both inputs.
Over any field with an infinite-order unit, stable End(M_i)=k suffices
in place of End(M_i)=k with one lift for an ordinary Ω³ witness.
Without lifts, if Ext*(X,X)=k⊕k[−d], d≥2, Ext^{≥d}(X,A)=0 and
Ext*(X,I)=k in degree zero for some I over A, one obtains an Ω^{d+1}
witness. This includes the ordinary join of two copies from the same
non-Dynkin tree, with d=3.
In characteristic zero for X of finite pd d with Ext*(X,X)=k⊕k[−1],
infinitely many twists up to isomorphism under automorphisms are equivalent
to a nonsplit derivative and suffice for an ordinary Ω^{2d+1} witness
and an injective line of infinite grade on a further algebra.

Evidence: [An identity that splits and the ordinary construction over every field](notes/2026-12-25-204458-from-generalized-auslander-reiten-to-auslander-reiten-over-the-same-field.md)
· [All lower extensions in a join and one mixed class](notes/2026-12-25-190323-from-any-generalized-auslander-reiten-counterexample-to-an-ordinary-one.md)
· [Two actions over any field](notes/2026-12-25-192409-two-actions-on-a-periodic-resolution-from-a-finite-space-of-singular-maps.md)
· [The determinant for a pair](notes/2026-12-25-184919-when-permutation-invariants-force-a-negative-bound.md)
· [A commuting square for the product and the period](notes/2026-12-25-123731-a-commuting-square-adds-a-yoneda-product-to-a-period.md)
· [Why a nonzero product forces the comparison](notes/2026-12-25-124708-a-nonzero-mixed-product-forces-the-change-of-period.md)
· [The elementary regular test, twisted trivial extensions and τ-fixed bricks](notes/2026-12-25-123234-two-syzygies-and-an-elementary-regular-test-for-the-change-of-period.md)
· [The general period argument and passage to an injective simple](notes/2026-12-25-121107-changing-the-period-in-a-join-of-two-circles.md)
· [The orbit test and the twisted square-zero extension](notes/2026-12-25-121258-a-brick-moved-by-algebra-automorphisms-gives-an-ordinary-construction-of-arc-witnesses.md)
· [Transport along an exceptional pair](notes/2026-12-25-121630-moving-the-kronecker-pair-inside-a-hereditary-algebra.md)
· [Two twists and an ordinary pushout for an infinite-order unit](notes/2026-12-25-122552-the-divided-difference-on-ordinary-modules-from-two-circles.md)
· [The stable brick variant](notes/2026-12-25-123429-a-stable-brick-with-one-positive-extension-suffices-for-two-twists.md)
· [Two evaluations, the same tree on both sides and the graded input](notes/2026-12-25-130420-two-evaluations-replace-a-bimodule-lift.md)

Dependencies: 7, 78.

### 85. Tensor powers and a single inclusion

Status: proved/agent

Statement: For 0≠M with bounded self-Ext and regular bound h≥0 put
I=RHom_R(M,R)⊗ᴸ_R M. Over any k, H⁰I=H^{>1}I=0 (Hom_R(M,νM)=0 if h=0)
gives an ARC witness over a further algebra. In characteristic zero
H^{2i}I=0 for i≥0 suffices. Divided powers of order m multiply negative
bounds by m in characteristic zero and by its base-p digit sum in char p.
For Ext*(M,M)=k⊕k[−a], a≥1 use these criteria. If I=0 and either a=1 or
Ext*(M,J)=k for some J one gets an ARC witness with singular self-maps
k⊕k[a] and, over another algebra, a scalar simple of infinite grade
with polynomial self-Ext generated in degree a+1.
With J it suffices that top I≤1−h−max(2a+2,1+2h,1+h+a) or that
Tor_j^R(Extⁱ_R(M,R),M)=0 for all i and 0≤j≤max(3h+1,h+2a).
For dim eM=1 and top I≤−2a−3 the tensor cube gives an ARC inclusion
with indices n,n+2a for n≥3 max(h,a+1). If I=0 its singular self-maps
are k⊕k[2a]⊕k[a]² with square-zero radical. A surjection P→M with
pd P=p finite and Ext*(P,M)=k can replace the line for ARC with
n≥3 max(h,a+1,p+1). With the line and same bound on I the double
mapping cylinder with m≥1 branches gives an infinite-pd module with zero
positive regular Ext and positive self-Ext of dimensions 2−u,m−u in
degrees a,a+1 only, u the rank of its two branch indicators. For
opposite branches on a twisted complex of any period on an acyclic
unicyclic quiver with v sources and infinite-order transport, Betti numbers
are quadratic with leading term 16v³j². The three quivers A₃,A₃,A₇
with exact functors give 24v³j² and all modules there have growth O(j²).
For a=1, dim eM=1 at an idempotent and all Tor rows zero take a proper
simplicial complex K on m≥2 vertices. In the one-arrow construction
deleting nonfaces with syzygy indices n,n+l−1, n>m max(h,2)+h+1,
l≥2, some inclusion violates ARC iff Aⁱ=⊕_{I⊆[m]} H̃^{i−|I|−1}(K_I;k)
for induced subcomplexes has top degree l, dim Aˡ=1 and A^{l−1}=0.
An infinite-order unit suffices for finite directed categories of circle
k-cohomology, hereditary embeddings in representation-at-infinity:54, nonnegatively graded self-injective
Λ≠k with Λ₀=k, and trivial extensions with an exceptional input S, dim eS=1.
For finite-pd X with Ext*(X,X)=k⊕k[−1] and infinite orbit under an exact
k-linear symmetry a power gives orthogonal iterates, hence ARC failure via representation-at-infinity:54.
Every hereditary GARC failure in representation-at-infinity:54 with s=1 or one differential supplies X.

Evidence: [The tensor cube](notes/2026-12-25-153639-a-tensor-cube-with-a-source-and-a-sink.md)
· [Maps of cubes and a finite-pd source](notes/2026-12-25-164307-maps-of-cubes-with-one-commutator-in-a-prescribed-submodule.md)
· [Two arrows for any bounded self-Ext](notes/2026-12-25-194938-two-arrows-give-the-same-first-extension-for-any-bounded-self-ext.md)
· [The cylinder](notes/2026-12-25-171449-a-double-mapping-cylinder-and-two-complementary-constant-diagrams.md)
· [Elementary proof and Betti numbers](notes/2026-12-25-172218-an-elementary-proof-of-arc-failure-from-a-cycle.md)
· [Deleting nonfaces](notes/2026-12-25-141041-delete-one-corner-of-a-square-and-take-one-inclusion.md)
· [Three quivers](notes/2026-12-25-181147-three-quiver-diagrams-and-one-nonsplit-extension.md)
· [Constant diagrams](notes/2026-12-25-153807-a-constant-diagram-on-any-finite-category-with-the-cohomology-of-a-circle.md)
· [One orbit](notes/2026-12-25-141935-one-infinite-orbit-of-a-brick-suffices-in-every-characteristic.md)
· [The graded case](notes/2026-12-25-132914-the-first-five-projectives-for-a-graded-self-injective-algebra.md)
· [Exact rows](notes/2026-12-25-135610-an-exact-row-of-maps-replaces-the-extra-copies-of-the-algebra.md)
· [A gap at the top](notes/2026-12-25-133905-a-gap-below-the-last-extension-suffices.md)
· [The first four projectives](notes/2026-12-25-131219-three-copies-of-a-circle-and-a-comparison-in-just-two-degrees.md)
· [The negative class](notes/2026-12-25-131557-the-last-comparison-from-one-marked-sphere-over-any-field.md)
· [Removing the line hypothesis](notes/2026-12-25-132001-a-circle-supplies-its-own-line-over-any-field.md)
· [The Nakayama test](notes/2026-12-25-172603-one-nakayama-test-suffices-for-a-module-with-one-first-self-extension.md)
· [Odd terms and two modules](notes/2026-12-25-184919-when-permutation-invariants-force-a-negative-bound.md)

Dependencies: 7, 78, 84, representation-at-infinity:54.

### 86. One positive self-extension from a one-sided sequence

Status: proved/agent

Statement: For X perfect over a proper connective dg algebra B with [X,X]^{≥0}
=k⊕k[−a] for a≥1 and H⊗ᴸ_B X≃k for a perfect right H, let F tensor by a proper
bimodule have left adjoint G with invertible counit at FⁱX for i≥0.
Then [FⁱX,X]=0 for i>0 gives ARC failure. If also [X,FⁱX]=0 one gets the simple of 78.
Over every field both directions occur for a=3. For ordinary B and 0≠X
of finite pd, F given by a finite bimodule complex, just [FⁱX,X]=0 for
i>0 and F:[FⁱX,B]→[Fⁱ⁺¹X,FB] invertible for i≥0 suffice for ARC by
the finite line in §2 and the negative bound in 85. Over every field
for a=1 take gl.dim B=2 and X_i=FⁱX with [X,X_i] of dimension max(2,i)
in degrees 1,2 only for i>0 and Betti polynomial i+1+(8i+6)z+(3i+2)z².
This gives a finite free integral algebra and module with infinite pd and
both ARC vanishings over every nonzero commutative ring, indecomposable
over fields with Betti growth Θ(j⁵). With an infinite-order unit two
quadratic pencils also give growing inputs by a derived equivalence.

Evidence: [One positive extension](notes/2026-12-25-143954-one-positive-self-extension-on-the-orbit-over-every-field.md)
· [One diagram over every field](notes/2026-12-25-160720-one-comparison-on-the-projective-line-over-every-field.md)
· [Four evaluation cones](notes/2026-12-25-162711-four-evaluation-cones-give-the-successor-on-the-two-kronecker-blocks.md)
· [Binary forms and integral covers](notes/2026-12-25-174132-multiplication-of-binary-forms-gives-the-ordinary-algebra-over-every-field.md)
· [A cycle of complexes](notes/2026-12-25-155402-a-cycle-of-complexes-for-a-one-sided-ext-calculation.md)
· [One chain map](notes/2026-12-25-161333-one-map-of-complexes-and-a-module-in-the-lowest-degree.md)
· [Two pencils](notes/2026-12-25-155549-two-quadratic-pencils-and-growing-kronecker-modules.md)

Dependencies: 60, 78, 85.

### 87. Tests on a graded object and two ways to glue in degree three

Status: proved/agent

Statement: For Z in the bounded graded derived category of A with bounded
regular dual and finite total singular self-maps S with S⁰=k, a high syzygy
induced to A⋉DA is nonprojective with i-th self-Ext Sⁱ⊕D S^{−1−i} for i>0,
forgetting the grading. For A nonnegatively graded with gl.dim A₀ finite,
S^{>0}=0 and projectives generated in degrees n+O(1) in term −n give
infinitely many pairwise nonisomorphic mutually positive-Ext-orthogonal
indecomposables on a fixed finite interval algebra of finite global dimension.
For a scalar fork with circular ends carrying lines and connected Euler-zero
centre, scalar endomorphisms and self-maps confined to −1,0 force any positive
gluing degree to be at least three. Degree three
realizes both tests over fields with an infinite-order unit, allowing a
cube root of unity to be adjoined in characteristic two before viewing
the two algebras over the original field.
Alternatively let M have a line at a scalar source, bounded dual, finite
E=Ext*(M,M)=k⊕E′ and RHom(M,regular)⊗ᴸM=0. For L the injective at a
scalar sink with simple P and a line at a distinct scalar source, assume
bounded dual and RHom(L,P)→RHom(L,regular)⊗ᴸL invertible with one line in
degree p≥2. An ordinary arrow algebra supports an exceptional bounded-dual
complex with graded singular self-map space k⊕E′[p−2]. If E′ is a line
in degree a>0, m copies of the coextension by M give p=m(a+1).
Such M with a=1 exist over every field. A sufficient input is a sequence
L_i of modules over a finite split directed algebra with a line on L₀,
[L₀,L_i]=0 for i>0 and two derived tensor functors given by bounded finite
bimodule complexes sending L_i to L_{i+1} for i≥0. Require the counit
for the left adjoint of the first and the unit for the right adjoint
of the second invertible on this sequence.
For the twisted Kronecker example and the all-field projective-line
example the consecutive high syzygies in the one-arrow construction,
shifted in weight, give the infinite family on a fixed interval above.
After symmetric induction the j-th Betti numbers are 8j²+O(j) and
Θ(j¹⁷), respectively.

Evidence: [One graded object, a symmetric algebra and an infinite family](notes/2026-12-26-104633-one-graded-object-a-symmetric-algebra-and-an-infinite-family.md)
· [Deleting both ends moves the reduced self-extensions](notes/2026-12-26-110646-deleting-both-ends-moves-the-reduced-self-extensions.md)
· [Two adjoints for a one-sided sequence](notes/2026-12-26-120908-two-adjoints-for-a-one-sided-sequence-give-the-symmetric-construction-over-every-field.md)
· [The graded generator counts and the interval](notes/2026-12-26-125119-one-resolution-for-symmetric-auslander-reiten-and-unbounded-numbers-of-summands.md)

Dependencies: 7, 9, 82, 86, representation-at-infinity:65.

### 88. Lifting complexes of class zero

Status: proved/agent

Statement: Fix X=D(eB) with eBe=k, infinite pd and bounded regular dual.
For every bounded finite A-complex Y of class zero in G₀(A) there is some
r with C=B^{⊗r}, P=X^{⊠r} and a map C⊠Y→K of bounded finite complexes in
the derived category of C⊗Cᵒᵖ⊗A such that RHom_C(P,K)=0 and the map becomes
invertible under −⊗ᴸ_C P. One can take r=4 for cones of arbitrary maps
U⊕U[−1]→V⊕V[−1]. From X, for any b≥1 one obtains an exceptional bounded
object Z over another ordinary algebra with bounded regular dual and
singular self-map space k in degree zero and zero in all other degrees
≥−b. If a finite module M with a line at an idempotent, bounded regular
dual and RHom(M,regular)⊗ᴸM=0 is also available, Z can have just k
in all degrees combined.

Evidence: [Lifting complexes of class zero and the role of an even cycle](notes/2026-12-26-114637-lifting-complexes-of-class-zero-and-the-role-of-an-even-cycle-in-auslander-reiten.md)

Dependencies: 7, 84, 87.

## Fields and families

### 89. Separable descent and transcendence thresholds

Status: proved/agent

Statement: For A/k finite-dimensional and L/k arbitrary, ARC fails over L iff it
fails over some finite separable E/k embedded in L. Failure of Strong Nakayama,
failure of weakly Gorenstein and existence of a nonzero bounded object of infinite
grade each have a threshold in trdegₖ L, possibly never. Every positive integer
occurs as the Strong Nakayama threshold over every prime field, even with ARC and
Generalized Nakayama always true.

Evidence: [Rigid descent, a three-vertex calculation and restriction along finite extensions](notes/2026-12-24-155309-two-different-rules-for-how-a-change-of-field-can-create-a-counterexample.md)
· [The cube of Kronecker representations and polynomial tests](notes/2026-12-24-155446-a-prescribed-number-of-independent-parameters-before-strong-nakayama-fails.md)

Dependencies: representation-at-infinity:59, representation-at-infinity:60, representation-at-infinity:63.

### 90. Extension spectra for ARC and Tachikawa II

Status: proved/agent

Statement: Over any k the possible classes of extensions L/k with ARC failure on a
fixed k-algebra, or Tachikawa II failure on a fixed connected symmetric algebra,
coincide. They are exactly unions of root conditions in L for a computable list of
separable polynomials over a finitely generated subfield with indices in a Σ⁰₂ set.
The sets of (prime p, positive n) giving failure of Auslander–Reiten over 𝔽_{pⁿ} for
one finite free integral algebra are exactly the uniformly Σ⁰₂ sets closed upwards
under divisibility in n. The same holds for Tachikawa II with a perfect symmetric
trace.

Evidence: [Binary words on the two lists, the Euler form and the first return test](notes/2026-12-24-160042-which-extension-fields-admit-an-auslander-reiten-witness.md)
· [Returning paths and reduction without losing states](notes/2026-12-24-161559-one-integral-algebra-prescribes-the-finite-fields-giving-counterexamples.md)

Dependencies: representation-at-infinity:59, representation-at-infinity:60, 89.

### 91. Extension spectra for generalized Auslander–Reiten

Status: proved/agent

Statement: The spectra of failure of GARC over extensions L/k are the same for
arbitrary and connected symmetric finite algebras. They are precisely unions for Σ⁰₂
lists of finitely generated E/F, F⊆k finitely generated over the prime field, of
conditions that E embeds over F in an algebraic closure of L with every ordered
conjugate pair having kernel on E⊗_F E contained in the multiplication kernel. They
are invariant under purely inseparable extension, and the symmetric realizations
admit witnesses with cutoff two whenever failure occurs. For finitely generated E/F
of transcendence degree d, the pair condition above is impossible below degree d. At
d it is exactly embedding E into the purely inseparable closure of the working
field, and above d exactly embedding its separable algebraic constants into the
working field. Over an algebraically closed base, GARC on a fixed algebra can
distinguish extensions of equal transcendence degree in at most one degree.

Evidence: [The diagonal condition, descent and realization](notes/2026-12-24-163738-the-extension-fields-giving-failure-of-generalized-auslander-reiten.md)
· [A rational family of curves and two points on a line](notes/2026-12-24-163954-one-extra-transcendental-parameter-removes-the-dependence-on-the-variety.md)

Dependencies: none.

### 92. Joint failure loci over all field-valued points

Status: proved/agent

Statement: On both sides of finite free ℤ[t]-algebras with t a finite tuple let
G,S,W denote Generalized Nakayama, Strong Nakayama and weakly Gorenstein failure
sets, c the least failing GARC cutoff among integers ≥2, g the same restricted to
Gorenstein-projectives. Exactly these joint rules hold on all field points. G is a
finite union of pieces defined by finitely many polynomial equations and an
enumerable list of polynomial tuples each required to have a nonzero entry. The sets
S,W come from Σ⁰₂ lists of finitely generated marked fields embedding into the
algebraic closure with the marked tuple mapping to the input tuple. The functions
c,g are minima of labels m≥2 on Σ⁰₂ lists of finitely generated marked fields
passing the pair condition of 91 over the field generated by the tuple with matching
specialization (empty minimum ∞). The two functions g agree and on each side G⊆S⊆W,
c≤g and {c<g}⊆W. Realizations can have connected fibres satisfying both lower cutoff
tests everywhere, with CM-free fibres possible if g is identically ∞.

Evidence: [The common Gorenstein-projective contribution and independent sides](notes/2026-12-24-171925-prescribing-homological-failure-sets-on-both-sides-at-once.md)
· [Simultaneous classification and replacement](notes/2026-12-24-170931-a-uniform-classification-for-all-cutoffs-from-two-onwards.md)
· [Finite simple types and simultaneous zeros](notes/2026-12-24-171429-which-parameter-sets-can-support-a-simple-of-infinite-grade.md)

Dependencies: representation-at-infinity:60, representation-at-infinity:63, representation-at-infinity:64, 89, 91.

### 93. Geometric failure loci and isolated points

Status: proved/agent

Statement: Among finite free polynomial families over a field, the closed geometric
failure loci of Auslander–Reiten are all closed subsets, with finite global
dimension possible everywhere else. For symmetric families with a perfect trace, the
closed geometric failure loci of Tachikawa II are precisely the zero sets of single
polynomials, including 0 and 1. For such symmetric families the largest dimension
permitting isolated failure of the self-Ext test is one at cutoff zero, two at
cutoff one and unbounded at every cutoff ≥2. At cutoff one every component of a
closed geometric failure locus has codimension ≤2.

Evidence: [Exterior generators and a determinant through projectives](notes/2026-12-24-162609-closed-failure-loci-for-auslander-reiten-and-tachikawa-ii.md)
· [The identity on punctured three-space and a rectangular matrix algebra](notes/2026-12-24-172410-the-three-parameter-obstruction-and-matrix-rank-drops-at-cutoff-one.md)

Dependencies: 78, 89, 92.

### 94. Arbitrarily many reflection parameters with fixed simple count

Status: proved/agent

Statement: There exist integers N,L such that for every field k with a unit of
infinite multiplicative order and every r≥1, some nonempty principal open in
the r-dimensional k-torus carries a finite free algebra and character. Every
field-valued fibre is connected split basic with N simples and radical L-th
power zero. The character gives an injective simple of infinite grade. Over
each common extension field the map from points to linear Morita classes is
uniformly finite-to-one for fixed r. A finite stratification gives such families
on the whole torus. The input uses 2+4r arrows in each direction and in
characteristic zero the central parameter can advance by one independently of
all r weights.

Evidence: [Reflection and the two relation lines](notes/2026-12-25-004940-reflection-with-independent-weights-and-a-fixed-parameter-orbit.md)
· [Uniform ordinary realization and recovery from quotients](notes/2026-12-25-005452-ordinary-counterexamples-in-arbitrarily-many-independent-parameters.md)
· [Bounding the degrees of lifted cones and the simple count](notes/2026-12-25-005643-bounded-degrees-in-the-lift-and-one-number-of-simples.md)

Dependencies: 78, representation-at-infinity:52, 79, 80.

## Exact functors on periodic complexes

### 95. All changes of period induced by exact functors

Status: proved/agent

Statement: Let F:A-mod→B-mod be exact and k-linear and d≥2 even. Write
S for the stalk at zero in the abelian category of d-periodic complexes.
Exact k-linear T on these categories with TS≅SF specified, modulo
zigzags of transformations identical there, are classified by
(c,a)∈Extᵈ(F,F)⊕End(F) in the exact category of exact functors.
On Ext*(S U,S V)=Ext*(U,V)[t] they apply F to coefficients and
send t to a t+c by evaluation. An acyclicity-preserving representative
exists iff a is invertible, and can then commute with cycles at zero.
For F the identity, a=1 gives an additive action of HHᵈ(A) on the
thick subcategory generated by the stalks in the bounded derived
category. For a finite poset its degree-d cohomology acts faithfully
there by pointwise tensoring extensions of the constant line.

Evidence: [Classification, composition, representatives and adjoints](notes/2026-12-26-160725-exact-functors-on-periodic-complexes-and-translations-of-the-period.md#1-what-is-classified)

Dependencies: none.

### 96. Changes of period on a quiver of exact functors

Status: proved/agent

Statement: For a finite acyclic quiver of exact functors F_e as in 95
with diagram algebra Γ, use lifts preserving acyclicity and cycles at
zero with pairs (c_e,a_e), giving Γ′ and stalk inclusion j. Let ρ send
each arrow f_e to f_e a_e. Every nonzero jX has infinite pd and
[jX,Γ′]≅[X,Γ] as graded spaces. For bounded U(X) and ρY≅Y one has
top I(jX,jY)=top I(X,Y)−(d−1). The module jX is exceptional iff X is
a (d+1)-sphere, (f_e (c_e)_{X_i} F_e(u_i)) is nonzero modulo
(f_e F_e(b_i)−b_j f_e) for b_i∈Extᵈ(X_i,X_i), and [m]_λ≠0 for every
m≥1. Here u:X≅ρX exists for every rigid scalar brick and λ is the
action of ρ transported by u on the top line. For such exceptional jX
with bounded dual its high syzygies violate ARC iff top I(X,X)≤d.
In characteristic zero take spheres of dimensions p,q>0 with p+q=d,
regular bounds p−1,q−1 and one top class from an extension of the
identity functor. Translation on one exterior tensor functor in the
join gives an Ωᵈ witness. For two circles one can allow regular bounds
one on both sides if Ext¹(M_i,R_i)⊗_{R_i}M_i=0, obtaining Ω³.
In particular any two nontrivial nonnegatively graded self-injective
algebras with degree-zero part k supply such inputs by 25.

Evidence: [Regular dual and shift of the top degree](notes/2026-12-26-160725-exact-functors-on-periodic-complexes-and-translations-of-the-period.md#4-quivers-of-exact-functors) · [Translations and the exterior tensor example](notes/2026-12-26-160725-exact-functors-on-periodic-complexes-and-translations-of-the-period.md#5-when-does-changing-periods-give-an-exceptional-object) · [All invertible linear parts and the action on the top extension](notes/2026-12-26-162315-affine-changes-of-a-period-and-the-action-on-the-last-extension.md) · [An elementary proof with the test on the socle](notes/2026-12-26-175142-two-periodic-complexes-and-the-auslander-reiten-conjecture.md)

Dependencies: 7, 25, 95.

### 97. Relative extensions with a scalar action

Status: proved/agent

Statement: Let P:R-mod→S-mod be exact k-linear and M an R-module.
For any n≥1 a diagram algebra Γ has a module X with graded self-Ext
k plus the cohomology of the fibre of RHom(M,M)→RHom(PM,PM) raised
by n, with square-zero products in the latter summand. Rescaling one
arrow summand fixes X and acts by the chosen scalar on that fibre.
Nonnegative upper bounds a,h,b for [M,M], [M,R], [PM,S⊕PR] give
top [X,Γ]≤max(a+1,h+n,b+n+1). If P preserves projectives, singular
self-maps are those of M plus the corresponding relative singular
groups raised by n. For an a-sphere M with a line, bounded regular
dual and top class from an extension of the identity, take P evaluation
at the line and d=a+n−1 positive even. Over fields with an infinite-order
unit the affine lift gives ARC on high syzygies iff a,n≥2 and
top I(M)≤a−1. For h≤a−1 the d-th syzygy suffices in that case.
Two Kronecker circles supply a=3, n=2 and d=4.

Evidence: [Realization, functor extensions and the two-circle application](notes/2026-12-26-162315-relative-self-extensions-as-the-self-extensions-of-one-module.md) · [Singular comparison and the exact threshold](notes/2026-12-26-164037-what-the-suspension-does-in-the-singularity-category.md)

Dependencies: 96.

### 98. The Gysin sequence and changes of local periods

Status: proved/agent

Statement: In the diagram setting of 96, even without invertibility
or preservation of cycles, let ρ replace f_e by f_e a_e and Z be
right adjoint to j. For bounded Y, N(Y)=RZ jY is Y_i[t] at i with
arrow on power m given by f_e(a_e t+c_e)^m in the derived category.
If c_e a_e=q a_e c_e and [m]_q≠0 for all m≥1, there is a natural
triangle Y→N(Y)→N(ρY)[−d]→Y[1]. Its first boundary on ρY is the
class of (f_e c_e) in Ext^{d+1}(ρY,Y). For translations, equality
of the classes on the regular bimodule is exactly difference by
vertex classes b_j F_e−F_e b_i with b_i∈HHᵈ(A_i). It gives an
equivalence on the thick subcategories generated by stalks. With
no composable arrows and parallel functors combined, the classes
range over the kernel of HH^{d+1}(Γ)→⊕ HH^{d+1}(A_i).

Evidence: [Polynomial object, derivative, vanishing quantum integers and graph calculations](notes/2026-12-26-163119-an-exact-sequence-for-extensions-after-a-change-of-period.md)

Dependencies: 95.

### 99. Periods on a cut of a finite space

Status: proved/agent

Statement: Cut a finite poset P into a lower ideal L and its complement
U, with overlap Z the poset of pairs l≤u across the cut. For d≥2 even
take α∈H^{d+1}(P,k) restricting to zero on L,U. Translate the period
on one pullback to Z by a preimage of α in Hᵈ(Z,k). For this cut the
thick category generated by stalks of local systems on the resulting
double mapping cylinder depends only on α up to equivalence. Over
a field with a unit of infinite order, Euler characteristic zero of
each component of P gives a fully faithful realization in an ordinary
bounded derived category with bounded regular dual, remaining fully
faithful in the singularity category. For any finite simplicial complex
of dimension d+1 with k-cohomology of a (d+1)-sphere, use the cut
at its top simplices and a generating class. In characteristic zero
the constant stalk gives ARC by high syzygies. With an infinite-order
unit one can also apply 97 to the covered space, even if the actual
dimension exceeds d+1.

Evidence: [The cut, coefficients, periodic functors and the top simplices](notes/2026-12-26-164037-periods-on-a-cut-of-a-finite-space.md)

Dependencies: 83, 96, 97, 98.

### 100. One period determines two supported categories

Status: proved/agent

Statement: Let R=Λ/ΛeΛ have a d-periodic left resolution with d≥2,
term Λ(1−e) at the start and other terms in add Λe, and j be inflation.
For E=REnd_Λ(jR)ᵒᵖ, U=HᵈE and α∈Ext^{d+1}_{Rᵉ}(U,R) the first
truncation class, E is the tensor dg algebra on a bimodule resolution
of U[−d] with α added to the differential. The data R,d,U,α determine
the triangulated categories generated by all jX in the bounded derived
and singularity categories, with inflation and localization. This
identifies the translations in 98 with the corresponding quotients
in 30. For U invertible all ordinary derived maps on inflated modules
inject into singular maps. Then top [jX,Λ] is the maximum of top
[jX,Λe] and top [X,R]−d+1, and top I(jX,jY)=top I(X,Y)−d+1 for
bounded U(X) and U⊗_R Y≅Y. Also for invertible U, enhanced Hom
from jR to inflated objects sends them to dg modules over the
opposite singular endomorphism algebra of jR. Its kernel on their
graded maps is square-zero, computed by the kernel of evaluation
on the extra singular summand.

Evidence: [Recognition by a tensor algebra, the two localizations and the regular test](notes/2026-12-26-165302-one-period-determines-the-supported-derived-and-singular-categories.md) · [Composition through the periodic object and the square-zero kernel](notes/2026-12-26-175829-how-much-of-the-singular-category-is-seen-by-the-periodic-regular-module.md)

Dependencies: 30, 98.

### 101. Tensoring corresponding blocks over a poset

Status: proved/agent

Statement: For algebras A,B over a finite poset P, with blocks y,x
zero unless x≤y, put (A⊙B)_{yx}=A_{yx}⊗B_{yx}. For modules M,N
with projective resolutions generated at the same point x in every
term, ordinary derived maps from M⊙N into M′⊙N′ satisfy the tensor
formula. So do maps of finite support if M′,N′ have this property
at a common y. Periodic presentations in 100 of R=kP with U=R and
zero positive regular Ext of jR admit replacements with resolutions
of jR1_x generated at x. For any finite product of these replacements
and any field with an infinite-order unit, Euler characteristic zero
of each component of P gives a fully faithful realization of the thick
category generated by inflated local systems in an ordinary bounded
derived category with bounded regular duals and all maps preserved
in the singularity category.

Evidence: [Products, resolutions at a point and transfer](notes/2026-12-26-170931-tensoring-the-corresponding-blocks-of-algebras-over-a-poset.md)

Dependencies: 83, 100.

### 102. Several periods and finite H-spaces

Status: proved/agent

Statement: In characteristic zero take a finite poset P and arbitrary
classes α_i∈H^{d_i+1}(P,k), d_i≥2 even. One ordinary algebra realizes
the derived maps between all local systems V,W by polynomial forms
with coefficients Hom(V,W) and variables t_i of degrees d_i with
differentials representing α_i, with composition. If each component
has Euler characteristic zero this can be done with unchanged maps
in the singularity category and bounded regular duals. For a connected
P and a nonempty list, high syzygies of the constant line in this
second realization violate ARC iff the α_i freely generate H*(P,k)
as an exterior algebra. Such lists exist for every connected finite
H-space with H¹=0 and some positive cohomology, using its face poset.
For the constant, cohomology equivalences from and to a nonempty
product of odd spheres of dimensions ≥3 suffice for a construction
using only join models, pullback and transfer. Finite H-spaces
as above have such maps.

Evidence: [The dg algebra, exterior test, independence of the cut and examples](notes/2026-12-26-170931-several-changes-of-period-and-the-cohomology-of-an-h-space.md) · [An alternative proof for the constant](notes/2026-12-26-172028-two-maps-to-and-from-a-product-of-odd-spheres.md) · [Hopf's theorem, Hatcher 3C.4](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=294)

Dependencies: 100, 101.

### 103. Negative powers give the remaining singular maps

Status: proved/agent

Statement: For the lifts in 96 set P⁺Y and P⁻Y equal to the diagrams
of nonnegative and strictly negative powers of t with coefficients
in Y. Both use the substitution t↦a_e t+c_e on each arrow, expanded
at infinity. For all bounded X,Y the singular maps on jX,jY are
additively O_Γ(X,P⁺Y) ⊕ I_Γ(X,P⁻Y), with ordinary maps the first
summand. For c_e a_e=q a_e c_e and all [m]_q nonzero, q invertible,
there is also a triangle P⁻Y→P⁻(ρY)[−d]→Y→P⁻Y[1]. In particular, for
one arrow G⊕H, linear part diag(1,q) and c:H→G[d], V↦j(V,GV,(1,0))
is derived fully faithful on a thick category generated by modules
exactly when b↦c_W H(b) identifies O(V,W) with O(HV,GW)[d] on
generators. In 97 with I_R(M,M)=0 the singular self-map degrees are
0 once and 2−a−md, 2−n−md for every m≥0, counting repetitions.

Evidence: [The inverse matrix, two Gysin sequences and composition with one extension](notes/2026-12-26-173657-negative-powers-of-the-period-compute-the-extra-singular-maps.md)

Dependencies: 95, 96, 97, 98, 100.

### 104. Pointed sphere families and all representations of the base

Status: proved/agent

Statement: Let k have a unit of infinite order. Over a nonempty finite
poset J take a contravariant diagram of finite pointed posets with the
k-cohomology of Sᵃ for odd a≥3, preserving basepoints and inducing
isomorphisms on the top lines ℓ. Put B=kJ, n≥2 even, d=a+n−1.
An exact functor Ψ from B-modules to modules over a finite-dimensional
algebra preserves all bounded derived maps and has bounded regular
duals on the image. The singular maps from ΨV to ΨW add to O_B(V,W)
the sums of O_B(V,ℓ⁻¹⊗W)[a−2+md] and O_B(V,ℓ⊗W)[n−2+md] over m≥0.
Each nonzero projective gives ARC failure after a common syzygy.
For a,n>gldim B+2 all nonnegative maps of B-modules are preserved
exactly in the singularity category. In all cases the extra maps form
a square-zero ideal with the stated twists on the target action.
For the base point with a=3 and n=2 the singular endomorphism ring
is the dual numbers.

Evidence: [Exact functor criterion, relative orientation and the example with reflection](notes/2026-12-26-174333-relative-cohomology-of-sphere-families-and-embeddings-of-whole-module-categories.md) · [Products and the two actions](notes/2026-12-26-175829-how-much-of-the-singular-category-is-seen-by-the-periodic-regular-module.md#3-products-for-the-relative-orientation-construction)

Dependencies: 83, 97, 103.

## Cellular embeddings

### 105. The symmetric Euler criterion for a full exceptional collection

Status: proved/agent

Statement: For a proper pretriangulated idempotent complete dg
category with a finite full exceptional collection, symmetry
of the Euler pairing is equivalent to full embeddability into
perfect complexes of a split basic algebra with simple-fixing
anti-involution. One can choose a finite-dimensional split
basic quasi-hereditary cellular host, an admissible enhanced
embedding, and a shift of a module for each member of the
collection.

Evidence: [The embedding criterion](notes/2027-01-01-075951-a-cellular-embedding-criterion-for-categories-with-a-full-exceptional-collection.md)
(Codex /root, no independent audit or owner check).

Dependencies: paired complex and doubled-arrow calculations of
75, cancellation argument of 88.

### 106. Cellular embeddings with polynomial coefficients

Status: proved/agent

Statement: Let D be a finite directed dg algebra over a
field and R a polynomial algebra on one degree-zero or
two degree-two variables. The derived category of D⊗R
with finite total cohomology embeds fully faithfully
with enhancement into the bounded derived category of
a split basic quasi-hereditary cellular algebra. All
classes become zero. Common bounds on cohomology give
common bounds on projective representatives.

Evidence: [Polynomial coefficients and correction of the Euler pairing](notes/2027-01-01-080458-full-embeddings-with-polynomial-coefficients-into-quasi-hereditary-cellular-algebras.md)
(Codex /root, no independent audit or owner check).

Dependencies: 105 and the directed localization and
polynomial resolution arguments linked in the note.
