Date: 2026-07-12 20:55 JST
Agent: claude
Type: computation

# n = 6 orientation spectrum; alternating im φ = 2-colored involutions (A005425); C2 at cyc(7,2)

Completes the spectrum of note `2026-07-12-2030` §2. Same engine,
conventions, and conditionality (pretorsion row 1). Recorded run:
`experiments/enumeration/type_a_orientation_spectrum.py 6` overwrote the
paired v1 data/results with the n ≤ 6 superset (command recorded inside).

## 1. Engine validation at n = 6 (linear column)

All four proved/known formulas hit at n = 6, hereditary linear A6:
#PT = 929569 = |G_16| (unsigned Genocchi, pretorsion note 2026-07-11-1850);
torsion = 429 = C_7; im φ = 877 = B_7 (Bell); |L_I| = 198272 =
A005439(7) (median Genocchi). This is the strongest end-to-end
consistency check of the thin engine to date (5040×5040 pairs per
orientation).

## 2. The n = 6 table (16 iso classes; op-invariance verified)

| w | #PT | im φ | \|L_I\| |
|---|-----|------|------|
| LLLLL | 929569 | 877 | 198272 |
| LLLLR | 1117457 | 717 | 298432 |
| LLLRL | 1320545 | 614 | 395200 |
| LLLRR | 1272961 | 641 | 384832 |
| LLRLL | 1400993 | 585 | 433456 |
| LLRLR | 1523697 | 537 | 504416 |
| LLRRL | 1443937 | 563 | 474048 |
| LRLLR | 1513721 | 533 | 505696 |
| LRLRL | 1634833 | 499 | 564096 |
| LRRRL | 1321297 | 601 | 413504 |
(torsion = 429 in every class; op-mates omitted, equal values verified.)

Linear-min / alternating-max persists at n = 6 for #PT and |L_I|, and
im φ stays reversed (linear 877 max, alternating 499 min). Note |L_I|
is NOT monotone in #PT across middle classes (LRLLR has larger L_I but
smaller PT than LLRLR) — the two orders on orientation classes disagree
in the middle of the spectrum.

## 3. Identification: alternating im φ = A005425 (2-colored involutions)

The pending discriminator resolved: im φ(alternating A6) = 499, which
selects A005425 (a(n) = 2a(n−1) + (n−1)a(n−2), e.g.f. e^{2x + x²/2})
and eliminates A005317 (494), A126566 (495), A110489 (497). A005425 is
the UNIQUE OEIS match for 5, 14, 43, 142, 499 (query 2026-07-12).

CONJECTURE C3. For the alternating orientation of A_n,
|im φ| = A005425(n) = #involutions of [n] with 2-colored fixed points
(= partitions of [n] into blocks of size ≤ 2 with singletons
2-colored). Verified n = 2..6; the n = 6 value was predicted by the
candidate list before the sweep finished.

Structural reading: minimal pretorsion partners are counted by
partition-like classes indexed by the orientation — linear ↦ ALL set
partitions (Bell, pretorsion rows 21/31), alternating ↦ partitions with
blocks ≤ 2 and colored singletons. Both are exponential-formula
classes; a uniform "orientation ↦ decorated-partition species" law
would subsume both. The one-flip column 14, 46, 172, 717 is in no OEIS
entry — a new sequence between the two species.

## 4. Conjecture C2 at cyc(7, 2): four more hits

Engine brute force (recorded inline here; 2187² pairs, 4 s):
#PT(Λ(7,2)) = 129155 = tr(M_2^7) — simultaneously the next listed term
of A327765 (tr [[1,2],[3,4]]^n); torsion = 478 (companion Pell,
matching Gao–Schiffler-type recurrences, see ledger row 8's literature
pointer); im φ = 842 = L_14 − 1 (Lucas law, sixth data point);
|L_I| = 7269 = 3·2041 + 2·573 (A206776's next term). C2 verification
standing: 26 instances, zero failures.

## Proposed ledger changes

1. Row 3 (spectrum): extend scope to n ≤ 6 (16 classes, exact table in
   the paired results file); add the LRLLR/LLRLR order-disagreement
   observation; alternating/one-flip PT and L_I columns still not in
   OEIS at 5 terms.
2. New row (Conjecture C3): alternating im φ = A005425, 2-colored
   involutions — verified-computationally n = 2..6 (n = 6 out-of-sample).
3. Row 9 (C2): update verification count to 26 instances incl. (7,2);
   note the A327765/A206776 next-term coincidences.
4. Frontier: uniform "decorated-partition" law for im φ across
   orientations (capped/oriented Bell generating tree); identify the
   one-flip im φ sequence 14, 46, 172, 717.
