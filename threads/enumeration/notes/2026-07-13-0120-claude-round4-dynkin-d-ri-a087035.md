Date: 2026-07-13 01:20 JST
Agent: claude
Type: computation

# Round 4: type-D image-closed counts, R_I tables, and the A087035 identification

Owner scope broadening (conversation ~00:15 JST): wider algebra classes;
L_Q with rank polynomial R_Q, and L_I with R_I, are primary; torsion
enumeration dropped. Companion proof note: `2026-07-13-0100` (Theorem R).
Recorded runs: `dynkin_d_li_census_v1`, `li_rank_and_growth_v1` (paired
experiments/data/results); new lib: `subcat/repcensus.py` (generic
non-thin census engine + BGP reflection generation of Dynkin
indecomposables, certified: local End rings, honest pairwise
non-isomorphism, root count; cross-validated against the hand-coded D4
builder and against thinreps on A3).

## 1. First image-closed counts beyond type A: D4

Engine sanity at every orientation: |L_Q| = |L_S| = 192 = |W(D4)| and
R_Q = Poincaré polynomial of W(D4) — ORT confirmed by honest GF(2)
linear algebra. New counts (orientation classes by #reversed arms;
op-mates equal, as forced by duality):

| D4 orientation | \|L_I\| | R_I |
|---|---|---|
| bipartite (hub sink or source) | 2816 | [1, 12, 65, 207, 431, 618, 627, 459, 249, 104, 34, 8, 1] |
| mixed (one arm reversed) | 2128 | [1, 12, 59, 168, 318, 432, 441, 346, 210, 98, 34, 8, 1] |

Neither count nor either R_I is in OEIS (2026-07-13 queries). R_I is
never palindromic here; bipartite again MAXIMIZES |L_I| (as in type A).
D5 (20 indecomposables, 2^20 scans) is running for two orientations at
the time of writing; the engine and experiment support all classes.

## 2. R_I tables for type-A classes (li_rank_and_growth_v1)

All hereditary orientation classes n ≤ 5 and linear Nakayama (n ≤ 6,
l < n). Structural readings from the data:

- R_I is palindromic ONLY in the Boolean case (A3 fork: R_I =
  [1,6,15,20,15,6,1] = binomial row — every subset image-closed,
  consistent with image-closed Theorem B).
- CORANK-1 LAW (observation, exact at every computed case, type A and
  D4): the coefficient of q^{#ind−1} in R_I equals #(projectives ∪
  injectives). This is the counting shadow of the image-closed thread's
  deletability Theorem D at C = mod A (X deletable from mod A ⟺ X
  projective or injective): linear A5 gives 9 (one proj-injective),
  all other A5 orientations 10, D4 gives 8. Cross-thread corroboration
  of their theorem; cite image-closed LEDGER.
- R_I appears unimodal in every computed case (no proof; L_I is a
  convex geometry in rep-finite type, so this feeds the image-closed
  thread's U-conjecture with new populations, incl. type D).

## 3. Cyclic Nakayama L_I growth and the A087035 identification

|L_I(Λ(n,k))| along Loewy length k (generic engine; k > n = non-thin,
Brauer-star territory; |L_Q| = (k+1)^n verified at every point =
Theorem R):

- n = 2, k = 2..9: 13, 28, 53, 88, 137, 200, 281, 380.
  IDENTIFICATION: = OEIS A087035(k+2) — "maximum of Σ p(i)p(n+1−i)
  over permutations" (rearrangement-inequality extrema). Eight matching
  terms; the k = 9 value 380 was PREDICTED from the quasi-cubic
  second-difference pattern (10, 10, 14, 14, 18, 18) and from A087035
  before computation, then confirmed. A closed quasi-polynomial form
  follows from A087035's entry if the identification is proved — open.
- n = 3, k = 2..6: 45, 178, 485, 1110, 2287 — NOT in OEIS (new).
- Methodological note (recorded on purpose): the first four n = 2 terms
  fit the quadratic 5k² − 10k + 13, which FAILS at k = 6 (137 ≠ 133) —
  four points had overfit three parameters. Prediction-then-test caught
  it; the corrected pattern is quasi-polynomial of period 2.

## 4. Consequences for the program

- Type D is now open territory with working tooling: D5 in flight;
  E6 needs a closed-set enumerator (next-closure) instead of subset
  scans (2^36).
- The Brauer-star class (symmetric Nakayama) has: R_Q = ([em+2]_q)^e
  (Theorem R, proved) and an L_I column with an unexpected
  permutation-extremum model (A087035, conjectured).
- The owner's requested classes still queued: general Brauer tree
  algebras (non-Nakayama), string/gentle beyond the line (need band-free
  tree-string engines or QPA), rad²-zero beyond type A lines (the
  separated-quiver structure suggests |L_I| formulas — engine ready,
  needs indec lists per case).

## Proposed ledger changes

1. New row (D4/D5 L_I census): first type-D image-closed counts —
   verified-computationally (certified indec lists; scopes above).
2. New row (R_I tables + corank-1 law): tables recorded; corank-1
   coefficient = #(proj ∪ inj) — observation exact at all computed
   cases, explained by image-closed Theorem D (cross-thread).
3. New row (A087035): |L_I(Λ(2,k))| = A087035(k+2) — verified
   k = 2..9 with out-of-sample confirmation at k = 9; open (conjecture);
   Λ(3,k) column new.
4. Frontier: D5 completion + E6 next-closure; Brauer trees; tree
   string algebras; rad²-zero separated-quiver L_I formulas; prove the
   A087035 identification; R_I unimodality data → image-closed thread.
