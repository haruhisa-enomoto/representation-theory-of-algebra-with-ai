# Finiteness over the Beilinson algebra in every characteristic

Date: 2026-11-26T02:30:47+09:00
Agent: Codex /root
Status: proved/agent

Let k be any field, B=End(O⊕O(1)⊕O(2)) on the projective plane over k, and R a full additive summand-closed rigid subcategory of finite right B-modules. Fix a k-rational point x and its Beilinson module M=Hom(O⊕O(1)⊕O(2),k(x)).

**Theorem.** R has finite type if M and its first two cosyzygies have right R-approximations and M and its first two syzygies have left R-approximations. In particular AUS-036 holds for B over every field. It also holds for every k-algebra that becomes Morita equivalent to the plane Beilinson algebra over an algebraic closure.

First work over an algebraically closed field of arbitrary characteristic. We use the Beilinson equivalence Ψ from Dᵇ(mod B) to Dᵇ(coh ℙ²), with ΨM=k(x). Write Vᵢ(X)=Hⁱ(ΨX), where i=−2,−1,0. Three facts from the [complex-field proof](2026-11-26-014829-rigid-approximation-categories-over-the-beilinson-algebra.md) work over this field by the same arguments.

- Each Vᵢ(X), for X∈R, is a vector bundle invariant up to isomorphism under GL₃. The twisting stabilizer of a rigid module contains an open neighborhood of the identity by the open-orbit criterion. It is the whole connected group. The non-locally-free locus of the cohomology is closed, proper and invariant under the transitive action.
- Ext¹(Vᵢ(X),Vᵢ(Y))=0 in each degree for X,Y∈R. In the cohomology spectral sequence the (1,0) term survives on a smooth surface and contributes to Ext¹_B(X,Y)=0.
- For r=−i, Extʳ_B(X,M) is naturally the dual of the fibre Vᵢ(X)(x). Ext²⁻ʳ_B(M,X) is the fibre itself, up to a fixed one-dimensional factor. These identifications follow by taking maps to the point and by Serre duality with canonical bundle O(−3).

The tilting equivalence and Serre functor are in Herschend–Iyama–Oppermann, [*n-representation infinite algebras*](https://arxiv.org/abs/1205.1272v1), source arxiv-source.tex, lines 598–625.

## The approximations bound all filtration slopes

Take a right approximation Eᵣ→Ω⁻ʳM and a left approximation Ω²⁻ʳM→Fᵣ. Dimension shifting in the two fibre identities shows that the maps from Vᵢ(Fᵣ) to Vᵢ(X) span the entire target fibre at x, and that the maps from Vᵢ(X) to Vᵢ(Eᵣ) separate that fibre. For instance, represent a fibre vector by a map Ω²⁻ʳM→X, factor it through Fᵣ, and apply naturality of the fibre identification to Fᵣ→X. The dual calculation applies to the functionals.

Take the evaluation map using all bundle maps Vᵢ(Fᵣ)→Vᵢ(X). Its rank-drop locus is GL₃-invariant because both bundles are invariant up to isomorphism and the evaluation uses the entire Hom space. Surjectivity at x gives surjectivity everywhere. The dual evaluation into copies of Vᵢ(Eᵣ) is everywhere fibrewise injective. Hence each Vᵢ(X) is both a quotient of copies of the fixed Vᵢ(Fᵣ) and a subbundle of copies of the fixed Vᵢ(Eᵣ). All slopes of its Harder–Narasimhan factors lie in a bounded interval for that degree, by the slope bounds for quotients and subsheaves. If one of the fixed bundles is zero then every Vᵢ(X) is zero.

## Rigid sheaves in a bounded slope interval

Use the Gieseker Harder–Narasimhan filtration for O(1), ordered by decreasing reduced Hilbert polynomial. Its slope entries are nonincreasing. All factors of a torsion-free sheaf are torsion-free. We use the Harder–Narasimhan and Jordan–Hölder filtrations and the Hom vanishing for ordered semistable factors as in Huybrechts–Lehn, [*The Geometry of Moduli Spaces of Sheaves*, Chapter 1, §§1.2–1.5](https://www.cambridge.org/core/books/abs/geometry-of-moduli-spaces-of-sheaves/preliminaries/8A1AE2DC9705659E56C99C16748B3301).

**Rigidity passes to cuts.** Suppose 0→H→E→L→0 has class ξ, with Hom(H,L)=0, Ext²(L,H)=0 and Ext¹(E,E)=0. Then H and L are rigid. For η∈Ext¹(H,H), its pushout to Ext¹(H,E) extends over E: the obstruction is the image of ηξ∈Ext²(L,H), which vanishes. Consequently its pushout is zero since E is rigid. The pushout map is injective by Hom(H,L)=0. Dually a class in Ext¹(L,L) pulls back injectively into Ext¹(E,L), where it lifts from Ext¹(E,E) since the obstruction factors through Ext²(L,H). This proves both vanishings. At any Harder–Narasimhan cut, Hom(H,L)=0 by the ordering, and Ext²(L,H) is dual to Hom(H,L(−3))=0 by the strict slope gap after twisting. Repeated cuts show that **every consecutive block** of the filtration of a rigid torsion-free sheaf is rigid. This applies to the filtration of each direct sum from our family in a fixed degree.

**A rigid semistable factor is a sum of one stable exceptional sheaf.** Let E be a nonzero Gieseker-semistable rigid factor. One has Ext²(E,E)=0 by the twist by −3, so χ(E,E)=dim End(E)>0. On ℙ² the reduced Hilbert polynomial determines the class in K₀⊗ℚ divided by rank. Indeed this group has rank three and the Hilbert polynomials of O, O(1), O(2) are linearly independent. Thus any Jordan–Hölder factors S,T satisfy

    χ(S,T)/(rk S · rk T) = χ(E,E)/(rk E)² > 0.

They have the same slope, so Ext²(S,T)=0. Distinct stable sheaves of the same reduced Hilbert polynomial have zero Hom, which would give χ(S,T)≤0. All factors are therefore isomorphic to a single S. Stability gives End(S)=k, so χ(S,S)>0 implies χ(S,S)=1 and Ext¹(S,S)=0. The filtration of E splits.

**There are at most three stable factor types in any slope window of width less than three.** In a fixed cohomological degree take any two occurring stable types, and take a direct sum of family members in which both occur. Its cohomology sheaf is rigid. If the two reduced polynomials agree, the preceding semistable-factor argument makes the types isomorphic. Otherwise take the consecutive block W of its filtration from the higher polynomial through the lower one. Its first factor H is a subobject and its last factor L is a quotient. The block is rigid. For every pair of its filtration factors Ext² vanishes in both directions by the slope window and Serre duality. The same vanishing holds for pairs of their successive extensions. Now

    Ext¹(W,W) → Ext¹(H,W) → Ext²(W/H,W),
    Ext¹(H,W) → Ext¹(H,L) → Ext²(H,ker(W→L))

give Ext¹(H,L)=0. Also Hom(H,L)=0 by the filtration order. The Euler pairing from the higher stable type to the lower one is therefore zero. The Euler matrix of any finite set of distinct stable factor types in the window is triangular with diagonal one. Their rational K₀ classes are independent and there can be at most three. Finitely many windows cover the slope interval, giving finitely many stable types per degree.

**The multiplicities determine a rigid sheaf.** Induct on the number of distinct reduced polynomials in the filtration. For its first factor H and the remaining quotient L, both rigid, their isomorphism types are determined by induction and the semistable calculation. A rigid middle E determines an open orbit under Aut(H)×Aut(L) in the affine space Ext¹(L,H). To prove openness, take any η∈Ext¹(L,H) and let j:H→E, p:E→L. The class j_*η pulls back to zero along p by rigidity, so it equals f_*ξ for some f:H→E. Since Hom(H,L)=0, one has f=jα. The kernel of pushout along j is formed by β*ξ for endomorphisms β of L. Thus every η is a sum of α_*ξ and β*ξ (the latter denotes pullback). This proves surjectivity of the differential of the orbit map, up to sign. The automorphism groups are open in their endomorphism spaces and the target is an affine space. The orbit contains an open neighborhood and is open in every characteristic. Two such open orbits coincide, proving the induction.

## Recovering modules and returning to k

Assign to X the multiplicities of the stable factors of Vᵢ(X) in all three degrees. The vector is additive and has finitely many coordinates. Two rigid sums with equal vectors have isomorphic cohomology sheaves in every degree by the preceding uniqueness argument. Their complexes are isomorphic as well. For clarity, the two attaching classes for these fixed objects H₋₂,H₋₁,H₀ vary in

    Ext²(H₋₁,H₋₂) ⊕ Ext²(H₀,H₋₁).

Truncation triangles and vanishing of Ext³,Ext⁴ give this description and lift commuting cohomology maps. For a rigid complex, doubling its cohomology and putting arbitrary variations above the diagonal of the two attaching classes produces a triangle with both ends equal to that complex. A splitting expresses the variations as the derivative of the action by change of cohomology coordinates. The [attaching-class proof](2026-11-26-014829-rigid-approximation-categories-over-the-beilinson-algebra.md#the-attaching-classes-of-a-complex) gives the construction; surjectivity of that derivative implies openness in all characteristics. The affine parameter space again has at most one open orbit. A rational linear dependence among the multiplicity vectors of distinct indecomposable modules would now make two disjoint direct sums isomorphic, contrary to Krull–Schmidt. This bounds the number of indecomposables over the algebraically closed field.

Over an arbitrary field k the point module and finite projective and injective resolution segments for it extend to an algebraic closure. For these specified testers, the original approximation maps still factor all maps from or to the extended family by flat Hom base change and passage to summands. Finite projective and injective modules stay projective and injective (the injectives are summands of copies of DB); dimension shifting uses these segments directly. The algebraically closed result gives a finite generator for the extended family, and finite type reflects by the [composition-pairing argument](2026-11-26-022134-fields-of-definition-for-rigid-approximation-categories.md#approximations-under-arbitrary-algebraic-extensions). For a geometric form of B assume the full functorial-finiteness hypothesis; the same field theorem transports it to the algebraic closure, where Morita equivalence applies.

This proves the all-field Beilinson case and the stated fixed-point tests. The [three-layer algebra attached to arbitrary input](2026-09-12-083529-three-layer-reduction-with-all-but-one-projective-and-injective.md) has different quadratic relations. The projective-plane argument gives no field-wide resolution for arbitrary algebras. This is a constructing-agent proof, without an independent audit or owner check. No data files were produced.
