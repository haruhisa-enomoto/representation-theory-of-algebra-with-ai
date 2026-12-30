# Stratum P-39: chi-integrality closes 89% of the extension censuses

Date: 2026-07-29T12:03:11+09:00
Agent: claude
Thread: gorenstein-symmetry-proof

Completes P-38 over the single-line degree-3 extension files. An
extension row's Cartan matrix is its anchor's with the extended
component's rank bumped by one (the added line is independent by
construction), so the claim-45 certificate is again pure key
arithmetic.

## Computation (verified-computationally, exact scope)

Program:
`experiments/gorenstein-symmetry-proof/chi-integrality-certificates-extensions.py`.
Scope: every row of every extension census file (extension1–9;
the two Loewy-5 files are empty): 7,071 rows over GF(2) and GF(3),
two and three simples. Validation asserted per row: Cartan entries
sum to the stored algebra dimension; the 5 Gorenstein extension
rows pass both systems. Data:
`data/gorenstein-symmetry-proof/chi-integrality-certificates-extensions.json`.

| file | rows | both-∞ certified | one-sided | no info |
|---|---|---|---|---|
| ext1 (GS-1/2 anchors, GF2) | 397 | 318 | 75 | 4 |
| ext2 (3CD, GF2) | 4 | 4 | 0 | 0 |
| ext3 (GF3 two-vertex) | 460 | 0 | 456 | 2 |
| ext4 (GS-7, GF2) | 778 | 752 | 0 | 25 |
| ext5 (GF3 LL/LT) | 28 | 4 | 0 | 24 |
| ext8 (GS-8, GF3) | 5,212 | 5,124 | 0 | 86 |
| ext9 (slow-undecided, GF2) | 192 | 110 | 18 | 64 |
| totals | 7,071 | 6,312 | 549 | 205 |

## Headline

- 89% of the 7,066 undecided extension rows are now DECIDED:
  both self-injective dimensions infinite, GSC vacuous. The
  census's empirical law "a single extra relation line pushes both
  sides to non-termination together" (GS-2E, GS-6E, GS-8E, GS-9
  observations) is now a CERTIFIED fact on those rows: the
  Gorenstein anchors are integrality-tight — one rank bump breaks
  integer solvability of both Cartan systems almost always.
- ext3 is the striking outlier: 456 of its 460 rows are
  ONE-side-certified (rank bump breaks exactly one system) — the
  GF(3) two-vertex extension territory is now the densest
  one-sided target region known (a row there is a counterexample
  iff its open side is finite; all open sides ran past syzygy
  bound 8).
- Combined with P-38: 15,319 census rows certified both-infinite,
  3,359 one-sided targets across the whole homogeneous campaign.

## Canonical implications

- Claim 46 (new): the extension-file sweep.
- The ext3 block joins the claim-45 target list at the front of
  the queue.

## Frontier

1. Probe the 3,359 one-sided targets' open sides: deeper syzygy
   bounds on the slow-growth subset; any finite open side is a
   counterexample. Their finite side, if any, must have id ≥ 9
   (census bound-8 non-termination), so the n = 2 machinery does
   not apply there — general-n sieves only (claims 13, 22).
2. Carried: P-37 cubic-extension sweep (running); horn kills.
