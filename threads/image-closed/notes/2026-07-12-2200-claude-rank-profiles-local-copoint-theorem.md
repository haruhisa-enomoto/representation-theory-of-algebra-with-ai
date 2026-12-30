Date: 2026-07-12 22:00 JST
Agent: claude
Type: proof

# Rank profiles of R_I and the local copoint theorem

Conventions as in the ledger; A representation-finite. New data and three
results: the corank-one coefficient of R_I, a convex-geometry
characterization of distributivity by copoint counts, and the main
result — Theorem F1 localizes: the number of copoints of L_I at a single
module x detects the F1 condition AT x. This opens the meet-side theory
(remaining half of F2). μ_I(x) denotes the number of copoints of the
convex geometry icl at x, i.e. maximal image-closed subcategories
avoiding x; equivalently (grading) meet-irreducibles of L_I whose unique
upper cover adds x.

## 1. Corank-one coefficient of R_I

**Proposition R1.** The coefficient of q^{n−1} in R_I(A;q)
(n = #ind A) equals #ind(proj) + #ind(inj) − #ind(proj ∩ inj).
Proof. Corank-one image-closed sets are ind A ∖ {x} for x extreme in the
full category, and sp(mod A) = projectives, si(mod A) = injectives
(Theorem D). ∎
(Census: e.g. D₄ gives 4 + 4 − 0 = 8; self-injective cyclic Nakayama
(3,3) gives 3 + 3 − 3 = 3; both match.) Dually the q¹-coefficient is the
number of "isolated" indecomposables (icl(x) = {x}, i.e. add x
image-closed).

## 2. Unimodality and palindromy data

All 19 census rank profiles are UNIMODAL. **Conjecture U: R_I(A;q) is
unimodal for every representation-finite A.** (Status: open;
verified-computationally on the 19 census algebras — hereditary A/D
cases, Nakayama linear/cyclic, loop-traps.) Palindromy holds in the
census exactly for the Boolean and chain cases; products of such give
further palindromic examples (profiles multiply), so palindromy is not
simply "Boolean or chain" — its characterization is open and F3 keeps
it. Note the contrast with L_Q: opposite-symmetry of R_I is free (row 6),
so unimodality/palindromy are where the content lives.

## 3. Copoint count = distributivity, in any finite convex geometry

**Lemma CP (general finite convex geometries; likely known —
Edelman–Jamison circle, literature task L4).** Each copoint at x is a
meet-irreducible with unique upper cover adding x, every point has at
least one copoint, and #MI = Σ_x μ(x) ≥ #points = #JI. TFAE:
(i) the geometry is distributive; (ii) μ ≡ 1; (iii) #MI = #JI.
Proof. A maximal closed set C avoiding x has every strictly larger
closed set containing x, so its covers all equal C ∪ cl-closure adding
x; by the cardinality grading C ⋖ C ∪ {x} is the unique cover: C is
meet-irreducible attached to x. Conversely a meet-irreducible's unique
cover adds a single point x and maximality among x-avoiders follows.
(i)⇒(ii): closed sets are downsets of ⪯, and E ∖ (up-set of x) is the
unique maximal downset avoiding x. (ii)⇒(i): if some rooted circuit
(S, r) has |S| ≥ 2, pick y ∈ S; then cl({y}) and cl(S ∖ y) are closed
sets avoiding r (minimality; and r ∈ cl(y) would make {y} a circuit
inside S, contradicting minimality of S as a circuit… precisely:
r ∉ cl(y) since ({y} ⊊ S and S minimal), r ∉ cl(S∖y) likewise), and no
single maximal x-avoider can contain both (it would contain S, hence
r ∈ cl(S)). So μ(r) ≥ 2. Hence μ ≡ 1 forces every circuit to have a
singleton stem, which gives pointwise decomposability and
distributivity. (iii)⟺(ii) from Σμ = #MI ≥ n. ∎

## 4. Theorem LOC: the local copoint theorem for L_I

For x ∈ ind A say "F1 holds at x" if x is projective, or injective, or
satisfies (G(x) ⊆ C(x) and x gen-prime) or (C(x) ⊆ G(x) and x
cogen-prime).

**Theorem LOC.** For representation-finite A and every x ∈ ind A:
μ_I(x) = 1 ⟺ F1 holds at x.
Hence Theorem F1 is the conjunction over x of "μ_I(x) = 1", and L_I is
distributive iff every indecomposable has a unique maximal image-closed
avoider.

Proof. (⇐) Let U be the union of all image-closed sets avoiding x; it
suffices to show h(U) avoids x (then icl(U) is the unique maximal
avoider). Suppose x ∈ h(U).
If x is projective, x ∈ Gen(add U) forces x ∈ U (split epi), absurd;
dually for injective.
If x is npi with G(x) ⊆ C(x) and gen-prime: gen-primeness yields y ∈ U
with x ∈ Gen y, then y ∈ G(x) ⊆ C(x) gives x ∈ icl(y); but y lies in
some image-closed C′ avoiding x, and icl(y) ⊆ C′ forces x ∈ C′ —
contradiction. The other disjunct is dual.
(⇒) Suppose F1 fails at x (so x is npi). The four constructions in the
proof of Theorem F1 produce a finite S with x ∈ h(S), x ∉ S, and
x ∉ icl(y) for every y ∈ S. Shrink S to a minimal such set; minimality
and |S| ≥ 2 persist (the no-single-icl property is inherited by
subsets). Pick y ∈ S. Both icl(y) and h(S ∖ y) avoid x (the first since
x ∉ icl(y); the second by minimality). Choose maximal image-closed
avoiders C₁ ⊇ icl(y) and C₂ ⊇ h(S ∖ y). If C₁ = C₂ =: C then S ⊆ C, so
x ∈ h(S) ⊆ C — absurd. So μ_I(x) ≥ 2. ∎

**Census check C11** confirms (#MI = n) ⟺ pointwise-decomposable and
μ ≥ 1 on all 19 cases; the per-point data matches Theorem LOC exactly:
all projectives/injectives and all locally-F1 npi's (e.g. S_v and M_ρ¹
in Λ₃) have μ = 1, while the violating modules have μ ≥ 2 (S₂ in linear
A₃: 2; the ¬gen-prime N₁ in Λ₃: 2; M[2,4] in A₄ sink3: 3; the D₄
modules X_ij: 3; the doubly-non-prime H in D₄: 6; the doubly-non-prime
M[1,4] in A₄ zigzag: 4).

## 5. Open: the μ_I-formula (new frontier F2′)

μ_I(x) is the L_I analogue of the L_Q copoint count μ(x) = #coatoms of
the trace-top semilattice Λ_x (June copoint theorem). A module-theoretic
formula for μ_I(x) ≥ 2 values is open; the data suggests it counts
"minimal violation directions" at x (crossings and prime-failure
covers). Copoint types (whether the maximal avoider C still avoids x
one-sidedly: x ∉ q(C) vs x ∉ s(C) vs both) are tabulated in the census
JSON as first structure: Boolean cases have no "both" copoints, chains
have only "both", hereditary cases at most one "both".

## Proposed ledger changes

- Add Proposition R1 (corank-one coefficient; q¹ = isolated count) —
  proved/agent.
- Add Conjecture U (unimodality of R_I) — open;
  verified-computationally, exact scope: the 19 census algebras.
- Add Lemma CP (distributive ⟺ μ ≡ 1 ⟺ #MI = #JI, general finite convex
  geometries; likely known — new literature task L4) — proved/agent.
- Add THEOREM LOC (local copoint theorem: μ_I(x) = 1 ⟺ F1 holds at x) —
  proved/agent; census C11 + per-point μ data on 19 cases.
- Frontier: F2-remaining refines to F2′ (module-theoretic μ_I formula;
  copoint types); F3 records Conjecture U and the palindromy question.
