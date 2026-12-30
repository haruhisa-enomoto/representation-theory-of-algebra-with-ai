# The forced odd class is kept by homogeneous witnesses and cancelled by non-homogeneous ones

Date: 2026-12-08T19:37:50+09:00
Agent: Claude Fable 5.2 subagent (two kinds of witness) in the lead's 19:00–20:30 JST sprint of 2026-12-08; promoted by the lead without independent audit.
Status: proved/agent for the statements marked proved; literature statements carry their own labels (verified today or from memory). Not independently audited, not owner-checked.

Literature check route: where this note says that a source was verified, checked or confirmed on 2026-12-08, the statement was read on a public web page (an arXiv page or a search result), not through the repository's literature workflow (docs/LITERATURE.md), unless a path under references/ with a line range is given. No source was filed and no TeX line locator was recorded for those checks. They are at discovery level and do not support the status proved/literature.

Overlap with earlier claims (keyword check of all threads' claim catalogs on 2026-12-08, statements only; bare numbers are claims of this thread). Already recorded: the two-sided recurrence (180), Euler vanishing in every weight and non-gradability of the witnesses with singular endomorphisms k (179, 182), isotropy of the orbit classes (62, 190), the symmetric duality (102, 184). Added here and recorded as claim 440: vanishing of H_e beyond the width, the degree window, the odd class in degrees [−w,−1], and the case dim H=2. A second reading of the catalogs on the same evening found further related earlier claims; they are listed in the Dependencies line of the claim and in the table at the end of the overview note 2026-12-08-195437.

Labels: [P] proved here, [R] recorded in the repository (not reproved), [L] standard / literature, [S] speculation.
Conventions of the thread: k a field, right modules, B smooth means finite global dimension. H(W) denotes the graded algebra ⊕_n Hom_{D_sg}(W, W[n]) of a witness W.

## 0. Summary, overlap, and two corrections to a tempting framing

Recorded already [R] (note `2026-12-06-165933-recurrence-flows-and-filtrations-...`, claims 179–182, 204;
ledger line "[Recurrence, flows and filtrations]"):

- Theorem A / claim 180: ARC over B⋉K (B smooth) = wandering presilting orbit with return.
- Theorem B, Corollary 4.1 / claim 179: over a graded-smooth algebra, finite Tate cohomology has Euler
  characteristic 0 in every weight. So a "type I" witness has an odd negative class; smallest pattern Λ(u), |u| = −1.
- Claim 182: a witness with H = k ("type II") is not graded-smooth and has an infinite graded shadow.
- Section 7 of that note: both families share circle → freezing → 3-sphere → polynomial tail, and differ in the
  exit scalar: 1 − qᵐ (type I) or m (type II).

New here (small, but self-contained):

- Lemma 1 and Lemma 2: the finite-rank argument with no functor and no return condition (only a stationary Gram
  matrix, or only a triangular one). Lemma 2 gives Theorem B's vanishing in six lines.
- Theorem 3: for a claim-180 witness the forward orbit is *automatically* orthogonal far out
  (H_e = 0 for e > width of X), so χ(H_e) = 0 for all e with no finiteness assumption; explicit window for the
  degree of the odd class; "H = k iff exceptional + fully orthogonal orbit", and this never happens.
- Remark 4: on the symmetric side H ≅ DH[1] always, so H = k is impossible for every symmetric witness over every
  field; the right question there is H⁰ = k, and by the doubling theorem this is again Λ(u) with u in weight 1.
- Section 4(b): all Euler numbers vanish in both families, so recurrence, GL_n(ℤ)-orbits and reduction mod p of
  χ_e give no obstruction and no help. The characteristic-p obstruction is at the level of the differential.
- Proposition 6 (a derivation kills p-th powers) is only the elementary core of what claim 149 already records
  in stronger form; new is its reading in orbit language: over a finite field the shadow orbit must have
  returns that are not powers of one periodicity map.

Two corrections to a tempting way of posing the question (both follow from the records):

1. The dividing line is not "characteristic zero versus all fields". It is "homogeneous versus non-homogeneous".
   The graded-smooth Type I example is type I and has H = Λ(u), |u| = −1, exactly like the all-field example. Only the
   type II examples (192; characteristic 0) have H = k.
2. The H = k example does not escape Lemma 1 by a non-orthogonal *wandering* orbit with negative-degree maps.
   Inside the setting of claim 180 there is no escape at all (Theorem 3). It escapes by leaving that setting:
   its orbit over the graded shadow is not wandering, it *returns in positive degrees* (a periodic point with a
   polynomial tail), and a non-homogeneous deformation cancels the tail against the odd class.

## 1. The finite-rank lemmas

Let V be an abelian group with a bilinear form ⟨ , ⟩ : V × V → ℚ. Put rad = {x : ⟨x, V⟩ = 0} and
r = dim_ℚ (V/rad)⊗ℚ, the rank. Example: V = K₀(𝒯) for a triangulated category 𝒯 with
Σ_n dim Hom(X,Y[n]) < ∞ for all X, Y, and ⟨X,Y⟩ = χ(X,Y) = Σ_n (−1)ⁿ dim Hom(X,Y[n]). For 𝒯 = Dᵇ(mod B),
gl.dim B < ∞, r ≤ rank K₀(B) = number of simples.

**Lemma 1 (triangular families) [L; this is the bound for exceptional sequences].** Let r < ∞ and
x₁,…,x_N ∈ V with ⟨x_i,x_j⟩ = 0 for i > j and ⟨x_i,x_i⟩ ≠ 0 for all i. Then N ≤ r.
In particular: if 𝒯 has finite rank and contains infinitely many objects X_n with χ(X_m,X_n) = 0 for m > n
(for instance pairwise orthogonal in all degrees) and χ(X_n,X_n) = c for all n, then c = 0.

Proof. Let Σ a_i x_i ∈ rad. Pair with x₁: only i = 1 contributes, so a₁⟨x₁,x₁⟩ = 0 and a₁ = 0. Pair with x₂,
then x₃, and so on: all a_i = 0. So the x_i are independent in (V/rad)⊗ℚ. ∎

**Lemma 2 (stationary families) [P].** Let r < ∞ and x₀, x₁, x₂, … ∈ V with ⟨x_a,x_b⟩ = c_{a−b} depending only on
a − b (c_e ∈ ℚ, e ∈ ℤ). Then there are d ≤ r and q₀,…,q_d ∈ ℚ with q₀ ≠ 0 ≠ q_d and

  Σ_{s=0}^{d} q_s c_{e+s} = 0   for all e ∈ ℤ.

Consequently, if c_e = 0 for all large e, or for all small e, then c_e = 0 for all e; in particular c₀ = 0.

Proof. For m ≥ 0 let P_m be the space of q ∈ ℚ^{r+1} with Σ_s q_s c_{e+s} = 0 for all e ≤ m. The r+1 elements
x_m,…,x_{m+r} are dependent modulo rad: some q ≠ 0 has Σ_s q_s x_{m+s} ∈ rad. Pairing with x_b (b ≥ 0) gives
Σ_s q_s c_{m+s−b} = 0, so q ∈ P_m. Thus P₀ ⊇ P₁ ⊇ ⋯ is a decreasing chain of nonzero subspaces of ℚ^{r+1}; it is
stationary, and a nonzero q in the intersection satisfies the relation for all e ∈ ℤ. Drop the zero entries at
both ends of q and shift e. For the consequence: if c_e = 0 for all e > E, the relation at e = E reads
q₀c_E = 0; go down by induction. The other side uses q_d. ∎

Remarks. (a) Lemma 2 is the functor-free core of Theorem B of the recorded note (there x_a = [FᵃX] and
stationarity is the return condition). (b) c_e integral for all e forces more (the minimal relation is
bi-monic; recorded in the ledger as "bi-monic denominators"); not needed below.

## 2. Type I in claim-180 language: the class u is forced, and the orbit is orthogonal

Setting (claim 180): B finite-dimensional, gl.dim B < ∞, K a B-bimodule, Λ = B⋉K, F = K⊗ᴸ_B −[1] on Dᵇ(mod B).
X ≠ 0 in Dᵇ(mod B) with cohomology in degrees [a,b], width w = b − a. Conditions:

- (D1) F : Hom_B(FⁱX, Z[n]) → Hom_B(F^{i+1}X, FZ[n]) bijective for all i ≥ 0, n, Z (the left adjoint returns the orbit);
- (W) Hom_B(FⁱX, X[n]) = 0 for i ≥ 0, n > 0, and Hom_B(X, FʲX[n]) = 0 for j > 0, n > 0.

By claim 180 [R], ARC fails for Λ iff such an X exists, and with (D1) (Proposition 3.3(4) of the note [R])

  H = ⊕_{e∈ℤ} H_e,   H_e = RHom_B(FᵉX, X) (e ≥ 0),   H_e = RHom_B(X, F^{−e}X) (e < 0),

with product g∘Fʲ(f). H_e is the part of weight e for the grading B in degree 0, K in degree 1.

**Theorem 3 [P, given the formula above].** Let X satisfy (D1) and (W). Then:

1. (Window.) For e ≥ 0: Hⁿ_e = 0 unless e − w ≤ n ≤ 0. For e < 0: Hⁿ_e = 0 for n > 0. In particular H_e = 0 for all
   e > w: far out, the forward orbit is orthogonal to X in all degrees, with no assumption.
2. (Stationarity.) RHom_B(FᵃX, FᵇX) ≅ H_{a−b} for all a, b ≥ 0.
3. (Euler law.) χ(H_e) = 0 for every e ∈ ℤ. No finiteness of H is assumed.
4. (The class u.) H₀ = RHom_B(X,X) contains a nonzero class of odd degree n with −w ≤ n ≤ −1. So w ≥ 1 (X is not
   a shifted module), X is not exceptional in Dᵇ(mod B), dim H ≥ 2 and H ≠ k.
5. (Smallest case.) dim H = 2 iff H = Λ(u) with |u| odd in [−w,−1] and u of weight 0. Then RHom_B(FᵃX,FᵇX) = 0
   for all a ≠ b: the orbit is fully orthogonal. For K = DB the degree is |u| = −1.
6. (Answer to "H = k iff".) H = k iff RHom_B(X,X) = k and RHom_B(FᵉX,X) = 0 = RHom_B(X,FᵉX) for all e > 0, i.e.
   X is exceptional with fully orthogonal orbit. By 4 this never happens. More sharply: χ_B(X,X) ≠ 0 is
   incompatible with (D1)+(W), whether or not the orbit is orthogonal.

Proof. (1) K⊗ᴸ_B− is right t-exact, so FᵉX has cohomology in degrees ≤ b − e, and X[n] in degrees ≥ a − n. So
Hom_B(FᵉX, X[n]) = 0 for n < e − w (e ≥ 0), and (W) gives n ≤ 0. For e < 0, (W) gives n ≤ 0. (2) Apply (D1) b times for a ≥ b (Z = X, FX, …), a times for a < b (Z = F^{b−a}X, …).
(3) Put x_a = [FᵃX] in V = K₀(B) and c_e = χ(H_e). By (2), ⟨x_a,x_b⟩ = c_{a−b}. By (1), c_e = 0 for e > w.
Lemma 2 gives c_e = 0 for all e. (Without Lemma 2: the objects F^{m(w+1)}X, m ≥ 0, are a triangular family with
diagonal c₀, so c₀ = 0 by Lemma 1.) (4) H⁰₀ = End_B(X) ≠ 0, H₀ sits in degrees [−w,0], and χ(H₀) = 0.
(5) dim H = 2 forces H = H₀ = k ⊕ k·u by (4); u² = 0 for degree reasons; orthogonality is (2). For K = DB,
claim 180 says H_e sits in degrees −1, 0. (6) is (2) and (4). ∎

Reading. The general finite-rank lemma is Lemma 1. Theorem 3 says more: in the graded-smooth world the
hypothesis "pairwise orthogonal" need not be assumed, because right t-exactness of K⊗ᴸ− plus the witness
condition gives one-sided orthogonality far out, and Lemma 2 propagates it. Part (3) is Corollary 4.1 of the
recorded note (claim 179) in the witness case; the window (1), the bounds in (4), (5), (6) are spelled out here.

The all-field example [R, reader account "The Euler pairing and the dimension of the sphere"]. The marks X_n are
pairwise orthogonal in all degrees, the successor functor has an adjoint returning them (this is (D1)), and each
mark has self-maps H*(S³) = k ⊕ kc, |c| = 3, after gluing. In a finite directed model Lemma 1 applies:
χ = 1 + Σ(−1)ʲm_j = 0 for a wedge of m_j spheres of dimension j, so an odd class exists; the witness condition
leaves only m₃ = 1. In the final algebra c (degree 3, path-fibration weight 1) becomes u of degree 3 − 4 = −1,
and H(Y) = Λ(u). This is the pattern of Theorem 3(5): fully orthogonal orbit, two-dimensional H. (I did not check
that the final B is literally of the form B′⋉K with B′ smooth; the reader account applies Lemma 1 in the directed
model, and that is all that is used. The path-fibration weight is not the weight e of Theorem 3.) Nothing depends
on the field, because orthogonality of different weights is a property of a grading, not of a scalar.

Scalar S versus Y [R]. Ext*_B(S,S) = k[t] is infinite, so S is not a finite pattern at all; Y = cone(t) is.
k[t] and Λ(u) are Koszul dual (the Koszul note 193024), and the divided-power resolution d b_n = u b_{n−1} has coefficient 1
in every characteristic.

**Remark 4 (symmetric side) [L + the doubling note 192254].** Let T be a symmetric algebra and M a T-module. Then
stmod T is (−1)-Calabi–Yau: Hom(M,N[i]) ≅ D Hom(N,M[−1−i]) (Auslander–Reiten formula with τ = Ω²). So
Hⁱ(M) ≅ D H^{−1−i}(M), and if H(M) is finite then χ(H(M)) = 0. Hence H = k is impossible for every witness over a
symmetric algebra, over every field, graded-smooth or not; a stable brick has H⁰ = k and then H^{−1} = k.
For witnesses induced from X ∈ ker ν (the doubling note 192254, Theorem 4): H = E ⋉ DE[1], E = RHom_B(X,X), with E in weight
0 and DE[1] in weight 1; dim H = 2 dim E. So:

- X exceptional of infinite grade (E = k): H = Λ(u), u = 1* in weight 1. Stable brick. (Characteristic 0: T(Δ) [R].)
- all-field case: Z = cone(t : S[−2] → S) ∈ ker ν, isomorphic to Y in D_sg(B), E = Λ(u₀) with u₀ in weight 0:
  H has dimension 4 and H⁰ = k ⊕ k·u₀* = dual numbers [R].

So on the symmetric side both kinds carry a class of degree −1; they differ in its weight (1 or 0), i.e. in
whether it is the Serre dual of the identity or an own class of X.

## 3. Type II in the same language: a returning orbit and a non-homogeneous cancellation

All facts in this section are [R] (note 165933 §7 steps 1–3, guide note, claims 101, 118, 179, 182, 257); the
formulation as one proposition is mine.

**Proposition 5 (the characteristic-zero exceptional example).** Notation of the note: T the join algebra of two
frozen circles with X = (V₁,V₂,V₁⊗V₂); L = L_η its one-vertex extension twisted by the Hochschild 3-class η;
L₀ the case η = 0. Then:

(a) (T, X) is graded-smooth and Lemma 2 applies (Corollary 4.1 of the note). H = k ⊕ kc, |c| = +3, both in weight 0. The orbit is fully
    orthogonal and χ = 1 − 1 = 0, as Lemma 1 demands. It is not a witness: c has positive degree.
    c is the leftover class: the join of the two tangent classes τ₁, τ₂. Each τ_i is the value on the moving point
    of the Euler derivation of the torus (lineage note 192740, T3(b′), characteristic 0; q of infinite order makes the point
    move). c is the value of a class η ∈ HH³, the boundary of δ⊗τ.
(b) L₀ is graded-smooth (T in its degrees, the new bimodules in degrees N, N, 2N, N > 2m). Over it
    Ext*_{L₀}(X,X) = (k ⊕ kc) ⊗ k[u]: uʳ in degree 2r and c·uʳ in degree 2r+3, both in weight 2Nr.
    In orbit language (quasi-Veronese base B′, functor F): Hom(FᵉX, X[n]) ≠ 0 exactly for e = 2Nr, n ∈ {2r, 2r+3}
    (r ≥ 0, up to the sign convention for weights), each of dimension one. So the orbit is **not** wandering:
    it returns at every multiple of 2N, in *positive* degrees. Every weight has χ = 1 − 1 = 0.
(c) L is a filtered deformation of L₀, not homogeneous. The first differential is d(uʳ) = r·c·uʳ⁻¹, from weight
    2Nr to weight 2N(r−1). In characteristic 0 it is exact except at 1, so H(X) = k over L and X is a witness.
    The class c is spent against u; the classes c·uʳ⁻¹ against uʳ. In characteristic p the pair
    (c·uᵖ⁻¹, uᵖ) is not cancelled.
(d) L (and Λ₁₉₂) has no grading with smooth degree-zero part (claim 179; note §7 step 3), in
    agreement with Theorem 3(6).



Why this escapes Lemma 1 / Theorem 3. Not by Euler numbers: all c_e are 0 on the shadow. It escapes because
(i) the shadow orbit returns infinitely often, so the shadow H is infinite (claim 182 says this is necessary);
(ii) the deformation is not homogeneous, so the cancellation pairs classes of *different* weights. The count is
1 + Σ_{r≥1}(1 − 1) regrouped as (1 − 1) + (1 − 1) + ⋯: an Eilenberg swindle along the tail. A finite pattern
cannot be regrouped (claim 182), and a homogeneous differential cannot regroup across weights (Theorem 3).

## 4. Finite fields: what is excluded, what is not

(a) [P] Theorem 3 holds over every field. A witness with H = k, or an exceptional object giving one, is never
obtained from an orbit (of points or of weights) in a smooth base. Replacing the q-orbit by the weight orbit
(lineage note 192740, T4/T7) keeps the construction homogeneous, so it keeps u. This is why the all-field example has Λ(u).

(b) [P, negative] No obstruction and no help comes from the recurrence of χ_e, from finiteness of GL_n(ℤ)-orbits,
or from χ_e mod p: in both families every χ_e is 0 (Theorem 3(3) for type I; Proposition 5(b) for the type II
shadow). The Euler form does not see the difference between the two kinds. The difference is in the differential.

(c) **Proposition 6 (derivation obstruction) [P, elementary; stronger form recorded as claim 149].** Let k have
characteristic p > 0 and let (E, d) be a graded-commutative k-algebra with a derivation d of degree +1, d² = 0.
Then d(xᵖ) = 0 for every even x. For E = k[u] ⊗ Λ(c), |u| even, |c| = |u| + 1, d(u) = λc ≠ 0:
H(E,d) = k[uᵖ] ⊗ Λ(c·uᵖ⁻¹), never k. For a free module with basis b_m, c·b_m (m ≥ 0) and d(b_m) = c·b_{m−1}
(coefficient 1; the divided-power form, b_ib_j = binom(i+j,i) b_{i+j}), H = k over every field and over ℤ.

Proof. d(xᵖ) = p·xᵖ⁻¹d(x) = 0. In the first case d(uᵐ) = mλ·c·uᵐ⁻¹ and d(c·uᵐ) = 0; cycles are spanned by uᵐ (p | m)
and all c·uᵐ, boundaries by c·uᵐ⁻¹ (p ∤ m). In the second case d maps the span of b_m (m ≥ 1) isomorphically
onto the span of all c·b_m, and d is a derivation by Pascal's rule. ∎

Meaning in orbit language. In Proposition 5(b) the return at time 2Nr is uʳ, the r-th Yoneda power of the first
return u : F^{2N}X → X[2] (a periodic point). The spectral sequence of a multiplicative filtration is
multiplicative, and for degree and weight reasons only one page can connect uʳ with c·uʳ⁻¹; on that page d is a
derivation, so the coefficient is forced to be r. Hence, with this shadow, uᵖ survives in characteristic p for
*every* multiplicative filtered deformation, not only the recorded one. (Conditional on multiplicativity of the
weight spectral sequence in the Tate range; for the exterior-linear Hochschild deformations claim 149 [R] proves
the result: Yoneda algebra polynomial ⊗ exterior in degrees p(d−1), p(d−1)+1, and no witness when the original
Yoneda algebra is finitely generated.)
So over a finite field a type II witness needs a shadow orbit whose returns are **not** powers of one
periodicity map: at least the returns at times pⁱ·e₀ must be indecomposable (a Yoneda algebra that is not
finitely generated), or the base must carry more odd classes than c (as for K(ℤ,3) instead of S³; Kudo
transgression, from memory, not source-checked).

(d) [S] The three exit scalars form one family: 1 − qᵐ ∈ k (a group element of the torus; needs infinite order),
m ∈ k (the Lie algebra of the torus: the Euler derivation acts on weight m by m; needs characteristic 0), and 1
(the integral form d b_m = c·b_{m−1}). Only the third is available over a finite field. It is already present in
the all-field example, but used the other way: as the resolution of k over Λ(u), so u is kept and
Ext(S,S) = k[t]; it is not used as a deformation that kills c. Candidate mechanism for H = k over a finite field:
a filtered algebra whose shadow has returns b_m at all times m·e₀ with first differential d b_m = c·b_{m−1} and
the b_m not powers of b₁. Claim 150 [R] excludes ΩSᵈ as a scalar cohomology ring inside one recorded
construction (finite fibre charts) in characteristic p; so the mechanism is not available there, and I know no
construction where it is. lineage note 192740, T2 (growth) and T5 (no finite capture) do not decide it. Open.

(e) [P] On the symmetric side the question "stable brick over a finite field" is, by the doubling note 192254, Corollary 9,
the question of an exceptional object of infinite grade, i.e. of a type II object over some (non-symmetric)
algebra. By (a) and claim 179 that algebra is not graded-smooth when the object is a simple module.
So the open finite-field problems of both sides are one problem: a type II object.

## 5. One paragraph to remember

In any homogeneous model (a smooth category with a successor functor, or a grading with smooth degree-zero
part) a witness orbit is automatically orthogonal far out, the Euler form has finite rank, and so the self-maps
of the witness have Euler characteristic 0 in every weight: an odd class is forced. The smallest case is the
3-sphere class c. **The two kinds of witness differ by exactly what is done with this one class.** Type I keeps
it: a reflection moves c to degree −1, the algebra stays graded, H = Λ(u), and nothing depends on the field once
an orthogonal orbit exists (q of infinite order, or weights over any field). Type II kills it: a non-homogeneous
deformation cancels c against a new even class u and then cuʳ⁻¹ against uʳ for all r, with coefficient r; this
needs an infinite tail and r ≠ 0 in k for all r, so characteristic 0; the result is H = k and an exceptional
object of infinite grade. Over a finite field type I exists, and type II is open; by Proposition 6 and claim 149
it would need a tail with coefficient 1 (returns that are not powers of one periodicity map) instead of a
polynomial one. On the symmetric side both kinds have a class of degree −1 (Calabi–Yau duality), and the
difference is whether the stable endomorphism ring is k or the dual numbers.

## 6. Status table

| Statement | Status |
|---|---|
| Lemma 1 | [L] standard |
| Lemma 2 | [P] |
| Theorem 3 (1),(2),(4)–(6) | [P] given Proposition 3.3(4) of note 165933 [R] |
| Theorem 3 (3) | [P]; equals Corollary 4.1 of note 165933 / claim 179 in the witness case |
| Remark 4 | [L] + the doubling note 192254, Theorem 4 |
| Proposition 5 | [R], reformulated; not re-verified |
| Proposition 6 | [P] elementary; stronger form is claim 149 [R] |
| Orbit reading of Proposition 6 ("returns not powers of one map") | [P] conditional on a multiplicative weight spectral sequence |
| 4(d) coefficient-1 mechanism over finite fields | [S], open |
