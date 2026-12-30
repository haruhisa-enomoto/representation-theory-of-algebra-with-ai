# Stages with several twists and degrees are governed by a Nichols algebra, and homogeneous bases give no input in characteristic p

Date: 2026-12-10T19:17:34+09:00
Agent: Claude Fable 5.2 (Claude Code session)
Status: proved/agent. Not independently audited, not owner-checked. Two inputs are cited from memory and marked: the Hilbert series identity of Proposition 2(1), and standard facts on tori in algebraic groups (Theorem 7). One sign in the proof of Theorem 1 is derived by a consistency argument and not by a written homotopy; it matters only when the classes have degrees of both parities (marked there). The examples are machine-checked for classes of degree two only ([results record](../../../results/auslander-reiten-counterexample/nichols-stage-law.md)).

Questions: [ARC-Q03](../QUESTIONS.md#arc-q03), item 2, the part left open after claim 84: wedges with spheres of several dimensions, and inputs for twisted stages. [ARC-Q09](../QUESTIONS.md#arc-q09), obstruction side, for one method.

## Answers

1. **General law.** Take a wedge of spheres of any dimensions n_a ≥ 2 and a stage with one class per sphere, where class a has coefficients in a twisted regular bimodule A_{σ_a}; the automorphisms may differ. The stage contracts the wedge if and only if explicit operators D_r on words are bijective for all r (Theorem 1). This holds over every field.
2. **Nichols algebra.** If σ_a multiplies the class c_b by q_ab, put Q_ab = (−1)^{(n_a−1)(n_b−1)} q_ab. Then the D_r are all bijective exactly when the Nichols algebra of the diagonal braiding Q is the free algebra. In general the kernels of the D_r are the coinvariants of the free algebra over the Nichols algebra, so their Hilbert series is the quotient of the two series (Proposition 2).
3. **Consequences.**
   - A central stage never contracts a wedge of two or more spheres, in any dimensions and any characteristic. The survivors are counted exactly, also in characteristic p. This completes the two closed forms of claim 84 in all characteristics.
   - Sufficient conditions for contraction by reduction modulo a valuation (Proposition 3). Example: one sphere class fixed by the twist and all other classes multiplied by t, over ℚ(t).
4. **No input over homogeneous algebras in characteristic p.** Let R be given by a quiver with relations that are homogeneous for some positive weights of the arrows, and let S be a vertex simple of infinite grade with finite-dimensional Ext*(S,S). Then every torus of automorphisms fixes a non-zero class of odd degree in Ext*(S,S). In characteristic p it follows that no stage with one automorphism (or with several automorphisms in one torus and homogeneous classes) contracts S (Theorem 7). For one odd sphere, in any characteristic, every automorphism acts on the sphere class by a root of unity, and a twisted stage contracts only in characteristic zero with q = 1.

So a Type II witness in characteristic p cannot be reached from a homogeneous base by twisted stages of this kind. What stays open: inputs in characteristic zero, non-homogeneous bases, and coefficient bimodules other than twisted regular ones.

## Relation to recorded results

- [Claim 84](../CLAIMS.md#84-a-twisted-stage-with-several-classes-contracts-a-wedge-exactly-when-the-twist-is-not-a-root-of-unity) and [its note](2026-12-10-134020-a-twisted-stage-with-several-classes-contracts-a-wedge-exactly-off-the-roots-of-unity.md) treat one automorphism that acts by one scalar, and one degree. That is the matrix with all entries Q. The present note allows several automorphisms, several degrees and any linear action. A remark in that note gave a wrong sign for several degrees; it is corrected there with a pointer to Theorem 1 below.
- [Claim 82](../CLAIMS.md#82-module-local-stages-attach-a-free-cell-and-twisted-stages-obey-a-q-integer-law) is the case of one class. Its Theorem 4 is the spectral sequence used here.
- Claim 41 treats several odd central classes by an exterior-linear deformation. Its fibre is a commutative polynomial algebra. The stage here is a square-zero extension by a sum of bimodules; its fibre is a free algebra. These are different algebras.
- The weight Euler law is recorded in [the note on recurrence flows](2026-12-06-165933-recurrence-flows-and-filtrations-behind-both-kinds-of-arc-witness.md) (Corollary 4.1 and the application after Corollary 4.4), including the fact that a class of odd degree has weight 0. Lemma 6 below repeats the short proof in the case needed. New in Section 5 is only what this implies for twists.
- I found no record on Nichols algebras or quantum symmetrizers in the thread.

## 1. Setting

k is a field, A a finite-dimensional k-algebra, modules are finite-dimensional left modules. Stages are as in Section 1 of the note of claim 82.

**Wedge.** X is an A-module with End_A(X) = k. Put V = ⊕_{j>0} Extʲ_A(X,X). Assume V is finite-dimensional, Ext¹_A(X,X) = 0 and V·V = 0. The degrees in V may differ.

**Twisted classes.** σ₁,…,σ_m are automorphisms of A with X^{σ_a} ≅ X; fix φ_a: A_{σ_a} ⊗_A X → X. Then s_a(e) = φ_a∘(A_{σ_a}⊗e)∘φ_a⁻¹ is an automorphism of the graded algebra Ext*_A(X,X); it does not depend on φ_a. Let η_a ∈ HH^{n_a}(A, A_{σ_a}) with n_a ≥ 2, and c_a = φ_a∘(η_a)_X ∈ V. Assume

- (W1) c₁,…,c_m is a basis of V.

**The stage.** Γ = A ⊕ ⊕_a A_{σ_a}[n_a−2], an A∞-algebra: the product of A, the actions of A on the summands, the operations m_{n_a} = η_a on A^{⊗n_a}, and nothing else. It is an ordinary algebra of dimension (m+1)·dim A if all n_a = 2.

**The operators.** The letter u_a has degree n_a − 1. W_r is the set of words of length r in the letters 1,…,m; the degree of a word is the sum of the degrees of its letters. Define D_r: kW_r → V ⊗ kW_{r−1} by

    D_r(w₁⋯w_r) = Σ_{j=1}^{r} ε_j(w) · (s_{w₁}⋯s_{w_{j−1}})(c_{w_j}) ⊗ w₁⋯ŵ_j⋯w_r,
    ε_j(w) = ∏_{i<j} (−1)^{(n_{w_i}−1)(n_{w_j}−1)}.

Both sides have dimension mʳ, and D₁ is bijective by (W1).

**Diagonal case.** Assume s_a(c_b) = q_ab·c_b with q_ab ∈ k^×, and put

    Q_ab = (−1)^{(n_a−1)(n_b−1)} · q_ab.

Identify c_b ⊗ w′ with the word bw′. Then

    D_r(w) = Σ_j ( ∏_{i<j} Q_{w_i w_j} ) · (w with its j-th letter moved to the front).

D_r preserves the content μ = (μ₁,…,μ_m) of a word (μ_a = number of letters a). κ_μ(Q) is the dimension of the kernel of D on the words of content μ.

## 2. The self-extensions over the stage

**Theorem 1.** In the setting of Section 1:

1. There is a spectral sequence converging to Ext*_Γ(X,X), finite in each degree, with first page (k ⊕ V) ⊗ kW_r in filtration r, the word w in degree |w|. The first differential is ±D_r on k ⊗ kW_r and zero on V ⊗ kW_r.
2. Ext^{>0}_Γ(X,X) = 0 if and only if D_r is bijective for every r.
3. dim Ext^d_Γ(X,X) ≤ δ_{d,0} + k_d + k_{d−1}, where k_d is the dimension of the part of degree d of ⊕_r ker D_r. If all n_a are equal, this is an equality.
4. If Extʲ_A(X,A) = 0 for all j, then Extʲ_Γ(X,Γ) = 0 for all j.

*Proof.* Step 1, the complex. Let C = C*(Γ, End_k(X)), the Hochschild cochains that compute RHom_Γ(X,X), with the cup product. A cochain is a function on words in letters of A[1] and of the summands N_a[n_a−1], N_a = A_{σ_a}. Let C_w be the cochains on the words whose letters from the N_a form the word w. Then C = ∏_w C_w, and in each degree only finitely many w occur, because a letter of N_a has degree at least 1 in the count of the total degree. The differential is d = d₀ + d₁. Here d₀ comes from m₂ and maps C_w to C_w. And d₁ comes from the m_{n_a}: it replaces n_a consecutive letters of A by one letter of N_a, so it maps C_w to the sum of the C_{w′}, where w′ is w without one letter. Both are derivations of the cup product, because d is one and they are its components for the length of w.

Step 2, the first page. As in Theorem 4 of the note of claim 82, (C_w, d₀) computes RHom_A(N_w X, X) shifted by |w|, where N_w X = N_{w₁} ⊗_A ⋯ ⊗_A N_{w_r} ⊗_A X. Let ū_a ∈ C_{(a)} be the cochain on one letter ν of N_a given by x ↦ φ_a(ν ⊗ x). It has degree n_a − 1 and d₀ū_a = 0. Put ū_w = ū_{w₁} ∪ ⋯ ∪ ū_{w_r}; on the letters ν₁,…,ν_r it is the composite isomorphism N_w X → X. So e ↦ e ∪ ū_w is an isomorphism from Ext*_A(X,X) to the cohomology of (C_w, d₀). This gives the first page.

Step 3, the first differential. By definition d₁ū_a = ū_a∘η_a, which is a cocycle in C_∅ = C*(A, End_k(X)) representing c_a. In the cohomology of d₀,

    ū_a ∪ e = (−1)^{(n_a−1)|e|} s_a(e) ∪ ū_a        for e ∈ Ext*_A(X,X).        (∗)

Up to sign this is the definition of s_a: both sides are the class of s_a(e)∘φ_a = φ_a∘(A_{σ_a}⊗e). The sign is discussed below. Since d₁ is a derivation,

    d₁(ū_w) = Σ_j (−1)^{Σ_{i<j}(n_{w_i}−1)} ū_{w₁} ∪ ⋯ ∪ c_{w_j} ∪ ⋯ ∪ ū_{w_r},

and moving c_{w_j} to the front by (∗) gives the map s_{w_i} and one more sign for each i < j. Together with the sign of the derivation rule this is (−1)^{(n_{w_i}−1)(n_{w_j}+1)} = (−1)^{(n_{w_i}−1)(n_{w_j}−1)}. So d₁(ū_w) is D_r(w), up to one overall sign. On e ∪ ū_w with e ∈ V all terms contain a product in V, so d₁ is zero there.

Step 4, part 2. The second page is k, the kernels of D_r in filtration r and the cokernels of D_{r+1} in filtration r. If all D_r are bijective it is k. Conversely let r₀ be the least r with ker D_r ≠ 0, and 0 ≠ x ∈ ker D_{r₀}. A differential d_s, s ≥ 2, maps x to filtration r₀ − s and positive degree, where the second page is zero by the choice of r₀ (ker D_i = 0 and coker D_{i+1} = 0 for i ≤ r₀ − 2). So x is a permanent cycle: there is a cocycle z of C with parts of length at most r₀ whose part of length r₀ represents x. A cochain with no letter of A is never hit: d₀ and d₁ both raise the number of letters of A. For x = Σ x_w·w, the part of z of length r₀ with no letter of A is Σ x_w ū_w ≠ 0 (a representative of x is unique up to d₀-coboundaries, which have letters of A). So z is not a coboundary, and its class is a non-zero element of Ext_Γ(X,X) in the degree of x, which is positive.

Step 5, part 3. The inequality holds because the second page is as stated. If all n_a = n, the kernel of D_r lies in degree r(n−1) and the cokernel in degree r(n−1)+1, and the argument at the end of the proof of Theorem 1 of the note of claim 84 shows d_s = 0 for s ≥ 2.

Step 6, part 4. The same filtration on C*(Γ, Hom_k(X,Y)) has pieces RHom_A(N_w X, Y), and N_w X ≅ X. For Y = A they vanish. As a left module N_a ≅ A, so they vanish for Y = N_a. As a left Γ-module, Γ is an extension of A by ⊕N_a[n_a−2]. ∎

**On the sign in (∗).** I did not write out the cochain homotopy. The sign is forced. Write ū_a ∪ e = θ·s_a(e) ∪ ū_a, with θ = ±1 depending only on the parities of n_a − 1 and |e| (the homotopy is given by a universal formula). Apply d₁: the left side gives c_a ∪ e, the right side θ(−1)^{|e|} s_a(e) ∪ c_a. Since η_a is a natural transformation of degree n_a from the identity to A_{σ_a} ⊗ −, one has c_a·e = (−1)^{n_a|e|} s_a(e)·c_a in Ext*_A(X,X). So θ = (−1)^{(n_a−1)|e|} in every example where s_a(e)c_a ≠ 0. The sign differs from 1 only if n_a is even and |e| is odd, and such an example exists in that case: A = k[x]/(x²), X = k, the class of degree two of the deformation x² = h, and e of degree one. So it plays no role when all n_a have the same parity, in particular in claims 82 and 84 and in all machine checks. Two consistency checks for mixed parities: with all σ_a = id the formula gives the graded-commutative algebra in Corollary 4 below, as the dictionary with rational homotopy theory predicts for the map from a wedge of spheres to the product of Eilenberg–MacLane spaces; and Section 5 uses only classes of odd degree, where every sign is +1.

## 3. The diagonal case and the Nichols algebra

Let Q be an m×m matrix with entries in k^×. On kW_r define the operators S_r by S₁ = id and S_r = (1 ⊗ S_{r−1})∘D_r, where 1 ⊗ S_{r−1} acts on all letters but the first. S_r is the quantum symmetrizer of the braiding u_a ⊗ u_b ↦ Q_ab·u_b ⊗ u_a: the coefficient of a rearrangement of w is the product of the Q_{w_i w_j} over the pairs i < j whose order is reversed. The **Nichols algebra** is B(Q) = ⊕_r kW_r / ker S_r. Let β_μ be the rank of S on the words of content μ. B(Q) is *free* if all S_r are injective.

**Proposition 2.**

1. All D_r are bijective if and only if B(Q) is free. More precisely, for every content μ

       Σ_{μ′+μ″=μ} κ_{μ′}·β_{μ″} = number of words of content μ        (κ₀ = β₀ = 1).

   So Σ_μ κ_μ s^μ = 1 / ((1 − s₁ − ⋯ − s_m)·H_B(s)), where H_B is the Hilbert series of B(Q).
2. κ_μ(Q) = κ_μ(Q′), where Q′ is the matrix of the inverses of the entries of Q.
3. If B(Q) is free, then for every a the sum 1 + Q_aa + ⋯ + Q_aa^{r−1} is non-zero for all r, and Q_ab·Q_ba ≠ 1 for all a ≠ b.
4. Let Q_ab = (−1)^{g_a g_b} with g_a ∈ {0,1} (the *super* case; g_a is the parity of n_a − 1 when all σ_a act trivially on V). Then β_μ = 1 if μ_a ≤ 1 for all a with g_a = 1 and, in characteristic p, μ_a ≤ p − 1 for all a with g_a = 0; otherwise β_μ = 0. So

       H_B = ∏_{g_a=0} 1/(1−s_a) · ∏_{g_a=1} (1+s_a)                      in characteristic 0,
       H_B = ∏_{g_a=0} (1−s_a^p)/(1−s_a) · ∏_{g_a=1} (1+s_a)             in characteristic p > 2,

   and in characteristic 2 every letter counts as odd.

*Proof.* 1. The first sentence follows from S_r = (1 ⊗ S_{r−1})D_r by induction on r. The identity is the statement that the free algebra is, as a graded space, the tensor product of B(Q) and of the common kernel of the braided derivations, which is ⊕ ker D_r (the coinvariants of the projection of braided Hopf algebras from the tensor algebra to the Nichols algebra). I cite this from memory (Andruskiewitsch–Schneider, Pointed Hopf algebras, Section 2, and the theorem of Radford on Hopf algebras with a projection). The script checks the identity content by content in the ranges of Section 6.

2. Let ρ reverse a word and let z move the first letter to the end. Then ρ∘D_r(Q)∘ρ⁻¹ moves the j-th letter of w to the end with the coefficient ∏_{i>j} Q_{w_i w_j} = λ·∏_{i<j} Q_{w_i w_j}⁻¹, where λ = ∏_{i≠j} Q_{w_i w_j}. The number λ depends only on the content and on the letter w_j, so it defines an invertible diagonal operator Λ on the words after the move. So ρ∘D_r(Q)∘ρ⁻¹ = z∘Λ∘D_r(Q′), and all four operators preserve the content.

3. D_r(u_aʳ) = (1 + Q_aa + ⋯ + Q_aa^{r−1})·u_aʳ. And D₂(u_a u_b − Q_ab u_b u_a) = (1 − Q_ab Q_ba)·u_a u_b.

4. Here S is the sum over all rearrangements with the super sign. On the words of content μ its image is spanned by one vector: the signed sum of the distinct rearrangements, times ∏_{g_a=0} μ_a!, and it is zero if a letter with g_a = 1 occurs twice. ∎

**Proposition 3 (reduction).** Let 𝒪 be a valuation ring of k with maximal ideal 𝔪 and residue field F, and let all Q_ab lie in 𝒪. Let L₊ be the set of letters b with Q_ab ∈ 𝔪 for all a, and L₀ the other letters. If the operators D_r of the residue matrix (Q̄_ab)_{a,b∈L₀} over F are bijective for all r, then the operators D_r of Q are bijective for all r. In particular:

1. If all Q_ab ∈ 𝔪, or all Q_ab⁻¹ ∈ 𝔪, then B(Q) is free.
2. If L₀ = {z}, Q_zz ≡ 1 modulo 𝔪 and F has characteristic 0, then B(Q) is free.

*Proof.* Modulo 𝔪 a letter of L₊ is moved only by the term j = 1. Write w = yx, where y is the longest initial part with letters in L₀. Modulo 𝔪, D_r(w) is the residue operator applied to y, times x, plus words with a longer initial part in L₀. So D_r modulo 𝔪 is triangular for the length of y, with the residue operators on the diagonal. Its determinant is a unit of 𝒪. For 1 use L₀ = ∅ and Proposition 2(2). For 2 the residue operator on zᵃ is multiplication by a. ∎

**Corollary 4 (central stages).** In the setting of Section 1 let all σ_a act trivially on V (for example σ_a = id). Then Ext^{>0}_Γ(X,X) = 0 if and only if m = 1, n₁ is odd and k has characteristic zero. For m ≥ 2 the kernels of the D_r have the series 1/((1 − Σ s_a)·H_B(s)) with H_B as in Proposition 2(4).

*Proof.* Here Q is the super matrix with g_a ≡ n_a − 1. By Proposition 2(4), B(Q) is free only if m = 1, g₁ = 0 and the characteristic is 0. Apply Theorem 1(2). ∎

With one variable s for all letters this gives the two series of Proposition 2(4) of the note of claim 84, and their versions in characteristic p, which were open there: for Q = 1 the series (1−s)^m/((1−ms)(1−s^p)^m), and for Q = −1 the series 1/((1−ms)(1+s)^m) in every characteristic.

## 4. A conditional statement in characteristic zero

**Corollary 5.** Let k = k₀(t) with k₀ of characteristic zero. In the setting of Section 1, diagonal case, let c₁ have odd degree with q_a1 = 1 for all a, and let q_ab be a positive power of t times a unit of k₀ for all a and all b ≥ 2. Then Ext^{>0}_Γ(X,X) = 0. If also Ext*_A(X,A) = 0, then X is an exceptional object of infinite grade over Γ.

*Proof.* Proposition 3(2) for the t-adic valuation, with L₀ = {1} and Q₁₁ = 1; then Theorem 1(2) and (4). ∎

By Theorem 7 below this is the shape that an input over a homogeneous algebra must have: one class of weight zero and odd degree, and the other classes in weights on which the twist acts by powers of t. A central stage cannot contract it (Corollary 4). I do not know an input.

## 5. No input over homogeneous algebras in characteristic p

In this section R = kQ/I, where I is an admissible ideal that is homogeneous for some positive integer weights of the arrows, and S is the simple module at a vertex. Assume Ext*_R(S,R) = 0 and that V = ⊕_{j>0} Extʲ_R(S,S) is finite-dimensional. Extending the field changes neither the hypotheses nor the dimensions of Ext groups, so let k be algebraically closed. G is the identity component of the group of algebra automorphisms of R, an algebraic group. It acts on Ext*_R(S,S), because a connected group fixes the isomorphism class of S.

**Lemma 6 (weight Euler law).** Let R = ⊕_{d≥0} R_d be a grading with R₀ a product of copies of k. Then for every e the Euler characteristic of the part of internal degree e of Ext*_R(S,S) is zero.

*Proof.* Let P_• be the minimal graded projective resolution of S; P_i is generated in degrees ≥ i. Let b_v(t) = Σ_{i,j} (−1)^i·(number of summands of P_i with top at the vertex v in degree j)·tʲ, a power series. For a graded module Y the complex Hom(P_•, Y⟨e⟩) of graded maps is finite, so the Euler characteristic of Ext*(S,Y) in internal degree e is the coefficient of t⁻ᵉ in Σ_v b_v(t)·(series of e_vY in t⁻¹). For Y = Re_w this is zero for all e. The matrix of the series of the e_vRe_w is a polynomial matrix in t⁻¹ with constant term the identity, so it is invertible over the Laurent series in t. So all b_v = 0. ∎

**Theorem 7.**

1. For every maximal torus T of G, the T-fixed part of k ⊕ V has Euler characteristic zero. So V contains a non-zero T-fixed class of odd degree.
2. Let k have characteristic p and let σ be an automorphism of R with S^σ ≅ S. Then there are a non-zero v ∈ V of odd degree and M ≥ 1 with σ^{M}(v) = v.
3. Let k have characteristic p, let V·V = 0, and let Γ be a stage as in Section 1 with (W1). If all σ_a are equal, then Ext^{>0}_Γ(S,S) ≠ 0. The same holds if the σ_a lie in one torus T of G and every c_a is a weight vector of T.
4. (Any characteristic.) If V is one-dimensional, its degree is odd, G acts trivially on it, and every automorphism σ with S^σ ≅ S acts on it by a root of unity. So a twisted stage contracts S if and only if k has characteristic zero and σ acts trivially on V.

*Proof.* 1. The arrow weights give a one-parameter subgroup λ₀ of G. Maximal tori of G are conjugate and one of them contains λ₀ (cited from memory, Borel, Linear algebraic groups). So T contains a conjugate λ of λ₀; its grading is the image of the given one under an automorphism, so it is as in Lemma 6. Let μ be any one-parameter subgroup of T. It commutes with λ, so it acts on the degree-zero part R₀ of λ, trivially because T is connected and R₀ is a product of copies of k. So for large N the grading of μ + Nλ is as in Lemma 6. The T-weights of k ⊕ V are finitely many; choose μ and N so that μ + Nλ separates them. Lemma 6 gives Euler characteristic zero for every T-weight. The weight 0 contains the identity, so it contains a class of odd degree.

2. Let H be the closure of the group generated by σ. It is commutative, so it is the product of its semisimple part H_s and its unipotent part H_u. In characteristic p a unipotent element has finite order, so H_u is finite. The identity component T₁ of H_s is a torus of finite index in H_s. So σ^M ∈ T₁ for some M ≥ 1. Let T be a maximal torus of G containing T₁ and v as in part 1.

3. For equal σ_a = σ the operator D_r does not depend on the basis: D_r(v₁⋯v_r) = Σ_j ±σ^{j−1}(v_j) ⊗ v₁⋯v̂_j⋯v_r for v_i ∈ V, with the letter of a class of odd degree in even degree, so with sign +1 between such letters. Take v and M as in part 2 and r = pM. Then D_r(v^{⊗r}) = (Σ_{j<pM} σʲ(v)) ⊗ v^{⊗(r−1)} = p·(Σ_{j<M} σʲ(v)) ⊗ v^{⊗(r−1)} = 0. In the second case a T-fixed class of odd degree is a combination of the c_a of weight 0 and odd degree, so there is such a c_a; then Q_aa = 1 and D_p(u_aᵖ) = 0. Apply Theorem 1(2).

4. By part 1 the line V has odd degree and every maximal torus acts trivially. The character of G on V is trivial on all unipotent elements and on all maximal tori, so it is trivial. An automorphism σ has a power in G. The last sentence is Theorem 5 of the note of claim 82 with ε = 1: the stage contracts if and only if 1 + q + ⋯ + q^{r−1} ≠ 0 for all r. ∎

Remarks.

- For pure boundary in place of infinite grade (bounded dual and zero tensor side), Lemma 6 is the application after Corollary 4.4 of the recurrence note, and Theorem 7 holds with the same proof. I have not rechecked that application.
- Part 3 does not cover automorphisms that do not commute, and it does not cover other coefficient bimodules.
- Reading. The class that the weight Euler law forces lies in weight zero. A torus cannot move it. So the only way to remove it by a twisted regular bimodule is the classical central way, which needs characteristic zero. The twists act only on the classes of non-zero weight, and there they can replace an infinite tower of central stages by one step (Corollary 5).

## 6. Example and machine check

**Family.** The base A_m and the algebras Γ_{m,ν} are as in Section 5 of the note of claim 84, but now ν is an m×m matrix: Γ_{m,ν} has loops l_{i,v} and relations (paths in the order of traversal)

    (a_i b_i)·a_v = a_v·l_{i,v},      b_v·(a_i b_i) = ν_{iv}·l_{i,v}·b_v,      (a_i b_i)(a_j b_j) = 0,      l_{i,v}·l_{j,v} = 0.

It is the stage of A_m with m classes of degree 2, where the automorphism of class i multiplies b_v by ν_{iv} (read off from the relations; the dimension (m+1)(1+3m+m²) is checked). So Q = −ν up to inversion of the entries, which does not change κ.

**Result.** dim Ext^d(S,S) over Γ_{m,ν} equals κ_d(−ν) + κ_{d−1}(−ν) for 1 ≤ d ≤ top, in all 2104 cases: all matrices over the units of 𝔽₂, 𝔽₃, 𝔽₅, 𝔽₇ for m = 2 and of 𝔽₂, 𝔽₃ for m = 3, and 22 matrices over ℚ. Examples over ℚ for m = 2, degrees 1 to 6:

| ν | Ext^1,…,Ext^6 of S |
|---|---|
| (2 3; 5 7), (2 4; 6 2), (−1 2; 3 −1), (3 9; 3 27) | 0, 0, 0, 0, 0, 0 |
| (1 1; 1 1), the central stage | 0, 3, 5, 11, 21, 43 |
| (1 2; 1/2 1) | 0, 3, 5, 11, 21, 43 |
| (1 1; 1 −1) | 0, 2, 4, 8, 16, 32 |
| (1 2; 1 2) | 0, 1, 2, 4, 8, 16 |

The third row shows Proposition 2(3): Q = −ν has Q₁₂Q₂₁ = 1 and behaves like the central stage. In the last row Q₁₁ = −1.

**Operator.** 2109 cases: the identity of Proposition 2(1) for every content, Proposition 2(2), (3), (4), Proposition 3 for the primes up to 11, and the 27-dimensional Nichols algebra for two letters and Q of order three. No mismatch. Script: [`verify_nichols_stage_law.py`](../../../experiments/auslander-reiten-counterexample/verify_nichols_stage_law.py); details in the [results record](../../../results/auslander-reiten-counterexample/nichols-stage-law.md).

These are checks in finite ranges. They do not prove the theorems. No stage with a class of degree three or more was computed, so the sign for mixed parities is not machine-checked. Theorem 7 has no machine check; no input of infinite grade is known.

## Open points

1. Is there, in characteristic zero, a homogeneous algebra with a vertex simple of infinite grade whose self-extensions form a wedge with twisted classes as in Corollary 5?
2. In characteristic p: non-homogeneous bases, automorphisms that do not commute, and coefficient bimodules that are not twisted regular. Theorem 7 says nothing there.
3. Write the homotopy for (∗) with its sign, or check one stage with classes of degrees two and three by a dg computation.
4. For matrices over ℚ such as (1 2 2; 1 2 2; 1 2 −2) the Nichols algebra is free in the tested range, but Proposition 3 does not apply (the residue field has positive characteristic). Is it free?
