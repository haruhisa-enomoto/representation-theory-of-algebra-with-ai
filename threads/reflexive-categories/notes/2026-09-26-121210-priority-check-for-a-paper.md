# Priority check for a paper on reflexive equivalence

Date: 2026-09-26T12:12:10+09:00
Agent: Claude Opus 5.5 (lead) with three literature subagents
Status: literature record; no mathematical claim changes status

## Purpose and scope

The owner plans a paper whose main theorem is the canonical minimal algebra
of a reflexive-equivalence class (claims 7–9), with a categorical viewpoint
(claims 1, 2, 5, 9, 38–48) and ref-rigidity as an open question. This note
records what earlier work states. "Nothing found" means only: not stated in
the sources read or screened below. It is not a novelty certificate.

Coverage: local TeX and Benson scans, forward citations through
`tools/reference_citations.py` (both providers complete unless noted), about
thirty public web queries and arXiv site searches. MathSciNet and zbMATH were
not queried. Inaccessible: Mueller (Crelle 232, Nagoya 31, 1968), Morita,
*Localizations II*, Kato, *Structure of left QF-3 rings* (1972), Amitsur (1971).
The 210 citers of Iyama–Reiten were screened by title only.

## Findings for the minimal-algebra theorem

**One-sided minimal corner: classical.** K. R. Fuller, *Double centralizers
of injectives and projectives over artinian rings*, Illinois J. Math. 14
(1970) 658–664. Derivative
`references/derived/text/benson-fuller-double-centralizers-injectives-projectives.txt`,
lines 172–182 (printed p. 661), checked by the lead: before Theorem 4 Fuller
states that there is a unique smallest pair with the double-centralizer
property, f*R with f* the socle idempotent plus the simples S admitting an
essential extension 0→R→S'→S→0. Theorem 4 is the one-sided Hom/Ext¹ test.
This precedes Cunningham–Rutter–Turnidge (1972). Ma–Sauter, arXiv:1901.07855v2,
`Correspondences.tex` lines 1784–1786, gives the least dualizing summand as
add(P₀⊕P₁) for a minimal presentation of DΛ, checked by the lead.

Consequence: each one-sided half of K(A), and the smallest corner for one
double-centralizer map inside a fixed ring, are classical. Not found: the
two-sided union K(A) with the statement that restriction to e_KAe_K is a
reflexive equivalence, as one statement in one source.

**Class invariant, leastness, normal form, Morita rigidity: nothing found.**
No source states that ref A≃ref B iff the minimal corners are isomorphic,
that every realization contains the minimum, that every algebra in the class
is End_D(D⊕X) without extra hypotheses, or the rigidity criterion (claim 24).
Nearest results:

- Hanihara, arXiv:2412.19625v2, `reflexive.tex` lines 1007–1041 (Theorems
  `Morita`, `refeq`, following example): under the two-sided (2,2)-condition,
  ref Λ≃ref Γ iff Γ≅End(M) for a generator-cogenerator M of the maximum exact
  structure. No minimum, no invariant computed from simples.
- Morita–Tachikawa; Fossum–Griffith–Reiten, LNM 456, pp. 109–110; Tachikawa,
  Pacific J. Math. 32 (1970); Kato, J. Algebra 14 (1970): the abelian case
  (dominant dimension at least two).
- Iyama–Reiten, math/0605136v3 lines 629–643 (Prop. 2.4) and Iyama–Wemyss,
  1007.1296v4 lines 620–643: reflexive equivalence for normal domains with
  R-duality, a different notion.
- Ringel–Tachikawa, *QF-3 rings*, Crelle 272 (1975), Thm 2.3, crediting
  Mueller: minimal QF-3 subrings with a fixed quotient ring are unique up to
  inner automorphism. A canonical-minimum result of a similar kind, for a
  different invariant.
- Müller, J. Algebra 28 (1974), §3: context-equivalence, without reflexives.

Hanihara v2 (19 September 2026) corrects Theorem 5.1 (exact structures versus
Serre subcategories) and repairs proofs of Prop. 5.2(ii) and Lemma 6.8. The
statements of Theorems 6.2 and 6.3 are unchanged.

**Ref-rigidity has a classical question.** Ramras (1971/72) asked which rings
have every reflexive module projective; it is cited in Ringel,
arXiv:2211.16885, and related to Ringel–Zhang, arXiv:1912.02081, and
Marczinzik, arXiv:1803.01827. These were not reread for this note. No source
links the property to reflexive-equivalence rigidity.

## Findings for the categorical part

Checked in Avery–Leinster, *Isbell conjugacy and the reflexive completion*,
Theory Appl. Categ. 36 (2021) 306–347, arXiv:2102.08290v2, `icrc6_bis.tex`:

- Idempotence of the reflexive completion of Set-valued functors is proved
  (Cor. `cor:rc-idem`, lines 2333–2357, from Thm `thm:sa-eqv`, 2260–2331),
  credited to Isbell (1960, Thm 1.8). For general enriching categories it is
  neither stated nor proved; Section 7 restricts to Set (lines 1427–1428).
- Terminal small-adequate extension (Thm `thm:compl-char`, 2000–2019) is the
  Set analogue of claim 2. Cor. `rc-tfae` (2359–2388) is the Set analogue of
  "complete iff every reflexive functor is representable".
- Ab-enriched content is only an example: for a ring, the completion consists
  of all reflexive modules, with no finiteness condition (1313–1326).

No finitely presented, Hom-finite or additive version was found, nor
ref_fp(proj A)≃ref A as a completion statement. The Set proof carries no
finiteness conditions and does not yield the finitely presented version.

Hanihara v2, Remark 6.10 (lines 1132–1141), leaves open how to characterize
categories of reflexive modules in general, "perhaps just additive
categories". Claims 11–13 bear on this for finite-dimensional algebras.

For claim 38, the finite-type case is Morita–Tachikawa. Kvamme
(arXiv:2006.07715v3) and Grevstad (arXiv:2207.05547v2) recover an abelian
category from a generating-cogenerating functorially finite subcategory, by
localization rather than ref_fp; screened only. Nothing found on posets or
lattices of representatives, least representatives, or the seven-dimensional
Boolean example. Faithfully balanced posets (Ma–Sauter; Crawley-Boevey–Ma–
Rognerud–Sauter) order a different class.

## Canonical implications

- Claim 7: attribute the one-sided smallest corner to Fuller (1970) in
  addition to Cunningham–Rutter–Turnidge and Ma–Sauter.
- Claim 1: the idempotence phenomenon is Isbell's; the thread's result is its
  finitely presented additive analogue.
- Claims 8, 9, 24 and the lattice results 38–48: no prior statement found in
  the stated coverage.
