# Exhaustive small-translation-quiver mesh reciprocity (n <= 5)

Script: `experiments/op-invariance/exhaustive_small_tq_reciprocity.py`
Command: `uv run python experiments/op-invariance/exhaustive_small_tq_reciprocity.py`
Date: 2026-07-16T12:21:33+09:00
Conventions: vertices 0..n-1; legacy tq format = vertex weights 1, arrow valuations (1,1); at most one arrow per ordered pair, loops allowed; tau an injective partial map, projective = not in dom(tau); validity = it_abcd_battery.validate_valued_translation_quiver ([IT2] Def. 1.7); mesh matrix K columns [y]+[tau y]-[arrow sources into y] (projective columns lack the tau term); H = K^{-1} when |det K| = 1; reciprocity = Q_num(K^{-1},q) == Q_num(K^{-T},q), checked as q_poly == s_poly of one numerical_polys(H) call since Q_num(H^T) = S_num(H); enumeration exhaustive up to simultaneous vertex relabeling of (arrows, tau); exact integer/rational arithmetic throughout

Exhaustive enumeration of ALL valid finite valued translation quivers ([IT2] Definition 1.7; legacy weights-1/valuations-(1,1) format; loops allowed) up to isomorphism, per vertex count n; the reciprocity `Q_num(K^{-1},q) = Q_num(K^{-T},q)` is checked on every specimen whose mesh matrix K is unimodular.

| n | taus | tau classes | labeled valid | valid iso | unimodular K | IT-ABCD | IT-ABCD & unimodular | reciprocity checked | failures |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2 | 2 | 4 | 4 | 2 | 1 | 1 | 2 | 0 |
| 2 | 7 | 5 | 50 | 30 | 11 | 2 | 2 | 11 | 0 |
| 3 | 34 | 10 | 1760 | 348 | 100 | 4 | 4 | 100 | 0 |
| 4 | 209 | 20 | 195144 | 9043 | 2046 | 7 | 7 | 2046 | 0 |
| 5 | 1546 | 36 | 78762592 | 687004 | 125069 | 14 | 14 | 125069 | 0 |

Self-checks:
- A000595 empty-tau digraph count n=1: ok (expected 2, observed 2)
- brute-force labeled+iso cross-check n=1: ok
- A000595 empty-tau digraph count n=2: ok (expected 10, observed 10)
- brute-force labeled+iso cross-check n=2: ok
- A000595 empty-tau digraph count n=3: ok (expected 104, observed 104)
- brute-force labeled+iso cross-check n=3: ok
- A2 AR quiver present up to iso at n=3: ok
- A000595 empty-tau digraph count n=4: ok (expected 3044, observed 3044)
- A000595 empty-tau digraph count n=5: ok (expected 291968, observed 291968)

Reciprocity failures: NONE.  The valid-mesh reciprocity conjecture holds exhaustively for every valid finite valued translation quiver with n <= 5 vertices (valuations (1,1)) and unimodular mesh matrix.

Elapsed: 234s

Notes / deviations:
- sigma-cycle free bits: incidence partitions the n^2 ordered pairs into orbits of sigma(y,z)=(tau z, y); arrow sets = arbitrary unions of orbits; the spec's forward closure from projective-target arrows alone misses cycle orbits (e.g. a loop at a tau-fixed vertex), so each cycle orbit gets its own free bit
- dedup via tau conjugacy-class representatives + Stab(tau)-orbit minima instead of min over all n! relabelings per specimen; equivalent (cross-checked against brute force at n<=3) and needed for the 2^25-specimen empty-tau class at n=5
- Bareiss integer determinant used as unimodularity prefilter before the copied invert_unimodular; cross-checked against solve_exact on all n<=4 specimens and every 199th n=5 specimen
- IT-ABCD is computed for every valid iso class, not only unimodular ones; reciprocity is only defined/checked when |det K| = 1
