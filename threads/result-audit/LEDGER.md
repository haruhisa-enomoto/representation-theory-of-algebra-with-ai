# Thread: result-audit

Status: dormant
Active mode: none
Last updated: 2026-07-20T11:23:59+09:00 by codex
Claim catalog: inline
Active state: none

## Owner direction

The owner authorized the finite Q0--Q12 queue and the one-off OD1 audit. All
are complete. No conditional/outside-layer audit, further phase, or paper
repair pass is authorized without a new owner instruction.

## Conventions

This is a correctness-audit thread, not a new-mathematics campaign. Source
claims retain the conventions of their home ledgers. Verdicts are claim-level:
`pass`, `pass with minor repair`, `gap/unverified`, `disputed`, or `refuted`.
A pass means an independent reconstruction of the stated claim and its actual
dependency closure; it does not mean `proved/owner-checked`. Literature inputs
pass only after exact statement, hypotheses, scope, and convention matching.
Computations are calibration or named-witness certificates, never proof
substitutes.

## Current theory map

The finite audit program is complete. Q0 separated the paper-core, substantive,
and technical P01 claims; Q1--Q5 audited the first OP theorem packages; Q6--Q12
audited pretorsion, residual, interaction, convex-geometry, invariant, and QH
packages; OD1 independently reconstructed the OP corank-three theorem. Most
packages pass with narrow scope or wording repairs. Every verdict is an agent
correctness judgment, and open extensions explicitly remain outside its
dependency closure.

## Durable claims

| ID | Audited package and exact scope | Status | Audit record |
|---|---|---|---|
| Q0 | P01 class-size and application triage | complete; owner accepted split | `2026-07-11-1331-q0-p01-scope-triage.md` |
| Q1 | P02 radical-square-zero OP theorem | pass with minor repair | `2026-07-11-1354-q1-radical-square-zero-audit.md` |
| Q2 | P04 universal low-rank coefficient formulas | pass with minor repair | `2026-07-11-1403-q2-low-coefficient-audit.md` |
| Q3 | P05 localization and faithful normal form | pass | `2026-07-11-1408-q3-localization-faithful-audit.md` |
| Q4 | P06 hereditary faithful/Bruhat/Schubert package | pass with minor repair | `2026-07-11-1415-q4-hereditary-schubert-audit.md` |
| Q5 | P07 bipartite faithful exp/log bridge | pass with minor repair | `2026-07-11-1421-q5-bipartite-log-bridge-audit.md` |
| Q6 | P11 exact pretorsion criterion | pass | `2026-07-11-1502-q6-pretorsion-criterion-audit.md` |
| Q7 | P12 pretorsion residual rigidity | pass | `2026-07-11-1510-q7-pretorsion-rigidity-audit.md` |
| Q8 | P14 hereditary residual--Cambrian theorem | pass | `2026-07-11-1525-q8-hereditary-residual-cambrian-audit.md` |
| Q9 | P18 meet/join and mixed-circuit package | pass with minor repair | `2026-07-11-1550-q9-meet-join-mixed-circuit-audit.md` |
| Q10 | selected P20 abstract convex-geometry theorems | pass with minor repair | `2026-07-11-1620-q10-convex-structure-audit.md` |
| Q11 | P21 meet-irreducibles, fringe, and convexity invariants | pass with minor repair | `2026-07-11-1638-q11-meet-irreducible-invariants-audit.md` |
| Q12 | P22 central QH-1 bridge | pass with minor repair | `2026-07-11-1655-q12-qh-bridge-audit.md` |
| OD1 | OP corank-3 coefficient theorem | pass with minor repair | `2026-07-12-1439-corank3-coefficient-audit.md` |

## Verdict details

Q1: **pass with minor repair** over an algebraically closed field. The formula and OP consequence independently reconstruct. Required repairs: narrow the generic-field ledger scope; restrict the separated-representation inverse claim; correct the simple-map argument; add idempotent lifting and the ORT grading reversal; fix the parabolic remark's vertex count/subgroup. The ORT dependency passes exact source audit in its algebraically closed Dynkin scope.

Q2: **pass with minor repair** over an algebraically closed field. Bottom ranks 0--3, top coranks 0--2, and OP for `n<=6` independently reconstruct. Repairs: field scope; explicit five-type/direct-sum closure lemma at rank 3; exact AR no-loop/trivial-valuation citations. Corank 3 was outside Q2 and subsequently passed OD1. Rank and corank four were also outside this audit verdict; the later theorem in `op-invariance` ID 35 is not certified by Q2.

Q3: **pass** over an arbitrary field. Bi-closure commutation, annihilator cells, localization, faithful principal filters, the global faithful equivalence, and the conditional self-injective reduction independently reconstruct. Localization is explicitly recorded as an equivalent-strength normal form, not independent progress toward OP.

Q4: **pass with minor repair** for the theorem portion, over an algebraically closed field. The sortable-support/Bruhat lemma, hereditary faithful and sincere identities, Schubert dictionary, type-A run classification, and two-run product formula independently reconstruct. Repairs: exact literature citations, Ringel Corollary 5 rather than Corollary 1 for the count, ORT field scope, and a `b>0` qualifier on the displayed two-run permutation. Type-D/E data remain computational-only and outside the proof verdict.

Q5: **pass with minor repair** as a field-free permutation identity, with the faithful-subcategory interpretation over the algebraically closed ORT scope. The final staircase/first-failure proof closes the earlier memo gaps without the scan encoding. Repair `lem:staircase` from `M>=2` to `M>=3` and handle `M=2` directly; the main theorem begins at `phi_3` and is unchanged. Novelty remains plausible, not certified.

Q6: **pass**. The exact criterion independently reconstructs in the clean form `r(X)=r(t(X))` and `f(t(X)) -> t(f(X))` an isomorphism; the original trace/inequality form is equivalent. The morphism axiom is automatic, every relative-exact sequence is forced canonical, and the functorial flag, residual-support formulas, opposite-algebra count invariance, and partner nonemptiness follow. The criterion is field-independent and does not require representation-finiteness; only a finite numerical count does. The CFY definitions and nonemptiness statement are exact-source matched in arXiv:2511.19223, but CFY does not state this criterion and the located source is a preprint rather than a published version.

Q7: **pass** in the representation-finite scope. Either residual equality for a pretorsion theory forces a strictly increasing sequence of lengths of indecomposables unless the trivial class is zero; both dual iterations reconstruct and representation-finiteness supplies the bound. Thus the residual-partner characterization, exclusion of nonclassical stable residual pairs, nested-torsion endpoint recovery, and `phi(T)=partial(T)` exactly on the torsion locus all follow. The nested and minimal-partner containments were rederived from Q6, so no additional CF/CFY literature input is needed.

Q8: **pass** over an algebraically closed field for simply-laced Dynkin quivers, with finite-dimensional right modules, a sink-first compatible Coxeter element, and right weak order. The two trace-theoretic BGP reflection branches independently reconstruct and match Reading's descent and parabolic-ascent recursions exactly. ORT's published quotient-closed coordinates and associated torsion pair then give `partial(C_w)=F_{pi_down^c(w)}` and `nabla partial(C_w)=C_{pi_up^c(w)}`. ORT and Reading are exact-source matched; the finite Weyl checks remain calibration only.

Q9: **pass with minor repair** for all five selected representation-theoretic pieces. The Nakayama meet theorem, mixed-root classification and sharp examples, image-pincer/splitting theorem, closure interaction diamond and relative co-Krein--Milman, and join/Hom-word geometry independently reconstruct. Repair M1's kernel choice by requiring it to contain the other chosen socle summands before maximal enlargement; qualify `coex(C) != empty` by `C != empty`. The arc-poset/Catalan/SYT statements pass, but the conditional both-sided strongly-QH interpretation remains outside this verdict.

Q10: **pass with minor scope repair** for the selected P20 blocks. Supersolvability is equivalent to dependency-graph acyclicity, with min-augmentation orders exactly topological orders; the circuit-straddling left-modular criterion passes; deletion-kernel quotient and forcing theorems, their closed forcing formula, the Boolean and semidistributive dichotomies, and canonical join representations all reconstruct. Narrow the bundled LM corollary: cycles obstruct an all-left-modular maximal chain, but a globally LM-free rank is proved only in named examples. Armstrong's min-augmentation/supersolvability input is exact-source matched.

Q11: **pass with minor repair**. Trace-bounded classes `K(x,H)` with `H` a coatom of `Lambda_x` are exactly the meet-irreducibles attached at `x`, including the map-perpendicular packaging and the simple/non-simple object-perpendicular distinction; the canonical fringe intersection and its droppability test reconstruct. The Helly, Radon, independence, and convex-dimension formulas and the top-length Caratheodory bound pass. Repair the exact Caratheodory formula to `max(1, maximum circuit-stem size)` under the paper's convention, and attribute the copoint-width theorem to Edelman--Saks rather than Edelman--Jamison. The exact Edelman--Saks bibliographic identity and theorem statement are source matched.

Q12: **pass with minor repair** for QH-1. Fac-shellings are exactly the maximal total right rejective chains of the Auslander algebra attached to total orders, hence exactly its right-strongly quasi-hereditary total orders. Iyama's quotient-closed/right-rejective theorem and Tsukamoto's total-chain/heredity-chain/right-strongly-QH equivalences are exact-source and convention matched; automatic cosemisimplicity independently reconstructs. Repair the converse wording: a general total rejective chain may skip several indecomposables and can be refined to a maximal one; it need not itself delete one indecomposable per step. The visibility lemma, TG2, and counting/mutation claims remain outside the verdict.

OD1: **pass with minor repair** over an algebraically closed field. The
corank-3 coefficient identity, its closed formula, and the resulting OP
corollary for `n<=7` independently reconstruct.  The dependency closure is
the complement-triple trace characterization, the undecorated
translation-quiver sliding-triangle identity, the projective-boundary and
general 2-cycle lemmas, the unit-trick bad-chain law, elimination of closed
mutual triples, and the already audited level-2 wall identity.  Repairs:
expand the exhaustive three-case characterization; replace the vague
no-loop attribution and cite trivial valuation exactly; spell out the
projective-injective boundary/unit-trick step for mutual triples; specify
that the closed formula sums `y` over nonprojectives.  The first source
note's separate clean bad-chain ladder theorem and all rank-4 assertions are
outside the verdict.  This audit is independent agent verification, not
owner checking.

Q0 owner decision (2026-07-11): the in-degree-one theorem now appears in
`op-invariance:4`; the branch-separated theorem is `op-invariance:3`.
The technical length-one three-arm calculation remains only in its historical
evidence and receives no separate work unless needed by a full string or
broader theorem.
A scope correction is required in the eventual paper: branch-separated
algebras contain only the in/out-degree-at-most-two acyclic
radical-square-zero subfamily, not every acyclic radical-square-zero algebra.

## Current opportunities

None.  Q0--Q12 and OD1 are complete.  Do not begin a
conditional/outside-layer audit, a new audit phase, or a paper-repair pass
without a new owner instruction.

## Corrections and durable obstructions

- A pass certifies only the selected theorem and its stated dependency
  closure.  It does not certify nearby extensions, novelty, publication
  readiness, or `proved/owner-checked` status.
- Equivalent-strength normal forms, computations, and milestone assertions do
  not substitute for reconstructing the selected theorem.
- Q12 does not certify the visibility lemma, TG2, or the QH
  counting/mutation corollaries.  OD1 does not certify rank four or the
  separate bad-chain ladder theorem.
- Phase-I paper repairs touched only results already present in the OP draft;
  the low-coefficient theorem was deliberately not added without a writing
  instruction.
