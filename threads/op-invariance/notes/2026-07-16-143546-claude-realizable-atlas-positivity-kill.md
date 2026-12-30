Date: 2026-07-16T14:35:46+09:00
Agent: claude
Type: experiment+theory
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# Realizable-component atlas: the positivity kill and the D_{3m} core

Experiment `experiments/op-invariance/realizable_component_atlas.py`
(exact arithmetic; CRT-verified for the large cases; sources:
`asashiba-derived-classification-rfsi.txt` Theorem 2.2(4) — standard
RFS types and their translation lengths r = f * (h-1)).

## The realizability cross-cut is nearly a clean sweep

Realizable translation lengths: A-Moebius r = s(2p+1); D_n r = s(2n-3)
(torsion 1 and 2); D4 triality r = 5s; E6 r = 11s (torsion 1, 2); E7
r = 17s; E8 r = 29s; EXCEPTIONAL (D_{3m}, s/3, 1) with 3!|s: r =
s(2m-1) — the only family with frequency < 1 outside type A; its char-2
counterpart is precisely the NONSTANDARD list.

U = 0 atlas on the smallest realizable representative of every
non-tube family:

    D4  n=5  (id):   det 4, 0 nonneg columns          DEAD
    D4  n=5,10 (tri): det 1, ALL integral, 0 nonneg   DEAD
    D5  n=7  (id):   det 4, 0 nonneg                  DEAD
    D6  n=9  (id):   det 4, 0 nonneg                  DEAD
    E6  n=11 (id):   det 3, 0 nonneg                  DEAD
    E7  n=17 (id):   det 2, 0 nonneg                  DEAD
    E8  n=29 (id):   det 1, ALL 232 integral, 0 nonneg DEAD
    D6  n=3  (id, the (D_{3m}, s/3, 1) family):  3 SURVIVORS

The unrealizable small-n survivors of note 142615 (D4 n=1, E8 n<=4)
are gone: at realizable lengths the columns of K^{-1} always go
NEGATIVE.  Mechanism (conjectural, uniform in the data): for n >= h-1
the quotient is "long" and no nonnegative solution of K delta = e_y
exists — a Happel-Preiser-Ringel-flavored statement (nonneg
mesh-subadditive functions force short period) that should be provable
once and for all s.  Named: REALIZABLE-KILL conjecture; proving it
closes every frequency->=1 family at U = 0.

## The surviving core

1. **(D_{3m}, s/3, 1)** — D6 n=3 has exactly 3 survivors, all on the
   trivalent-node orbit (y = (i, 4), i mod 3), with delta supported on
   a PROPER subregion (zeros present — hammock-plausible).  The unique
   frequency-<1 family outside tubes, and exactly the family whose
   char-2 members are the nonstandard algebras.  The periodic corner's
   hard core is this one family, standard and nonstandard alike.
2. **Singular (twisted/resonant) cases** (Moebius, D-swap, E6-flip,
   even-multiple untwisted): Fredholm passing sources exist; the
   necessary-condition layer does not decide.  Needed: does the affine
   space delta0 + ker K contain a nonnegative integral point?  (dim ker
   <= 3 in all realizable cases tested.)
3. **U > 0** (trace mass on the component) everywhere, and s > 1
   representatives, pending the REALIZABLE-KILL proof.

## Next units

(a) Attack the D6 n=3 survivors at the algebra level: the type
(D6, 1/3, 1) standard algebra is concrete; run the full package
criterion (existing hom_matrix_pivot_criterion machinery) on it — if
exactness holds there (as on all prior controls), extract WHICH layer
kills the survivor (E-side unimodularity / hammock / Schur parity) and
generalize to all m, s.  (b) Affine-space nonneg analysis for the
singular cases.  (c) Prove REALIZABLE-KILL (HPR-style).  (d) The
injective-mass sector (non-self-injective algebras) and N'-induction.

## Proposed ledger changes

- Record the realizable atlas (all frequency->=1 families dead at
  U = 0 on s = 1 representatives; E8 dead at its actual length 29);
  the periodic corner's core is now the (D_{3m}, s/3, 1) family plus
  the singular-case affine analysis; REALIZABLE-KILL conjectured.
