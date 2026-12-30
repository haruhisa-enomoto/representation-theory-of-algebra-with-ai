# Infinite grade is an infinitely faithful cover and infinite relative dominant dimension

Date: 2026-12-08
Agent: Claude Fable 5.2 subagent draft, promoted by the lead without independent audit.
Status: proved/agent for the statements marked [P]; sketch or literature from memory where marked; not independently audited, not owner-checked

Literature check route: where this note says that a source was verified, checked or confirmed on 2026-12-08, the statement was read on a public web page (an arXiv page or a search result), not through the repository's literature workflow (docs/LITERATURE.md), unless a path under references/ with a line range is given. No source was filed and no TeX line locator was recorded for those checks. They are at discovery level and do not support the status proved/literature.

Source check through the repository copies, 2026-12-08 (subagent, locators for Rouquier and Cruz re-read by the lead), following docs/LITERATURE.md (catalog lookup, `tools/fetch_arxiv.py`, TeX line locators):

- Rouquier, arXiv:math/0509252v2, `references/items/arxiv/math-0509252v2/source/arxiv-source.tex`. Lines 1978–1993: a cover means F=Hom_A(P,−) is fully faithful on projectives (double centralizer). Lines 2048–2055: an i-faithful cover, for an integer i≥0 and a highest weight cover, means Ext^j isomorphisms for j≤i on Δ-filtered objects. Lines 2057–2060: for large i this forces F to be an equivalence over a field. Lines 2136–2142 (label equivDelta): if k is regular, KA is split semisimple and every closed fibre is a 0-faithful cover, then the cover is 1-faithful. Lines 2265–2270 and 2344–2354: uniqueness of 1-faithful highest weight covers, under hypotheses on the standard objects or on the orders. An ∞-faithful cover on projectives, as used in this note, is this note's own variant and is not defined in the source.
- Cruz, arXiv:2210.09344v3, `references/items/arxiv/2210.09344v3/source/document.tex`. Lines 627–636: relative dominant dimension of X with respect to T, by exact sequences 0→X→T₁→⋯→T_n in add T that stay exact under Hom_A(−,T). Lines 733–738: dimension ≥ n ≥ 2 is equivalent to a double centralizer isomorphism together with Tor_i vanishing for 1≤i≤n−2; the translation to Ext^i_A(Be,Be) over a field is this note's.
- Auslander–Platzeck–Todorov (1992): only the first section was available as a text derivative; the statement about the corner quoted in section 1 is not verified. Müller (1968): not read; quoted as "Müller, Lemma 3" with the same indexing in the filed sources arXiv:1706.08301v1 (lines 365–369) and arXiv:2508.18398v2 (lines 511–515), which is secondary evidence only.

Labels: **[P]** proved here (proof in this note), **[S]** sketch, **[M]** literature from memory, not source-checked, **[W]** literature statement confirmed by a web search on 2026-12-08 (statement only).

Conventions. k a field, B a finite-dimensional algebra, modules = finite-dimensional **right** modules
unless "left" is written. e ∈ B an idempotent, A = eBe, V = Be (a B–A-bimodule; a right A-module with B acting
on the left). 𝒮 = the simple right B-modules S with Se = 0 = the simples of B/BeB. grade X = inf{i ≥ 0 :
Extⁱ_B(X,B) ≠ 0}.

    F = j^* = (−)e = Hom_B(eB,−) = −⊗_B Be : Mod B → Mod A        (Schur functor, exact)
    j_! = −⊗ᴸ_A eB,     j_* = RHom_A(Be,−)  : D(A) → D(B)           (left / right adjoint, both fully faithful)
    𝒬 = B/ᴸBeB := cone(Be ⊗ᴸ_A eB → B)                                (complex of B-bimodules; a dg algebra)

Hⁱ(𝒬) = 0 for i > 0, H⁰(𝒬) = B/BeB, H⁻¹(𝒬) = ker(Be⊗_A eB → B), H^{−i−1}(𝒬) = Tor_i^A(Be,eB) (i ≥ 1);
every Hⁱ(𝒬) is finite-dimensional and killed by e (because (Be ⊗ᴸ_A eB)e = Be → Be is the identity).
The right B-structure on RHom_A(Be,N) comes from the left B-action on Be. The unit of (j^*, j_*) at X is
η_X : X → RHom_A(Be, Xe); for X = B it is b ↦ (left multiplication by b), a map of B-bimodules.

## 0. Overlap with the repository (keyword search of the notes)

- "double centrali": 5 notes (2026-12-06, odd Sullivan algebras / idempotent models) — a different setting.
- "Rouquier": 3 notes (one is the silting note 193615 of 2026-12-08); not read in detail; "faithful cover" has 0 hits, so
  the cover notion itself is not recorded.
- "dominant dimension": 8 notes; the relevant ones say only that End(A_sym ⊕ M) has dominant dimension ∞
  (classical, Müller) — no relative version. "faithful cover": 0 notes. "gendo": 5 notes, none for this family
  except the note of 2026-12-08 on End_T(T⊕W) (Γ = End_T(T⊕W) is gendo-symmetric with dom.dim ∞).
- The atlas note (192254) of 2026-12-08, Theorem A: (a) ⟺ (b) below for a single simple.
New here: the cover / relative-dominant-dimension / recollement forms (c), (d), (e); the **finite-level formula**
(Theorem 2: relative dominant dimension = grade of B/BeB = first Ext of the corner module, plus one);
"finite global dimension ⟹ finite faithfulness" (Cor. 3); the consequences in §3 (duality on the corner,
Y, K, P_S have the same image M and the same B-dual; perf B ≃ thick(A⊕M); infinitely many inequivalent
∞-covers of one corner; openness in flat families); the per-algebra form "ARC(Λ) ⟺ Λ has no nontrivial
∞-faithful cover" (§4).

## 0′. Overlap with other threads (grep of all `threads/*/CLAIMS.md`, 2026-12-08)

Keywords: dominant dimension, double centrali, Rouquier, faithful cover, relative dominant, gendo, Morita
algebra, infinite grade, generator-cogenerator, idempotent ideal, Platzeck, Schur functor. "faithful cover",
"relative dominant", "Platzeck": no hit in any catalog. Per main statement:

- **Theorem 1 (dictionary (a)–(e)).** Earlier: `auslander-reiten-counterexample:136` (for M with
  \underline{End} = k, Ext^{>0}(M,A) = 0 and no negative singular self-maps: C = End_A(A⊕M), CaC stratifying,
  RHom_C(S_b,Ca) = 0, **Extⁿ_C(S_b,C) ≅ Ext^{n−1}_A(M,M) for n ≥ 2**, zero for n = 0,1) — this is (a)⟺(b) and the
  finite-level formula for one simple with scalar stable endomorphisms; the atlas note of 2026-12-08 Theorem A ((a)⟺(b), one
  simple, general). `tachikawa-i-proof:11` (A with Ext^{>0}(DA,A) = 0 and Hom_A(DA,A) ≅ A: every module over
  Q = A/trace has Extⁱ_A(X,A) = 0 for all i ≥ 0, both dominant dimensions ∞, the cone Z with RHom_A(Z,A) = 0) — this
  is (a), (d), (e) for the gendo-symmetric case, i.e. for Γ of the portrait draft. `tachikawa-i-proof:12`
  (self-orthogonal generator-cogenerator M ⟹ End_A(M)ᵒᵖ has dom.dim ∞). `homological-implications:84` (P the
  projective-injective generator, B = End_A(P), F = Hom_A(−,P): Extⁱ_B(FM,FN) = Extⁱ_A(N,M) for M, N of infinite
  dominant dimension) — the module-level form of (c) in the classical projective-injective case.
  `self-orthogonal-pathologies:193` uses "derived double centralizer" A → RHom_E(M,M) for E = End_A(M) (the other
  direction: there A is tested, here the cover B). `finite-stage-auslander-gorenstein-proof:4` (corners gAg keep
  simple grades, including ∞, under the Auslander condition).
  **New part:** the general statement for an arbitrary idempotent and arbitrary 𝒮 with all five forms together;
  the cover form (c)/(c′); the relative dominant dimension forms (d), (d′) with the side warning; the
  identification of GNC_r(B) with "B is a nontrivial ∞-cover of no corner".
- **Theorem 2 (relative dominant dimension = grade(B/BeB) = first self-Ext of Be, plus one).** Earlier:
  `auslander-reiten-counterexample:136` (one simple, extra hypotheses, the same Ext shift);
  `homological-implications:65` and `yamdom-counterexample:2–6`, `phantom-counterexample:31,34,35` (Müller's
  formula dom.dim End_A(A⊕M) = first positive self-Ext + 1 over self-injective A, used throughout).
  **New part:** no self-injectivity, no cogenerator, any idempotent; the value is the grade of B/BeB (Müller /
  Auslander–Platzeck–Todorov in the literature — the statement is classical, only its recording here is new).
- **Corollary 3 (nontrivial ∞-cover ⟹ every module killed by e has infinite pd; gl.dim = ∞).** Earlier:
  `auslander-reiten-counterexample:136` (pd_C S_b = ∞ in its setting); atlas note (S has infinite pd, findim_l = ∞).
  **New part:** the general form and its use: finite global dimension forces finite faithfulness, so no
  quasi-hereditary cover theory applies to B or Γ.
- **§3 (i) P, K, Y have the same corner module and the same B-dual.** Earlier:
  `auslander-reiten-counterexample:384` (Y, rad(pB), pB are the left, intermediate and right extensions of the
  corner module pBe; U = Be⊗eB = eB ⊕ Y). **New part:** only RHom_B(X,B) ≅ RHom_A(Xe,Be) for all X and the
  resulting equality of duals.
- **§3 (ii)–(iv)** (perf B ≃ thick(A⊕M); infinitely many derived-equivalent, cover-inequivalent ∞-covers
  End_A(A⊕ΩⁿM); openness in flat families): no earlier claim found by the grep. `arc:136` and `arc:184` record the
  stratifying recollement, not the thick-subcategory statement.
- **Theorem 5 (ARC(Λ) ⟺ no nontrivial ∞-cover of Λ).** Earlier: `homological-implications:64` (found by the lead on a second reading: the idempotent Nakayama statement, Ext_C^i(C/CeC,C)=0 for all i forces C/CeC=0, universally equivalent to ARC and GNC), and `homological-implications:65, 91` (universal
  equivalences of ARC/TC with dominant-dimension statements through Morita algebras, Müller/Yamagata; these are
  the self-injective or generator-cogenerator forms) and the atlas Theorem A. **New part:** the per-algebra
  statement for arbitrary Λ in cover language; the content is the Auslander–Reiten 1975 argument.

## 1. The dictionary

**Theorem 1 [P].** For B, e as above the following are equivalent.

(a) Every S ∈ 𝒮 has infinite grade: Extⁱ_B(S,B) = 0 for all i ≥ 0. Equivalently RHom_B(Z,B) = 0 for every
    Z ∈ D⁻(Mod B) whose cohomology modules are finite-dimensional and killed by e.
(b) η_B : B → RHom_A(Be,Be) is an isomorphism: B ≅ End_A(Be) (double centralizer property) and
    Extⁱ_A(Be,Be) = 0 for all i ≥ 1.
(c) (∞-faithful cover) For all X ∈ D(B), all finitely generated projective P_B and all i ∈ ℤ, the map induced by F,
    Hom_{D(B)}(X,P[i]) → Hom_{D(A)}(Xe,Pe[i]), is bijective. In particular Extⁱ_B(X,P) ≅ Extⁱ_A(Xe,Pe) for all
    modules X and all i ≥ 0.
(c′) (Rouquier's form, with "projective" in place of "Δ-filtered") F is fully faithful on proj B and
    Extⁱ_A(FP,FP′) = 0 for i ≥ 1 and P,P′ projective; i.e. Extⁱ_B(P,P′) ≅ Extⁱ_A(FP,FP′) for all i ≥ 0.
(d) (right side, injective form) The minimal injective coresolution 0 → B_B → I⁰ → I¹ → ⋯ has all terms in
    add D(Be): the relative dominant dimension of B_B with respect to the injective module D(Be) = ν(eB) is ∞.
(d′) (left side, projective form) There is an exact sequence of left B-modules 0 → _BB → Q₁ → Q₂ → ⋯ with all
    Q_i ∈ add(Be) that stays exact under Hom_B(−,Be): the relative dominant dimension of _BB with respect to the
    projective left module Be is ∞.
(e) In the recollement D(𝒬) → D(B) → D(A), B lies in the essential image of j_*; equivalently i^!B = 0;
    equivalently RHom_B(𝒬,B) = 0.

*Proof.* Two general facts.
(1) Adjunction: for X ∈ D(B), N ∈ D(A): RHom_B(X, RHom_A(Be,N)) = RHom_A(X ⊗ᴸ_B Be, N) = RHom_A(Xe,N).
(2) Apply RHom_B(−,X) to the triangle Be ⊗ᴸ_A eB → B → 𝒬 →. Since RHom_B(Be ⊗ᴸ_A eB, X) =
    RHom_A(Be, RHom_B(eB,X)) = RHom_A(Be,Xe), we get the triangle

        RHom_B(𝒬,X) → X —η_X→ RHom_A(Be,Xe) → .                                         (T)

(b)⟹(c): for P = B, by (1), RHom_B(X,B) ≅ RHom_B(X,RHom_A(Be,Be)) = RHom_A(Xe,Be), and this map is the one
induced by F (it is F followed by composition with η, unwinding the adjunction). Pass to summands of Bⁿ.
(c)⟹(c′): take X = P′. (c′)⟹(b): take P = P′ = B; FB = Be.
(c)⟹(a): X = S ∈ 𝒮 has Se = 0.
(a)⟹(e): first the second form of (a). For Z bounded with finite-dimensional cohomology killed by e, Z is a
finite iterated extension of shifts of modules in 𝒮, so RHom_B(Z,B) = 0. For Z ∈ D⁻ and m ∈ ℤ, the triangle
τ^{<−n}Z → Z → τ^{≥−n}Z gives Hom(Z,B[m]) = Hom(τ^{≥−n}Z,B[m]) = 0 as soon as n > m + 1, since
Hom(D^{≤a}, D^{≥b}) = 0 for a < b. Now 𝒬 is such a Z, so RHom_B(𝒬,B) = 0.
(e)⟺(b): by (T) with X = B. The three forms of (e) agree: i_*i^!X = RHom_B(𝒬,X) is the first term of (T), and
X ∈ im j_* ⟺ η_X is an isomorphism (j_* is fully faithful).
(a)⟺(d): for a minimal injective coresolution, Extⁿ_B(S,B) = Hom_B(S,Iⁿ), so (a) says that no Iⁿ has a summand
I(S), S ∈ 𝒮. The injective hulls of the other simples are exactly the indecomposable summands of the injective
module D(Be): Hom_B(S′,D(Be)) = D(S′ ⊗_B Be) = D(S′e), nonzero iff S′ ∉ 𝒮.
(b)⟺(d′): Lemma 1 below with R = B on the left, Q = Be, N = _BB: End_B(_B Be) = A acting on the right,
Hom_B(B,Be) = Be as right A-module, and Hom_A(Be,Be) with its left B-structure. ∎

**Lemma 1 (Müller-type characterization, any module Q) [P].** Let Q be a module over an algebra R, E = End_R(Q),
N an R-module, N^Q := Hom_R(N,Q) (an E-module). Say Q-domdim N ≥ n if there is an exact sequence
0 → N → Q₁ → ⋯ → Q_n, Q_i ∈ add Q, that stays exact under Hom_R(−,Q). Then for n ≥ 2:
Q-domdim N ≥ n ⟺ N → Hom_E(N^Q,Q) is an isomorphism and Extⁱ_E(N^Q,Q) = 0 for 1 ≤ i ≤ n−2.
*Proof.* Hom_R(−,Q) and Hom_E(−,Q) are inverse dualities between add Q and proj E. Given the sequence,
Hom_R(Q_n,Q) → ⋯ → Hom_R(Q₁,Q) → N^Q → 0 is the start of a projective resolution over E; applying Hom_E(−,Q)
returns 0 → Hom_E(N^Q,Q) → Q₁ → ⋯ → Q_n, whose cohomology at Q_{i+1} is Extⁱ_E(N^Q,Q) for 1 ≤ i ≤ n−2. This is
the original sequence, which is exact with kernel N; so N = Hom_E(N^Q,Q) and these Ext groups vanish. Conversely start from a projective resolution P_n → ⋯ → P₁ → N^Q → 0 over E and
apply Hom_E(−,Q); the result is exact with kernel N by the hypotheses, and Hom_R(−,Q) of it is the resolution
again, hence exact. ∎
Definition status: this is the definition of relative dominant dimension with respect to a module as I remember
it from Cruz ("An integral theory of dominant dimension of Noetherian algebras" and the sequel on relative
dominant dimension with respect to a module) and it specializes to Koenig–Slungård–Xi's / Müller's when Q is
faithful projective-injective **[M]** (web check: see §6). The equivalences above do not depend on the source:
(d), (d′) are proved with the definition as stated.

**Side warning [P].** The task's "relative to the projective module eB" must be read on the correct side.
With S a *right* simple, the projective form (d′) lives on the *left* (Be), the right form (d) uses the
*injective* D(Be). The statement "eB-domdim B_B = ∞" (right projective eB) is by Lemma 1 equivalent to
B ≅ End_A(_A eB) and Ext^{>0}_A(_A eB, _A eB) = 0, i.e. to infinite grade of the **left** simples killed by e.
For the recorded B only the right-simple statement is known. When add D(Be) = add(eB), e.g. for gendo-symmetric
algebras (portrait draft: eΓ ≅ D(Γe)), form (d) is itself a statement about the projective module eB.

**Theorem 2 (finite level) [P].** Put g = min{grade S : S ∈ 𝒮} ∈ {0,1,…,∞}. Then
  g = grade(B/BeB) = inf{i : Extⁱ_B(B/BeB,B) ≠ 0} = inf{n : Iⁿ ∉ add D(Be)}, and
  g ≥ 1 ⟺ η_B injective (Be faithful);  g ≥ 2 ⟺ B ≅ End_A(Be);
  for g ≥ 2: Extⁱ_A(Be,Be) = 0 for 1 ≤ i ≤ g−2 and Ext^{g−1}_A(Be,Be) ≅ Ext^g_B(B/BeB,B) ≠ 0 (if g < ∞).
So the relative dominant dimension of (d), (d′) equals g, and equals inf{i ≥ 1 : Extⁱ_A(Be,Be) ≠ 0} + 1 when ≥ 2.
*Proof.* Extⁱ(−,B) vanishes for i < g on all 𝒮-filtered modules, and Ext^g(−,B) is left exact on them; a simple of
grade g is a quotient of B/BeB, so Ext^g(B/BeB,B) ≠ 0. By dévissage along the cohomology of 𝒬 ∈ D^{≤0}:
H^i RHom_B(𝒬,B) = 0 for i < g and H^g RHom_B(𝒬,B) = Ext^g_B(B/BeB,B) (the pieces H^{−j}(𝒬)[j], j ≥ 1, contribute
Ext^{g−j} and Ext^{g−j−1}, which vanish). Read (T) for X = B: H^i(cone η_B) = H^{i+1}RHom_B(𝒬,B). ∎
Literature: this is the case X = B of the Auslander–Platzeck–Todorov theorem on idempotent ideals
(Extʲ_B(B/BeB,X) = 0 for 0 ≤ j ≤ k+1 ⟺ Extⁱ_B(Y,X) ≅ Extⁱ_A(Ye,Xe) for all Y, i ≤ k ⟺ I⁰,…,I^{k+1} ∈ add D(Be))
**[M]**, **not verified**: the part of that paper with this statement was not read, the three-way "⟺" was seen in
no source, and a secondary restatement has the index range shifted by one; the proof of Theorem 2 above does not use
it. Müller's theorem is the case eB faithful projective-injective **[M]** (Müller's own text not read; two filed
arXiv sources quote it as "Müller, Lemma 3" with the indexing used here). So Theorem 1 is expected to be the k = ∞
case of a classical theorem; what is new is only reading it as the statement about the recorded example.

**Corollary 3 (finite global dimension ⟹ finite faithfulness) [P].** If a nonzero module Z has finite
projective dimension n then Extⁿ_B(Z,B) ≠ 0, so grade Z ≤ n. Hence if (a) holds and BeB ≠ B then **every
nonzero Z with Ze = 0 has infinite projective dimension**, gl.dim B = ∞, B is not quasi-hereditary, and no nonzero
object of D^b(mod B) killed by e is perfect. Conversely for gl.dim B < ∞ and e with BeB ≠ B the relative dominant
dimension is g ≤ min{pd S : S ∈ 𝒮} ≤ gl.dim B.
*Proof.* Extⁿ_B(Z,−) is right exact and nonzero, so Extⁿ(Z,B^m) ≠ 0 for a surjection B^m → X with Extⁿ(Z,X) ≠ 0. ∎

**Classical case and the conjectures.**
- If add D(Be) is the class of all projective-injective right modules (Morita–Tachikawa situation: Be a
  generator-cogenerator over A), then (d) is "dom.dim B = ∞", g = dom.dim B, and Theorem 2 is Müller's theorem
  dom.dim B = inf{i ≥ 1 : Extⁱ(V,V) ≠ 0} + 1 for V = Be **[M]**.
- Nakayama conjecture: dom.dim B = ∞ ⟹ B self-injective **[M, standard]**.
- Generalized Nakayama conjecture for B (right side): every indecomposable injective occurs in the minimal
  injective coresolution of B_B. **[P]** GNC_r(B) ⟺ no idempotent e with BeB ≠ B satisfies (a)–(e) ⟺ no
  idempotent e with 𝒮 ≠ ∅ does. (If S has infinite grade take e = 1 − e_S; conversely BeB ≠ B means 𝒮 ≠ ∅.
  For e ≠ 1 with BeB = B, 𝒮 = ∅ and (a) is empty, so "e ≠ 1" must be read as "eB is not a progenerator".) GNC ⟹ NC: if dom.dim B = ∞ and B is not self-injective, some I(S) is not projective
  and never occurs.
  So: **GNC_r(B) says that B is not an ∞-faithful cover of any proper corner eBe.**

## 2. What an ∞-cover is, in one line

Under (a)–(e) (with V = Be = A ⊕ M, M = (1−e)Be):  B = REnd_A(A ⊕ M), concentrated in degree 0.
The right B-modules N with Extⁱ_B(X,N) ≅ Extⁱ_A(Xe,Ne) for all X, i are exactly those with
RHom_B(S,N) = 0 for all S ∈ 𝒮 (same proof, N ∈ D⁺(B)) **[P]**.

## 3. Consequences for the recorded example (B, S), e = 1 − e_S, A = eBe, M = e_S B e

Recorded: RHom_B(S,B) = 0; P = e_S B → S with kernel K; 0 → S → Y → K → 0 the nonsplit extension, Y the witness.

**(i) Duality is computed on the corner [P].** RHom_B(X,B) ≅ RHom_A(Xe, Be) for all X ∈ D(B), as complexes of
left B-modules. (Theorem 1 (c).) Since Se = 0: **Pe = Ke = Ye = M.** Hence

    RHom_B(Y,B) ≅ RHom_B(K,B) ≅ RHom_B(P,B) ≅ RHom_A(M, A ⊕ M) = Be_S   (degree 0).

So Y* = K* = P* = Be_S, Ext^{>0}_B(Y,B) = Ext^{>0}_B(K,B) = 0 are one fact, and it is the ARC property
Ext^{>0}_A(M, A⊕M) = 0 of the corner module. The Schur functor cannot tell P, K, Y apart; they are three
B-lifts of M. Among them P is the local one: j_*M = RHom_A(Be, e_S Be) = e_S B = P (the e_S-summand of (b)), and
η_Y : Y → j_*j^*Y is the composite Y ↠ K ↪ P (kernel S, cokernel S), so (T) for Y reads RHom_B(𝒬,Y) → Y → P →
with RHom_B(𝒬,Y) having cohomology S in degrees 0 and 1.
Already recorded (claim arc:384, in the split basic quadratic setting): Y, K = rad P, P are the left,
intermediate and right extensions of M, i.e. Y = M ⊗_A eB = H⁰(j_!M), K = image(j_!M → j_*M), P = j_*M. New here
is only the consequence for duality: the three have the same derived B-dual, computed over the corner.

**(ii) Where j_* is fully faithful with image ⊇ perf B [P].** j_* = RHom_A(Be,−) is fully faithful on all of D(A)
(any recollement). Under (b) it sends Be = A ⊕ M to B, hence restricts to a triangle equivalence

    thick_{D^b(mod A)}(A ⊕ M)  ≃  perf B,      inverse (−)e,

and thick(A ⊕ M) is the smallest such subcategory; perf A ↔ thick(eB). Passing to Verdier quotients
(fully faithful because perf A ⊂ thick(A⊕M) ⊂ D^b(mod A) are thick):

    perf B / thick(eB)  ≃  thick_{D_sg(A)}(M)  ⊂ D_sg(A).

**[S]** The left side is, up to direct summands, perf(𝒬) (Neeman–Thomason localization; this is the
"relative singularity category" of Kalck–Yang for the pair (B,e) **[M]**), so 𝒬 = B/ᴸBeB ≅ REnd_{D_sg(A)}(M):
H⁰ = \underline{End}_A(M) = B/BeB, Hom_{D_sg(A)}(M,M[i]) = 0 for i > 0 and
Hom_{D_sg(A)}(M,M[−i−1]) = Tor_i^A(M, M*) for i ≥ 1, where M* = eBe_S = Hom_A(M,A) (𝒬 = e_S𝒬e_S up to
quasi-isomorphism). Consistent with claim arc:136, whose hypothesis "no negative singular self-maps" is exactly
"BeB stratifying". The simple S is not in perf B; it is the simple
H⁰(𝒬)-module of the non-positive dg algebra 𝒬 (compare the silting / simple-minded note 193615).

**(iii) Uniqueness [P].** Given the corner data, B is unique: B = End_A(A ⊕ M) by (b), with no choice. But the
corner does not determine the cover: covers (B,e) of A with double centralizer property ↔ generators V of mod A
up to add (B = End_A(V)), and ∞-faithful ones ↔ self-orthogonal generators V = A ⊕ M′. If (A,M) is an ARC pair so
is (A,ΩⁿM) for every n ≥ 0 (Extⁱ(ΩM,A) = Ext^{i+1}(M,A) = 0; Extⁱ(ΩM,ΩM) ≅ Ext^{i+1}(M,ΩM) ≅ Extⁱ(M,M) = 0 for
i ≥ 1, using Ext^{≥1}(M,proj) = 0), and the ΩⁿM are pairwise non-isomorphic in the stable category: for
n > m, \underline{Hom}_A(ΩⁿM,ΩᵐM) ≅ Ext^{n−m}_A(ΩᵐM,ΩᵐM) = 0 (Extʲ_A(X,N) = \underline{Hom}_A(ΩʲX,N) whenever
Extⁱ_A(X,A) = 0 for 1 ≤ i ≤ j: a map ΩʲX → N factors through a projective iff it factors through
ΩʲX ↪ P_{j−1}, because Ext¹(Ω^{j−1}X,A) = 0), while \underline{End}(ΩᵐM) ≠ 0 since pd M = ∞ (Corollary 3 applied
to A: finite pd would give Ext^{pd}(M,A) ≠ 0). So **one corner A with one nontrivial ∞-cover has infinitely many
∞-covers B_n = End_A(A ⊕ ΩⁿM), pairwise inequivalent as covers** (an equivalence of covers preserves
add F(B) = add(A ⊕ ΩⁿM)). They are all derived equivalent: thick(A ⊕ ΩⁿM) = thick(A ⊕ M) ≃ perf B by (ii), and the
object of perf B corresponding to A ⊕ ΩⁿM is a tilting complex with endomorphism ring B_n (Rickard **[M]**). Rouquier's uniqueness theorem (two 1-faithful *highest-weight* covers of the same algebra
with compatible orders are equivalent **[M]**) does not apply: by Corollary 3, gl.dim B = ∞, so B is not
quasi-hereditary and there are no standard modules to be faithful on. Nothing more is claimed.

**(iv) Deformations [P], one direction only.** Rouquier's deformation statement (source-checked, see the top of this note: over a regular base ring with split
semisimple generic algebra, if every closed fibre is a 0-faithful cover then the cover is 1-faithful) raises
faithfulness by one using a semisimple generic fibre; here no fibre is semisimple and the special fibre is already
∞-faithful, so it gives nothing. What can be proved is the opposite, semicontinuity:

*Proposition 4.* Let R be a regular local ring with residue field k and fraction field K, A_R an R-algebra and V_R
an A_R-module, both finitely generated projective over R, with A_R ⊗ k = A and V_R = A_R ⊕ M_R, M_R ⊗ k = M. If
Ext^{>0}_A(V,V) = 0 then Ext^{>0}_{A_R}(V_R,V_R) = 0, B_R := End_{A_R}(V_R) is R-projective with B_R ⊗ k = End_A(V),
and Ext^{>0}_{A_K}(V_K,V_K) = 0 with End = B_R ⊗ K.
*Proof.* Let P_• → V_R be a resolution by finitely generated projective A_R-modules and C := Hom_{A_R}(P_•,V_R) =
RHom_{A_R}(V_R,V_R), a complex of R-projectives in degrees ≥ 0 with finitely generated cohomology. With Kos the
Koszul resolution of k (finite, free): C ⊗ᴸ_R k = C ⊗_R Kos ≃ Hom_{A_R}(P_•, V_R ⊗ k) (V_R is R-flat, P_i
projective, Kos finite) = Hom_A(P_• ⊗_R k, V) = RHom_A(V,V) (P_• ⊗_R k resolves V because P_i, V_R are R-flat)
= End_A(V) in degree 0.
Claim: if C ∈ D⁺(R) has finitely generated cohomology and C ⊗ᴸ_R k is concentrated in degree 0, then C is a
free module in degree 0. Induction on d = dim R; d = 0 is trivial. Let x be part of a regular system of
parameters, R′ = R/x, C′ = cone(x : C → C); then C′ ⊗ᴸ_{R′} k = C ⊗ᴸ_R k, so C′ is a free R′-module in degree 0.
From Hⁱ(C) —x→ Hⁱ(C) → Hⁱ(C′) → H^{i+1}(C) —x→: x is surjective on Hⁱ(C) for i ≠ 0, so Hⁱ(C) = 0 for i ≠ 0
(Nakayama); x is injective on H⁰(C) and H⁰(C)/x = H⁰(C′) is free over R/x, so H⁰(C) is free.
Flat base change to K gives the last assertion. ∎
So **∞-faithfulness is open in flat families of pairs (A,V)**: every flat deformation of the recorded pair
(eBe, Be) is again an ∞-cover, and is an ARC counterexample at the generic point unless M_K becomes projective.
Consistent with the q-family: self-orthogonality holds for q of infinite order and at the generic q, fails at
roots of unity (closed points). **[S]** for this consistency remark. No statement about which deformations exist.

**(v) Which objects have infinite grade [P] (added by the lead, 2026-12-08; not audited).** Assume (a)–(e) and let
thick(𝒮) ⊂ Dᵇ(mod B) be the thick subcategory generated by the simples killed by e.

*Corollary 6.* (1) An object X of Dᵇ(mod B) has infinite grade if and only if RHom_A(Xe, Be) = 0, that is,
RHom_A(Xe, A ⊕ M) = 0 for M = (1−e)Be. (2) X lies in thick(𝒮) if and only if Xe = 0 in Dᵇ(mod A). (3) Every object
of Dᵇ(mod A) is Xe for some X in Dᵇ(mod B). (4) Hence the objects of infinite grade in Dᵇ(mod B) are exactly
thick(𝒮) if and only if Dᵇ(mod A) has no nonzero object N with RHom_A(N, A ⊕ M) = 0. (5) In particular this holds
when A has no nonzero object of infinite grade, for example when the finitistic dimension of Aᵒᵖ is finite (claim 199).

*Proof.* (1) is (i) above: RHom_B(X,B) ≅ RHom_A(Xe,Be). (2) The functor (−)e is exact, so Xe = 0 means that every
cohomology module of X is killed by e; such a module is a B/BeB-module, hence filtered by simples in 𝒮, and a bounded
complex lies in the thick subcategory generated by its cohomology modules. The converse is clear. (3) Represent N by
a bounded complex of A-modules and apply −⊗_A eB termwise; since (L⊗_A eB)e = L for every A-module L, the result X
is a bounded complex of finite-dimensional B-modules with Xe = N. (4) If X has infinite grade and is not in
thick(𝒮), then N = Xe is nonzero by (2) and RHom_A(N, A⊕M) = 0 by (1). Conversely, for such N take X as in (3); it has
infinite grade by (1) and is not in thick(𝒮) by (2). (5) An object N with RHom_A(N, A⊕M) = 0 has RHom_A(N,A) = 0. ∎

*Corollary 7 (self-injective corner) [P].* Let Λ be self-injective, M a module with Extⁱ_Λ(M,M) = 0 for i > 0,
Γ = End_Λ(Λ ⊕ M) and e the projection onto Λ. Then the objects of infinite grade in Dᵇ(mod Γ) are exactly the
bounded complexes whose cohomology modules are killed by e, that is, are modules over the stable endomorphism
algebra Γ/ΓeΓ of M. *Proof.* (Γ,e) satisfies (a)–(e) by Theorem 5(1) below (its proof does not use this corollary),
and A = Λ. If N ≠ 0 in Dᵇ(mod Λ), then RHom_Λ(N,Λ) has cohomology Hom_Λ(H^{−i}(N),Λ) because Λ is injective, and this
is nonzero because Λ is a cogenerator. So (4) applies. ∎

This covers the algebras Γ = End_T(T ⊕ W) over the symmetric algebras T(A), T(B) of the thread, which refute the
Nakayama conjecture: there the objects of infinite grade are completely known, and they are the complexes supported
at the new vertex. One inclusion (modules killed by e have infinite grade) is already recorded
(tachikawa-i-proof:11; claims 136, 296 and 425 of this thread); the equality is the added part. The dg algebra 𝒬 of (ii) is recorded as claim 319.

So the question whether the recorded B has objects of infinite grade outside thick(S) is a question about the
corner A = eBe alone: it asks for an object of infinite grade over A that is also left orthogonal to M. Each simple
of infinite grade is removed by passing to its corner, and the question repeats there with one simple fewer.

## 4. The opposite direction: ARC as a statement about covers

**Theorem 5 [P].** Let Λ be a finite-dimensional algebra.
(1) If Ext^{>0}_Λ(M, M ⊕ Λ) = 0, V = Λ ⊕ M, B = End_Λ(V), e = projection onto Λ, then eBe = Λ, Be = V as
    B–Λ-bimodule, and (B,e) satisfies (a)–(e): B is an ∞-faithful cover of Λ. B/BeB = \underline{End}_Λ(M), so
    the cover is trivial (BeB = B, F a Morita equivalence) ⟺ M is projective.
(2) Conversely every pair (B,e) with eBe ≅ Λ satisfying (a) is of this form with M = (1−e)Be.
(3) Hence: **ARC holds for Λ ⟺ every ∞-faithful cover (B,e) of Λ is trivial (BeB = B).** And the atlas
    Theorem A: GNC_r(B) ⟺ B is a nontrivial ∞-faithful cover of none of its corners.
*Proof.* (1) eBe = End_Λ(Λ) = Λ, Be = Hom_Λ(Λ,V) = V, so (b) reads End_Λ(V) = B, Ext^{>0}_Λ(V,V) = 0. BeB = maps
V → V factoring through add Λ; on the corner (1−e)B(1−e) = End_Λ(M) the quotient is \underline{End}_Λ(M), and
BeB = B ⟺ 1_M factors through a projective. (2) By (b), Be = Λ ⊕ (1−e)Be is self-orthogonal with End = B.
(3) from (1), (2): if ARC holds, M is projective, V is a progenerator, BeB = B. ∎

**Comparison with the classical covers.** In every classical case the cover has finite global dimension, so by
Corollary 3 the faithfulness is finite:
- Schur algebra S(n,r) → kΣ_r (n ≥ r, char p ≤ r): dom.dim S(n,r) = 2(p−1) (Fang–Koenig) **[M]**; by Theorem 2 /
  Müller this says Extⁱ_{kΣ_r}(E^{⊗r},E^{⊗r}) = 0 for 1 ≤ i ≤ 2p−4 and ≠ 0 for i = 2p−3; the Schur functor is
  (p−3)-faithful on Weyl-filtered modules (Hemmer–Nakano, Kleshchev–Nakano) **[M]**.
- Category 𝒪₀ → coinvariant algebra C (Soergel's functor 𝕍): fully faithful on projectives (Struktursatz), and the
  blocks have dominant dimension 2 (Koenig–Slungård–Xi) **[M]**, i.e. Ext¹_C(𝕍P,𝕍P) ≠ 0: a 0-cover, not a 1-cover
  for projectives.
- General bound **[P]** (Corollary 3): a cover B of finite global dimension with BeB ≠ B has relative dominant
  dimension ≤ min{pd S : S ∈ 𝒮} ≤ gl.dim B. For eB faithful projective-injective this is the folklore
  dom.dim B ≤ gl.dim B for non-self-injective B **[M]**.
- Rigidity dimension (Chen–Fang–Kerner–Koenig–Yamagata) **[M]**: rig.dim Λ = sup{dom.dim End_Λ(V) : V
  generator-cogenerator, gl.dim End_Λ(V) < ∞} measures how faithful a finite-global-dimension cover of Λ can be;
  each such cover has finite dominant dimension by the bound above. I do not remember a theorem bounding rig.dim
  for all self-injective Λ and claim none.
- Fang–Koenig for gendo-symmetric Γ **[M]**: dom.dim Γ = sup{n : Extⁱ_Γ(DΓ,Γ) = 0, 1 ≤ i ≤ n−2}-type formula
  (portrait draft, item (f), partly web-checked there). It bounds nothing when all Ext vanish.

**Application to Γ = End_T(T ⊕ W) (portrait draft) [P].** T symmetric, W nonprojective with Ext^{>0}_T(W,W) = 0
(then Ext^{>0}(W,T) = 0 too). Theorem 5 (1): Γ is a nontrivial ∞-faithful cover of T; here D(Γe) ≅ eΓ, so (d) is
the classical dom.dim Γ = ∞. By Corollary 3, **gl.dim Γ = ∞**: every simple of Γ/ΓeΓ = \underline{End}_T(W) ≠ 0
has infinite grade, hence infinite projective dimension. So Γ is not quasi-hereditary, and none of the
finite-global-dimension theories (Rouquier covers, Fang–Koenig for quasi-hereditary algebras with duality,
rigidity dimension) applies; they are exactly the theories in which faithfulness must be finite.
Clean summary: **nontrivial ∞-faithful cover ⟹ infinite global dimension; ARC for Λ ⟺ no such cover of Λ.**

## 5. Three lines to remember

1. "S has infinite grade" ⟺ B = REnd_{eBe}(Be) ⟺ the Schur functor (−)e computes all Ext into projectives
   ⟺ the minimal injective coresolution of B_B never uses I(S) ⟺ B is local for the recollement of e. At finite
   level: relative dominant dimension = grade(B/BeB) = (first self-Ext of the corner module Be) + 1.
2. ARC for Λ ⟺ Λ has no nontrivial ∞-faithful cover; GNC for B ⟺ B is a nontrivial ∞-faithful cover of no corner.
   A nontrivial ∞-cover has infinite global dimension, so quasi-hereditary cover theory never reaches it.
3. In the recorded example P, K, Y all restrict to the same corner module M, and Y* = K* = P* = Hom_A(M, A⊕M):
   the witness's vanishing Ext^{>0}_B(Y,B) *is* the ARC property of M; perf B = thick(A ⊕ M) inside D^b(mod A).

## 6. Literature status

Web searches done on 2026-12-08 (search-result level; no paper was opened, theorem numbers unchecked):
- **[W] Cruz's relative dominant dimension with respect to a module Q**: sequences 0 → M → Q₁ → ⋯ → Q_n with
  Q_i ∈ add Q that remain exact under Hom_A(−,Q) (over a ground ring R also (A,R)-exact). Confirmed in substance
  from T. Cruz, "On split quasi-hereditary covers and Ringel duality" (arXiv:2210.09344; Forum Math. Sigma) and
  Cruz–Erdmann, "Quasi-hereditary covers of Temperley–Lieb algebras and relative dominant dimension"
  (arXiv:2212.00099). The exact indexing convention of Q-domdim was not read; Lemma 1 and (d′) use the definition
  as stated in this file. Those papers use the invariant exactly to measure the faithfulness (Hemmer–Nakano
  dimension) of quasi-hereditary covers.
- **[W, reference only]** Auslander–Platzeck–Todorov, "Homological theory of idempotent ideals", Trans. AMS 332
  (1992) 667–692 exists and treats Λ/𝔄, Λ, End(P); the precise Ext statement quoted after Theorem 2 is still
  **[M]** (restated in McMahon arXiv:2102.01584, Prop. 1.1 of APT, not read).
- **[W]** Schur algebras: a non-simple block of S(n,r) (n ≥ r, char p) has dominant dimension 2(p−1) (seen in a
  Math. Z. 2021 abstract-level snippet; original attribution Fang–Koenig stays **[M]**). The value p−3 for the
  Hemmer–Nakano dimension was **not** confirmed by the search: **[M]**.
- **[W]** Cruz, "On Noetherian algebras, Schur functors and Hemmer–Nakano dimensions" (arXiv:2208.00291): the
  covers with double centralizer property coming from a projective-injective are exactly those with dominant
  dimension ≥ 2 (snippet). Consistent with Theorem 2, g ≥ 2 ⟺ B ≅ End_A(Be).
- Not searched (all **[M]**): Rouquier's definitions and his uniqueness / deformation theorems (q-Schur algebras
  and complex reflection groups, §4); Koenig–Slungård–Xi (dom.dim of blocks of 𝒪 is 2); Müller; Kalck–Yang
  relative singularity categories; Chen–Fang–Kerner–Koenig–Yamagata rigidity dimension; Rickard.

Honest summary of novelty: Theorems 1, 2 and Corollary 3 are the "all degrees" case of classical statements
(Auslander–Platzeck–Todorov, Müller) and of repository claims arc:136, tachikawa-i-proof:11,
homological-implications:84 in special cases. The gain is the uniform language and the consequences in §3–§4,
not a new theorem about idempotents.
