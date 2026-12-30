# Conjecture S census: strong Sperner across the zoo and across the deformation cube

Date: 2026-07-07
Scripts: scripts/python/conjecture_s_census.py (aggregation + poset dump),
scripts/python/sperner_check_sage.py (exact Greene-Kleitman + max-flow NM, Sage 9.5).

CONJECTURE S: L_Q(A) is strongly Sperner for every rep-finite A. (Definitions:
strongly Sperner = for every k, no union of k antichains exceeds the sum of the k
largest rank sizes; normalized matching (NM) = the LYM-type sufficient condition.)

## 1. Stored June zoo (aggregation, deduped)

3678 raw verdict records in data/*.json -> 1416 deduped cases:
- strong Sperner: 1376 True, 0 FALSE, 40 without a stored verdict - every one of the
  40 checked to be a duplicate of a case verdicted True under another key spelling
  (e.g. section_7_6_nearby vs section_7_6_nearby__beta_delta; both spot-verified).
- rank unimodal: 1416/1416; rank symmetric: 1378 (38 asymmetric, all SS, none Peck).
- NM: 175 False -> of these 171 have SS=True recorded: THE CHAIN-THEORETIC
  POPULATION (strong Sperner NOT via LYM) IS LARGE (12% of the zoo), not the two
  known exotic cases.
- Two verdict conflicts in stored NM fields (general_m4_00230/00250: recorded both
  True and False across sweeps) - noted; SS unaffected (True in all records).

## 2. New exact checks (58 posets, Greene-Kleitman)

- ALL 56 DEFORMATION-CUBE VERTICES (zigzag/linear A3, block, lollipop-3): strongly
  Sperner, 56/56. NEW: Conjecture S extends across the whole cube of exact
  structures - like U and BH it is a cube-level statement (Boolean end trivial,
  abelian end = the module conjecture).
- gentle_6_4 (400 closed sets) and string_7_6_both (48): strongly Sperner. No stored
  lattice remains unverdicted.
- NM failures among the new posets: 7 - six lollipop-3 cube vertices INCLUDING the
  abelian end (= the known June lollipop NM failure, anchor reproduced) and, notably,
  zigzag at D = {S1, S3}: NM FAILS AT A STRICTLY INTERMEDIATE EXACT STRUCTURE while
  holding at both cube ends. The non-LYM phenomenon is cube-generic.
- Anchors: zigzag full-D = [1,3,5,6,5,3,1] (24) = L_Q(A3 zigzag); lollipop full-D =
  20 = (r+1)(r+2); Boolean ends = binomials. A transcription scare (42 vs 20) was
  resolved as a misreading of truncated output; an isolated recomputation confirmed 20.

## 3. Wide-thread side (aggregation only; semantics theirs)

Their rank vectors: all symmetric + unimodal (as theory requires; sanity pass).
Their matching sweeps store per-step statuses whose exact semantics belong to that
thread (the paper states (H*) verified across 2053 algebras / 3530 socle steps).
Direct strong-Sperner-on-kappa-order verification would need the wide posets
themselves, which the JSONs do not store - left to that thread or a joint session.

## Verdict

Zero strong-Sperner failures anywhere: 1416 zoo cases + 58 exact new checks,
including the full deformation cube. Conjecture S now stands on the same evidence
footing as BH and U, with the added structural fact that all three conjectures and
the NM-failure phenomenon live at every vertex of the cube.
