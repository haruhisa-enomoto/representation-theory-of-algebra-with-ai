# An exceptional object of infinite grade by gluing reduces to an unbalanced bimodule

Date: 2026-12-08T19:39:00+09:00
Agent: Claude Fable 5.2 subagent (exceptional infinite-grade objects) in the lead's 19:00–20:30 JST sprint of 2026-12-08; promoted by the lead without independent audit.
Status: proved/agent for the statements marked proved; literature statements carry their own labels (verified today or from memory). Not independently audited, not owner-checked.

Literature check route: where this note says that a source was verified, checked or confirmed on 2026-12-08, the statement was read on a public web page (an arXiv page or a search result), not through the repository's literature workflow (docs/LITERATURE.md), unless a path under references/ with a line range is given. No source was filed and no TeX line locator was recorded for those checks. They are at discovery level and do not support the status proved/literature.

Overlap with earlier claims (keyword check of all threads' claim catalogs on 2026-12-08, statements only; bare numbers are claims of this thread). Already recorded: no exceptional object in the perfect category of a weighted free algebra (follows from 400), the finite-field pigeonhole (271). Added here and recorded as claim 441: the gluing formula as a recorded lemma, the reduction for the scalar, and the balanced-bimodule obstruction. A second reading of the catalogs on the same evening found further related earlier claims; they are listed in the Dependencies line of the claim and in the table at the end of the overview note 2026-12-08-195437.

Status of the main question: **open**. No (R,X) over an arbitrary field was constructed. What is below:
a proved gluing formula (the triangular formula for RHom into the regular module, plus the version for arbitrary objects), a proved exact
reduction for X = k, and two proved obstructions (one Hilbert-series invariant, one "balanced bimodule"
obstruction) that explain the earlier failed attempts (M = B, I, I/kh, DA⊗_A B, A, DA).

Labels: [P] proved here, [L] standard literature (from memory, not source-checked), [G] given: recorded in the thread
and used as hypothesis, [O] open, [S] speculation.

## 0. Overlap

- Already recorded (in the thread): the pigeonhole fact that over a finite field an infinite-grade object
  with bounded syzygy dimensions cannot be exceptional (the atlas note 192254, Cor. C″ and note 004219);
  "no exceptional object in thick(S)" for one letter t (the circle note 192254, the doubling note 192254);
  B = End(module ⊕ regular) and A = universal central extension (recorded).
- New here: Theorem 1 with proof for arbitrary objects; Theorems 2, 2″ (reduction of the X = k problem to the
  recollement of A at k and to the C-module m = eBf); normal forms (N3), (N4); Proposition 3 (Hilbert-series
  obstruction, also for the many-letter free algebra); Proposition 4, the table, Lemma 4.1 (balanced bimodules,
  why all natural bimodules fail); Corollary 5 (what would suffice).

Main message. For X = k the gluing works iff the A–B′-bimodule M has: W = k⊗ᴸ_A M orthogonal to B′ ⊕ fM, and
RHom_{B′}(W, eM) = k spanned by "multiplication by h". Every bimodule made functorially from A has h acting
equally on both sides ("balanced"), so over B′ = B it has h = 0 and fails; L⊗_k Q never works. A solution needs
a genuinely unbalanced A–B′-bimodule. Given an automorphism σ of A with σ(h) = qh, q ≠ 1 (a weight), the
unbalanced bimodule M_σ of Proposition 6 exists, but it only moves the class: RHom(ik, R_σ) = k[−2]. For B′ = B
the remaining problem is reduced to two explicit cases (A: "A on the left, Y on the right"; B: "B on the left,
stably S on the right"), Section 3b. No solution is known; no obstruction to its existence is proved.

## 1. Hom formula for a triangular gluing [P]

Setting. A, B′ finite-dimensional k-algebras, M a bounded complex of A–B′-bimodules, R = [[A, M],[0, B′]]
(for a complex M read R as the upper triangular dg algebra; for a bimodule it is the usual algebra).
A right R-module is a triple 𝕏 = (X, X′, φ), X a right A-module, X′ a right B′-module,
φ : X ⊗_A M → X′ a B′-map; (x,x′)·[[a,m],[0,b]] = (xa, φ(x⊗m) + x′b).
e₁R = (A, M, id), e₂R = (0, B′, 0). Put W(X) = X ⊗ᴸ_A M.

Two functors with their adjoints (both exact on modules, so they are their own derived functors on the right):
- L : D(A) → D(R), L X = X ⊗ᴸ_A e₁R = (X, X⊗ᴸ_A M, id); RHom_R(L X, 𝕐) = RHom_A(X, Y).
- J : D(B′) → D(R), J N = N ⊗_{B′} e₂R = (0, N, 0); RHom_R(J N, 𝕐) = RHom_{B′}(N, Y′).

**Theorem 1.** For 𝕏 = (X, X′, φ) and 𝕐 = (Y, Y′, ψ) in D(R) (φ : X⊗ᴸ_A M → X′ in D(B′)),

  RHom_R(𝕏, 𝕐) ≅ fib( RHom_A(X,Y) ⊕ RHom_{B′}(X′,Y′) → RHom_{B′}(X⊗ᴸ_A M, Y′) ),  (f, g) ↦ ψ∘(f⊗ᴸM) − g∘φ.

Here fib(u) = cone(u)[−1].

*Proof.* An object of D(R) is a dg R-module, i.e. a triple with φ a chain map. Replace 𝕏 by a K-projective
dg R-module; then X = 𝕏e₁ is K-projective over A (because e₁Re₁ = A, e₂Re₁ = 0), so X⊗_A M = X⊗ᴸ_A M and
L X is K-projective. There is a short exact sequence of dg R-modules, split as graded modules,

  0 → J(X⊗_A M) → L X ⊕ J X′ → 𝕏 → 0,  w ↦ (w, −φ(w)),  ((x,w),x′) ↦ (x, φ(w)+x′).

(Check: the middle term is (X, (X⊗M) ⊕ X′, incl); the quotient by the antidiagonal copy of X⊗M is (X, X′, φ).)
Apply RHom_R(−, 𝕐) and the two adjunctions:

  RHom_R(𝕏,𝕐) → RHom_A(X,Y) ⊕ RHom_{B′}(X′,Y′) → RHom_{B′}(X⊗ᴸ_A M, Y′) → .

The second map is restriction along w ↦ (w, −φ(w)). Under the adjunction, f ∈ RHom_A(X,Y) is the R-map
L X → 𝕐, (x,w) ↦ (f(x), ψ(f⊗M)(w)); its restriction is ψ∘(f⊗M). The restriction of g is −g∘φ. ∎

**Corollary 1.1 (the triangular formula for RHom into the regular module; signs and shift confirmed).** For i X = (X, 0, 0):

  REnd_R(iX) = REnd_A(X) (so i is fully faithful),
  RHom_R(iX, e₁R) = fib( c : RHom_A(X,A) → RHom_{B′}(X⊗ᴸ_A M, M) ),  c(f) = f ⊗ᴸ_A M,
  RHom_R(iX, e₂R) = fib( 0 → RHom_{B′}(X⊗ᴸ_A M, B′) ) = RHom_{B′}(X⊗ᴸ_A M, B′)[−1].

Hence iX is exceptional of infinite grade over R ⟺ REnd_A(X) = k, RHom_{B′}(W(X), B′) = 0, and c is a
quasi-isomorphism. (Formula (2) is correct as stated.)

**Corollary 1.2 (general objects).** For 𝕏 = (X, X′, φ), with C_φ = cone(φ):

  RHom_R(𝕏, e₂R) = RHom_{B′}(C_φ, B′),
  RHom_R(𝕏, e₁R) = fib( RHom_A(X,A) ⊕ RHom_{B′}(X′,M) → RHom_{B′}(W(X), M) ),
  REnd_R(𝕏) = fib( REnd_A(X) ⊕ REnd_{B′}(X′) → RHom_{B′}(W(X), X′) ).

Remark [P]. L X and J N have infinite grade over R as soon as X, resp. N, has infinite grade and (for J N)
RHom_{B′}(N, M) = 0. So over [[B, M],[0, B′]] the object L S has REnd = k[t] and infinite grade: induction
transports (B,S) but never kills t.

## 2. The recollement of A at k [P, from the given data]

Given [G]: A augmented, I = ker(A → k), I² = I, REnd_A(k) = k, RHom_A(k,A) = k·h in degree 0,
h central, hI = Ih = 0, B = A/(h).

Since I² = I, I = AfA for an idempotent f (f = 1 − e) [L]. Put C = fAf. Tor^A_n(k,k) = D Ext^n_A(k,k) = 0 for
n > 0, so I is a stratifying ideal: Af ⊗ᴸ_C fA ≅ I, and there is a recollement D(k) → D(A) → D(C) [L, Cline–
Parshall–Scott] with i_* = restriction, i^! = RHom_A(k, −), j^* = (−)f, j_* = RHom_C(Af, −). For N ∈ D(A):

  Γ N → N → Λ N →,  Γ N = RHom_A(k,N) ⊗_k k,  Λ N = RHom_C(Af, Nf),  k^⊥ := {N : RHom_A(k,N) = 0} = im j_*.

**Lemma 2.1.** Γ A = k·h, the map Γ A → A is the inclusion of the socle line, and Λ A ≅ B_A. So
RHom_C(Af, Af) ≅ B in degree 0 (End_C(Af) = B, Ext^{>0}_C(Af,Af) = 0; note Af = Bf), and RHom_A(k, B_A) = 0.

*Proof.* Γ A → A is evaluation RHom_A(k,A) → A at 1, i.e. k·h ⊂ A; its cone is A/kh = B. ∎

This recovers "B = End(module ⊕ regular)" recorded in the thread with C = fBf and module = eBf; it is a cross-check, not new.

Also [P]: RHom_A(N, A) ≅ RHom_B(N, I_B) for N ∈ D(B), because Hom_A(B_A, A) = {a : ah = 0} = I and
Ext^{>0}_A(B_A, A) = 0 (apply RHom_A(−,A) to k → A → B; A → k·h is onto). With I = eI ⊕ fI, eI = Y, fI = fB,
this gives RHom_A(S,A) = RHom_B(S,Y) = k, consistent with the recorded value.

Also [P]: D(X ⊗ᴸ_A DA) = RHom_A(X, A), so ν_A(k) = D RHom_A(k,A) = D(k·h) ≅ k
(left A acts on k·h through the augmentation), and ν_B(S) = D RHom_B(S,B) = 0.

## 3. Exact reduction for X = k [P]

Let M be a bounded complex of finite-dimensional A–B′-bimodules, W = k ⊗ᴸ_A M,
E = RHom_{B′}(M,M) (a dg algebra with η : A → E, the left action), M^∨ = RHom_{B′}(M,B′);
E and M^∨ are right A-modules through the left A-action on the source M.

**Theorem 2.** RHom_{B′}(W, Q) ≅ RHom_A(k, RHom_{B′}(M,Q)) for every Q ∈ D(B′), and under this isomorphism
c = RHom_A(k, η). Consequently (R, ik) is exceptional of infinite grade if and only if

  (i′) M^∨ ∈ k^⊥,  and  (ii′) cone(η : A → E) ∈ k^⊥.

(ii′) is equivalent to each of: Γ(η) : k·h → Γ E is a quasi-isomorphism; the square A → E, B = ΛA → ΛE
= RHom_C(Af, Ef) is homotopy cartesian; RHom_A(k, E) = k, spanned by the class of η(h).

*Proof.* Tensor–Hom adjunction gives the first isomorphism. c(f) = f⊗ᴸM corresponds to x ↦ (m ↦ f(x)m) = η∘f.
By Corollary 1.1 the conditions are RHom_A(k, M^∨) = 0 and RHom_A(k, η) a quasi-isomorphism, i.e. (i′), (ii′).
The reformulations of (ii′) follow from the triangle Γ → id → Λ and Lemma 2.1. ∎

In words: E = REnd_{B′}(M) must be "the same central extension by k·h of its k-local part as A is of B",
while the regular dual of M must have no k-colocal part at all.

**Necessary conditions [P].**
- (N1) M ∉ perf(B′). More precisely, by (i′) RHom_{B′}(W, −) kills perf(B′), so it factors through D_sg(B′), and
  (ii′) says Hom_{D_sg(B′)}(W, M[n]) = k for n = 0 and 0 otherwise. So one needs a triple (B′, W, M) with W of
  infinite grade and Ext*_{B′}(W, M) = k. The triples (B, S, Y) and (B, S, I) recorded in the thread satisfy this.
  What is missing is only the left A-structure on M with k⊗ᴸ_A M ≅ W.
- (N2) π∘c(h) = 0 and c(h)∘π = λ_h, where π : M → W is the canonical map and λ_h is left multiplication by h
  (because c(h) = (h : k → A)⊗ᴸM, π = (ε : A → k)⊗ᴸM, εh = 0, hε = h·). So the generator of RHom_{B′}(W,M)
  is not a section of π.
- (N3) Normal form. Tensoring I → A → k with M and using I ≅ Af⊗ᴸ_C fA gives a triangle of bimodules
   M₁ → M → k⊗_k W →ξ M₁[1],  M₁ = Af ⊗ᴸ_C fM.
  Apply RHom_{B′}(W, −): by (N2) the map RHom_{B′}(W,M) → REnd_{B′}(W) is zero on c(h). Hence, if (ii′) holds,
  ξ_* : REnd_{B′}(W) → RHom_{B′}(W, M₁)[1] is injective on cohomology with cokernel k in degree −1, i.e.

   Ext*_{B′}(W, M₁) ≅ Ext^{*−1}_{B′}(W, W) ⊕ k (degree 0)  as graded vector spaces
   (as Ext*(W,W)-modules: an extension of k by the shifted regular module).

  Conversely, injectivity of ξ_* with cokernel k, together with c(h) ≠ 0, gives (ii′). In particular ξ ≠ 0
  (M is a nonsplit extension of the trivial bimodule k⊗W by a bimodule induced from C), and for (B′,W) = (B,S)
  one needs Ext*_B(S, M₁) ≅ k[t][−1] ⊕ k as k[t]-modules (the extension splits for parity reasons).
  Numerically this is rad(eB) ⊕ Y (recorded: RHom_B(S,rad eB) =
  k[t][−1], RHom_B(S,Y) = k), i.e. M "looks like" eB ⊕ Y with h acting by eB ↠ S ↪ Y.

- (N4) Quotient form. Tensoring the bimodule sequence kh → A → B with M gives a triangle
   k⊗_k W →c(h) M → M̄ →ζ k⊗W[1],  M̄ = B ⊗ᴸ_A M (a complex of B–B′-bimodules),  W ≅ S ⊗ᴸ_B M̄.
  So c(h) is the first map of this triangle, and under (ii′)
   RHom_{B′}(W, M̄) ≅ fib( REnd_{B′}(W) → k )[1]  (reduced self-extensions of W, shifted).
  A solution is therefore a B–B′-bimodule complex M̄ with W = S⊗ᴸ_B M̄ of infinite grade, plus a lift of M̄ along
  the central extension A → B (the map ζ of A–B′-bimodules) with RHom_{B′}(W, fib ζ) = k. Note that
  t ⊗ᴸ_B M̄ = 0 on W for every M, because t restricts to 0 in Ext²_A(k,k); so W never carries the class t.
  Example: M = B gives M̄ = B⊗ᴸ_A B ≅ B ⊕ Z[2] as right B-modules, W = Z[1].
  [S, not checked] A → B is a square-zero extension by the B-bimodule k with class t ∈ HH²(B,k) = Ext²_B(S,S);
  so a B–B′-bimodule complex N should lift (N ≅ B⊗ᴸ_A M) iff t⊗ᴸ_B N : N → k⊗(S⊗ᴸ_B N)[2] vanishes, the lifts
  forming a torsor under Hom(N, k⊗W[1]). In this language the open problem is: find N with W = S⊗ᴸ_B N of
  infinite grade, t⊗ᴸ_B N = 0, and a lift ζ with ζ_* : RHom_{B′}(W,N) → REnd_{B′}(W)[1] injective on
  cohomology with image the augmentation ideal. For W = Z[1] over B this needs RHom_B(S,N) ≅ k[t] up to shift,
  while the lift M = B has N = B ⊕ Z[2] with RHom_B(S,N) = k[t]/t.

**Theorem 2″ (unpacked form) [P].** Put m = eAf = eBf (a right C-module). For every M,

  W ≅ cone( μ : m ⊗ᴸ_C fM → eM ),  μ = multiplication,

and (R, ik) is exceptional of infinite grade if and only if

  RHom_{B′}(W, B′ ⊕ fM) = 0  and  RHom_{B′}(W, eM) = k in degree 0 with c(h) ≠ 0.

If this holds then RHom_{B′}(W, m⊗ᴸ_C fM) ≅ k ⊕ REnd_{B′}(W)[−1]; so W is orthogonal to fM = C⊗_C fM but not
to m⊗ᴸ_C fM. All the homological content sits in the non-perfect C-module m.

*Proof.* Ext^i_A(k,k) = 0 for i > 0, so the minimal projective resolution of k_A is … → P₂ → P₁ → eA with
P_i ∈ add(fA) for i ≥ 1. Thus Y = eI = Ωk has a resolution P_• in add(fA); P_•f is a C-projective resolution of
Yf = eAf = m and P_•⊗_A M = P_•f ⊗_C fM. So Y⊗ᴸ_A M = m⊗ᴸ_C fM, and Y → eA → k gives the triangle.
M = eM ⊕ fM as right B′-complexes and c(h) lies in the eM-summand (h = eh); apply Corollary 1.1. The last
formula is (N3) cut by e. ∎

**Proposition 4 (balanced bimodules) [P].** Let M be a bimodule (one degree). Then
Hom_{D(B′)}(W, M) = Hom_{B′}(M/IM, M) and c(h) is m + IM ↦ hm. So (ii′) forces hM ≠ 0.
Call an A-bimodule balanced if hm = mh for all m. Balanced bimodules are closed under sub, quotient, ⊗_A, Hom_A
and D (not under extensions), and contain A, B, I, I/kh, k, DA, DB, Af⊗_C fA. A balanced A–B-bimodule has hM = 0.
Hence no A–B-bimodule obtained from A by these operations satisfies (ii′). This is the common reason for the
earlier failures: M = B, I, I/kh, DA⊗_A B have h = 0 on the left (c(h) = 0); M = A, DA with
B′ = A keep h on both sides (c is an isomorphism but W = k is not of infinite grade over A).
Bimodules L⊗_k Q never work for X = k: E = End_k(L)⊗REnd(Q), and RHom_A(k,E) = Hom_k(k⊗ᴸ_A L, L)⊗REnd(Q) = k
forces L = k (trivial), and then η = ε, c(h) = εh = 0.

*Proof.* W lives in degrees ≤ 0 with H⁰ = M/IM, M in degree 0; the formula for c(h) is (N2). Closure is a
direct check (on M⊗_A N: hm⊗n = mh⊗n = m⊗hn = m⊗nh). ∎

**Table [P] (B′ = B; W = k⊗ᴸ_A M and g = RHom_B(S,M) as a k[t]-module).** A solution needs RHom_B(W,M) = k,
e.g. (W, g) = (S, k[t]/t) or (Z, k[t]) up to shift, and hM ≠ 0.

| M | W | g | RHom_B(W,M) | hM |
|---|---|---|---|---|
| B | Z[1] | 0 | 0 | 0 |
| I | 0 | k[t]/t = k | 0 | 0 |
| I/kh | S[1] | k[t][−1] | k[t][−2] | 0 |
| k | S | k[t] | k[t] | 0 |
| k⊗_k Z | Z | k[t]/t | Λ(u) | 0 |

(Computations: k⊗ᴸ_A I = 0 from I → A → k and Tor^A(k,k) = k; I/kh → B → S and RHom_B(S,B) = 0.)
Cones of bimodule maps between these rows [P, short argument]: RHom_{A–B}(k,k) = k[t] (Künneth),
RHom_{A–B}(B,k) = RHom_{A^op}(k,k) = k, so RHom_{A–B}(I/kh, k) = t·k[t][1] with classes τ_n = t^{n−1}τ₁ in degree
2n−1, τ₁ the extension I. Since k⊗ᴸ_A τ₁ is an isomorphism and k⊗ᴸ_A(1⊠t) = t, the cone of τ_n has
W ↔ k[t]/t^{n−1} and g ↔ k[t]/tⁿ (up to shift), so RHom_B(W,M) has total dimension 2(n−1): even, never 1.
In these rows t acts on W and on g through the same class; a solution with (W,g) = (S, k[t]/t) must break this.

**Lemma 4.1 [P].** There is no A–B-bimodule M with hM ≠ 0 that is an extension 0 → DB → M → k → 0 (k the
trivial bimodule). (So the "DA with the right action untwisted" does not exist.)

*Proof.* Write M = DB ⊕ k·m, a·m = ε(a)m + δ(a), m·b = ε(b)m + δ′(b). Associativity gives: δ|_I : I → DB is
left A-linear, so δ(x)(b) = φ(bx) for some φ ∈ D(I); δ′|_{I/kh} is right B-linear, δ′(y)(b) = ψ(yb), ψ ∈ D(I/kh);
and (am)b = a(mb) gives φ(ybx) = ψ(ybx) for x ∈ I, y ∈ I/kh, b ∈ B, i.e. φ = ψ on I·I = I. But ψ(h) = 0, while
hm = δ(h) = φ(h)ε. So hm = 0. ∎
The proof uses only I² = I: h is a sum of products, and a right B-structure on an extension of trivial
bimodules sees those products from both sides.

**Corollary 5 (what would suffice) [P as an implication].** An exceptional infinite-grade object over a
finite-dimensional algebra exists over k as soon as one finds a finite-dimensional algebra B′ and a
finite-dimensional A–B′-bimodule M such that
 (a) k⊗ᴸ_A M has infinite grade over B′,
 (b) Ext*_{B′}(k⊗ᴸ_A M, M) = k in degree 0,
 (c) hM ≠ 0 (then the generator in (b) is automatically m + IM ↦ hm, if M is a module).
With B′ = B this needs an *unbalanced* bimodule: a left A-action not factoring through B on a right B-module.
One source [S]: a k-linear derivation δ : A → I with δ(h) = h (an "Euler derivation", e.g. from a grading of A in
which h has degree prime to char k) gives M_δ = B ⊕ I with a·(b,i) = (ab, ai + δ(a)b); then h(b,i) = (0, ε(b)h) ≠ 0,
k⊗ᴸ_A M_δ ≅ k⊗ᴸ_A B ≅ Z[1] (k⊗ᴸ_A I = 0), and RHom_B(Z[1], M_δ) = RHom_B(Z, I)[−1] = RHom_B(Z,Y)[−1] = k ⊕ k[−1]
(RHom_B(Z[1],B) = 0; RHom_B(Z,Y) = fib(k → k[2]) = k ⊕ k[1]). c(h) ≠ 0 spans degree 0, so
RHom_R(ik, R) = k[−2] [P, conditional on the existence of δ, which is not established]: the class is moved to
degree 2, not killed. By the table, killing it needs g(M) free of rank one over k[t] when W = Z[j].

## 3b. An unbalanced bimodule from a weight: the class moves to degree 2 [P, conditional on σ]

Hypothesis (H_σ): an algebra automorphism σ of A with εσ = ε and σ(h) = qh, q ≠ 1. [S, not checked for the
recorded A: if A is ℤ-graded with h homogeneous of degree d (the G_m-weights recorded in the thread), take
σ(a) = λ^{deg a}a with λ^d ≠ 1; over 𝔽₂ use the derivation version M_δ of Corollary 5 with d odd.]

**Proposition 6.** Under (H_σ) put

  M_σ = {(x,y) ∈ A ⊕ A : ε(x) = ε(y)} / k·(h,h),  a·(x,y) = (ax, σ(a)y),  (x,y)·b = (xb, yb).

(1) M_σ is an A–B-bimodule with h·(x,y) = (q−1)ε(x)·(0,h) ≠ 0; there is a bimodule sequence
  0 → _σI → M_σ → B → 0, (x,y) ↦ x mod h; so M_σ ≅ B ⊕ I as a right B-module.
(2) W = k⊗ᴸ_A M_σ ≅ Z[1], of infinite grade.
(3) RHom_B(W, M_σ) ≅ k·c(h) ⊕ k[−1].
(4) For R_σ = [[A, M_σ],[0, B]]: REnd(ik) = k and RHom_{R_σ}(ik, R_σ) ≅ k[−2].

*Proof.* (1) {ε(x) = ε(y)} is a sub-bimodule of A ⊕ _σA and k(h,h) is a sub-bimodule (σ(a)h = ε(a)h).
(x,y)h = ε(x)(h,h) ≡ 0, so the right action factors through B. h(x,y) = (ε(x)h, qε(y)h) ≡ (q−1)ε(x)(0,h).
The kernel of (x,y) ↦ x mod h is {(λh,y) : ε(y) = 0}/k(h,h) ≅ _σI by (λh,y) ↦ y − λh.
(2) k⊗ᴸ_A(_σI) = k⊗ᴸ_A I = 0 because εσ = ε; so W ≅ k⊗ᴸ_A B = Z[1] [G].
(3) RHom_B(Z[1],B) = 0, so RHom_B(W,M_σ) = RHom_B(Z[1], I) = RHom_B(Z[1],Y); and
RHom_B(Z,Y) = fib(RHom_B(S,Y) = k → RHom_B(S[−2],Y) = k[2]) = k ⊕ k[1]. By Proposition 4, c(h) ≠ 0 in degree 0.
(4) Corollary 1.1: fib(k → k ⊕ k[−1]) = k[−2], and the e₂-part is RHom_B(Z[1],B)[−1] = 0. ∎

So unbalanced bimodules exist (given a weight), but the simplest one only moves the scalar class from Ext⁰ to
Ext²: (R_σ, ik) is a scalar with REnd = k and RHom(ik,R_σ) = k[−2]. Together with the replicated
algebras (class in degree n) this gives scalars whose only regular Ext is in any prescribed degree n ≥ 0;
none has it zero.

**Sharpened target for B′ = B, M a module, W ∈ thick(S) [P as a reduction].** Such an A–B-bimodule M solves
the problem if and only if hM ≠ 0 and one of the following holds (j : S → M is the map 1 ↦ h·m₀, m₀ ∉ IM):
 (Case A) Tor^A_{>0}(k,M) = 0, M/IM = k (so W = S), and Ext*_B(S,M) = k·j, in degree 0 only;
 (Case B) M/IM = k, Tor₁^A(k,M) = S, Tor^A_{≥2}(k,M) = 0, W ≅ Z[1] (not S ⊕ S[1]), and Ext*_B(S,M) = k[t]·j is
  free of rank one over k[t].
*Proof.* For W ∈ thick(S) ≅ perf k[t], RHom_B(W,M) = RHom_{k[t]}(w, g) with w = RHom_B(S,W), g = RHom_B(S,M);
g is formal, in degrees ≥ 0. A free summand k[t][a] of w contributes all of g, so then g = k and w = k[t]:
Case A (H⁰(W) = M/IM ≠ 0 fixes the shift). Otherwise w is torsion; a summand k[t]/tⁿ contributes
ker(tⁿ|g) ⊕ coker(tⁿ|g), of total dimension ≥ 2 unless n = 1 and g ≅ k[t] (graded Nakayama): Case B. In both
cases c(h) = j∘(W → S) is the generator iff hM ≠ 0 (Proposition 4). ∎
Status of the cases. Case A asks for a bimodule that is "A on the left, Y on the right": e.g. M = A with right
action through a unital algebra map s : B → A would have W = S; none is known (A → B is a nonsplit central
extension). Case B asks for "B on the left, stably S on the right": M = B has g = 0, M_σ has g = k[t]/t
(stably Y). Two easy forms of Case B are excluded [P]: M_B ≅ B ⊕ S (then a·(1,0) = (a, d(a)) with
d(aa′) = ε(a)d(a′) + d(a)ε(a′), so d(I²) = 0 and hM = 0), and quotients of M_σ by a complement N of kh in _σI
(then h ∈ I·I ⊂ I·N + I·h ⊂ N). Both exclusions use only I² = I.

## 4. An invariant: no exceptional object in thick(S), many-letter case included [P]

**Proposition 3.** Let F = k⟨t₁,…,t_r⟩, r ≥ 1, with all |t_i| = d_i > 0 and zero differential. Then perf(F) has no
exceptional object. Consequently, if S is an object with Ext* (S,S) ≅ F as graded algebras (the pair (B,S) and its
many-letter versions), thick(S) contains no exceptional object.

*Proof.* F is intrinsically formal (its bimodule resolution has length 1, so HH^n(F,F[2−n]) = 0 for n ≥ 3 [L]),
hence thick(S) ≅ perf(F). F is graded hereditary (graded right ideals of a free algebra are free [L]), so every
dg F-module X is quasi-isomorphic to N = H*(X) with zero differential and
Hom_{D(F)}(X, X[n]) = Hom_gr(N, N[n]) ⊕ Ext¹_gr(N, N[n−1]) [L]; X is perfect iff N has a finite graded free
resolution 0 → ⊕_i F[−a_i] → ⊕_j F[−b_j] → N → 0. Put p(z) = Σ_j z^{b_j} − Σ_i z^{a_i}, a Laurent polynomial.
The Hilbert series are H_F = 1/(1 − Σ z^{d_i}), H_N = p·H_F in ℤ((z)), and Hom_gr(F[−b], N[n]) = N^{n+b}. So

  Σ_n ( dim Hom_gr(N,N[n]) − dim Ext¹_gr(N,N[n]) ) zⁿ = p(z⁻¹)·H_N(z) = p(z)p(z⁻¹) / (1 − Σ_i z^{d_i}).

If X is exceptional, all Ext¹_gr(N,N[n]) vanish and Hom_gr(N,N[n]) = k for n = 0 only, so the left side is 1 and
p(z)p(z⁻¹) = 1 − Σ_i z^{d_i}. The left side is invariant under z ↦ z⁻¹; the right side has a term of positive
degree and none of negative degree. Contradiction. ∎

Remarks. (1) For r = 1 this reproves the one-letter statement of the circle note by an invariant: p(z)p(z⁻¹) = (1 − z^d)·(series of
REnd X). At z^d = 1 one gets: finite-dimensional REnd(X) in thick(S) has Euler characteristic 0 when d is even
(Λ(u): 1 − 1 = 0). (2) The invariant is the symmetry z ↔ z⁻¹ of the class p·p̄; an exceptional object needs
a self-dual denominator. A self-dual denominator needs generators in degrees ±d, i.e. negative self-extensions,
impossible for Ext*(S,S) of a module but possible for a complex: this is the only numerical room [S].
(3) No analogous invariant can exclude (R,X) in general: in characteristic 0 the infinite-grade simple example
exists [G]. Any obstruction for finite fields must use finiteness of k; the only one known is the pigeonhole
bound (bounded syzygies ⇒ X ≅ X[m] in D_sg ⇒ Ext^m(X,X) ≠ 0), already recorded.

## 5. Other gluings looked at [P unless marked]

- Roles exchanged, R = [[B, M],[0, A]], 𝕏 = (S, X′, φ). By Corollary 1.2, 𝕏 = cone(J(C_φ)[−1] → L S) with L S of
  infinite grade and REnd = k[t]. Infinite grade of 𝕏 needs RHom_A(C_φ, A ⊕ M) = 0. For C_φ in D(B) this reads
  RHom_B(C_φ, I_B) = 0 (Section 2); for C_φ ∈ thick(S) it means RHom_{k[t]}(C_φ, k[t]/t) = 0, so C_φ = 0. Hence
  inside thick(S) nothing but L(−) arises, and L never kills t.
- One-point extension of B by Y, R = [[k, Y],[0, B]]: the new simple has W = Y and Hom_B(Y,B) ≠ 0
  (Y ↠ rad(eB) ⊂ B), so the second summand of formula (2) is nonzero. The same holds for any module in place
  of Y that maps nontrivially to B; a one-point extension by an infinite-grade module Q gives c : k → REnd_B(Q),
  so it needs Q exceptional of infinite grade already (circular).
- Subalgebras of A itself: [[eAe, eAf],[0, C]] ⊂ A has REnd(ik) = REnd_{eAe}(k) ≠ k, since h ∈ eAe, h² = 0
  makes eAe a nontrivial local algebra.
- Injective right structure [P]: if M = D(P) for a B′–A-bimodule P, then W = D RHom_A(k, P_A) and
  RHom_{B′}(W, M) = D(W ⊗ᴸ_{B′} P). For P = B: W = 0 (Lemma 2.1). If P is projective as a left B′-module and W
  is S in degree 0, then RHom_{B′}(W,M) = D(S⊗_{B′}P) is in degree 0; so a left-projective B–A-bimodule P with
  RHom_A(k, P_A) = S, S⊗_B P = k and Ph ≠ 0 would solve the problem [O]. This is the mirror form of the
  unbalanced condition: left h = 0, right h ≠ 0 on P. (P = B fails: RHom_A(k,B_A) = 0. P = Be⊗_k L fails.)
- ℤ-grading [S]: if t has a nonzero weight, in the ℤ-cover S(0) is exceptional (Proposition 3 fails because the
  graded denominator is 1). Finite intervals of the cover are the replicated algebras (class moves to the
  boundary); cyclic covers give k[tⁿ]. Compressing the weight lattice into a finite-dimensional algebra is what
  the infinite-order element q does in characteristic 0. This is the precise place where a finite field hurts.

## 6. Open [O]

Find a finite-dimensional unbalanced A–B′-bimodule M satisfying (a)–(c) of Corollary 5 (for B′ = B: Case A or
Case B of Section 3b), or prove none exists over a finite field. Also unchecked: hypothesis (H_σ) for the
recorded A, and the square-zero-extension remark in (N4). Equivalent form by Theorem 2: a dg algebra map A → E = REnd_{B′}(M) which is an
isomorphism on k-colocal parts (Γ A = k·h ≅ Γ E) such that RHom_{B′}(M,B′) is k-local.
