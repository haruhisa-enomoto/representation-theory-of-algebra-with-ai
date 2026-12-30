# Stratum P-38: chi-integrality certifies 9,007 census rows both-side infinite

Date: 2026-07-29T11:58:56+09:00
Agent: claude
Thread: gorenstein-symmetry-proof

The claim-42(2)/claim-44 Cartan system, applied as a CERTIFICATE
across the entire homogeneous census of the counterexample thread.
If `id(_A A) < ∞` then `C^T x = C 𝟙` has the integer solution
`x = χ`; the mirror system `C x' = C^T 𝟙` (Cartan of `A^op` is
`C^T`) plays the same role for `id(A_A)`. Contrapositive: a system
with NO integer solution certifies that side's self-injective
dimension INFINITE — no resolutions, no syzygies, only the Cartan
matrix.

For length-homogeneous ideals the Cartan matrix is pure key
arithmetic: `dim e_v A e_w = [v=w] + #arrows(v→w) + Σ_d
(#paths_d(v→w) − rank(ideal component))`, `d` below the Loewy
length. So the sweep needs no engine at all.

## Computation (verified-computationally, exact scope)

Program:
`experiments/gorenstein-symmetry-proof/chi-integrality-certificates-census.py`
(pure integer arithmetic; Smith-form integer solvability). Scope:
EVERY row of every homogeneous census stratum file — 37 files,
23,519 rows: GS-1, GS-2, GS-4, GS-5, GS-6, GS-7, GS-8, GS-11;
GF(2) and GF(3); Loewy 4 and 5; two, three and four simples.
Validation, all asserted: (i) every of the 2,803 Gorenstein rows
has both systems solvable (a single failure would falsify the
pipeline); (ii) all 35 id-2 anchors reproduce their stored `χ`
vectors exactly (pinning the orientation convention via the
asymmetric LT value `(3, −7)`); (iii) on every one of the 23,519
rows, `Σ_{v,w} C_{vw}` equals the stored algebra dimension. Data:
`data/gorenstein-symmetry-proof/chi-integrality-certificates-census.json`
(includes the full one-sided target list with keys).

## Result

| class | rows |
|---|---|
| total censused rows | 23,519 |
| Gorenstein (validation set) | 2,803 |
| certified BOTH-side infinite — DECIDED, GSC vacuous | 9,007 |
| one side certified infinite (target list) | 2,810 (1,537 left + 1,273 right) |
| no information | 8,899 |

- 43% of the census's 20,716 undecided rows are now DECIDED with a
  certificate: both self-injective dimensions infinite, GSC holds
  vacuously. The bounded-syzygy "undecided" verdicts are upgraded.
- The 2,810 one-sided rows are the new priority hunt list: one side
  is already certified infinite, so such a row is a GSC
  counterexample IFF its open side has finite self-injective
  dimension. (The open sides all failed to terminate within syzygy
  bound 8, consistent with infinite; nothing is proved there yet.)
- The no-information class (8,899) keeps both sides open as before.

Orientation caveat and resolution: left/right assignment rests on
the census's shared component convention (all stratum scripts group
path components by (source, target) through the same stratum-1
lineage), pinned against the engine by the 35-anchor reproduction.
The both-infinite class is orientation-invariant regardless.
Addendum (same day): engine cross-check on three asymmetric 3CDD
Gorenstein rows — the arithmetic Cartan equals the port's
projective dimension-vector matrix directly (transpose match
false), so the side labels are hardened on three-vertex territory
too.

## Canonical implications

- Claim 45 (new): the certificate sweep and its counts.
- The counterexample thread's census tables should treat
  `certified_both_infinite` rows as closed (GSC-conform), and any
  future stratum should run this filter FIRST — it decides rows for
  free before any syzygy iteration.

## Frontier

1. The 2,810-row target list: probe open sides with the pd-filter
   (P₃ = 0 at depth 3 decides id ≤ 2 instantly) and with deeper
   syzygy bounds; any finite open side is a counterexample.
2. Sharper Cartan obstructions: the integer system used only
   `x = χ` existence; `χ` must ALSO satisfy sign/support conditions
   (claim 42(5): not all-nonpositive; claim 30(c) socle pins) —
   further certificates may fall out.
3. Carried: horn kills; cubic-extension sweep (P-37, running).
