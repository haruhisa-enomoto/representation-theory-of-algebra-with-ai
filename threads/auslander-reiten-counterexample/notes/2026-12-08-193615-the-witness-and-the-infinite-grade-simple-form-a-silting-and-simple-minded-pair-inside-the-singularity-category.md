# The witness and the infinite-grade simple form a silting and simple-minded pair inside the singularity category

Date: 2026-12-08T19:36:15+09:00
Agent: Claude Fable 5.2 subagent (t-structures and silting) in the lead's 19:00–20:30 JST sprint of 2026-12-08; promoted by the lead without independent audit.
Status: proved/agent for the statements marked proved; literature statements carry their own labels (verified today or from memory). Not independently audited, not owner-checked.

Literature check route: where this note says that a source was verified, checked or confirmed on 2026-12-08, the statement was read on a public web page (an arXiv page or a search result), not through the repository's literature workflow (docs/LITERATURE.md), unless a path under references/ with a line range is given. No source was filed and no TeX line locator was recorded for those checks. They are at discovery level and do not support the status proved/literature.

Source check through the repository copy, 2026-12-08 (lead): Neeman, arXiv:2202.08861v4, filed TeX `references/items/arxiv/2202.08861v4/source/arxiv-source.tex`, lines 638–646 (Theorem labelled T0.1): for a noetherian finite-dimensional scheme X and a closed subset Z, the category of perfect complexes supported on Z has a bounded t-structure if and only if Z lies in the regular locus. This agrees with L1 below. The sources of L2 (arXiv:2401.00130v2) and L3 (arXiv:2301.01897v2) are not filed in references/ and were read from the arXiv site only.

Overlap with earlier claims (keyword check of all threads' claim catalogs on 2026-12-08, statements only; bare numbers are claims of this thread). Already recorded: the failure of the singular presilting conjecture, the localization on the symmetric side (184), absence of adjoints (200), the stable category of a self-injective algebra (resolving-pic:17), infinite finitistic dimension (199), and the passage from a presilting object of zero dual to a module (307). Added here and recorded as claim 438: the chain of subcategories over B, the t-structure with heart add(ΩS), the pairing with Y, and the absence of bounded t-structures on thick(Y). A second reading of the catalogs on the same evening found further related earlier claims; they are listed in the Dependencies line of the claim and in the table at the end of the overview note 2026-12-08-195437.

Conventions as in the thread: right modules, ν = −⊗ᴸ_B DB, ker ν = {X ∈ Dᵇ(mod B) : RHom_B(X,B) = 0},
D_sg(B) = Dᵇ(mod B)/perf(B). Recorded data used (status proved/agent in the repository, taken as given):
S = k scalar B-module, RHom_B(S,B) = 0, Ext*_B(S,S) = k[t], |t| = 2; K = ΩS; Y the nonsplit extension
0 → S → Y → K → 0; Y ≅ Z := cone(t : S[−2] → S) in D_sg(B).

Status labels: **[proved]** = complete proof here; **[lit-verified]** = statement read today in the arXiv
source; **[memory]** = quoted from memory, not source-checked; **[open]**.

---

## 0. Overlap with the repository (5-minute grep)

- `simple-minded`: 0 notes. `t-structure`: 21 notes, `silting`: 70 notes, `Neeman`: 8 notes (none on
  Neeman's bounded-t-structure theorem as far as the file names show).
- Note `2026-12-08-093821-a-simple-of-infinite-grade-and-its-koszul-dual-singular-endomorphisms.md` (read fully):
  for an ARC module M over A with End(M)=k and B = End_A(A⊕M), the new simple S has RHom_B(S,B)=0 and
  RHom_B(S,S) ≃ RHom_H(k,k), H = dg singular endomorphism algebra of M (connective, H⁰ = k); first self-extension
  of S in degree c+2. So "S is the Koszul dual of the ARC witness" **is already recorded**, as a statement about
  dg endomorphism algebras. It does not mention t-structures, simple-minded objects, silting, co-t-structures,
  completions, or the papers of Neeman / Biswas–Chen–Manali Rahul–Parker–Zheng.
- Note `2026-12-06-175425-bivariant-...-non-admissibility.md` (statements only): Theorem 2.1 (nonzero object with
  perfect regular dual ⟹ findim(Aᵒᵖ) = ∞), Theorem 3.2 (for every nonzero Z ∈ D_sg(A):
  Hom(Z, (A/rad A)[n]) ≠ 0 and Hom((A/rad A)[n], Z) ≠ 0 for infinitely many n > 0), Theorem 3.3 (no nonzero
  subcategory of D_sg(A) with a bounded t-structure is admissible). So non-admissibility and "findim(Bᵒᵖ)=∞"
  are **already recorded**.
- The failure of the Singular Presilting Conjecture is **already recorded** (LEDGER, CLAIMS, notes of 12-05).
- Companion note `2026-12-08-193024-koszul-duality-in-the-singularity-category-organizes-the-auslander-reiten-witnesses.md`
  (seen at 19:35, headings and statements only): its Corollary 2.1 is my Theorem B (presilting object of ker ν ⟹
  ARC module by a syzygy, with the sharp bound n ≥ amplitude), and its Theorems 3.x/4.1 contain my "general
  version" after Theorem C (k_E and its transpose are presilting in perf(E)). So **Theorem B and the general
  version are not new**; the proofs here are independent. That note uses "Filt(E) is the heart of a bounded
  t-structure" once as a literature fact; it has nothing on the pair 𝒫 ⊊ 𝒟, completions, co-t-structures,
  BCMRPZ/Neeman/CLZZ, or symmetric algebras.

New here: Theorems A, C, D below in the t-structure / silting language, the correction "Y is silting in
thick(Y), which is strictly smaller than thick(S)", the identification thick(S) = Neeman completion of thick(Y),
the exact position of B relative to the Biswas–Chen–Manali Rahul–Parker–Zheng theorem, and the symmetric-algebra
dichotomy (Theorem D).

---

## 1. Literature, with exact hypotheses

**L1 [lit-verified]** Neeman, *Bounded t-structures on the category of perfect complexes*, arXiv:2202.08861,
Acta Math. 233 (2024) 239–284, Theorem 0.1: X noetherian finite-dimensional scheme, Z ⊂ X closed. Then
D^perf_Z(X) has a bounded t-structure iff Z is contained in the regular locus of X. (Z = X is the
Antieau–Gepner–Heller conjecture.) Commutative/geometric; it says nothing about D_sg.

**L2 [lit-verified]** Biswas–Chen–Manali Rahul–Parker–Zheng (BCMRPZ), arXiv:2401.00130v2.
- Theorem 1.5 (label `Main result`; numbers computed from the v2 TeX source). 𝒮 essentially small triangulated, G ∈ 𝒮, and **the finitistic dimension of 𝒮ᵒᵖ at G is finite**.
  (a) If 𝒮 has a bounded t-structure then 𝒮 = 𝔖_G(𝒮) (the completion at G).
  (b) All bounded t-structures on any triangulated 𝒳 with 𝒮 ⊆ 𝒳 ⊆ 𝔖_G(𝒮) are equivalent.
- Corollary 1.9 (label `Ring case`; their rings: **left** modules). R a ring with fd(Rᵒᵖ) < ∞. (1) If Kᵇ(proj R) has a bounded
  t-structure then Kᵇ(proj R) = K^{−,b}(proj R); for R left coherent: Kᵇ(proj R) has a bounded t-structure iff
  Kᵇ(proj R) = Dᵇ(R-mod). (2) All bounded t-structures on any category between Kᵇ(proj R) and K^{−,b}(proj R)
  are equivalent.
- Remark 1.10: for an Artin algebra R with fd(Rᵒᵖ) < ∞, Kᵇ(proj R) has a bounded t-structure iff gldim R < ∞.
  All bounded t-structures on Dᵇ(R-mod) are equivalent with no finitistic hypothesis (they cite
  Adachi–Mizuno–Yang, Lemma 3.22).
- Their "singularity category of 𝒮 at G" is 𝔖_G(𝒮)/𝒮 (when 𝒮 ⊆ 𝔖_G(𝒮)); for 𝒮 = Kᵇ(proj R), R left coherent,
  it is Dᵇ(R-mod)/Kᵇ(proj R). Their slogan: under finite finitistic dimension, a **nonzero singularity category
  obstructs a bounded t-structure on 𝒮 = perf**. This is a statement about perf, **not** a statement that D_sg
  has no bounded t-structure.
- Question 2 there (open): R left coherent and Kᵇ(proj R) has a bounded t-structure ⟹ R left regular? They note:
  for Artin algebras the answer is yes if the finitistic dimension conjecture holds.
- Corollary (label `AT-1`, Section 4): if 𝒮 has an algebraic t-structure (bounded, length heart, finitely many
  simples) then 𝒮 = 𝔖_G(𝒮) for every classical generator G.
- Corollary (label `b6-dg`, Appendix B): R a left noetherian, nonpositive, bounded DG ring (H⁰ left noetherian,
  Hⁱ finitely generated over H⁰, Rⁱ = 0 for i > 0, Hⁱ = 0 for i ≪ 0) with fpd(Rᵒᵖ) < ∞. Then (1) D(R)^c has a
  bounded t-structure iff D(R)^c = Dᵇ_f(R); (2) all bounded t-structures on any category between D(R)^c and
  Dᵇ_f(R) are equivalent. Also (Section 2): for such R, the completion of D(R)^c is Dᵇ_f(R); and if R is
  commutative then FPD(R) ≤ dim H⁰(R) (they cite Bird–Shaul–Sridhar–Williamson, Theorem C).
- Corollary (label `Artin algebra`): for a Gorenstein Artin algebra, D_sg(R) has finite finitistic dimension in
  their sense.

**L3 [lit-verified]** Chen–Li–Zhang–Zhao (CLZZ), *A non-vanishing result on the singularity category*,
arXiv:2301.01897v2. Theorem 2.8 (label `thm`; numbers computed from the v2 TeX source): M virtually d-periodic ⟹ Hom_{D_sg}(M, Σ^{nd}M) ≠ 0 for **every integer n**.
Example: for a left artinian ring Λ of infinite global dimension, Λ₀ = Λ/rad Λ is virtually 1-periodic.
Corollary 3.3: then D_sg(Λ) has no silting subcategory. Singular Presilting Conjecture (SPC, from
Chen–Hu–Qin–Wang, J. Algebra 623 (2023)): D_sg(Λ) has no nonzero presilting subcategory. SPC ⟹ ARC; for
Gorenstein Λ, SPC(Λ) ⟺ ARC(Λ) (they cite Buchweitz, Theorem 4.4). SPC is proved there for singularly-minimal and
ultimately-closed algebras (includes periodic and syzygy-finite algebras).

**L4 [bibliographic only]** H. Smith, Adv. Math. 399 (2022) 108241: affine case (commutative noetherian, finite
Krull dimension) of L1; BCMRPZ say their Corollary 1.9(1) generalizes Smith's Theorem 1.2. Krause, *The finitistic
dimension of a triangulated category*, arXiv:2307.12671: not read; BCMRPZ (Appendix B) say Krause's definition
differs from theirs and requires all objects to be homologically finite, so it does not apply to Dᵇ(mod R) of
infinite global dimension.

**Translation to our right-module convention.** For 𝒮 = perf(B) (right modules), the hypothesis of L2 is
**findim of left B-modules < ∞**, i.e. findim(Bᵒᵖ) < ∞.

---

## 2. Theorems

### Theorem A (t-structure side) [proved]

Let B be a finite-dimensional algebra, S a simple right module, f the sum of the primitive idempotents (of a
complete set) whose tops are not ≅ S.

1. thick_{Dᵇ(mod B)}(S) = Dᵇ_{Filt S}(mod B) (complexes whose cohomology modules have all composition factors
   ≅ S). The standard t-structure restricts to a bounded t-structure on it, with heart
   Filt(S) = mod(B/BfB), a length category with one simple; {S} is a simple-minded collection of thick(S).
2. If S has infinite grade (RHom_B(S,B) = 0), then thick(S) ⊆ ker ν and thick(S) → D_sg(B) is fully faithful.
   So D_sg(B) contains the nonzero thick subcategory 𝒟 := thick_{D_sg}(S) carrying a bounded t-structure with
   heart mod(B/BfB), and for X ∈ 𝒟 and every W: Hom_{D_sg}(X, W[i]) = Hom_{Dᵇ}(X, W[i]) for all i ("unstabilized").
3. If moreover Ext¹_B(S,S) = 0 and End(S) = k, the heart is add(S) ≃ mod k (semisimple).
   For the recorded S: 𝒟 ≃ perf(k[t]), |t| = 2, S ↔ k[t]; every object of 𝒟 is a finite direct sum of
   S[i] and Z_n[i], Z_n := cone(tⁿ : S[−2n] → S), n ≥ 1. The realization functor Dᵇ(heart) = Dᵇ(mod k) → 𝒟 is
   **not** an equivalence (Hom(S,S[2]) ≠ 0 = Ext²_heart).

4. [from L2, lit-verified] In (1), all bounded t-structures on thick(S) are equivalent, and thick(S) equals its
   own completion: the t-structure of (1) is algebraic in the sense of BCMRPZ (length heart, one simple), so the
   proof of their Corollary `AT-1` gives finite finitistic dimension of thick(S)ᵒᵖ at S and then Theorem 1.5(a),(b)
   apply with 𝒮 = 𝒳 = thick(S).

*Proof.* (1) Filt(S) = {M : Mf = 0} is a Serre subcategory of mod B, so Dᵇ_{Filt S}(mod B) is a thick
subcategory containing S (cohomology of a summand is a summand). Conversely a complex with cohomology in Filt(S) is
an iterated extension of shifts of its cohomology modules, each an iterated extension of S. Truncations preserve
the condition, so the standard t-structure restricts; its heart is Filt(S) = mod(B/BfB). Hom(S,S[i]) = 0 for
i < 0, End(S) is a division ring, S generates: simple-minded.
(2) ker ν is thick and contains S. For X ∈ ker ν we have Hom(X, perf(B)) = 0, so by Verdier's lemma
Hom_{Dᵇ}(X,W) → Hom_{D_sg}(X,W) is bijective for every W.
(3) Ext¹(S,S) = 0 gives Filt(S) = add S. REnd_B(S) has cohomology k[t]; choose a cocycle τ representing t;
k[t] is the free algebra on t, so t ↦ τ is a dg algebra quasi-isomorphism k[t] → REnd(S). By Keller's theorem
[memory: Deriving DG categories, 4.3] thick(S) ≃ perf(k[t]). k[t] (zero differential) is graded hereditary, so
every dg module is quasi-isomorphic to its cohomology, and finitely generated graded k[t]-modules are sums of
shifts of k[t] and k[t]/(tⁿ). ∎

*Remark (general simple-minded object).* For X ∈ ker ν (a complex) with Hom(X,X[i]) = 0 for i < 0 and End(X) a
division ring, the same conclusion holds in thick(X) with heart Filt(X): for i > j any triangle
X[j] → E → X[i] → X[j+1] has connecting map in Hom(X, X[j+1−i]), which is 0 (then E splits) or, for i = j+1,
zero or invertible (then E = 0). So iterated extensions of shifts can be sorted, and
(Filt(X[≥0]), Filt(X[≤0])) is a bounded t-structure on Filt(X[ℤ]) [proved up to closure under summands, which
follows from Le–Chen, "a triangulated category with a bounded t-structure is idempotent complete" — memory].
Literature for this general statement [memory]: Al-Nofayee (JPAA 2009), Rickard–Rouquier (stable categories
and reconstruction), Keller–Nicolás (IMRN 2013, positive dg algebras), Koenig–Yang (Doc. Math. 2014, Prop. 5.4,
for Dᵇ(mod Λ)). None of them is needed for a simple module: Theorem A(1) is elementary.

### Theorem B (silting side: presilting in ker ν gives an ARC module) [proved; same as Corollary 2.1 of the companion Koszul note 193024]

Let B be a finite-dimensional algebra and 0 ≠ P ∈ ker ν with Hom_{Dᵇ}(P, P[i]) = 0 for all i > 0. Let Q → P be
a projective resolution (bounded above, finitely generated terms), let a be at most the lowest degree with
Hᵃ(P) ≠ 0, and M := coker(Q^{a−1} → Q^a). Then M is an ARC counterexample over B:
Extⁱ_B(M, M ⊕ B) = 0 for all i > 0, pd M = ∞, and M[−a] ≅ P in D_sg(B).

*Proof.* W := σ^{>a}Q is perfect, with projective terms in degrees a+1,…,b, and there is a triangle
W → Q → M[−a] → W[1] (σ^{≤a}Q resolves M). For any j: Hom(Q, B[j]) = 0, so
Hom(M[−a], B[j]) ≅ Hom(W, B[j−1]), which vanishes unless j ≤ −a. Hence Extⁱ(M,B) = Hom(M[−a],B[i−a]) = 0 for
i > 0. Next Hom(W[1], M[−a+i]) = Hom(W, M[−a+i−1]) = 0 for i > 0 (terms of W in degrees > a, the module in
degree a−i+1 ≤ a). And Hom(Q, M[−a+i]) = Hom(P, M[−a][i]) sits between Hom(P,P[i]) = 0 (i > 0) and
Hom(P, W[i+1]) = 0 (P ∈ ker ν). So Extⁱ(M,M) = 0 for i > 0. P ∉ perf(B) since Hom(P,P) ≠ 0 = Hom(P, perf);
so pd M = ∞. ∎

So: **every nonzero presilting object of ker ν yields an ARC counterexample over B (a module that differs from
it by a perfect complex), and forces findim(Bᵒᵖ) = ∞ (§3(b)).** For the recorded example P = Z = cone(t), and
Y is such a module: the map of triangles (S → Z → S[−1] → S[1]) → (S → Y → K → S[1]) induced by S[−1] → K
has cone P_S, giving a triangle Z → Y → P_S → Z[1].

### Theorem C (the pair inside D_sg(B)) — correction and exact picture

Put 𝒫 := thick_{D_sg(B)}(Y) = thick(Z₁) and 𝒟 := thick_{D_sg(B)}(S) = thick(K), K = ΩS ≅ S[−1].

1. **[proved]** Hom(Y,Y[i]) = k for i ∈ {0, −1}, else 0. Y is a **silting object of 𝒫**, so 𝒫 has a bounded
   co-t-structure with coheart add(Y) [silting ⟹ bounded co-t-structure: memory, Bondarko / Aihara–Iyama /
   Mendoza–Sáenz–Santiago–Souto Salorio]. 𝒫 ≃ perf(Λ(u)), |u| = −1 (Λ(u) is intrinsically formal: for n ≥ 3,
   m_n(u,…,u) would have degree 2−2n ≤ −4, where Λ(u) vanishes).
2. **[proved]** 𝒫 ⊊ 𝒟. **Y is not a silting object of 𝒟** and S ∉ 𝒫: objects of 𝒫 have finite-dimensional
   total self-Hom, End*(S) = k[t] does not. The objects of 𝒫 are exactly the finite sums of Z_n[i]; the objects
   S[i] are the ones outside. Under 𝒟 ≃ perf(k[t]) ≃ D_fd(Λ(u)): 𝒫 = D_fd(k[t]) = perf(Λ(u)), Y ↔ k[t]/(t) ↔ Λ(u),
   S ↔ k[t] ↔ simple Λ(u)-module (shifted by one, see 3).
3. **[proved]** Koenig–Yang duality, made explicit: Hom_{D_sg}(Y, K[m]) = k for m = 0 and 0 for m ≠ 0, and
   also Hom_{D_sg}(S, Y[m]) = k for m = 0 and 0 for m ≠ 0. These two pairings are realized by the two maps of
   the defining sequence 0 → S → Y → K → 0: S is the "socle" and K the "top" of Y (both hold because Λ(u) is a
   symmetric dg algebra, DΛ(u) ≅ Λ(u)[−1]).
   So **K = ΩS is the simple-minded object dual to the silting object Y** (S itself is dual to Y[1]). The t-structure
   on 𝒟 with heart add(K) is
   𝒟^{≤0} = {X : Hom(Y, X[i]) = 0 for i > 0}, 𝒟^{≥0} = {X : Hom(Y, X[i]) = 0 for i < 0},
   and its cohomology is Hⁱ(X) = Hom_{D_sg}(Y, X[i]) ⊗_k K. In Dᵇ(mod B) terms: for X ∈ thick_{Dᵇ}(S),
   dim_k Hⁱ(X) (ordinary cohomology module) = dim_k Hom_{D_sg(B)}(Y, X[i−1]).
4. **[proved]** Every nonzero X ∈ 𝒫 has Hom(X, X[−1]) ≠ 0. Hence **𝒫 has no bounded t-structure**, and no
   nonzero triangulated subcategory of 𝒫 has one. (𝒫 is (−1)-Calabi–Yau: DΛ(u) ≅ Λ(u)[−1].)
5. **[proved]** 𝒟/𝒫 ≃ perf(k[t,t⁻¹]): finite-dimensional ℤ/2-graded vector spaces, [2] ≅ id.
6. **[lit-verified theorem + hypothesis check by me]** By L2 (Corollary `b6-dg` and Section 2) applied to
   R = Λ(u) (commutative, nonpositive, bounded, H⁰ = k, so FPD ≤ dim H⁰ = 0): the Neeman completion of
   𝒫 = perf(Λ(u)) is Dᵇ_f(Λ(u)) = D_fd(Λ(u)) = 𝒟; the BCMRPZ singularity category of 𝒫 is 𝒟/𝒫 ≠ 0, which
   re-proves 4; and **all bounded t-structures on 𝒟 are equivalent** (so the one of Theorem A is the only one up
   to equivalence).

*Proofs.* Z ≅ Y in D_sg(B) (recorded). Work in perf(k[t]) (Theorem A(3)), Z_n ↔ k[t]/(tⁿ) with resolution
k[t][−2n] → k[t].
(1) RHom(Z₁,Z₁) = [k → k[2]] with zero map: k ⊕ k[1]. thick(Y) = 𝒫 by definition; presilting + generation =
silting.
(2) Objects with finite-dimensional cohomology in perf(k[t]) are the sums of Z_n[i], and Z_n ∈ thick(Z₁) by the
triangles Z_n[−2] → Z_{n+1} → Z₁.
(3) Apply Hom(−, S[m]) to S[−2] → S → Z₁: since t is injective on k[t],
Hom(Z₁, S[m]) = coker(t : Ext^{m−1}(S,S) → Ext^{m+1}(S,S)), which is k for m = −1 and 0 otherwise. Applying
Hom(S, −[m]) instead gives Hom(S, Z₁[m]) = coker(t : Ext^{m−2}(S,S) → Ext^m(S,S)) = k for m = 0, else 0. The aisle
Filt(K[j], j ≥ 0) and the Hom-description agree on the indecomposables: Hom(Z₁, S[j][i]) ≠ 0 iff i = −1−j, and
RHom(Z₁, Z_n) = [Z_n → Z_n[2]] (multiplication by t) has cohomology exactly in degrees −1 and 2n−2, matching
the triangle S → Z_n → S[−2n+1], i.e. K[1] → Z_n → K[−2n+2]. Since every object is a sum of these
indecomposables and both descriptions are closed under sums and summands, they agree.
(4) RHom(Z_n,Z_n) = Z_n ⊕ Z_n[2n−1]; the second summand has a class in degree −1. A nonzero object of the
heart of a t-structure has no negative self-maps, and a bounded t-structure on a nonzero category has nonzero
heart.
(5) perf(k[t])/thick(k[t]/t) is the localization at t (Neeman–Thomason; every object of perf(k[t,t⁻¹]) is a sum
of shifts of the image of k[t], so no idempotent completion is needed).
(6) as stated. ∎

**Consequence for a tempting formulation.** The sentence "the witness Z is a silting object of thick(S)" is
false. The correct statement is:

> In D_sg(B) there are thick subcategories 0 ≠ 𝒫 ⊊ 𝒟 ⊊ D_sg(B), 𝒟 inside the image of ker ν, such that
> (𝒫, 𝒟) ≃ (perf Γ, D_fd Γ) for the proper connective dg algebra Γ = Λ(u). The ARC module Y is the silting
> generator Γ of 𝒫 (bounded co-t-structure on 𝒫), the syzygy K = ΩS of the infinite-grade simple is the
> simple-minded generator of 𝒟 (bounded t-structure on 𝒟, heart mod k), 𝒟 is the Neeman completion of 𝒫, and
> 𝒟/𝒫 is the 2-periodic category perf k[t^{±1}].

This is an "ST-pair" in the sense of Adachi–Mizuno–Yang [memory], and the bijection silting ↔ simple-minded ↔
bounded t-structure with length heart ↔ bounded co-t-structure of Koenig–Yang (for finite-dimensional algebras;
extension to proper connective dg algebras by Su–Yang, [memory]) is the one used; here every item was checked
by hand.

*General version [proved, given thick(S) ≃ perf(E), S ↔ E; uses Theorem B].* Let S ∈ ker ν be simple-minded with
End(S) = k, Ext¹(S,S) = 0, and suppose the augmentation module k_E of E := REnd(S) is perfect over E (true for
E = k[t] and for the free algebras k⟨t₁,…,t_r⟩ of the many-letter version). Let P ∈ thick(S) correspond to k_E.
Then Hom(S, P[m]) = Hᵐ RHom_E(E, k) = δ_{m0}k ("P has simple socle S"), and REnd(P) = REnd_E(k) is connective with
H⁰ = k (in a minimal model the augmentation ideal of E sits in degrees ≥ 2, so bar words of length p contribute in
total degree ≤ −p). So P is a nonzero presilting object of ker ν and Theorem B gives an ARC module.
For k⟨t₁,…,t_r⟩: P = cone(S[−2]ʳ → S), REnd(P) = k ⊕ kʳ[1], square zero. The second pairing
Hom(P, S[m]) = δ (P has a simple "top") needs the extra Gorenstein-type condition RHom_E(k,E) ≃ k[shift]; it
holds for k[t] and fails for the free algebra on r ≥ 2 letters. In Koszul-dual terms P ↔ DΓ, S ↔ k_Γ for
Γ = REnd_E(k); P ↔ Γ up to shift only when Γ is symmetric.

---

## 3. Comparison with the verified theorems

**(a) Whole D_sg: no bounded t-structure, unconditionally [proved from L3].** For every left artinian ring Λ of
infinite global dimension, D_sg(Λ) has no bounded t-structure and no silting subcategory. Proof: by CLZZ
Theorem 2.8, Hom(Λ₀, Σⁿ Λ₀) ≠ 0 for all n ∈ ℤ; a bounded t-structure forces Hom(X, Σ^{−n}X) = 0 for n ≫ 0 and a
silting subcategory forces Hom(X, ΣⁿX) = 0 for n ≫ 0. (CLZZ state only the silting half; the t-structure half is
the same line. The repository's Theorem 3.2 is stronger.) So **no finitistic hypothesis is needed** for "D_sg has
no bounded t-structure"; this is not what BCMRPZ prove and it does not distinguish our B from any other algebra.

**(b) What BCMRPZ's theorem is about, and where B sits [proved + lit-verified].**
ker ν ≠ 0 ⟹ findim(Bᵒᵖ) = ∞ (left modules). Proof: for 0 ≠ X ∈ ker ν with projective resolution Q, the complex
Hom_B(Q,B) = (0 → Q_a* → Q_{a+1}* → ⋯) of left projectives is acyclic; its cokernels C_n have finite projective
dimension; if pd C_n ≤ d for all n then every C_n is projective (C_n is a d-th syzygy of C_{n+d}), the complex is
split, Q is contractible, X = 0. (Already recorded as Theorem 2.1 of the 12-06 note.)
Hence for 𝒮 = perf(B) (right modules) **the hypothesis of BCMRPZ Theorem 1.5 / Corollary 1.9 fails**: our B is
exactly the kind of Artin algebra that their theorem does not reach. Since perf(B)ᵒᵖ ≃ perf(Bᵒᵖ), applying
Corollary 1.9(1) to both sides gives:

> **Corollary [proved from L2].** If an Artin algebra R of infinite global dimension has a bounded t-structure
> on perf(R), then findim(R) = ∞ **and** findim(Rᵒᵖ) = ∞. Also perf(R) never has a bounded t-structure with
> length heart and finitely many simples (L2, Corollary `AT-1`, since the completion of perf(R) is Dᵇ(mod R)).

For the recorded B: findim(Bᵒᵖ) = ∞ is known; findim(B) for right modules is not recorded.
**[open]** Does perf(B) have a bounded t-structure (necessarily with non-length heart)? Are all bounded
t-structures on 𝒳 := thick(B ⊕ S) (strictly between perf(B) and Dᵇ(mod B), with semiorthogonal decomposition
𝒳 = ⟨thick S, perf B⟩ because Hom(S, perf B) = 0) equivalent? Does 𝒳 have one at all? This is BCMRPZ's
Question 2 / Theorem 1.5(b) in a case where their hypothesis fails for an Artin algebra (given the recorded claims).

**(c) What the example shows / does not show.**
- Shows: D_sg(B) contains a nonzero thick subcategory 𝒟 with a bounded t-structure and a nonzero thick 𝒫 ⊂ 𝒟
  with a silting object, both inside the image of ker ν.
- Does not show: a bounded t-structure or a silting object on D_sg(B) — these never exist, by (a).
- The t-structure on 𝒟 cannot be extended or glued: D_sg(B) has none, and 𝒟 ↪ D_sg(B) has neither adjoint
  (repository Theorem 3.3(1) with Z = Z₁, since Hom(Z₁, W[n]) = 0 for n ≫ 0 for all W ∈ 𝒟; Theorem 3.3(2) with
  Z = S). Likewise ker ν ↪ D_sg(B) has no left adjoint (Hom(W, X[−n]) = 0 for n ≫ 0 in Dᵇ).
  Caution: Theorem 3.3(3) of that note says "no subcategory with a bounded t-structure has a right adjoint"; from
  the statement and its two-line proof I only see the left-adjoint half in general (a bounded t-structure gives
  Hom(W, Z[−n]) = 0 for n ≫ 0, not Hom(Z, W[n]) = 0 for n ≫ 0; e.g. Hom(S,S[2n]) ≠ 0). For 𝒟 both halves hold
  by the choice of Z above. Worth a check by the owner of that note.
- **[open]** Is thick(S) = ker ν for the recorded B? Is ker ν right admissible?
- "A thick subcategory of D_sg with a bounded t-structure" is not by itself a finitistic-dimension phenomenon;
  what forces findim(Bᵒᵖ) = ∞ is that the subcategory lies in ker ν (statement (b)).

**(d) Gorenstein and symmetric algebras: what is known, and a dichotomy.**
ARC is **not** known for Gorenstein algebras in general, not even for self-injective algebras (that case is
Tachikawa's second conjecture, which the thread records as refuted by the symmetric witness). What is
verified: for Gorenstein Λ, ARC(Λ) ⟺ SPC(Λ) (L3), i.e. an ARC counterexample is exactly a nonzero presilting
object of D_sg(Λ) = stable category of Gorenstein projectives; SPC holds for ultimately-closed and
singularly-minimal algebras (L3).

> **Theorem D [proved].** Let Λ be a symmetric algebra, 𝒯 = stmod Λ.
> 1. Hom(X, X[−1]) ≅ D End(X) ≠ 0 for every X ≠ 0. So 𝒯 contains **no** nonzero object without negative
>    self-maps: no simple-minded object, and no nonzero triangulated subcategory with a bounded t-structure.
> 2. If M ≠ 0 is presilting in 𝒯 (equivalently M is a nonprojective module with Ext^{>0}_Λ(M,M) = 0), then
>    Hom(M,M[i]) = 0 for all i ∉ {0,−1} and End*(M) = E ⋉ DE[1], E = stable End(M). If E = k then
>    End*(M) = Λ(u), |u| = −1, and thick(M) ≃ perf(Λ(u)) ≃ 𝒫: the same category as for Y in D_sg(B).

*Proof.* 𝒯 has Serre functor Ω = [−1] (Auslander–Reiten formula D Hom(X,Y) ≅ Ext¹(Y, τX), τ = Ω² for symmetric
Λ), so Hom(X, Y[i]) ≅ D Hom(Y, X[−1−i]). (1) is i = −1, X = Y. (2): Hom(M,M[i]) ≅ D Hom(M,M[−1−i]) vanishes for
−1−i > 0, i.e. i ≤ −2, and for i > 0 by hypothesis; degree −1 is DE as a bimodule by naturality; the product of
two degree −1 classes lies in degree −2. Intrinsic formality of Λ(u) as in Theorem C(1). ∎

Consistency with note `2026-12-08-114503` (Dᵇ(mod R) → stmod E for symmetric E): that functor is faithful but, by
Theorem D(1), it cannot be full on any nonzero object; its sequence (1) with n = −1, U = V shows exactly the
extra term D Hom_R(U,U).

So Tate duality does not forbid presilting objects in the stable category of a symmetric algebra; it forces their
shape, and it forbids the **other** side. In D_sg(B) (not Gorenstein) both sides 𝒫 ⊊ 𝒟 are present; after passing
to a symmetric algebra only the silting side 𝒫 = perf(Λ(u)) can survive, and its completion 𝒟 ∋ S is not inside
the stable category. For self-injective Λ with Nakayama functor ν_Λ the same proof gives Hom(X, ν_Λ X[−1]) ≠ 0,
so the t-structure side is excluded only for ν_Λ-stable objects. **[open]** whether stmod of a non-symmetric
self-injective algebra (e.g. the quantum exterior plane) contains a nonzero subcategory with a bounded
t-structure.

**(e) Per-algebra statements.**
- [proved, Theorem B] ker ν_B contains a nonzero presilting object ⟹ ARC fails for B and findim(Bᵒᵖ) = ∞.
- [standard] ARC fails for A with witness M ⟹ M is a nonzero presilting object of D_sg(A) with
  Hom_{D_sg}(M, N[i]) = Extⁱ_A(M,N) for all N and all i > 0 and Hom_{D_sg}(M,N) = stable Hom (Ω is fully
  faithful on modules with Ext^{>0}(−,A) = 0). The converse (SPC(A) ⟹ ARC(A) is the verified direction;
  ARC(A) ⟹ SPC(A)) is verified only for Gorenstein A.
- The witness M over A need not lie in ker ν_A (recorded: RHom_A(k,A) = k). The passage A ⇝ B = End_A(A⊕M)
  of note 093821 is what moves the picture into ker ν.

---

## 4. The statement to remember

An ARC counterexample of the recorded kind is one half of a silting/simple-minded Koszul pair sitting inside the
singularity category. In D_sg(B) there is a chain 0 ≠ 𝒫 ⊊ 𝒟 ⊊ D_sg(B) with (𝒫, 𝒟) ≃ (perf Λ(u), D_fd Λ(u)),
|u| = −1: the ARC module Y is the silting generator of 𝒫, the syzygy of the infinite-grade simple S is the
simple-minded generator of 𝒟, 𝒟 carries a bounded t-structure with heart mod k (the restriction of the standard
t-structure of Dᵇ(mod B)), 𝒫 carries a bounded co-t-structure and no bounded t-structure, 𝒟 is the Neeman
completion of 𝒫, and 𝒟/𝒫 is 2-periodic. D_sg(B) itself has neither a bounded t-structure nor a silting object
(true for every Artin algebra of infinite global dimension, by Chen–Li–Zhang–Zhao), and 𝒟 is not admissible. The
existence of a nonzero 𝒟 inside ker ν implies findim(Bᵒᵖ) = ∞, which is exactly the failure
of the hypothesis under which Biswas–Chen–Manali Rahul–Parker–Zheng prove "perf(B) has a bounded t-structure iff
gldim B < ∞"; so B is a natural test case for their open Question 2. Over a symmetric algebra, Tate duality kills
the t-structure side 𝒟 and leaves only the silting side 𝒫 ≃ perf Λ(u).

Sources read today: arXiv:2401.00130v2 (TeX source), arXiv:2202.08861 (TeX source, Theorem 0.1),
arXiv:2301.01897v2 (TeX source).
