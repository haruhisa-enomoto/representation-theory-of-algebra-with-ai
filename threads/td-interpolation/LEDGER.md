# Thread: td-interpolation

Status: parked
Active mode: none
Last updated: 2026-07-20T11:23:59+09:00 by codex
Claim catalog: CLAIMS.md
Active state: none

## Owner direction

Theorem SP is a `PARKED HARD NUT` by owner direction on 2026-07-04. The
project pivoted to the relative program; no further particular-algebra
computations and no quiver-free CFY route are allowed. The frozen 286-lattice
evidence base is calibration only. Resume SP or the remaining general-theory
questions only on owner request.

## Conventions
- `A` rep-finite artin algebra; computations exact over GF(2), right modules, maps along arrows; recorded outputs field-independent for the algebras used.
- `D` = set of AR conflations ("walls") indexing exact structures via closed subfunctors `F_D ⊆ Ext¹` (Enomoto arXiv:1705.02163; BHLR 1809.01282): ξ ∈ F_D iff its defect's simple constituents are indexed by D.
- `T_D` = additive subcategories closed under **all quotients** + **all
  `F_D`-extensions**; closure only under the selected AR sequences is strictly
  weaker. `T_∅ = L_Q(A)`, `T_all = tors A`; monotone decreasing in D.
- `ex(C)` = indecomposable split projectives of C (epis from C onto them split; summands of the minimal Fac-cover, Auslander–Smalø); D-independent.
- `M[i,j]` = interval module; `w(M)` = wall at M; `Λ = k(1→2, loop)/rad²` (owner's algebra).
- Frozen evidence base (owner steering 2026-07-03): `k[x]/x³`, linear A2, A3 (RR + zigzag RL), A4 (all 4 orientations), Λ — 286 lattices (278 A-series/k[x]/x³), every wall-subset. Some source memos instead say 294, so 286 is the canonical count and the discrepancy must not be used as evidence.
- Memos cited by FILENAME (CODEX.md numbering is forked). Primary consolidated brief: `archive/2026-07-11-structural-reset/agents/exact_structure_interpolation_summary.html` (= SUMMARY below); SP skeleton: `archive/2026-07-11-structural-reset/agents/sp_theorem_skeleton.html` (= SKELETON).

## Current theory map

The exact-structure cube interpolates `L_Q(A)` to `tors A` via the lattices
`T_D`, with defect activation controlling membership and escape hypergraphs
controlling copoints. D-bricks and fusion classes organize canonical
join-irreducibles, while cover-local D-brick/copoint uniqueness gives the exact
semidistributivity criterion. Theorem SP predicts that lower covers of every
`C` are in bijection with the D-independent split projectives `ex(C)`. Its
endpoints and assembly are established, but the proof remains parked at two
Lemma-A configurations `(T2)/(S1)` and Lemma B. The A4-RLR faithfulness datum is
still disputed and must be adjudicated before any general injectivity claim.

## Durable claims

Exact statements, statuses, and evidence for 39 stable claim IDs are in
[`CLAIMS.md`](CLAIMS.md). Historical references to a ledger row mean the
claim with that ID in the catalog.

## Current opportunities

Thread is parked. This is a re-entry map, not active authorization.

| ID | Parked question | Current leverage | Exact obstruction / discriminator |
|---|---|---|---|
| P1 | Theorem SP (row 27) | Rows 29--33 and 36 assemble the theorem once the residues close. | Lemma A configurations `(T2)/(S1)` (row 34) and Lemma B (row 35). |
| P2 | Faithfulness of `D -> T_D` | Wall activation is explicit and the frozen stored families are complete. | Resolve the A4-RLR certificate/summary contradiction in rows 6--7. |
| P3 | Hereditary gradedness and no-fusion | Exact small-type laws and D-brick machinery are available. | A structural argument beyond the frozen census. |
| P4 | General tower depth / wall absorption | Escape calculus records deep towers and wall-created copoints. | Prove unboundedness or characterize absorbed AR walls without new blind sweeps. |
| P5 | Higher shadow theory | Support envelopes and three-shadow ports constrain the residue. | Injectivity-side or dual control not blind to isotypic multiplicity. |

## Corrections and durable obstructions

- **Quiver-free CFY proof / junction dichotomy** — owner-declined 2026-07-02 ("attacked at length before, no meaningful result"). archive/2026-07-11-structural-reset/agents/codex/2026-07-02-2208-exact-structure-interpolation.md (header).
- **Further per-algebra sweeps / QPA backend (algebra B, bowtie, A5)** — owner-declined 2026-07-03. archive/2026-07-11-structural-reset/agents/codex/CURRENT-RESEARCH-DIRECTIONS.md.
- **Per-junction SD phase laws as general laws** — refuted on every non-linear A4 orientation (row 12).
- **δ_D-bookkeeping `#MI = #JI + #unresolved`** — refuted (copoint splitting, row 13); SUMMARY §8.
- **SD∧ detected by multi-add covers** — refuted, 158/272 (SD∨ variant 126/272), exceptions both directions. archive/2026-07-11-structural-reset/agents/codex/2026-07-03-0605-escape-calculus-verified.md §3; data/relative_copoint_local.json (`cover_sd.sdmeet_vs_multiadd`); archive/2026-07-11-structural-reset/scripts/python/relative_copoint_local.py; SUMMARY §8.
- **Bounded Fac/Filt_D normal form (depth ≤3)** — refuted, depth-4 witness (row 14).
- **J-C / J-B / J-C′ labeling routes** — refuted (rows 20–21); the 278-lattice base was too thin to catch these, Λ did.
- **Unique-maximal-avoider without the `⊇ ex(C)∖{x}` condition** — refuted, 6,001/53,689 violations, already in tors A2. archive/2026-07-11-structural-reset/agents/codex/2026-07-03-0935-sp-proof-campaign.md.
- Lemma B requires `U` to contain `ex(C) minus {x}`. Support envelopes are
  multiplicity-blind and do not imply this residue.
- **One-end absorption** — refuted 7,559/7,572. archive/2026-07-11-structural-reset/agents/codex/2026-07-03-0935-sp-proof-campaign.md.
- **Single-removal proof of SP** — impossible: split projectives CAN be D-produced (Λ, D={X-wall}, `P2 ∈ cl_D(mod Λ ∖ P2)`). archive/2026-07-11-structural-reset/agents/codex/2026-07-03-0910-split-projective-down-degree.md.
- **Literal sandwich transport of endpoint proofs** — fails: covers do not transport between `T_D` and `L_Q` (Λ witness). archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1420-sandwich-dichotomy.md.
- **Counting fix for the (T2) substitution engine** — fails: contamination and summand counts grow at the same exponential base. archive/2026-07-11-structural-reset/agents/codex/2026-07-04-1800-lemma-a-fresh-assault.md.
- **Imported tools for Lemma A** (co-KM embeddings, pincer, minimal-root descent) — all blocked (mono-splitting absent below E-level; no Sub-closed side; pushout obstruction). archive/2026-07-11-structural-reset/agents/codex/2026-07-04-1800-lemma-a-fresh-assault.md.
- **The NF normal form of archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1010-extreme-firing-lemmas.md** — had a real gap (sub-ends of chains need not stay in add of the chain); superseded by NF′/Lemma Q2 (valid only for split-projective generators). archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1035-ae-ex-reduction.md.
- **Per-session Lemma-A failed fixes** (do not retry): pushing out to kill sub-end x-copies / padding schemes (archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1130-lemma-a-cover-reduction.md §3); Q2-resolved-as-deflation (false at the split end), epi-from-a-U-module-onto-x contradiction shape (extremality forbids it outright), pushout along the full Q2-cokernel (archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1240-trace-pumping.md); Hom_{C̄}-counting conservation, C̄-epi covers, trace/Hom-vanishing between-classes (archive/2026-07-11-structural-reset/agents/codex/2026-07-03-1330-squeeze-and-cbar.md).
