# Socle quotients of scalar witnesses are Golod homomorphisms

Date: 2026-12-08T19:22:54+09:00
Agent: Claude Fable 5.2 subagent (Golod homomorphisms) in the lead's 19:00–20:30 JST sprint of 2026-12-08; promoted by the lead without independent audit.
Status: proved/agent for the statements marked proved; literature statements carry their own labels (verified today or from memory). Not independently audited, not owner-checked.

Literature check route: where this note says that a source was verified, checked or confirmed on 2026-12-08, the statement was read on a public web page (an arXiv page or a search result), not through the repository's literature workflow (docs/LITERATURE.md), unless a path under references/ with a line range is given. No source was filed and no TeX line locator was recorded for those checks. They are at discovery level and do not support the status proved/literature.

Secondary source check through the repository copy, 2026-12-08 (lead): Rossi–Şega, arXiv:1211.6514v3, filed TeX `references/items/arxiv/1211.6514v3/source/arxiv-source.tex`, lines 1118–1121, quote Avramov–Levin, *Factoring out the socle of a Gorenstein ring*, J. Algebra 55 (1978) 74–83, Theorem 2, in the form: for S=R/Soc(R) the map R→S is Golod and P_S(z)=P_R(z)/(1−z²P_R(z)); the surrounding hypotheses on R in that proof (Gorenstein artinian local) were not traced to their exact form, and the paper of Avramov and Levin itself was not read. This is a secondary quotation and does not support proved/literature.

Overlap with earlier claims (keyword check of all threads' claim catalogs on 2026-12-08, statements only; bare numbers are claims of this thread). Already recorded: Ext^{>0}_A(k,k)=0 exactly when Ext_B(k,k) is free on degree two (331), the dictionary with B (374, 385), socle removal and infinite grade (316, 391), the opposite extension (379). Added here and recorded as claim 433: the inequality, the equality criterion with Ext_A=Ext_B/(t_j), the general exact sequence, and the failure of the free-product statement. A second reading of the catalogs on the same evening found further related earlier claims; they are listed in the Dependencies line of the claim and in the table at the end of the overview note 2026-12-08-195437.

## 0. Overlap with the repository

- `grep -ri golod threads/auslander-reiten-counterexample/notes`: zero hits. "Strongly free / inert" (Anick,
  Halperin–Lemaire) in the sense used below: not found.
- Already recorded (note `2026-12-08-114503-quillens-universal-central-extension-…`, criterion (1)): for the
  *universal* central extension A = k ⊕ I⊗_B I of a B with I² = I,
  Ext^{>0}_A(k,k) = 0 ⇔ Ext*_B(k,k) = T(Kᵛ) free on degree 2; and if moreover RHom_B(k,B) = 0 then
  RHom_A(k,A) = K in degree 0. The proof there already uses "the bar cochain algebra of A is the bar cochain
  algebra of B with free degree-one variables v, dv = cocycle".
- New here: (i) the theorem for an arbitrary A and an arbitrary two-sided-trivial kernel J (A need not have
  trivial self-Ext, need not be universal): Poincaré inequality, and "equality ⇔ inflation surjective ⇔
  kernel of inflation is a free one-sided module on Ext_A ⊗ D(J)" (Theorems 2, 3); (ii) a Gysin sequence for
  all coefficient modules (Theorem 3); (iii) the exact bijection, including the non-infinite-grade partners
  (Theorem 5, Corollary 6); (iv) the opposite-extension witness Y exists over every A/h, not only when A/h has
  infinite grade (Proposition 7); (v) the tower/flag statement (Corollary 8); (vi) an example showing that
  "Ext_B = Ext_A ∗ k⟨t⟩ as algebras" is false in general even in the Golod case (Example 2).

## 1. Setting and the free-extension lemma

k a field. A a finite-dimensional augmented k-algebra, I = I_A its augmentation ideal, right modules.
J ⊂ I a subspace with I·J = J·I = 0 (so J is an ideal, J² = 0, and J is a trivial bimodule), r = dim J,
B = A/J, π: A → B. Write
  P_A(z) = Σ_n dim Ext^n_A(k,k) zⁿ,  E_A = Ext*_A(k,k),  φ: E_B → E_A the inflation along π.

Cobar model (standard). C_A = (T(D(I_A)[−1]), d), the k-dual of the reduced bar coalgebra; d is dual to the
multiplication I_A⊗I_A → I_A. C_A is a DG algebra with C⁰ = k, Cⁿ = D(I_A)^{⊗n}, and H(C_A) = E_A as graded
algebras (up to the usual opposite/sign convention, irrelevant below). For a right A-module N,
M_N^A = N ⊗ C_A with the twisted differential d(n⊗c) = Σ_a n e_a ⊗ eᵃc + n⊗dc (e_a a basis of I_A) is a DG right
C_A-module with H(M_N^A) = Ext*_A(k,N), and the H(C_A)-action is the Yoneda action of E_A.

**Lemma 1 (proved).** Choose a k-linear section s: I_B → I_A and put α(a,b) = s(a)s(b) − s(ab) ∈ J.
Let V = D(J), placed in degree 1. Then
  C_A = C_B⟨V⟩ (free product of graded algebras C_B ∗ T(V)), with d v_ξ = ± ξ∘α ∈ D(I_B)⊗D(I_B) = C_B²  (ξ ∈ D(J)).
The classes t_ξ = [ξ∘α] ∈ Ext²_B(k,k) do not depend on s; ξ ↦ t_ξ is the Hochschild class of the square-zero
extension 0 → J → A → B → 0 under HH²(B, J) = Ext²_B(k,k) ⊗ J (J a trivial bimodule). If N is a B-module, then
  M_N^A = M_N^B ⊗_{C_B} C_A.

Proof. I_A = s(I_B) ⊕ J and (s(a)+j)(s(b)+j′) = s(ab) + α(a,b). Dualizing: D(I_A) = D(I_B) ⊕ D(J), the
comultiplication on D(I_B) is that of B and on ξ ∈ D(J) it is ξ∘α. That is the stated differential. Changing s by
σ: I_B → J changes α by a coboundary. On a B-module the elements of J act by zero, so the twisting term of M_N^A
only involves a basis of s(I_B). ∎

So on the Ext side, **passing from B to A is the derived quotient of the DG algebra RHom_B(k,k) by the classes
t_ξ** (adjoin v with dv = t). This is the algebraic model of attaching cells along t (Adams–Hilton).

Put C = C_B, C′ = C_A, H = E_B, H′ = E_A, Q = C′/C (a DG C-bimodule). Splitting a word at its first v gives
Q = C ⊗ V ⊗ C′ as graded left C-modules, with
  d(c⊗v⊗x) = dc⊗v⊗x ± c⊗v⊗dx ± θ,  θ = Σ (c α_v c₁)⊗v₁⊗x₁  if x = x₀ + Σ c₁ v₁ x₁ (x₀ ∈ C, first-v splitting).   (∗)

## 2. The general change-of-rings theorem

**Theorem 1 (proved).** For every right B-module N:
(i) there is a long exact sequence
  … → Extⁿ_B(k,N) → Extⁿ_A(k,N) → Hⁿ(M_N ⊗_C Q) → Extⁿ⁺¹_B(k,N) → … ;
(ii) there is a convergent spectral sequence
  E₂^{p,q} = Ext^p_B(k,N) ⊗ D(J) ⊗ Ext^q_A(k,k) ⇒ H^{p+q+1}(M_N ⊗_C Q);
(iii) if φ: E_B → E_A is surjective, the spectral sequence degenerates at E₂, and the connecting map of (i) is
  δ(y ⊗ ξ ⊗ x) = ± y·t_ξ·x̃  (x̃ ∈ E_B any lift of x; Yoneda action of E_B on Ext_B(k,N)).

Proof. (i) C′ is free as a graded left C-module and 0 → C → C′ → Q → 0 is split as graded left C-modules;
tensor with M = M_N^B and use Lemma 1. (ii) M ⊗_C Q = M⊗V⊗C′ with the differential (∗) (c replaced by m ∈ M).
Filter by F^p = M^{≥p}⊗V⊗C′ (degree in the C-factor of M = N⊗C). In (∗) the three terms lie in F^{p+1}, F^p,
F^{p+2}. Hence d₀ = 1⊗1⊗d_{C′}, E₁ = M^p⊗V⊗H′, d₁ = d_M⊗1⊗1, E₂ = H^p(M)⊗V⊗H′. In total degree n only
0 ≤ p ≤ n−1 occurs, so the filtration is finite. (iii) Choose cocycles x̃_j ∈ C (inside C, possible exactly because
φ is surjective) whose classes in H′ form a basis. For a cocycle m of M, the element m⊗v⊗x̃_j has θ = 0 (x̃_j has
no v), so it is a cocycle of M⊗_C Q. These cocycles represent a basis of E₂, so all d_r (r ≥ 2) vanish.
The connecting map sends m v x̃_j to d(m v x̃_j) = ± m α_v x̃_j. ∎

**Theorem 2 (noncommutative Golod theorem for a semisimple kernel; proved).**
(1) Coefficientwise,  P_B(z) ≤ P_A(z) / (1 − r z² P_A(z)).
(2) The following are equivalent:
 (a) equality holds in (1);
 (b) the inflation φ: Ext*_B(k,k) → Ext*_A(k,k) is surjective ("π is small");
 (c) φ is surjective and ker φ is a free left E_B-module with basis { t_i x̃_j } and a free right E_B-module with
   basis { x̃_j t_i }, where t_1..t_r is the image of a basis of D(J) and x̃_j ∈ E_B lift a basis of E_A.
 In that case ker φ = (t_1,…,t_r), E_A = E_B/(t_1,…,t_r), and 1/P_A = 1/P_B + r z².
(3) (conditional on Anick's theorem, from memory) (a)–(c) are also equivalent to: t_1,…,t_r is a strongly free
 (= inert) set in the graded algebra Ext*_B(k,k).

Proof. Take N = k in Theorem 1, so M = C, M⊗_C Q = Q. Let a_n, b_n be the coefficients of P_A, P_B. From (i),
  b_n = rk φ_n + dim ker φ_n ≤ a_n + dim H^{n−1}(Q) ≤ a_n + [r z P_B P_A]_{n−1},
so P_B ≤ P_A + G·P_B with G = r z² P_A, i.e. (1−G)P_B = P_A − D with D ≥ 0. Then
P_B = P_A/(1−G) − D/(1−G), and D/(1−G) ≥ 0 with equality iff D = 0. This is (1), and (a) ⇔ D = 0.
D = 0 forces rk φ_n = a_n for all n, so (a) ⇒ (b). If (b) holds, Theorem 1(iii) gives dim H^{n−1}(Q) =
[r z P_B P_A]_{n−1} and exactness gives H^{n−1}(Q) ≅ ker φ_n, so D = 0: (b) ⇒ (a).
(b) ⇒ (c): the map Φ: C⊗V⊗H′ → Q, c⊗v⊗x_j ↦ c v x̃_j is a map of DG left C-modules (H′ with zero differential)
which is an isomorphism on E₂, hence a quasi-isomorphism. So H(Q) = H⊗V⊗H′ is a free left H-module and
δ(c⊗v_i⊗x_j) = ± c t_i x̃_j identifies it with ker φ. The right-module statement is the same argument for the
opposite algebras (split at the last v). (c) ⇒ (b) is trivial. The Hilbert series identity is a rewriting of (a).
(3): if (c) holds then Hilb(E_B/(t)) satisfies Anick's numerical criterion. Conversely filter C′ by the number of
v's: E₁ = H⟨v⟩ with d₁v_i = t_i; Anick's theorem says that for a strongly free set this has homology H/(t) in
v-number 0 only, so the spectral sequence collapses and φ is onto. ∎

**Corollary 2′ (additive free-product form; proved).** Assume (b), and let σ: E_A → E_B be any k-linear graded
section of φ. Then the map
  E_A ⊗ T(D(J)[−2] ⊗ E_A) → E_B,  x₀⊗(ξ₁⊗x₁)⊗…⊗(ξ_n⊗x_n) ↦ σ(x₀) t_{ξ₁} σ(x₁) ⋯ t_{ξ_n} σ(x_n)
is a linear bijection. So E_B has the size and the normal form of the free product E_A ∗ k⟨t_1..t_r⟩. It is an
algebra isomorphism E_A ∗ k⟨t⟩ ≅ E_B if σ can be chosen multiplicative (e.g. E_A = k); in general it is not
(Example 2).
Proof. By (c), E_B = σ(E_A) ⊕ ker φ and ker φ = ⊕_{i,j} σ(x_j) t_i E_B is right free, i.e.
E_B ≅ E_A ⊕ (E_A ⊗ D(J)[−2] ⊗ E_B). Iterate; in each degree the process stops because |t_i| = 2. ∎
(Not proved here: that the associated graded of E_B for the (t)-adic filtration is the algebra E_A ∗ k⟨t⟩.)

**Theorem 3 (Gysin sequence in the Golod case; proved).** If φ is surjective then for every B-module N
  … → Extⁿ_B(k,N) → Extⁿ_A(k,N) → ⊕_{p+q=n−1} Ext^p_B(k,N) ⊗ D(J) ⊗ Ext^q_A(k,k) —δ→ Extⁿ⁺¹_B(k,N) → …
is exact, δ(y⊗ξ⊗x) = ± y·t_ξ·x̃. For N = k it breaks into the short exact sequences of Theorem 2(c).
Proof. Theorem 1 (i) and (iii); the map M⊗V⊗H′ → M⊗_C Q, m⊗v⊗x_j ↦ m v x̃_j is a chain map and an isomorphism
on E₂. ∎

**Remark (regular coefficients, no Golod hypothesis; proved).** If RHom_B(k,B) = 0 then E₂ = 0 in Theorem 1,
so RHom_A(k,B) = 0, and the coefficient sequence 0 → J → A → B → 0 gives
  Extⁿ_A(k,A) ≅ Extⁿ_A(k,k) ⊗ J for all n ≥ 0.
So over an infinite-grade B, regular Ext of the scalar over A *is* its self-Ext (r copies). This is the mechanism
turning "Ext^{>0}_A(k,k) = 0" into an ARC witness.

**Example 1 (not Golod).** B = k[x]/(x²), A = k[x]/(x³), J = kx². E_B = k[s], t = s², E_A = k[y,u]/(y²) with
|u| = 2. φ(s) = y, u is not in the image. P_B = 1/(1−z) < 1/(1−z−z²) = P_A/(1−z²P_A).

**Example 2 (Golod, but no free product).** B = k⟨x,y⟩/(x,y)², A = k⟨x,y⟩/(x²,y²,yx) (basis 1,x,y,xy), J = k·xy.
Both are quadratic monomial, hence Koszul: E_B = k⟨a,b⟩, E_A = k⟨a,b⟩/(ab), φ the quotient map, t = ±ab.
P_A = 1/(1−z)², P_A/(1−z²P_A) = 1/(1−2z) = P_B. So π is Golod, t is decomposable, and E_B (2 generators) is not
isomorphic to E_A ∗ k[t] (3 generators) as a graded algebra, although the Hilbert series agree. The correct general
statement is Theorem 2(c), not a free product. A free product does hold when φ has a DG-algebra section
C′ → C with C ≃ C′ ∗ k⟨τ⟩ (then C⟨v|dv=τ⟩ ≃ C′), in particular in §3.

**Matrix version (statement; proof is the same with ⊗ over S, not written out).** A basic split, S = A/rad A = kⁿ,
J ⊂ rad A with rad·J = J·rad = 0, N_{ij} = dim e_i J e_j, P_A the n×n matrix of series Σ dim Ext^m_A(S_i,S_j) z^m.
Use C_A = T_S(D(rad A)[−1]) and V = D(J) as an S-bimodule. Then (with one fixed index/transpose convention)
P_B ≤ P_A (1 − z² N P_A)^{−1} coefficientwise, with equality iff Ext_B(S,S) → Ext_A(S,S) is surjective.

## 3. The case Ext^{>0}_A(k,k) = 0

**Theorem 4 (proved; overlaps criterion (1) of the Quillen note, see §0).** With A, J, B as in §1, J ≠ 0:
(1) If Ext^{>0}_A(k,k) = 0, then Ext*_B(k,k) = T(D(J)[−2]), the free algebra on t_1,…,t_r; t: D(J) → Ext²_B(k,k)
 is bijective; and A ≅ k ⊕ I_B⊗_B I_B (Quillen's universal central extension). So B determines (A,J).
(2) Conversely, if t is injective and Ext*_B(k,k) is free on t(D(J)), then Ext^{>0}_A(k,k) = 0.
(3) In both cases A is the Hochschild extension of B by the trivial bimodule J with the tautological class
 id ∈ Ext²_B(k,k) ⊗ D(Ext²_B(k,k)).

Proof. (1) φ is onto since E_A = k. By Theorem 2(c), H⁺ = ker φ = ⊕ H t_i is free on t_i. Then H is generated by
the t_i and Hilb H = 1/(1 − r z²), so T(t_1..t_r) → H is an isomorphism. Ext¹_A = 0 gives I_A² = I_A, so the
canonical map I_B⊗_B I_B → I_A, a⊗b ↦ s(a)s(b), is onto; its source has dimension dim I_B + dim Ext²_B(k,k)
= dim I_B + r. (2) k⟨τ_1..τ_r⟩ → C, τ_i ↦ α_i, is a quasi-isomorphism; adjoining v's preserves it (filter by the
number of v's), and k⟨τ,v | dv = τ⟩ ≃ k. ∎

**Theorem 5 (regular Ext across the passage; proved).** Assume Ext^{>0}_A(k,k) = 0 and J ≠ 0. Let
Σ = Hom_A(k,A) = {a ∈ A : a·I = 0} ⊇ J. Then:
(1) k is not projective over A. (If k ≅ eA with e idempotent, then ε(e) = 1 and e·I = 0; as 1−e ∈ I we get
 (1−e)J = 0, so J = eJ ⊂ eI = 0.) This uses only J ≠ 0, I·J = 0.
(2) Hom_B(k,B) = Hom_A(k,B) = Σ/J, and Extⁿ_A(k,A) ≅ Extⁿ_A(k,B) for n ≥ 1.
(3) Ext^{>0}_A(k,A) = 0 ⇔ Ext*_B(k,B) is a free Ext*_B(k,k)-module generated by Hom_B(k,B), i.e. Ext¹_B(k,B) = 0
 and (t_1,…,t_r): Extⁿ_B(k,B) ⊗ D(J) → Extⁿ⁺²_B(k,B) is bijective for all n ≥ 0.
(4) Under (3): RHom_B(k,B) = 0 ⇔ J = Σ.

Proof. (2): apply Hom_A(k,−) to 0 → J → A → B → 0 with Ext^{≥1}_A(k,J) = 0. (3): Theorem 3 with N = B and
E_A = k gives the exact sequence
 Extⁿ_B(k,B) → Extⁿ_A(k,B) → Extⁿ⁻¹_B(k,B)⊗D(J) —δ→ Extⁿ⁺¹_B(k,B) → Extⁿ⁺¹_A(k,B).
If Ext^{≥1}_A(k,B) = 0 then δ is bijective in all degrees n−1 ≥ 0 and Ext¹_B(k,B) = 0. Conversely, if δ is
bijective and Ext¹_B(k,B) = 0, then Extⁿ_B(k,B) → Extⁿ_A(k,B) is zero for n ≥ 2 (δ onto) and Extⁿ_A(k,B) injects
into ker δ = 0. (4): the generator space is Hom_B(k,B) = Σ/J. ∎

**Corollary 6 (the bijection; proved).** Let
 𝒜 = { (A,J) : Ext^{>0}_A(k, k⊕A) = 0, 0 ≠ J ⊂ A, I·J = J·I = 0 }  (k is then automatically of infinite
  projective dimension, so (A,k) is a scalar ARC witness with marked socle subspace J),
 ℬ = { B : Ext*_B(k,k) is free on Ext²_B(k,k) ≠ 0, and Ext*_B(k,B) is the free Ext*_B(k,k)-module on Hom_B(k,B) }.
Then (A,J) ↦ A/J and B ↦ (k ⊕ I_B⊗_B I_B, Tor₂^B(k,k)) are mutually inverse bijections 𝒜/≅ ↔ ℬ/≅.
dim J = dim Ext²_B(k,k), Hom_B(k,B) = Hom_A(k,A)/J. The infinite-grade B (RHom_B(k,B) = 0) correspond exactly to
the pairs with J = Hom_A(k,A) (this needs I·Hom_A(k,A) = 0). One marked central socle line (r = 1) ↔ Ext_B(k,k) = k[t]
with Ext_B(k,B) = k[t] ⊗ Hom_B(k,B).
Proof. Theorems 4 and 5; for B ∈ ℬ the universal extension has kernel Tor₂^B(k,k) ≠ 0, Theorem 4(2) gives
Ext^{>0}_A(k,k) = 0 and Theorem 5(3) gives Ext^{>0}_A(k,A) = 0. ∎

**Example 3 (sanity check that freeness of Ext_B(k,B) is needed).** Quiver 1 ⇄ 2 with arrows a, b; B = kQ/rad²,
augmented at vertex 1; Ext_B(S₁,S₁) = k[t]. Its universal extension A keeps the 2-cycle h at vertex 1 with
h·arrow = arrow·h = 0 and kills the 2-cycle at vertex 2 (dim A = 5). Over A, ΩS₁ = P₂, so Ext^{>0}_A(k,k) = 0
(Theorem 4), but pd_A k = 1 and Ext¹_A(k,A) ≠ 0. Indeed B is self-injective, Ext_B(k,B) = k in degree 0 is not free
over k[t], and Y of Proposition 7 is projective here. So Ext_B(k,k) = k[t] alone does not give a witness.

So the recorded pair (B, A) is one point of this bijection, and "RHom_B(k,B) = 0" is not needed for A to be a
witness: the exact condition on B is freeness of Ext_B(k,B) over Ext_B(k,k) in degree 0.

**Proposition 7 (opposite extension over every B ∈ ℬ with r = 1; proved).** Let B ∈ ℬ with Ext_B(k,k) = k[t],
S = k, K = I_B, and 0 → S → Y → K → 0 the nonsplit extension (class t ∈ Ext¹_B(K,S) = Ext²_B(S,S)). Then
Ext^{>0}_B(Y, Y⊕B) = 0 and Y is not projective. So Y is an ARC counterexample over B, also when B has finite grade.
Proof. The connecting maps Extⁿ_B(S,X) → Extⁿ⁺¹_B(K,X) = Extⁿ⁺²_B(S,X) are multiplication by t (up to sign).
For X = S they are bijective for n ≥ 0 and Hom_B(K,S) = Ext¹_B(S,S) = 0, so RHom_B(Y,S) = 0. Then
Extⁿ_B(Y,Y) ≅ Extⁿ_B(Y,K) ≅ Extⁿ_B(Y,B) for all n. For X = B they are bijective for n ≥ 0 (definition of ℬ), so
Extⁿ_B(Y,B) = 0 for n ≥ 1. Injectivity of Hom_B(S,B) → Ext¹_B(K,B) says every map Y → B kills S; a projective
Y ⊇ S embeds in a free module, contradiction. ∎

**Corollary 8 (further socle quotients, many letters, tower; proved).** Let (A,k) be a scalar witness and
Σ₂ = {a : aI = Ia = 0}.
(1) For every nonzero subspace J ⊂ Σ₂, B_J = A/J lies in ℬ: Ext_{B_J}(k,k) is free on dim J letters of degree 2 and
 Ext_{B_J}(k,B_J) is free on Hom_A(k,A)/J. No B_J is a scalar witness (Ext² ≠ 0); all B_J have the same universal
 central extension A. If dim J = 1, B_J carries the witness Y of Proposition 7.
(2) Many letters: if A comes from an infinite-grade B with Ext = k⟨t_1..t_r⟩, then marking a proper subspace
 J′ ⊂ J of dimension s gives new algebras A/J′ with Ext = k⟨t_1..t_s⟩ and Ext(k, A/J′) free of rank r − s:
 finite grade, still in ℬ. For s = 1 this is a new source of k[t]-type algebras with the witness Y.
(3) Flags: for J′ ⊂ J the map A/J′ → A/J (kernel J/J′, again two-sided trivial) is Golod: with s = dim J′,
 P_{A/J′} = 1/(1 − s z²) and P_{A/J} = 1/(1 − r z²) = P_{A/J′}/(1 − (r−s) z² P_{A/J′}), which is equality (a) of
 Theorem 2. Hence the inflation k⟨t_1..t_r⟩ → k⟨t_1..t_s⟩ is onto with kernel the ideal of the r − s letters of
 D(J/J′). A full flag gives a tower of r Golod maps, each killing one free letter.
(4) Length of the tower: it cannot be iterated. A has Ext²_A(k,k) = 0, so its own universal extension is A.
 An infinite-grade B has Hom_B(k,B) = 0, so it has no two-sided-trivial socle line to kill.

## 4. Comparison with the commutative theory

- Levin's inequality for a surjection R → S of local rings: P_S ≤ P_R / (1 − z(P^R_S − 1)), equality = Golod
  homomorphism (from memory, not source-checked). Here P^A_B(z) = Σ dim Tor^A_i(k,B) zⁱ = 1 + r z P_A(z)
  (proved: Tor^A_i(k,B) ≅ Tor^A_{i−1}(k,k)⊗J for i ≥ 1, from 0 → J → A → B → 0). So Theorem 2(1) is exactly
  Levin's bound, and Theorem 2(2) says: for a kernel killed by the maximal ideal, Golod ⇔ small (Avramov's
  "small homomorphism" = Ext_S(k,k) → Ext_R(k,k) onto; name from memory). Theorem 2 applies verbatim to
  commutative artinian local k-algebras with residue field k.
- Avramov–Levin, "Factoring out the socle of a Gorenstein ring", J. Algebra 55 (1978) 74–83: for an artinian Gorenstein
  local ring R of embedding dimension ≥ 2, R → R/soc R is Golod and P_{R/soc}(z) = P_R(z)/(1 − z²P_R(z)).
  Checked only through secondary sources found by web search (Rossi–Şega, arXiv:1211.6514, quote the statement in
  this form; a 2021 survey arXiv:2103.07767 states the same); original not opened. This is Theorem 2 with r = 1
  plus the extra fact that inflation is onto for Gorenstein R.
- Anick, "Non-commutative graded algebras and their Hilbert series" (J. Algebra 78, 1982): a set α in a connected
  graded algebra G is strongly free iff Hilb(G/(α))^{−1} = Hilb(G)^{−1} + Σ z^{|α_i|} (confirmed via secondary
  sources arXiv:math/9903030, arXiv:0901.4493, which also say "strongly free [Anick] = inert [Halperin–Lemaire]");
  the DG form "H(G⟨v|dv=α⟩) = G/(α)" is from memory. Halperin–Lemaire (Math. Scand. 1987) and Félix–Thomas
  (Ann. Inst. Fourier 39 (1989)): a cell attachment is inert iff H(ΩX) → H(ΩX∪e) is onto (from memory). Theorem 2
  is the same statement for the cochain algebra RHom_B(k,k): A → A/J Golod ⇔ the classes t are inert.

Dictionary obtained: socle extension on the algebra side = derived quotient (cell attachment) on the Ext side;
Golod homomorphism = inert attachment; scalar ARC witness = the attachment that kills *all* of a free Ext algebra
together with freeness of Ext_B(k,B).

## 5. Open

- Matrix (several simples) version: written only as a statement; proof should be the same over S.
- Theorem 2(3) rests on Anick's theorem quoted from memory.
- Many-letter analogue of Proposition 7 (cone of (t_1..t_r): S[−2]^r → S as a module witness): not worked out.
- Whether a scalar witness A exists with Hom_A(k,A) ≠ 0 but Σ₂ = 0 (no two-sided-trivial socle line; then A is
  outside the bijection) is open; likewise witnesses with RHom_A(k,A) = 0.
- A Gorenstein-type sufficient condition for surjectivity of φ (the analogue of Avramov–Levin's theorem) for
  noncommutative A (e.g. A symmetric, J = a central socle line): open. Example 1 shows some condition is needed.
- Formalization-ready form of the sign conventions in (∗) and δ: signs were not tracked ("±"); no statement
  above depends on them.

Sources: [Rossi–Şega arXiv:1211.6514](https://arxiv.org/pdf/1211.6514), [Koszul homology survey arXiv:2103.07767](https://arxiv.org/pdf/2103.07767),
[Growth and relations in graded rings arXiv:math/9903030](https://arxiv.org/pdf/math/9903030), [arXiv:0901.4493](https://arxiv.org/pdf/0901.4493),
[Félix–Thomas, Ann. Inst. Fourier 1989](https://www.numdam.org/item/AIF_1989__39_1_207_0).
