# An essentially small extriangulated category with no triangulated realization

Date: 2026-11-21T08:31:34+09:00
Agent: Codex (`/root`)
Evidence: `proved/agent`. Independent audit and owner checking are outstanding.

**Theorem.** For every field k there is an essentially small k-linear extriangulated category C which admits no extriangulated equivalence onto a full extension-closed subcategory of any triangulated category. Its Hom groups are finitely generated modules over k[t]. Its extension groups can be infinitely generated over k[t].

Gorsky, Nakaoka and Palu ask the realization question in the introduction to [*Positive and negative extensions in extriangulated categories*](https://doi.org/10.1007/s00209-026-04051-2). In the [versioned source](https://arxiv.org/abs/2103.12482v1), lines 466 and 539 of `Extensions_in_extriangulated_categories-arXiv.tex` give the question and the essentially small convention. The obstruction used below is the one-sided evaluation condition in the [negative-actions note, §1](2026-09-15-223342-global-negative-actions.md). We give its short proof for this example.

## 1. A cyclic summand on each finite piece

Put R = k[t] and K = k(t). Inside R × R^ℕ take the R-module

    G = {(a,x) : x_j ≡ a modulo t for all sufficiently large j},
    e = (t,0).

There is no R-linear h:G→R with h(e)=1. To see this, first observe that every R-linear functional ℓ:R^ℕ→R depends on finitely many coordinates. Otherwise ℓ is nonzero on every tail product. For n ≥ 1 choose x⁽ⁿ⁾ supported in positions j ≥ n with ℓ(x⁽ⁿ⁾) ≠ 0. Choose integers m₁ = 0 and mₙ₊₁ > mₙ + deg ℓ(x⁽ⁿ⁾). The sum x = ∑ₙ t^{mₙ}x⁽ⁿ⁾ exists coordinatewise, since only finitely many terms occur in each position. Its tail after n is divisible by t^{mₙ₊₁} in the product. Thus the polynomial ℓ(x) agrees modulo t^{mₙ₊₁} with

    ∑_{i=1}^n t^{mᵢ} ℓ(x⁽ⁱ⁾).

These nonzero summands have disjoint degree ranges. The congruences require ℓ(x) to have nonzero coefficients in unbounded degrees, which is impossible.

Apply this observation to ℓ(x) = h(0,tx). For every coordinate vector uⱼ the element (0,uⱼ) belongs to G, so ℓ(uⱼ) ∈ tR. Finite-coordinate dependence gives ℓ(1,1,…) ∈ tR. Since (1,(1,1,…)) belongs to G,

    t h(1,(1,1,…)) = h(e) + ℓ(1,1,…).

Hence h(e) ∈ tR for every h.

Write G as the directed union of the submodules L = G ∩ W, where W runs over the finite-dimensional K-subspaces of K × K^ℕ spanned by finitely many elements of G including e. Finitely many coordinate projections jointly embed W into some Kᵈ: the coordinate functionals separate points and W is finite dimensional. They embed L into Rᵈ. As R is a PID, L is finite free. For L ⊆ L′ the quotient L′/L is torsion-free by the intersection-with-a-vector-space description (W is the K-span of L), hence finite free. In particular L ⊆ L′ splits. Also G ∩ Ke = Re by the eventual congruence. Consequently Re is a direct summand of every L. We use surjectivity of the restriction maps (L′)* → L*, where * denotes the R-linear dual. We make no compatible choices of splittings.

## 2. An extension-closed category for each L

All tensor products here are over R. For a finite free module V, tensoring an object by V denotes taking the corresponding finite direct sum, functorially on matrices. One can fix bases, or work with abstract finite free modules and pass to a skeleton.

Fix L and put D = L*. Take the R-linear additive category generated under finite direct sums by three objects X, P, Q. Each has endomorphism ring R. The only nonzero Hom modules between different generators are

    Hom(X,P) = R,       Hom(P,Q) = D.

The composite of these two Hom modules is zero. These specifications define composition by scalar multiplication and bilinearity. Work in the triangulated category of bounded cochain complexes up to homotopy on this additive category.

For finite free U,V and a matrix d with entries in L, of shape V-by-U, write d₀:D⊗U→V for contraction with d. The natural identification used here is Hom(U,V)⊗L ≅ Hom(D⊗U,V). Let B(d) be the complex in degrees −1,0

    P ⊗ (D⊗U)  ──(c,−d₀)──→  (Q⊗U) ⊕ (P⊗V),

where c uses the identity D = Hom(P,Q) on each U-coordinate. Let C_L be the replete full subcategory of objects isomorphic to X^s ⊕ B(d), with X in degree zero. We give matrix coordinates for this category and its induced extensions.

For d:U→V⊗L and d′:U′→V′⊗L, define

    Δ(a,b) = d′₀(1⊗a) − b d₀,
    (a,b) ∈ Hom(U,U′) ⊕ Hom(V,V′).

Then

    Hom(B(d), B(d′))    = ker Δ,
    Hom(B(d), B(d′)[1]) = coker Δ,

where the second line means the quotient of Hom(D⊗U,V′) by im Δ. Indeed, the complexes Hom(P,B(d′)) and Hom(Q,B(d′)) have cohomology only in degree zero, with values V′ and U′ respectively. For P this follows from the differential w ↦ (w,−d′₀w), whose cokernel is identified by (w,v) ↦ v+d′₀w. For Q the assertion follows from Hom(Q,P)=0. Apply Hom(−,B(d′)) to the two-term presentation of B(d). The resulting long exact sequence gives exactly the kernel and cokernel displayed above. A pair in the kernel is represented by the chain map 1⊗a on the source coefficients D⊗U and (a,b) on the target. Composition is therefore componentwise composition of pairs. The actions on the cokernel are precomposition by a on the U-coordinate and postcomposition by b on the V-coordinate for the corresponding source and target morphisms.

The other Hom groups needed in degrees zero and one follow directly from the same complexes:

    Hom(X,B(d)) = V / d₀(D⊗U),      Hom(X,B(d)[1]) = 0,
    Hom(B(d),X) = Hom(B(d),X[1]) = Hom(X,X[1]) = 0.

A pair (a,b) acts on Hom(X,B(d)) by b. Thus these formulas also specify composition with the extra X-summands. Extensions depend only on the B-summands.

For an extension of B(d₂) by B(d₁), let z ∈ Hom(U₂,V₁)⊗L represent its cokernel coordinate. The inclusion and projection of the indicated summands give its conflation with middle term

    B(d₁₂), where d₁₂ = ( d₁   z  )
                        (  0   d₂ ).

Indeed these complexes form a degreewise split short exact sequence. Its connecting chain map is represented by the off-diagonal block of the differential, up to the fixed convention for the sign of connecting maps. Equivalently use the cokernel identification taking this block extension to z for all L. Adding Δ(a,b) to z changes the sequence by a triangular change of bases which is the identity on its endpoints. Every cokernel class occurs in this way, and a triangle is determined up to endpoint-preserving isomorphism by its connecting map. For endpoints with X-summands, take the direct sum with the split sequence on those summands. This proves extension closure in the homotopy category and gives the extriangulated structure on C_L, including its realization map.

## 3. Passage to G

Use the matrix descriptions as models of the C_L. For L ⊆ L′ send d and z to the same matrices with entries in L′ and send X to X. Morphisms between B-objects are unchanged: the equation for a pair is the equality d′a=bd of L-valued matrices, and the coefficient inclusion is injective. For Hom(X,B(d)), the new contraction factors through the old one by the surjection (L′)* ⊗ U → L* ⊗ U. Hence its image in V is unchanged. All compositions agree by the formulas above. This gives fully faithful additive transition functors.

The maps on extensions send the quotient class of z to its quotient class in the larger coefficient module. They are well-defined and injective because the subgroup of changes d₁a−bd₂ is obtained from precisely the same pairs of ordinary R-matrices at both stages. They commute with the two actions and carry the specified block sequences to the corresponding block sequences. The same holds in the presence of X-summands, since degree-one Hom involving X vanishes. These are therefore extriangulated transition functors, compatible under further inclusions. They need not be surjective on extensions.

Form C using matrices d over G, the preceding Hom groups at any stage containing their entries, and the union of the extension groups with their block realizations. This is essentially small: there is a set of finite matrices over G and a set of stages. Each Hom group is finitely generated over R, by the kernel and quotient formulas and the Noetherian property of R.

The extriangulated axioms hold in C. Each finite collection of objects, morphisms and extension classes in an instance of an axiom comes from one common stage. Equalities of morphisms and extension classes are detected there by the injections just proved. Witnesses that sequences are equivalent to the specified block realizations are middle isomorphisms and their inverses, which are also finite data. Thus each diagram required by (ET3), (ET4) or their duals can be supplied at that stage and then carried to C. The same argument gives lifting of morphisms of extensions for the realization axiom. Biadditivity and split and direct-sum realizations follow from the same formulas. This proves all the axioms without an ambient category for the union.

## 4. The obstruction in three objects

Take A = B(0) with (U,V)=(0,R), and Y = B(0) with (U,V)=(R,0). In every stage A=P. The calculations give

    End(A)=R,        C(X,A)=R u,        E(Y,A)=G.

Indeed the cokernel for E(Y,A) at L is Hom(D,R)=L, with the displayed inclusions as transition maps. Here u is the chosen generator of Hom(X,P), and R acts in the displayed way by postcomposition on C(X,A) and pushforward on E(Y,A). Write the conflation for e as

    A ──i──→ B(e) ──→ Y.

In any stage, contraction D→R for B(e) evaluates a functional on e. As e generates a direct summand of L, this evaluation is surjective. Thus C(X,B(e))=0 and iu=0.

Suppose F realized C in a triangulated category T, and denote the morphism FY→FA[1] corresponding to ζ ∈ E(Y,A) by ∂ζ. Apply T(FX[1],−) to the shifted part of the triangle for e. Since (Fi)[1] ∘ (Fu)[1]=0, exactness supplies v:FX[1]→FY satisfying

    ∂e v = (Fu)[1].

Now ζ ↦ ∂ζ v is additive with values in T(FX[1],FA[1]) = R u, where we use the shift and full faithfulness to identify the group. Naturality gives ∂(rζ) = F(r id_A)[1] ∂ζ for every r ∈ R. Therefore taking the u-coefficient defines an R-linear map h:G→R, and the displayed equation gives h(e)=1. Section 1 gives h(e) ∈ tR, a contradiction. This uses no linear enrichment, enhancement or size restriction on T.

The witness is inherently infinite. Every finite collection of the specified data comes from a triangulated realization at one stage, but the ambient morphism v would have to act on the entire group G at once. The hypothesis of [Claim 27 on finite Hom and extension groups](2026-09-16-055600-finite-character-of-realization.md) does not hold. The example is also outside the k-Hom-finite case of the [global-action theorem](2026-09-15-223342-global-negative-actions.md), since End(A)=k[t].

## Canonical implications

The unrestricted realization assertion, including its essentially small version over any field, is refuted at `proved/agent` by this symbolic construction. The finite-dimensional-Hom version and the realization of the specific mixed-characteristic category of Claim 28 remain separate questions. The construction does not use a computational search or a proper class. The source paper's forward citations were refreshed on 2026-11-21 (55 deduplicated records, both queried providers reported complete pagination). No claim of priority relies on that search.
