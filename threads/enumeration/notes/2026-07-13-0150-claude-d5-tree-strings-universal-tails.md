Date: 2026-07-13 01:50 JST
Agent: claude
Type: computation

# D5 image-closed counts; tree string census; universal R_I tails

Completes round 4 (notes 2026-07-13-0100/-0120). Recorded runs:
`tree_string_census_v1` (paired); D5 values from the certified engine
(scratch run recorded here as the certificate; the experiment
`dynkin_d_li_census.py D5` reproduces them, all orientations, given
~40 min).

## 1. D5: first image-closed counts

|L_Q| = |L_S| = 1920 = |W(D5)| at both computed orientations (ORT
sanity). New counts:

- D5 all-in (arms toward branch): |L_I| = 182144,
  R_I = [1, 20, 176, 914, 3197, 8121, 15723, 24005, 29654, 30260,
  25975, 19089, 12217, 6905, 3471, 1548, 604, 200, 53, 10, 1]
- D5 linear-ish (0→1, 2→0, 0→3, 3→4): |L_I| = 128704,
  R_I = [1, 20, 160, 744, 2354, 5533, 10207, 15316, 19150, 20299,
  18483, 14605, 10090, 6118, 3253, 1507, 600, 200, 53, 10, 1]

## 2. UNIVERSAL R_I TAILS (observation)

The top R_I coefficients stabilize across algebras: corank 1 =
#(proj ∪ inj) (the corank-1 law of note 0120 §2, = 10 here); corank 2 =
53 and corank 3 = 200 for BOTH D5 orientations — and corank 2 = 53
already appeared at every non-linear A5 orientation. Together with the
A5/D4 data this strongly suggests EXTREME-COEFFICIENT THEOREMS for R_I
(corank-k coefficients given by local module-theoretic counts),
paralleling the bh-campaign's bottom-rank/top-corank theorems for R_Q.
Concrete conjecture shape: corank-2 coefficient = a function of
(#proj∪inj choose 2)-type local data; 53 = C(10,2) + 8 = 45 + 8 (8 =
#? — undetermined; needs the deletable-pair analysis, which belongs to
the image-closed thread's structure theory; the DATA is recorded here).

## 3. Tree string algebras (owner-requested class; recorded census)

Tree string algebras are thin (walks on trees don't repeat vertices),
so the round-1 engine covers them; builder + validation in
`subcat.thinreps.tree_string_algebra`. Census (`tree_string_census_v1`):

| case | #ind | \|L_Q\| | \|L_I\| | R_Q palindromic |
|---|---|---|---|---|
| star3 2-in-1-out rad² | 8 | 72 | 200 | yes |
| star3 2-in-1-out gentle | 9 | 96 | 352 | yes |
| star4 2-in-2-out rad² | 11 | 288 | 1264 | yes |
| star4 gentle CROSSING | 13 | 504 | 3312 | NO (83 ≠ 82 at center) |
| caterpillar gentle (6 vx) | 16 | 1920 | 19776 | yes |
| E6-shape gentle (6 vx) | 19 | 3600 | 86176 | yes |

Observations:
- |L_Q| = |L_S| in every case — the OP count identity holding on tree
  string algebras (data for op-invariance; their string campaign owns
  the proof question).
- The star4 gentle crossing case IS (an incarnation of) the bh-campaign
  row 28 CROSSING algebra, and it is exactly the one non-palindromic
  case — while the rad²-zero cases are palindromic (forced by the r2z
  theorem, asserted as a check) and the single-flow gentle trees are
  palindromic too. This is fresh evidence FOR bh row 28's refined
  "crossed double-flows" trigger, from a new engine and new cases —
  cross-thread feed to bh-campaign.
- Numerology flag only: |L_Q(caterpillar)| = 1920 = |W(D5)| at q = 1,
  but R_Q differs from the D5 Poincaré polynomial.

## Proposed ledger changes

1. Row 16: add the D5 values (§1).
2. New row (tree string census): table above + OP count identity +
   crossing/palindromy pattern — verified-computationally; cross-cite
   bh row 28.
3. New row or frontier (universal R_I tails, §2): corank-2 = 53,
   corank-3 = 200 stability — data-level; extreme-coefficient program
   for R_I proposed (structure side → image-closed thread).
