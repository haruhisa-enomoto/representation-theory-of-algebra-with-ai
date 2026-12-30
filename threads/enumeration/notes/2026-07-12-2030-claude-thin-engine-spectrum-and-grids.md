Date: 2026-07-12 20:30 JST
Agent: claude
Type: computation

# Thin census engine; type-A orientation spectrum; Nakayama counting grids

First computation package of the enumeration program (mandate note
2026-07-12-1945). All computations GF(2), conditional on
pretorsion-partner row 1 (Theorem A) exactly where pretorsion pairs are
involved; L_Q/L_S/L_I enumerations are unconditional closure computations.

## 1. The thin engine (promoted to lib)

`lib/python/subcat/thinreps.py` + `lib/python/subcat/test_thinreps.py`.
For "thin" algebras — every indecomposable has all vertex dimensions ≤ 1,
i.e. type-A lines with ANY orientation, their monomial truncations
kQ/rad^l, and cyclic Nakayama kQ~_n/rad^k (k ≤ n) — every submodule,
quotient, trace and reject of an indecomposable is determined by its
SUPPORT. The engine computes hom bases honestly (GF(2) linear algebra,
machinery promoted with provenance from
`experiments/image-closed/li_small_census.py`), reduces everything to
support bitmasks, and then enumerates L_Q, L_S, L_I (Gen-criterion per
pretorsion row 22; fixpoints of Gen∩Cogen) and evaluates the Theorem A
pretorsion criterion per pair, entirely in set combinatorics. Per-pair
work is O(#ind) mask operations; A5 hereditary (720×720 pairs) runs in
~1.4 s.

Calibration (all embedded as hard asserts in the tests and the recorded
experiments; any mismatch aborts):
- #PT: A2 17; A3 linear/fork 155/163; A3 rad² 91; A4 linear/one-flip/
  alternating 2073/2297/2441; A5 linear 38227 (pretorsion row 9).
- torsion = Catalan C_{n+1} at every hereditary orientation (row 9).
- |im φ|: 5/15/14/13/52/46/43/203 (row 18; im φ computed as intersections
  of partner sets per row 13).
- #middles = |L_I|: 8/56/64/608/784/880/9440/28/100/304/13/45/178
  (rows 34/44/35; image-closed census `li_small_census.json`).
- |L_Q| = |L_S| = (n+1)! at hereditary orientations (ORT).

## 2. Type-A orientation spectrum (hereditary), n = 2..5, every iso class

`experiments/enumeration/type_a_orientation_spectrum.py` + paired
data/results (`type_a_orientation_spectrum_v1`). Orientation words over
{R, L}; iso classes w ~ reverse(flip(w)); op = flip. Op-invariance of
#PT (row 11) verified computationally within every n. Table (one word
per iso class):

| n | word | #PT | torsion | im φ | \|L_I\| |
|---|------|-----|---------|------|------|
| 2 | L    | 17  | 5   | 5   | 8    |
| 3 | LL   | 155 | 14  | 15  | 56   |
| 3 | LR   | 163 | 14  | 14  | 64   |
| 4 | LLL  | 2073| 42  | 52  | 608  |
| 4 | LLR  | 2297| 42  | 46  | 784  |
| 4 | LRL  | 2441| 42  | 43  | 880  |
| 5 | LLLL | 38227 | 132 | 203 | 9440 |
| 5 | LLLR | 44299 | 132 | 172 | 13312 |
| 5 | LLRL | 49915 | 132 | 153 | 16432 |
| 5 | LLRR | 47379 | 132 | 162 | 15328 |
| 5 | LRLR | 53627 | 132 | 142 | 18752 |
| 5 | LRRL | 50115 | 132 | 151 | 16992 |

(n = 6, all 16 iso classes, is running at the time of writing; follow-up
note will record it.)

Observations:
- #PT and |L_I| are MINIMIZED by the linear orientation and MAXIMIZED by
  the alternating one, at every computed n — same shape as the faithful
  count (bipartite max / linear min, faithful-coefficient Frontier 6)
  and consistent with the pretorsion row 10 A3/A4 observation.
- |im φ| runs the OPPOSITE way: linear MAX (= Bell, row 21), alternating
  MIN. More pretorsion theories, fewer distinct minimal partners.
- OEIS: the alternating columns #PT = 17, 163, 2441, 53627 and
  |L_I| = 8, 64, 880, 18752, and the one-flip columns 163, 2297, 44299 /
  64, 784, 13312, have NO OEIS matches (2026-07-12 queries) — apparently
  new sequences.
- Alternating |im φ| = 5, 14, 43, 142 matches several OEIS candidates:
  A005425 (a(n) = 2a(n−1)+(n−1)a(n−2), e.g.f. e^{2x+x²/2}; next term
  499), A005317 ((2^n+C(2n,n))/2; next 494), A126566 (495), A110489
  (497). The pending n = 6 alternating value decides. Note the sequence
  is Catalan 5, 14, 42, 132 shifted up by 0, 0, 1, 10 — fork A3's
  im φ = Catalan (row 18) does NOT persist as "alternating = Catalan".

## 3. Nakayama grids

`experiments/enumeration/nakayama_grid.py` + paired data/results
(`nakayama_grid_v1`); extra points (7,2), (7,3), cyc(6,2), cyc(6,3) in
the transfer-DP experiment's brute tables (see the proof note of
2026-07-12 20:45).

Linear Nakayama kA_n/rad^l (word R^{n−1}, l < n):

| n | l | \|L_Q\| | #PT | torsion | im φ | \|L_I\| |
|---|---|------|-----|---------|------|------|
| 3 | 2 | 18 | 91 | 12 | 13 | 28 |
| 4 | 2 | 54 | 489 | 29 | 34 | 100 |
| 4 | 3 | 96 | 1273 | 37 | 47 | 304 |
| 5 | 2 | 162 | 2627 | 70 | 89 | 356 |
| 5 | 3 | 384 | 10435 | 98 | 150 | 1672 |
| 5 | 4 | 600 | 24051 | 118 | 188 | 4720 |
| 6 | 2 | 486 | 14113 | 169 | 233 | 1268 |
| 6 | 3 | 1536 | 85777 | 261 | 481 | 9328 |
| 6 | 4 | 3000 | 275377 | 331 | 696 | 36688 |
| 6 | 5 | 4320 | 593537 | 387 | 825 | 99136 |
| 7 | 2 | 1458 | 75819 | 408 | 610 | 4516 |
| 7 | 3 | 6144 | 704907 | 694 | 1545 | 51824 |

Cyclic Nakayama kQ~_n/rad^k:

| n | k | \|L_Q\| | #PT | torsion | im φ | \|L_I\| |
|---|---|------|-----|---------|------|------|
| 2 | 2 | 9 | 29 | 6 | 6 | 13 |
| 3 | 2 | 27 | 155 | 14 | 17 | 45 |
| 3 | 3 | 64 | 559 | 20 | 32 | 178 |
| 4 | 2 | 81 | 833 | 34 | 46 | 161 |
| 4 | 3 | 256 | 4561 | 50 | 106 | 952 |
| 4 | 4 | 625 | 17753 | 70 | 202 | 4153 |
| 5 | 2 | 243 | 4475 | 82 | 122 | 573 |
| 5 | 3 | 1024 | 37467 | 132 | 342 | 5284 |
| 5 | 4 | 3125 | 202779 | 182 | 772 | 31825 |
| 6 | 2 | 729 | 24041 | 198 | 321 | 2041 |
| 6 | 3 | 4096 | 307961 | 354 | 1102 | 29452 |

(cyc(5,5) skipped: 2^25 subset scan; next-closure enumeration is future
work.) Orientation × truncation cross-table (n ≤ 5, l ∈ {2,3}, every
non-linear iso class) is in the same results file; consistency check
passed: orientations without monotone 2-runs are unchanged by rad² = 0
(e.g. LRLR with l = 2 equals hereditary 53627).

All structure found in these tables — |L_Q| product laws, the transfer
recurrences per column, Fibonacci/Lucas/Pell/central-binomial laws, the
cyclic trace phenomenon, OEIS identifications A221731/A327765/A104934/
A206776/A077938 — is stated and (partly) proved in the companion proof
note `2026-07-12-2045-claude-capped-transfer-theorems.md`.

Number coincidences flagged (not explained): #PT(cyc(3,2)) = 155
= #PT(A3 linear hereditary); #PT(A3 rad²) = 91 = the stored "lollipop
rad³" census (pretorsion row 9; the lollipop is not thin, so it is
outside this engine — the coincidence stays open).

## Proposed ledger changes (enumeration LEDGER)

1. New row: thin engine + calibration scope (this note §1) —
   infrastructure record.
2. New row: type-A orientation spectrum n ≤ 5 (this note §2) —
   verified-computationally (exact scope: every iso class, GF(2));
   linear-min/alternating-max for #PT and |L_I|, reversed for im φ;
   alternating/one-flip columns not in OEIS.
3. New row: Nakayama grids (this note §3) — verified-computationally
   (exact scopes as tabled).
4. Frontier: n = 6 spectrum completion; im φ alternating identification;
   cyc(5,5) via next-closure; D4/D5 (needs a non-thin engine or QPA).
