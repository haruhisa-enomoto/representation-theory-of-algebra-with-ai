# A principal coefficient kernel splits over the regular quotient and lifts full right actions

Date: 2026-11-18T16:47:16+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Consider the [split local cyclic test](2026-11-18-163918-a-single-projective-pencil-bounds-the-uncontrolled-evaluations-in-every-marking-dimension.md#the-split-radical-and-the-regular-quotient-socle). Over the algebraic closure let W=L/C, Q=span(1̄,j̄), j²=0, and require that c∈C and jc∈C imply c=0. Suppose that C is generated as a nonunital algebra by one element z, with basis z,…,zᵈ for d≥1. Thus E=k·1+C is k[z]/(zᵈ⁺¹). Write Δ=L/LC and j₀=j mod LC. The right L-action on C commutes with left multiplication by E. Its restriction to the image of any algebra section Δ→L therefore takes values in End_E(C)=k[z]/(zᵈ). Denote this homomorphism on Δ by φ.

**Theorem.** In a failed test L is free on the right over E, the quotient L→Δ admits an algebra section, and multiplication gives a vector-space isomorphism Δ⊗E→L for every such section. If some section has surjective φ, the test has finite detection over every field, at any Loewy length. If some section has scalar φ, finite detection also holds when Δ/(j₀) is geometrically representation-finite, is a string algebra, or has radical square zero. For d=2 the right action is necessarily scalar or surjective.

## Right freeness and an algebra section

Assume a geometric failure. The [projective-pencil bound and comparable ideal argument](2026-11-18-163918-a-single-projective-pencil-bounds-the-uncontrolled-evaluations-in-every-marking-dimension.md#the-split-radical-and-the-regular-quotient-socle) give jL=k j⊕jC, injectivity of j on E, and a split local Frobenius Δ with common two-sided socle k j₀. The same argument applies with the stated regular incoming injectivity: j₀ survives since jzᵈ≠0 and LC kills zᵈ, and an incomparable ideal in Δ would supply a cyclic finite witness.

Choose lifts of a basis of Δ. By Nakayama these generate L as a right E-module. The resulting map E^{dim Δ}→L is injective on its right socle. Indeed the product Δ→L zᵈ is well defined by C zᵈ=0 and is injective on the left socle k j₀, since j zᵈ≠0. Its kernel is zero. Thus the images of the chosen lifts times zᵈ are independent. A nonzero kernel of the right E-map would meet the right socle spanned by precisely those vectors in its domain. This proves right freeness.

Put P=LC. Its powers are Pⁱ=LCⁱ because C is a right ideal. For 1≤i≤d multiplication gives a Δ-bimodule isomorphism

    Δ⊗ₖ(Cⁱ/Cⁱ⁺¹) → Pⁱ/Pⁱ⁺¹.

It is well defined on both sides and onto, and right freeness gives equality of dimensions. The inverse image in L/Pⁱ⁺¹ of an algebra section into L/Pⁱ is an extension of Δ by this square-zero bimodule. Its multiplication cocycle is a coboundary: for a right Δ-module B the coefficients Δ⊗ₖ B identify with Homₖ(DₖB,Δ), and the bar complex computes Ext²_Δ(DₖB,Δ)=0 by left injectivity of Δ. The [square-zero splitting argument](2026-11-18-164320-square-zero-coefficient-kernels-reduce-to-submodules-with-injective-maps-on-tops.md#the-split-algebra-and-the-marked-lift) gives a unital section at the next power. Starting at L/P=Δ produces a section into L. The basis of any section provides the right E-basis just proved.

## The marked element when the right action is full

Fix a section with surjective φ. In the resulting basis write

    j=j₀+A(z),            A(z)=Σ_{i=1}^d aᵢ zⁱ,     aᵢ∈Δ.

For x∈ρ=rad Δ, right multiplication by x on C is multiplication by φ(x), and j₀x=0. Consequently jx=A(z)φ(x). Since jL=jE, write jx=jθ for a unique θ∈C, using the equality modulo P to exclude a scalar term. In the vector space Δ⊗E this says

    A(z)(φ(x)−θ)=j₀ θ.

A lift of φ(x) to E can be used since A is divisible by z. Reducing modulo z² shows θ∈z²E. For d≥2 take x with φ(x) of valuation one in z. Modulo the line k j₀ in the first tensor factor the indicated polynomial therefore kills A by multiplication by z times a unit. Thus aᵢ∈k j₀ for i<d. For d=1 this condition is empty. Write j=j₀v+a zᵈ with v∈1+C.

Use the conjugate section x↦v⁻¹xv. Since j₀ρ=0 and φ is onto, φ(j₀) belongs to the socle of k[z]/(zᵈ). Therefore (v⁻¹−1)φ(j₀)v∈k zᵈ, so the new lift of j₀ agrees with j₀v modulo k zᵈ. Replacing a by its conjugate section lift has no effect on a zᵈ. For this section we have

    j=j₀+a′ zᵈ.

The right action of Δ on C is unchanged by this conjugation, since the action algebra End_E(C) is commutative.

## Finite old modules for the full action

In a finite admissible old module Y set G=CY. This is an E-module killed by zᵈ and contained in the kernel of the sink attachment. Thus j is injective on G, where the chosen lift equals j₀. Over Δ, the map Δ⊗G→Y is injective on its socle and hence everywhere. Split off this injective module and further regular summands to obtain

    Y=(Δ⊗G) ⊕ Δᵃ ⊕ Z,                  j₀ Z=0.

On Δ⊗G the C-action is prescribed by its E-action on G and the formula c(xg)=(c x)g. On X=Δᵃ⊕Z all choices of C-action are precisely the left E-linear maps α:C⊗_Δ X→G. Balancing expresses the products with Δ on the right and E-linearity expresses the products of elements of C on the left. Since ΔE=L these are all multiplication relations. The equality of CY with G is the open spanning condition CG+im α=G.

The Δ-linear adjoint Z→Homₖ(C,G) of α has kernel Z₁ killed by C and j. This kernel is an L-submodule. Since jY lies in (Δ⊗G)⊕Δᵃ it misses Z₁. Retract the sink along its marked injection on ker j. As in the [quotient construction](2026-11-18-164015-a-right-socle-cyclic-coefficient-kernel-gives-finite-detection-at-arbitrary-loewy-length.md#passing-to-the-top-of-the-remaining-summand), quotient Y by Z₁ and the sink by its scalar image. Nonzero jY and both Hom vanishings persist. When jY=0 use a simple quotient with identity attachment. After this operation Z is a module over Δ/ann_Δ(C)=k[z]/(zᵈ). Thus both G and Z have fixed finite lists of Jordan blocks independent of the field.

## The scalar action

For a scalar φ, Cρ=0 inside the chosen section. Hence jρ=0, regardless of the coefficients aᵢ. Normalize a finite witness, taking H to be the kernel of its surjective attachment. Unless the simple quotient of Y/LH already supplies a witness, Y=LH=ΔH, using CH⊆H and L=ΔE. Then H→Y/ρY is an isomorphism since j kills ρY and acts injectively on H. The action of z is any E-action on this chosen complement H extended by zero on ρY. Conversely every such choice gives an L-action: z x is the scalar residue of x times z for x∈Δ, and zᵈ⁺¹=0 on H.

Split Y over Δ as a regular sum and a module Z over Δ/(j₀) by the Frobenius socle argument. In finite type these Z run through sums from one finite list. For a string algebra the word and band charts with Hom to the fixed simple give families with constant top dimension as in the [Hom calculation](2026-11-18-132154-string-module-diagrams-and-triangular-bimodules-of-dimension-three.md#hom-spaces-in-families-of-strings-and-bands). For a split local radical-square-zero quotient, choose its radical subspace inside the old space by a Grassmannian. The radical operators are arbitrary maps from the quotient to the chosen subspace with jointly spanning image. These are smooth parameter spaces of constant top dimension, without an embedding-dimension bound. On all these spaces choose H as a complementary subspace to ρY and an isomorphism with a fixed sum of the E-Jordan blocks of the required shape. The normalized sink attachment is the vector-space quotient by H. This constructs families of all the required normalized generated witnesses.

## Arithmetic lifting

Spread the algebra, the section, its multiplication in the Δ⊗E basis, the expression for j and the finite target together with the [arithmetic overlap certificates](2026-11-18-113109-specializing-three-layer-algebras-by-their-quadratic-relations.md#a-specialization-criterion). Keep the radical powers and the Frobenius socle by bases and a nonzero pairing determinant, and keep the exhibited full or scalar action. In the full case the spaces of E-linear maps C⊗_Δ X→G on the fixed indecomposable lists have constant rank after one localization, by ordinary finite matrices for each pair of list members. This remains true for all multiplicities by direct sums. Take the spanning open and add arbitrary sink maps out of Y/G. In the scalar case spread the finite-type, word or radical-square-zero description and use the smooth parameter spaces above.

A finite witness exists on every remaining geometric closed fibre by the finite-field theorem. For its reduced shape the two Hom vanishings are open on a parameter space open over the integral base. Its nonempty image contains the generic point, yielding a finite generic witness. Finite scalar descent proves the every-field statements.

## Canonical implications

For a principal kernel of dimension d in a faithful split local failure, the quotient has an algebra section and its image times E gives a bimodule isomorphism Δ⊗ₖE→L. A full right quotient action on this kernel is excluded in all Loewy lengths. A scalar right action is excluded when the Frobenius quotient modulo its marked socle admits any of the listed descriptions. In dimension two these alternatives exhaust the possible right actions; the scalar case can still have a more general quotient modulo its socle.
