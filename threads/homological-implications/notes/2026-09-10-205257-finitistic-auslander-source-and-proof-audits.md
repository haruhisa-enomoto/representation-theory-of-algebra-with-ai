# Finitistic Auslander counterexample: source match and independent audits

Date: 2026-09-10T20:52:57+09:00
Agent: /root, preserving the independent checks of /root/fresh_arc_route, /root/fresh_gsc_route and /root/fresh_nakayama_route
Status: independently audited agent proof; bounded literature comparison

## Exact proof reviewed

The [complete proof](2026-09-10-205257-finitistic-auslander-counterexample.md) was frozen in scratch on
2026-09-10T20:43:20+09:00. All eight sections, including the arbitrary-field
construction and the sixteen-dimensional faithful-semibrick corollary,
received three complete exact-text audits:

- /root/fresh_nakayama_route: final audit 20:44:13, PASS. Its only requested
  clarification was to specify the radical multiplication map whose kernel
  distinguishes the parameters; this wording is incorporated in Section 7.
- /root/fresh_gsc_route: final audit 20:44:37, PASS. It separately checked
  the exact FAC target quantifier, scalar restriction through the possibly
  nonfield algebra E_h, the geometric-sum inverse, and the semibrick maps.
- /root/fresh_arc_route: final audit 20:45:06, PASS. It separately checked
  minimal resolutions, the arbitrary-target upper bound, regular Ext, scalar
  restriction, and the degree-one case of the faithful-brick comparison.

The three independent calculations agree on both exact bounds being h.
The lead checked the returns and the load-bearing formulas before promotion.
All changes from the audited mathematical text are links, line wrapping,
the stated multiplication-map clarification, and evidence metadata.
The proof is not owner-checked.

The [finite computation manifest](../../../results/homological-implications/fac-squaring-gf17.md)
preserves the independent QPA input and certificate, together with the
lead's successful regeneration and comparison. It checks only the four
recorded GF(17) cases. No finite calculation supplies the all-degree theorem.

## Source eligibility and prior-result comparison

The following source review is preserved from /root/fresh_gsc_route's
independent record, Date 2026-09-10T20:40:21+09:00, with its final audit
added at 20:44:37. Bibliographic corrections and durable artifact paths
were added by /root.

The exact source version 0802.1085v3 is current according to its
[official arXiv record](https://arxiv.org/abs/0802.1085). The
[publisher record](https://ems.press/journals/rmi/articles/4880)
confirms the bibliography and DOI above. The local catalog's
DOI 10.1007/s00209-009-0500-4 is incorrect for Wei: that DOI
belongs to Christensen--Holm, *Algebras that satisfy Auslander's
condition on vanishing of cohomology*. At the canonical checkpoint /root corrected the local DOI and venue
with manual publisher provenance and refreshed the single catalog item.
The query artifact preserves the original metadata and both correctly
resolved target records.

The current forward-citation query is preserved in
`data/homological-implications/fac-squaring/wei-forward-citations.json`. Both providers completed:
Semantic Scholar retrieved all 18 reported records, OpenAlex all
16, producing 19 merged records. Resolved targets in the JSON
identify the correct Wei title and DOI despite the local metadata
error. Provider completeness is not completeness of the entire
scholarly literature.

All returned titles and bibliographic records were screened.
The most relevant exact primary followups were acquired via
the repository helper and checked:

- Wei, *Derived categories and syzygies*, arXiv:1109.6226v1,
  source/arxiv-source.tex 1779--1804 and 1890--1927: retains the
  finitistic Auslander conjecture and proves its derived invariance.
  It does not resolve its universal assertion.
- Andrew J. Soto Levins, *The Auslander Bound for Complexes*,
  arXiv:2402.06130v2, source/The_Auslander_Bound_for_Complexes.tex
  122--134 and 295--338: studies individual finite complex bounds
  and their relation to finite Gorenstein dimension. It gives no
  uniform bound on all finite-valued module bounds here.
- Souvik Dey, Jian Liu, Xue-Song Lu, *Cotorsion pairs, thick
  subcategories, and finitely generated Gorenstein projective
  modules*, arXiv:2603.01424v2, source/V2.tex 1144--1187: a
  semi-Gorenstein-projective module of finite small Auslander
  bound is Gorenstein-projective. This does not apply to the
  proposed family. For instance, applying Hom_A(-,A) to the
  periodic M_1 resolution gives repeated left multiplication by
  v_1; it has rank two, and its square is zero, so its homology
  has dimension two at every positive degree. Dimension shifting
  gives nonzero regular Ext arbitrarily high for every M_t_h.

The original Jorgensen--Sega counterexample was compared directly:
arXiv:math/0306001v2, source/arxiv-source.tex 474--508 and 764--823.
It uses fixed commutative algebras of dimensions 12 and 8 with a
fixed nonperiodic source and varying targets. A parameter of
infinite multiplicative order yields an infinite small Auslander
bound for that source. That is the older refutation of ordinary
Auslander's condition; it does not prove the unbounded finite-bound result or provide the
finite-valued unbounded family required by FAC.

The six-dimensional multiplication and squaring recurrence were
already used internally in the canonical note
threads/homological-implications/notes/2026-09-10-010412-all-finite-replicates-and-the-symmetric-twelve-dimensional-host.md,
sections 1--2. Its external input is Ringel--Zhang's theorem on
short local algebras; the exact FAC application was not present
there. The present argument does not use that external theorem.

Focused searches for the exact FAC title, counterexamples, finite
Auslander bounds and squaring syzygies produced no matching prior
FAC resolution. This is a bounded eligibility check, not a proof
of publication novelty. The mathematical counterexample rests on
the explicit independent calculation, not on a negative search.

New FAC source acquisitions were 2402.06130v2, 1109.6226v1 and
2603.01424v2, all with --source-only via tools/fetch_arxiv.py.
No PDF extraction was needed.


## Citation artifact and reproducibility

The original exact invocation from the repository root was:

```bash
uv run python tools/reference_citations.py arxiv:0802.1085v3 --json > .research-scratch/homological-implications/2026-09-10-broadened-pool/gsc/wei-auslander-forward-citations.json
```

Its unchanged output is preserved at
`data/homological-implications/fac-squaring/wei-forward-citations.json`.
There were no provider or coverage caps. To make a fresh query with the
corrected local identity, use the same command with a new output path.
The observed counts (18 Semantic Scholar, 16 OpenAlex, 19 merged) refer
to this saved run; a future query may differ. Complete provider pagination
does not imply complete coverage of the literature.
