# Audit closure, counting-symbol rename, and the Iyama Theorem 2.3 citation

Date: 2026-08-28T20:35:26+09:00
Agent: Claude (Opus 5)

Manuscript: `paper/magnitude-conjecture/main.tex`, base commit `e9bc04f6`.

## Three-range mathematical audit

Three isolated auditors covered the whole manuscript against
`pre-simplification.tex` (commit `11b896a0`, SHA `a55270f2...f5f0`) and
`current.tex` (SHA `e9d645e2...0590`).  Reports in
`.research-scratch/magnitude-conjecture/simplification-audit-20260828/`.

| range | statements | sound | other |
|---|---|---|---|
| lines 1--521 (intro, sec. 2) | 34 | 32 | 2 unsupported |
| lines 522--1498 (sec. 3--4) | 46 | 46 | -- |
| lines 1499--2877 (sec. 5--7, appendix) | 50 | 50 | -- |

130 load-bearing statements, no false and no overstated verdict.  No second
instance of the `lem:crossing-meshes` failure mode.  Computational scope:
951 algebras / 5416 pairs, 590 algebras / 3262 pairs, and 273 exact algebra
analyses over seven closed strata, all over GF(5); zero failures.  The first
two verifiers recomputed `r` as the actual number of new meshes rather than
through `eq:new-mesh-count`.

Neither the imports nor `app:multiplicity` could be checked by the auditors;
their consequences were confirmed computationally instead.

## Repairs applied

1. `lem:crossing-meshes` headline.  "The mesh at its endpoint in `B`" was
   under-determined: 568 `B`-modules across 428 pairs carry two opposite-side
   meshes at once.  The assignment now names the mesh by the arrow's
   direction.  The content was already correct through the "More explicitly"
   sentence.
2. Right minimality of the sink map in a strict tau-category (auditor item
   S17).  The printed definition gives only that every radical morphism to `Z`
   factors through `g`.  Minimality is now derived in one line from the weak
   kernel condition and `f` in `rad`.  This is what makes the manuscript's
   definition equivalent to Iyama's, which asks for a *minimal* projective
   resolution of `S_X`.
3. Indecomposability of the translate and injectivity of tau (auditor item
   S6).  Both were asserted with no argument and no citation.  They are not
   consequences of the printed axioms: Iyama's axiom is that `Tr_1(S_X)` be
   *semisimple*, which unwinds to exactly the manuscript's condition
   `C(Y,-) -> rad(X,-) -> 0`, and the upgrade to *simple* -- which is what
   makes `tau^+ X` indecomposable -- is
   `[IyamaTauI, Theorem 2.3]`, proved through `Tr_1` and the stable functor
   category.  That theorem also states that `tau^+` and `tau^-` are mutually
   inverse bijections between the non-tau-projective and non-tau-injective
   indecomposables, which is the injectivity clause.  Cited now; the citation
   also covers the previously uncited use at line 1057.

   New bibliography entry `IyamaTauI`: O. Iyama, tau-categories I: Ladders,
   Algebr. Represent. Theory 8 (2005), 297--321.

## Owner decision 5: rename of the counting symbols

The seven single-letter counters of the deletion identity were renamed, on the
owner's instruction "Rename all".

| old | new | meaning |
|---|---|---|
| `q` | `v(Q)` | vertices of `Q` |
| `a_H` | `a(Q)` | arrows of `Q` |
| `p` | `n(Q)` | tau-projectives of `Q` |
| `a_0` | `a_{BB}` | AR arrows of `mod A` with both endpoints in `B` |
| `z` | `a_{BH}` | crossing arrows |
| `c` | `a^+` | arrows gained |
| `r` | `m^+` | meshes gained |

Section 2 gained one clause defining `n(C)` for a finite strict tau-category,
so that `m(C) = v(C) - n(C)` as for module categories.  The identity now reads
`sigma(A) - sigma(B) = eps(Q) + a^+ - m^+`, `eq:new-mesh-count` reads
`m^+ = a_{BH} - (n(Q) - 1)`, and `eq:epsilon-count` reads
`eps(Q) = 2v(Q) - a(Q) - n(Q) - 1`, which is now visibly the instance of
`eq:mesh-entry-sum` it always was.

Two latent defects fell out of the rename: section 4 was silently
re-introducing `v(Q)` and `a(Q)` as duplicates of section 3.1's `q` and `a_H`,
and the old `a_0` collided with the source map `a_0` of the Nakayama chain
diagram in section 5.  Both are gone.  A local dummy `q` in the section 4
grading argument was renamed `\ell`.

## Validation

Two runs of `pdflatex -interaction=nonstopmode -halt-on-error main.tex`
succeeded.  31 pages.  The final log has no warnings, no undefined references,
and no overfull or underfull boxes.  The manuscript SHA-256 is
`b8290bbd7b63d813d85436ff0b1cfb5a95d20a4bb0d8baebcf7df1efea8b18a9` and the PDF
SHA-256 is
`c31ce1183236c6617ea0cc0ad31c28ac9c7741bfacb7033ebe648ea71b137213`.

## Open

- The full continuous read of the whole manuscript, which the owner ordered
  after this step, has not been run.  It is also the independent regression
  for the edits above.
- `def:strict-tau-category` cites only `[IyamaHomological, Section 1.3]`.  The
  definition was checked to be equivalent to `[IyamaTauI, Section 2.1]`
  (right strict tau-category); adding that as a second attribution is an owner
  call, not made here.
- `[IyamaHomological]` (arXiv:math/0307392v1) is not in
  `references/derived/text/`, so its Section 1.3 remains unverified.
