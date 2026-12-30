# A twisted stage with several classes contracts a wedge of spheres exactly when the twist is not a root of unity

Date: 2026-12-10T13:40:20+09:00
Agent: Claude Fable 5.2 (Claude Code session)
Status: proved/agent. Not independently audited, not owner-checked. One input is cited from memory (Zagier's determinant, Proposition 2(2)); the statements that do not use it are marked. Examples machine-checked over ℚ and over prime fields (Section 6).

Question: [ARC-Q03](../QUESTIONS.md#arc-q03), item 2, second bullet. For a wedge S³ ∨ S³ central Hochschild stages leave infinitely many commutator classes. Does a non-central extension contract the wedge in one finite step?

## Answers

1. **Formula.** Let (A,X) be a wedge of m spheres of dimension n, and let Γ be a stage with m classes with coefficients in one twisted regular bimodule A_σ, where σ acts on the sphere classes by a scalar q. Put Q = (−1)^{n−1}q. Then

       Σ_d dim Ext^d_Γ(X,X) t^d = 1 + (1+t) Σ_{r≥1} κ_r(Q) t^{r(n−1)},

   where κ_r(Q) is the corank of the operator D_r(w) = Σ_j Q^{j−1}·(w with its j-th letter moved to the front) on words of length r in m letters (Theorem 1). This holds over every field.
2. **Criterion.** For m ≥ 2 the stage contracts the wedge (Ext^{>0}_Γ(X,X) = 0) exactly when Q is not a root of unity (Proposition 2). So one non-central step is enough when q has infinite order, for example over ℚ with q = 2 or over 𝔽_p(t) with q = t.
3. **Central stages.** For q = 1 the stage is central. In characteristic zero and n odd the survivors are the enveloping algebra of the commutator ideal of the free Lie algebra on m generators of degree n−1, and one shifted copy of it: Σ κ_r s^r = (1−s)^m/(1−ms) − 1. This is the exact form of the statement in the question that the commutators stay alive. The difference to one sphere: for m = 1 the central stage works in characteristic zero (claim 82); for m ≥ 2 it never works.
4. **Positive characteristic.** Over a field algebraic over 𝔽_p every Q is a root of unity, so no stage of this kind contracts a wedge. Over 𝔽_p(t) it can.
5. **Infinite grade is kept.** If Ext*_A(X,A) = 0 then Ext*_Γ(X,Γ) = 0 (Proposition 3). So a wedge of infinite grade with such classes would become an exceptional object of infinite grade in one step (Corollary 4). This is conditional: I do not know an input.

What is not shown: the existence of a wedge pair of infinite grade (or pure boundary) with twisted classes. So the bullet is answered at the level of the stage, not by an example of a contractible pure-boundary enlargement.

## Relation to recorded results

- [Claim 82](../CLAIMS.md#82-module-local-stages-attach-a-free-cell-and-twisted-stages-obey-a-q-integer-law) treats one class: there D_r is the number [r]_Q. Theorem 1 here is the case of several classes. It uses Theorem 4 of [the note of claim 82](2026-12-10-121629-module-local-stages-attach-a-free-cell-and-twisted-stages-replace-integers-by-q-integers.md) and the computation in its Theorem 5.
- Claims 55 and 60 and [the note on Euler-compatible wedges](2026-12-08-113442-all-euler-compatible-wedges-of-spheres-from-a-finite-returned-family.md) construct pairs whose self-extensions are a wedge or a free algebra. They do not contract them by a stage.
- The failure of central stages for a wedge is stated in the question. I found no record of the exact survivors or of a twisted stage with several classes.

## 1. Setting

k is a field, A a finite-dimensional k-algebra, modules are finite-dimensional left modules. Notation and the notion of a stage Γ(η) = A ⊕ N[n−2] are as in Section 1 of the note of claim 82.

**Wedge.** X is an A-module with End_A(X) = k, Ext^j_A(X,X) = 0 for j ≠ 0, n and V = Extⁿ_A(X,X) of dimension m ≥ 1, where n ≥ 2. Then Ext*_A(X,X) = k ⊕ V and all products of classes of positive degree are zero, because Ext^{2n} = 0.

**Twisted classes.** σ is an automorphism of A and A_σ is the regular bimodule with right action twisted by σ. Assume X^σ ≅ X and fix φ: A_σ ⊗_A X → X. As in Section 6 of the note of claim 82 this gives an automorphism of the graded algebra Ext*_A(X,X), again called σ. Let η₁,…,η_m ∈ HHⁿ(A,A_σ) and c_a = φ∘(η_a)_X ∈ V. Assume

- (W1) c₁,…,c_m is a basis of V;
- (W2) σ(c_a) = q·c_a for all a, with one q ∈ k^×.

Put N = (A_σ)^m, η = (η₁,…,η_m) ∈ HHⁿ(A,N) and Γ = Γ(η). For n = 2 this is an ordinary algebra, a square-zero extension of A by (A_σ)^m of dimension (m+1)·dim A. For n ≥ 3 it is an A∞-algebra.

**The operator.** Let W_r be the set of words of length r in the letters 1,…,m and Q ∈ k. On the space kW_r put

    D_r(w₁w₂⋯w_r) = Σ_{j=1}^{r} Q^{j−1} · w_j w₁⋯ŵ_j⋯w_r,        κ_r(Q) = dim ker D_r.

D_r is the action on words of the element α_r = Σ_j Q^{j−1} t_j of the group algebra of the symmetric group S_r, where t_j is the cycle that moves position j to the front. For m = 1 it is the number [r]_Q = 1 + Q + ⋯ + Q^{r−1}.

**Lemma 0.** κ_r(Q⁻¹) = κ_r(Q).

*Proof.* Let ρ reverse a word and let z move the first letter to the end. Then ρ t_j ρ⁻¹ moves the letter in position r+1−j to the end, which is z t_{r+1−j}. So ρ D_r(Q⁻¹) ρ⁻¹ = Q^{1−r} z D_r(Q). ∎

## 2. The self-extensions over the stage

**Theorem 1.** In the setting above put Q = (−1)^{n−1} q. Then for every d

    dim Ext^d_Γ(X,X) = δ_{d,0} + Σ_{r ≥ 1, r(n−1) = d} κ_r(Q) + Σ_{r ≥ 1, r(n−1)+1 = d} κ_r(Q).

In particular Ext^{>0}_Γ(X,X) = 0 if and only if D_r is bijective for every r ≥ 1.

*Proof.* Use the spectral sequence of Theorem 4 of the note of claim 82 for Y = X. Here NⁱX = ⊕_{w ∈ W_i} X_w, where X_w is the summand of the tensor product belonging to the word w (the first letter is the outermost factor), and each X_w is identified with X by φ. Write e·u_w for the class e ∈ Ext*_A(X,X) on the summand X_w. So the first page is Ext*_A(X,X) ⊗ kW_i in filtration i, with |u_w| = i(n−1).

The map Nʲ(η_{N^{i−1−j}X}) inserts a new factor after the j outer ones. On the summand X_{w′} of N^{i−1}X its component to the word obtained from w′ by inserting the letter a in position j+1 is Nʲ applied to the map given by η_a. By the computation in the proof of Theorem 5 of that note this is σʲ(c_a) = qʲc_a. With the sign (−1)^{j(n−1)} of Theorem 4,

    d₁(e·u_w) = ± Σ_{j=1}^{i} Q^{j−1} · e·c_{w_j} · u_{w∖j},

where w∖j is w without its j-th letter and the sign depends only on i and |e|.

Now Ext*_A(X,X) = k ⊕ V and V·V = 0. So the first page has two rows, kW_i and V ⊗ kW_i. The differential d₁ is zero on the second row and maps kW_r to V ⊗ kW_{r−1}. By (W1) the map c_a ⊗ u_{w′} ↦ u_{aw′} identifies V ⊗ kW_{r−1} with kW_r, and then d₁ = ±D_r. So the second page is k, the kernels of D_r in degree r(n−1) and the cokernels of D_r in degree r(n−1)+1; kernel and cokernel have the same dimension κ_r(Q).

A differential d_s lowers the filtration by s and raises the degree by one. From ker D_r, in degree r(n−1) and filtration r, a target in filtration r−s has degree (r−s)(n−1) or n+(r−s)(n−1); this equals r(n−1)+1 only for s = 1 in the second row. From coker D_r, in degree r(n−1)+1 and filtration r−1, a target has degree (r−1−s)(n−1) or n+(r−1−s)(n−1), never r(n−1)+2 for s ≥ 1. So the sequence stops at the second page. ∎

For m = 1 this is Theorem 5(2) of the note of claim 82.

## 3. When D_r is bijective

**Proposition 2.**

1. (Self-contained.) If k has a non-archimedean absolute value with |Q| ≠ 1, then D_r is bijective for every r and every m. This applies in characteristic zero to every rational Q other than 0, 1, −1, and in any characteristic to every Q that is transcendental over the prime field, for example Q = t in 𝔽_p(t).
2. (Uses Zagier's determinant, cited from memory.) Over any field, if Q is not a root of unity, then D_r is bijective for every r and every m.
3. If m ≥ 2 and Q is a root of unity, then some D_r is not bijective: D₂ for Q = 1, and D_d for Q of order d ≥ 2.
4. Let k have characteristic zero. For Q = 1: 1 + Σ_r κ_r s^r = (1−s)^m/(1−ms), and ⊕_r ker D_r is the enveloping algebra U([L,L]) of the commutator ideal of the free Lie algebra L on u₁,…,u_m. For Q = −1: 1 + Σ_r κ_r s^r = 1/((1−ms)(1+s)^m), with the free Lie superalgebra on m odd generators in place of L.

So for m ≥ 2: Ext^{>0}_Γ(X,X) = 0 if and only if Q is not a root of unity. The direction "only if" and the cases of 1 do not use the citation.

*Proof.* 1. Let 𝒪 be the valuation ring and 𝔪 its maximal ideal. If |Q| < 1, the matrix of D_r in the basis of words has entries in 𝒪 and is the identity modulo 𝔪, because the term j = 1 is the identity. So its determinant is a unit. If |Q| > 1, apply this to Q^{1−r}D_r, which is the permutation t_r modulo 𝔪. A rational Q ≠ 0, ±1 has a prime p in its numerator or denominator; use the p-adic absolute value of ℚ. If Q is transcendental over the prime field k₀, use the Q-adic absolute value of k₀(Q). Both extend to k (extension of valuations to an arbitrary extension field, cited from memory).

2. Zagier (Realizability of a model in infinite statistics, Comm. Math. Phys. 147 (1992); cited from memory) proves that the determinant of α_r in the regular representation of S_r is a product of powers of the factors 1 − Q^{k(k−1)}, 2 ≤ k ≤ r (I recall the exponents r!/(k(k−1)); only the factors matter here). This is an identity of integer polynomials, so it holds over every field. If Q is not a root of unity the determinant is not zero, α_r is a unit of the group algebra, and it acts bijectively on every module, in particular on kW_r. The script checks the consequences of this formula in the ranges stated in Section 6.

3. For Q = 1: D₂(u₁u₂ − u₂u₁) = 0. For Q of order d ≥ 2: D_d(u₁ᵈ) = [d]_Q·u₁ᵈ = 0.

4. For Q = 1 write D_r(w) = Σ_a u_a·∂_a(w). Then ∂_a is the derivation of the free algebra T = k⟨u₁,…,u_m⟩ with ∂_a(u_b) = δ_{ab}, and ker D_r is the common kernel of the ∂_a in degree r. Now T = U(L), and ∂_a is zero on [L,L]: it maps the generators to scalars, so ∂_a[x,y] = [∂_a x, y] + [x, ∂_a y] = 0 by induction on the bracket length. By the Poincaré–Birkhoff–Witt theorem T = U([L,L]) ⊗ k[u₁,…,u_m] as left U([L,L])-modules, with basis h·u₁^{e₁}⋯u_m^{e_m}, and ∂_a acts as 1 ⊗ ∂/∂u_a. In characteristic zero the common kernel is U([L,L]) ⊗ 1, with series (1−s)^m/(1−ms). For Q = −1 the same argument works with odd generators: the ∂_a are odd derivations, T is the enveloping algebra of the free Lie superalgebra, and T = U([L,L]) ⊗ Λ(u₁,…,u_m). ∎

Remarks.

- For Q = −1 the script finds the same numbers over 𝔽₂, 𝔽₃, 𝔽₅, 𝔽₇, 𝔽₁₁, 𝔽₁₃ in its range. For Q = 1 the numbers in characteristic p can be larger than in characteristic zero: for m = 2 over 𝔽₃, κ₃ = 4 instead of 2.
- With only m letters not all representations of S_r occur in kW_r. So for a root of unity Q of order d the first r with κ_r ≠ 0 can be later than the first r with 1 − Q^{r(r−1)} = 0, but it is at most d. Example: m = 2 and Q of order 6 has κ_r = 0 for r ≤ 5 and κ₆ = 7 (over 𝔽₇, Q = 3).
- Reading for spaces. For n odd and q = 1 the generators u_a have even degree n−1 and T is the homology of the loop space of the wedge. The stage keeps U([L,L]) in degrees r(n−1) and a copy of it in degrees r(n−1)+1; the generators of [L,L] are the iterated commutators, which correspond to Whitehead products.

## 4. The dual, and a conditional contraction

**Proposition 3.** In the setting of Section 1 (without (W1), (W2)), if Ext^j_A(X,A) = 0 for all j, then Ext^j_Γ(X,Γ) = 0 for all j.

*Proof.* By Theorem 4 of the note of claim 82, RHom_Γ(X,Y) for an A-module Y has a filtration with pieces RHom_A(NⁱX,Y), and NⁱX is a sum of copies of X. For Y = A the pieces are zero. As a left A-module A_σ ≅ A, so the pieces are zero for Y = N. As a left Γ-module, Γ is an extension of A by N[n−2]. ∎

**Corollary 4 (conditional).** Let (A,X) be a wedge as in Section 1 with Ext*_A(X,A) = 0, with classes satisfying (W1), (W2) and Q not a root of unity (m ≥ 2), or [r]_Q ≠ 0 for all r (m = 1). Then over Γ

    RHom_Γ(X,X) = k,        RHom_Γ(X,Γ) = 0.

For n = 2, Γ is an ordinary algebra of dimension (m+1)·dim A, and X is an exceptional module of infinite grade over it. If Γ is basic and X is simple, this is the form of a Type II witness stated in ARC-Q09: by claim 15 the corner of Γ at the other vertices carries an ARC witness, and claim 71 relates its singular self-maps to RHom_Γ(X,X) = k.

I do not know a pair (A,X) that satisfies the hypotheses. Two remarks on what an input must look like.

- Over a window of finite global dimension a wedge of infinite grade needs 1 + Σ_q (−1)^q m_q = 0 for the numbers m_q of spheres of dimension q ([the wedge note](2026-12-08-113442-all-euler-compatible-wedges-of-spheres-from-a-finite-returned-family.md)). So S³ ∨ S³ alone does not occur there, and realistic inputs have spheres of several dimensions. For classes of degrees n_a one takes N = ⊕_a A_σ[n_a−2]; the first differential becomes D_r(w) = Σ_j (∏_{i<j} ε_{w_i w_j} q)·(w_j moved to the front) with ε_{ab} = (−1)^{(n_a−1)(n_b−1)}, and the proof of Proposition 2(1) still gives bijectivity when |q| ≠ 1 for a non-archimedean absolute value. This remark is not part of the claim. (Corrected 2026-12-10T19:17:34+09:00: an earlier version had the sign ε_{w_i} = (−1)^{n_{w_i}−1}, which is wrong when the degrees have both parities. The case of several degrees and several automorphisms is now Theorem 1 of [the note of claim 86](2026-12-10-191734-stages-with-several-twists-are-governed-by-a-nichols-algebra-and-homogeneous-bases-give-no-input-in-characteristic-p.md). By Theorem 7 there, for a vertex simple of infinite grade over a homogeneous algebra every torus of automorphisms fixes a class of odd degree, so for a torus element (W2) can hold only with q = 1.)
- If Ext*_A(X,A) ≠ 0, a stage with m ≥ 2 classes need not keep the dual bounded. In the examples below Σ_d dim Ext^d_Γ(X,Γ) t^d is the series of Ext*_A(X,A) times (m−t)/(1−mt), for every ν in the tested range. The factor is the series of Ext*_Λ(k,Λ) for the algebra Λ = k ⊕ k^m with square-zero radical. For m = 1 the factor is 1, which is Proposition 6 of the note of claim 82. I have not proved this product formula.

## 5. Example (machine-checked)

Paths are written in the order of traversal.

**Base.** A_m has vertices 1, v₁,…,v_m, arrows a_i: 1 → v_i and b_i: v_i → 1, and relations a_i b_i = 0 for all i. Its dimension is 1 + 3m + m². It has global dimension 2, and S = S₁ has Ext*(S,S) = k ⊕ k^m[−2]: a wedge of m two-spheres. It is not of infinite grade.

**Stage.** For ν ∈ k^× let Γ_{m,ν} have in addition loops l_{i,v} at v_v for 1 ≤ i, v ≤ m, and relations

    (a_i b_i)·a_v = a_v·l_{i,v},      b_v·(a_i b_i) = ν·l_{i,v}·b_v,      (a_i b_i)(a_j b_j) = 0,      l_{i,v}·l_{j,v} = 0.

Its dimension is (m+1)(1 + 3m + m²): 33 for m = 2 and 76 for m = 3. The element a_i b_i + Σ_v l_{i,v} generates a copy of A_σ, where σ multiplies each b_v by ν, and Γ_{m,ν} is the stage of A_m with these m classes (read off from the relations; the dimension (m+1)·dim A_m is checked by the script). σ multiplies every sphere class by ν or by ν⁻¹; by Lemma 0 this does not change κ. Here n = 2, so Q = −ν.

**Result.** In all 60 cases of Section 6, dim Ext^d_{Γ_{m,ν}}(S,S) = κ_d(−ν) + κ_{d−1}(−ν) for 1 ≤ d ≤ top. Some rows for m = 2, degrees 1 to 7:

| Field, ν | Q = −ν | Ext^1,…,Ext^7 of S over Γ_{2,ν} |
|---|---|---|
| ℚ, ν = 2, −2, 3, −3, 1/2, −1/2 | not a root of unity | 0, 0, 0, 0, 0, 0, 0 |
| ℚ, ν = −1 | 1 | 0, 1, 3, 6, 12, 24, 48 |
| ℚ, ν = 1 (central stage) | −1 | 0, 3, 5, 11, 21, 43, 85 |
| 𝔽₃, ν = 2 | 1 | 0, 1, 5, 8, 14, 33, 63 |
| 𝔽₅, ν = 2 | order 4 | 0, 0, 0, 5, 9, 12, 24 |
| 𝔽₇, ν = 3 | order 3 | 0, 0, 4, 7, 9, 26, 50 |

So over ℚ the simple S of the 33-dimensional algebra Γ_{2,2} has no self-extension in degrees 1 to 7, as Theorem 1 and Proposition 2(1) say for all degrees; the central stage Γ_{2,1} does not contract it.

## 6. Machine check

Script: [`verify_twisted_stage_wedge_law.py`](../../../experiments/auslander-reiten-counterexample/verify_twisted_stage_wedge_law.py). Details and hashes are in the [results record](../../../results/auslander-reiten-counterexample/twisted-stage-wedge-law.md).

- Operator: κ_r(Q) by exact linear algebra for m = 2 (r ≤ 9), m = 3 (r ≤ 6), m = 4 (r ≤ 5); Q ∈ {±1, ±2, ±3, ±1/2} over ℚ and every Q ∈ 𝔽_p^×, p ≤ 13. 129 cases, 0 mismatches with: Proposition 2(1) and (3), the consequences of Zagier's formula (κ_r = 0 when Q^{k(k−1)} ≠ 1 for 2 ≤ k ≤ r; for r ≤ m also the converse), and the two series of Proposition 2(4).
- Stage: the algebras Γ_{m,ν} with the engine qpa-rust. m = 2: the 8 values over ℚ (degrees ≤ 7) and every ν ∈ 𝔽_p^×, p ≤ 13 (degrees ≤ 8). m = 3: ν = ±1, ±2 over ℚ (degrees ≤ 5) and every ν ∈ 𝔽_p^×, p ≤ 7 (degrees ≤ 6). 60 cases, 0 mismatches with Theorem 1.

These are checks in finite ranges of degrees. They do not prove the theorems. No stage of degree n ≥ 3 and no pair of infinite grade was computed.

## Open points

1. Is there a wedge pair of infinite grade, or pure boundary, with classes in HHⁿ(A,A_σ) on which σ acts by a scalar of infinite order? For one sphere this is open point 2 of the note of claim 82.
2. Prove the product formula for Ext*_Γ(X,Γ) in the second remark of Section 4.
3. Write the stage with classes of several degrees in detail, and find the exact condition on q there.
4. For Q a root of unity of order d and m letters, find the first r with κ_r ≠ 0.
