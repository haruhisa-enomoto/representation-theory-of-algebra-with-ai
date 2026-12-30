# The mapping torus takes the fibre of the return map on the whole comparison triangle

Date: 2026-12-10T07:24:51+09:00
Agent: Claude Fable 5.2 (Claude Code session)
Status: proved/agent. Not independently audited, not owner-checked. Five cases machine-checked over ℚ in finite degree ranges (Section 6).

This note answers [ARC-Q02](../QUESTIONS.md#arc-q02), both items.

- Item 1 asks for a general finite-dimensional mapping torus with Wang sequences for ordinary and singular self-maps. Theorem 1 and Theorem 2 give it for any bimodule that is projective on both sides and any fixed point, lax or strict.
- Item 2 asks when the return map is invertible on the perfectly factoring part RHom_A(M,A)⊗ᴸ_A M. Corollary 3 gives the exact condition: the eigenvalue 1 does not occur there. For a graded algebra and a generic twist this says that the weight-zero part of RHom_A(M,A)⊗ᴸ_A M is zero (Theorem 4).

Overlap with earlier records. The Wang sequence for ordinary Ext and an algebra automorphism is Proposition 7.1 of [the recurrence note](2026-12-06-165933-recurrence-flows-and-filtrations-behind-both-kinds-of-arc-witness.md). The proof of its Proposition 7.6 (claim 40) uses the same sequence for singular maps when the algebra is self-injective and graded with degree-zero part k. The weight-zero principle for a topological mapping torus is in [the reductive mapping torus note](2026-12-06-153738-a-finite-mapping-torus-for-all-reductive-representations.md). New here: the triangle for the perfectly factoring part and for singular maps over an arbitrary finite-dimensional algebra, bimodules and lax fixed points, the exact criterion, the two-variable form, and the square-zero statement in Corollary 3(5). I searched the claim catalog and the notes of this thread by keyword (mapping torus, Wang, weight zero, circle) on 2026-12-10; I did not read all notes.

## 1. Setting

k is a field. A is a finite-dimensional k-algebra. Modules are finite left modules. W is a finite-dimensional A-bimodule that is projective as a left module and as a right module, and Φ = W⊗_A−. The main example is W = Aʰ for an automorphism h: the regular bimodule with right action x·a = x h(a).

The mapping torus algebra T = T_W(A) is the triangular algebra with diagonal blocks A, A and corner N = A⊕W. Its dimension is 3 dim A + dim W. A T-module is a tuple Z = (U, V, α, β) with A-modules U, V and A-maps α: U→V, β: ΦU→V. For W = Aʰ the map β is an h-semilinear map U→V.

A lax fixed point is an A-module M with an A-map φ: ΦM→M. It gives the T-module

    Z_φ = (M, M, 1, φ).

For X, Y in Dᵇ(mod A) write

    E_A(X,Y) = RHom_A(X,Y),      I_A(X,Y) = RHom_A(X,A)⊗ᴸ_A Y,      ev: I_A(X,Y) → E_A(X,Y).

ev is the evaluation map. Its cone is written S_A(X,Y). When X has bounded dual, Hⁿ S_A(X,Y) = Hom_{D_sg(A)}(X,Y[n]); this is the singular evaluation triangle used throughout the thread (claims 6 and 57). The pair (A,M) has empty interior, or is pure-boundary, when I_A(M,M) = 0.

All complexes are formed with fixed projective resolutions, so cones and fibres are functorial.

## 2. Statements

**Theorem 1 (one triangle for all three terms).** Let Z = (U,V,α,β) and Z′ = (U′,V′,α′,β′) be T-modules. For F = E and F = I there is an exact triangle, natural in Z and Z′,

    F_T(Z,Z′) → F_A(U,U′) ⊕ F_A(V,V′) → F_A(U,V′) ⊕ F_A(ΦU,V′).

For F = E the second map is (f,g) ↦ (α′f − gα, β′Φ(f) − gβ). The evaluation maps form a map from the triangle for I to the triangle for E. So the same triangle holds for the cones S. There is also a long exact sequence with Hom_{D_sg(T)}(Z,Z′[n]) and the groups Hom_{D_sg(A)}(−,−[n]) in the same places, without any hypothesis on duals, and the maps from Ext to singular Hom commute with it.

**Theorem 2 (fixed points).** Let (M,φ) and (M′,φ′) be lax fixed points. For F = E, I, S,

    F_T(Z_φ, Z_φ′) ≃ fib( λ − ρ : F_A(M,M′) → F_A(ΦM,M′) ).

Here ρ is induced by φ: ΦM→M in the first variable, and λ is induced by Φ followed by φ′. For F = E, λ(f) = φ′Φ(f) and ρ(f) = fφ. The same holds as a long exact sequence for singular Hom.

If φ is an isomorphism, ρ is invertible. Put θ = ρ⁻¹λ, the return map. On Ext*_A(M,M) it is the algebra automorphism f ↦ φΦ(f)φ⁻¹. Then F_T(Z_φ,Z_φ) = fib(θ − 1), and for every n there is an exact sequence

    0 → coker(θ−1 on Hⁿ⁻¹F_A(M,M)) → HⁿF_T(Z_φ,Z_φ) → ker(θ−1 on HⁿF_A(M,M)) → 0.

**Corollary 3 (the exact criterion).** Let φ be an isomorphism.

1. Z_φ has empty interior if and only if θ−1 is bijective on Hⁿ(RHom_A(M,A)⊗ᴸ_A M) for every n.
2. Ext^{>d}_A(M,A) = 0 implies Ext^{>d+1}_T(Z_φ,T) = 0, and Z_φ has bounded dual if and only if M has. More precisely Extⁿ_T(Z_φ,j(A)) ≅ Extⁿ⁻¹_A(ΦM,A), where j(A) = (0,A).
3. Let M have bounded dual. Then all groups HⁿF_A(M,M) are finite-dimensional, and dim HⁿF_T(Z_φ,Z_φ) = g_n + g_{n−1}, where g_n is the dimension of the fixed space of θ on HⁿF_A(M,M). The long exact sequence of the comparison triangle I→E→S of (A,M) is θ-equivariant, so it splits by generalized eigenvalue. Only the part with eigenvalue 1 contributes to (T,Z_φ). So Z_φ is pure-boundary if and only if the eigenvalue-1 part of the perfectly factoring maps of M is zero, and if and only if the comparison map from Ext to singular Hom of M is bijective on eigenvalue-1 parts in every degree.
4. If M ≠ 0 then Ext¹_T(Z_φ,Z_φ) ≠ 0. If M is not perfect and has bounded dual then Hom_{D_sg(T)}(Z_φ,Z_φ[1]) ≠ 0. So a strict fixed point never gives an ARC witness directly: the class of the identity survives as a tangent class.
5. Restriction to the first vertex is a surjective algebra map Ext*_T(Z_φ,Z_φ) → Ext*_A(M,M)^θ. Its kernel is coker(θ−1) shifted by one, and the product of any two elements of the kernel is zero.

**Theorem 4 (graded algebras: the weight-zero part times a circle).** Let A = ⊕_w A_w be graded, q a unit of k, h(a) = q^{deg a}a, W = Aʰ, and let M, M′ be graded A-modules with the fixed-point structures φ(1⊗m) = q^{deg m}m. Then θ acts on the weight-w part of each of E_A, I_A, S_A by q^w. If q has infinite order, then for F = E, I, S and all n

    HⁿF_T(Z(M),Z(M′)) ≅ HⁿF_A(M,M′)₀ ⊕ Hⁿ⁻¹F_A(M,M′)₀,

where the subscript 0 is the weight-zero part. In particular

    Extⁿ_T(Z(M),Z(M′)) ≅ Extⁿ_{gr A}(M,M′) ⊕ Extⁿ⁻¹_{gr A}(M,M′),

and Z(M) is pure-boundary if and only if the weight-zero part of RHom_A(M,A)⊗ᴸ_A M is zero. If q has finite order r, replace "weight zero" by "weights divisible by r".

So the mapping torus of a generic twist turns a graded pair into an ungraded pair with one extra circle factor, and it keeps exactly the weight-zero part of the interior.

**Corollary 5 (every module category times a circle).** Let k contain q of infinite multiplicative order. Let B be any finite-dimensional k-algebra, grade the trivial extension B⋉DB with DB in degree 1, and let R be its mapping torus for h(a) = q^{deg a}a. R has dimension 8 dim B. For B-modules M, N put Z(M) = (M,M,1,1). Then

    Extⁿ_R(Z(M),Z(N)) ≅ Extⁿ_B(M,N) ⊕ Extⁿ⁻¹_B(M,N) ≅ Hom_{D_sg(R)}(Z(M),Z(N)[n])    for all n∈ℤ,

Extⁿ_R(Z(M),R) = 0 for n ≥ 2, and RHom_R(Z(M),R)⊗ᴸ_R Z(N) = 0. Ext*_R(Z(M),Z(M)) maps onto Ext*_B(M,M) with square-zero kernel.

The same pattern Ext*_B(M,M)⊗H*(S¹) with empty interior already follows from claims 29 and 40, by the external product of (B,M) with the circle over the mapping torus of the dual numbers. The algebra here is different (B⋉DB in place of B⋉B) and the proof does not use the product formula. The corollary is recorded as an example of Theorem 4, not as a new pattern.

## 3. Proof of Theorem 1

Restriction to the two vertices gives exact functors res₁(Z) = U, res₂(Z) = V from mod T to mod A. Their left adjoints are

    i(U) = (U, U⊕ΦU, inclusion, inclusion),      j(V) = (0, V).

Both are exact, because N is projective as a right module. Left adjoints of exact functors preserve projectives, so every projective T-module is a sum of modules i(P), j(P) with P projective. Since res₁ i(P) = P, res₂ i(P) = P⊕ΦP and W is projective as a left module, res₁ and res₂ preserve projectives too.

Every T-module has the natural exact sequence

    (S)    0 → j(U⊕ΦU) → i(U)⊕j(V) → Z → 0.

At the first vertex it is 0→0→U→U→0. At the second vertex it is 0→N⊗U→(N⊗U)⊕V→V→0 with maps n↦(n,−ψ(n)) and (n,v)↦ψ(n)+v, where ψ = (α,β).

*F = E.* Apply RHom_T(−,Z′) to (S). The adjunctions are derived adjunctions because i, j are exact and preserve projectives. This gives the triangle with RHom_T(i(U),Z′) = RHom_A(U,U′) and RHom_T(j(V),Z′) = RHom_A(V,V′). The formula for the map is the usual one for representations of a triangular algebra.

*F = I.* As a left T-module T = i(A)⊕j(A), so res₁T = A and res₂T = A⊕A⊕W. Both are finitely generated projective left A-modules, and they are (A,T)-bimodules. For an (A,T)-bimodule Q that is finitely generated projective on the left, the natural map RHom_A(X,A)⊗_A Q → RHom_A(X,Q) is an isomorphism of complexes of right T-modules. Hence

    RHom_T(i(U),T)⊗ᴸ_T Z′ = RHom_A(U,res₁T)⊗ᴸ_T Z′ = RHom_A(U,A)⊗ᴸ_A (res₁T⊗_T Z′) = RHom_A(U,A)⊗ᴸ_A U′,

because res₁T = e₁T is a projective right T-module with e₁T⊗_T Z′ = U′. In the same way RHom_T(j(V),T)⊗ᴸ_T Z′ = RHom_A(V,A)⊗ᴸ_A V′. Applying the exact functor RHom_T(−,T)⊗ᴸ_T Z′ to (S) gives the triangle. Evaluation is a natural transformation between the two functors of Z, and on i(U) and j(V) it is the evaluation over A. So ev maps one triangle to the other.

*Singular Hom.* The four functors i, j, res₁, res₂ are exact and preserve projectives. An adjoint pair of exact functors that both preserve perfect complexes induces an adjoint pair between the singularity categories (Orlov, Triangulated categories of singularities and D-branes in Landau–Ginzburg models, Lemma 1.2; cited from memory, statement not re-read). The sequence (S) is a triangle in D_sg(T). Applying Hom_{D_sg(T)}(−,Z′[n]) gives the long exact sequence, and the localization functor maps the sequence for Ext to it. ∎

## 4. Proof of Theorem 2 and Corollary 3

*Theorem 2.* Put U = V = M, α = 1, β = φ and U′ = V′ = M′, α′ = 1, β′ = φ′ in Theorem 1. The second map of the triangle has the form

    (x, y) ↦ (λ₁(x) − y, λ(x) − ρ(y)).

The component λ₁: F_A(M,M′)→F_A(M,M′) comes from the inclusion j(M)→i(M) of the summand A⊗M of N⊗M. Under the adjunctions it is induced by the natural transformation α′: res₁→res₂, and α′ = 1, so λ₁ is the identity. The component of y on the first summand is induced by α = 1. Eliminating y by y = x gives the fibre of λ − ρ. The components λ and ρ are induced by β′: Φres₁→res₂ and by β = φ. For F = E these are f↦φ′Φ(f) and f↦fφ.

If φ is an isomorphism, ρ is an isomorphism, and fib(λ−ρ) = fib(θ−1) with θ = ρ⁻¹λ. The exact sequence is the long exact sequence of the fibre. For F = E, θ(f) = φΦ(f)φ⁻¹; it respects composition because Φ is a functor.

*Corollary 3.* (1) is Theorem 2 for F = I.

(2) Use Theorem 1 with Z′ = j(A) = (0,A) and Z′ = i(A) = (A,A⊕W). For j(A) the triangle is RHom_T(Z_φ,j(A)) → RHom_A(M,A) → RHom_A(M,A)⊕RHom_A(ΦM,A) with second map g↦(−g,−gφ). Its first component is an isomorphism, so RHom_T(Z_φ,j(A)) ≃ RHom_A(ΦM,A)[−1]. For i(A), eliminating the second coordinate as above gives RHom_T(Z_φ,i(A)) ≃ fib(RHom_A(M,A) → RHom_A(ΦM,A⊕W)). W is a summand of a free left module and ΦM ≅ M, so both statements follow.

(3) With bounded dual, RHom_A(M,A) is a bounded complex of finite modules up to quasi-isomorphism, so the cohomology of I_A(M,M) is finite-dimensional in each degree. The same holds for E and hence for S. On a finite-dimensional space the kernel and cokernel of θ−1 have the same dimension; this gives g_n + g_{n−1}. The maps λ and ρ are natural, so they commute with ev and with the maps of the comparison triangle. Hence its long exact sequence is a sequence of k[θ]-modules that are finite-dimensional in each degree. Localizing at the ideal (θ−1) is exact and gives the eigenvalue-1 parts. θ−1 is bijective on a finite-dimensional space exactly when its eigenvalue-1 part is zero.

(4) θ fixes the identity of M. So θ−1 has a non-zero kernel on End_A(M), hence a non-zero cokernel, which embeds in Ext¹_T(Z_φ,Z_φ). The singular statement is the same with the identity of M in D_sg(A).

(5) res₁ is a functor, so it induces an algebra map, and by Theorem 2 its image is the fixed algebra and its kernel K is the image of the connecting map. An element of K is a composite Z_φ → j(N⊗M)[1] → Z_φ[n], where the first map δ is the connecting morphism of (S). The product of two such elements contains a factor j(N⊗M)[1] → Z_φ[n] → j(N⊗M)[n+1], the second map being δ[n]. By the adjunction of j and res₂ it corresponds to a map that factors through res₂(δ). The sequence (S) splits at the second vertex, so res₂(δ) = 0. ∎

## 5. Proof of Theorem 4 and Corollary 5

*Theorem 4.* For a graded module X let φ_X: ΦX→X be 1⊗x ↦ q^{deg x}x. It is A-linear: a(1⊗x) = 1⊗h⁻¹(a)x = q^{−deg a}(1⊗ax) maps to q^{deg x}ax. The maps φ_X are natural for graded maps of degree 0, and for a map f: X→Y that raises degree by w one gets φ_YΦ(f)φ_X⁻¹ = q^w f. Graded projective resolutions P of M, M′ carry these maps in every term. The complexes Hom_A(P,P′) and Hom_A(P,A)⊗_A P′ are sums of their weight parts, and θ acts on weight w by q^w. Ext over A of finitely generated graded modules is the sum over w of graded Ext into the shift by w, and the same holds for I and for singular Hom. If q has infinite order, θ−1 is invertible on every non-zero weight and zero on weight 0. Theorem 2 gives the result. The two-variable form of θ is ρ⁻¹λ with ρ from φ_M and λ from φ_{M′}.

*Corollary 5.* Put L = B⋉DB, graded in degrees 0 and 1, and regard M, N as graded L-modules in degree 0.

Weight-zero Ext. Take a graded projective resolution P of M over L with generators in degrees ≥ 0. A graded map of degree 0 from L e(−j) to N is zero unless j = 0, so Hom_{gr L}(P,N) = Hom_B(P₀,N), where P₀ is the degree-zero part of P. P₀ is a projective resolution of M over B. So Extⁿ_{gr L}(M,N) = Extⁿ_B(M,N).

Weight-zero interior. L is self-injective, so RHom_L(M,L) = Hom_L(M,L). A map M→L has image killed by DB. An element x+f of B⊕DB is killed by DB only if x = 0, because the pairing DB×B→DB is non-degenerate on the B side. So every map M→L lands in DB and raises degree by 1: Hom_L(M,L) has weight 1. Tensoring with a graded projective resolution of N with generators in degrees j ≥ 0 gives weights 1+j ≥ 1. So the weight-zero part of RHom_L(M,L)⊗ᴸ_L N is zero.

The dual: Ext^{>0}_L(M,L) = 0, so Corollary 3(2) gives Extⁿ_R(Z(M),R) = 0 for n ≥ 2. Now apply Theorem 4. Z(M) has bounded dual and I_R(Z(M),Z(N)) = 0, so Ext and singular Hom agree in all degrees. The φ of Theorem 4 is the identity because M is in degree 0. The last statement is Corollary 3(5). ∎

## 6. Examples and machine check

Weights: a class in Extⁿ has weight w if it raises internal degree by w.

1. *The Kronecker algebra.* A = k, W = A, M = k. Then I_A(k,k) = k with θ = 1. The interior of Z is k⊕k[−1], all of RHom: Z is perfect. The circle lies entirely in the interior.
2. *Dual numbers and k[a]/(aᵐ).* A = k[a]/(aᵐ), M = k. Extⁿ(k,k) has weight −(mi+j) for n = 2i+j, j∈{0,1}. Hom(k,A) is the socle, of weight m−1, so the interior has weight (m−1)+mi+j in degree −(2i+j). All these weights are positive. For q of infinite order the interior of Z is zero and Ext*(Z,Z) = k⊕k[−1]. This is the answer to "why dual numbers separate boundary from interior": the identity has weight 0, and every map through a projective has weight at least the socle degree.
3. *Roots of unity.* For q = −1 the fixed parts are the even weights. For m = 2 this gives Ext and singular Hom of dimension 1 in every degree. For m = 3 the fixed classes are in degrees ≡ 0, 3 mod 4, so Ext⁰…⁶(Z,Z) has dimensions 1,1,0,1,2,1,0 and singular Hom in degrees −2…2 has dimensions 0,1,2,1,0. The interior is not zero.
4. *A 2-sphere times a circle.* Let B be the Auslander algebra of k[x]/(x²): two vertices, arrows a:1→2, b:2→1, and the relation that the path a then b is zero. Its simple S at vertex 1 has Ext*_B(S,S) of dimensions 1,0,1. By Corollary 5, over the 40-dimensional algebra R the module Z(S) is pure-boundary with Ext and singular Hom of dimensions 1,1,1,1 in degrees 0…3. R is graded with degree-zero part of finite global dimension, and the Euler characteristic is 0 as the weight Euler law requires. A pure-boundary 2-sphere alone is excluded there.
5. *Finite global dimension.* For B itself with the path-length grading and q = 2, the weight-zero part of Ext*_B(S,S) is k, so Ext*(Z,Z) = k⊕k[−1]. For h = 1 it is Ext*_B(S,S)⊗H*(S¹), of dimensions 1,1,1,1. In both cases the algebra has finite global dimension and everything is interior.

Machine check ([computation record](../../../results/auslander-reiten-counterexample/mapping-torus-wang-triangle.md)): cases 3 (m = 2, 3), 4 and 5 (both gradings) were computed over ℚ with qpa-rust. Ext was computed in degrees 0…6 and singular Hom in degrees −2…2 (−3…4 for case 4). All dimensions agree with the predictions above. For case 4, Ext*(Z,R) has dimensions 0,2,0,0,0,0,0.

## 7. What this says about ARC-Q02

- The general construction of item 1 is T_W(A) with Z_φ. Ordinary self-maps, singular self-maps and perfectly factoring self-maps are all the fibre of the same map λ−ρ, which is θ−1 for a strict fixed point.
- The exact criterion of item 2 is Corollary 3(1),(3): no eigenvalue 1 on the cohomology of RHom_A(M,A)⊗ᴸ_A M. The return map always has the eigenvalue 1 on RHom_A(M,M), at the identity. So the condition of item 2 holds exactly when the eigenvalue 1 is missing from the interior.
- For a torus action the criterion is the vanishing of the weight-zero interior. This is a condition on the graded pair alone. It holds for the simple module of a connected graded self-injective algebra (claim 40) and for every module of B inside B⋉DB (Corollary 5).
- A strict fixed point always keeps a class of degree 1 (Corollary 3(4)). A mapping torus alone therefore gives circles, not witnesses.

Not covered: bimodules that are only perfect, not projective, on each side. There the same statements hold for the triangular dg algebra; claim 53 is the two-functor form used in the thread.

## Canonical implications

- New claim 74 in [CLAIMS.md](../CLAIMS.md): the triangle for all three terms, the exact criterion and the weight-zero form.
- [STATUS.md](../STATUS.md): ARC-Q02 answered at proved/agent.
