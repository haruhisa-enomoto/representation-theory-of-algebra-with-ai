# Lapid Conjecture 4.15: source and status screen

Source reviewer: `/root/paper_candidates`, 2026-09-27. This is literature
eligibility work only. The constructing agent's proof was not inspected or
independently checked.

## Original and pre-existing record

Erez Lapid, *A greedy open-orbit criterion for solvable algebraic group
actions, with applications to Lusztig's nilpotent varieties*,
[arXiv:2608.14413v1](https://arxiv.org/abs/2608.14413v1).

The paper-conjecture ledger at lines 375 onward records the target's allocation
and release on 2026-08-20. The same exact statement is entry 169 (zero based)
of the ninth-campaign `papers/local-formal-conjectures.json`, lines 2433–2443.
It therefore predates the current repository-only target rule and campaign.

The local source is
`references/items/arxiv/2608.14413v1/source/Mygreedy140826final.tex`.
Standing convention, lines 224–225: the field is algebraically closed of
arbitrary characteristic. Lines 1419–1422 define secluded submatrices by the
absence of ones connecting selected rows or columns to their complements.
Conjecture 4.15, lines 1424–1426, states that a secluded submatrix of a rigid
incidence matrix is rigid. Line 1427 records testing through ten ones only.

The source's precise representation-theoretic dictionary is at 1044–1108:
ones `(a_i,b_i)` give overlapping segments `[a_i,b_i+n]`; rigidity means an
open conjugation orbit for the units of an incidence algebra on its
strict-comparability ideal. Replacing distinct beginning/end points by their
ranks preserves this action and rigidity. These are source statements, not
an examination of the constructing proof.

## Current version and publication

The official [current abstract page](https://arxiv.org/abs/2608.14413) was
opened on 2026-09-27. Its submission history lists only v1, submitted
2026-08-14 at 15:55:56 UTC. It gives no journal reference or publisher DOI.
Focused searches for the exact title and “Lapid Conjecture 4.15” did not
locate a distinct published version. This is a bounded search, not proof
that none exists.

The initial local catalog incorrectly attached DOI `10.4310/pamq.241203024730`
to this item. That DOI occurs in the source bibliography at 1956–1968 as the
DOI of Aizenbud–Lapid, *A binary operation on irreducible components of
Lusztig's nilpotent varieties I: definition and properties*, Pure Appl.
Math. Q. 21 (2025), 5–41. It is not the publication DOI of the conjecture
paper. Root corrected the item metadata; the corrected identity has no
publisher DOI. The later source initially had the same false DOI, an
incomplete title and an affiliation included among its authors; root also
corrected those fields. This reviewer made no catalog mutation. The raw
citation query below retains the initial enrichment for provenance.

## Forward graph and targeted follow-up

Root's same-day query is saved at
`../root/lapid-citations.json`. Semantic Scholar resolved the correct source
title and arXiv ID, target `227c66f33323a38a770e493ae31c1783bb171ad3`, with
zero reported/retrieved citations and complete pagination. OpenAlex likewise
resolved the correct source, `W7203647197`, with zero citations and complete
pagination. The query's enriched DOI is the erroneous bibliography DOI
above; the returned target identities themselves are correct. Complete
pagination is not comprehensive scholarly coverage, particularly for this
recent preprint.

Focused status searching independently found a relevant later primary work:
Erez Lapid and Mark Shusterman, *A hereditary theorem for rigid and pseudorigid
components of Lusztig's nilpotent varieties in type A*,
[arXiv:2609.06601v1](https://arxiv.org/abs/2609.06601v1).
The official current page lists only v1, submitted 2026-09-06 at 13:37:46 UTC,
and no journal reference. Its abstract announces a hereditary property for
decompositions of multisegments with disjoint extreme points. The local
catalog initially returned no match. Root acquired the versioned source
serially. The attempted arXiv HTML endpoint returned 404, but the complete
versioned TeX source is available locally.

The graph queries did not expose this relevant later work. Their zero counts
therefore did not suffice for the eligibility decision. This does not assert
that the later paper formally cites the original: targeted searches of the
later source did not find the original title or arXiv identifier.

## Exact prior closure

The checked later source is
`references/items/arxiv/2609.06601v1/source/Hereditary060926.tex`.
Lines 291–292 and 403–406 retain the algebraically closed field convention
in arbitrary characteristic, with finite-dimensional associative unital
algebras and finite-dimensional modules and bimodules.

The introduction's theorem labelled `thm:mainB`, lines 356–360, states:
for a multisegment `m = sum_i [a_i,b_i]` and a partition of its indices
`K = I disjoint-union J`, if no beginning and no end occurs in both
blocks, rigidity of the component associated to `m` implies rigidity of
both components associated to `m_I` and `m_J`. It also proves the analogous
pseudorigidity statement. The precise endpoint-separation condition at
1596–1602 explicitly permits repeated endpoints within either block.
The theorem is restated as endpoint-separated heredity, label `thm:esi`,
at 1755–1760; lines 1762–1764 identify it with the introduction's theorem.

This applies to the original conjecture in its full printed scope:

1. Encode the ones of `Delta` at positions `(a_i,b_i)` by the original
   paper's overlapping segments `[a_i,b_i+n]`.
2. Let `I` index the ones of the secluded submatrix and `J` the remaining
   ones. Seclusion says that no row and no column contains ones from both
   blocks. Thus no beginning and no end is shared between the blocks.
3. The later heredity theorem gives rigidity of the submultisegment on `I`.
4. Replacing its beginning and end points by their ranks, using the
   original dictionary at 1044–1108, gives exactly the incidence-submatrix
   representation and preserves rigidity. The later source's relabeling
   invariance, label `cor:relinv` at 1316–1326, states the same invariance
   in terms of the Hom and Ext relations.

Consequently, Lapid Conjecture 4.15 is `proved/literature` by this later
preprint. The match does not impose regularity, distinct endpoints within
blocks, a bound on the number of ones, or characteristic zero. The later
source predates the present campaign's independently constructed proof.

## Scope of the broader algebra statement

The later paper also contains a theorem encompassing the constructing
agent's announced general corner-defect inequality. This comparison uses
the theorem statement and the announced hypotheses only; it does not read
or audit either proof.

At 771–781, the proposition labelled `prop:twoblock` (two-block corank
inequality) considers a finite-dimensional algebra `A`, an `A`-bimodule
`D`, and a decomposition `1 = e_I + e_J`. Write `A_diag` for the sum of
the two diagonal corners, and `D_mix` for the sum of the off-diagonal
Peirce components. If `F` is an `A`-subbimodule of `D` contained in
`D_mix`, put `V = D/F`. If there is an `A_diag`-bilinear derivation
`f: A -> V` with image `V_mix`, then both of the paper's corank
invariants satisfy the sum-of-corner lower bound. In particular, an open
conjugation orbit descends to the corners. The single-element corank is
defined at 414–455 by the minimal corank of the commutator map.

For the announced specialization, take an ideal `J` of `A` and an
idempotent `e` central modulo `J`. Set `D = J`, `F = 0`, `e_I = e`,
`e_J = 1-e`, and `f = ad(e)`. Centrality modulo `J` gives
`A_mix = J_mix`. The derivation vanishes on `A_diag`, acts as `+1`
and `-1` on the two mixed components, and has image `J_mix`.
These signs remain invertible in characteristic two. Thus the proposition
applies and gives the announced corner-defect inequality. Nilpotence of
`J`, present in the constructing agent's statement, is not required by
this literature proposition. Accordingly, the reported broader statement
does not furnish a new unresolved target beyond the existing closure.

## Provenance and limits

The constructing agent reported that its proof was independently completed
and frozen before it saw the later source. Its announced file is
`../fresh/broad-second-pass/lapid-corner-rigidity-proof.md`, with reported
SHA-256 `a5bc0fdf404806d2d74a6c004956bc8250ae2518c09f31961f5db6b17df61b31`.
That proof was not opened or checked for this source screen. No claim is
made about novelty of its argument, and no source-proof comparison was
performed. The source closure means this target cannot count as a newly
settled conjecture in the current campaign.

Checked source hashes:

| Artifact | SHA-256 |
| --- | --- |
| Original v1 TeX | `20c640bdd6cc59f2bd899c666e3e9ecca251273fd7f0416dcf2c6d5e51e0c6ce` |
| Later v1 TeX | `45829acf8baadd565680155728efc6953ce5faf36e2acd26a20e1f65f968a9e4` |
| Later source archive, root acquisition | `1aa042ddb2476e92c3bdce45a4f0092cc279390b66043fc25e5f6f9608153cc1` |
| Later PDF, root acquisition | `819dc32461b8774de33e597115962782632f23fa8b230701ebe05d5226dd96c4` |

The original and later current-version histories were checked on the
official arXiv pages on 2026-09-27. The source comparison has no access
gap: both complete v1 TeX sources were available. The source's theorems
and standing assumptions were checked, not their proofs. Neither paper
had a journal reference on its current arXiv page; this note does not
claim a version-of-record comparison or exhaustive priority certification.
The provider results cover only the two resolved citation graphs, and
the supplemental web search was targeted. No new conjecture was discovered
or allocated during this literature task.
