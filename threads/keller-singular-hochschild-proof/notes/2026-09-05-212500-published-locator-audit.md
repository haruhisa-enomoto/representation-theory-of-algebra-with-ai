# Locator audit against the published editions

Date: 2026-09-05T21:25:00+09:00
Agent: Claude Opus 5 (reviewer)
Status: 46 of 49 locators resolved against the published texts; 3 unverifiable

## Why this was needed

The manuscript revision
correctly replaced the arXiv bibliography entries with the published editions.
Citing a published paper as a preprint is not acceptable, so the direction was
right. But every locator in the manuscript had been written against, and
verified against, the arXiv preprints, and the revision did not re-verify them
against the published texts. This note does that.

Sources obtained and filed:

- Chen--Li--Wang, Mem. Amer. Math. Soc. **313** (2025), no. 1586, 128 pp.
  Author's free offprint; derivative at
  `references/derived/text/chen-li-wang-keller-conjecture-memoirs-1586.txt`.
  The volume and number match the manuscript's entry, and two unrelated local
  papers (arXiv:2509.14620v2 and arXiv:2407.21480v3) cite it identically.
- Chen--Wang, Adv. Math. **440** (2024), Paper No. 109541, 70 pp. Author's
  copy; derivative at
  `references/derived/text/chen-wang-dg-leavitt-advances-440.txt`. This also
  settles a stale local catalog record that showed a Springer DOI; the
  manuscript's entry is correct and the catalog is wrong.

## Result: Chen--Wang is safe

The published Adv. Math. version has the same numbering as arXiv:2109.11278v3.
Sections 3, 4, 7, Subsection 10.1, and Appendix A.1--A.5 all carry their
preprint numbers and titles. **All 12 CKWW locators stand unchanged.**

## Result: Chen--Li--Wang was reorganized

The Memoir moved the preprint's Section 10, "Keller's conjecture and the main
results", to the end as Chapter 14, shifting the preprint's Sections 11--14
down to Chapters 10--13. Chapter 8's subsections were reordered, a new
subsection was inserted in Chapter 12, and statement numbers drifted in
Chapters 5, 8 and 9. Chapters 1--9 otherwise correspond to the preprint's
Sections 1--9.

Corrections required. "Content" means the Memoir statement was read and
matched to the preprint statement; "title" means the subsection title matched.

| Manuscript cites | Should be | Basis |
|---|---|---|
| `Lemma~5.9` | **Lemma 5.8** | content (transpose `B_infinity`-algebra) |
| `Proposition~8.5` | **Proposition 8.10** | content (swap `C_sg,L(Λ,Λ)^opp ≅ C_sg,R(Λ^op,Λ^op)`) |
| `Subsection~8.3` (braces) | **8.2** | title; 8.2 and 8.3 are transposed |
| `Subsections~8.1--8.2` (relative model) | **8.1 and 8.3** | title; the range no longer covers the relative subsection |
| `Lemmas~9.10 and~9.11` | **9.10 and 9.12** | content (`α_p`, `β_p` liftings) |
| `Lemma~9.12` | **Lemma 9.13** | content (connecting-map lifting) |
| `Proposition~9.13` | **Proposition 9.14** | content (exact sequence of cochain complexes) |
| `Remark~9.14` | **Remark 9.15** | block shift; confirm before use |
| `Theorem~10.4` | **Theorem 14.4** | content (Keller's conjecture invariance, three parts) |
| `Subsection~11.1` | **10.1** | title |
| `Subsections~11.1 and~12.1` | **10.1 and 11.1** | title |
| `Proposition~13.6` | **Proposition 12.7** | content (`m_2` is the cup product; `A_infinity`-quasi-isomorphism) |
| `Subsection~13.1` | **12.2** | title; new 12.1 inserted ahead of it |

Unchanged and correct: `Section~1`, `Section~4`, `Lemma~4.1`, `Section~5`,
`Subsection~5.2`, `Theorem~5.10` (content-verified), `Subsection~6.1`,
`Subsection~7.1`, `Proposition~7.5`, `Subsection~8.1`,
`Subsections~8.1--8.3` (the range still spans the same three subsections),
`Lemma~9.1` (verbatim), `Lemma~9.8`, `Theorem~1.3`.

`Proposition~13.6 and Theorem~1.3` occurs twice and needs only its first half
changed.

## Unresolved: Wang

The manuscript cites `Theorem~3.6` and `Sections~4--5` of Wang against
Trans. Amer. Math. Soc. **374** (2021), 4537--4577. arXiv:1801.07990 has only
a **v1** from 2018; the published version was never posted, and the AMS text
is paywalled. These three locators could not be checked. The claim they carry
is the identification `H^* C_sg = Hom_{D_sg(A^e)}(A,Σ^*A)` under a Noetherian
hypothesis, which the v1 Theorem 3.6 does state, so the mathematics is not in
doubt; only the published numbering is unverified.

## Canonical implications

No mathematical claim changes. Claim 6 stays `proved/agent`. This is a
citation-accuracy defect in the current manuscript revision, blob
`0f05ad60e2151066e56ff310bbf3c0a5cf711747`: thirteen Chen--Li--Wang locators
are wrong against the edition the paper cites, and three Wang locators are
unverified. The repair is mechanical and the table above supplies it.
