# Module-local stages attach a free cell, and twisted stages replace integers by q-integers

Date: 2026-12-10T12:16:29+09:00
Agent: Claude Fable 5.2 (Claude Code session)
Status: proved/agent. Not independently audited, not owner-checked. Examples machine-checked over ℚ and over prime fields (Section 8). Standard facts that I did not verify through `docs/LITERATURE.md` are marked "cited from memory".

This note answers [ARC-Q03](../QUESTIONS.md#arc-q03) item 5 and gives a partial answer to the open part of item 2. It also has a conditional statement about [ARC-Q09](../QUESTIONS.md#arc-q09).

The question (item 5): when a class c ∈ Extⁿ_A(X,X) does not lift to HHⁿ(A,A), can a stage still be built from the module alone, and can End_k(A) be avoided?

Answers.

1. Yes, the stage always exists. Every class c is a Hochschild class with coefficients in the bimodule End_k(X). Its stage needs no class in HHⁿ(A,A) and no End_k(A). For n = 2 it is an ordinary square-zero extension of dimension dim A + (dim X)². For n = 3 it is the derived quotient of an ordinary algebra with the quiver of A and one more vertex (Proposition 2).
2. But this stage attaches a free cell, not a polynomial one. Self-extensions over it are the free product E⟨u⟩ with du = c, where E = REnd_A(X) (Theorem 1). Each such stage changes dim Tor^E(k,k) by exactly one (Theorem 3). So it contracts the pair only when E is the free algebra on c, and no finite tower of such stages contracts a pair with finite-dimensional simply connected self-extensions. For a sphere the result has Poincaré series (1+t^{2n−1})/(1−t^{3n−2}).
3. Between End_k(X) and A there are other coefficient bimodules N. A stage with coefficients N has a polynomial fibre when N⊗ᴸ_A X ≅ X (Theorems 4 and 5). For a twisted regular bimodule N = A_σ the integers i in d(uⁱ) = i·c·uⁱ⁻¹ become q-integers [i]_{±q}, where σ acts on c by q. So a central lift is not needed: a twisted lift is enough, and the condition for contraction changes with q.
4. Two consequences of 3. An even class with σ(c) = −c is contracted by one twisted stage in characteristic zero (the central even stage never contracts). In characteristic p a twisted stage contracts when ±q has infinite multiplicative order; this cannot happen over a field algebraic over 𝔽_p. Corollary 7 turns this into a conditional construction of a Type II witness. I do not know an input that satisfies its hypotheses.

Overlap with earlier records. The central stage (N = A) is in [the cubic removal note](2026-12-05-205146-removing-a-cubic-from-ordinary-and-singular-self-extensions.md) (claim 38), [the transgression note](2026-12-06-113456-divided-powers-and-hochschild-transgression-in-positive-characteristic.md) (claim 41) and [my note on odd stages](2026-12-10-075604-odd-hochschild-stages-keep-infinite-self-extensions-infinite-in-characteristic-zero.md) (claim 76). [The fibration note](2026-12-06-004321-the-third-step-as-a-fibration-and-the-general-parts-of-the-arc-mechanism.md), Section 4, has the one-vertex realization of the central stage and the remark that a smaller faithful module can replace End_k(T). The split case of Theorem 4 for n = 2 is Proposition 3.1 of [the recurrence note](2026-12-06-165933-recurrence-flows-and-filtrations-behind-both-kinds-of-arc-witness.md). Claim 69 gives a cubic outside the image of HH³. Claims 40, 45 and 74 use an element q of infinite order to build circle modules; there q twists a triangular algebra, not a stage. New here: the stage with coefficients End_k(X) and its free product formula, its ordinary realization, the Tor count and the non-contraction result, the first differential for a general coefficient bimodule, the q-integer law for twisted stages with its sign for even n, and the dual of a twisted stage. I searched the claim catalog and the notes of this thread by keyword (free product, coproduct, cell attachment, derived quotient, twisted bimodule, twisted derivation, root of unity, End_k(X) coefficients) on 2026-12-10. I did not read all notes.

## 1. Setting

k is any field. A is a finite-dimensional k-algebra. Modules are finite-dimensional left modules, D = Hom_k(−,k). For a module X put

    E = C*(A, End_k(X)),

the Hochschild cochain complex with the cup product. It is a dg algebra with H*(E) = Ext*_A(X,X); it is a model of REnd_A(X). More generally C*(A, Hom_k(X,Y)) computes RHom_A(X,Y), and HHⁿ(A, Hom_k(X,Y)) = Extⁿ_A(X,Y).

**Stages.** Let N be a finite-dimensional A-bimodule, n ≥ 2, and η: A^{⊗n} → N a normalized Hochschild cocycle. The stage is

    Γ = Γ(η) = A ⊕ N[n−2],

an A∞-algebra with m₂ the product of A together with the two actions of A on N (and N·N = 0), with m_n = η on A^{⊗n}, and with no other operations. The A∞ relations are the associativity of A, the bimodule axioms and the cocycle condition. For n = 2 this is the ordinary square-zero extension A ⋉_η N with product (a,ν)(a′,ν′) = (aa′, aν′ + νa′ + η(a,a′)). Up to A∞-isomorphism Γ depends only on the class of η in HHⁿ(A,N). The projection Γ → A is a strict morphism, so A-modules are Γ-modules.

For A-modules X, Y the complex RHom_Γ(X,Y) is computed by the Hochschild cochains

    C*(Γ, Hom_k(X,Y)) = ∏_j Hom_k(Γ[1]^{⊗j}, Hom_k(X,Y)),

with the differential induced by m₂ and m_n and with the cup product when X = Y. (This is the standard description of morphisms of A∞-modules, cited from memory from Lefèvre-Hasegawa's thesis; for n = 2 it is the usual bar description of Ext over an ordinary algebra.)

Two cases are known. N = A is the central stage of claims 38, 41 and 76. The new case here is

    N = End_k(X) = X ⊗_k DX,   c ∈ HHⁿ(A, End_k(X)) = Extⁿ_A(X,X).

I call Γ_c = Γ(c̃), for a normalized cocycle c̃ representing c, the **module-local stage** of c. It is defined for every class c. No lifting problem occurs.

**Free adjunction.** For a dg algebra E and a cocycle z of degree n, E⟨u; du = z⟩ is the free product of E with k⟨u⟩, |u| = n−1, with differential extended by du = z. As a graded space it is ⊕_{i≥0} E ⊗ (u⊗E)^{⊗i}. It is the homotopy pushout of k ← k⟨z⟩ → E, and its quasi-isomorphism type depends only on the quasi-isomorphism type of E and the class of z (filter by the number of letters u).

## 2. The module-local stage is a free cell attachment

**Theorem 1.** Let c̃ ∈ Cⁿ(A, End_k(X)) be a normalized cocycle, n ≥ 2. There is an isomorphism of dg algebras

    C*(Γ_c, End_k(X)) ≅ E⟨u; du = c̃⟩,      E = C*(A, End_k(X)),   |u| = n−1.

Hence RHom_{Γ_c}(X,X) ≃ REnd_A(X)⟨u; du = c⟩. For every A-module Y, as right dg modules over this algebra,

    C*(Γ_c, Hom_k(X,Y)) ≅ C*(A, Hom_k(X,Y)) ⊗_E E⟨u; du = c̃⟩.

So Ext*_{Γ_c}(X,X) is obtained from REnd_A(X) by freely adjoining one generator that kills c. For c = 0 the Poincaré series P′ of Ext*_{Γ_c}(X,X) and P of Ext*_A(X,X) satisfy 1/P′ = 1/P − t^{n−1}.

*Proof.* Write 𝔈 = End_k(X) and T = T(A[1]). A word in Γ[1] has letters from A[1] and from N[n−1] = 𝔈[n−1]. Let C^{(i)} be the cochains supported on words with exactly i letters from N. In a fixed cohomological degree only finitely many i occur, because a cochain in C^{(i)} has degree at least i(n−1). So C*(Γ_c,𝔈) = ⊕_i C^{(i)}.

C^{(0)} is the image of inflation, a dg subalgebra equal to E. Let U be the cochain that is the identity N → 𝔈 on words of length one in N and zero on all other words. It has degree n−1. Its differential has two parts. The part from m₂ vanishes: on (a,ν) it is a·U(ν) − U(aν) = 0, on (ν,a) likewise, and on (ν,ν′) it is zero because N acts on 𝔈 by zero and N·N = 0. The part from m_n is ±U∘c̃ = ±c̃. So dU = ±c̃ and, after rescaling u by a sign, u ↦ U defines a morphism of dg algebras

    Θ: E⟨u; du = c̃⟩ → C*(Γ_c, 𝔈).

On a word w₀ν₁w₁⋯ν_iw_i with w_j ∈ T, ν_j ∈ N, the cup product gives

    Θ(e₀ue₁u⋯ue_i)(w₀ν₁w₁⋯ν_iw_i) = ± e₀(w₀)·ν₁·e₁(w₁)·ν₂⋯ν_i·e_i(w_i).

So Θ maps E⊗(uE)^{⊗i} to C^{(i)}. This map is bijective: for the matrix algebra 𝔈 the map 𝔈^{⊗(i+1)} → Hom_k(𝔈^{⊗i}, 𝔈), m₀⊗⋯⊗m_i ↦ (ν₁,…,ν_i ↦ m₀ν₁m₁⋯ν_im_i), is an isomorphism (for i = 1 it is 𝔈⊗𝔈ᵒᵖ ≅ End_k(𝔈); the general case follows by induction), and all word spaces are finite-dimensional. Hence Θ is an isomorphism. The statement for Y is proved in the same way with e₀ ∈ C*(A, Hom_k(X,Y)); it uses that Hom_k(X,Y)⊗𝔈^{⊗i} → Hom_k(𝔈^{⊗i}, Hom_k(X,Y)) is an isomorphism. For c = 0 the algebra is the free product of E and k[u], and the series of a free product satisfies 1/P′ = 1/P_E + 1/P_{k[u]} − 1. ∎

The proof uses only that End_k(X) is a matrix algebra. It holds for a bounded complex X as well.

## 3. Ordinary realizations

**Proposition 2.** Let c ∈ Extⁿ_A(X,X).

1. (n = 2.) Γ_c is the ordinary algebra A ⋉_c End_k(X) of dimension dim A + (dim X)².
2. (n = 3.) Let I ⊇ X be a module such that c maps to zero in Ext³_A(X,I); the injective hull is such a module. Put Z = I/X, let c′ ∈ Ext²_A(X,Z) be a preimage of c, J = Z ⊗_k DX, and A′ = A ⋉_{c′} J (here HH²(A,J) = Ext²_A(X,Z)). Put

       L = [ A′  I  ]
           [ DX  k  ],

   where A′ acts on I and on DX through A, the product I ⊗ DX → J ⊂ A′ is the quotient map, and the product DX ⊗ I → k is zero. Then L is an associative algebra of dimension

       dim A + dim X·dim Z + dim I + dim X + 1.

   X is an L-module, and RHom_L(Y,Y′) ≃ RHom_{Γ_c}(Y,Y′) for all A-modules Y, Y′. In particular Ext*_L(X,X) ≅ H*(REnd_A(X)⟨u; du = c⟩) with |u| = 2.
3. The quiver of L is the quiver of A together with one vertex ω, one arrow for each simple summand of the top of I, and one arrow for each simple summand of the socle of X. So no relation between A and End_k(A) or HH³(A,A) is used.

*Proof.* 1 is the definition. For 2: associativity needs only (vw)v′ = v(wv′) and (wv)w′ = w(vw′) for v, v′ ∈ I, w, w′ ∈ DX. Both sides vanish, because J acts by zero on I and on DX and because DX·I = 0. Let q be the idempotent of the new vertex. The derived quotient of L by q is the dg algebra obtained by adjoining h ∈ qLq of degree −1 with dh = q; its derived category is the full subcategory of D(L) of objects M with qM acyclic, and this embedding is fully faithful (cited from memory: Kalck–Yang, Braun–Chuang–Lazarev). Because qLq = k and DX·I = 0, the corner at 1−q of this dg algebra is quasi-isomorphic to its dg subalgebra

    G = ( I ⊗ DX → A′ )     in degrees −1, 0,

with (I⊗DX)² = 0. (The words with hʲ, j ≥ 2, form an acyclic complex.) H⁰(G) = A′/J = A and H⁻¹(G) = ker(I⊗DX → J) = X⊗DX = End_k(X). A dg algebra in degrees −1, 0 has a minimal model with m₂ and m₃ only, and the class of m₃ in HH³(A, End_k(X)) is the image of the class c′ of A′ under the connecting map of 0 → X⊗DX → I⊗DX → J → 0. Under HH*(A, V⊗DX) = Ext*_A(X,V) this is the connecting map Ext²_A(X,Z) → Ext³_A(X,X), so the class is c. Hence G ≃ Γ_c and the claim follows. For 3: rad L = rad A ⊕ J ⊕ I ⊕ DX and rad²L contains J = I·DX, rad(I) and rad(DX). ∎

**Remarks.**

- For the central stage the realization of claim 38 has dimension (dim T+1)². The module-local stage of a simple X with injective hull I has dimension dim A + dim I/X + dim I + 2.
- For n > 3 the same recipe with a truncated injective resolution I⁰ → ⋯ → I^{n−3} in place of I gives a finite-dimensional dg algebra in nonpositive degrees. I did not write this out.
- The central and the twisted stage (Section 6) need an embedding of A or A_σ into a bimodule V ⊗_k W with Ext^{2,3}_A(DW,V) = 0. A faithful module F with F^σ ≅ F and Ext²_A(F,F) = Ext³_A(F,F) = 0 gives one, with V = F and W = DF. For σ = 1 this is the remark in Section 4 of the fibration note.

**Examples** (all machine-checked, Section 8; paths are written in the order of traversal).

- A = k(a:1→2, b:2→1)/(ab), X = S₁ the simple with Ext*_A = k ⊕ k[−2]. The module-local stage of the class in degree 2 is the 6-dimensional algebra k(a,b)/(aba, bab).
- A = the oriented 3-cycle a:1→2, b:2→3, c:3→1 with relations ab, bc (dimension 7, global dimension 3), X = S₁ with Ext*_A = k ⊕ k[−3]. Here I = (3,1), Z = S₃, and L is the 12-dimensional algebra with two more arrows r:1→ω, p:ω→3 and relations bc, cr, pca, rp − ab.
- The same cycle with all paths of length two zero (dimension 6), X = S₁ with Ext*_A = k[c], |c| = 3: L is the 11-dimensional algebra with relations bc, ca, cr, rp − ab.

## 4. What a free cell does

Assume from now on that End_A(X) = k. Then E has H⁰ = k and no negative cohomology, and it has a quasi-isomorphic augmented model with E⁰ = k and E^{<0} = 0 (cited from memory). Call E **simply connected** if also Ext¹_A(X,X) = 0; this is forced for a contraction by Law 1 of ARC-Q03. Tor^E(k,k) is the cohomology of the bar construction. Each c ∈ Hⁿ(E), n ≥ 1, has a bar class [c] ∈ Tor^E(k,k) of degree n−1; it vanishes exactly when c is decomposable in the A∞ sense (a sum of products and Massey products).

**Theorem 3.** Let E be an augmented dg algebra, c a cocycle of degree n ≥ 2 in the augmentation ideal, and E′ = E⟨u; du = c⟩.

1. There is an exact triangle of complexes

       k[1−n] → k ⊗ᴸ_E k → k ⊗ᴸ_{E′} k → k[2−n],

   whose first map sends 1 to [c]. So Tor^{E′}(k,k) is Tor^E(k,k) with the class [c] removed if [c] ≠ 0, and Tor^E(k,k) with one new class of degree n−2 if [c] = 0. If the dimensions are finite, they differ by exactly one.
2. If E is simply connected, then E′ ≃ k if and only if E is quasi-isomorphic to the free algebra k⟨c⟩ on one generator of degree n. In that case Ext*_A(X,X) = k[c] with all powers of c nonzero.
3. If E is simply connected and 1 < dim H*(E) < ∞, then Tor^E(k,k) is infinite-dimensional.
4. (Towers.) Let E = E₀, E₁, …, E_r with E_{i+1} = E_i⟨u_i; du_i = c_i⟩, |c_i| ≥ 2. If E_r ≃ k, then dim Tor^E(k,k) ≤ r+1. If E is simply connected, a tower ending in k exists if and only if Tor^E(k,k) is finite-dimensional, and the least length is dim Tor^E(k,k) − 1. In particular there is none when 1 < dim H*(E) < ∞.

*Proof.* 1. As a left E-module E′ = ⊕_i E⊗(uE)^{⊗i} is semifree (filter by the number of letters u). So k⊗ᴸ_E E′ = k⊗_E E′ = k ⊕ uE′ as a graded right E′-module. In it d(u) = 1⊗c = 0, because c lies in the augmentation ideal. So uE′ is a free dg submodule of rank one on a generator of degree n−1, with quotient k. This gives a triangle E′[1−n] → k⊗ᴸ_E E′ → k of right E′-modules. Apply −⊗ᴸ_{E′}k. For the first map: in a semifree resolution K of k over E′ with a lift 1̃ of 1, d(u1̃) = c1̃ = d([c]1̃) with [c]1̃ in the bar resolution over E, so u1̃ − [c]1̃ is a cycle that maps to zero in k, hence a boundary; so 1⊗u1̃ and the bar class [c] agree in k⊗ᴸ_E k.

3. Take a model with E⁰ = k, E¹ = 0, E^{<0} = 0. Let N ≥ 2 be the top degree of H*(E). A perfect dg module M has a finite minimal semifree model E⊗V, with d(V) ⊂ E^{≥2}⊗V (minimal models over such E are standard; cited from memory). Let a and b be the lowest and highest degree of V. The generator of degree a is a cycle and not a boundary. In the spectral sequence of the filtration by the degree of V, with first page H*(E)⊗V, the class of top degree N+b neither supports nor receives a differential. So M has cohomology in degrees a and N+b, and N+b > a. Hence k is not perfect. If Tor^E(k,k) were finite-dimensional, the minimal semifree resolution of k would be finite and k would be perfect.

2. If E′ ≃ k, then Tor^{E′}(k,k) = k, so by 1 Tor^E(k,k) = k ⊕ k[c]. A simply connected E is quasi-isomorphic to the cobar construction of the A∞-coalgebra Tor^E(k,k). A coalgebra k ⊕ kx with |x| = n−1 ≥ 1 has no nonzero reduced operations for degree reasons, so E ≃ k⟨c⟩. Conversely k⟨c,u⟩ with du = c is acyclic in positive degrees.

4. The first statement follows from 1. Let E be simply connected with dim Tor^E(k,k) = r+1. Then E ≃ (T(V),d) with V of dimension r in degrees ≥ 2 and d(V) ⊂ T^{≥2}(V). A generator v of lowest degree is a cycle with [v] ≠ 0. Adjoining u with du = v gives an algebra quasi-isomorphic to T(V/kv) with the induced differential, again of this form. After r steps the algebra is k. The last statement follows from 3. ∎

**Corollary 3.1 (no finite tower of module-local stages contracts a finite pair).** Let (A,X) have End_A(X) = k, Ext¹_A(X,X) = 0 and 1 < dim Ext*_A(X,X) < ∞. Then no finite sequence of module-local stages of degree 2 and 3, realized as in Proposition 2 by ordinary algebras L₁, L₂, …, gives Ext^{>0}_{L_r}(X,X) = 0.

This follows from Theorem 1, Proposition 2 and Theorem 3(4). The same holds for stages of any degree once Theorem 1 is extended to dg algebras A in nonpositive degrees; the proof is the same, but I did not write it out.

**Example 3.2 (a sphere).** Let Ext*_A(X,X) = k ⊕ kc with |c| = n ≥ 2. Then over every field

    Ext*_{Γ_c}(X,X) ≅ Λ(α) ⊗ k[β]     as graded spaces,   |α| = 2n−1,   |β| = 3n−2.

Its Poincaré series is (1+t^{2n−1})/(1−t^{3n−2}). For n = 3 the classes are in degrees 0, 5, 7, 12, 14, 19, 21, …. This is the Ext algebra of the cusp k[s², s³].

*Proof.* E is formal, E = Λ(c), and R = RHom_E(k,k) = k[s] with s dual to [c]. Everything is graded by weight with c and u in weight one. By Theorem 3(1) the restriction map R′ = RHom_{E′}(k,k) → R is injective on cohomology with cokernel spanned by s. So H*(R′) is a graded subalgebra of k[s] of codimension one that misses s; it is k[s², s³]. The class sᵐ has degree (1−n)m and weight m. All cohomology of R′ lies on this line, so its minimal A∞ structure, which preserves the weight, has only m₂. So R′ is formal, E′ ≃ RHom_{k[s²,s³]}(k,k), and the series follows from the Tate resolution of k over the hypersurface k[a,b]/(a³−b²). ∎

**Example 3.3.** For Ext*_A(X,X) = k[c] with cʲ ≠ 0 for all j, Ext*_{Γ_c}(X,X) = k. For the formal algebra k[c₁,c₂] on two even classes Tor is an exterior algebra of dimension 4, so three free cells are needed. For A = k[x]/(xᵐ), m ≥ 2, and X = k, the module-local stage of the generator of Ext² is k[x]/(x^{m+1}); the class is decomposable in the A∞ sense and Tor grows from dimension m to m+1.

So the module-local stage trades the Postnikov picture for its Koszul dual: a central stage removes one generator of "homotopy", a module-local stage removes one generator of Tor^E(k,k), the "homology of the loop space". For a finite simply connected pair that homology is infinite.

## 5. A general coefficient bimodule

**Theorem 4.** Let N be a finite-dimensional A-bimodule, η ∈ HHⁿ(A,N) with n ≥ 2, Γ = Γ(η), and X, Y A-modules. Write NⁱX for the i-fold derived tensor product N⊗ᴸ_A ⋯ ⊗ᴸ_A N ⊗ᴸ_A X and η_Z: Z → N⊗ᴸ_A Z[n] for the natural map given by η. Then C*(Γ, Hom_k(X,Y)) = ⊕_{i≥0} C^{(i)} with differential d₀ + d₁, where d₀ preserves i, d₁ lowers i by one, and (C^{(i)}, d₀) computes RHom_A(NⁱX, Y)[−i(n−1)]. So there is a spectral sequence, finite in each degree,

    E₁ = ⊕_{i≥0} Ext^{*−i(n−1)}_A(NⁱX, Y)  ⟹  Ext*_Γ(X,Y),

    d₁(f) = ± Σ_{j=0}^{i−1} (−1)^{j(n−1)} f ∘ Nʲ(η_{N^{i−1−j}X})      for f on NⁱX.

*Proof.* As in Theorem 1, let C^{(i)} be the cochains on words with i letters from N. Then C^{(i)} = Hom_A(B_i, Y), where B_i = A⊗T⊗N⊗T⊗⋯⊗N⊗T⊗X is the iterated bar resolution, a complex of free A-modules that computes NⁱX. The part of the differential coming from m₂ is d₀. The part coming from m_n replaces n consecutive letters of A by one letter of N; it is d₁. The sign (−1)^{j(n−1)} is the Koszul sign for moving the operation of odd degree past j letters of N[n−1], each of degree 1−n; the letters of A[1] passed on the way give the signs of the cup product. ∎

**Corollary 4.1.**

1. For m ≤ 2n−2 the kernel of inflation Extᵐ_A(X,Y) → Extᵐ_Γ(X,Y) is { g∘η_X : g ∈ Ext^{m−n}_A(N⊗ᴸ_A X, Y) }. In particular a class c ∈ Extⁿ_A(X,X) dies over Γ exactly when c = g∘η_X for some g: N⊗ᴸ_A X → X in D(A).
2. For η = 0: Extᵐ_Γ(X,Y) = ⊕_i Ext^{m−i(n−1)}_A(NⁱX, Y). For n = 2 this is Proposition 3.1 of the recurrence note.
3. For N = End_k(X): N⊗ᴸ_A X = X ⊗_k D(E), and the first page is the graded space of E⟨u⟩, as in Theorem 1.

*Proof of 1.* The differentials d_r into filtration 0 and total degree m start at Ext^{m−1−r(n−1)}_A(NʳX,Y), which is zero for r ≥ 2 when m ≤ 2n−2. ∎

So a stage has a polynomial fibre, with first page Ext*_A(X,Y) ⊗ k[u], when N fixes X. This is the next section.

## 6. Twisted stages

Let N and η be as in Theorem 4 and assume an isomorphism φ: N⊗ᴸ_A X → X in D(A). The main example is N = A_σ, the regular bimodule with right action twisted by an automorphism σ of A, and a module X with X^σ ≅ X. Put

    c = φ∘η_X ∈ Extⁿ_A(X,X),      σ(e) = φ∘(N⊗ᴸe)∘φ⁻¹   for e ∈ Ext*_A(X,X).

σ is an automorphism of the graded algebra Ext*_A(X,X). Naturality of η gives c·e = ±σ(e)·c, so c is central up to σ. For N = A it is central.

**Theorem 5.** Put ε = (−1)^{n−1} and [i]_x = 1 + x + ⋯ + x^{i−1}.

1. The first page of Theorem 4 for Y = X is Ext*_A(X,X)·uⁱ, i ≥ 0, with |u| = n−1, and

       d₁(e·uⁱ) = ± e·( Σ_{j=0}^{i−1} εʲσʲ(c) )·uⁱ⁻¹.

2. Let Ext*_A(X,X) = k ⊕ kc, so σ(c) = qc with q ∈ k^×. Let r be the least i ≥ 2 with [i]_{εq} = 0, and r = ∞ if there is none. Then

       Ext*_Γ(X,X) = k                                  if r = ∞,
       Ext*_Γ(X,X) ≅ k[uʳ] ⊗ Λ(c·uʳ⁻¹)  as graded spaces   if r < ∞,

   with |uʳ| = r(n−1) and |c·uʳ⁻¹| = r(n−1)+1.
3. So X is contracted by the stage exactly in these cases. For n odd: q = 1 in characteristic zero, or q of infinite order. For n even: q = −1 in characteristic zero, or −q of infinite order. Over a field algebraic over 𝔽_p it is never contracted.

*Proof.* Let φ_i = φ∘N(φ)∘⋯∘N^{i−1}(φ): NⁱX → X, so φ_i = φ_j∘Nʲ(φ_{i−j}) and φ_{m+1} = φ∘N(φ_m). Identify Ext*_A(NⁱX,X) with Ext*_A(X,X)·uⁱ by e·uⁱ = e∘φ_i. Naturality of η gives η_X∘φ_m = N(φ_m)∘η_{NᵐX}, hence φ_{m+1}∘η_{NᵐX}∘φ_m⁻¹ = φ∘η_X = c. So

    φ_i ∘ Nʲ(η_{N^{i−1−j}X}) ∘ φ_{i−1}⁻¹ = φ_j ∘ Nʲ( φ_{i−j} η_{N^{i−1−j}X} φ_{i−1−j}⁻¹ ) ∘ φ_j⁻¹ = σʲ(c).

With Theorem 4 this is 1. For 2: d₁(uⁱ) = ±[i]_{εq}·c·uⁱ⁻¹ and d₁(c·uⁱ) = 0 because Ext^{2n}_A(X,X) = 0. If all [i]_{εq} are nonzero, the second page is k. Otherwise let r be the least index with [r]_{εq} = 0; then [i]_{εq} = 0 exactly for r | i, and the second page is spanned by u^{jr} and c·u^{jr−1}. A differential d_s lowers the number of letters u by s and raises the degree by one. From u^{jr} it could only hit c·u^{jr−1}, which needs s = 1, and from c·u^{jr−1} there is no target. So the sequence stops. 3 follows: [i]_x ≠ 0 for all i ≥ 2 exactly when x = 1 in characteristic zero or x is not a root of unity. ∎

Known cases. For N = A, q = 1, n odd this is the contraction of an odd class in characteristic zero (claims 38, 68) and the answer k[uᵖ]⊗Λ(c·u^{p−1}) in characteristic p (claim 41). For N = A, q = 1, n even it gives r = 2 in every characteristic, that is k[u²]⊗Λ(cu), the formula in ARC-Q03 item 2 and the example of claim 76. The new cases are q ≠ 1.

**Proposition 6 (the dual).** Assume in addition that N⊗ᴸ_A − is an equivalence on D(A), for instance N = A_σ. Then inflation and the inclusion N[n−2] → Γ give a quasi-isomorphism of complexes of right Γ-modules

    RHom_A(X,N)[n−2] → RHom_Γ(X,Γ),

where Γ acts on the left side through A. So Extʲ_Γ(X,Γ) ≅ Ext^{j+n−2}_A(X,N), and the dual of X over Γ is bounded when it is bounded over A. If moreover RHom_A(X,A)⊗ᴸ_A X = 0, then RHom_Γ(X,Γ)⊗ᴸ_Γ X = 0.

*Proof.* Γ is an extension of the left modules A by N[n−2]. Its class θ ∈ Ext^{n−1}_Γ(A,N) is represented by the cochain with two parts: Θ₁, the identity of N in filtration one (it comes from the action of N on A inside Γ), and Θ₀, given by η in filtration zero. So RHom_Γ(X,Γ) is the complex ⊕_i C^{(i)}(X,A) ⊕ ⊕_i C^{(i)}(X,N)[n−2] of Theorem 4 with the additional differentials Θ₁∪ from C^{(i)}(X,A) to C^{(i+1)}(X,N) and Θ₀∪ from C^{(i)}(X,A) to C^{(i)}(X,N). Give C^{(i)}(X,A) weight i+1 and C^{(i)}(X,N) weight i. The differential preserves or lowers the weight. The part of weight 0 is the subcomplex C^{(0)}(X,N)[n−2], that is RHom_A(X,N)[n−2]. For p ≥ 1 the graded piece of weight p is the cone of Θ₁∪: RHom_A(N^{p−1}X, A) → RHom_A(NᵖX, N), which is the map induced by N⊗ᴸ_A −, an isomorphism. So the inclusion of the part of weight 0 is a quasi-isomorphism; it is the stated map and it is right Γ-linear. For the last claim, D(RHom_Γ(X,Γ)⊗ᴸ_Γ X) = RHom_Γ(X, D RHom_A(X,N))[2−n], and by Theorem 4 this has a filtration with pieces RHom_A(NⁱX, D RHom_A(X,N)) = D(RHom_A(X,N)⊗ᴸ_A NⁱX). Since N is invertible, RHom_A(X,N) = RHom_A(X,A)⊗ᴸ_A N, so the piece is D(RHom_A(X,A)⊗ᴸ_A N^{i+1}X) ≅ D(RHom_A(X,A)⊗ᴸ_A X) = 0. ∎

**Corollary 7 (a conditional Type II witness, n = 2).** Let σ be an automorphism of A, η ∈ HH²(A, A_σ), and X an A-module with X^σ ≅ X such that

1. Ext*_A(X,X) = k ⊕ kc with |c| = 2 and c = φ∘η_X;
2. σ(c) = qc with [i]_{−q} ≠ 0 for all i ≥ 2 (q = −1 in characteristic zero, or −q of infinite order);
3. Ext^j_A(X,A) = 0 for j ≫ 0 and RHom_A(X,A)⊗ᴸ_A X = 0.

Then over the ordinary algebra Γ = A ⋉_η A_σ of dimension 2·dim A: End_Γ(X) = k, Ext^{>0}_Γ(X,X) = 0, Ext^j_Γ(X,Γ) = 0 for j ≫ 0 and RHom_Γ(X,Γ)⊗ᴸ_Γ X = 0. So X is not perfect over Γ and its singular self-maps are k. A high syzygy M of X is then an ARC witness whose singular self-maps are k; this is the Type II condition of ARC-Q09 in its singularity-category form.

*Proof.* Theorem 5 and Proposition 6. The singular self-maps are the cone of RHom_Γ(X,Γ)⊗ᴸ_Γ X → RHom_Γ(X,X), which is k. ∎

I do not know a pair that satisfies 1–3. Condition 3 says that (A,X) is a pure-boundary two-sphere. The recorded pure-boundary spheres are joins of circle modules (claims 37–40, 45, 68). There the circle classes are values of degree-preserving derivations, so the grading automorphisms that fix X act trivially on the sphere class; I found no automorphism with q ≠ 1 on them.

**Example 6.1 (two families, machine-checked).** Paths in the order of traversal.

- T1. A = k(a:1→2, b:2→1)/(ab), the 5-dimensional algebra of claim 76, S = S₁ its two-sphere simple. For ν ∈ k^× let Γ_ν = k(a, b, c:2→2)/((ab)², c², aba − ac, bab − ν·cb), of dimension 10. It is A ⋉ A_σ for the automorphism σ that multiplies b by ν, with the class that makes ab nonzero. For ν = 1 it is the central stage of claim 76.
- T2. A = the oriented 3-cycle with the single relation abc (dimension 12), S = S₁. Γ_ν has two loops l at 2, m at 3 and relations (abc)², l², m², abca − al, lb − bm, mc − ν·cabc; dimension 24.

In both families σ acts on the class of degree 2 by ν or ν⁻¹, so r is the least i ≥ 2 with [i]_{−ν} = 0. The computed Ext*_{Γ_ν}(S,S) is k[uʳ]⊗Λ(cuʳ⁻¹) with |u| = 1 for every ν ∈ 𝔽_p^×, p ≤ 13, and it is k (in the tested range) for ν = −1, ±2, ±3, ±1/2 over ℚ. Also Ext^j_{Γ_ν}(S,Γ_ν) has the dimensions of Ext^j_A(S,A), as in Proposition 6.

These pairs are not pure boundary: A has finite global dimension, so RHom_A(S,A)⊗ᴸ_A S = REnd_A(S) ≠ 0. Over ℚ with ν = −1 the simple S of the 10-dimensional algebra Γ_{−1} has infinite projective dimension, Ext^{>0}(S,S) = 0 and Ext^j(S,Γ) = k only for j = 2. Its singular self-maps are k ⊕ k[−1]: the third syzygy M (dimension 3) has Ext¹(M,M) = k and Ext^j(M, M⊕Γ) = 0 for 2 ≤ j ≤ 8 (and Ext¹(M,Γ) = 0). So it is a circle in the singularity category and not an ARC witness. This agrees with Corollary 7: the interior RHom(S,Γ)⊗ᴸS is k[−2], not zero.

## 7. Answers

**ARC-Q03 item 5.**

- "Can P(A,X) still be built module-locally?" The stage can: with coefficients End_k(X) it exists for every class (Theorem 1, Proposition 2). But it is a free cell. It contracts only a pair whose self-extension algebra is free on the class, and finite towers of such stages contract exactly the pairs with finite-dimensional Tor^E(k,k) (Theorem 3). For a pair with finite-dimensional simply connected self-extensions the answer is no (Corollary 3.1).
- A polynomial fibre needs a coefficient bimodule N with N⊗ᴸ_A X ≅ X and a class in HHⁿ(A,N) that restricts to c. Then c is central up to the induced automorphism σ, and the stage contracts exactly under the q-integer condition of Theorem 5. So the lift to HHⁿ(A,A) can be replaced by a lift to HHⁿ(A,A_σ), with a different arithmetic.
- "Can End_k(A) be replaced by a quiver-preserving bimodule resolution?" For the module-local stage, yes: L of Proposition 2 has the quiver of A and one more vertex, and uses only the injective hull of X. For the central and twisted stages any faithful module F with F^σ ≅ F and Ext²_A(F,F) = Ext³_A(F,F) = 0 can replace A.
- Still open: whether the cubic of claim 69, which is outside the image of HH³(A,A), lifts to HH³(A,N) for some bimodule N that fixes the module.

**ARC-Q03 item 2 (even classes).** The central stage of an even class leaves k[u²]⊗Λ(cu) in every characteristic (r = 2). A twisted stage with σ(c) = −c has first differential d(uⁱ) = i·c·uⁱ⁻¹ and contracts the class in one step in characteristic zero (Theorem 5, Example 6.1 with ν = −1). The dual stays bounded and an empty interior stays empty (Proposition 6). What is missing is a pure-boundary even sphere that carries such a class.

**ARC-Q09.** For a central class the obstruction in characteristic p is the integer p in d(uᵖ) = p·c·u^{p−1} (claim 41). For a twisted class it is the q-integer [r]_{±q}. So over a field with an element of infinite order the obstruction is tied to central classes, and Corollary 7 would give a Type II witness from a pure-boundary two-sphere with a twisted class. Over a field algebraic over 𝔽_p every q is a root of unity and no twisted stage contracts. This does not decide ARC-Q09; it shows that a conservation law valid for all fields of characteristic p would have to exclude such inputs.

## 8. Machine check

Script: [`verify_module_local_and_twisted_stages.py`](../../../experiments/auslander-reiten-counterexample/verify_module_local_and_twisted_stages.py). Record: [module-local-and-twisted-stages](../../../results/auslander-reiten-counterexample/module-local-and-twisted-stages.md). Engine: `qpa-rust 0.2.1`, exact arithmetic.

- Free stages, over ℚ, 𝔽₂, 𝔽₃, 𝔽₅ (24 cases, 0 mismatches): the three examples of Section 3 and the polynomial case in degree 2, up to degree 30, against (1+t³)/(1−t⁴), (1+t⁵)/(1−t⁷) and 1; a 2-dimensional module over the self-injective algebra of the 3-cycle with paths of length 4 zero (23-dimensional L), up to degree 14, for the zero class against 1/P′ = 1/P − t² with P measured, and for a nonzero class against (1+t²)/(1−t⁴).
- Twisted stages (86 cases, 0 mismatches): both families of Example 6.1, for every ν ∈ 𝔽_p^×, p ∈ {2,3,5,7,11,13}, up to degree 2p+3, and for ν ∈ {±1, ±2, ±3, ±1/2} over ℚ up to degree 24. The values r = 2, 3, 4, 5, 6, 7, 10, 11, 12, 13 all occur. In the 14 cases with r = ∞ the statements about the third syzygy in Example 6.1 are checked up to degree 8.

Limits. The checks are finite ranges of degrees in examples; they do not prove the theorems. The prediction (1+t²)/(1−t⁴) for the nonzero class on the 2-dimensional module is computed from the cohomology ring k[c]⊗Λ(d) of the base and assumes that the spectral sequence of the filtration by u degenerates after the first differential; the match supports this but the case is a consistency check only. No twisted stage of odd degree was computed; for n odd the law is checked only against the recorded central cases (claims 38, 41).

## Open points

1. Does the cubic of claim 69 lift to HH³(A,N) for a bimodule N with N⊗ᴸX ≅ X?
2. Is there a pure-boundary two-sphere (A,X) with an automorphism σ, X^σ ≅ X, a class in HH²(A,A_σ) restricting to the sphere class, and σ(c) = −c (characteristic zero) or −q of infinite order? By Corollary 7 this gives a Type II witness on an algebra of dimension 2·dim A, and in characteristic p it would answer the existence side of ARC-Q09 over fields that are not algebraic over 𝔽_p.
3. The same for odd spheres needs the dual and the ordinary realization of a twisted stage of degree 3. Proposition 6 gives the dual over the A∞-algebra Γ; the transfer to the one-vertex realization (as in claim 38 for σ = 1) is not written.
4. Is there a pure-boundary pair with Ext*_A(X,X) = k[c] free on one class? Then the module-local stage alone contracts it over every field (Theorem 3(2)); the dual of X over that stage is not computed here.
5. Theorem 1 for dg algebras A in nonpositive degrees (needed for towers with stages of degree ≥ 4) is not written out.
