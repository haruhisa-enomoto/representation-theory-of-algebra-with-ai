# A witness is the cone of a periodicity operator that is invertible on one side only

Date: 2026-12-08T19:29:55+09:00
Agent: Claude Fable 5.2 subagent (periodicity operators) in the lead's 19:00–20:30 JST sprint of 2026-12-08; promoted by the lead without independent audit.
Status: proved/agent for the statements marked proved; literature statements carry their own labels (verified today or from memory). Not independently audited, not owner-checked.

Literature check route: where this note says that a source was verified, checked or confirmed on 2026-12-08, the statement was read on a public web page (an arXiv page or a search result), not through the repository's literature workflow (docs/LITERATURE.md), unless a path under references/ with a line range is given. No source was filed and no TeX line locator was recorded for those checks. They are at discovery level and do not support the status proved/literature.

Source check through the repository copy, 2026-12-08 (lead): Erdmann–Holloway–Snashall–Solberg–Taillefer, arXiv:math/0311311v1, filed TeX `references/items/arxiv/math-0311311v1/source/arxiv-source.tex`. Lines 239–244: assumption Fg1 (a graded subalgebra H of HH*(Λ), commutative noetherian, with H⁰=Z(Λ)). Lines 374–376: assumption Fg2 (Ext*_Λ(Λ/r,Λ/r) is a finitely generated H-module). Lines 346–353 (prop:globalfingen): this is equivalent to Ext*_Λ(M,N) being finitely generated over H for all finitely generated M, N. Lines 386–391 (thm:main1(a)): Fg1 and Fg2 imply that Λ is Gorenstein. Line 819, read only in part: a module of complexity one is a direct sum of periodic modules (the full hypotheses of that statement were not read). The corollary on modules with Ext^i(M,M⊕Λ)=0 quoted in section 3 was not re-checked in this way.

Overlap with earlier claims (keyword check of all threads' claim catalogs on 2026-12-08, statements only; bare numbers are claims of this thread). Already recorded: the central extension and its freeness criterion (316, 331, 379), the cone of a degree-two polynomial generator over a symmetric algebra (37, 45, 386), non-finite generation by the same growth argument (finite-stage-auslander-gorenstein-proof:5). Added here and recorded as claim 436: the operator and exact sequence for a non-regular central element, the cone criterion in any triangulated category, and the unit statement under (Fg). A second reading of the catalogs on the same evening found further related earlier claims; they are listed in the Dependencies line of the claim and in the table at the end of the overview note 2026-12-08-195437.

Status labels are per statement. Conventions: k a field, algebras finite-dimensional, right modules, D = Hom_k(−,k), ν = −⊗ᴸ DB, Σ = suspension. In stmod Λ, Σ = Ω⁻¹.

## 0. Overlap check (grep of notes and CLAIMS.md)

Already recorded:
- Claim 386 and notes `2026-11-18-095710-the-cone-of-a-polynomial-self-extension...`,
  `2026-12-08-152634-the-cone-of-a-polynomial-generator-...`: for a symmetric algebra and a stable brick X with
  Ext^{≥0}(X,X) = k[t], |t| = d ≥ 2, the cone of t has stable self-maps in degrees {1−d, −1, 0, d−2}; d = 2 gives a
  witness. This is Task 2 **in the special case Ê^{≥0} = k[t], symmetric**.
- The companion atlas note (an-atlas-of-features-forced-on-an-algebra-with-a-simple-of-infinite-grade): (Fg) must fail (cites EHSST), S is never eventually periodic,
  S-Betti numbers unbounded over finite fields.
- "Eisenbud" occurs in 3 notes, only as an author name in unrelated citations. "Gulliksen": 0 hits.

New here (not found by grep):
- Theorem 1: the Gysin/Eisenbud long exact sequence for a **non-regular** central element, with the exact hypothesis
  (H); the recorded (A,B,k) is an instance because A → k is a homological epimorphism.
- Theorem 2: the cone criterion for an arbitrary (X,t) in any triangulated category, as an "iff", no polynomial or
  symmetry assumption.
- Theorem 3: a short self-contained proof that (Fg) forces "Ext finitely generated over k[t] ⇒ t is a Tate unit",
  and the exact failing statement for T(B) and B: Ext*(S, top) is not finitely generated over Ext*(S,S) = k[t].
- Proposition 3.4: t lies in the image of HH² iff the extension A → B is induced from a first-order deformation of B.
- Proposition 4.2: Betti numbers of the witness = failure of t-periodicity of the Betti numbers of S.

---

## 1. Eisenbud operator for a non-regular central element

Setting. A any ring (here: finite-dimensional algebra), h ∈ A central, B = A/hA, (0:h) = {a : ha = 0}
(a two-sided ideal), C = A/(0:h). The map a ↦ ha is an isomorphism of A-bimodules C ≅ hA.

**Lemma 1.1 (proved).** For every right B-module M:
Tor^A_1(M,B) ≅ M ⊗_A C = M/M·(0:h), and Tor^A_i(M,B) ≅ Tor^A_{i−1}(M,C) for i ≥ 2.

Proof. Apply M ⊗_A − to 0 → hA → A → B → 0. The map M ⊗_A hA → M ⊗_A A = M sends m ⊗ ha to mha = 0.
So Tor_1^A(M,B) = M ⊗_A hA ≅ M ⊗_A C, and the higher Tor shift by one. ∎

**Hypothesis (H) on M:** M·(0:h) = 0 and Tor^A_i(M,C) = 0 for all i ≥ 1. (Equivalently M ⊗ᴸ_A C ≅ M.)

By Lemma 1.1, (H) holds iff M ⊗ᴸ_A B has cohomology only in degrees 0 and −1 and Tor_1^A(M,B) → M ⊗_A C = M/M(0:h)
is M itself. So (H) is the exact condition, not just a sufficient one.
- h regular: (0:h) = 0, C = A, (H) holds for every B-module. This is the classical case
  (Gulliksen 1974, Eisenbud 1980, Avramov; from memory, not source-checked).
- A → C a homological epimorphism: (H) holds for every C-module.

**Theorem 1.2 (proved).** Let M be a right B-module with (H). Then:
1. There is a canonical triangle in D(B)
   M[1] → M ⊗ᴸ_A B —ε→ M —t_M→ M[2],
   ε the counit. This defines t_M ∈ Ext²_B(M,M), natural in M among modules with (H).
   Equivalently M ⊗ᴸ_A B ≅ cone(t_M : M[−2] → M)[1].
2. For every N ∈ D(B) there is a long exact sequence
   … → Ext^{n−2}_B(M,N) —∘t_M→ Ext^n_B(M,N) —res→ Ext^n_A(M,N) → Ext^{n−1}_B(M,N) —∘t_M→ Ext^{n+1}_B(M,N) → …
3. (Induced objects.) For L ∈ D(A), every morphism f : L ⊗ᴸ_A B → M[n] in D(B) satisfies t_M[n] ∘ f = 0.
   Conversely the fibre of t_M is the induced object M ⊗ᴸ_A B (up to shift).

Proof. 1. X = M ⊗ᴸ_A B has H⁰ = M, H⁻¹ ≅ M (B-linearly: the right action is through the factor B), and nothing
else, by Lemma 1.1 and (H). The truncation triangle τ^{≤−1}X → X → H⁰X → is the claim. Naturality: truncation
and the isomorphism of Lemma 1.1 are natural.
2. Apply Hom_{D(B)}(−, N[n]) and use Hom_{D(B)}(M ⊗ᴸ_A B, N[n]) = Hom_{D(A)}(M, N[n]).
3. By adjunction f = ε[n] ∘ (f♭ ⊗ᴸ_A B) for some f♭ : L → M[n] in D(A), and t_M ∘ ε = 0. ∎

Remark (weaker hypothesis). If only Tor^A_{≥1}(M,C) = 0, the same proof gives t_M : M → (M/M(0:h))[2] and the
sequence with Ext^{n−2}_B(M/M(0:h), N) in the first slot.

Definition (t_M without the Tor condition). If only M·(0:h) = 0, then still H⁰ = M and H⁻¹ ≅ M for
X = M ⊗ᴸ_A B (Lemma 1.1). Define t_M ∈ Ext²_B(M,M) by the triangle M[1] → τ^{≥−1}X → M —t_M→ M[2].
Under (H) this is the t_M of Theorem 1.2.

Remark (class of the extension; standard, from memory). If h² = 0, then A → B is a square-zero extension with
kernel bimodule hA ≅ C, class θ ∈ HH²(B, C). Then t_M is the image of θ in Ext²_B(M, M ⊗_B C) = Ext²_B(M,M)
(first k-invariant of M ⊗ᴸ_A B). I do not reprove this in general; what is needed for M = k is proved in
1.3(5) and 1.4 without it.

**Proposition 1.4 (proved; converse, and the construction of A from (B,t)).** Let h ∈ A be central, h ≠ 0,
hI = Ih = 0 for an augmentation ideal I = ker(A → k), B = A/(h), S = k. No assumption on Ext_A.
1. Ext¹_A(k,k) = 0 ⇔ I = I² ⇔ [Ext¹_B(S,S) = 0 and A → B is not split] ⇔ [Ext¹_B(S,S) = 0 and t_k ≠ 0].
2. If Ext¹_B(S,S) = 0 and ∘t_k : Ext^{n−2}_B(S,S) → Ext^n_B(S,S) is bijective for all n ≥ 2
   (i.e. Ext*_B(S,S) = k[t_k]), then Ext^{>0}_A(k,k) = 0. So (H) holds for k afterwards, not as an input.
3. Consequently: if (B,S) has Ext*_B(S,S) = k[t], |t| = 2, and A is the square-zero extension of B by k with
   class θ = t ∈ HH²(B,k) = Ext²_B(S,S), then Ext^{>0}_A(k,k) = 0.

Proof. 1. Ext¹_A(k,k) = D(I/I²). I_A maps onto I_B with kernel kh. If I_B = I_B² then I_A² maps onto I_B, so
either h ∈ I_A² (then I_A = I_A²) or I_A = I_A² ⊕ kh and k ⊕ I_A² is a subalgebra splitting A → B.
For t_k: Ext¹_A(k,k) = Hom(τ^{≥−1}X, k[1]) (lower truncations do not map to k[1]), and the triangle for τ^{≥−1}X
gives 0 → Ext¹_B(S,S) → Ext¹_A(k,k) → ker(∘t_k : Ext⁰_B → Ext²_B) → 0.
2. Induction on m ≥ 1 for Tor^A_m(k,k) = 0. Assume Tor^A_j(k,k) = 0 for 1 ≤ j < m. By Lemma 1.1,
H^{−i}(X) = Tor^A_{i−1}(k,k) = 0 for 2 ≤ i ≤ m, so the fibre of X → τ^{≥−1}X lives in degrees ≤ −m−1 and
Ext^m_A(k,k) = Hom(X, k[m]) = Hom(τ^{≥−1}X, k[m]). The triangle M[1] → τ^{≥−1}X → M → M[2] (M = k) puts this group
between coker(∘t_k : Ext^{m−2}_B → Ext^m_B) and ker(∘t_k : Ext^{m−1}_B → Ext^{m+1}_B), both zero.
3. θ = t ≠ 0, so A → B is not split, so t_k ≠ 0 by 1; Ext²_B(S,S) is a line, so t_k = c·t, c ≠ 0. Apply 2. ∎

**Corollary 1.5 (proved; finite generation over k[t] is finiteness over A).** In the recorded case, for every
N ∈ Dᵇ(mod B): Ext*_A(k,N) is finite-dimensional ⇔ Ext*_B(S,N) is a finitely generated k[t]-module.
In particular pd_A k = ∞ ⇔ Ext*_B(S, B/rad) is not finitely generated over Ext*_B(S,S) = k[t].

Proof. By 1.2(2), Ext*_A(k,N) is an extension of ker(∘t) by coker(∘t) on E = Ext*_B(S,N), which is bounded
below and degreewise finite. If E is finitely generated, coker and the t-torsion are finite-dimensional.
If coker(∘t) is finite-dimensional, E is finitely generated (graded Nakayama), and then ker is finite too. ∎

So "k is an ARC witness of infinite projective dimension over A" and "the local finite generation of
EHSST Cor. 1.3 fails at S over B" are the same statement, seen from the two sides of A → B.

So in the recorded situation the three conditions "Ext^{>0}_A(k,k) = 0", "A → k is a homological epimorphism"
and "Ext*_B(S,S) = k[t_k] is polynomial on the Eisenbud operator of the socle element h" are equivalent.

**Corollary 1.3 (the recorded case; proved from the listed inputs).** Let A → B = A/(h) be the recorded
extension: h central, hI = Ih = 0 for I = ker(A → k), h ≠ 0, and Ext^{>0}_A(k,k) = 0. Then:
1. (0:h) = I, C = k, and A → k is a homological epimorphism (Tor^A_{>0}(k,k) = D Ext^{>0}_A(k,k) = 0; in
   particular I = I²). The modules with (H) are exactly add(k).
2. The sequence of 1.2 with M = N = k has Ext^n_A(k,k) = 0 for n > 0. So Ext¹_B(k,k) = 0 and
   ∘t : Ext^{n−2}_B(k,k) → Ext^n_B(k,k) is bijective for all n ≥ 2. Hence **Ext*_B(S,S) = k[t], |t| = 2**.
   The converse is Proposition 1.4 (it needs a separate argument, since (H) is then not known in advance).
3. For every N ∈ D(B): Ext*_A(k,N) is computed by the two-term "Koszul" sequence of t on Ext*_B(S,N).
   With N = B: RHom_B(S,B) = 0 ⇒ RHom_A(k,B) = 0 ⇒ RHom_A(k,A) = RHom_A(k,kh) = k.
4. k ⊗ᴸ_A B ≅ Z[1], Z = cone(t : S[−2] → S). Let e be the idempotent of S and Y = Ω_A(k) = rad(eA).
   Then Yh = 0, Tor^A_i(Y,B) = Tor^A_{i+1}(k,B) = 0 for i ≥ 1, and Y ⊗_A B = Y. So **Y = Y ⊗ᴸ_A B is induced**,
   k ⊗ᴸ_A B ≅ [Y → eB] (degrees −1, 0), and the Yoneda 2-extension
   0 → kh → rad(eA) → eB → k → 0
   represents ±t. Its left half is the recorded sequence 0 → S → Y → K → 0.
5. θ ≠ 0 and t ≠ 0, so θ = c·t, c ∈ k^×, in HH²(B,k) = Ext²_B(S,S) = k·t.
   (If θ = 0 then A = B ⋉ k and h ∉ I_A², so Ext¹_A(k,k) ≠ 0. If t = 0 then k ⊗ᴸ_A B = k ⊕ k[1] and again
   Ext¹_A(k,k) ≠ 0.)
6. "t acts by zero on Y": by 1.2(3), t ∘ f = 0 for every f : Y → S[n]. In fact more is true:
   Ext^n_B(Y,S) = Ext^n_A(Y,k) = Ext^{n+1}_A(k,k) = 0 for all n ≥ 0, and Ext*_B(S,Y) = k[t]/(t) = k.

Caution. For a central natural transformation t the identity t_{cone(t_X)} = 0 can fail in general; what
always holds is t_{cone}² = 0 (used in Theorem 2). In the recorded case t is only defined on add(k), so
"t = 0 on induced modules" must be read as statement 1.2(3).

---

## 2. One-sided invertibility criterion

Setting. 𝒯 any triangulated category, X ∈ 𝒯, H^n = Hom(X, Σ^n X), d ≥ 1, t ∈ H^d,
Z = cone(t : Σ^{−d}X → X). Write λ : H^j → H^{j+d} for f ↦ (Σ^j t)∘f (left multiplication by t).
For 𝒯 = stmod Λ, Λ selfinjective: H = Ê = Êxt*_Λ(X,X) and Hom(Z,Σ^n Z) = Ext^n_Λ(Z,Z) for n ≥ 1.

**Lemma 2.1 (proved).** Put W^n = Hom(X, Σ^n Z). There are exact sequences
0 → coker(λ : H^{n−d} → H^n) → W^n → ker(λ : H^{n+1−d} → H^{n+1}) → 0,
0 → coker(ρ : W^{n−1} → W^{n+d−1}) → Hom(Z, Σ^n Z) → ker(ρ : W^n → W^{n+d}) → 0,
where ρ is precomposition with t.

Proof. Apply Hom(X, Σ^n −) and then Hom(−, Σ^n Z) to Σ^{−d}X → X → Z → Σ^{1−d}X. ∎

**Theorem 2.2 (proved).** Consider
(a) λ : H^j → H^{j+d} is surjective for all j ≥ 1−d and injective for all j ≥ 2−d;
(b) Hom(Z, Σ^n Z) = 0 for all n ≥ 1.
Then (a) ⇔ [Hom(X, Σ^n Z) = 0 for all n ≥ 1] ⇒ (b). Conversely (b) ⇒ (a) if one of the following holds:
 (i) λ : H^j → H^{j+d} is bijective for j ≫ 0;
 (ii) t = t_X for a natural transformation t : Id → Σ^d on thick(X) commuting with Σ up to sign
      (for example t in the image of HH^d(Λ), or of the graded centre).
Moreover Z = 0 iff t is a unit of H (iff λ is bijective in degrees j = −d and j = 0).

So, under (i) or (ii): **Z is a nonzero self-orthogonal object iff t is not a unit of H and left multiplication
by t is onto H^{m} for every m ≥ 1 and injective on H^{j} for every j ≥ 2−d.**
No centrality of t in H is needed for "⇐"; only left multiplication enters.

Proof. First equivalence and (a) ⇒ (b): Lemma 2.1 (W^n = 0 for n ≥ 1 kills both ends of the second sequence).
(b) ⇒ (a): by Lemma 2.1, (b) says ρ : W^m → W^{m+d} is bijective for m ≥ 1. Under (i), W^m = 0 for m ≫ 0, so
W^m = 0 for m ≥ 1. Under (ii), ρ = ± (t_Z)∘−. We show t_Z² = 0: with a : X → Z, b : Z → Σ^{1−d}X the maps of the
triangle, t_Z∘a = Σ^d a∘t_X = 0, so t_Z = g∘b; then t_Z² = g′∘t_{Σ^{1−d}X}∘b = 0 because t_{Σ^{1−d}X}∘b is two
consecutive maps of the triangle. A bijective map with square zero forces W^m = 0 for m ≥ 1.
Unit: if ts = 1 with s ∈ H^{−d} and λ is injective on H⁰, then t(st − 1) = 0 gives st = 1. ∎

**Check (proved).** Ê = k[t] ⊕ D(k[t])[1], |t| = 2: classes in degrees 0,2,4,… and −1,−3,….
λ : H^{−1} → H^1 = 0 is onto; λ : H^{2m} → H^{2m+2} is bijective for m ≥ 0; λ is injective for j ≥ 0;
H^{−2} = 0, so t is not a unit. Hence Z ≠ 0 and Ext^{>0}(Z,Z) = 0. Lemma 2.1 gives W = k² in degree 0 only, and
Hom(Z,Σ^n Z) = k² for n = 0, −1 and 0 otherwise. This agrees with claim 386.
For |t| = d ≥ 3 the same shape fails (a): λ : H^{−1} → H^{d−1} = 0 is not injective and −1 ≥ 2−d. One gets
Ext^{d−2}(Z,Z) ≠ 0, again as in claim 386.

**Check in D_sg(B) (proved from the inputs).** RHom_B(S,B) = 0 means Hom_{Dᵇ(B)}(S, perf B) = 0, so
Hom_{Dᵇ(B)}(S,−) → Hom_{D_sg(B)}(S,−) is bijective. Hence in D_sg(B) the graded endomorphism ring of S is
H = k[t] with **no negative part** (unlike the Tate ring over T(B)), and thick(S) ⊂ D_sg(B) is perf of the
graded algebra k[t]. Theorem 2.2: (a) holds, t is not a unit; Lemma 2.1 gives W = k in degree 0 and
End*(Z) = k ⊕ k[1], i.e. Λ(u) with |u| = −1. This is the recorded value. For H = k[t] with |t| = d ≥ 1 any d
passes (a), with End*(cone t) in degrees 0 and 1−d. So the restriction d = 2 comes only from Tate duality on the
symmetric side (the dual string D(k[t])[1] must not meet the injectivity window j ≥ 2−d).

**Corollary 2.3 (proved).** Λ selfinjective, X a module without projective summands, t ∈ Ext^d_Λ(X,X), d ≥ 1.
X ≅ Ω^d X through t iff t is a unit of Ê. If the window condition (a) holds and t is not a Tate unit, then
cone(t) is a Tachikawa-II counterexample. Under (i) or (ii) this is "exactly when": Tate cohomology of X is
t-periodic in the window of (a) (onto all positive degrees, injective from degree 2−d on) while X is not
Ω^d-periodic through t.

---

## 3. Why (Fg) excludes this, and what exactly fails

(Fg) for Λ: there is a noetherian graded subalgebra H ⊆ HH*(Λ) with Ext*_Λ(Λ/rad, Λ/rad) a finitely generated
H-module. Source-checked on 2026-12-08 against arXiv:math/0311311 (Erdmann–Holloway–Snashall–Solberg–Taillefer,
*Support varieties for selfinjective algebras*, K-Theory 33 (2004) 67–87): there Fg1 = "H commutative noetherian
graded subalgebra of HH*(Λ) with H⁰ = Z(Λ)", Fg2 = "Ext*_Λ(Λ/r, Λ/r) is a finitely generated H-module";
standing hypotheses: Λ indecomposable, k algebraically closed. The proofs below need only "H noetherian" and
work over any field.

**Lemma 3.1 (proved; folklore under (Fg)).** Assume (Fg). (1) Ext*_Λ(M,N) is a finitely generated H-module for
all finite-dimensional M, N. (2) If Ext^i_Λ(M,M) = 0 for i ≫ 0 then pd M < ∞. (3) ARC holds for Λ; if Λ is
selfinjective, every module with Ext^{≫0}(M,M) = 0 is projective.

Proof. (1) Induction on the lengths of M and N with the long exact sequences; H is noetherian.
(2) H acts on Ext*(M,N) through φ_M : H → Ext*(M,M) and Yoneda product. So Ext*(M, Λ/rad) is a finitely
generated module over the finite-dimensional algebra Ext*(M,M), hence finite-dimensional, hence pd M < ∞.
(3) If 0 < pd M = n < ∞ then Ext^n(M,Λ) ≠ 0. ∎

**Theorem 3.2 (proved).** Let Λ be selfinjective with (Fg), X a module without projective summands,
t ∈ Ext^d_Λ(X,X), d ≥ 1, such that Ext*_Λ(X,X) is finitely generated as a module over k[t] (left or right
multiplication). Then t : Ω^d X → X is a stable isomorphism: X ≅ Ω^d X, t is a unit in Êxt*(X,X), cone(t) = 0.
No centrality of t is needed.

Proof (left case). Finitely generated over k[t]: coker(λ) vanishes in high degrees, and the t-torsion is
finite-dimensional, so ker(λ) vanishes in high degrees. By Lemma 2.1, W^n = 0 for n ≫ 0 and then
Ext^n(Z,Z) = 0 for n ≫ 0. By Lemma 3.1(3), Z = 0 in stmod Λ. Right case: same with Hom(Z, Σ^n X). ∎

Literature version (source-checked, same paper). Prop. 1.4: Fg2 ⇔ Ext*(M,N) finitely generated over H for all
M, N. Cor. 1.3: if Ext^i(M, M⊕Λ) = 0 for all i > 0 and Ext*(M, Λ/r) is a finitely generated H-module, then M is
projective (this is Lemma 3.1 for one module; note the hypothesis is local in M). Thm 1.5: Fg1+Fg2 ⇒ Λ
Gorenstein; variety trivial ⇔ pd M < ∞ ⇔ id M < ∞; dim V_H(M) = complexity of M. Thm 4.3 (Λ selfinjective,
Fg1+Fg2): complexity one ⇒ M is a direct sum of periodic modules and a projective module. Theorem 3.2 is not
stated there in this form; it does not use varieties and needs no algebraically closed field.
Eisenbud, Trans. AMS 260 (1980) 35–64: only the bibliographic record was checked, not the exact sequence.

**Corollary 3.3 (proved from the listed inputs).** T = T(B) and B fail (Fg). The exact failing statement:
**Ext*(S, top) is not a finitely generated module over Ext*(S,S) = k[t]** (over T and over B), although
Ext*(S,S) itself is noetherian. Since all of HH* acts on Ext*(S,−) through φ_S : HH* → Ext*(S,S) = k[t], this
is a direct failure of the second half of (Fg), whatever the image of φ_S is.

Proof. If Ext*_T(S, T/rad) were finitely generated over k[t] (acting by precomposition), then for each simple N
the map ∘t : Ext^n(S,N) → Ext^{n+2}(S,N) would be bijective for n ≫ 0, so Ext^n_T(Z,N) = 0 for n ≫ 0, so Z would
be projective. But Z is a nonprojective T-module. Over B: the same in Dᵇ(mod B) gives Z perfect, but Z ≅ Y in
D_sg(B) and pd Y = ∞. ∎

So the failure is not in Ext(S,S). It is that t ∈ Ext²(S,S) is not a periodicity isomorphism Ω²S ≅ S:
Ê^{−2}(S,S) = D Ê^{1}(S,S) = 0, so t has no Tate inverse.

**Proposition 3.4 (proved; where t lives in Hochschild cohomology).** Let ε : B → k be the augmentation,
I = ker ε. Then Ext²_B(S,S) = HH²(B, k) (k = Hom_k(S,S) as bimodule), φ_S = ε_* : HH²(B,B) → HH²(B,k), and
t = c·θ with θ the class of the square-zero extension 0 → kh → A → B → 0 (Cor. 1.3(5)). There is an exact sequence
HH²(B,B) —φ_S→ Ext²_B(S,S) —δ→ HH³(B, I).
Hence the following are equivalent:
(a) t is in the image of HH²(B) → Ext²_B(S,S);
(b) δ(θ) = 0 in HH³(B,I);
(c) A ≅ Ã/(h·I_Ã) for a first-order deformation Ã of B (an algebra Ã, flat over k[h]/(h²), with Ã/hÃ = B).

Proof. The sequence is the long exact sequence of HH*(B,−) for 0 → I → B → k → 0. HH²(B,B) classifies
first-order deformations; ε_* is pushout of the kernel bimodule B along ε, which is Ã ↦ Ã/hI_Ã. ∎

**Remark 3.5 (proved; a testable necessary condition).** If t = φ_S(η), η ∈ HH²(B), then for every module N and
every g ∈ Ext^n_B(S,N): g∘t = ±φ_N(η)∘g, and for g ∈ Ext^n_B(N,S): t∘g = ±g∘φ_N(η). So if t acts nontrivially
on Ext*_B(S,N) or on Ext*_B(N,S) for some N with Ext²_B(N,N) = 0, then t is **not** in the image of HH²(B).
The same test works over T(B). For N = eB and N = Y it gives no obstruction: Ext²_B(Y,Y) = 0 and indeed
t acts by zero on Ext*_B(S,Y) = k and Ext*_B(Y,S) = 0 (Cor. 1.3(6)).
Also: t is always natural on thick(S) ≅ perf k[t]; the question is only whether it extends to all of Dᵇ(mod B).

Status of (a) for the recorded B: **open**. Nothing above decides it: (Fg) fails in either case by 3.3.
Reading: the class of A → B is by nature a class with coefficients in k (it sees only the point S). It is the
restriction of a global central operator iff the socle element h can be thickened to a first-order deformation
parameter of all of B. In the classical hypersurface case this thickening is the hypersurface itself; here
h is as far from regular as possible ((0:h) = I has codimension one). The geometric dictionary (t ↔ c₁, which
is a global class on CP^∞) suggests (a) could hold, but that is only a heuristic. The same statement and proof
hold for T(B) with the square-zero extension of T(B) by k of class t ∈ Ext²_T(S,S).

---

## 4. Complexity paradox

Inputs: RHom_B(S,B) = 0, Ext*_B(S,S) = k[t], T = B ⋉ DB, P• → S the minimal B-resolution, End(S) = k.

**Proposition 4.1 (proved from the inputs).**
1. S ⊗ᴸ_B DB = D RHom_B(S,B) = 0. So P• ⊗_B T is exact with H₀ = S ⊗_B T = S: the minimal T-resolution of S is
   induced from B, Ω^n_T(S) = Ω^n_B(S) ⊗_B T, and Ext*_T(S,N) = Ext*_B(S,N) for T-modules N. The Betti numbers of
   S over T and over B agree, vertex by vertex.
2. P_e = eB (resp. eT) occurs exactly once in every even degree and never in odd degrees.
3. No syzygy Ω^m_B(S), m ≥ 1, contains S as a submodule (Ω^m ⊆ P_{m−1} and Hom_B(S,B) = 0).
4. S is not Ω-periodic over T, and not eventually periodic over T or over B.
5. If k is finite (or B is defined over a finite subfield), the total Betti numbers of S are unbounded.
   For other fields boundedness is **open**.

Proof. 1. Hom_k(S ⊗_B DB, k) = Hom_B(S,B), derived. Minimality: rad T = rad B ⊕ DB, tops are unchanged.
2. Multiplicity of P_e in P_n is dim Ext^n_B(S,S).
4. Two proofs. (i) If Ω^m_T S ≅ S, then Ω^m_B(S) ⊗_B T is one-dimensional, so Ω^m_B(S) ≅ S, against 3.
(ii) T symmetric gives Ê^{−1−n} = D Ê^n. Period p would give Ê^{p−1} ≅ Ê^{−1} ≠ 0 and Ê^{p} ≅ Ê⁰ ≠ 0, two
consecutive nonzero positive degrees, impossible in k[t], |t| = 2. Over a selfinjective algebra eventually
periodic = periodic. Over B: Ω^{m+p}_B S ≅ Ω^m_B S induces the same over T.
5. Bounded Betti numbers bound dim Ω^n; over a finite field there are finitely many modules of bounded
dimension, so two syzygies coincide, against 4. Betti numbers do not change under field extension. ∎

**Proposition 4.2 (proved; the witness measures the failure of t-periodicity).** For a simple B-module N write
E^n(N) = Ext^n_B(S,N). For n ≥ 1:
dim Ext^n_B(Y,N) = dim Ext^{n+1}_A(k,N) = dim coker(∘t : E^{n−1}(N) → E^{n+1}(N)) + dim ker(∘t : E^n(N) → E^{n+2}(N)).
Since pd_B Y = ∞, for every n ≥ 1 some simple N ≠ S has a nonzero right-hand side. For N = S it is zero.

Proof. Theorem 1.2(2) with M = k, and Ext^n_B(Y,N) = Ext^n_A(Y,N) = Ext^{n+1}_A(k,N) by Cor. 1.3(4). ∎

So the paradox is resolved as follows. "Complexity one" is true only for the S-coordinate of the resolution.
t is a degree-two operator on the whole resolution of S, but it is a periodicity only on the P_e-coordinate.
The other coordinates carry the resolution of the witness Y (equivalently of k over A), and that part never
dies and never becomes periodic.

---

## 5. Summary

Proved here:
- Thm 1.2 / Cor 1.3 / Prop 1.4 / Cor 1.5: Gysin sequence and Eisenbud operator under hypothesis (H)
  (M ⊗ᴸ_A A/(0:h) ≅ M); the recorded (A,B,k) is the case "A → k homological epimorphism";
  Ext^{>0}_A(k,k) = 0 ⇔ Ext_B(S,S) = k[t_k] (both directions); Y = Ω_A(k) is induced and represents t;
  Ext_A(k,N) finite ⇔ Ext_B(S,N) finitely generated over k[t].
- Thm 2.2 / Cor 2.3: cone(t) is nonzero and self-orthogonal iff t is left-bijective in the stated positive
  window and not a Tate unit (converse needs (i) or (ii)).
- Thm 3.2 / Cor 3.3: (Fg) + Ext(X,X) finite over k[t] ⇒ t is a Tate unit; so T(B), B fail (Fg), precisely
  because Ext(S, top) is not finite over Ext(S,S) = k[t].
- Prop 3.4: t ∈ im HH² ⇔ A → B comes from a first-order deformation of B.
- Prop 4.1 / 4.2: induced resolution, non-periodicity, Betti formula for the witness.

Open:
- Whether t lies in the image of HH²(B) (or HH²(T(B))) for the recorded B, i.e. whether δ(θ) ∈ HH³(B,I) vanishes.
- Boundedness of the total Betti numbers of S in characteristic zero.
- The general identification t_M = image of θ (standard, quoted from memory). For M = k only proportionality
  t_k = c·θ, c ≠ 0, is proved (enough for everything above).
- Literature: EHSST statements were source-checked (arXiv:math/0311311). The classical regular-element
  sequence (Gulliksen, Eisenbud, Avramov) is quoted from memory; Theorem 1.2 reproves it.
