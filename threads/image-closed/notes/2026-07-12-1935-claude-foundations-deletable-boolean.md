Date: 2026-07-12 19:35 JST
Agent: claude
Type: proof

# Foundations of L_I(A): deletability, the Boolean dichotomy, and the independence of distributivity

Setting: A a finite-dimensional algebra over a field (all arguments below
use only Krull–Schmidt, local endomorphism rings with nilpotent radical,
projective covers and injective envelopes, so artin algebras work
verbatim). Subcategories are full, additive, closed under direct summands,
and identified with their sets of indecomposables when A is
representation-finite. Gen C / Cogen C = quotients / submodules of finite
direct sums from C. icl(C) = Gen C ∩ Cogen C;
L_I(A) = Fix(icl) = image-closed subcategories = pretorsion middles
(pretorsion-partner rows 34, 44). For representation-finite A, q, s, h
denote the closure operators ind Gen(add −), ind Cogen(add −), q ∩ s on
the finite ground set ind A. sp(C) / si(C) = split projectives /
injectives of C: the X ∈ ind C such that every epi C' ↠ X (resp. mono
X ↪ C') with C' ∈ C splits. "npi" abbreviates "neither projective nor
injective" (as an A-module). R_I(A;q) = Σ_{Z ∈ L_I(A)} q^{#ind Z}.

All computational claims below are certified by
`experiments/image-closed/li_small_census.py` (first-principles GF(2)
linear algebra; paired artifacts `data/image-closed/li_small_census.json`,
`results/image-closed/li_small_census.md`; all checks pass).

## 1. Independent verification of the imported foundation (Phase 0 gate)

I re-derived the two pillars of pretorsion-partner row 44 before building
on them; both proofs are correct. Record `independently reproved: claude
2026-07-12` for row 44.

**1.1 (idempotence — the genuinely module-theoretic step).** For any C,
H := Gen C ∩ Cogen C is image-closed: an image of a map between H-objects
is a quotient of an object of Gen C and a submodule of an object of
Cogen C. Conversely if Z is image-closed and Z₁ ↠ X ↪ Z₂ with Zᵢ ∈ Z,
the composite has image X, so X ∈ Z. Hence icl is a closure operator with
fixed points exactly the image-closed subcategories. ✓ (Original: note
`2026-07-12-1310` Prop 1.1.)

**1.2 (anti-exchange is formal).** The following sharpening is worth
recording. *Lemma AE: if q, s are anti-exchange closure operators on a
finite set E and the pointwise intersection h(S) = q(S) ∩ s(S) is
idempotent (hence a closure operator), then h satisfies anti-exchange.*
Proof: let C = h(C), X ≠ Y ∉ C, and suppose X ∈ h(C ∪ Y), Y ∈ h(C ∪ X).
Put Q = q(C). Then X ∈ q(Q ∪ Y) and Y ∈ q(Q ∪ X); if both X, Y ∉ Q this
contradicts anti-exchange of q at Q; if say X ∈ Q then
Y ∈ q(C ∪ X) ⊆ q(Q) = Q. Either way X, Y ∈ Q; dually X, Y ∈ s(C); so
X, Y ∈ q(C) ∩ s(C) = h(C) = C, contradiction. ∎
So the surprise in row 44 is precisely 1.1 (epi–mono absorption in module
categories); given 1.1, the convex geometry structure follows from the
known geometries L_Q, L_S by soft closure combinatorics. The
join-irreducibles converse in the audit note `2026-07-12-1330` §2 (point
closures are exactly the join-irreducibles) is also correct as written. ✓
The A₃ meet-SD counterexample verifier was rerun 2026-07-12 (passes), and
anti-exchange was re-confirmed computationally on all eight census cases
(check C3).

## 2. Lemma SP: the split-projective trace lemma

**Lemma SP.** Let C be additive and X ∈ ind C. Then
X ∉ Gen(C ∖ X)  ⟺  X is split projective in C.
Dually, X ∉ Cogen(C ∖ X) ⟺ X is split injective in C.
(C ∖ X := add(ind C ∖ {X}); no image-closedness or representation-
finiteness is assumed. Likely known in some form — literature task L2.)

Proof. (⇐) If X ∈ Gen(C ∖ X), pick an epi ⊕Yᵢ ↠ X with Yᵢ ∈ ind C,
Yᵢ ≇ X. It cannot split (else X ≅ some Yᵢ by Krull–Schmidt), so X is not
split projective.
(⇒) Suppose X is not split projective: there is a non-split epi
p: X^a ⊕ Y ↠ X with Y ∈ add(C ∖ X). Write fᵢ: X → X (i ≤ a) and
g: Y → X for the components. If some fᵢ were an isomorphism, ι_i ∘ fᵢ⁻¹
would split p; so every fᵢ lies in rad End(X) (End(X) is local). From
surjectivity, X = Σᵢ fᵢ(X) + g(Y), and substituting this expression into
itself n times,
X = Σ_{|w|=n} f_w(X) + Σ_{|w|<n} f_w(g(Y)),
where w runs over words in {1,…,a} and f_w is the composite. Since
rad End(X) is nilpotent, taking n large kills the first sum, so the map
(f_w g)_w : Y^{N} → X is onto, i.e. X ∈ Gen(Y) ⊆ Gen(C ∖ X). ∎

**Remark SP-c (computational form).** For X ∉ add(C ∖ X): a *non-split*
epi from add C onto X exists iff (rad End X)·X + tr_{C∖X}(X) = X, where
tr is the trace. (⇒ is the image count above; ⇐: assemble p from a basis
of rad End(X) and trace-realizing maps; if pσ = id_X then some component
composite is a unit of the local ring End X, impossible for radical
components, and a unit through Y forces X | Y.) The dual criterion for
non-split monos is radker(X) ∩ rej_{C∖X}(X) = 0 with
radker(X) = ∩_{f ∈ rad End X} ker f. These are exactly the checks C5/C6
in the census — they test Lemma SP non-tautologically, independently of
the closure machinery.

## 3. Theorem D: deletable = split projective OR split injective

**Theorem D.** Let A be any finite-dimensional algebra, Z image-closed,
X ∈ ind Z. Then Z ∖ X is image-closed ⟺ X ∈ sp(Z) ∪ si(Z).

Proof. icl(Z ∖ X) ⊆ icl(Z) = Z, so icl(Z ∖ X) equals Z ∖ X or Z, the
latter iff X ∈ Gen(Z ∖ X) ∩ Cogen(Z ∖ X). By Lemma SP and its dual,
X ∉ Gen(Z ∖ X) ∩ Cogen(Z ∖ X) ⟺ X split projective or split injective
in Z. ∎

**Corollaries (A representation-finite).**
(a) The extreme points of the convex geometry h at a closed C are
ex(C) = sp(C) ∪ si(C); hence every image-closed C satisfies
C = icl(add(sp(C) ∪ si(C))), and sp(C) ∪ si(C) is the unique minimal
spanning set of C. This is the L_I analogue of C = Fac(sp C) in L_Q
(two-geometries row 1: there ex = sp only).
(b) The lower covers of C in L_I(A) are exactly the C ∖ X for
X ∈ sp(C) ∪ si(C); the Hasse down-degree of C is
#sp(C) + #si(C) − #(sp(C) ∩ si(C)).
(c) Under the duality of §5, sp and si swap; deletability in L_I is the
self-dual symmetrization of deletability in L_Q.

Census check C6 verifies Theorem D on all eight cases with split
projectivity/injectivity computed by the Remark SP-c criteria.

## 4. Point closures are matrix subquotients

For M ∈ ind A: icl(M) = add{ im f : f ∈ Hom(M^a, M^b), a, b ≥ 0 }.
(X ∈ Gen M ∩ Cogen M gives M^a ↠ X ↪ M^b whose composite has image X;
conversely an image of M^a → M^b is a quotient of M^a and a submodule of
M^b.) These point closures are exactly the completely join-irreducible
elements of L_I(A) in representation-finite type (row 44 + audit §2,
re-verified). So the join-irreducible labeling of L_I reads: M labels the
cone of indecomposable "matrix subquotients" of M.

## 5. Self-duality: the OP-analogue for L_I is free

**Proposition.** The k-duality D: mod A → mod A^op is exact and
contravariant, hence exchanges Gen and Cogen and preserves images.
Therefore Z ↦ D(Z) is an inclusion-preserving bijection
L_I(A) → L_I(A^op), an isomorphism of graded lattices, and
R_I(A;q) = R_I(A^op;q) for every representation-finite A. ∎

Contrast: the same D gives L_Q(A) ≅ L_S(A^op), so the corresponding
statement for L_Q — R_Q(A) = R_Q(A^op), equivalently R_Q = R_S — is
Conjecture OP. L_I is the self-dual object over the (L_Q, L_S) pair: the
place where OP-type asymmetries cancel identically. What carries
information for L_I is therefore not opposite-invariance but unimodality /
palindromy / Sperner behavior of R_I (frontier F3).

## 6. Theorem B: the Boolean characterization

**Theorem B.** For a finite-dimensional algebra A, the following are
equivalent:
(i) every additive full summand-closed subcategory of mod A is
image-closed;
(ii) every X ∈ ind A is projective or injective.
These force #ind A ≤ #ind(proj) + #ind(inj) < ∞, so A is automatically
representation-finite, and (i)–(ii) hold iff L_I(A) = 2^{ind A} is
Boolean (the free convex geometry on ind A).

Proof. (ii)⇒(i): let C be additive and X ∈ ind icl(C), so
X ∈ Gen C ∩ Cogen C. If X is projective, an epi from a sum of C-objects
onto X splits, so X ∈ ind C by Krull–Schmidt; if X is injective, dually.
Hence icl(C) = C.
(i)⇒(ii): if X ∈ ind A is npi, let P ↠ X be a projective cover and
X ↪ E an injective envelope, and set C = add(P ⊕ E). The composite
P ↠ X ↪ E is a map between C-objects with image X, and X ∉ ind C: a
summand of P ⊕ E is projective or injective by Krull–Schmidt. So C is
not image-closed.
Finiteness: (ii) bounds ind A by the projective and injective
indecomposables, of which there are at most 2·#simples. ∎

Contrast with L_Q: L_Q(A) = 2^{ind A} ⟺ A semisimple (if some X is not
projective then X ∈ Gen(ind ∖ X) via a projective cover, so ind ∖ X is
not quotient-closed). The Boolean regime of L_I is genuinely larger:
examples include A₂ and both non-linear orientations of A₃ (census: 8,
64, 64). Within hereditary type A_n, #ind = n(n+1)/2 ≤ 2n forces n ≤ 3,
so these are the only hereditary line examples; identifying the exact
module-theoretic class "(ii)" in the literature is task L1.

## 7. Distributivity: independent of CFY's condition in both directions

Owner pointer (2026-07-12, conversation): CFY prove that L_Q(A) is
distributive iff every indecomposable A-module has simple top, with no
representation-finiteness assumption (exact source check pending, task
L2). The analogue for L_I is the program's first sustained target (F1).
Day-one results:

**Lemma CG (general finite convex geometries).** For a finite convex
geometry h on E with closed-set lattice L, TFAE: (i) L is distributive;
(ii) h is pointwise-decomposable: h(S) = ⋃_{y∈S} h({y}) for all S;
(iii) L is the lattice of downsets of the preorder x ⪯ y ⟺ x ∈ h({y}).
Proof. (ii)⇒(iii): closed = h-pointwise downset, and joins become
unions, meets are intersections. (iii)⇒(i): downset lattices are
distributive. (i)⇒(ii): every closed h(S) = ⋁_{y∈S} h({y}) in L; in a
finite distributive lattice join-irreducibles are join-prime, and the
point closures are join-irreducible (§4), so x ∈ h(S) gives
h({x}) ≤ ⋁_{y∈S} h({y}), hence h({x}) ≤ h({y}) for some y ∈ S. ∎
(Census check C8 confirms (i)⟺(ii) on all cases where both are computed.)

**Lemma N (necessary condition).** If A is representation-finite and
L_I(A) is distributive, then every npi X ∈ ind A satisfies X ∈ icl(M)
for some single indecomposable M ≇ X.
Proof. X npi gives X ∈ Gen(ind ∖ X) (projective cover has no summand X)
and dually X ∈ Cogen(ind ∖ X), so X ∈ h(ind ∖ X); apply Lemma CG (ii). ∎

**E1 (L_Q, L_S distributive but L_I not): equioriented A₃.** All
indecomposables of a linear Nakayama algebra have simple top and simple
socle, so L_Q and L_S are distributive by CFY and its dual. But S₂ is
npi, and an interval module M[a,b] has its top and socle at the two
endpoint simples, so S₂ ∈ Gen M ∩ Cogen M forces both endpoints = 2,
i.e. M ≅ S₂. Lemma N fails: L_I(A₃ linear) is not distributive — indeed
not meet-semidistributive (certified A₃ witness, rerun today; census:
|L_I| = 56, direct distributivity check false). The same argument at S₂
(or S₃) applies to equioriented A₄ (608 middles, pointwise
decomposability fails).

**E2 (L_Q not distributive but L_I Boolean): A₃ with sink orientation
1→2←3.** The injective I₂ = M[1,3] has top S₁ ⊕ S₃, so L_Q is not
distributive by CFY. But every indecomposable is projective or injective
(P₁ = M[1,2], P₂ = S₂, P₃ = M[2,3]; I₁ = S₁, I₂ = M[1,3], I₃ = S₃), so
L_I is Boolean by Theorem B (census: 64 = 2⁶, distributive). The source
orientation is dual (there L_S fails CFY-dual while L_I is Boolean).

**E3 (distributive non-Boolean regime is nonempty): A = k[x]/xⁿ.** For
i ≤ j, M_i = k[x]/xⁱ is both a quotient (mod xⁱ) and a submodule
(multiplication by x^{j−i}) of M_j; conversely every quotient and every
submodule of M_j^m is a sum of M_i with i ≤ j. Hence
h(S) = {M_i : i ≤ max S} = icl(M_{max S}) and L_I(k[x]/xⁿ) is the
(n+1)-chain: distributive, non-Boolean for n ≥ 2 (census: 3, 4 for
n = 2, 3). Note E1 and E3 both have all tops and socles simple; the
crossing phenomenon killing E1 needs at least two simples.

**Conclusion.** Distributivity of L_I is logically independent of
distributivity of L_Q (and of L_S), and CFY's condition is provably not
the answer for L_I. Frontier F1: characterize the algebras with L_I(A)
distributive (equivalently, by Lemma CG: every rooted circuit of icl has
a singleton stem; equivalently icl is pointwise-decomposable). Candidate
shape: a compatibility condition between the Gen-cone and Cogen-cone of
each npi indecomposable; Lemma N is the first approximation.

## 8. Computational certification

`experiments/image-closed/li_small_census.py` (run 2026-07-12, GF(2),
first principles: Hom spaces by solving commutation constraints, Gen by
trace, Cogen by reject, split proj/inj by the Remark SP-c radical
criteria, proj/inj marked by construction). Cases and |L_I|: A₁: 2;
A₂: 8; A₃ linear: 56; A₃ sink: 64; A₃ source: 64; A₄ linear: 608;
k[x]/x²: 3; k[x]/x³: 4. All checks C1–C9 pass, including anti-exchange
(C3), Lemma SP (C5), Theorem D (C6), Theorem B (C7), and the
distributive⟺pointwise consistency (C8). The 2, 8, 56, 608 line
independently reproduces the median Genocchi count of pretorsion-partner
row 35 from first principles.

## Proposed ledger changes

- Create `threads/image-closed/LEDGER.md` with: imported-foundation row
  (pretorsion rows 34/44/35, row 44 annotated independently reproved:
  claude 2026-07-12); Lemma SP (+dual, + Remark SP-c) proved/agent,
  likely-known flag; Theorem D + corollaries proved/agent; point closures
  = matrix subquotients proved/agent; self-duality of L_I and
  R_I(A) = R_I(A^op) proved/agent; Theorem B proved/agent (with forced
  representation-finiteness); Lemma CG + Lemma N proved/agent; the
  independence package E1/E2/E3 proved/agent with census certification;
  census row verified-computationally with exact scope.
- Frontier: F1 distributivity characterization (main target); F2 rooted
  circuits/copoints/canonical joins; F3 R_I combinatorics (unimodality,
  palindromy, Sperner); F4 meet-semidistributivity characterization;
  literature tasks L1 (the class "every indec proj or inj"), L2 (exact
  CFY statement + Lemma SP priority), L3 (is L_I studied anywhere).
- Annotate pretorsion-partner row 44: independently reproved (claude
  2026-07-12, this thread).
