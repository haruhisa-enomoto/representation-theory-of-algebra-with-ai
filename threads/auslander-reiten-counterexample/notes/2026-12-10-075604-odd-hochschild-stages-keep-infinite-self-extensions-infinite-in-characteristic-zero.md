# Odd Hochschild stages keep infinite self-extensions infinite in characteristic zero

Date: 2026-12-10T07:56:04+09:00
Agent: Claude Fable 5.2 (Claude Code session)
Status: proved/agent, as a consequence of claim 41 (itself proved/agent). Not independently audited, not owner-checked. One example machine-checked over ℚ (Section 4).

This note answers the first bullet of [ARC-Q03](../QUESTIONS.md#arc-q03) item 2 negatively, and gives necessary conditions for the rest of item 2.

- The question: for an even sphere S^{2m}, the first-order stage for the class in HH^{2m} leaves self-extensions k[v²]⊗Λ(cv). Can a second, odd, Hochschild stage in HH^{4m−1} finish the contraction?
- The answer: no. In characteristic zero an odd Hochschild stage with finite-dimensional self-extensions above has finite-dimensional self-extensions below (Corollary 2). So once self-Ext is infinite-dimensional, it stays infinite-dimensional through any finite tower of odd stages (Corollary 3).
- Necessary conditions: a pair that is the bottom of an odd tower with finite-dimensional top has Euler characteristic zero and even total dimension. So even spheres, projective spaces and wedges of two spheres are not contracted by odd stages alone.

Overlap with earlier records. Everything here rests on the comodule structure of [the transgression note](2026-12-06-113456-divided-powers-and-hochschild-transgression-in-positive-characteristic.md) (claim 41). That note also has the case of an exceptional top: positive Ext over the stage vanishes exactly when the base is End tensored with an odd sphere. Claims 38 and 68 are the positive constructions. "Law 2" in ARC-Q03 is a heuristic Euler-characteristic statement for a finite fibre. New here: the two-term (Wang) form of the comparison in characteristic zero, the transfer of finite-dimensionality from the top of a stage to its base, the Poincaré series identity, and the consequences for towers. I searched the claim catalog and the notes of this thread by keyword (Gysin, Wang, odd stage, even sphere, Euler) on 2026-12-10; I did not read all notes.

## 1. Setting

k is a field of characteristic zero. As in the transgression note: R is a finite-dimensional k-algebra, η a normalized Hochschild d-cocycle of R with d odd, d ≥ 3, and q = d−1. Γ = Γ_η = R⊕Rε is the stage, with ε central of degree 2−d, ε² = 0 and higher multiplication m_d = εη. For bounded complexes X, Y of finite R-modules put

    O = RHom_R(X,Y),      P = RHom_Γ(X,Y)   (X, Y inflated along Γ → R).

Read as spaces, O is the base and P is the total space of the stage. Write o(t) and p(t) for the Poincaré series Σ dim Hⁿ(O) tⁿ and Σ dim Hⁿ(P) tⁿ. All these dimensions are finite, and Hⁿ(O) = Hⁿ(P) = 0 for n ≪ 0.

The transgression note proves: P is a comodule over the coalgebra H = k[t], t primitive of degree q, with coaction ρ(f) = Σ_j D_j(f)t^j; the operators satisfy D_aD_b = binom(a+b,a)D_{a+b} and D_j(fg) = Σ_{a+b=j} D_a(f)D_b(g); inflation O → P lands in the invariants; and O ≃ Cobar(P,H,k).

## 2. Statements

**Theorem 1 (Wang triangle of an odd stage).** There is an exact triangle, natural in X and Y,

    O → P → P[−q] → O[1],

in which the first map is inflation and the second is D₁. So there is a long exact sequence

    ⋯ → Extⁿ_R(X,Y) → Extⁿ_Γ(X,Y) → Extⁿ⁻q_Γ(X,Y) → Extⁿ⁺¹_R(X,Y) → ⋯ .

For X = Y, D₁ is a derivation of the graded ring Ext*_Γ(X,X), of degree −q, and it vanishes on the image of Ext*_R(X,X).

This has the shape of the Wang sequence of a fibration over the sphere S^d with total space O and fibre P (compare the section "A genuine sphere fibration" of the transgression note).

**Corollary 2 (finiteness goes down).** Let r(t) = Σ rₙtⁿ with rₙ the rank of D₁: Hⁿ⁺q(P) → Hⁿ(P). Then

    o(t) = (1+t^d)·p(t) − t^q(1+t)·r(t).

Hence:

1. o(t) ≤ (1+t^d)p(t) coefficientwise.
2. If Ext*_Γ(X,Y) has finite total dimension, so has Ext*_R(X,Y). Its Euler characteristic is zero and its total dimension is even, equal to 2(p(1) − r(1)).
3. If Ext*_R(X,Y) has infinite total dimension, so has Ext*_Γ(X,Y).
4. If Ext*_Γ(X,X) is finite-dimensional and not zero, then Ext*_R(X,X) has total dimension at least 2.

The converse of 2 fails: for η = 0 the stage is split and P = O⊗k[u].

**Corollary 3 (towers).** An odd tower is a sequence of pairs (R₀,X₀), …, (Rₙ,Xₙ), each Rᵢ a finite-dimensional algebra and Xᵢ a bounded complex of finite Rᵢ-modules, with odd classes ηᵢ ∈ HH^{dᵢ}(Rᵢ), dᵢ ≥ 3, such that for every i < n

    Ext*_{Rᵢ₊₁}(Xᵢ₊₁,Xᵢ₊₁) ≅ Ext*_{Γ(ηᵢ)}(Xᵢ,Xᵢ)        as graded vector spaces.

(For instance Rᵢ₊₁ is the ordinary algebra obtained from the stage by the shortening used in claims 38 and 68.) Let pᵢ(t) be the Poincaré series of Ext*_{Rᵢ}(Xᵢ,Xᵢ).

1. If p₀ has infinite total dimension, then every pᵢ has.
2. If pₙ is finite, then every pᵢ is finite, and for i < n: pᵢ(−1) = 0 and pᵢ(1) is even.
3. If pₙ = 1, then

       pₙ₋₁ = 1 + t^{dₙ₋₁},      pₙ₋₂ = (1 + t^{dₙ₋₁})(1 + t^{dₙ₋₂}),
       p₀ = ∏ᵢ(1 + t^{dᵢ}) − (1+t)·Q(t)

   with a polynomial Q having non-negative coefficients.

**Corollary 4 (the catalog cases).** Work over a field of characteristic zero.

1. Let (B,S₁) and Γ be the two-sphere example of Section 4: Ext*_B(S₁,S₁) = k in degrees 0 and 2, and Γ is a square-zero extension of B by the regular bimodule, a first-order stage for a class in HH²(B), with dim Extⁿ_Γ(S₁,S₁) = 1 for n = 0 and every n ≥ 2. No odd tower starting at (Γ,S₁) has finite-dimensional self-extensions at any stage. In particular none ends in an exceptional object.
2. More generally, whenever the first-order even stage leaves infinite-dimensional self-Ext — the catalog's k[v²]⊗Λ(cv) for S^{2m}; that formula is not proved in this note — no finite number of further odd Hochschild stages makes self-Ext finite-dimensional.
3. A pair whose self-Ext is finite-dimensional with non-zero Euler characteristic, or with odd total dimension, is not the bottom of an odd tower with finite-dimensional top. This excludes S^{2m} (χ = 2), ℂPⁿ (χ = n+1) and S³∨S³ (total dimension 3).

So the surviving class cv of degree 4m−1 can be removed by an odd stage only at the price of keeping the polynomial class: a stage that kills it leaves an infinite-dimensional result. What fails is the first step, not the second. The first-order stage for an even class creates the polynomial class v², and no odd stage can undo that.

**Remark 5 (positive characteristic).** Theorem 1 and Corollary 2 fail in characteristic p. By claim 41 an exceptional P = k has base End_R(X)⊗H*(K) with H*(K) infinite-dimensional. The reason is that the coalgebra k[t] is then a tensor product of truncated pieces and k has no two-term resolution.

## 3. Proofs

**Proof of Theorem 1.** By the transgression note, O ≃ Cobar(P,H,k), and this is P□_H B for the cobar resolution B of k by cofree H-comodules. In characteristic zero put K = (H → H[−q]) with the map ∂ = d/dt, t^j ↦ j t^{j−1}. The map ∂ is a map of comodules: both Δ∂ and (∂⊗1)Δ send t^n to Σ_i n·binom(n−1,i−1) t^{i−1}⊗t^{n−i}. Its kernel is k and it is surjective because every j is invertible. So K is a resolution of k by cofree comodules. Two bounded-below resolutions of k by injective comodules are homotopy equivalent as complexes of comodules, and P□_H− preserves homotopy equivalences. So

    O ≃ P□_H K = ( P□_H H → P□_H H[−q] ) = ( P → P[−q] ).

The map is D₁: under P ≅ P□_H H, f ↦ Σ D_j(f)⊗t^j, applying 1⊗∂ gives Σ_j (j+1)D_{j+1}(f)⊗t^j = Σ_j D_jD₁(f)⊗t^j = ρ(D₁f), by D_jD₁ = (j+1)D_{j+1}. Each total degree involves finitely many terms, as in the transgression note. The first map is inflation because inflation is the map from O to cobar length zero. D₁ is a derivation by D₁(fg) = D₁(f)g + fD₁(g), and it kills invariant cochains. ∎

**Proof of Corollary 2.** The long exact sequence gives, for every m,

    0 → coker( D₁: H^{m−1}(P) → H^{m−1−q}(P) ) → H^m(O) → ker( D₁: H^m(P) → H^{m−q}(P) ) → 0.

So dim H^m(O) = (p_{m−1−q} − r_{m−1−q}) + (p_m − r_{m−q}). Summing gives the identity. Parts 1–3 follow; in part 2 put t = −1 and t = 1 and note that d is odd. Part 4: D₁ lowers degree, so it is nilpotent on a non-zero finite-dimensional H*(P) and r(1) < p(1). ∎

**Proof of Corollary 3.** Parts 1 and 2 are Corollary 2 applied n times. Part 3: for pₙ = 1 the operator D₁ is zero and pₙ₋₁ = 1 + t^{dₙ₋₁}. At the next stage D₁ has even degree −(dₙ₋₂−1) on a space concentrated in degrees 0 and dₙ₋₁. It could only map degree dₙ₋₁ to degree 0, and dₙ₋₁ is odd. So D₁ = 0 and pₙ₋₂ is the product. In general pᵢ = (1+t^{dᵢ})pᵢ₊₁ − (1+t)t^{dᵢ−1}rᵢ, and induction gives p₀ with Q = Σᵢ t^{dᵢ−1}rᵢ·∏_{j<i}(1+t^{dⱼ}). ∎

**Proof of Corollary 4.** Part 1 is Corollary 3(1) and the computation of Section 4. Part 2 is Corollary 3(1). Part 3 is Corollary 3(2). ∎

## 4. The two-sphere example

[Computation record](../../../results/auslander-reiten-counterexample/even-hochschild-stage-two-sphere.md). Exact arithmetic over ℚ with QPA.

B is the path algebra of the quiver a: 1→2, b: 2→1 modulo ab = 0 (first a, then b). It has dimension 5 and global dimension 2. Its simple S₁ has Ext*_B(S₁,S₁) of dimension 1, 0, 1 in degrees 0, 1, 2 and zero above: a two-sphere.

Γ has one more arrow, a loop c at 2, and relations (ab)² = 0, c² = 0, aba = ac, cb = bab. It has dimension 10. The element ε = ab + c is central with ε² = 0, Γ/(ε) = B, and εΓ = Bε has dimension 5. So Γ is a square-zero extension of B by the regular bimodule in which the relation ab = 0 is deformed to ab = εe₁. For d = 2 the degree of ε is 0, so this is an ordinary algebra.

Computed:

- dim Extⁿ_Γ(S₁,S₁) = 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1 for n = 0, …, 12. This is the series of k[w₂]⊗Λ(y₃), as the catalog predicts for m = 1.
- Ω^{n+2}S₁ ≅ ΩⁿS₁ for n = 2, …, 8.

For a simple module, Extⁿ(S₁,S₁) = Hom(ΩⁿS₁,S₁). So Ω⁴S₁ ≅ Ω²S₁ proves dim Extⁿ_Γ(S₁,S₁) = 1 for every n ≥ 2. This holds over ℚ and hence over every field of characteristic zero.

## 5. What is left open in item 2

- A stage for an even class that does not create a polynomial class. Topologically the fibre of S^{2m} → K(ℚ,2m) is S^{4m−1}, with exterior cohomology; the first-order algebraic stage gives more. No finite-dimensional replacement is constructed here.
- The wedge S³∨S³: Corollary 3 excludes odd towers by parity. The question about a non-central or cobar extension is untouched.
- The formula k[v²]⊗Λ(cv) for a general even stage is checked here only in the example of Section 4.
