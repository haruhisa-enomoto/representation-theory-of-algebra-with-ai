Date: 2026-07-12 20:15 JST
Agent: claude
Type: proof

# Theorem F1: the distributivity characterization for L_I(A)

This note resolves frontier F1 of the image-closed ledger: a complete
characterization of the finite-dimensional algebras A whose lattice
L_I(A) of image-closed subcategories is distributive — the analogue of
CFY's theorem that L_Q(A) is distributive iff every indecomposable has
simple top. Like CFY's theorem, the characterization requires NO
representation-finiteness. On the way, the convex-geometry foundation
itself is generalized: the closure operators q, s, h satisfy anti-exchange
for EVERY finite-dimensional algebra (Proposition AX), which removes the
rep-finiteness hypothesis from the anti-exchange clause of
pretorsion-partner row 44.

Conventions as in the thread ledger. Additionally, for X ∈ ind A set

- G(X) = {M ∈ ind A : X ∈ Gen M} (single generators),
- C(X) = {N ∈ ind A : X ∈ Cogen N} (single cogenerators),
- X is **gen-prime** if for every class S ⊆ ind A with X ∈ Gen(add S)
  there is a single y ∈ S with X ∈ Gen y; **cogen-prime** dually.

"Distributive" for the complete lattice L_I(A) means the finite
distributive law. Gen, Cogen, and hence h are finitary (an epi from a
finite direct sum uses finitely many objects), so all failures below are
witnessed by finite sets even when ind A is infinite.

## 1. Proposition AX: anti-exchange without representation-finiteness

**Proposition AX.** For every finite-dimensional algebra A, the closure
operators q = ind Gen(add −), s = ind Cogen(add −), and h = q ∩ s on the
(possibly infinite) set ind A satisfy anti-exchange.

Proof for q. Let Q = q(Q), and let X ≇ Y be indecomposables outside Q
with X ∈ q(Q ∪ Y) and Y ∈ q(Q ∪ X); we derive a contradiction. Write
T_X = tr_Q(X), the trace of the class Q in X: a fully invariant submodule
of X containing the image of every map from every Gen(Q)-object. From
X ∈ Gen(add(Q ∪ Y)) we get X = T_X + Σᵢ fᵢ(Y) for finitely many
fᵢ: Y → X; similarly Y = T_Y + Σⱼ gⱼ(X). Substituting,
fᵢ(Y) = fᵢ(T_Y) + Σⱼ (fᵢgⱼ)(X), and fᵢ(T_Y) ⊆ T_X since it is an image
of a Q-generated module. Each hᵢⱼ = fᵢ∘gⱼ ∈ End(X) factors through Y; if
some hᵢⱼ were invertible then gⱼ would be a split monomorphism, giving
X ≅ Y by Krull–Schmidt — excluded. So every hᵢⱼ lies in rad End(X)
(End(X) is local), and X = T_X + Σ hᵢⱼ(X). Iterating this identity into
itself and using that T_X is End(X)-stable and rad End(X) is nilpotent,
X = T_X + Σ_{|w|=n}h_w(X) = T_X for large n. Hence X ∈ Gen(Q), i.e.
X ∈ Q — contradiction. ∎ (This is the two-module version of the Lemma SP
iteration.) The proof for s is dual, and h then satisfies anti-exchange
by Lemma AE of the foundations note (the intersection of anti-exchange
operators is anti-exchange whenever idempotent, which h is by the
epi–mono absorption). ∎

**Corollary AX.1 (self-extremality).** For every finite-dimensional A and
every X ∈ ind A, icl(X) ∖ [X] is image-closed.
Proof. Suppose X ∈ h(D) for D = ind icl(X) ∖ [X]. By finitarity choose a
finite S₀ ⊆ D minimal with X ∈ h(S₀); S₀ ≠ ∅ since X ≠ 0. Pick y ∈ S₀
and put K = h(S₀ ∖ y). Minimality gives X ∉ K, and y ∉ K (else
h(S₀) ⊆ h(K ∪ y) = K would contain X). But X ∈ h(K ∪ y) ⊇ h(S₀) and
y ∈ h(K ∪ X) ⊇ icl(X) ∋ y, contradicting anti-exchange at the closed set
K (Proposition AX). ∎

**Corollary AX.2.** The rep-finiteness hypothesis in the convex-geometry
clause of pretorsion-partner row 44 can be weakened: for every
finite-dimensional A, L_I(A) is the closed-set lattice of a finitary
anti-exchange closure on ind A. (Rep-finiteness is still needed for the
finite convex geometry, grading, and join-irreducible statements.)

## 2. Reduction lemmas

**Lemma PW.** L_I(A) is distributive ⟺ h is pointwise-decomposable:
h(S) = ⋃_{y∈S} icl(y) for every class S ⊆ ind A.

Proof. (⇐) Pointwise decomposability makes joins in L_I unions (the union
of the point cones is already closed), while meets are always
intersections; so L_I is a sublattice of the powerset, hence
(completely) distributive.
(⇒) Suppose pointwise decomposability fails: there are X and a finite
S = {y₁,…,y_k} with X ∈ h(S), X ∉ S, and X ∉ icl(yᵢ) for all i (the
containment ⊇ always holds; a failure is exactly this, using
finitarity). Put a = icl(X), bᵢ = icl(yᵢ). Then
⋁ᵢ bᵢ = icl(⋃ᵢ icl(yᵢ)) = h(S) ∋ X, so a ∧ ⋁ᵢ bᵢ = a. Each
a ∧ bᵢ = a ∩ bᵢ is a closed subset of a not containing X, hence
contained in the closed set a ∖ [X] (Corollary AX.1); therefore
⋁ᵢ (a ∧ bᵢ) ⊆ a ∖ [X] ∌ X. So a ∧ ⋁ᵢ bᵢ ≠ ⋁ᵢ (a ∧ bᵢ), and the (k-fold,
hence binary) distributive law fails. ∎

**Lemma P (primeness test).** X is gen-prime ⟺ X ∉ Gen(add(ind A ∖ G(X))).
Proof. If X ∈ Gen of the non-generators, that class witnesses failure of
gen-primeness. Conversely a witness S (X ∈ Gen S, no single y ∈ S ∩ G(X))
satisfies S ⊆ ind ∖ G(X), and Gen is monotone. ∎
Equivalently (Nakayama's lemma): the traces of the non-generators of X do
not jointly cover top X. In particular **simple top ⟹ gen-prime**: if
top X is simple, any class generating X contains some y whose trace is
not inside rad X, and then tr_y(X) + rad X = X forces tr_y(X) = X.
Dually for cogen-prime and socles.

**Lemma E (escape).** If X ∈ h(S) and X is projective or injective, then
X ∈ S. (An epi onto a projective and a mono from an injective split;
Krull–Schmidt.) So pointwise decomposability can only fail at npi roots.

## 3. The theorem

**Theorem F1.** For every finite-dimensional algebra A (no
representation-finiteness), L_I(A) is distributive if and only if every
X ∈ ind A that is neither projective nor injective satisfies

  (G(X) ⊆ C(X) and X is gen-prime)   or
  (C(X) ⊆ G(X) and X is cogen-prime).

Proof. By Lemma PW it suffices to characterize pointwise decomposability.

(⇐) Let X ∈ h(S) ∖ S; by Lemma E, X is npi. If X satisfies the first
disjunct: X ∈ Gen(add S), so gen-primeness yields y ∈ S with X ∈ Gen y;
then y ∈ G(X) ⊆ C(X) gives X ∈ icl(y). The second disjunct is dual. So
h(S) = ⋃_{y∈S} icl(y) always.

(⇒) Let X be npi and violate both disjuncts. We construct a finite S with
X ∈ h(S) ∖ S and X ∉ icl(y) for every y ∈ S; Lemma PW then kills
distributivity. Note every member y of the constructed sets satisfies
y ≇ X automatically, since X ∈ Gen X ∩ Cogen X. Four cases.

*Case 1: X is neither gen-prime nor cogen-prime.* Choose finite minimal
S₁ with X ∈ Gen S₁ and minimal S₂ with X ∈ Cogen S₂ (Lemma P gives
witnesses; refine to minimal subsets). Minimality and non-primeness force
|S₁|, |S₂| ≥ 2, X ∉ Gen y for y ∈ S₁, X ∉ Cogen z for z ∈ S₂. Take
S = S₁ ∪ S₂: then X ∈ h(S), and no y ∈ S has X ∈ icl(y) (members of S₁
fail Gen; members of S₂ fail Cogen — a member of both fails both).

*Case 2: X gen-prime, not cogen-prime.* If G(X) ⊆ C(X) the first
disjunct would hold, so pick M ∈ G(X) ∖ C(X). Choose a finite minimal
multi-cogenerating S₂ as in Case 1 and take S = {M} ∪ S₂. Then
X ∈ Gen M ⊆ Gen(add S) and X ∈ Cogen(add S₂) ⊆ Cogen(add S), so
X ∈ h(S). No y ∈ S has X ∈ icl(y): for y = M, X ∉ Cogen M; for y ∈ S₂,
X ∉ Cogen y (minimality with |S₂| ≥ 2).

*Case 3: X cogen-prime, not gen-prime.* Dual to Case 2, with
N ∈ C(X) ∖ G(X) (which exists since the second disjunct fails) and a
minimal multi-generating S₁: S = S₁ ∪ {N}.

*Case 4: X gen-prime and cogen-prime.* Failure of both disjuncts forces
G(X) ⊄ C(X) and C(X) ⊄ G(X): pick M ∈ G(X) ∖ C(X), N ∈ C(X) ∖ G(X), and
take S = {M, N}: X ∈ h(S); X ∉ Cogen M and X ∉ Gen N. ∎

Remark (form of the condition). Failure of the pair
(M, N) ∈ G(X) × C(X) with X ∉ Cogen M, X ∉ Gen N is exactly the
"crossing" seen in the equioriented-A₃ counterexample; Theorem F1 says
distributivity = no crossings (nested cones) + primeness on the
appropriate side. Both clauses are necessary in the data: in
A₄ (1→2→3←4) the npi M[2,4] has G = {M[2,4]} ⊆ C but fails gen-primeness
(its top S₂ ⊕ S₄ is covered jointly by non-generators), and in
A₄ (1→2←3→4) the npi M[1,4] has G = C = {M[1,4]} yet fails both
primeness conditions (so already Lemma N fails there).

## 4. Corollaries

**Corollary F1.1 (simple-top-socle algebras; e.g. all Nakayama).** If
every indecomposable A-module has simple top and simple socle, then
gen- and cogen-primeness are automatic (Lemma P), so: L_I(A) is
distributive ⟺ for every npi X the cones are nested:
G(X) ⊆ C(X) or C(X) ⊆ G(X).

**Corollary F1.2 (Nakayama classification).** A connected Nakayama
algebra A has L_I(A) distributive ⟺ A is simple (one simple module,
semisimple), or has exactly two simples with rad² = 0 hereditary (the A₂
case, where L_I is Boolean), or A is local uniserial k[x]/xᵏ (where L_I
is a chain). Proof sketch from F1.1: for the linear quiver with n ≥ 3
vertices and any admissible relations, an interior simple S_i
(1 < i < n) is npi with M[i,i+1] ∈ G ∖ C and M[i−1,i] ∈ C ∖ G, not
nested. For a cyclic quiver with n ≥ 2 vertices and rad^k = 0, k ≥ 2,
the uniserial M(a, k−1) is npi with M(a,k) ∈ G ∖ C and M(a−1,k) ∈ C ∖ G
(socles/tops shift around the cycle), not nested. The local uniserial
case has G(M_l) = C(M_l) = {M_m : m ≥ l}, nested. Semisimple and the A₂
case have no npi. ∎ (Certified instances: census cases
nakayama_lin_n3_r2, n4_r2, n4_r3, nakayama_cyc_n2_r2, n3_r2, n3_r3 —
all non-distributive; loop_x2, loop_x3, A2 — distributive.)

**Corollary F1.3 (the L_Q version, and CFY's theorem restated).** The
same method applied to q alone (Proposition AX gives q anti-exchange and
q(X) ∖ [X] closed generally) yields: L_Q(A) is distributive ⟺ every
non-projective indecomposable is gen-prime. Combined with CFY's theorem
(owner-cited; exact source check pending, task L2), this gives the purely
module-theoretic equivalence: every non-projective indecomposable is
gen-prime ⟺ every indecomposable has simple top. The forward direction
of that equivalence does not seem obvious directly — it may be of
independent interest as a reformulation of CFY.

**Remark (why L_I is more restrictive than L_Q).** CFY's condition is
satisfied by all Nakayama algebras, while by F1.2 almost no Nakayama
algebra has distributive L_I. The obstruction is never the primeness
(automatic for Nakayama) but the crossing of the two cones — a
phenomenon invisible to each of L_Q, L_S separately.

## 5. Computational validation

Census v2 (`experiments/image-closed/li_small_census.py`, 2026-07-12,
schema v2; paired data/results updated): 16 cases — the original 8 plus
A₄ sink3 (1→2→3←4), A₄ zigzag (1→2←3→4), linear Nakayama kA_n/rad^j for
(n,j) = (3,2), (4,2), (4,3), and cyclic Nakayama (n,k) = (2,2), (3,2),
(3,3). New check C10 computes the F1 predicate per npi (with primeness
via Lemma P) and compares with pointwise decomposability and, where
|L_I| ≤ 256, with a direct triple-loop check of the distributive law.
All 16 cases pass all checks C1–C10. New counts:
|L_I(A₄ sink3)| = 784, |L_I(A₄ zigzag)| = 880 (vs 608 linear, 1024
Boolean bound); linear Nakayama: 28, 100, 304; cyclic Nakayama: 13, 45,
178. All A₄ orientations are non-distributive (each has an interior
crossing npi).

## Proposed ledger changes

- Add: Proposition AX + Corollaries AX.1–2 (anti-exchange for q, s, h
  over every finite-dimensional algebra; self-extremality; row-44
  generalization) — proved/agent.
- Add: THEOREM F1 (distributivity characterization, no rep-finiteness) —
  proved/agent; census C10 validation on 16 cases.
- Add: Corollaries F1.1 (nested-cones criterion for simple-top-socle
  algebras), F1.2 (Nakayama classification), F1.3 (L_Q version:
  distributive ⟺ all non-projectives gen-prime; CFY reformulation) —
  proved/agent (F1.3's second half conditional on CFY literature source).
- Mark frontier F1 RESOLVED; replace by:
  - F1a: intrinsicize gen/cogen-primeness (module-theoretic meaning of
    "the non-generators jointly cover the top"); does the F1 condition
    admit a CFY-style one-line form?
  - F1b (Conjecture C2): classify the distributive class. Known members:
    products of Theorem-B algebras (every indec proj-or-inj) and local
    uniserials. Is every CONNECTED algebra with L_I distributive and not
    Boolean a local uniserial? (No connected counterexample known; the
    census families all comply.)
- Update census row 10 to the v2 scope (16 cases, checks C1–C10) and
  record the new counts.
