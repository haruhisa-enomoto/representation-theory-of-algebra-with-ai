# One diagram of the algebras that refute the Nakayama, Tachikawa and Auslander–Reiten conjectures

Date: 2026-12-08T19:40:58+09:00
Agent: Claude Fable 5.2 subagent (Nakayama-conjecture side) in the lead's 19:00–20:30 JST sprint of 2026-12-08; promoted by the lead without independent audit.
Status: proved/agent for the statements marked proved; literature statements carry their own labels (verified today or from memory). Not independently audited, not owner-checked.

Literature check route: where this note says that a source was verified, checked or confirmed on 2026-12-08, the statement was read on a public web page (an arXiv page or a search result), not through the repository's literature workflow (docs/LITERATURE.md), unless a path under references/ with a line range is given. No source was filed and no TeX line locator was recorded for those checks. They are at discovery level and do not support the status proved/literature.

Source check through the repository copy, 2026-12-08 (lead): arXiv:2005.08656v1, filed TeX under `references/items/arxiv/2005.08656v1/source/`, line 632: the Nakayama conjecture for all algebras is known to imply the first Tachikawa conjecture, and it is stated to be not known whether the Nakayama conjecture for a fixed algebra implies the first Tachikawa conjecture for that algebra. This agrees with the remark quoted in the list of conjectures below. The other literature statements of this note were not re-checked in this way.

Overlap with earlier claims (keyword check of all threads' claim catalogs on 2026-12-08, statements only; bare numbers are claims of this thread). Already recorded: for a self-orthogonal generator-cogenerator the endomorphism algebra has infinite dominant dimension and Ext^{>0}(DΓ,Γ)=0 (tachikawa-i-proof:12; classical-conjecture-campaign:74), the characteristic-zero instances (102, 119, 4), the infinite-grade simple (136, 296; openai-homological-counterexample-audit:4), failure of the four conjectures over finite fields (290), the dg quotient (319), the brick case of the square (184), Γ=End_E(E⊕W) with its two-extension (425). Also already recorded, found on a second reading: the exact sequence 0→D(Γ/ΓeΓ)→DΓ→Γ→Γ/ΓeΓ→0 with Tor₂ of the stable quotient (finite-stage-auslander-gorenstein-proof:3), of which the identity below is the derived form. No claim is recorded for this note. Added here, at note level only: the identity DΓ≅Γe⊗ᴸ_T eΓ, the square-zero description of End over a trivial extension for arbitrary modules, and the data for Γ_A. A second reading of the catalogs on the same evening found further related earlier claims; they are listed in the Dependencies line of the claim and in the table at the end of the overview note 2026-12-08-195437.

Labels: **[P]** proved in this note; **[S]** proved in a companion note of the same day (named); **[R]** recorded in the
thread; **[L✓]** literature, statement confirmed by a quick web search (theorem numbers not checked);
**[L]** literature from memory, not source-checked; **[C]** conditional; **[O]** open.

Conventions: k a field, algebras finite-dimensional, right modules, D = Hom_k(−,k). For a module V_R we write
Γ = End_R(V); V is a Γ–R-bimodule; right Γ-modules. dom.dim Λ ≥ n means: the first n terms I⁰,…,I^{n−1} of the minimal
injective resolution of Λ_Λ are projective.

## 0. Overlap with the repository (5-minute grep)

Already recorded:
- Claim 290 and note `2026-12-08-071020-…-over-every-finite-field.md` (lines 59–61): the four other conjectures fail
  over the same field **by the global equivalence** (Enomoto–Marczinzik, arXiv:2609.19172), "they may be different
  algebras"; a non-self-injective algebra of infinite dominant dimension exists. No algebra is named.
- Note `2026-12-08-192254-an-atlas-…` (= the atlas note 192254): Müller's theorem quoted; the remark that
  End(A_sym ⊕ M) has dominant dimension ∞ and is not self-injective; B violates GNC, not necessarily NC.
- Note `2026-12-08-152634-left-intermediate-and-right-extension-…`: P, K, Y as left/intermediate/right extension of
  the corner module; no dominant-dimension statement ("No dominant-dimension assumption enters").
- "gendo" occurs in 5 notes, never for this family (note 192740 says: "Marczinzik's gendo-symmetric examples: not
  used here"). "first Tachikawa" occurs only in a reference list. No note with "tachikawa" in its filename on 12-08.
- Notes 2026-10-09 (symmetric-tachikawa…, bounded-tachikawa…): Morita–Tachikawa/Müller applied to the older
  q-examples.

New here (as far as the grep shows):
- Γ = End_T(T ⊕ W) refutes **NC, GNC and TC1 at once, by itself**, with a short self-contained proof (Theorem 2);
  the identity DΓ = Γe ⊗ᴸ_T eΓ which makes TC1 fail for Γ (not for an auxiliary End(Γ ⊕ DΓ)).
- The square "trivial extension commutes with endomorphism ring of a generator up to the dual of the trace ideal
  bimodule": Γ = C ⋉ D(Ce ⊗_B eC), C = End_B(B ⊕ Y) (Theorem 3).
- The exact small model Γ_A of dimension 2·dim A + 6 (Proposition 4).
- The new simple: infinite grade, exactly one loop, Ext-algebra k[t] ⊗ k[x] (|t| = 2, |x| = 1), and the
  two-dimensional module N with Ext_Γ(N,N) = k[t] ⊗ k[ε]/(ε²) (Theorem 5). General fact: the dg quotient
  Γ/ᴸΓeΓ has cohomology \underline{End}(W) ⋉ D\underline{End}(W)[1] for every TC2 witness over a symmetric algebra.
- C_A = End_A(A ⊕ k) (dimension dim A + 3) and C_B = End_B(B ⊕ Y) are further GNC counterexamples with
  Ext = k[t] and dg quotient exactly Λ(u) (Propositions 4′, 4″); dim End_B(Y) = dim Ye_S.
- The diagram (Section 5).

## 1. The five conjectures, with sides, and the classical arrows

For one algebra Λ:

- **NC(Λ)**: dom.dim Λ = ∞ ⟹ Λ self-injective. (dom.dim is left–right symmetric, Müller [L].)
- **GNC(Λ)**: every indecomposable injective right module is a summand of some term of the minimal injective
  resolution of Λ_Λ. Equivalently: every simple right module S has Extⁱ_Λ(S,Λ) ≠ 0 for some i ≥ 0
  (Extⁱ(S,Λ) = Hom(S,Iⁱ) for a minimal resolution). [Auslander–Reiten 1975, L]
- **TC1(Λ)**: Extⁱ_Λ(DΛ,Λ) = 0 for all i ≥ 1 ⟹ Λ self-injective. [L✓] The hypothesis is side-independent:
  Extⁱ_Λ(X,Y) ≅ Extⁱ_{Λᵒᵖ}(DY,DX).
- **TC2(Λ)**, Λ self-injective: Extⁱ_Λ(M,M) = 0 for all i ≥ 1 ⟹ M projective. [L✓]
- **ARC(Λ)**: Extⁱ_Λ(M, M ⊕ Λ) = 0 for all i ≥ 1 ⟹ M projective. For Λ self-injective ARC(Λ) = TC2(Λ).

Classical arrows.

(a) **GNC(Λ) ⟹ NC(Λ)**, per algebra [P]: if all Iʲ are projective and every indecomposable injective occurs, every
    injective is projective.

(b) **Morita–Tachikawa** [L✓]: (R,V) ↦ End_R(V) is a bijection from Morita classes of pairs (algebra, generator–
    cogenerator) to Morita classes of algebras of dominant dimension ≥ 2. Inverse: Λ ↦ (eΛe, Λe), where eΛ is the
    minimal faithful projective-injective right module.

(c) **Müller** [L✓]: for a generator–cogenerator V_R and n ≥ 0:
    dom.dim End_R(V) ≥ n+2 ⟺ Extⁱ_R(V,V) = 0 for 1 ≤ i ≤ n. So dom.dim = 1 + inf{i ≥ 1 : Extⁱ_R(V,V) ≠ 0}
    (with the value 2 reached at i = 1), and dom.dim = ∞ iff V is self-orthogonal. Only "⟸ for n = ∞" is used
    below, and it is proved in Theorem 2(ii).

(d) **Tachikawa** [L✓ for the statement; proof here]: NC for all algebras ⟺ TC1 for all ∧ TC2 for all. Per-algebra
    form [P, given (b),(c)]:
    - TC1(R) fails ⟺ NC fails for End_R(R ⊕ DR)   (V = R ⊕ DR; Extⁱ(V,V) = Extⁱ(DR,R));
    - TC2 fails for (R,M), R self-injective ⟺ NC fails for End_R(R ⊕ M).
    For "NC ⟸": dom.dim Λ = ∞, Λ = End_R(V), V = R ⊕ DR ⊕ X self-orthogonal; TC1 makes R self-injective, TC2 makes
    X projective, so Λ is Morita equivalent to R.
    The web search also returned the remark (arXiv:2005.08656) that it is **not known** whether NC(Λ) for a fixed Λ
    implies TC1(Λ) for the same Λ. Theorem 2(iii) shows that for gendo-symmetric Λ the two hypotheses coincide.

(e) **Auslander–Reiten 1975** [L]: GNC for all algebras ⟺ for every algebra, every self-orthogonal generator is
    projective (= ARC for all). Per-algebra form [S, the atlas note 192254 Theorem A]: for a basic algebra Λ with a
    primitive idempotent f, e = 1−f: top(fΛ) has infinite grade ⟺ Λ = End_{eΛe}(Λe) and Ext^{>0}_{eΛe}(Λe,Λe) = 0;
    then (eΛe, fΛe) is an ARC counterexample.

(f) **Fang–Koenig** [L✓ for the comultiplication statement; L for the rest]: Λ is *gendo-symmetric* if
    Λ = End_R(V), R symmetric, V a generator. Equivalent: Hom_Λ(DΛ,Λ) ≅ Λ as bimodules; DΛ ⊗_Λ DΛ ≅ DΛ as bimodules;
    dom.dim Λ ≥ 2 and D(Λe) ≅ eΛ as eΛe–Λ-bimodules. Λ carries a coassociative comultiplication Λ → Λ ⊗_k Λ which is a
    bimodule map and has a counit iff Λ is symmetric. dom.dim Λ = 2 + sup{n ≥ 0 : Extⁱ_Λ(DΛ,Λ) = 0 for 1 ≤ i ≤ n}.
    (Trans. AMS 368 (2016) 5037–5055.) The parts used below are proved in Theorem 2.

(g) Global equivalence of all five over a fixed field: Enomoto–Marczinzik, arXiv:2609.19172 [R; cited in claim 290,
    not rechecked here].

## 2. The main theorem: the gendo-symmetric algebra refutes three conjectures by itself

**Theorem 2 [P].** Let T be a symmetric algebra and W a T-module that is not projective, with Extⁱ_T(W,W) = 0 for all
i ≥ 1 (a TC2 = ARC witness). Put V = T ⊕ W, Γ = End_T(V), e ∈ Γ the projection onto T, f = 1 − e. Then:

 (i)  eΓe = T, Γe = V (as Γ–T-bimodule), eΓ = Hom_T(V,T) ≅ DV = D(Γe) as T–Γ-bimodules. So eΓ is a faithful
      projective-injective right Γ-module, and **DΓ ≅ Γe ⊗_T eΓ** as Γ-bimodules. Γ is gendo-symmetric:
      Hom_Γ(DΓ,Γ) ≅ Γ and DΓ ⊗_Γ DΓ ≅ DΓ as bimodules.
 (ii) dom.dim Γ = ∞: Γ_Γ has an injective resolution with all terms in add(eΓ).
 (iii) Tor_i^T(Γe, eΓ) = 0 for i ≥ 1, DΓ = Γe ⊗ᴸ_T eΓ, and **RHom_Γ(DΓ,Γ) = Γ in degree 0**. So
      Extⁱ_Γ(DΓ,Γ) = 0 for all i ≥ 1.
 (iv) Γ is not self-injective.
 (v)  Every simple right Γ-module Z with Ze = 0 (those are the simples of Γ/ΓeΓ = \underline{End}_T(W)) has infinite
      grade: Extⁱ_Γ(Z,Γ) = 0 for all i ≥ 0.

Hence **Γ refutes NC (ii,iv), TC1 (iii,iv) and GNC (v)**; its corner pair (eΓe, fΓe) = (T,W) refutes TC2 and ARC.

*Proof.* (i) eΓe = End_T(T) = T, Γe = Hom_T(T,V) = V. Since T ≅ DT as bimodules,
Hom_T(V,T) ≅ Hom_T(V,DT) = D(V ⊗_T T) = DV, compatibly with the left T- and right Γ-actions. D(Γe) is injective, and
faithful because Γ acts faithfully on V. Next Γ = Hom_T(V, D(DV)) = D(V ⊗_T DV), all maps bimodule maps, so
DΓ ≅ V ⊗_T DV ≅ Γe ⊗_T eΓ. Then Hom_Γ(DΓ,Γ) = Hom_Γ(Γe ⊗_T eΓ, Γ) = Hom_T(Γe, Hom_Γ(eΓ,Γ)) = Hom_T(V, Γe) = Γ, and
DΓ ⊗_Γ DΓ = Γe ⊗_T eΓ ⊗_Γ Γe ⊗_T eΓ = Γe ⊗_T T ⊗_T eΓ = DΓ.

(ii) Let 0 → V → I⁰ → I¹ → ⋯ be the minimal injective resolution over T; all Iʲ ∈ add T. The cohomology of
Hom_T(V, I^•) is Ext^•_T(V,V), and Extⁱ_T(V,V) = Extⁱ_T(W,W) ⊕ Extⁱ_T(W,T) = 0 for i ≥ 1 (T is injective). So
0 → Γ → Hom_T(V,I⁰) → Hom_T(V,I¹) → ⋯ is exact, with terms in add Hom_T(V,T) = add(eΓ), projective-injective. The
minimal injective resolution of Γ_Γ is a direct summand of this complex.

(iii) Tor_i^T(V, DV) = D Extⁱ_T(V, DDV) = D Extⁱ_T(V,V) = 0 for i ≥ 1. So DΓ = Γe ⊗ᴸ_T eΓ, and by adjunction
(− ⊗_T eΓ is left adjoint to N ↦ Ne = Hom_Γ(eΓ,N), which is exact)
RHom_Γ(Γe ⊗ᴸ_T eΓ, Γ) = RHom_T(Γe, Γe) = RHom_T(V,V) = Γ.

(iv) T is a cogenerator, so V ⊂ Tⁿ and Γ = Hom_T(V,V) ⊂ Hom_T(V,Tⁿ) = (eΓ)ⁿ. If Γ_Γ were injective this would split:
Hom_T(V,V) ∈ add Hom_T(V,T). The functor Hom_T(V,−) is fully faithful on add V (Yoneda), so V ∈ add T, i.e. W is
projective. Contradiction.

(v) By (ii), Extⁱ_Γ(Z,Γ) is a subquotient of Hom_Γ(Z, (eΓ)^m) = Hom_Γ(Z, D(Γe))^m = D(Z ⊗_Γ Γe)^m = D(Ze)^m = 0. ∎

Remarks.
1. (iii) is the special case "all Ext vanish" of the Fang–Koenig formula in (f). It settles which algebra refutes TC1:
   **the TC1 counterexample is Γ itself.** Tachikawa's reduction (d) is not needed for this; it would only
   say that End_Γ(Γ ⊕ DΓ) refutes NC. By (i),(iii) that algebra is the Morita context ring
   Γ' = [[Γ, DΓ],[Γ, Γ]] with the canonical bimodule map θ: DΓ = Γe⊗_T eΓ → Γ (image ΓeΓ) as pairing [P]; it is one
   more non-self-injective algebra of infinite dominant dimension, with one more simple than Γ (the only
   indecomposable summand of DΓ outside add Γ is the injective envelope D(Γf) of the new simple). The proof of
   (ii) works for any self-orthogonal generator–cogenerator: resolve it by injectives, which lie in add of it.
2. Symmetry of T is used in (i),(iii). For T only self-injective, (ii),(iv),(v) hold verbatim, but in (iii) V is
   replaced by a Nakayama twist of V in one argument, so TC1 for Γ is not decided by this proof.
3. Sides. (ii)–(v) are for right modules. NC and TC1 hypotheses are side-independent. For GNC: Γᵒᵖ = End_{Tᵒᵖ}(DV)
   and DV = T ⊕ DW is again self-orthogonal over the symmetric algebra Tᵒᵖ, so Γᵒᵖ is of the same kind and has an
   infinite-grade simple too [P].
4. Which conjecture fails where, per algebra:

   | algebra | fails | witness | holds / not claimed |
   |---|---|---|---|
   | T symmetric | TC2 = ARC | W | NC, TC1, GNC hold (self-injective) |
   | Γ = End_T(T⊕W) | NC, TC1, GNC | DΓ; simples of \underline{End}(W) | ARC(Γ), ARC(Γᵒᵖ): not decided here |
   | B | GNC | S | NC(B), TC1(B) not claimed; ARC fails too (Y) |
   | A | ARC | k | GNC(A), NC(A), TC1(A) not claimed |

## 3. The family: Γ_B and Γ_A, and the square with the trivial extension

Data [S: recorded summary, the doubling note 192254, the Golod note 192254, the atlas note 192254]. B with scalar simple S of infinite grade,
Ext_B(S,S) = k[t]; P = e_S B, K = rad P, 0 → S → Y → K → 0 the ARC witness over B; A → B = A/(h) with
RHom_A(k,A) = kh; Y = Ω_A(k). T(B) = B ⋉ DB, graded with B in degree 0, DB in degree 1.
W_B = Y ⊗_B T(B) = Y ⊕ D(Be_S) (dimension dim e_SB + dim Be_S), W_A = k ⊗_A T(A) = k ⊕ D(kh) (dimension 2). Both are
self-orthogonal and nonprojective, with stable endomorphism ring k[ε]/(ε²) (the doubling note 192254 6(i),(ii)); so the
nonprojective part is indecomposable. Define

  **Γ_B = End_{T(B)}(T(B) ⊕ W_B),  Γ_A = End_{T(A)}(T(A) ⊕ W_A).**

Theorem 2 applies to both. (If W_B has a projective summand, Γ_B is Morita equivalent to the basic version; nothing
below depends on it.) Number of simples of the basic versions: (number of simples of B) + 1 ≥ 3 in both cases,
because A, B, T(A), T(B) have the same simples.

**Theorem 3 (the square) [P].** Let B be any algebra, V₀ any B-module, C = End_B(V₀), T = T(B). Then, as graded
algebras,

  End_T(V₀ ⊗_B T) = C ⋉ Hom_B(V₀, V₀ ⊗_B DB) = C ⋉ D(V₀ ⊗_B Hom_B(V₀,B)),

with C in degree 0 and the bimodule in degree 1 (square zero). If V₀ = B ⊕ Y is a generator and e ∈ C is the
projection onto B, the bimodule is D(Ce ⊗_{eCe} eC), and the multiplication map μ: Ce ⊗_B eC → C induces an algebra
map T(C) = C ⋉ DC → End_T(V₀ ⊗_B T), (c,φ) ↦ (c, φ∘μ), which is the identity on C, with kernel D(C/CeC)
(C/CeC = endomorphisms of V₀ modulo those factoring through add B) and cokernel D(ker μ).

*Proof.* Induction–restriction along B ⊂ T: Hom_T(V₀ ⊗_B T, N) = Hom_B(V₀, N|_B), and (V₀⊗_B T)|_B = V₀ ⊕ V₀⊗_B DB.
The second summand is the degree-1 part; a product of two degree-1 maps has degree 2, where V₀⊗_B T is zero.
V₀ ⊗_B DB = D Hom_B(V₀,B) and Hom_B(V₀, D(L)) = D(V₀ ⊗_B L). For V₀ a generator, Ce = Hom_B(B,V₀) = V₀ and
eC = Hom_B(V₀,B). The last sentence is the k-dual of μ; coker μ = C/CeC. ∎

So with **C_B = End_B(B ⊕ Y)** and **C_A = End_A(A ⊕ k)**:

  Γ_B = C_B ⋉ D(C_B e ⊗_B eC_B),   Γ_A = C_A ⋉ D(C_A e ⊗_A eC_A),

and the diagram

      B  ──End_B(B⊕Y)──▶  C_B
      │                    │
    T(−)               − ⋉ D(Ce⊗eC)        (not T(C): T(C) is symmetric, Γ is not self-injective)
      ▼                    ▼
     T(B) ──End(T⊕W)──▶   Γ_B

commutes. C_B and C_A are the Auslander–Reiten algebras (e) of the ARC pairs (B,Y), (A,k): each has an
infinite-grade simple at the new vertex [S, Theorem A], so each refutes GNC. Relation of Γ to B:
**B = e(Γ_B/Γ_{B,1})e = eΓ_Be / DB**, a quotient of the corner T(B) and a corner of the quotient C_B. B is not shown to
be a corner of Γ itself.

**Proposition 4 (the small model) [P].** dim C_A = dim A + 3, dim Γ_A = 2·dim A + 6, and in matrix form

  Γ_A = [[T(A), D(W_A)],[W_A, k[ε]/(ε²)]],   End_{T(A)}(W_A) = k[ε]/(ε²) = Γ_A/Γ_AeΓ_A,

i.e. no nonzero endomorphism of W_A factors through a projective, and the product
fΓe ⊗ eΓf → fΓf (new → old → new) is zero. T(C_A) → Γ_A has one-dimensional kernel and one-dimensional cokernel: the
socle functional dual to id_k is removed, and ε, the functional dual to the class u = [1 ⊗ h] ∈ k ⊗_A kh = ker μ, is
added. In general

  dim Γ = dim T + 2·dim W + dim End_T(W);   for Γ_B: 2·dim B + 2(dim e_SB + dim Be_S) + dim End_B(Y) + dim Ye_S,

and dim End_B(Y) = dim Ye_S by Proposition 4″.

*Proof.* End_A(A⊕k) has entries A, Hom_A(A,k) = k, Hom_A(k,A) = kh, End_A(k) = k. The right ideal I·T(A) (I the
augmentation ideal) equals I ⊕ (kh)^⊥, because the annihilator of I·DA in A is {x : xI = 0} = Hom_A(k,A) = kh. It is
two-sided: DA·I = L^⊥ with L = {x : Ix = 0} ∋ h. So W_A = T(A)/I·T(A) is the regular module of the quotient algebra
k[ε]/(ε²) (the doubling note 192254), and End_{T(A)}(W_A) = k[ε]/(ε²), of dimension 2 = dim of the stable endomorphism ring; hence
nothing factors through a projective. Hom_T(W,T) ≅ DW. Total: 2 dim A + 2 + 2 + 2. For ker μ:
Ce⊗_A eC = (A⊕k) ⊗_A (A ⊕ kh), and the only summand killed by μ is k⊗_A kh (the composite k → A → k is zero).
General formula: Hom_T(T,W) = W, Hom_T(W,T) = DW; End_T(Y⊗_B T) = End_B(Y) ⊕ Hom_B(Y, D(Be_S)). ∎

**Proposition 4′ (C_A is a second algebra of the type of B) [P].** C_A = End_A(A ⊕ k) has dimension dim A + 3, one
more simple than A, the new simple S_k has infinite grade, C_A/ᴸC_AeC_A has cohomology exactly Λ(u)
(u = [1⊗h], |u| = −1), and **Ext_{C_A}(S_k,S_k) = k[t], |t| = 2**. So C_A refutes GNC with the same invariant as B,
and its corner pair is (A,k).

*Proof.* Infinite grade: the atlas note 192254 Theorem A, (b)⟹(a), since Ext^{>0}_A(A⊕k, A⊕k) = 0. Cohomology of the
dg quotient: H⁰ = C/CeC = k; H^{−1} = ker μ = k⊗_A kh; H^{−i} = Tor^A_{i−1}(A⊕k, A⊕kh) = Tor^A_{i−1}(k,k) =
D Ext^{i−1}_A(k,k) = 0 for i ≥ 2. A dg algebra with cohomology Λ(u), |u| = −1, is formal (m_n(u,…,u) has degree
2−2n ≤ −4 for n ≥ 3), and Ext_{Λ(u)}(k,k) = k[t]. As in Theorem 5(a) below, Ext_{C_A}(S_k,S_k) = Ext_𝒬(k,k). ∎

**Proposition 4″ (the same for C_B) [P].** C_B = End_B(B ⊕ Y): the new simple S_Y has infinite grade,
C_B/ᴸC_BeC_B has cohomology exactly Λ(u), and **Ext_{C_B}(S_Y,S_Y) = k[t]**. Moreover dim End_B(Y) = dim Ye_S, so

  dim End_{T(B)}(T(B) ⊕ Y⊗_B T(B)) = 2·dim B + 2·dim e_SB + 2·dim Be_S + 2·dim Ye_S,

and T(C_B) → Γ_B has one-dimensional kernel and one-dimensional cokernel, exactly as for A.

*Proof.* Tor^B_i(Ce,eC) = Tor^B_i(Y, Y*) for i ≥ 1 (Y* = Hom_B(Y,B)), and D Tor^B_i(Y,Y*) = Extⁱ_B(Y, D(Y*)) with
D(Y*) = Y⊗_B DB = D(Be_S) injective (the doubling note 192254), so it vanishes; for i = 0 it gives dim Y⊗_B Y* = dim Ye_S.
H⁰ = C/CeC = \underline{End}_B(Y) = Hom_{D_sg}(Y,Y) = k (the Koszul note 193024 Lemma 1.1; REnd_sg(Y) = Λ(u)).
H^{−1} = ker μ = ker(Y⊗_B Y* → End_B(Y)). General lemma (Auslander): for a presentation P₁ → P₀ → Y → 0 and
Tr Y = coker(P₀* → P₁*), tensoring 0 → Y* → P₀* → P₁* → Tr Y → 0 with X gives
ker(X⊗_B Y* → Hom_B(Y,X)) = Tor₂^B(X, Tr Y). For X = Y: D Tor₂^B(Y,Tr Y) = Ext²_B(Y, τY) = Ext¹_B(ΩY, τY) ≅
D\underline{Hom}_B(Y, ΩY) (Auslander–Reiten formula). And \underline{Hom}_B(Y,ΩY) = Hom_{D_sg}(Y, Y[−1]) = k·u by
the same Lemma 1.1. So H(𝒬) = Λ(u), formal as before. Counting dimensions of μ:
dim Ye_S − dim End_B(Y) = dim ker μ − dim coker μ = 0. ∎

(General by-product [P]: for any algebra and module Y, dim ker(Y⊗Y* → End Y) = dim \underline{Hom}(Y,ΩY).)

## 4. The new vertex of Γ

Let Γ be as in Theorem 2 with W indecomposable (basic version), S_W = top(fΓ) the new simple,
E₀ = \underline{End}_T(W) = Γ/ΓeΓ, N = fΓ/fΓeΓ = E₀ as a right Γ-module, and 𝒬 = Γ/ᴸΓeΓ = cone(Γe ⊗ᴸ_T eΓ → Γ) the
dg quotient.

**Theorem 5.**
 (a) [P] 𝒬 = f𝒬f has cohomology only in degrees 0 and −1: H⁰ = E₀, H^{−1} = ker(θ: DΓ → Γ) ≅ D E₀. There is a
     recollement D(𝒬) → D(Γ) → D(T) (restriction along Γ → 𝒬; N ↦ Ne), so for 𝒬-modules X, X':
     RHom_Γ(X,X') = RHom_𝒬(X,X'), and RHom_Γ(X,Γ) = 0. The ideal ΓeΓ is **not** stratifying (H^{−1}𝒬 ≠ 0): Γ is not
     glued from T and the ordinary algebra E₀.
 (b) [P] For Γ_A and Γ_B: E₀ = k[ε]/(ε²), S_W has infinite grade, Ext¹_Γ(S_W,S_W) = k: **exactly one loop** at the new
     vertex (the class of ε). N is two-dimensional, uniserial with both factors S_W, and has infinite grade.
 (c) [P] Arrows between the new vertex and old vertex j (P_j the j-th indecomposable projective of T, ε̃ ∈ End_T(W) a
     lift of ε): dim Ext¹_Γ(S_W,S_j) = multiplicity of P_j in the projective cover of W/ε̃W;
     dim Ext¹_Γ(S_j,S_W) = multiplicity of P_j in the injective envelope of ker ε̃. For Γ_A: one arrow each way, to and
     from the vertex of the scalar simple k of T(A).
 (d) [P, using two standard facts named in the proof] For Γ_A and Γ_B: H(𝒬) = E₀ ⋉ DE₀[1] ≅ Λ(u) ⊗ k[ε]/(ε²),
     |u| = −1, |ε| = 0, εu = uε (by (a); E₀ is commutative and DE₀ ≅ E₀), 𝒬 is formal, and
       **Ext_Γ(S_W,S_W) ≅ k[t] ⊗ k[x], |t| = 2, |x| = 1** (the Koszul dual of Λ(u) ⊗ k[ε]/ε²; Poincaré series
       1/((1−z)(1−z²)), complexity 2), and **Ext_Γ(N,N) ≅ k[t] ⊗ k[ε]/(ε²)**.
     Formality: Γ is graded in degrees 0, 1 with e in degree 0 (Theorem 3), and ε has internal degree 1. The
     Drinfeld model 𝒬 = Γ⟨η⟩/(η = eηe), |η| = −1, dη = e (= Γ ⊕ Γe⊗eΓ[1] ⊕ Γe⊗T⊗eΓ[2] ⊕ ⋯) [L, standard] is a dg
     algebra with an internal grading (η in internal degree 0), and a strictly unital minimal A∞-model can be chosen
     homogeneous for it [L, Kadeishvili; Lu–Palmieri–Wu–Zhang for the graded version]. m_n has cohomological degree
     2−n and H(𝒬) lives in degrees 0, −1: for n ≥ 4 all m_n vanish; for n = 3 the only possibly nonzero value is
     m₃(ε,ε,ε) ∈ H^{−1} ⊂ Γe⊗_T eΓ, of internal degree 3, but Γe⊗_T eΓ lives in internal degrees 0, 1, 2. So m_n = 0
     for n ≥ 3. (For Γ_B use the basic graded version; "ε has internal degree 1" is from the doubling note 192254.)

*Proof.* (a) e𝒬 = 0 = 𝒬e because Γe ⊗ᴸ_T eΓe → Γe is an isomorphism. H^{−i}(𝒬) = Tor^T_{i−1}(Γe,eΓ) = 0 for i ≥ 2 by
Theorem 2(iii); H⁰ = Γ/ΓeΓ; H^{−1} = ker θ, and the H⁰-bimodule structure of H^{−1} is the Γ-bimodule structure of
ker θ. θ is self-dual: with λ the symmetrizing form of T and ξ̂ ∈ Hom_T(V,T) the map with ξ = λ∘ξ̂, the pairing of
v'⊗ξ' ∈ V⊗_T DV = DΓ with θ(v⊗ξ) = v·ξ̂(−) is ξ'(v·ξ̂(v')) = λ(ξ̂'(v)·ξ̂(v')), symmetric in the two tensors because
λ(ab) = λ(ba). Hence ker θ = (im θ)^⊥ = (ΓeΓ)^⊥ = D(Γ/ΓeΓ) = D E₀ as sub-bimodule of DΓ. So
**H(𝒬) = E₀ ⋉ D E₀[1] as graded algebras, for every TC2 witness over a symmetric algebra.** The recollement
attached to an idempotent with dg quotient is standard [L: Kalck–Yang; Nicolás–Saorín]. RHom_Γ(X,Γ) = 0: Theorem 2(v)
and dévissage. (b) E₀ from the doubling note 192254. For a connective dg algebra 𝒬 and H⁰(𝒬)-modules X, X',
Ext¹_𝒬(X,X') = Ext¹_{H⁰𝒬}(X,X'); Ext¹_{k[ε]/ε²}(k,k) = k. (c) The minimal projective presentation of S_W is
Hom_T(V,W ⊕ P¹) → Hom_T(V,W) → S_W → 0, where (ε̃,p): W ⊕ P¹ → W is the sink map of W in add V: its image under
Hom_T(V,−) must be rad Hom_T(V,W) = ε̃·End(W) + (maps through projectives) on the W-component and all of
Hom_T(T,W) = W on the T-component; minimal choice: P¹ = projective cover of W/ε̃W. Dually the source map is
W → W ⊕ I¹ with I¹ the injective envelope of ker ε̃ (maps W → T of the form g∘ε̃ are exactly those vanishing on
ker ε̃, T being injective). For Γ_A: W_A/εW_A = k = ker ε. (d) Ext over a tensor product of augmented algebras is
the tensor product; Ext_{Λ(u)}(k,k) = k[t], Ext_{k[ε]/ε²}(k,k) = k[x]; N = k ⊗ k[ε]/ε² as a module over
Λ(u) ⊗ k[ε]/ε², so REnd(N) = k[t] ⊗ End(k[ε]/ε²). ∎

Reading: at B the invariant is (S; k[t]); at T(B) it is (W; Λ(u) ⊗ dual numbers, Tate cohomology in degrees 0, −1
only); at Γ it is again an infinite-grade object, **N with k[t] ⊗ dual numbers**, or the simple S_W with
k[t] ⊗ k[x]. The dual numbers appear as endomorphisms at T(B) and at N, and Koszul-dualize to the loop x at S_W.
Under Γ → C (kill internal degree 1): the new simple of C is the restriction of S_W, and ε ↦ 0. For both C_A and C_B
the Ext-algebra of the new simple is k[t] (Propositions 4′, 4″).

## 5. The diagram

   (A', M)  ARC pair on the corner A' = e'Be', M = e_S B e'           [the atlas note 192254, Theorem A]
      │ End_{A'}(A' ⊕ M)
      ▼
      B ─────── T(−) = − ⋉ D(−) ──────▶ T(B) ─── End(T ⊕ W_B) ───▶ Γ_B ── kill degree 1 ──▶ C_B = End_B(B ⊕ Y)
      ▲          doubling                 ▲                          │                          │
      │ kill the socle line h             └──────── corner e(−)e ────┘                          │ corner e(−)e
      │ Golod / Gysin                                                                           ▼
      │                                                                                         B
      A ─────── T(−) ─────────────────▶ T(A) ─── End(T ⊕ W_A) ───▶ Γ_A ── kill degree 1 ──▶ C_A = End_A(A ⊕ k)
                                          ▲                          │                          │
                                          └──────── corner e(−)e ────┘                          │ corner e(−)e
                                                                                                ▼
                                                                                                A
   Squares (Theorem 3):  Γ_B = C_B ⋉ D(C_B e ⊗_B eC_B),   Γ_A = C_A ⋉ D(C_A e ⊗_A eC_A).
   Modules:  Y = Ω_A(k) as a B-module;  W_B = Y ⊗_B T(B);  W_A = k ⊗_A T(A) = k[ε]/(ε²).

  node   | fails                 | witness                              | invariant carried
  -------+-----------------------+--------------------------------------+-----------------------------------------
  A      | ARC                   | scalar k, RHom_A(k,A) = k            | REnd_A(k) = k;  REnd_sg(k) = Λ(u), u = [h]
  B=A/h  | GNC (S), ARC (Y)      | S: RHom_B(S,B) = 0;  Y = Ω_A(k)      | Ext_B(S,S) = k[t];  REnd_sg(Y) = Λ(u)
  C_A,C_B| GNC                   | simple at the new vertex             | Ext = k[t], dg quotient ≃ Λ(u) [P]
  T(A)   | TC2 = ARC             | k ⊗_A T(A) = k[ε]/ε², dim 2          | Tate End = Λ(u) ⊗ k[ε]/ε², ε = u*
  T(B)   | TC2 = ARC             | W = Y ⊗_B T(B)                       | same
  Γ_A,Γ_B| NC, TC1, GNC          | DΓ (TC1); I^• ⊂ add eΓ (NC); S_W, N  | Ext(N,N) = k[t]⊗k[ε]/ε²; Ext(S_W,S_W) = k[t]⊗k[x]
  Γ'     | NC                    | End_Γ(Γ ⊕ DΓ), Tachikawa's reduction | —

Arrows and their proofs: A → B (the Golod note 192254; recorded). B → T(B) and W (the doubling note 192254 Theorem 4, 6(ii)).
T → Γ (Theorem 2). B → C_B → Γ_B and A → C_A → Γ_A (Theorem 3, Proposition 4). Corners: eΓe = T (Theorem 2(i)),
eC_Be = B, and B = End_{A'}(A' ⊕ M) (the atlas note 192254 Theorem A). Recollement D(𝒬) → D(Γ) → D(T)
(Theorem 5(a)).

## 6. What to remember

One self-orthogonal nonprojective module W over a symmetric algebra T is enough for everything: Γ = End_T(T ⊕ W)
satisfies DΓ = Γe ⊗ᴸ_T eΓ, and from this single identity Γ has infinite dominant dimension, Ext^{>0}_Γ(DΓ,Γ) = 0, is
not self-injective, and its new simple has infinite grade. So T refutes Tachikawa II and ARC, and the *same* algebra Γ
refutes Nakayama, Tachikawa I and generalized Nakayama. In the all-field family, T = T(A) and W = k[ε]/(ε²) (dimension
2), Γ_A has dimension 2·dim A + 6 and one more simple than A, with one loop ε at the new vertex and one arrow to and
from the scalar vertex; it is the trivial extension of C_A = End_A(A ⊕ k) by the dual of its trace-ideal bimodule,
and C_A (dimension dim A + 3) is itself a generalized-Nakayama counterexample with Ext-algebra k[t]. The
class t (|t| = 2) of B, its Koszul dual u = [h] (|u| = −1) and the Serre dual ε = u* travel along the whole diagram:
k[t] at B, Λ(u) ⊗ k[ε]/ε² at T(B), k[t] ⊗ k[ε]/ε² (on N) and k[t] ⊗ k[x] (on the new simple) at Γ.

## 7. Open / not done

- Theorem 5(d) rests on two standard facts quoted from memory (Drinfeld model of the dg quotient; graded minimal
  models). No machine check of the Poincaré series 1/((1−z)(1−z²)) was made.
- [O] ARC for Γ and Γᵒᵖ themselves; GNC/NC/TC1 for A and B (not forced by anything here).
- [O] Whether W_B has projective summands (so whether End_T(T ⊕ W_B) is basic); dim Ye_S is not evaluated.
- [L] Chen–Xi (arXiv:2208.14712, 2211.08037) relate TC2 to recollements and "mirror-reflective" algebras built from
  gendo-symmetric algebras; not compared with Theorem 5(a) in the time available.

Sources checked by web search (statements only): Fang–Koenig, Trans. AMS 368 (2016) 5037–5055 (reference and
comultiplication theorem, via arXiv:1608.04212 and arXiv:1606.07272); TC1/TC2/NC statements, Morita–Tachikawa and
Müller's link (via arXiv:2208.14712, arXiv:2005.08656, arXiv:2609.19172). The Fang–Koenig dominant-dimension formula
and the three bimodule characterizations were not confirmed by the search (from memory); the cases used are proved
in Theorem 2.
