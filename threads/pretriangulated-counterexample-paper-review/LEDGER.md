# Thread: review of arXiv:2608.09777

Status: complete (v1 audit passed 2026-08-20)
Active mode: none (initial audit and repository-conjecture transfer assessment complete)
Last updated: 2026-08-11T22:51:07+09:00 by codex
Claim catalog: inline
Active state: none

## Owner direction

Audit Xiao-Wu Chen, Jian Liu, Xue-Song Lu, and Chencheng Zhang,
*A pre-triangulated category which is not triangulated*, arXiv:2608.09777,
determine whether its counterexample is correct, and maintain the result in a
new durable thread with an owner-facing report. Later arXiv versions should be
checked before inheriting the v1 verdict.

The owner subsequently asked for the constructional lesson for homological
conjectures already tracked in this repository, explicitly excluding a search
for further pre-triangulated nontriangulated categories.

## Conventions

- Audit target: arXiv:2608.09777v1, submitted 2026-08-10.
- A pre-triangulated category here means a Puppe triangulation satisfying
  Verdier `TR1--TR3`; triangulated means that `TR4` also holds.
- The construction uses finite-dimensional right modules over the type-`A_5`
  preprojective algebra `Lambda=Pi(A_5)` over `F_2`.
- `Sigma=(-)_nu` is twisting by the graph-reflection automorphism.
- Exact TeX locators refer to
  `references/items/arxiv/2608.09777v1/source/2026CLLZ.tex`.

## Current theory map

The v1 counterexample passes audit. Heller's parametrization supplies a
pre-triangulation from a twisted comparison

```text
theta_epsilon = (Id+Delta) theta_0 : Sigma -> Omega^(-3),
```

where `Delta` is the square-zero natural transformation supported on the
two-periodic orbit `{M,Omega(M)}`. The auxiliary Auslander--Reiten modules
`A,B` force a boundary which cannot satisfy the four-by-four lemma: any
completion would make the untwisted row `T_M` distinguished for the twisted
comparison, forcing

```text
(Id_M+rho) theta_0,M = theta_0,M
```

with `rho!=0`, a contradiction. Therefore `TR1--TR3` hold and `TR4` fails.

All finite module claims for `M,A,B` were independently reproduced with QPA
over `GF(2)`. The v1 proof has a repeated-Hom typo and two compressed
expository steps, but no fatal mathematical gap. Full details are in the
[`owner-facing report`](REPORT.md), the
[`v1 proof audit`](notes/2026-08-11-145830-v1-proof-audit.md), and the
[`computation record`](../../results/pretriangulated-counterexample-paper-review/v1-module-data.md).

Historically, this confirms Beligiannis Conjecture 9.9, attributed to Keller
and Neeman, which predicts the existence of such a counterexample. It refutes
the opposite naive universal assertion that the octahedral axiom is a formal
consequence of `TR1--TR3`.

For repository conjectures, the transferable datum is the localized
unipotent coherence twist, not the particular algebra.  A direct transfer is
impossible because the twist changes no ordinary Hom or Ext groups and its
failure of `TR4` prevents realization as an ordinary stable or derived
category.  The closest target is the Periodicity Conjecture, whose obstruction
is likewise an outer monodromy preventing objectwise periodicity from becoming
a bimodule period.  The exact ranking, realization gate, and the closed first
Cartan deformation test are in the
[`transfer note`](notes/2026-08-11-221752-transfer-principle-for-repository-homological-conjectures.md).

The categorical level of the realization gate is now explicit. The unit
`1+Delta` is a stable-center 2-automorphism of the identity, whereas the
Periodicity obstruction is a 1-automorphism class in `Out(A)` which must occur
as an actual bimodule-syzygy twist. In characteristic zero `1+Delta` would
have infinite order, but it does not automatically deloop to such an outer
automorphism. Moreover the Extension Conjecture's one-interval branch is
intrinsically formal, so no analogous higher-coherence deformation exists
there. See the
[`stable-center delooping obstruction`](notes/2026-08-11-225107-stable-center-twists-do-not-deloop-automatically.md).

## Durable claims

| Claim | Status | Exact statement | Evidence |
|---|---|---|---|
| R1: v1 pre-triangulated counterexample | proved/literature | Over `F_2`, the category of finitely generated projective right modules over `Pi(A_5)`, with graph-reflection suspension and the Heller pre-triangulation defined by `theta_epsilon`, satisfies `TR1--TR3` but not `TR4`. | Chen--Liu--Lu--Zhang, arXiv:2608.09777v1, TeX lines 332--417, 590--808, and 922--1108; [v1 proof audit](notes/2026-08-11-145830-v1-proof-audit.md) |
| R2: finite module package | verified-computationally | For the paper's right `Pi(A_5)`-modules `M,A,B` over `GF(2)`, all stated two-periodicity, stable-Hom, and stable-endomorphism claims used in the relative-filler proof hold; exact invariants are in the computation record. | [QPA computation record](../../results/pretriangulated-counterexample-paper-review/v1-module-data.md) |
| R3: historical conjecture relation | proved/literature | Beligiannis Conjecture 9.9 asserts existence of a stable Frobenius category whose induced Puppe triangulation is not Verdier triangulated; its following remark identifies nonexistence with the universal assertion that every Puppe triangulation is Verdier triangulated. | Beligiannis, *Relative homological algebra and purity in triangulated categories* (2000), Conjecture 9.9 and Remark 9.10; exact derivative locators in the [v1 proof audit](notes/2026-08-11-145830-v1-proof-audit.md) |

## Current opportunities

- Check any later arXiv version against the v1 orbit twist, complete-horseshoe
  strictification, and relative-filler argument before changing R1's evidence
  version.
- No further correctness-audit step remains for v1. Thread closure or another
  owner-priority change remains an owner disposition.
- For a Periodicity transfer, seek a characteristic-zero ordinary algebra
  whose actual bimodule-syzygy twist is infinite-order unipotent; a stable
  natural transformation without an associative realization is insufficient.
  Concretely, the stable-center unit must first deloop to an infinite-order
  stably inner outer automorphism and then be identified with the actual
  syzygy twist.
- For an Extension transfer, do not use the intrinsically formal one-interval
  Pagoda branch; any Heller-style higher-coherence freedom must lie in the
  multi-interval coupling and still satisfy ordinary finite-dimensional
  realization.
