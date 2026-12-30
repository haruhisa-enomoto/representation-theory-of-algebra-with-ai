# Thread: review of arXiv:2608.20722

Status: complete (v1 whole-paper audit passed 2026-08-24)
Active mode: none
Last updated: 2026-10-01T23:03:15+09:00 by /root (paper attribution only)
Claim catalog: inline
Active state: none
Campaign contract: [`CAMPAIGN.md`](CAMPAIGN.md)

## Paper attribution — 1 October 2026

Chang–Tang’s arXiv:2608.20722v2 retains the full-rank and almost-full-rank counterexample statements. The existing audit is of v1; no proof-audit verdict is transferred to the revision.

Statement and version comparisons: [tilting](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#tilting). Proofs were not audited in this update.

## Owner direction

Audit Wen Chang and Quanyu Tang, *Tilting Completion and Full-Rank
Self-Orthogonal Modules*, arXiv:2608.20722, verify its proof and load-bearing
references, and determine its exact consequences for the repository's
homological-conjecture map and frozen FD Atlas questions.  Preserve the exact
source version so that later revisions can be compared before inheriting the
audit verdict.

On 2026-08-24 the owner upgraded this directed investigation to a
full-resolution campaign.  Completion requires a whole-paper mathematical
audit and an owner-facing report establishing either that the proof is sound
or the exact gaps and their downstream scope; the precise mandate is
[`CAMPAIGN.md`](CAMPAIGN.md).

## Conventions

- Audit target: arXiv:2608.20722v1, announced 2026-08-24.
- The paper uses finite-dimensional left modules; its comparison with
  Enomoto's right-module conventions passes to the opposite algebra.
- A pretilting module has finite projective dimension and vanishing positive
  self-Ext.  It is tilting when it additionally gives an `add(T)`-coresolution
  of the regular module.
- `|T|` counts isomorphism classes of indecomposable summands of a basic
  representative, and `n(A)` counts isomorphism classes of simple modules.
- Exact TeX line locators refer to
  `references/items/arxiv/2608.20722v1/source/Tilting-completion-self-orthogonal.tex`.

## Current theory map

The audited paper takes a full-rank non-silting presilting complex arising
from Krah's maximal non-full exceptional collection and transfers it to a
faithful full-rank pretilting module `M` over a basic connected
quasi-hereditary complex algebra `B`, without creating a tilting completion.
The complete v1 proof and source audit found no mathematical gap and gives the
following repository consequences.

```text
FDA23-054 (full-rank finite-pd selforthogonal => tilting)      refuted
RankWT_all = SWC_all                                          refuted
SFC_all                                                       refuted
RankWT_fd-all <=> SFC_fd-all            universal only; algebra may change
```

Here the first two universal nodes with suffix `_all` retain the repository's
all-Artin-algebra scope and are refuted because the examples are
finite-dimensional complex algebras.  The equivalence proved by the paper is
recorded with the new `_fd-all` qualifier because its reverse construction is
proved only over all finite-dimensional algebras over fields.  That reverse
direction replaces the algebra by a one-point extension.

The paper separately constructs a basic pretilting module with `n-1`
summands and no tilting completion.  This answers its completion question
`(C_{n-1})`, but does not refute the frozen Atlas assertion `FDA23-056` that
an almost-complete tilting module has only finitely many complements: zero
complements is finite, and the paper deliberately uses the weaker term
"almost-tilting" for a pretilting module not assumed to be partial-tilting.

The neighboring nodes remain logically unresolved by the claimed examples:

- `SτC_all` remains open; the paper records that its full-rank module is not
  tau-rigid and hence is not tau-tilting.
- The ordinary Wakamatsu Tilting Conjecture `WTC_all` remains open; the paper
  explicitly distinguishes its counterexample to `SWC` from a Wakamatsu
  tilting module of finite projective dimension.
- `FDA23-048` and `FDA23-049`, the summand bounds `|T| <= n(A)`, are not
  refuted because the constructed modules have equality.
- `FDA23-057` is not decided because the module is not asserted to be the
  dual regular module.
- The full-rank presilting input strengthens the module-level relevance of
  `gorenstein-symmetry-proof:11`, but the quasi-hereditary examples have
  finite global dimension and do not decide Gorenstein symmetry.

## Durable claims

| Claim | Status | Exact statement | Evidence |
|---|---|---|---|
| P1: full-rank tilting-completion counterexample | proved/literature | There is a basic connected quasi-hereditary complex algebra `B` with a faithful basic pretilting module `M` satisfying `|M|=n(B)` but admitting no tilting completion. | [Complete v1 audit](notes/2026-08-24-113514-v1-complete-proof-audit.md); Chang--Tang, arXiv:2608.20722v1, TeX lines 239--245 and 576--829 |
| P2: self-orthogonal conjecture counterexamples | proved/literature | There are counterexamples over basic connected quasi-hereditary complex algebras to the all-Artin `RankWT_all=SWC_all` and `SFC_all` nodes; the latter counterexample also has finite projective dimension. | [Complete v1 audit](notes/2026-08-24-113514-v1-complete-proof-audit.md); Chang--Tang, arXiv:2608.20722v1, TeX lines 250--299 and 830--1440 |
| P3: finite-dimensional universal equivalence | proved/literature | Over all finite-dimensional algebras over fields, `RankWT_fd-all <=> SFC_fd-all`; the reverse direction is universal only and replaces the algebra by a one-point extension.  No reverse implication at all-Artin scope is asserted. | [Complete v1 audit](notes/2026-08-24-113514-v1-complete-proof-audit.md); Chang--Tang, arXiv:2608.20722v1, TeX lines 1166--1438 |
| P4: almost-full-rank completion counterexample | proved/literature | There is a basic connected quasi-hereditary complex algebra `Lambda` with a basic pretilting module `L` satisfying `|L|=n(Lambda)-1` and admitting no tilting completion. | [Complete v1 audit](notes/2026-08-24-113514-v1-complete-proof-audit.md); Chang--Tang, arXiv:2608.20722v1, TeX lines 306--313 and 1440--1721 |

## Current opportunities

- If arXiv posts a later version, diff its mathematical source against v1 and
  audit only the changed dependency cone before inheriting this verdict.
- Preserve the finite-dimensional/all-Artin and fixed/universal scope guards
  when using the new equivalence in another implication argument.
