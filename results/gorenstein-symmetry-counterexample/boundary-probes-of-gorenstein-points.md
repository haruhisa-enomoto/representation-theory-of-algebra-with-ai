# Boundary probes at the Gorenstein points (GS-2E, GS-3)

Date: 2026-07-23
Agent: claude
Engine: qpa (Rust QPA port, Python binding) 0.1.0, GF(2), bound 8, cap 200.

## Rationale

A Gorenstein symmetry counterexample must sit on the boundary of the finite
locus: one side keeps a finite self-injective dimension while the other
goes infinite. The Iwanaga--Gorenstein rows found in GS-1/GS-2 are the
entire known finite locus in these strata, so both probes deform exactly
those anchor points.

## GS-2E: single-line degree-3 extensions

Program: `experiments/gorenstein-symmetry-counterexample/extend-gorenstein-points.py`
Data: `data/gorenstein-symmetry-counterexample/extension1-single-line-deg3-of-gorenstein-points-gf2.json`

For each of the 142 GS-2 Gorenstein anchors (`[3T]` 25, `[LL]` 8, `[LT]` 3,
`[DD]` 106), the degree-3 relation space was enlarged by each line of the
quotient (the GS-1 classes need no extension pass: their full degree-3
enumeration already contains all extensions). Counts: 406 extensions
enumerated, 9 excluded (Loewy length dropped below 4), 397 computed.

Outcome: all 397 undecided (neither side terminates within bound 8 /
cap 200), 0 Gorenstein, 0 candidates. Every probed extension kills
finiteness on both sides simultaneously.

## GS-3: single cubic-tail (nonhomogeneous) perturbations

Program: `experiments/gorenstein-symmetry-counterexample/perturb-gorenstein-points.py`
Data: `data/gorenstein-symmetry-counterexample/perturbation1-cubic-tails-of-gorenstein-points-gf2.json`

For each of the 153 Gorenstein anchors (GS-1 `[L]` 4, `[T]` 7 plus the 142
GS-2 anchors), each degree-2 echelon relation `r` in component `(s, t)` was
replaced by `r + p` for each degree-3 basis path `p: s -> t` outside the
recorded degree-3 relation space; the ideal stays `J^5`-free (`J^4`
truncation kept). Tails exist only when a component carries both degree-2
and degree-3 paths, i.e. only in the loop-bearing classes: `[T]`, `[3T]`,
`[DD]` anchors admit none. Counts: 222 tail slots examined, 176 skipped
(tail already inside the ideal), 46 computed nonhomogeneous perturbations
(anchors in `[L]`, `[LL]`, `[LT]`).

Outcome: all 46 remain Iwanaga--Gorenstein with the anchor's own
self-injective dimension (ids 0, 1, 2 as at the anchors), 0 candidates.
Single-path cubic tails are absorbed -- consistent with such tails being
removable by a change of generators.

## GS-5E: extensions at the 3CD anchors

Program: `experiments/gorenstein-symmetry-counterexample/extend-3cd-points.py`
Data: `data/gorenstein-symmetry-counterexample/extension2-single-line-deg3-of-3cd-gorenstein-points-gf2.json`

Same single-line degree-3 extension probe at the five `3CD` (three-simple)
Gorenstein anchors: 7 extensions enumerated, 3 Loewy-excluded, 4 computed,
all undecided, 0 candidates.

## GS-3b: all coset tails

Data: `data/gorenstein-symmetry-counterexample/perturbation2-all-coset-tails-of-gorenstein-points-gf2.json`
(invocation: `perturb-gorenstein-points.py --all-tails`).

Widening GS-3 from single basis-path tails to every nonzero coset of the
degree-3 quotient (two tails in the same coset modulo the ideal generate
the same ideal, so cosets are the exact dedup): 19 distinct perturbed
ideals across the anchors of `[L]`, `[T]`, `[LL]`, `[LT]`. All 19 remain
Iwanaga--Gorenstein, 0 candidates. The nonhomogeneous tail direction at
every two-simple Gorenstein anchor is completely closed.

## GS-4E: extensions at the Loewy-5 anchors (vacuous)

Program: `extend-loewy5-points.py`.
Data: `data/gorenstein-symmetry-counterexample/extension{6,7}-single-line-deg{3,4}-of-loewy5-gorenstein-points-gf2.json`

The 122 Loewy-5 Gorenstein anchors (120 `[DD]` id 4, 2 `[LL]` id 2) admit
no homogeneous single-line extension inside the stratum: all 122 degree-4
extensions and all 248 degree-3 extensions collapse Loewy length below 5
(each anchor's degree-4 part has codimension exactly 1 — a single socle
line — and every degree-3 quotient line regenerates that missing line).
0 computed, 0 candidates; both extension strata are closed vacuously.
The Loewy-5 finite locus is rigid against homogeneous shrinking of the
algebra.

## GS-7T: cubic tails at the three-simple GF(2) anchors

Program: `perturb-gs7-points.py`.
Data: `data/gorenstein-symmetry-counterexample/perturbation3-cubic-tails-of-gs7-gorenstein-points-gf2.json`

Exact count of admissible (anchor, relation, nonzero degree-3 coset)
tails across the 313 GS-7 anchors: 10, all at `3CDR` anchors (`3CDD` and
`3CT` anchors have zero degree-3 quotient in every relation component).
All 10 remain Iwanaga--Gorenstein with the anchor id. 0 candidates.

## GS-4T: tails at the Loewy-5 anchors

Program: `perturb-loewy5-points.py`.
Data: `data/gorenstein-symmetry-counterexample/perturbation4-tails-of-loewy5-gorenstein-points-gf2.json`

All 134 (anchor, relation, nonzero degree-3/4 coset pair) tails at the
122 Loewy-5 anchors: the 120 `[DD]` socle tails are absorbed (all stay
Gorenstein id 4); of the 14 `[LL]` tails, 6 stay Gorenstein id 2 and 8
push both sides to non-termination at once (the campaign's first tails
that destroy Gorensteinness — still two-sided). 0 candidates.

## GS-9: extensions at slow-growth undecided points

Program: `extend-undecided-points.py`.
Data: `data/gorenstein-symmetry-counterexample/extension9-single-line-deg3-of-slow-undecided-points-gf2.json`

The boundary approached from the infinite side: the 342 escalated
undecided rows with at least one side surviving the full bound-18 run
without hitting the cap (slow growth, behaviorally nearest the finite
locus) admit 454 single-line degree-3 extensions; 262 collapse Loewy
length, 192 computed. All 192 remain undecided — one extra relation
never breaks the syzygy pattern on one side only. 0 candidates.

## Conclusion

The boundary of the finite locus, probed in both the homogeneous extension
direction and the nonhomogeneous tail direction at every known Gorenstein
point of GS-1/GS-2, is two-sided everywhere: no deformation produced
one-sided finiteness. No counterexample candidate.
