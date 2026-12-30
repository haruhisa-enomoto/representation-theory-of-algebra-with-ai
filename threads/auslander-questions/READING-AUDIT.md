# Corpus reading and status-audit boundary

This is a source-based catalog of Maurice Auslander questions, including coauthored works. The archive import is complete for the identified author folders. Question extraction and current-status verification have a different, explicitly limited boundary.

## What was imported and read

The author-directory inventory found 28 Auslander-named directories and 108 PDF/DjVu files across Benson's paper and book trees. After excluding 10 files in seven directories for Bernice, Joe and Louis Auslander, all 98 files in the remaining 21 directories were copied. Byline and duplicate checks separate 84 distinct papers, two books, nine duplicate-work copies, two proceedings contents files, and one Robin Hartshorne misfile. A whole-paper filename scan also checked the available author-name and “middle … two” matches; it did not establish authorship of papers embedded in unrelated anthologies.

The preparation pass reused existing derivatives and prepared missing native/OCR text through repository tools. Full-file text is available for 96 copies. AUS-F048 is a redundant original scan covered by the retyped AUS-F047; the complete ARS book AUS-F058 was not rescanned because its terminal questions already have an owning catalog. Full-file text coverage is not proof that an OCR layer preserves every word or formula.

The cue scan normalizes line breaks and looks for question/conjecture/open-problem wording. Its 337 cue-bearing pages, including duplicate copies, are saved in `data/auslander-questions/source-cues.json`. Contextual reading distinguishes questions from theorems, introductions announcing results proved later in the same paper, quotations of someone else's conjecture, references and editorial text. The initial pass produced 68 entries; the catalog now has 78 entries in QUESTIONS.md and QUESTIONS.json, with individual dossiers. Some entries group adjacent subquestions; the count is not a count of independent conjectures.

Original-source locators were read in their surrounding paragraphs. Visually load-bearing pages were checked with the repository rendering helper, including the ordinary/stable Hom distinction in AUS-F037, the uniform relative finitistic-dimension definition in AUS-F069, and the Bautista–Brenner bound. This was not a continuous proof audit of all 86 works.

## Dispositions which prevent false targets

- AUS-F053's stable-equivalence questions about representation dimension and Loewy length are excluded from new allocation. Dugas Corollary 4.5, PDF p. 9 ([DU](SOURCES.md#du-stable-equivalence-is-a-different-relation)), proves representation-dimension invariance for Artin algebras. Auslander–Reiten themselves refute Loewy-length invariance in *Stable equivalence of dualizing R-varieties V*, Example 5.11 and Theorem 5.12, printed p. 195 (PDF p. 29): over algebraically closed k of odd characteristic p, their stably equivalent group algebras have Loewy lengths 3 and p. The latter page was visually checked in `references/derived/pages/stable-equivalence-of-dualizing-R-varieties-V_p29.png`. These are literature selection corrections, not new resolutions.

- AUS-015 is classified in the finite-dimensional algebraically closed setting by Leszczyński–Skowroński (2000), printed p. 264 and Theorem 4 on p. 266. The [source check](notes/2026-09-12-183312-triangular-finite-type-is-classified-over-algebraically-closed-fields.md) includes the necessity of standardness. The later [bounded Artin criterion](status/AUS-015.md) answers the general question at proved/agent level.
- AUS-F011's remark after Proposition 4.10 is now [AUS-077](status/AUS-077.md). [Claim 61](CLAIMS.md#61-a-periodic-projective-resolution-over-the-green-ring) explicitly continues the Green-ring resolution for every algebraically closed field and every group in the source's class. The positive-degree tail is two-periodic with rank-one projective terms; local minimality and the arbitrary-field boundary are specified in the proof. Both source citation providers completed. Publication priority remains uncertified.

- AUS-047: the printed question omits an explicit indecomposability requirement on U. Its literal reading fails for the A3 fork; nearby results impose that requirement. Preserve the transcription and the [substantive open boundary](status/AUS-047.md); this wording correction is not a campaign resolution.

- AUS-F019 and AUS-F020 contain proceedings contents, not complete edited volumes. They contribute no authored-paper questions.
- AUS-F078 is Robin Hartshorne's *Coherent Functors* (1998), not an Auslander paper. It remains identified as related material, outside the author census.
- The beginning of AUS-F079, *Comments on the functor Ext*, asks questions answered in that paper. It is not an original statement of the bounded Ext conjecture AUS-024. The latter's checked attribution is Jorgensen–Şega's reference to Auslander's *Selected Works*, p. 795.
- Earlier and later copies of the same work are grouped, not counted twice. Retyped page numbers refer to the specified copy.
- AUS-005 contains a semisimple-normalization defect. Its meaningful normalized version is retained separately from the literal counterexample.
- AUS-008 uses full dense additive functors reflecting isomorphisms, as defined in the 1971 monograph. Stable equivalence is a different relation. Claim 1 applies to the original definition.
- AUS-026 uses general cotilting in the source's sense, without finite injective dimension. The [resolving count](status/AUS-026.md) applies directly to split pairs.
- AUS-028 is [already answered affirmatively by Enomoto's 2023 Bongartz-completion theorem](notes/2026-09-08-073918-finite-ext-injectives-from-bongartz-completion.md) under Artin duality. Contravariant finiteness provides the finite cogeneration required by its dual statement; finite injective dimension is unnecessary. It is excluded from new allocation.
- [AUS-030](status/AUS-030.md) has a necessary and sufficient tilting condition by Huard–Smith. The source requests a characterization, without specifying an algorithm.
- AUS-032 takes a supremum over relative exact structures for a fixed algebra. Claim 2 now refutes that uniform assertion for the Kronecker algebra. The printed proof of equivalence with ordinary FDC only supplies a fixed-structure comparison; the homological map is corrected accordingly.
- The source conventions for AUS-036–037 include summand closure. Finiteness fails over every field. Equality when finite holds for split pairs.
- AUS-040 is settled by **Happel–Liu plus** Reiten–Skowroński–Smalø. Reading the latter's short-chain corollary in isolation would leave an unnecessary extra hypothesis. Conversely, a later informal citation alone would hide this extra step.
- AUS-043 uses ordinary Hom(M,τM), assumes M nonprojective and compares with arbitrary indecomposables N. The source already refutes the stable-Hom version. Claim 3 now refutes it using nonprojective tau-rigid bricks of projective dimension one; the original nonprojective and ordinary-Hom hypotheses are preserved.
- AUS-049 does not require the composite of the irreducible path to be nonzero. The preceding theorem does.
- AUS-056 asks for a finitely generated module P, not necessarily projective. AUS-057 explicitly does require projectivity.
- AUS-061 is a characterization for arbitrary domains. Injectivity for regular domains is already Theorem 7.2 of its source.
- AUS-063 asks for the existence of some R-projective maximal order over a **local** ring. Examples of nonprojective orders, or global affine non-Azumaya examples, need additional arguments to refute it.
- AUS-065 concerns the ramified mixed-characteristic boundary. An equal-characteristic assumption removes the remaining issue rather than solving it.
- AUS-067–068 use bimodule projective dimension, historically “algebra dimension,” not vector-space dimension. Algebraic closure would trivialize the finite semisimple separability question AUS-068.

The two retained *Uniserial functors* leads are now normalized: [AUS-069](status/AUS-069.md) refutes the Theorem 4.6 extension, while [AUS-070](status/AUS-070.md) proves that the nonprojectivity hypothesis on ΩC in Proposition 1.3(a)(iii) can be removed. The earlier lead incorrectly called the latter Proposition 1.4.

The explicit minimal-extension question from AUS-F042 is now
[AUS-071](status/AUS-071.md). Its indecomposable proper-quotient assertion
is refuted over every field by a nine-dimensional Dynkin D₄ path algebra.
The source definition and question were checked against the retyped pages
and the original scan. The preceding general request to characterize all
pairs admitting minimal extensions is now [AUS-078](status/AUS-078.md).
[Claim 62](CLAIMS.md#62-a-determinantal-criterion-for-minimal-extension-classes)
gives an Artin duality criterion, finite enumeration over finite rings
and an effective determinantal criterion over algebraically closed fields with effective coefficients. It computes the whole space of minimal classes, with
zero included; it does not classify all algebras or indecomposables.

The composition-factor inheritance lead from AUS-F037 is now
[AUS-072](status/AUS-072.md). One proper quotient from a Kronecker
preprojective to a regular module refutes each of the nine preceding
local properties, including absence of cycles of irreducible maps.
The source imposes no standing finite-type hypothesis, and the
actual quotient meets both support and multiplicity interpretations.
The argument is an agent corollary of classical Kronecker structure;
no novelty is claimed.

The valued end-loop lead from AUS-F032 is now
[AUS-073](status/AUS-073.md), answered affirmatively for every
length by real cyclic quotient singularities. Its source is
*Almost split sequences for rational double points*, not the
*McKay quivers* paper previously named in the lead table. The
[proof](notes/2026-09-12-130621-real-cyclic-quotients-realize-the-valued-end-loop.md) checks the original diagram, all reflexive
modules and both AR valuations. The rings and folded representation
graphs are classical; no novelty is claimed.

The *Stable module theory* p. 145 question on nonzero projective
Ext² is excluded from new selection: Marczinzik,
[arXiv:2511.21785v1](https://arxiv.org/abs/2511.21785v1),
`source/main.tex`, lines 168–205, explicitly answers it by a
finite-dimensional radical-square-zero algebra. This is a checked
literature selection correction, with no new campaign resolution.
The book's full chapter-by-chapter census remains uncertified.

The trace question in AUS-F033, *Almost split sequences in dimension
two*, printed p. 93, is now [AUS-074](status/AUS-074.md). It was
present in the corpus cue data but absent from the normalized catalog.
[Claim 57](CLAIMS.md#57-traces-of-radical-endomorphisms-without-a-domain-hypothesis)
removes the domain assumption from both conclusions of Proposition
1.5, including for nonreduced local S₂-rings. The exact definitions
and question were visually checked. Its [proof](notes/2026-09-12-132623-traces-of-radical-endomorphisms-without-a-domain-hypothesis.md) records
incomplete combined-provider citation coverage and no priority claim.

The AUS-F022 Coxeter-duality lead is excluded from new allocation:
Zimmermann, *On Coxeter functors over tensor rings with duality
conditions*, Hokkaido Math. J. 19 (1990), 89–101, explicitly states
on p. 89 that it confirms the Auslander–Platzeck–Reiten conjecture.
Theorem 3 uses a sign-changing equivalence T in DTrT; an unchecked
identification between the papers' conventions is not imported.
The Benson source was prepared with repository tools and its
introductory statement visually checked. It was absent from the
343-work merged Coxeter forward-citation output, illustrating the
limits of provider pagination. The separate Artinian-ring question
on p. 13 remains a lead.

The original AUS-F059 §4 uniqueness question, printed p. 580,
is normalized as AUS-075. Its arbitrary commutative-algebra scope
and exact trace condition on p. 579 were visually checked.
[Claim 58](notes/2026-09-12-172754-nonunique-auslander-rim-traces-and-the-frobenius-criterion.md) refutes it analytically and gives the
finite-dimensional Frobenius criterion. The complete DOI query
returned 27 Semantic Scholar and 30 OpenAlex records (35 merged
entries); the proof note bounds the subsequent reading.

The distinct AUS-F079 §3 submodule-closure question, printed p. 162,
is excluded from new allocation: Huang, *Generalized tilting modules
with finite injective dimension*, J. Algebra 311 (2007), 619–634,
[math/0602572v3](https://arxiv.org/abs/math/0602572v3), source lines
127–147 and Example 3.15 at lines 901–906, explicitly identifies
and answers that exact question negatively. This does not settle
other questions appearing in *Comments on the functor Ext*.

The distinct AUS-F079 §2 existence question, printed p. 157, is now
AUS-076. [Claim 59](notes/2026-09-12-174725-semilocal-rings-with-projective-summands-outside-the-radical.md) supplies connected semilocal rings
outside both known classes, with left global dimension two. The
semilocal hypothesis on p. 154, S.B.I. convention and summand condition
were visually checked. The existing complete source DOI query and
focused later reading are documented in the proof note.

The final question of AUS-F064, *Preprojective lattices over classical
orders*, is excluded from new allocation: Wiedemann, *The finite-infinite
partition of the simple modules over orders*, Comm. Algebra 12 (1984),
2619–2629, [DOI](https://doi.org/10.1080/00927878408823123), explicitly
repeats it and gives a counterexample on pp. 2620–2621 (PDF pp. 2–3).
These pages were visually checked after repository preparation of
the Benson source; the proof note records the reusable derivative.

## Source passages still needing a normalized dossier

These passages are retained as leads, not silently counted among the current precise entries. Some may be solved in later literature; some need a diagram or definition audit before their actual assertion can be frozen.

| Source | Locator | Remaining work |
|---|---|---|
| AUS-F003, *Codimension and multiplicity* | PDF p. 28 | Multiplicity/length equality and Cohen–Macaulayness beyond the source's equal-characteristic setting; check the exact parameter-ideal assumptions and later mixed-characteristic theorem. |
| AUS-F022, *Coxeter functors without diagrams* | PDF p. 13 | Whether the tilted endomorphism ring is left Artinian over general Artin rings and Hom(X,−) preserves finite generation. The p. 41 Coxeter-duality lead is excluded by Zimmermann above. |
| AUS-F023, *Periodic modules over weakly symmetric algebras* | PDF pp. 11–12 | Extension of the quadratic-form/periodic-module assertions for hereditary algebras; distinguish “positive” from “positive semidefinite” in the source formula. |
| AUS-F042, *Representation theory IV* | PDF pp. 5 and 32 | The minimal-extension questions are now AUS-071 and AUS-078. The precise scope of the separate existence question for almost split sequences with indecomposable middle term still needs a normalized disposition. |
| AUS-F080, *Functors and morphisms determined by objects* | PDF p. 102 | Explicit simple-functor resolutions on lattices in dimension at least three; isolate the base-ring and order assumptions. |
| AUS-F088, *On the purity of the branch locus* | PDF p. 10 | Proposed extension of Theorem 1.3 and the Auslander–Goldman result from regular rings to finite projective dimension; transcribe both referenced conclusions. |
| AUS-F001, *Stable Module Theory* | entire imported book | Full text is available and cue-screened; a chapter-by-chapter problem census has not been certified. |
| AUS-F058, ARS book | printed pp. 409–412 | Reuse the [existing complete terminal catalog](../auslander-reiten-smalo-book-problems/QUESTIONS.md); questions elsewhere in the book were not added by this import. |

## Literature coverage

Known broad resolutions and particularly relevant partial results were checked in primary sources and are listed in SOURCES.md. New versioned arXiv sources include Iyama, Rouquier, Yin–Zhang, Česnavičius, Yurikusa and Jaworska–Malicki–Skowroński. Previously prepared sources were reused when available. The exact source statements and current owning dossiers were checked before importing overlapping homological statuses.

The 21 forward-citation query files retain provider failures and unmatched titles. Their target identities were inspected: the representation-dimension query mixed an Oppermann paper with a later Auslander record, so its aggregate cannot certify a complete audit of the 1971 source. Only the Coxeter-functor query completed both providers with the correct bibliographic target. Title and citation screening is a discovery step; no claim is made to have read thousands of citing works.

A later DOI-based query for AUS-F042 completed both providers with the
correct target: 222 Semantic Scholar records and 216 OpenAlex records,
238 after deduplication. Its output and the bounded scope of subsequent
reading are recorded in the [AUS-071 proof note](notes/2026-09-12-104036-a-dynkin-counterexample-to-the-minimal-extension-question.md).
The original failed title query is retained; neither successful pagination
nor title screening certifies publication priority.

For AUS-072, the DOI query for *Modules determined by their composition
factors* also completed both providers, returning 100 Semantic Scholar
and 102 OpenAlex records, 113 after deduplication. The
[proof note](notes/2026-09-12-124439-kronecker-quotients-refute-composition-factor-inheritance.md)
records the source audit, classical ingredients and reading boundary.

Thus “current status not certified” means that a source-faithful question is available but its modern full-scope status has not been established here. It is neither an assertion of openness nor an automatic campaign allocation. Before selecting such an entry as an unresolved target, complete its focused source and forward-citation audit. This catalog enlargement does not count literature resolutions or the source-audit corollary as new union-campaign resolutions.

The AUS-073 source query completed both providers with the correct
1987 paper: 36 Semantic Scholar records and 34 OpenAlex records,
35 merged works. The proof note records the title screening and
focused reading of Blume and Liedtke–Satriano. This is not an
exhaustive publication-priority audit.

For AUS-074, both title and DOI queries resolved the correct source
through OpenAlex and exhausted 22 citations (21 merged works).
Semantic Scholar returned HTTP 429 on both attempts. The proof note
records the focused reading, and both provider outputs are retained
under `data/auslander-questions/domain-free-trace/`. No claim of a
complete combined-provider or publication-priority audit is made.
