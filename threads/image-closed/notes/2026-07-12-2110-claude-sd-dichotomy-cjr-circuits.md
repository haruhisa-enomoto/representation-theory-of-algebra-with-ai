Date: 2026-07-12 21:10 JST
Agent: claude
Type: proof

# Semidistributivity dichotomy, canonical joins, and circuit anatomy for L_I

Conventions as in the thread ledger; A representation-finite throughout
this note (the statements use the finite convex geometry h on ind A).

## 1. Verified imports from the general convex-geometry package

The archived two-geometries note
`archive/2026-07-11-structural-reset/agents/codex/2026-07-05-0600-cjr-sd-dichotomy.md`
(ledger rows 35, 37 there; independently verified in the Q10 audit
2026-07-11) proves three statements for ARBITRARY finite convex
geometries, not just L_Q. I re-checked all three proofs today; they are
correct and fully general:

- **Lemma SC (stem–cone):** no stem of a rooted circuit lies in the
  closure of the root. (I had independently re-derived the same
  anti-exchange argument before reading the archive; the proofs agree.)
- **Theorem CJR:** every closed set C has a canonical join
  representation with joinands the point closures of its extreme points.
- **Theorem SD:** meet-semidistributive ⟺ semidistributive ⟺
  distributive (⟺ no junction circuits).

The closed two-geometries ledger is not edited (its directive gates new
work); this note records the verification.

## 2. Consequences for L_I

**Theorem SD-I.** For representation-finite A, TFAE: L_I(A) is
meet-semidistributive; semidistributive; distributive; the Theorem F1
condition holds (every npi indecomposable has nested cones with matching
primeness). Consequently Theorem F1 (note `2026-07-12-2015`) also
characterizes meet- and full semidistributivity of L_I, and frontier F4
closes with F1. The certified equioriented-A₃ meet-SD failure
(pretorsion-partner row 44) is the crossing junction ({M[2,3], M[1,2]},
S₂) seen through Theorem SD. ∎ (Import + Theorem F1.)

**Theorem CJR-I.** For image-closed C, the canonical join representation
in L_I(A) is
  C = ⋁ { icl(x) : x ∈ sp(C) ∪ si(C) },
i.e. the canonical joinands of an image-closed subcategory are the
matrix-subquotient cones of its split projectives and split injectives.
∎ (Theorem CJR import + Theorem D: ex(C) = sp(C) ∪ si(C).)
This is the L_I analogue of "canonical joinands of a quotient-closed
class = Fac-cones of its split projectives" (two-geometries row 35). Via
the CJC import, the canonical join complex of L_I(A) is the independence
complex of icl.

## 3. Circuit anatomy

**Proposition CA.** Let (S, X) be a rooted circuit of icl (S ⊆ ind A
minimal with X ∈ h(S), X ∉ S). Then:
(a) X is npi (Lemma E of the F1 note);
(b) S = S_g ∪ S_c with X ∈ Gen(add S_g), X ∈ Cogen(add S_c),
    |S_g| ≤ ℓ(top X) and |S_c| ≤ ℓ(soc X);
(c) hence |S| ≤ ℓ(top X) + ℓ(soc X).

Proof of (b): from X ∈ Gen(add S), build S_g greedily: adding one y at a
time, each step strictly enlarges the covered submodule
(Σ tr_y(X) + rad X)/rad X of top X, so at most ℓ(top X) steps reach the
top and Nakayama's lemma gives X ∈ Gen(add S_g). Dually S_c. Minimality
of S forces S = S_g ∪ S_c. ∎

**Corollary CA.1.** The Carathéodory number of the convex geometry icl
(= max(1, maximum circuit stem size), by the invariants theorem
two-geometries row 33) satisfies
  Carathéodory(L_I(A)) ≤ max_{X npi} (ℓ(top X) + ℓ(soc X)),
and for algebras all of whose indecomposables have simple top and simple
socle (e.g. Nakayama): Carathéodory(L_I) ≤ 2, with value 1 iff L_I is
distributive and 2 otherwise (a crossing pair is a 2-stem circuit; no
junctions ⟺ distributive).

**Remark.** In the simple-top-socle case the circuits are completely
described: singleton-stem circuits ({M}, X) are exactly the strict
dominances X ∈ icl(M), and 2-stem circuits ({M, N}, X) are exactly the
crossings M ∈ G(X)∖C(X), N ∈ C(X)∖G(X). Theorem F1 then reads: the
geometry is a downset geometry iff there are no crossings.

## Proposed ledger changes

- Add Theorem SD-I (meet-SD ⟺ SD ⟺ distributive for L_I; F4 closes into
  F1) — proved/agent via verified general-CG import + Theorem F1.
- Add Theorem CJR-I (canonical joinands = icl-cones of split
  projectives and split injectives; CJC = independence complex) —
  proved/agent via verified import + Theorem D.
- Add Proposition CA + Corollary CA.1 (circuit anatomy; Carathéodory
  bound; complete circuit description in the simple-top-socle case) —
  proved/agent.
- Mark frontier F4 resolved (subsumed by F1 via Theorem SD-I).
