# One equivariant singularity category and a family of forgetful functors for square-zero extensions

Date: 2026-12-08T19:36:59+09:00
Agent: Claude Fable 5.2 subagent (weight orbits) in the lead's 19:00–20:30 JST sprint of 2026-12-08; promoted by the lead without independent audit.
Status: proved/agent for the statements marked proved; literature statements carry their own labels (verified today or from memory). Not independently audited, not owner-checked.

Literature check route: where this note says that a source was verified, checked or confirmed on 2026-12-08, the statement was read on a public web page (an arXiv page or a search result), not through the repository's literature workflow (docs/LITERATURE.md), unless a path under references/ with a line range is given. No source was filed and no TeX line locator was recorded for those checks. They are at discovery level and do not support the status proved/literature.

Overlap with earlier claims (keyword check of all threads' claim catalogs on 2026-12-08, statements only; bare numbers are claims of this thread). Already recorded: the orbit description without twist and indecomposability of iterates (62, 166, 180, 190), cyclic covers (178), ARC when a power of the functor is a twist and a shift (181), bicharacter twists (commutative-auslander-reiten:7). Added here and recorded as claim 439: the twisted Hom formula, the reduction of finite-order twists to cyclic covers, and the object-wise statements on the orbit. A second reading of the catalogs on the same evening found further related earlier claims; they are listed in the Dependencies line of the claim and in the table at the end of the overview note 2026-12-08-195437.

Conventions as in the thread, with one change: in §§1–5 modules are right modules and
F = −⊗ᴸ_B K[1] (the recorded notes use left modules and F = K⊗ᴸ_B−[1]; the statements are mirror images).
M(1)_i = M_{i+1}. For an automorphism σ of B and a right module Y, Y^σ is Y with y∗b = yσ(b).

## 0. Summary

Setting (claim 180). B finite-dimensional of finite global dimension over a field k, K a finite-dimensional
B-bimodule, Λ = B⋉K graded with B in degree 0 and K in degree 1. The grading is an action of the torus
T = G_m on Λ. Put 𝒞 = D_sg^ℤ(Λ) (the T-equivariant singularity category), ι : Dᵇ(mod B) → 𝒞 inflation in
weight 0, π : 𝒞 → D_sg(Λ) the forgetful functor.

- **W1 (recorded; restated).** ι∘F ≅ (1)∘ι. So the orbit {FⁿX} of claim 180 is the weight orbit
  {ιX ⊗ χⁿ} of T, in every example, over every field. π sums Hom over the weight orbit. The return
  condition (D1) says: ι is fully faithful on the orbit, i.e. the weight orbit lifts to the smooth category.
- **W2 (new for B⋉K; a corollary of T7).** For a graded automorphism σ of Λ the Zhang twist is
  Λ^σ = B⋉K^{(σ)}, its functor is F_σ = (−)^σ∘F, F_σⁿX = (FⁿX)^{σⁿ}, and
  Hom_{D_sg(Λ^σ)}(X,Y[n]) = ⊕_e Hom_𝒞(X^{σ^e}(e), Y[n]).
  So there is one category 𝒞 and a family of forgetful functors π_σ. The characteristic-zero trick is π_σ with
  σ of infinite order; the all-field construction is π = π_1.
- **W3 (new; "weights instead of points" as a theorem).** If σ^m = 1 and ARC fails for B⋉K^{(σ)}, then ARC
  fails for the untwisted cyclic m-fold cover ∇_m⋉Δ_m of B⋉K, again a square-zero extension of a smooth
  algebra. Over a field algebraic over a finite field every σ has finite order. So over such a field every
  twisted counterexample of this type is already an untwisted one: only weights are left.
- **W4 (new in orbit form; parallel to T2).** For a wandering X (claim 180), X indecomposable: all FⁿX are
  indecomposable, End(FⁿX) ≅ End(X), FⁱX ≇ FʲX[s] for i ≠ j and all s, and the total rank of the minimal
  perfect complex of FⁿX tends to ∞, over every field. If FᵐX ≅ X[s] then s ≥ m and Ext^s_Λ(X,X) ≠ 0 in
  weight m (this is T5(c) in claim-180 form). Growth is at most exponential; [FⁿX] = φⁿ[X] in K₀(B).
  If the orbit consists of shifted modules, n ↦ [FⁿX] ∈ K₀(B) is injective.
- **W5 (dictionary, recorded inputs).** F ↔ weight shift (1) ↔ ⊗(π^*L⊗χ) on the Hopf model ↔ insertion of
  two positions on rooted odd cycles ↔ zⁿ ↦ zⁿ⁺¹ on jets. Counit iso (D1) ↔ the inverse line returns the
  orbit. What replaces "q ∈ G_m(k) of infinite order": the integer matrix φ = [F] ∈ End(K₀(B)) = M_s(ℤ) has
  pairwise distinct powers on [X] (recorded: rank 13+20n, jet length n). Integer matrices of infinite order
  exist over every field k, because K₀(B) is a lattice; elements of infinite order in G_m(k) do not.
- **W5′ (new; proved from one recorded formula).** For the recorded dg square-zero extension Q = B′⋉J of
  the one-sided criterion, with X the scalar simple: X⊗χᵐ ≅ ι(iE_m)[1+m(t+1)] in D_sg^{G_m}(Q), m ≥ 1.
  So the all-field marks are literally the torus-weight orbit of the scalar module, and insertion is ⊗χ.
- Open: whether the last recorded steps (scalar-vertex shortening, simple deletion) keep the weight grading,
  so that the same holds for the final ordinary algebra; that the characteristic-zero algebras (192, 472,
  5376, Λ_nat) are literally Zhang twists Λ(1)^{σ_q}; whether linear growth is least possible.

Overlap check (grep, 5 minutes).
Already recorded: FX ≅ X(1) in D_sg^ℤ(Λ), the weight decomposition of Hom_sg, (D1) as a counit condition, the
quasi-Veronese ∇⋉Δ (`notes/2026-12-06-165933-recurrence-flows-and-filtrations-behind-both-kinds-of-arc-witness.md`,
Propositions 3.1–3.3, Theorem A, Remark 3.5; claims 62, 166, 180); "finite sums of FⁱX are presilting with
unboundedly many summands" (CLAIMS.md, the claim after 180 that restates claim 62 in orbit form);
the Hopf model U_n = i_*Lⁿ⊗χⁿ and jets (`2026-12-08-172713-…hopf-line…`, `2026-12-08-172713-…jets…`);
T4, T5, T7 for Λ_q (the lineage note, also `notes/2026-12-08-192740-the-classical-q-orbit-examples-…`).
New here, as far as grep shows: W5′ (the marks as the weight orbit of the scalar module over Q),
W2 (Zhang twist of B⋉K and the twisted weight formula in claim-180 terms),
W3 (finite-order twists reduce to the untwisted cyclic cover, for all B⋉K), W4 parts (indecomposability,
End, growth of the minimal complex of FⁿX, K₀-injectivity), and the reading of W5.

## 1. W1: the F-orbit is the weight orbit (recorded)

Recorded statements used (note 165933, §3; X, Y ∈ Dᵇ(mod B), inflated to Λ):

- (3.1) a triangle FX(−1)[−1] → X⊗ᴸ_BΛ → X → FX(−1) of graded Λ-complexes; the middle term is perfect.
  Hence ιX ≅ ι(FX)(−1), i.e. **ι(FX) ≅ (ιX)(1) in 𝒞**.
- (Prop. 3.2 = claim 166) Hom_{D_sg(Λ)}(X,Y[n]) = ⊕_{e∈ℤ} H^n_e(X,Y),
  H^n_e(X,Y) = colim_r Hom_B(F^{r+e}X, F^rY[n]) = Hom_𝒞(X(e), Y[n]).
- (Prop. 3.3) (D1): F : Hom_B(FⁱX, Z[n]) → Hom_B(F^{i+1}X, FZ[n]) is bijective for all i ≥ 0, n, Z.
  Equivalent: the counits F^L F^{i+1}X → FⁱX are isomorphisms. Under (D1):
  H^n_e(X,Y) = Hom_B(FᵉX, Y[n]) for e ≥ 0 and = Hom_B(X, F^{−e}Y[n]) for e < 0.
- (Theorem A(2) = claim 180) ARC fails for Λ iff some X ≠ 0 has (D1),
  (W1) Hom_B(FⁱX, X[n]) = 0 (i ≥ 0, n > 0), (W2) Hom_B(X, FʲX[n]) = 0 (j > 0, n > 0).
- (Theorem A(1) = claim 62) every Λ-module M with Ext¹(M,M) = 0 is gradable.

**Theorem W1 (proved; a restatement of the recorded statements).**
(1) ι∘F ≅ (1)∘ι : Dᵇ(mod B) → 𝒞. So ι(FⁿX) ≅ ιX ⊗ χⁿ, where χ is the weight-one character of T.
(2) Hom_{D_sg(Λ)}(πιX, πιY[n]) = ⊕_e Hom_𝒞(ιX⊗χᵉ, ιY[n]).
(3) (D1) for X holds iff Hom_B(FⁱX, Z) → Hom_𝒞(ιFⁱX, ιZ) is bijective for all i ≥ 0 and all Z (and shifts).
(4) ARC fails for Λ iff there is X ≠ 0 with (D1) whose weight orbit is orthogonal in positive degrees:
    Hom_𝒞(ιX⊗χᵉ, ιX[n]) = 0 for all e ∈ ℤ, n > 0. Every counterexample over Λ is, up to syzygies, π of such
    an orbit.

Proof. (1), (2) are (3.1) and Prop. 3.2. (3): if (D1) holds the colimit H⁰_0(FⁱX, Z) is constant, so equal to
its first term. Conversely the map Hom_B(FⁱX,Z) → colim factors through F, and the same for F^{i+1}X, FZ;
if both maps to the colimit are bijective then F is bijective. (4) is Theorem A(2) rewritten with
Prop. 3.3(4): e ≥ 0 gives (W1), e < 0 gives (W2). ∎

Reading. In claim 180 the "wandering orbit" was never an orbit of points. It is the orbit of the character
lattice ℤ of the torus that grades B⋉K. This holds for the characteristic-zero examples as well. The
difference between the two kinds of example is therefore not "points or weights" at this level. It is how
the orthogonality (W1), (W2) inside one weight orbit is obtained. W2 and W3 make this precise.

## 2. W2: the Zhang twist of B⋉K and the twisted forgetful functors

Let σ be a graded automorphism of Λ = B⋉K: an automorphism σ of B and a k-linear bijection σ_K of K with
σ_K(bkb') = σ(b)σ_K(k)σ(b'). Let K^{(σ)} be K with left action unchanged and right action k∗b = kσ(b).

**Theorem W2 (proved).**
(1) The Zhang twist Λ^σ (product a∗b = a·σ^{|a|}(b), as in T7) is B⋉K^{(σ)}.
(2) F(Y^σ) ≅ (FY)^σ naturally, and F_σ := −⊗ᴸ_B K^{(σ)}[1] = (−)^σ∘F. Hence F_σⁿX ≅ (FⁿX)^{σⁿ}.
(3) (D1) for (K^{(σ)}, X) is the same condition as (D1) for (K, X).
(4) For X, Y ∈ Dᵇ(mod B):

    Hom_{D_sg(Λ^σ)}(X, Y[n]) = ⊕_{e∈ℤ} H^n_e(X^{σ^e}, Y; K) = ⊕_e Hom_𝒞(ιX^{σ^e} ⊗ χᵉ, ιY[n]).

(5) ARC fails for Λ^σ iff some X ≠ 0 has (D1) and

    Hom_B((FⁱX)^{σⁱ}, X[n]) = 0 (i ≥ 0, n > 0),   Hom_B(X, (FʲX)^{σʲ}[n]) = 0 (j > 0, n > 0).

Proof. (1) For b ∈ B, k ∈ K: b∗k = bk, k∗b = kσ(b), b∗b' = bb', k∗k' = 0. (2) The map
Y^σ⊗_B K → (Y⊗_B K)^σ, y⊗k ↦ y⊗σ_K(k), is well defined (yσ(b)⊗k ↦ y⊗σ(b)σ_K(k) = y⊗σ_K(bk)), right
B-linear (y⊗kb ↦ y⊗σ_K(k)σ(b)) and bijective; apply it to a projective resolution. Y⊗_B K^{(σ)} = (Y⊗_B K)^σ
by definition. (3) (−)^σ is an autoequivalence commuting with F, and (D1) quantifies over all Z.
(4) By Prop. 3.2 for K^{(σ)} and (2): Hom_B(F_σ^{r+e}X, F_σ^rY[n]) = Hom_B((F^{r+e}X)^{σ^{r+e}}, (F^rY)^{σ^r}[n])
= Hom_B(F^{r+e}(X^{σ^e}), F^rY[n]), compatibly with the transition maps. (5) Claim 180 for K^{(σ)} and (2). ∎

So there is one equivariant category 𝒞 and a family of functors π_σ : 𝒞 → D_sg(Λ^σ), all with the same
objects, with Hom(π_σX, π_σY) = ⊕_e Hom_𝒞(X^{σ^e}⊗χᵉ, Y). This is T7(2) on singularity categories, for all
square-zero extensions. For π = π_1 one needs the weight orbit itself to be orthogonal. For π_σ one needs
only that the *moved* orbit X^{σ^e}⊗χᵉ is orthogonal to X. Example of the mechanism: if X is point-like in
the sense that Hom_𝒞(X^τ⊗χᵉ, X[n]) = 0 for all e, n whenever X^τ ≇ X, then π_σ-orthogonality in weights e ≠ 0
holds as soon as X^{σ^e} ≇ X for all e ≠ 0. This needs σ of infinite order, and it fails for σ = 1.

The classical case in this form (proved, from T4, T7 and Theorem A(4) of note 165933). Λ_q = Λ_1^{σ_q}.
Take ℓ = 2 in Theorem A(4): graded Λ_q-modules are graded modules over ∇⋉Δ, with ∇ = (k, Λ_{q,1}; 0, k) the
Kronecker algebra and Δ = (Λ_{q,2}, 0; Λ_{q,1}, Λ_{q,2}); M ↦ M^{[2]} turns the shift (2) into (1). T4 gives
Ω_gr²M_a ≅ M_{q^{−2}a}(−2). So X_a = M_a^{[2]} has, in 𝒞 = D_sg^ℤ(∇⋉Δ),

    X_a ⊗ χ ≅ X_{q^{−2}a}[2].

At q = 1 the weight orbit returns to itself with shift 2, and the return is a self-extension (W4(3) below).
For q of infinite order the twist moves the orbit along the point orbit q^{−2n}a and the return class
disappears. One tangent class survives (Ext¹(M_a,M_a) ≠ 0, T1), so this is a near miss, as recorded.

Conditional reading for the repository's characteristic-zero algebras (192, 472): they are
built from H_q and its covers, so I expect each is Λ(1)^{σ_q} for a graded automorphism σ_q of a q = 1
algebra, and then (5) is their wandering condition. I did not verify the Zhang-twist form for these algebras
(status: conjectural reading). Note 2026-12-05-225127 §0 records the mechanism "drift" as the syzygy moving a
point module along λ, 2λ, 4λ, …; this is F_σⁿX = (FⁿX)^{σⁿ} with σ = σ_2.

## 3. W3: finite-order twists give nothing new

For m ≥ 1 let ∇_m be the algebra of upper triangular m×m matrices with diagonal entries B and
superdiagonal entries K (products of two superdiagonal entries are zero), and Δ_m the ∇_m-bimodule K placed in
the corner (m−1, 0). This is the quasi-Veronese of Theorem A(4), note 165933, for Λ′ = Λ, ℓ = m. Then
gl.dim ∇_m < ∞, mod^ℤ(∇_m⋉Δ_m) ≃ mod^ℤ Λ, and ∇_m⋉Δ_m is the cyclic ℤ/m-cover of Λ (T5(c)).

**Theorem W3 (proved, using Theorem A(1),(4) of note 165933 and Zhang's isomorphism).**
Let σ be a graded automorphism of Λ = B⋉K with σ^m = 1 (on B and on K). If ARC fails for
Λ^σ = B⋉K^{(σ)}, then ARC fails for ∇_m⋉Δ_m, which is a square-zero extension of an algebra of finite
global dimension and does not involve σ.

Proof. Let M be a witness over Λ^σ. Ext¹(M,M) = 0, so M is gradable (Theorem A(1)). Take a grading. Then
Extⁿ_{gr-Λ^σ}(M, M(d) ⊕ Λ^σ(d)) = 0 for all n > 0 and d. Let Φ : gr-Λ → gr-Λ^σ be Zhang's isomorphism of
categories (T7(1)): exact, preserves projectives, Φ(N(d)) = (Φ(N)(d))^{σ^{−d}}. Put N = Φ^{−1}M. N is not
projective. For m | d, Φ(N(d)) = M(d), so Extⁿ_{gr-Λ}(N, N(d)) = 0 for n > 0. For every d,
Φ(Λ(d)) = (Λ^σ(d))^{σ^{−d}} ≅ Λ^σ(d) (σ is also a graded automorphism of Λ^σ, and a free module twisted by an
automorphism is free), so Extⁿ_{gr-Λ}(N, Λ(d)) = 0 for n > 0. By the proof of Theorem A(4):
Ext*(N^{[m]}, ∇_m⋉Δ_m) = ⊕_d Ext*_{gr}(N, Λ(d)) and Ext*(N^{[m]}, N^{[m]}) = ⊕_{m|d} Ext*_{gr}(N, N(d)).
Both vanish in positive degrees, and N^{[m]} is not projective. ∎

**Corollary W3′ (proved).** Let k be algebraic over a finite field. Then every graded automorphism of a
finite-dimensional k-algebra has finite order (its matrix has entries in a finite field). So for every
(B, K, σ): an ARC counterexample over the twist B⋉K^{(σ)} gives an ARC counterexample over an untwisted
cyclic cover ∇_m⋉Δ_m of B⋉K. In the language of W2: over such k every π_σ-witness is a π-witness of a cover.
The q-twist cannot be the source of orthogonality; the weight orbit itself must be orthogonal.

**Corollary W3″ (proved; contrapositive).** If for (B,K) no cover ∇_m⋉Δ_m has an ARC counterexample, then
B⋉K^{(σ)} satisfies ARC for every σ of finite order. Example: for a family Λ(q) = Λ(1)^{σ_q}, ARC at all
roots of unity q follows from ARC for the cyclic covers of the single algebra Λ(1).

Remark (same proof, more general; proved for gradable witnesses). Let Λ′ be graded with Λ′₀ of finite global
dimension and degrees in [0,d], σ a graded automorphism with σ^m = 1, and M a *graded* ARC witness over
Λ′^σ. Then for every multiple ℓ ≥ max(d,1) of m, ARC fails for the cyclic ℓ-cover ∇_ℓ⋉Δ_ℓ of the untwisted
Λ′ (Theorem A(4) with this ℓ; weights divisible by ℓ are divisible by m). For Λ_q with q a root of unity
this says: a graded witness over Λ_q would give a witness over a cyclic cover of Λ_1. Gradability is
automatic only for square-zero extensions of smooth algebras (claim 62), which is why W3 is stated there.

This is the precise sense of "over a finite field one must use weights instead of points". It also sharpens
the last-but-one bullet of T7 (lineage note 192740, §6b) from "a summand of Ext" to an implication between ARC
statements, and puts it in the claim-180 format.

## 4. W4: what the weight orbit must look like (obstruction and growth)

For Y ∈ Dᵇ(mod B) = perf(B) let r(Y) be the number of indecomposable summands of all terms of the minimal
perfect complex of Y.

**Theorem W4 (proved; (4) uses a standard finiteness result quoted from memory).**
Let (B,K) be as in claim 180 over any field k and X ≠ 0 with (D1), (W1), (W2).
(1) Every direct summand of X satisfies (D1), (W1), (W2). So X may be taken indecomposable.
(2) Fⁿ : End_B(X) → End_B(FⁿX) is a ring isomorphism. If X is indecomposable, every FⁿX is indecomposable.
(3) If FᵐX ≅ X[s] with m ≥ 1 in Dᵇ(mod B), then s ≥ m and the isomorphism is a nonzero class of weight m in
    Ext^s_Λ(X,X) = ⊕_{e≥0} Hom_B(FᵉX, X[s]) (this part needs no hypothesis on X). So under (W1) this never
    happens, and under (D1), (W1), (W2):
    FⁱX ≇ FʲX[s] for all i ≠ j and all s. (T5(c) in claim-180 form: a weight orbit that returns produces a
    self-extension in the degree of return.)
(4) If X is indecomposable, r(FⁿX) → ∞ and dim_k H*(FⁿX) → ∞ as n → ∞. Over a finite field 𝔽_q:
    max_{i≤n} r(FⁱX) ≥ c·(log n)^{1/2} with c > 0 depending on B and q.
(5) r(FⁿX) ≤ cⁿ r(X) with c = max_P r(P⊗_B K) over indecomposable projectives P. In K₀(B) ≅ ℤ^s,
    [FⁿX] = φⁿ[X] with φ = [F]; every additive invariant of FⁿX is a linear recurrent sequence of order ≤ s
    (claim 180).
(6) If every FⁿX is a shift of a module, then n ↦ [FⁿX] ∈ K₀(B) is injective, so φ has infinite order on [X].

Proof. (1) The maps in (D1), (W1), (W2) for a summand are direct summands of those for X.
(2) (D1) with Z = FⁱX gives bijections End(FⁱX) → End(F^{i+1}X); F is a functor.
(3) F = −⊗ᴸ_B K[1] lowers the top cohomological degree by at least 1, so the top degree of FᵐX is at most
b − m, where b is the top degree of X; X[s] has top degree b − s; hence s ≥ m ≥ 1. The identification of
Ext_Λ is Prop. 3.1 of note 165933 (Hom_Λ(X,Y[n]) = ⊕_{i≥0} Hom_B(FⁱX,Y[n]), no hypothesis). The isomorphism is a nonzero element of Hom_B(FᵐX, X[s]) with s > 0,
against (W1). For i < j: by (D1), Fⁱ gives bijections Hom(X, F^{j−i}X[s]) → Hom(FⁱX, FʲX[s]) and
Hom(F^{j−i}X[s], X) → Hom(FʲX[s], FⁱX), and on End(X), End(F^{j−i}X). So an isomorphism FⁱX ≅ FʲX[s]
comes from an isomorphism X ≅ F^{j−i}X[s], which was excluded.
(4) Suppose r(FⁿX) ≤ N for infinitely many n. A minimal complex of an indecomposable object has no zero
term between two nonzero terms (otherwise it splits). So up to shift only finitely many sequences of terms
("shapes") occur, and infinitely many FⁿX have the same shape up to shift. By (3) and Remark 3.5 they are
pairwise non-isomorphic up to shift and rigid: Hom(FⁿX, FⁿX[1]) = 0. Over a finite field there are finitely
many complexes of a given shape: contradiction. Over any field: complexes of a given shape are the points of
an affine variety V with an action of the connected group G = ∏Aut(Pʲ); for minimal complexes isomorphism in
Kᵇ(proj B) is isomorphism of complexes, i.e. the same G-orbit; T_dV ⊆ Z¹(End•(P)) and T_d(G·d) = B¹(End•(P)),
so H¹ = 0 makes the orbit open; V has finitely many irreducible components and distinct open orbits are
disjoint, so there are finitely many rigid classes over the algebraic closure, hence over k by
Noether–Deuring. (Voigt's lemma for complexes; Huisgen-Zimmermann–Saorín, Jensen–Su–Zimmermann; from
memory, not source-checked.) Contradiction. dim H* ≥ r/C for a constant C = C(B) by truncation and finite
global dimension. The bound over 𝔽_q: there are at most q^{CN²} complexes with r ≤ N up to shift.
(5) F(P) = P⊗_B K[1]; resolve. K₀: F is exact.
(6) For a module, [Y] determines dim Y, and dim H*(FⁿX) → ∞ by (4); if φⁿ[X] = φᵐ[X] with n > m the
sequence of classes is periodic from m on, so the dimensions are bounded. ∎

Remarks.
- (4) is the orbit form of T2 (lineage note 192740, §3). It holds over every field. So the genuine characteristic-zero
  witnesses also grow: note 2026-12-05-225127 §0 records (n+1)²+1 summands in the n-th term of the resolution
  of the 192-dimensional witness (quadratic). The recorded all-field marks grow linearly: X_n of rank 13+20n
  over an algebra D of rank 93 (`2026-12-08-132946-a-sparse-three-layer-presentation-of-the-rooted-cycle-sphere.md`);
  jet length n (`…jets-of-the-powers-of-the-hopf-line.md`).
- Bounded size is the mark of the classical near misses only (pure point orbits F_σⁿX = X^{σⁿ}[n]); by (4)
  such an orbit is never a counterexample, over any field. This is "no module with bounded Betti numbers".
- Forced or not: growth to infinity is forced (4); at most exponential (5); the growth type is that of a
  linear recurrence when read in K₀ (5). Linear growth is not shown to be least possible. Over infinite
  fields (4) gives no rate. Open.
- T5(d) versus claim 180. An interval of weights is a smooth algebra with no witness. Theorem A(4) of note
  165933 is the positive side of the same fact: B = ∇ is exactly an interval of the ℤ-cover, K = Δ is the
  part of the multiplication that leaves the interval, and the weight n is not a position in the ℤ-cover any
  more; it is carried by the object FⁿX inside the single interval. This is why the object must grow.

## 5. W5: the two orbits and the dictionary

The characteristic-zero orbit (recorded: claim 180, Corollary 3.4 and Remark 3.5 of note 165933; note
225127 §0). Objects FⁿX ∈ Dᵇ(B), B smooth over a field with q of infinite order. In the form of W2 (proved
for Λ_q; conditional for the larger algebras): FⁿX = (F_1ⁿX)^{σ_qⁿ}, i.e. the weight orbit of the q = 1
algebra moved by the k-point qⁿ of the torus of graded automorphisms. Orthogonality uses that
σ_qⁿ ≠ σ_q^{n'} for n ≠ n'.

The all-field orbit (recorded, status proved/agent in the notes; I did not re-derive):
- marks E_n (n ≥ 0) in a finite smooth proper directed window, one tensor endofunctor Ψ with ΨE_n ≅ E_{n+1},
  "its actual ambient left adjoint returning each E_{n+1}", all backward Hom zero, each E_n presilting, and
  RHom(E_n,E_m) = 0 for n ≠ m
  (`2026-12-08-071020-an-orthogonal-presilting-orbit-from-the-full-and-punctured-products.md`, last section);
- the state space of the n-th raw mark is the jet O/O(−n[0]) = ℤ[z]/(zⁿ), and the successor is zⁿ ↦ zⁿ⁺¹,
  tensoring the inclusion by O(−[0]) (`…jets-of-the-powers-of-the-hopf-line.md`);
- the enhanced full subcategory on the marks with successor is equivalent to {U_n = i_*Lⁿ⊗χⁿ} on
  Tot(L⊕L)×BG_m with ⊗(π^*L⊗χ), L = O(−1) on P¹; the inverse line gives the return for n > 0; on the signed
  side it is {χⁿ} over Λ(u)×BG_m with ⊗χ (`…the-hopf-line-and-the-resolved-conifold-…`);
- the same note proves that the thick closure of the orbit is not admissible in Dᵇ of a finite-dimensional
  algebra (K₀ is ⊕_n ℤ), so the finite realization embeds the marked category only in a weaker sense.

**Proposition W5′ (proved; W1(1) for dg square-zero extensions, and its use for the marks).**
(1) Let B′ be a finite-dimensional algebra or a dg algebra, J a dg B′-bimodule, Q = B′⋉J the square-zero
extension, graded with B′ in weight 0 and J in weight 1. For X ∈ per B′, inflated to Q in weight 0, there is a
triangle of weight-graded dg Q-modules

    (X⊗ᴸ_{B′}J)(−1) → X⊗ᴸ_{B′}Q → X → ,

and the middle term is perfect over Q. So in D^ℤ(Q)/per^ℤ(Q): ιX ⊗ χ ≅ ι(L X)[1], where L = −⊗ᴸ_{B′}J.
(2) (Using note `2026-12-05-052946-a-one-sided-presilting-orbit-suffices-for-ordinary-arc.md`.) In the
recorded passage from the orbit E_m to an ordinary algebra, B′ is the scalar-vertex extension of the window,
X is the simple at the new vertex, L = iFπ[t] is given by a connective bimodule J, Q = B′⋉J, and the note
records LᵐX = iE_m[1+mt] for m ≥ 1. Hence, in the G_m-equivariant singularity category of Q,

    X ⊗ χᵐ ≅ ι(iE_m)[1 + m(t+1)]      for all m ≥ 1.

So the marks are, up to these explicit shifts, exactly the weight orbit of the scalar module X, and the
successor Ψ: E_m ↦ E_{m+1} is tensoring with the weight-one character. This is a statement about the
repository's own Q, over every field where the orbit exists. (Note 052946 first replaces F by a power F^N to
get RHom(E_j,E) = 0 for all j > 0; then read E_{mN}. For the recorded marks all distinct indices are
orthogonal, so N = 1.)

Proof. (1) 0 → J(−1) → Q → B′ → 0 is an exact sequence of weight-graded dg B′-Q-bimodules; Q acts on J through
B′ because J·J = 0. Apply X⊗ᴸ_{B′}−. X⊗ᴸ_{B′}Q is perfect because X is. (2) Iterate (1) and insert the
recorded formula for LᵐX. (The note uses the mirror convention for sides; (1) holds on either side.) ∎

What is not covered: the recorded steps after Q (shortening by scalar vertices, then simple deletion) change
the algebra. They are recorded to preserve self-Hom and non-perfection of X. I did not check that each step
carries the weight grading; if it does, the same identification holds for the final ordinary algebra.

**Proposition W5 (dictionary; proved given the recorded statements, with one stated gap).**
Assume the finite step is put in claim-180 form: the window is Dᵇ(B), B of finite global dimension, and
Ψ = F = −⊗ᴸ_B K[1] for a bimodule K. (Gap: the recorded Ψ is a perfect bimodule complex, and the recorded
passage to an ordinary algebra is the one-sided criterion, not claim 180. Rows 1–2 of the table are proved
without this assumption for the dg extension Q by W5′.) Then:

| claim 180 (any field) | equivariant category 𝒞 = D_sg^{G_m}(B⋉K) | all-field marks |
|---|---|---|
| FⁿX | ιX⊗χⁿ (W1) | E_n; U_n = i_*Lⁿ⊗χⁿ; jet k[z]/(zⁿ); rooted cycle of length 2n+1 |
| F | weight shift (1) = ⊗χ | insertion of two positions; ⊗(π^*L⊗χ); zⁿ ↦ zⁿ⁺¹ |
| counit F^LF^{i+1}X → FⁱX iso (D1) | ι fully faithful on the orbit (W1(3)); (−1) undoes (1) | left adjoint of insertion returns E_{n+1}; ⊗ inverse line |
| (W1), (W2) | weights e ≠ 0 of Hom_𝒞(X(e),X[n]) vanish, n > 0 | RHom(E_n,E_m) = 0, n ≠ m |
| End_B(X) ≅ End_B(FⁿX) (W4(2)) | Hom_𝒞 in weight 0 | End(U_n) = H*(S³) for all n; Λ(u) on the signed side |
| [FⁿX] = φⁿ[X], r(FⁿX) → ∞ (W4) | — (invisible in 𝒞; visible only in the lift to Dᵇ(B)) | rank 13+20n; jet length n; Cartier multiplicity of n[0] |
| ARC witness = π(ιX) | forget the weight | the ordinary module of the finite step |

In the totally orthogonal case (RHom_B(FⁿX,X) = 0 = RHom_B(X,FⁿX) for n > 0, as recorded for the marks),
W1(2) gives REnd_{D_sg(Λ)}(X) = REnd_B(X) on cohomology: the witness keeps exactly the self-maps of one mark.
This matches the recorded statement (Y has endomorphisms Λ(u) in D_sg).

What replaces "q of infinite order".
- In the classical near misses q is used twice: to make the orbit free (FⁿX ≇ X[s]) and to make it
  orthogonal. Freeness by points alone forces bounded size, hence fails by W4(4).
- In every genuine witness freeness comes from growth (W4(4)), over every field.
- Orthogonality: in characteristic zero by the twist σ_qⁿ (W2(5)); impossible over finite fields (W3).
  In the all-field construction by the weight itself: different jets orders / different powers of L are
  orthogonal for a reason that does not see the field (recorded: maps preserve the algebraic weight; over
  𝔽₂ all powers of z have the same value at the only point of G_m, but the jets k[z]/(zⁿ) have different
  lengths).
- So the infinite-order element of G_m(k) is replaced by an integer matrix φ = [F] ∈ End(K₀(B)) = M_s(ℤ)
  whose powers on [X] are pairwise distinct, with [FⁿX] − [F^{n−1}X] of constant nonzero dimension (20 per
  step in the recorded model; claim 180 records that φ is invertible on the relevant rational subquotient). Proved: W4(6) under the hypothesis that the orbit consists of shifted modules. For the recorded
  marks this hypothesis and the identification X_n = FⁿX_0 are read off the notes, not re-proved.

## 6. What a reader should remember

One torus, one formula: for graded modules over B⋉K^{(σ)} the syzygy is "apply F, move by the automorphism σ,
and lower the weight by one", Ω_gr(ιX) = ι((FX)^σ) ⊗ χ^{−1}[−1] (T4, T7, W1, W2); an ARC counterexample is an
object X whose moved weight orbit (FⁿX)^{σⁿ} is orthogonal to X in positive degrees and returns under the
adjoint (D1).
- Classical near misses (Schulz, Liu–Schulz, Jorgensen–Şega, Ringel–Zhang): the orbit is orthogonal only
  because σ_q moves a point of bounded size; one tangent class survives, and bounded size can never give a
  counterexample (T2, W4).
- Characteristic zero (192, 472): the same twist σ_q supplies orthogonality, and gluing/pinning
  makes the orbit objects grow and kills the tangent class; this needs q of infinite order and by W3 it
  cannot work over a field algebraic over a finite field.
- All fields: no twist; the weight orbit of G_m itself is orthogonal, the weight n is stored in the size of
  the object (jet of order n, cycle of length 2n+1, rank 13+20n), and the infinite-order element is the
  integer matrix φ on K₀(B) instead of q ∈ G_m(k).

## 7. Status table

| statement | status | relies on |
|---|---|---|
| W1 | proved (restatement) | note 165933 Props 3.1–3.3, Theorem A; claims 62, 166, 180 |
| W2 | proved | Prop 3.2 of note 165933; Zhang twist as in T7 |
| W3, W3′, W3″ | proved | Theorem A(1),(4) of note 165933 (gradability = claim 62; quasi-Veronese); T7(1) |
| W4(1)–(3),(5),(6) | proved | Props 3.1, 3.3, Remark 3.5 of note 165933 |
| W4(4) | proved over finite fields; over other fields uses "finitely many rigid complexes of a given shape" (literature, from memory) | — |
| W5′(1) | proved | — |
| W5′(2) | proved given the recorded formula LᵐX = iE_m[1+mt] | note 052946 (one-sided criterion), note 071020 (orbit E_m) |
| W5 table | proved given the recorded notes, with the stated gap (Ψ a bimodule complex; final ordinary algebra not checked) | notes 071020 (presilting orbit), 172713 (jets, Hopf line), 132946 (rank 13+20n) |
| characteristic-zero algebras are Zhang twists of q = 1 algebras | conjectural reading (proved for Λ_q) | T7 |
| linear growth least possible; cycle length 2n+1 forced | open | — |
