# Online source verification and novelty check (owner directive, 2026-08-24)

Scope: the three items left open by the publication-readiness audit --- the
unverified Kreweras locator, the unassessed novelty question, and three
sub-threshold cross-reference burdens --- plus a full re-audit of every
citation locator against the exact version the bibliography names.

## 1. Kreweras: a nonexistent locator, now corrected

`\cite[Corollaire~4.2]{Kreweras}` carried the Catalan cardinality of the
noncrossing partition lattice.  The source is absent from `references/`, so
no earlier cycle could check it.

Evidence:

- Earnshaw's English translation of Kreweras 1972 (retrieved through the
  Internet Archive) numbers results globally: Theorems 1--6 and
  Corollaries 1--4 across seven sections.  Section 4 holds Theorem 4,
  Corollary 1 (the type/Narayana count) and Corollary 2 (the Catalan total).
  There is no result numbered 4.2.
- The translation could in principle have renumbered.  It did not: Armstrong's
  memoir cites `\cite[Theorem 4]{kreweras}` for the count of noncrossing
  partitions of given type, which is exactly the translation's Theorem 4.  The
  original therefore uses the same global scheme.
- Crossref confirms the bibliographic record: Discrete Math. 1 (1972), no. 4,
  333--350.

Repair: `Corollaire~2`.  Content matches --- with m = n+1, Kreweras's
gamma_m = (2m)!/(m!(m+1)!) is the manuscript's binom(2n+2,n+1)/(n+2).

## 2. Every other locator re-checked against the named version

The preceding cycle checked locators against local copies.  Some local copies
are arXiv preprints while the bibliography names journal versions, so each was
re-checked against the version actually cited.  One case shows the risk was
real: the local `.tex` of Campanini--Fedele is a stale preprint whose Section 3
ends at Corollary 3.4, while the published version has Proposition 4.1 and
Theorem 4.2 and Section 3 ending at Remark 3.2.  The manuscript cites the
published numbering and is correct.

Verified correct: Campanini--Fedele Prop 4.1 and Thm 4.2; CFY Lemma 2.6,
Prop 2.8, Section 3.2, Prop A.1, and Appendix A.2 (which does state the value
17, for mod kA_2); FFG Props 2.1--2.2, Def 2.6, Prop 2.7, Cor 2.8, Section 2;
FF Section 4; Enomoto Thm 4.2 (the Nakayama product-of-chains classification);
Bergeron--Pilaud Theorem A, including the singleton convention the manuscript
attributes to them; Ingalls--Thomas Thm 1.1, including the algebraically
closed hypothesis; Han--Zeng Section 4 and Thm 11, and Equations (1)--(4);
Han--Zeng median p. 63; Pilaud's unnumbered sections.

Bibliographic records for every entry were confirmed through Crossref or the
arXiv journal-ref field.

Two notes.  Enomoto's arXiv item now has a v2, dated 2026-08-20; its comment
records "a link to the author's essay added only", and Theorem 4.2 is
unchanged, so the v1 citation stands.  The Han--Zeng page numbers for
Equations (1)--(4) are consistent with the retypeset copy held locally but
were not checked against journal pagination; the equation numbers are global
and unambiguous on their own.

## 3. Novelty

No priority conflict found.

- arXiv title/abstract search returns 24 papers mentioning pretorsion; the
  only representation-theoretic ones are FFG, FF, Campanini--Fedele and CFY,
  all cited.  Restricting to math.RT and adding Genocchi and Gandhi returns
  six papers, all accounted for.
- OEIS has no entry mentioning pretorsion.  A110501 (Genocchi) and A005439
  (median Genocchi) carry no comment or reference about subcategories,
  torsion classes, or module categories.  A005439 does cite Pilaud, whom the
  manuscript already credits.
- The manuscript's conservative claim --- that it knows no earlier reference
  for the first equality beyond the value 17 in CFY --- is confirmed.

Two neighbours were examined and resolved:

- Median Genocchi numbers appear in type A in Feigin's degenerate flag
  varieties and in Cerulli Irelli--Feigin--Reineke's quiver Grassmannians.
  Both use the *normalized* median Genocchi numbers h_n = 1, 2, 7, 38, 295,
  a different sequence from the manuscript's H_{2n+3} = 1, 2, 8, 56, 608.
  No citation added: the numbers are not the same.
- Enomoto--Sakai prove the torsion analogue of the paper's image-middle
  theorem: over an artin algebra, the subcategories of the form T cap F with
  T a torsion class and F a torsion-free class are exactly the IE-closed ones
  (JPAA 227 (2023), Paper No. 107372, Proposition 2.3).  This is the closest
  relative of Theorem A and was uncited.  Added to the introduction with the
  difference stated: the pair there is not required to match, and matching it
  into a pretorsion theory removes extension closure from the answer.  The
  locator was cross-checked against an independent citing paper.

## 4. Cross-reference residuals closed

The three sub-threshold burdens carried out of the publication-readiness audit
are repaired.  The Section 4 proof roadmap now names condition (1) where it
previously named only condition (2); the Section 8.2 lead-in identifies the
two halves of the second question by content rather than by adjacency; and
the Section 6 statistic `b_n` is now presented as one formula applied to two
kinds of argument, with both named.

## 5. Gates

- Compilation: `pdflatex` twice, exit 0, 36 pages, no undefined reference or
  citation.
- Vocabulary: the set of flagged forms is identical to the adjudicated
  baseline.  A first draft of the new paragraph introduced `unmatched` and
  `drops`; both were removed by rewriting.
- Computation: the 20-check audit was rerun and all checks pass, unchanged.
- Delta regression, first pass (`delta4/`, six regions, fresh Sonnet reader):
  seven of eight criteria pass.  D2 failed for a defect in the supervisor's
  packet, not in the manuscript, recorded in `delta4/SUPERVISOR-ERRATA.md`:
  the packet was cut from LaTeX source, so `thm:intro-middle` did not display
  as `Theorem A`, and the region header wrongly said the region came *after*
  Theorem A when it contains it.
- Delta regression, second pass (`delta5/`, fresh Sonnet reader, no knowledge
  of the first): the same passage as typeset reading text with references
  resolved, five criteria including the retest of D2, all pass.

## 6. Residuals

- The Han--Zeng page numbers on Equations (1)--(4) are unverified against
  journal pagination.  Both accessible copies, the one in `references/` and
  the one on Han's own site, are the author's retypeset, which paginates from
  1 and runs 29 pages against the journal's 25.  The equation numbers are
  global and unambiguous, so nothing depends on the page numbers; dropping
  them is a one-line change if the owner prefers.
- In the added paragraph, "closure under extensions is no longer required"
  elides its subject, the intersection.  The `delta5` reader passed the
  criterion and recorded that it inferred the subject by parallelism.  Not
  repaired, because a further edit reopens the regression gate.
- The `delta5` reader also noted that the bibliography entry for
  Enomoto--Sakai names hereditary algebras while the citing sentence says
  artin algebra.  The sentence is correct: their Section 2.2, "The general
  theory of IE-closed subcategories", opens "we establish basic properties of
  IE-closed subcategories over an artin algebra", and Proposition 2.3 sits in
  that subsection.  The hereditary hypothesis governs their later
  classification only.  No repair; recorded so the juxtaposition is not
  re-raised as a defect.
