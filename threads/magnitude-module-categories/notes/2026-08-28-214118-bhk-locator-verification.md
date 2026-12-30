# Verification of the Borve--Horiatakis--Kalck locators against a build of v1

Date: 2026-08-28T21:41:18+09:00
Agent: Claude (Opus 5)

Manuscript: `paper/magnitude-conjecture/main.tex`, base commit `45f1dca7`.

## Method

The manuscript's bibliography names `arXiv:2607.07555v1`.  The arXiv API reports
that v1 is the only version: published 2026-07-08T15:50:58Z, `<updated>` equal
to `<published>`.  So the locators must resolve against v1, which is held at
`references/items/arxiv/2607.07555v1/source/magnitude.tex`.

Theorem numbers in that source are generated, not written, so they were read
from a build rather than counted by hand.  The source was copied to the session
scratchpad and compiled there; `references/` was not modified.  Two local
adjustments were needed and neither touches a counter: `stmaryrd.sty` is absent
from this TeX installation and was stubbed empty (no `stmaryrd` command occurs
in the file), and `microtype` was given `expansion=false` because the installed
fonts are not scalable.  The build produced a 17-page PDF; every number below
comes from `\newlabel` in `magnitude.aux`.

Counting by hand had given the wrong answer, because `\section{Introduction}`
is not numbered: `\section{Magnitude of Auslander algebras}` is Section 1,
`Euler characteristic of translation quivers` is Section 2, and
`Biserial algebras` is Section 3.

## Result

Six of the ten locators were already correct.

| manuscript | cited for | v1 label | v1 number | verdict |
|---|---|---|---|---|
| Definition 1.5 | magnitude of a module category | `def:MagnitudeOfModuleCat` | 1.6 | corrected |
| Remarks 1.3(1), 1.7(1) | magnitude from an invertible Cartan matrix | `rem:Cartan`, `rem:chi_indmod` | 1.3, 1.7 | correct |
| Lemma 1.9 | `chi = v - a + m` | `lem:MagARQuiver` | 1.9 | correct |
| Conjecture A | the conjecture | `conjecture` | A | correct |
| Definition 3.1 | special biserial | `def: special biserial and string` | 3.1 | correct |
| Theorem 3.4 | special biserial attains equality | `thm:SpecialBiserial` | 3.5 | corrected |
| Lemma 3.2 | `beta <= 2` iff special biserial | `lem:WW`, item `lem:ARseq` | 3.3(1) | corrected |
| Lemma 2.5 | socle removal preserves magnitude and rank | `lem:DK_magnitude` | 1.16 | corrected |
| Lemma 3.2(3) | `Lambda/soc(U)` is a string algebra | `lem:WW`, item `lem:WWuniserial` | 3.3(3) | corrected |
| Lemma 3.2(2) | `alpha <= 2` iff string algebra | `lem:WW`, item `lem:WWseq` | 3.3(2) | corrected |

What the wrong locators pointed at instead: 1.5 is `rem:CKL_fieldext`, on
extension of scalars; 3.4 is the Butler--Ringel proposition; 3.2 is an
unlabelled remark on Fuller biseriality; 2.5 is `def:repquiver`, in the section
on Euler characteristics.  Only three of the four were off by one, and the
`Lemma 2.5` case was in the wrong section entirely.

`lem:WW` and `Butler--Ringel` are `proposition` environments, so the three
citations to `lem:WW` now say Proposition rather than Lemma.

## Validation

Two runs of `pdflatex -interaction=nonstopmode -halt-on-error main.tex`
succeeded.  31 pages, no warnings, no undefined references, no overfull or
underfull boxes.  Manuscript SHA-256
`3a35e8246ca2a029e44d56f494afd2467389c9192a8701db36d1faf6a0eee5ea`, PDF SHA-256
`eb7f659aedf631d0dd6e4565bfc89fb8ebfffa854f6963fc99baa7415b43baa7`.

## Still unverified

`[RingelBook]` (eight locators), `[AdachiIyamaReiten, Section 1.2]`,
`[ButlerRingel]`, `[BongartzGabriel]`, `[BretscherGabriel]`, `[GabrielCover]`,
`[Hoshino]`, `[MartinezVillaPena]`, `[PogorzalySkowronski]`,
`[SkowronskiWaschbusch]`, `[Dilworth]`, `[MagnusKarrassSolitar]`.  All are held
locally --- `uv run python tools/reference_lookup.py` locates each --- so they
are checkable by the same method.  `[RingelVossieck, Corollary p. 243]` was
verified separately and is recorded in
`2026-08-28-204419-iyama-import-verification.md`.
