Date: 2026-10-04T19:15:26+09:00
Agent: Claude Code (Claude Opus 5.5), lead; six isolated checker subagents
Status: check record; the repairs remain proved/agent and are not owner-checked

# Independent check of the proof-audit repair arguments

This note checks the
[repair note](2026-10-04-185511-complete-proof-audit-repairs.md).
That note claims to give complete, paper-ready arguments for 26 findings of the
[full proof audit](2026-10-04-171640-full-paper-proof-audit.md), whose
dispositions are in the
[audit assessment](2026-10-04-180119-audit-of-the-full-paper-proof-audit.md).

## Method

Six fresh checkers, RC1–RC6, each took a block of sections:

| Checker | Sections | Findings |
|---|---|---|
| RC1 | 1–4 | PA5-1, PA6-1, PA6-2, PA6-3 |
| RC2 | 5–8 | PA4-2, PA7-1, PA7-2, PA3-1 |
| RC3 | 9–11 | PA8-7, PA9-1, PA9-2 |
| RC4 | 12–14 | PA10-1, PA10-2, PA10-6 |
| RC5 | 15–19 | PA2-2, PA4-1, PA6-8, PA1-6, PA7-5 |
| RC6 | 20–26 | PA1-2, PA3-3, PA4-3, PA4-4, PA6-4, PA6-7, PA5-3 |

Each checker could read only:
- the repair note;
- the frozen reading copy of `b72bcb5b6` (hash verified) and its line map;
- the audit records and the raw audit reports.

For each section they checked five things: correctness, self-sufficiency
(exact statements only, no proof interiors), closure of the finding, placement
and circularity, and silent statement changes. Computational checks were run
where useful:
- RC2: idempotent lifting over Q and F₂.
- RC3:
  - 55 odd-quotient cokernels;
  - 13 retained models over ℤ/4, each giving exactly ℤ/2;
  - trace modules over ℤ/4;
  - the line and Dₙ recurrences, checked for N ≤ 20.
- RC6: rank of U(T), including the corrected PA2-1 witness with γ: s→z.

The raw reports are in
`.research-scratch/multiplicative-bases-via-deformations/repair-check/report-RC*.md`
(745 lines). They are scratch.

## Result

**No repair argument is mathematically wrong.** No section was judged INVALID,
and no theorem statement changes. The two FLAWED verdicts are about
integration, not mathematics.

- **VALID:** PA5-1, PA7-1, PA7-5, PA1-2, PA5-3.
- **VALID-MINOR:** PA6-1, PA6-2, PA6-3, PA4-2, PA7-2, PA3-1, PA8-7, PA9-1,
  PA10-1, PA10-2, PA10-6, PA2-2, PA4-1, PA6-8, PA1-6, PA3-3, PA4-4, PA6-4,
  PA6-7.
- **FLAWED (integration only):**
  - **PA4-3.** The proposed proof paragraph would replace a sentence inside the
    *statement* of Lemma `integer-weight-lifting` (flat 2261–2263). Place it at
    the start of that lemma's proof, give "this weight" a referent, and point
    the kernel step (source line 184) to it.
  - **PA9-2.** The replacement drops the sentence that labels the Dₙ vertices
    a, b, 1, …, N, while the new text still uses those labels. It also deletes
    `\begin{proof}` and "Now apply". Keep the labelling sentence, and replace
    only source 149 to "…permutation matrix of ν." on 183.

## Required fixes before integration

1. **Placement by phrase, not by line range.** Many line ranges in the repair
   note, copied from the audits' loose locators, would delete or misplace text
   if followed literally:
   - PA3-3, PA4-4, PA6-4 (use 257–268), PA6-7, PA8-7 (use 483–501), PA9-1 (use
     355–397);
   - PA10-1 (use 697–731);
   - PA10-2: the derivation of le = 0 at 442–446 must be kept, and the
     conclusion at 390;
   - PA10-6: 119–123, 244–248, 338–343, 348–350, 537–547;
   - PA7-2: keep `\end{proof}`;
   - PA3-1: replace through "taken over S."

   Each checker gives the correct anchor. Integrate by first and last phrase.
2. **Missing justifications of one line or less:**
   - **PA4-2.** Say why the root is fixed by ρ: residual components are D or E,
     and automorphisms fix the trivalent vertex; the original proof has the
     same gap. Also give the free-homotopy step from the cover to the basis
     element, define "character of a closed walk", and add citations to
     `lifted-projective-evaluation` and `ray-degree`.
   - **PA6-8.** Say that negative-degree Hom vanishing over ℤ/4 follows from
     `fixed-integral-companion`(1) and E₄/2E₄ = 𝒞^{(2)}.
   - **PA6-4.** Justify dimension ≥ 2 before applying `generating-paths`.
   - **PA4-1.** State that the arrow lifts are homogeneous, and that the error
     is ε times an original map.
   - **PA9-1.** Gauge rescaling gives an isomorphic cokernel; state what the
     projection does to mesh terms.
   - **PA8-7.** Cite `periodic-scalar-gauges`(2).
   - **PA1-6.** Say that each component of Γ_A is the AR quiver of a connected
     block, and add the forward pointer at the definition of standardness.
   - **PA2-2.** Name the covering functor that matches products, and mark the
     forward reference to `homogeneous-projection`.
3. **Local notation and order:**
   - PA10-1: rename x, f, a in the ideal paragraph, and replace "displayed
     table".
   - PA6-1, PA6-2, PA6-3: small reorderings, and pa being of type L.
   - PA4-4: restate the hypotheses on T.
   - `primitive-action-generation`: cite `endpoint-chains`(3) and the Setting.

## Conclusion

The repair note supplies correct arguments for all 26 findings, subject to the
integration fixes above. Combined with the earlier checks:
- the original audit;
- the audit assessment;
- the FR-10 gap check;
- the mesh-coefficient note;

no mathematical gap remains known in the paper. The work left is integration:
- applying these arguments together with the separate literal corrections
  (kernel count, brick referent, family reference, primitivity sentence, C₂,
  and so on);
- the usual build, vocabulary and fresh-review gates;
- a bounded check of the integrated text, since placement errors are the main
  risk.
