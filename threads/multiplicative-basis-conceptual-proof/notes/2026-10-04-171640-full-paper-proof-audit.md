Date: 2026-10-04T17:16:40+09:00
Agent: Claude Code (Claude Opus 5.5), lead; ten isolated auditor subagents
Status: audit record; the paper's results remain proved/agent and are not owner-checked

# Full proof audit of the conceptual multiplicative-basis paper

## Scope and method

The owner asked for a mathematical correctness audit of the whole manuscript,
judging the paper alone: no false statements, no missing arguments, and no step
too compressed for an expert to verify. Repository research notes were not to
be used to fill gaps.

- **Frozen input.** `paper/multiplicative-bases-via-deformations` at commit
  `b72bcb5b6`, flattened in reading order to 6914 lines. Reading-copy SHA-256:
  `12916153ac50eeabcb803e6549b554af84a61b499bef76bd63ba9248782d221d`.
- **Auditors.** Ten fresh subagents, PA1 to PA10, each assigned one range. Each
  could read the whole paper for definitions and statements, but nothing else in
  the repository and no cited source. Each had to verify every step, recompute
  finite calculations, and treat any step that held only by an argument absent
  from the paper as a finding.
- **Ranges.** PA1 covers the introduction and §2. PA2 covers §3–4. PA3 covers
  §5–6. PA4 covers §7. PA5 covers §8. PA6 covers §9–10. PA7 covers §11–12 and
  the global logic. PA8 covers Appendix A, PA9 Appendix B, and PA10 Appendix C.
- **Lead checks.** I checked the most consequential findings directly against
  the paper (PA4-1, PA2-1, PA4-6).
- **Reports.** The raw reports are in
  `.research-scratch/multiplicative-bases-via-deformations/proof-audit-1/report-PA*.md`
  (1423 lines). Scratch computations are in the `work-PA*` directories beside
  them. Both are scratch, not permanent evidence. This note records every finding.
- **Locators.** "Flat" means a line of the reading copy. The source locator is
  the file and line from the reading copy's map.

## Verdict

**All ten ranges: `SOUND`.** No auditor found an ERROR or a GAP. Every finding
is COMPRESSED (correct, but the expert must do real unstated work) or MINOR. The
auditors repaired each from the paper's own content.

Global logic (PA7, confirmed by PA4, PA5, PA6, PA10):
- The proof outside characteristic two uses only Part I and Appendix A, with no
  induction.
- In characteristic two, the dimension induction uses its hypothesis only at
  Lemma `centralizer-ray-algebra` (on B_χ) and at Appendix C Step 4 (on
  A' = A₀/𝔞). Both are strictly smaller algebras over the same field.
- No circular dependence was found anywhere.

**So the paper has no mathematical gap that the auditors could find. It is not
yet written to the "verifiable without reconstruction" standard.** About twenty
compressed steps and several wrong sentences or references should be repaired
before submission.

## Computational cross-checks by the auditors

- **PA8, Appendix A.** Recomputed every word identity, trace relation and matrix
  identity. Ran a direct cokernel computation of D_m on all 792 rooted periodic
  models (22 tree and automorphism pairs, periods 1–9, p = 2, 3, 5, 7) and all 80
  odd quotients of A_{2n} (n ≤ 4). Away from characteristic two, the nonzero
  cokernels are exactly the E₆, E₇ and E₈ cases that the appendix excludes by the
  brick hypothesis.
- **PA9, Appendix B.** Recomputed R₅ over F₂ (a 60-word basis), all trace tables,
  the D_n trace bounds (N ≤ 13), and the folding matrices (N ≤ 15). Ran direct
  cokernels over F₂ on D, E, A and odd-A quotients:
  - every brick-compatible case has exactly one line, in degree 2s+2;
  - every other nonzero case is brick-excluded;
  - over ℤ/4 the cokernel is ℤ/2 in nine retained cases.
  E₇ with s = 7 and E₈ with s = 7, 13 were not run over ℤ/4. They rest on Lemma
  `e78-traces`, which PA8 checked.
- **PA3, §5.** Confirmed Prop. `periodic-localization` numerically on 18 quivers
  and 34 Nakayama series, over three fields. Nonzero cokernels occurred, so the
  test was not vacuous.
- **Other computations.**
  - PA5 recomputed all N, D, F counts and the retraction checks of §8.
  - PA10 recomputed all trees, factorization lists and exponent and deficit
    tables of Appendix C.
  - PA4 checked rank W(P) = n−1+rank G on small cases.
  - PA7 checked Example `zero-product-fibre`.
  - PA6 ran a Smith-normal-form check of G_χ and the Bockstein representative.
  - PA1 recomputed Example `dual-number-filtration`.

## Findings that state something false or point to the wrong place

These are MINOR, because no conclusion depends on the wrong wording, but each
sentence should be changed.

| ID | Flat (source) | Problem |
|---|---|---|
| PA2-1 | 1456 (`scalar-normalization.tex`:287) | Lemma `source-basis-extension` says the kernel has one copy of k* for each component of the support of rad T(s,−). The proof gives one copy per component of the poset R obtained after quotienting by ann M. Counterexample: k(s→y→z) with αβ = 0. Only "a product of copies" is used later. Lead-checked. |
| PA3-2 | 1829 (`mesh-deformations.tex`:233) | "For E = ind(mod A), Lemma `deletion-brick` gives the brick hypothesis": the hypothesis concerns object quotients of 𝒞. The correct justification is at 1763–1765, via mod A₀. |
| PA1-1 | 202–205 (`main.tex`) | The introduction attributes add k(Γ_A) ≃ mod A₀ to Cor. `graded-standard-form`, which states mod kP. Γ_{A₀} ≅ Γ_A is never proved in the body; it is routine. |
| PA7-3 | 4740 (`deformation-refinements.tex`:309) | "the associative family of Proposition `family-criterion`": that proposition assumes a family and does not construct one. The family meant is (eq:selected-binary-family). |
| PA7-4 | 4734 (`deformation-refinements.tex`:303) | "Integral primitivity permits rescaling … but not for this polynomial assertion": false on the natural reading, since the integer-basis property implies rational independence. (Also SE-10.) |
| PA9-3 | 5991 (`characteristic-two-mesh-calculations.tex`:342) | "C₂" is undefined; it means 𝒞^{(2)}. |
| PA3-4 | 1884–1889 (`positive-deformations.tex`:34) | Points to the form ℤΔ/⟨τ^sρ⟩ "of Proposition `periodic-tree-model`", but that form appears only inside its proof, for rooted trees. |
| PA4-5 | 2166 (`weights-and-parameters.tex`:57) | Prop. `integral-ray-weights` needs A connected (fails for k × k). It also needs G finitely generated. |
| PA10-4 | 6511 (`local-ray-restrictions.tex`:462) | "primitive generator" at y has weight 3χ, so it is not primitive. It should say "radical generator". |
| PA10-5 | 6629 (`local-ray-restrictions.tex`:580) | "f is two-sided" is also asserted when x = z, where f is an identity and has no type. |
| PA10-3 | 6078 (`local-ray-restrictions.tex`:29) | "In particular" is a non sequitur. The real reason is the endpoint chain and positivity of χ, as given at 6232. |
| PA2-5 | 1196 (`scalar-normalization.tex`:27) | Triangles of K are attached "for each arrow"; it should say "for each arrow into a nonprojective vertex". |
| PA2-6 | 954 (`projective-rays.tex`:87) | "basis construction below has the same scope" would be false if read as the §4 construction. It should name Cor. `ray-transversal`. |
| PA4-6 | 2454 (`characteristic-two-construction.tex`:33) | "terms … vanish": they have degree > q. The text says "in degree q", so this is defensible; clarify. Lead-checked. |
| PA8-6 | 5223 (`periodic-mesh-calculations.tex`:436) | Re-rooting the reflected A_{2n−1} model at an endpoint needs an orientation change of Π. Repair: argue with the middle-rooted star. |
| PA8-7 | 5280 (`periodic-mesh-calculations.tex`:493) | "loop arrow": ε_j is a loop only when r = 1. |

## COMPRESSED steps to repair

Each is correct as far as the auditors could check and is repairable from the
paper itself. The repair sketches are in the raw reports.

**Part I and §§2–6**
- **PA1-2.** Prop. `projective-evaluation` (flat 640–691, 801–816). The four-term
  resolution must have cokernel exactly the simple L_X. Supply: the image is the
  positive-degree part, by (eq:right-radical-surjection).
- **PA3-1.** Prop. `positive-module-lifting` (2043–2056). Needs lifted
  orthogonal idempotents and an S-bimodule (Peirce) splitting so that the
  cochains are S-relative. It is also needed for uniqueness against arbitrary
  filtered lifts.
- **PA3-3.** Lemma `positive-ext-vanishing` (1963–1970). Needs the almost split
  sequence of M_i in mod A₀ to be the evaluated mesh sequence.
- **PA2-2.** §4 (1307–1312, 1372, 1494, 1521). The identification of ℒ with the
  graded covering category of A₀ is never stated. The finiteness properties of
  the exhaustion stages and of restriction are also left implicit. Counted
  MINOR by PA2, but it carries weight.

**§7 (PA4)**
- **PA4-1.** Prop. `hochschild-mesh-restriction` (2386–2421). Ψ is never shown to
  be linear: the proof shows only Ψ[μ] = 0 ⇒ [μ] = 0. Linearity is needed for
  dim HH²_{χ_i} = 1. Also unstated:
  - the square-zero lifting over k[ε], which is cited from a field-level
    proposition;
  - homogeneity of z_v in degree and weight.

  Repair: first-order lifting data add, or use linear sections of the bar
  coboundaries, as at flat 4754. Lead-checked.
- **PA4-2.** Prop. `primitive-parameter-characters` (2331–2349). Uses a free
  basis containing one generator per periodic component, which comes from the
  *proof* of Lemma `mesh-walk-free`, not its statement. The identification of χ_i
  with that generator in L is also not written out.
- **PA4-3.** Lemma `integer-weight-lifting` (2261–2263). Well-definedness on
  rays needs mesh relations to be weight-homogeneous and the corners to be at
  most one-dimensional.
- **PA4-4.** Prop. `integral-ray-weights` (2178–2200). Uses an additive version of
  Lemma `source-basis-extension`, which is stated only for k*-valued weights. The
  coinvariant identification is also compressed.

**§§8–10 (PA5, PA6)**
- **PA5-1.** Lemma `primitive-cyclic-corners`(3) (3282–3288). "Disjoint or equal"
  needs transitivity of the return-partner relation, which is not shown.
- **PA6-1.** Theorem `integral-partial-lifting`, Case 1 (3777–3789). The case
  split for local inputs, supporting or not, is left entirely to the reader.
- **PA6-2.** Lemma `one-sided-path-coefficients` (3631–3651). Three facts about
  replaced segments are unstated.
- **PA6-3.** The same theorem's final isomorphism (3852–3858). The map T → G_χ is
  never specified on X_a and Y_b.

**§§11–12 (PA7)**
- **PA7-1.** Cor. `positive-deformation-completeness` (4466–4471). The global
  dimension bound passing through the filtration needs strictness and exactness
  of gr.
- **PA7-2.** Prop. `polynomial-mesh-comparison` (4752–4770). Field-level lifting
  and normal-form results are used over K = k[t_i] without proof; the freeness of
  the Hom modules is implicit.
- **PA7-6.** Prop. `full-hochschild-comparison` (4659–4667). The corner
  modules are the selected lifts, and the corner cocycle is homogeneous. Both
  are routine and unstated.

**Appendices (PA9, PA10)**
- **PA9-1.** Lemma `integral-mesh-cokernels` (6000–6046). Appendix A lemmas,
  stated over a field, are used over ℤ/4. This includes the sign-free rotation,
  which is essential here: a sign would give ℤ/4 instead of ℤ/2. The
  identifications of reductions mod 2 and the extension to k are also unstated.
- **PA9-2.** Lemma `d-top-paths` (5797–5835). The closed formula for V_d and the
  folding identities are asserted. Checked numerically for N ≤ 15.
- **PA10-1.** Appendix C Step 4, the cubic quotient (6744–6780). Five
  verifications are left to the reader, including that A' satisfies the Setting
  (positivity of χ', also noted by PA5-7) and that the needed elements survive in A'.
- **PA10-2.** Three places in Appendix C (6440, 6491, 6583) infer generation at
  both endpoints, or return partnership, without the intermediate step.

## Other MINOR items

These are recorded in the raw reports: PA1-3 to PA1-6, PA2-3, PA2-4, PA3-5,
PA4-7, PA5-2 to PA5-7, PA6-4 to PA6-10, PA7-5, PA8-1 to PA8-5, PA8-8, PA9-4 and
PA10-6. They are unstated routine checks, notation clashes, a typo, and missing
statements of standing hypotheses. Examples: kQ basic in Theorem
`final-standardness`(3); χ_i positive and primitive where Theorem
`integral-partial-lifting` is applied.

## Relation to earlier checks

- **PA1-6.** PA1 notes that the paper's k(Γ_A) uses coefficients from A, and that
  the paper never says this agrees with the unit-coefficient mesh category. The
  2026-10-04 note
  [mesh-coefficients-normalize-to-one](2026-10-04-090945-mesh-coefficients-normalize-to-one.md)
  proves the agreement, but the paper does not contain that argument. To meet the
  "paper alone" standard, add its one-sentence consequence of Lemma
  `mesh-walk-free`.
- **FR-10.** The two Appendix A signs flagged by the FR-9 reader were checked
  again. PA8 confirms the rotation sign. The reflected A_{2n−1} argument holds;
  PA8-6 proposes a cleaner route.

## Recurring causes

1. A lemma is stated over a field, or for k*-valued weights, and then used over
   k[ε], ℤ/4, k[t_i] or ℤ with "the same argument" (PA4-1, PA4-4, PA7-2, PA9-1).
2. A fact is taken from inside an earlier proof rather than from a statement
   (PA4-2, PA2-2).
3. The standing hypotheses of a Setting or a cited result are not re-verified at
   the point of use: connectedness, basicness, positivity or primitivity of a
   character (PA4-5, PA5-7, PA6-5, PA7-5, PA10-1).
4. A wrong or loose referent, citation or term (the false-statement table above).
