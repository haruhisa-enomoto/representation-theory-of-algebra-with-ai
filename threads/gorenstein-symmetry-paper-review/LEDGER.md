# Thread: review of arXiv:2607.28011

Status: complete (v1 audit resolved negatively 2026-08-08; arXiv:2607.28011v2 withdrawn; GSC subsequently refuted over every field, Dec 2026)
Active mode: none
Last updated: 2026-12-30 (post-refutation sync)
Claim catalog: inline
Active state: none
Campaign contract: [`CAMPAIGN.md`](CAMPAIGN.md)

## Paper attribution — 1 October 2026

The official arXiv record marks Li’s 2607.28011v2 withdrawn for an error in the proof. The existing negative v1 review is preserved; no new proof audit was performed.

Statement and version comparisons: [gorenstein](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#gorenstein). Proofs were not audited in this update.

## Owner direction

Audit Weiqing Li's claim in arXiv:2607.28011 that the Gorenstein Symmetry
Conjecture is proved. The goal is achieved only by a concrete, checkable gap
list showing that the conjecture remains unproved by this paper, or by a
thorough verification of the proof and its load-bearing references sufficient
for very high confidence that the conjecture is proved.

## Conventions

- Audit target: arXiv:2607.28011v1, submitted 2026-07-30.
- The paper writes all modules as right modules and obtains left-module
  statements over the opposite ring.
- `GSC(Λ)` means
  `id(Λ_Λ) < infinity <=> id(_Λ Λ) < infinity`.
- Exact TeX line locators refer to
  `references/items/arxiv/2607.28011v1/source/2026-2.tex`.

## Current theory map

The author formally withdrew the article in arXiv:2607.28011v2 on
2026-07-31, reporting an error in the proof. The
[public withdrawal record](https://arxiv.org/abs/2607.28011v2) was checked
on 2026-09-08; the [classical-conjecture status note](../homological-implications/notes/2026-09-08-164107-classical-homological-conjectures-status-and-focus.md)
records this publication-status correction. The mathematical audit below
continues to concern v1. *(Note: GSC itself has since been refuted over every field in [`hexagon:2612.01488v1`](https://hexagonmath.org/2612.01488v1) / `PALOMAR-2026-12-23-000024`; see [`gorenstein-symmetry-counterexample`](../gorenstein-symmetry-counterexample/LEDGER.md).)*

The v1 proof is invalid. Its Corollary 2.5 claims that a simple module in
`^perp(X^perp)` must be a direct summand of one member of `X`. The claim is
false for

```text
R = k[t]/(t^3),  X = {R, R/(t^2)},  S = R/(t).
```

There is an exact sequence

```text
0 -> R/(t^2) -> R direct-sum S -> R/(t^2) -> 0,
```

which shows `S in ^perp(X^perp)`, while `S` is a summand of neither member
of `X`. The false corollary is used at the only step proving finite
Gorenstein-injective dimension for all simples; Theorems 3.8 and 3.9
therefore do not follow. Full proof and locators:
[`2026-07-31-130459`](notes/2026-07-31-130459-false-filtration-corollary-breaks-the-proof.md).

The final Beligiannis closure premise is valid in substance via Proposition
3.8(i), despite v1 citing part (iii). It does not repair the false
filtration argument. (This audit refuted only v1's claimed proof; GSC itself
was subsequently refuted over every field in December 2026 via
`hexagon:2612.01488v1` / `PALOMAR-2026-12-23-000024`.)

The most natural attempted repair also stops at a known open boundary.  A
uniform finite bound on the Gorenstein-injective dimensions of all
`overline(U)` factors would pass through extensions, filtrations, and
retracts and would indeed prove finite Gorenstein-injective dimension for a
simple.  But Holm's equality `FGID=FID`, together with Matlis duality for
Artin algebras, identifies the standard global source of exactly this bound
with the opposite-side big finitistic dimension.  No such uniform estimate
follows in v1 from the one-sided regular-module hypothesis.  See
[`2026-08-08-121416`](notes/2026-08-08-121416-uniform-filtration-repair-is-big-finitistic.md).

## Durable claims

| Claim | Status | Exact statement | Evidence |
|---|---|---|---|
| R1: v1 Corollary 2.5 | refuted | The assertion that every simple `S in ^perp(X^perp)` is a direct summand of a member of `X` is false, already for `R=k[t]/(t^3)` and `X={R,R/(t^2)}`. | [`2026-07-31-130459`](notes/2026-07-31-130459-false-filtration-corollary-breaks-the-proof.md) |
| R2: claimed GSC proof | proved/agent | arXiv:2607.28011v1 does not establish GSC: Theorem 3.5(2) uses R1, and Theorems 3.8 and 3.9 depend on Theorem 3.5(2). | [`2026-07-31-130459`](notes/2026-07-31-130459-false-filtration-corollary-breaks-the-proof.md) |
| R3: pure-submodule premise | proved/literature | For an Artin algebra, the class of Gorenstein-injective modules is closed under pure submodules; Beligiannis Proposition 3.8(i) proves the corresponding CoCohen--Macaulay class is definable. | Beligiannis, J. Algebra 288 (2005), Proposition 3.8(i); source check in [`2026-07-31-130459`](notes/2026-07-31-130459-false-filtration-corollary-breaks-the-proof.md) |
| R4: uniform-filtration repair | proved/agent | A uniform finite Gorenstein-injective bound on `overline(U)` would repair the filtration step, but the standard global bound is `FGID_right(Lambda)=FID_right(Lambda)=Findim(Lambda^op)`. The stated one-sided hypothesis does not provide this big-finitistic bound. | [`2026-08-08-121416`](notes/2026-08-08-121416-uniform-filtration-repair-is-big-finitistic.md) |

## Current opportunities

None (v2 is a withdrawal notice, and GSC has since been refuted over every field in `hexagon:2612.01488v1` / `PALOMAR-2026-12-23-000024`).
