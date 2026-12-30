Date: 2026-07-12 23:10 JST
Agent: claude
Type: proof

# Congruence dichotomy for L_I; CFY source check; Sperner conjecture; BH refuted

Wave-3 package: two theorem-level imports, the exact CFY source check
(task L2), and two decisive data outcomes — the bottom-heavy analogue for
L_I is REFUTED by the loop-trap, while the Sperner property holds in
every case where the width could be computed exactly.

## 1. Theorem CON-I: the congruence dichotomy

The archived two-geometries Boolean-dichotomy theorem
(`archive/2026-07-11-structural-reset/agents/codex/2026-07-05-0200-updegree-boolean-dichotomy.md`,
ledger row 31 there, Q10-audited) is stated and proved for arbitrary
finite convex geometries: Con(L) is Boolean ⟺ L distributive ⟺ no
junction circuits; every junction forces. My verification: the statement,
frame, and Lemma 2 (cone-minimal stem — which uses self-extremality of
point cones, my Corollary AX.1, to get m ∉ cl(R_m)) re-verified in full;
Lemma 1 (launchpad descent) verified at structural level, relying on the
memo-139 forcing calculus covered by the Q10 audit.

**Theorem CON-I.** For representation-finite A: Con(L_I(A)) is Boolean ⟺
L_I(A) is distributive ⟺ the Theorem F1 condition. So the congruence
lattice of L_I is a perfect detector of cone crossings and primeness
failures. ∎ (Import + Theorem F1.)

Also imported (same note, general CG): the per-label edge balance — for
each M ∈ ind A, C ↦ C ∪ {M} bijects {C : C ∪ M closed, M ∉ C} with
{D : M ∈ ex(D)}; at the extremes, updeg(∅) = #{isolated indecomposables}
(the q¹-coefficient) and downdeg(ind A) = #(proj ∪ inj) (Proposition R1).

**Remark (κ).** Theorem LOC says exactly: the κ-map value at the
join-irreducible icl(x) (the unique maximal lattice element m with
m ∧ icl(x) = icl(x)∖x, when it exists) is defined iff F1 holds at x. In
meet-semidistributive lattices κ is total; for L_I, LOC quantifies the
failure pointwise.

## 2. Literature task L2 resolved: the exact CFY statement

CFY = Campanini–Fedele–Yıldırım, *Lattices of pretorsion classes*
(`references/items/papers/campanini-fedele-yildirim-lattices-of-pretorsion-classes/source/CampaniniFedeleYildirim.tex`).
Their L_t(A) = pretorsion classes = subcategories closed under quotients
and (existing) coproducts = this repo's L_Q(A). Exact statements checked:

- Theorem `thm_distributive-characterisation` + Proposition
  `prop_iff_unique_max` (tex lines ≈155–165, 659, 1249–1258): for a
  finite-dimensional k-algebra A, L_t(A) is distributive ⟺
  add(T₁ ∪ T₂) = gen(T₁ ∪ T₂) for all pretorsion classes ⟺ every
  indecomposable has a unique maximal submodule (= simple top). No
  representation-finiteness. This matches the owner's quoted statement;
  ledger row 13 (F1.3) upgrades: the CFY half is now proved/literature.
- Their Remark (≈line 1372) is precisely "simple top ⟹ gen-prime" (image
  of a non-epi component lands in the radical).
- Theorem `thm_classification_distributive` (≈171–177): full bound-quiver
  classification — L_t(kQ/I) distributive ⟺ every vertex has ≤ 1
  in-arrow and ≤ 2 out-arrows, and at a vertex with in-arrow α and
  out-arrows β, γ, αβ ∈ I or αγ ∈ I. They note all such algebras are
  representation-finite (their `remark_distributive_finite`).
- Their converse (distributive ⟹ unique max submodule) goes THROUGH the
  quiver classification; my lattice-theoretic route (L_Q distributive ⟺
  all non-projectives gen-prime, F1.3) is an independent proof path, and
  the equivalence [all non-projectives gen-prime ⟺ all tops simple] is
  now fully proved by combining the two.
- Prior coverage: their paper contains nothing on image-closed
  subcategories or L_I (grep + skim); L3 unaffected.

Two CFY-parallel items for this thread:
(a) **F1b′ refined target:** a bound-quiver classification of L_I(A)
    distributive, in the style of their `thm_classification_distributive`
    (constraints so far: Lemma S loop-trapping, Lemma M peaks, Theorem H,
    the Λ₂/Λ₃ dichotomy at nilpotency 2 vs 3).
(b) **Conjecture RF:** L_I(A) distributive ⟹ A representation-finite
    (the L_I analogue of their finiteness remark). Open; Theorem B proves
    it for the Boolean case, and Theorem H handles hereditary.

## 3. BH-I refuted: L_I is not bottom-heavy

R_I(Λ₂; q) = (1 + q)²(1 + q + 2q² + q³) has profile [1, 3, 5, 6, 4, 1]:
a₂ = 5 < 6 = a₃. So the bottom-heavy law (a_k ≥ a_{n−k}), conjectured
for L_Q in the bh-campaign, FAILS for L_I — already on a distributive,
20-element example. Structurally this is transparent: distributive L_I =
downset lattices of the dominance poset ⪯, and Λ₂'s V-shaped ⪯ (one
module dominated by two incomparable ones) is top-heavy. Λ₃ fails too
([1,3,5,8,10,8,4,1], a₃ = 8 < 10 = a₄). All 19 other census cases —
including all hereditary and Nakayama ones — ARE bottom-heavy;
whether BH holds for hereditary L_I stays as a data-question (BH-I′).
Certificates: `experiments/image-closed/li_sperner_bh_probe.py` +
paired data/results (reads the census closed-set masks).

## 4. Conjecture S-I: the Sperner property

For all 16 census cases with |L_I| ≤ 800 the width of L_I (computed
EXACTLY via Dilworth: minimum chain cover = |L| − maximum bipartite
matching on strict inclusions) equals the maximum rank size — including
the non-bottom-heavy loop-traps and all non-distributive cases.
**Conjecture S-I: L_I(A) is Sperner for every representation-finite A.**
Cautionary note: finite distributive lattices in general need NOT be
Sperner, so S-I implicitly asserts that the dominance posets (ind A, ⪯)
realizable by algebras are special; a refutation strategy is to realize
a poset P with non-Sperner downset lattice as a ⪯-poset (realizability
of ⪯-posets is itself a new open question). Strong-Sperner untested
(k-family machinery not built). This connects to the wide-sperner circle
(strongly Sperner for wide subcategory posets) — same phenomenology, new
lattice.

## 5. Conjecture U strengthened; A₅ anchors

Census v4 adds A₅ linear and A₅ zigzag in light mode (heavy checks C5/C6
skipped there; all structural checks pass): |L_I(A₅ linear)| = 9440 =
median Genocchi A005439(6), reproducing pretorsion-partner row 35's
anchor at n = 5 from first principles; |L_I(A₅ zigzag)| = 18752 (new).
Both profiles unimodal: **Conjecture U now stands at 21/21**, up to
lattices of size 18752.

## Proposed ledger changes

- Add Theorem CON-I + per-label balance + κ-remark — proved/agent (via
  verified general-CG import + F1/LOC).
- Row 13 update: F1.3's CFY half → proved/literature (exact source
  check, file + line ranges above); add CFY's quiver classification and
  finiteness remark as literature context; record Conjecture RF (open).
- Add: BH-I REFUTED for L_I (loop-trap certificate; profile computation
  exact); BH-I′ (hereditary case) open data-question.
- Add: Conjecture S-I (Sperner; 16/16 exact-width cases) — open, with
  the realizability caveat; new probe artifacts.
- Update census row to v4 (21 cases; A₅ anchors; light-mode scope note;
  closed-mask emission; machinery promoted to
  `lib/python/subcat/gf2rep.py` with tests).
- Frontier F1b′ refined to the bound-quiver classification target;
  new open rows: Conjecture RF, realizability of dominance posets.
