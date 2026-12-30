# On a graded cover the infinite-grade scalar would be exceptional over every field

Date: 2026-12-08
Agent: Claude Fable 5.2 subagent draft, promoted by the lead without independent audit.
Status: conditional on a grading of the recorded algebra with the socle element in nonzero degree, which is open; proved/agent under that hypothesis where marked [P]; not independently audited, not owner-checked

Literature check route: where this note says that a source was verified, checked or confirmed on 2026-12-08, the statement was read on a public web page (an arXiv page or a search result), not through the repository's literature workflow (docs/LITERATURE.md), unless a path under references/ with a line range is given. No source was filed and no TeX line locator was recorded for those checks. They are at discovery level and do not support the status proved/literature.

Labels: [P] proved here, [S] sketch, [C:…] conditional on the named hypothesis, [L] literature from memory (not source-checked), [Spec] speculation, [R] recorded in the repository.

**Main caveat.** Everything in §1–§4 is conditional on hypothesis (Gr) below: a ℤ-grading with deg h ≠ 0.
For the recorded all-field algebra this is **open** (recorded as open, §5). No finite-dimensional algebra over a
finite field with an exceptional object of infinite grade is constructed here. The finite-field problem is not solved.

Conventions. Right modules. Graded = ℤ-graded. Twist: M(j)_n = M_{n+j}. gr B = finite-dimensional graded modules,
degree-0 maps. For finite-dimensional graded M, N: Ext^n_B(M,N) = ⊕_j Ext^n_{gr B}(M,N(j)).

## 0. Overlap

Recorded in this thread:
- claim 430 / note 192254 (doubling, Theorems 4, 7; "the same proof works in the graded category" for the weight grading).
- claim 337 / note 120153: gradings of A and B correspond (Quillen extension is graded); the weight of h is the
  weight of Tor₂^B(k,k); a *finite* grading with nontrivial weight of h gives conditionally a scalar symmetric
  witness; toy pair Δ⊗H (needs an exceptional Δ first); "a grading of the actual all-field sphere algebra
  separating its socle remains open".
- claim 441 / note 193900 §5 last bullet: "ℤ-grading: if t has nonzero weight, S(0) is exceptional in the ℤ-cover" [S there].
- claim 349: on a finite character cover of cyclically permuted socle gluings no exceptional singular scalar.
- claim 439: Zhang twists / cyclic m-fold covers of B⋉K; over fields algebraic over a finite field graded
  automorphisms have finite order.
- note 193750 Lemma 1 (finite rank bounds triangular families), Theorem 3.
- claim 179: a nonnegatively graded algebra with gl.dim A₀ < ∞ has no nonzero graded module of infinite grade.
  So (Gr) is impossible with B ≥ 0 graded and gl.dim B₀ < ∞ (used and reproved for S in Proposition 5.4).

New here: the complete graded Ext table with a self-contained proof from the data of A (Theorem 1); the linear
quiver A_∞^∞ description (Corollary 2); the one-dimensional symmetric locally bounded witness with a direct proof
(Theorem 3); the cyclic quotients (Proposition 4); the interval truncations, with "S is exceptional over B₀" and
the reduction of its grade to one graded Ext group (Proposition 5); the table (Theorem 6).

### Overlap with other threads (grep of all 97 `threads/*/CLAIMS.md`)

Keywords searched: Galois cover, smash product, repetitive, locally bounded, ℤ-cover, exceptional+infinite grade,
graded trivial extension, orbit algebra/category, universal cover.
- Theorem 1 / Corollary 2 (scalar exceptional of infinite grade on the ℤ-cover; A_∞^∞): no claim in another
  thread states it. Nearest: `auslander-reiten-counterexample:441` (speculation bullet, same thread),
  `auslander-reiten-counterexample:337` (finite gradings, conditional). General covering technology only:
  `large-indecomposable-modules` (claim at CLAIMS.md L271: Galois coverings of locally bounded categories with
  torsion-free group; L104 Galois ℤ-covering), `no-gap-indecomposable-lengths` (L293–296, pushdown for C/G),
  `op-invariance` (L285, free admissible actions), `magnitude-module-categories:26`, `ringel-combinatorial-survey`
  (L366), `brick-semibrick-bicompact:219` (bricks and silting on Galois covers). None concerns infinite grade or ARC.
  New part: the statement itself and its proof.
- Theorem 3 (one-dimensional self-orthogonal stable brick over T(B̃) = T(B)#ℤ): special case of the graded
  doubling in `auslander-reiten-counterexample:430`, applied to the internal grading instead of the weight grading;
  related: `auslander-reiten-counterexample:56` (graded trivial extensions inside symmetric stable categories,
  char 0), `:322` (finite repetitive strips: no exceptional object there), `gorenstein-symmetry-counterexample:241`
  (graded trivial extensions of Nakayama algebras; different question), `brick-semibrick-bicompact:58`
  (repetitive orbit algebras; different question). New part: T(B̃) = T(B)#ℤ is symmetric and the witness is the
  one-dimensional module itself, over every field, conditional on (Gr).
- Proposition 5 / Theorem 6: item 5.4 is a case of `auslander-reiten-counterexample:179` (more general there);
  Lemma 1 of note 193750 belongs to `auslander-reiten-counterexample:179/180`;
  `classical-conjecture-campaign:24` (a Serre orbit category with no rigid objects) is a different orbit phenomenon.
  New part: items 5.1–5.3, 5.5 (S exceptional over B₀, grade = Ext^{n+1}_{gr B}(S,B_{>0})) and the table.
I did not open the other threads' notes; the list is from claim statements only.

## 1. Graded Ext table

**Hypothesis (Gr).** A is a finite-dimensional ℤ-graded k-algebra with homogeneous augmentation ε: A → k
(k in degree 0), and h ∈ A is homogeneous of degree w ≠ 0 with hI_A = I_A h = 0 (I_A = ker ε), such that
Hom_A(k,A) = k·h, Ext^{>0}_A(k,A) = 0, Ext^{>0}_A(k,k) = 0. Put B = A/kh (graded), S = k over B.
(Homogeneity of ε is automatic for a ℤ-grading [L: Gordon–Green, simples are gradable]; I keep it as a hypothesis.)

**Theorem 1 [P, C:(Gr)].** For all n ≥ 0 and j ∈ ℤ:
1. Ext^n_{gr B}(S, S(j)) = k if n = 2m, j = −mw for some m ≥ 0; it is 0 otherwise. The generator of
   Ext²_{gr B}(S,S(−w)) is t, and composition with twists of t gives all the isomorphisms.
2. Ext^n_{gr B}(S, B(j)) = 0 for all n ≥ 0 and all j.
Hence S(0) is exceptional in Dᵇ(gr B): Hom(S,S[n]) = k for n = 0 and 0 for n ≠ 0 (no twist; uses w ≠ 0), and it
has infinite grade over the cover B̃ = B#ℤ: RHom_{gr B}(S, P) = 0 for every graded projective P.

Proof. The sequence 0 → k(−w) → A → B → 0 (k(−w) = kh, in degree w) is exact in gr A and consists of
A-bimodules. Tor^A_i(k,k) = D Ext^i_A(k,k) = 0 for i > 0. Apply k⊗_A −: Tor^A_i(k,B) = 0 for i ≥ 2 and
0 → Tor^A_1(k,B) → k(−w) → k → k → 0 with the last map bijective. So L := k⊗ᴸ_A B has H₀ = S, H₁ = S(−w) as
graded right B-modules, and there is a triangle in D(gr B)

  S(−w)[1] → L → S → S(−w)[2],   third map = t.

For a graded B-module N, RHom_{gr B}(L,N) = RHom_{gr A}(k,N). Applying Hom(−,N[n]) gives the exact sequence

  Ext^{n−2}_{gr B}(S,N(w)) –t→ Ext^n_{gr B}(S,N) → Ext^n_{gr A}(k,N) → Ext^{n−1}_{gr B}(S,N(w)) –t→ Ext^{n+1}_{gr B}(S,N) → Ext^{n+1}_{gr A}(k,N).

(1) N = S(j): Ext^n_{gr A}(k,k(j)) is k for n = j = 0 and 0 otherwise. Put E^n(j) = Ext^n_{gr B}(S,S(j)).
n = 0 gives E⁰(j) = δ_{j0}k and E¹(j) = 0. For n ≥ 1 the outer terms vanish, so t: E^{n−1}(j+w) ≅ E^{n+1}(j).
Induction: E^{2m}(j) = E⁰(j+mw), E^{odd} = 0.
(2) N = B(j): from 0 → k(j−w) → A(j) → B(j) → 0, the map Ext^n_{gr A}(k,k(j−w)) → Ext^n_{gr A}(k,A(j)) is
bijective for all n (n = 0: both are k exactly for j = w, and the map sends 1 to h; n > 0: both zero). So
RHom_{gr A}(k,B(j)) = 0 for all j. With F^n(j) = Ext^n_{gr B}(S,B(j)) the sequence gives F⁰ = F¹ = 0 and
F^{n+1}(j) ≅ F^{n−1}(j+w). ∎

Remark [P]. Forgetting the grading, the same proof re-derives the recorded facts Ext*_B(S,S) = k[t], RHom_B(S,B) = 0
from the three facts about A.

**Corollary 2 (the chain) [P, C:(Gr)].** Hom_{Dᵇ(gr B)}(S(i), S(i′)[n]) = k iff n = 2m, i′ = i − mw, m ≥ 0; else 0.
Put X_a = S(−aw)[2a], a ∈ ℤ. Then Hom(X_a, X_b[n]) = k if n = 0 and a ≤ b, and 0 otherwise; the nonzero maps are
the powers of t and compose to nonzero maps. Since all morphisms sit in degree 0, the graded endomorphism category
is formal, so

  thick⟨S(j) : j ∈ wℤ⟩ ≃ per(k A_∞^∞)   (linear quiver ⋯→•→•→⋯, no relations), X_a ↦ indecomposable projective P_a.

(The other residue classes mod w give |w| orthogonal copies.) Under this equivalence the cones
C_a = cone(t: X_a → X_{a+1}) are the simple representations: Hom(C_a,C_b[n]) = k for (b,n) = (a,0) and for one
neighbour b (one of a±1) with n = 1; all other Homs are zero. So the graded lifts of the cone object of the opposite-extension witness
(Y ≅ cone(t) in D_sg(B), with Λ(u) ungraded) are also exceptional of infinite grade: u has internal degree ≠ 0.
Every object of this thick subcategory has infinite grade. It contains the infinite two-sided exceptional
sequence (X_a)_{a∈ℤ}.

## 2. The symmetric side: a one-dimensional witness over a locally bounded symmetric category

T = T(B) = B ⋉ DB with the natural grading (DB)_n = D(B_{−n}).

**Theorem 3 [P, C:(Gr)].**
1. T(B̃) := B̃ ⋉ DB̃ equals T#ℤ, the ℤ-cover of T for this grading. [P: B̃(i,j) = B_{j−i} and
   DB̃(i,j) = D(B̃(j,i)) = D(B_{i−j}) = (DB)_{j−i}.]
2. T#ℤ is a locally bounded **symmetric** category: the form (b,f) ↦ f(1) has degree 0, so T ≅ DT as graded
   bimodules without twist. mod(T#ℤ) = gr T is a Hom-finite Frobenius category (a finite-dimensional graded module
   is gr-projective iff projective iff injective iff gr-injective).
3. The inflated module S = S(0) (one-dimensional, simple, not projective) satisfies
   Ext^n_{gr T}(S,S(j)) = Ext^n_{gr B}(S,S(j)) for all n ≥ 0, j. Hence
   Ext^n_{gr T}(S, S ⊕ P) = 0 for all n > 0 and all P ∈ proj(gr T), and stable End_{gr T}(S) = k.
   So S(0) is a self-orthogonal stable brick over T(B̃), over every field: an ARC / Tachikawa II counterexample
   in the locally bounded symmetric world, of dimension one.
4. Full stable self-maps [S; graded Theorem 4 of note 192254, or AR duality Hom_st(M,N[−1]) ≅ D Hom_st(N,M) in a
   symmetric Frobenius category, L]: Hom_{stgr T}(S,S[n]) = k for n = 0 and n = −1, zero otherwise: k ⊕ Dk[1], as
   the doubling theorem says for an exceptional object.

Proof of 3. Let P_• → S be a graded projective resolution over B. The map P_•⊗_B T → P_•⊗_B B = P_• is onto with
kernel P_•⊗_B DB, whose homology is Tor^B_•(S,DB) = D Ext^•_B(S,B) = 0. So P_•⊗_B T is a graded projective
resolution of S over T, and Hom_{gr T}(P_•⊗_B T, S(j)) = Hom_{gr B}(P_•, S(j)). Now use Theorem 1(1) with j = 0.
Ext^{>0}_{gr T}(S,P) = 0 because P is injective. S is not projective: Ext²_T(S,S) ∋ t ≠ 0 ungraded.
The identity of a nonprojective indecomposable does not factor through a projective. ∎

Check of the doubling hypotheses in the locally bounded setting: used only (i) finite-dimensional Hom spaces in
gr B, gr T; (ii) projective = injective in gr T; (iii) T ≅ DT as graded bimodules; (iv) D is a duality on
finite-dimensional graded modules. All hold. [P for 1–3; 4 is S because I did not rerun Proposition N in gr.]
Other gradings B ⋉ DB(c): same proof of 3; the cover is Frobenius with Nakayama twist (c), symmetric only for c = 0.

Ungraded comparison: Ext^{2m}_T(S,S) = k t^m ≠ 0. Over T(B) the module S is not self-orthogonal; over the cover
t^m lands in S(−mw) ≠ S. Only the grading separates them.

## 3. Finite quotients of the cover

**Proposition 4 (cyclic quotient) [P, C:(Gr)].** Let m ≥ 1, m′ = m/gcd(m,w), B_m = B#(ℤ/m) (finite-dimensional;
modules = ℤ/m-graded B-modules). Then
- Ext*_{B_m}(S(0),S(0)) = ⊕_{a ≥ 0, m | aw} k t^a = k[t^{m′}], generator in degree 2m′; never k.
- S(0) still has infinite grade over B_m (grade is a sum over all twists).
- C = cone(t^{m′}: S[−2m′] → S) has infinite grade and self-maps Λ(u), |u| = 1 − 2m′. By note 192254 Theorem 7
  [R], a high syzygy W of C is an ARC witness over B_m for every m′, and W⊗T is self-orthogonal over the
  symmetric algebra T(B_m) = T(B)#(ℤ/m) iff Hom(C,C[i]) = 0 for i ≤ −2 iff 1 − 2m′ > −2 iff **m′ = 1**.
  For m′ ≥ 2 the class D(u) sits in Ext^{2m′−2}_{T(B_m)}(W⊗T, W⊗T) ≠ 0.
- m′ = 1 means m | w: then S(0) ≅ S(−w) and nothing is gained over B itself (C is the recorded Y, Λ(u), |u| = −1).
Proof. Hom over the ℤ/m-cover is the sum of the ℤ-graded Homs over j ≡ 0 (mod m); use Theorem 1. The cone of a
polynomial generator of degree d has self-maps k ⊕ k[d−1]. ∎
So a cyclic quotient is finite-dimensional and keeps infinite grade, but never has an exceptional scalar, and on
the symmetric side only degree 2 survives.

**Proposition 5 (interval truncation) [P, C:(Gr) and (Pos): B = ⊕_{n≥0} B_n].** Under (Pos), w > 0. For a ≤ b let
B_{[a,b]} be the full subcategory of B̃ on degrees a,…,b (a finite-dimensional algebra, block triangular with
diagonal blocks B₀); its modules are the graded B-modules concentrated in degrees [a,b]. Write S_i for S in degree i.
1. Ext^n_{B_{[a,b]}}(M,N) = Ext^n_{gr B}(M,N) for all M, N concentrated in [a,b]. (Already recorded as claim 178 [R] for
   non-negatively graded algebras; the short proof below is kept for completeness.)
2. Ext^{2m}_{B_{[a,b]}}(S_i, S_{i+mw}) = k for i + mw ≤ b, all other Ext between the S_i vanish. Each S_i is
   exceptional; the S_i in one residue class form a finite linear chain (quiver A_N).
3. Ext^n_{B_{[a,b]}}(S_i, B_{[a,b]}) ≅ ⊕_{j=a}^{b} Ext^{n+1}_{gr B}(S_i, B(−j)_{>b}): the grade is carried only by
   the parts of the projectives cut off above b (boundary effect).
4. **gl.dim B₀ = ∞ is forced.** (This is the first assertion of claim 179 [R] and a case of claim 266 [R]; the
   proof below uses the graded Cartan matrix as in claim 219.)
   So the easy case "B₀ semisimple or of finite global dimension" never occurs together with (Gr).
5. Take a = b: B_{[b,b]} = B₀, a finite-dimensional algebra, and S is an **exceptional B₀-module**:
   Ext^n_{B₀}(S,S) = Ext^n_{gr B}(S,S) = 0 for n > 0. Its grade over B₀ is given by
   Ext^n_{B₀}(S,B₀) ≅ Ext^{n+1}_{gr B}(S, B_{>0}) (n ≥ 0).
   Hence: S is an exceptional module of infinite grade over the finite-dimensional algebra B₀ iff
   Ext^{n}_{gr B}(S, B_{>0}) = 0 for all n ≥ 1. **Undecided** (both (Gr)+(Pos) and this vanishing are unknown).
   The same holds for every interval with the condition of item 3.
Proof. 1: truncation M ↦ M/M_{>b} is exact, sends graded projectives generated in degrees ≤ b to projectives of
B_{[a,b]}, kills those generated above b, and Hom_{gr}(P,N) = Hom(P/P_{>b},N) for N in degrees ≤ b. A graded
projective resolution of M therefore truncates to a projective resolution over B_{[a,b]} with the same Hom complex
into N. 2: from 1 and Theorem 1. 3: apply 1 to N = B(−j)/B(−j)_{>b} and use Theorem 1(2) in the long exact
sequence of 0 → B(−j)_{>b} → B(−j) → B(−j)/B(−j)_{>b} → 0. 4: suppose gl.dim B₀ < ∞. For a finite-dimensional graded N the number χ(S,N) = Σ_n (−1)^n dim Ext^n_{gr B}(S,N)
is a finite sum (by 1 it is computed over a window algebra, which is triangular with blocks B₀, so of finite global
dimension) and is additive in N. Put v_l(q) = Σ_d χ(S, S_l(−d)) q^d ∈ ℤ[[q]] for the simples S_l of B₀, and let
C_d be the matrix of composition multiplicities of the degree-d parts e_iB_d. Theorem 1(2) and additivity give
0 = χ(S,P_i(−c)) = Σ_{d,l} (C_d)_{il} χ(S,S_l(−c−d)) for all i, c, i.e. C(q⁻¹)v(q) = 0 with C(x) = Σ_d C_d x^d.
C₀ is the Cartan matrix of B₀, invertible over ℚ since gl.dim B₀ < ∞, so det C(q⁻¹) is a nonzero Laurent
polynomial; C(q⁻¹) is invertible over the field ℚ((q)) and v = 0.
But v_S(q) = Σ_m q^{mw} ≠ 0 by Theorem 1(1). Contradiction. 5: item 1 for a = b, then item 3 with j = b. ∎
Without (Pos) (mixed signs) intervals are not convex and I prove nothing. [Spec] Item 5 is a possible route to
the open problem: a positively graded (A,h) would give the candidate B₀ at once; the test is one graded Ext vanishing.
Sanity check [P]: for the characteristic-zero toy B = Δ⊗H of §5 (arrow a in degree 1, b in degree 0), B₀ = Δ⊗kA₂ and
S = N⊗U is exceptional of infinite grade over B₀, as item 5 predicts; there the vanishing holds, but Δ was the input.
Compare claim 322 [R]: no exceptional object in finite repetitive strips of
the symmetric construction.

## 4. Relation with the finite-rank theorem

Graded Euler pairing: χ_q(S,S) = Σ_{j,n} (−1)^n dim Ext^n_{gr}(S,S(j)) q^j = Σ_{m≥0} q^{−mw} = 1/(1 − q^{−w}). [P, C:(Gr)]
- ℤ-cover: χ(S(i),S(i′)) = coefficient of q^{i′−i}: a unitriangular infinite matrix, inverse 1 − q^{−w}.
- ungraded or ℤ/m: one must put q = a root of unity ζ with ζ^m = 1, and sum; q = 1 is always among them and is a
  pole. The Euler form is not defined on S (total Ext infinite).

**Theorem 6 (what each finite model loses) [P, C:(Gr); row 3 also needs (Pos)].**

| category | finite-dimensional | S exceptional | S of infinite grade | Euler form on the S-orbit |
|---|---|---|---|---|
| ℤ-cover B̃ | no | yes | yes | defined, infinite rank |
| cyclic quotient B#ℤ/m (incl. B) | yes | no: k[t^{m′}] | yes | χ(S,S) undefined |
| interval B_{[a,b]}, e.g. B₀ | yes | yes | undecided: iff boundary Ext of Prop. 5.3 vanish | not defined on K₀ (gl.dim = ∞ forced) |

Moreover [P]: (a) the family (X_a)_{a∈ℤ} of Corollary 2 has χ(X_a,X_b) = 0 for a > b and χ(X_a,X_a) = 1, so by
Lemma 1 of note 193750 [R] no category of finite Euler rank contains it: finite rank + infinite triangular orbit
forces χ(X,X) = 0, i.e. an odd class. The cover escapes only because its rank is infinite.
(b) Pigeonhole: if a twist-compatible functor to a category 𝒯′ identifies S(j) with S(j+m) for one m ≥ 1 and
Hom_{𝒯′} is the sum of Homs over the fibre (a Galois covering functor with group mℤ), then t^{m′} becomes a
nonzero self-map of degree 2m′ > 0; the image of S is not exceptional.
Which hypothesis fails where: the forced-odd-class theorem needs finite total Ext and finite rank. On the cover the
rank is infinite (no forcing; S exceptional). On a cyclic quotient total Ext is infinite (the even tail k[t^{m′}]
returns); a cone makes it finite and then the odd class u appears, as forced. On an interval S stays exceptional;
finite global dimension would kill infinite grade, but Proposition 5.4 shows the interval algebras have infinite
global dimension, so the finite-rank argument does not apply and infinite grade there is undecided.
Not proved: an abstract theorem "Hom-finite + ℤ-action + finite rank modulo the action ⟹ no exceptional object of
infinite grade on any finite quotient". Statement (b) covers only orbit (pushdown) quotients. [Spec] for others,
e.g. triangular gluings (claim 441) are not excluded.

## 5. Does the recorded A carry such a grading?

Not decided; recorded as open. Note 120153 (claim 337) status line: "A grading of the actual all-field sphere
algebra separating its socle remains open." What is recorded there [R]: gradings of A and of B correspond; the
degree of h is the degree of Tor₂^B(k,k); weights from vertex shifts alone give trivial weight on closed paths;
finite tests for finite abelian gradings; for sphere marks in a finite directed window Σ(1 − 1/d_n) ≤ r, and a
compatible equivariant successor forces trivial orientation weight; over fields algebraic over a finite field
every automorphism has finite order (so an automorphism σ(h) = qh only gives a finite cyclic grading there,
i.e. Proposition 4, not Theorem 1). A ℤ-grading is not an automorphism question: it is a G_m-action, and it exists
over 𝔽_p or not independently of orders of elements of 𝔽_p^×.
Toy example: none known over a finite field. The recorded toy pair B = Δ⊗H (H = radical-square-zero oriented
2-cycle, one arrow in degree 1; note 120153) is ℤ-graded with deg t = ±1, but it needs Δ with an exceptional
infinite-grade object first (characteristic 0, claim 126), so it gives nothing new. Tensoring a recorded
all-field B₁ (trivial grading) with H gives graded Ext k[t₁]·t₂^j: Ext_{gr}(S,S) = k[t₁], not exceptional. [P]
So Theorems 1, 3 stay conditional on (Gr). [Spec] The torus weights of the construction (H(zt) = H(z)H(t)) suggest
looking for (Gr) before the finite step, but I found no recorded statement giving deg h ≠ 0.

### Addendum: what a test of the grading hypothesis needs

A check on 2026-12-08 found no presentation of the recorded all-field algebra A in the repository: claim 290 is an
existence statement, and the notes 071020, 093025 and 173624 of 2026-12-08 say that the multiplication table and the
dimension were not computed. So the weight lattice of a presentation could not be computed, and (Gr) stays not decided
in every characteristic. Three presentation-free remarks, [P] with short proofs, not audited:

- A grading defined by integer weights d_i on a complete set of orthogonal idempotents, deg(e_iAe_j) = d_j − d_i,
  gives deg h = 0: since hI = Ih = 0, h = e h e for the one idempotent e not in I. (Recorded in quiver form in
  claim 337.) So (Gr) needs a one-parameter group that is not inner.
- Ext¹_A(k,k) = 0 gives I = I², so every derivation d of A preserves the augmentation; with the recorded fact that d
  preserves k·h, d ↦ d(h)/h is a linear form θ on HH¹(A).
- In characteristic 0, A ⊗ k̄ has a ℤ-grading with homogeneous augmentation and deg h ≠ 0 if and only if θ ≠ 0.
  (⇒: the Euler derivation. ⇐: the semisimple part d_s of d is a derivation, quoted from memory; its eigenspaces
  grade A by a finitely generated subgroup of k̄, and an additive map to ℤ that is nonzero on the eigenvalue of h
  gives the grading.) This is an exact linear test once a table exists. In characteristic p a derivation gives only a
  grading by ℤ/p (claim 337), and the question is about a torus in the automorphism group; not decided.

## 6. Three lines to remember

1. If h has nonzero ℤ-degree w, then on the ℤ-cover the scalars S(j) are the projectives of the linear quiver
   A_∞^∞ (maps = powers of t, t: S → S(−w)[2]), all of infinite grade: S(0) is exceptional of infinite grade and
   is a one-dimensional self-orthogonal stable brick over the symmetric locally bounded category T(B)#ℤ, over every field.
2. Finiteness is the obstacle: ℤ-cover = exceptional + infinite grade, not finite; cyclic quotient = finite +
   infinite grade, but Ext = k[t^{m′}] (proved); interval (for B ≥ 0 graded, e.g. the degree-0 part B₀) = finite +
   exceptional, gl.dim B₀ = ∞ forced, infinite grade undecided (one boundary Ext vanishing).
3. All of this is conditional on a ℤ-grading with deg h ≠ 0, which is open for the recorded algebra; the
   finite-field finite-dimensional problem is not solved.
