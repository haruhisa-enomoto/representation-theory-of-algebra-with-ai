Date: 2026-07-16T14:57:47+09:00
Agent: claude
Type: experiment+theory
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# E-layer kill on the standard (D6, 1/3, 1) algebra

Experiment `experiments/op-invariance/d3m_survivor_base_case_kill.py`
(exact arithmetic, complete enumerations at every layer).

## Method: no relation-guessing

The standard algebra's Hom matrix is constructed COMBINATORIALLY: it is
standard, so H = K_full^{-1} with K_full the mesh matrix of
ZD6/tau^3 + two projective-injective vertices inserted at a Riedtmann
configuration.  Configurations found by search: exactly 6 pairs
{w1, w2} of stable vertices give det K_full = +-1 with H >= 0 and
positive diagonal (necessary for a genuine Hom matrix); all 6 tested
(spurious candidates only strengthen a kill).  (Attempts to guess the
standard RELATIONS produced non-self-injective algebras — 2-dim socles
— so the mesh route is also the only trustworthy one; the OCR of
Riedtmann 5.7's ideals is unreadable.)

## Layer 1: the residue does NOT kill (important negative)

For every nonprojective Y, ALL trace vectors u >= 0 with
sum u_X dvec(X) = dvec(Y) (the base case's defining dimension equality;
346 such vectors per configuration) were enumerated and tested against
the package residue delta = H(e_Y - u~) >= 0, delta|supp(u) = 0,
delta(Y) >= 1.  Six (Y, u) pairs PASS per configuration — the trivalent
orbits (i,3), (i,4) with single-projective or single-mouth traces.
So the component-local machinery of notes 140215-145233 genuinely
cannot close this family: the corner candidates are real at residue
level.  (This also covers U > 0: the knapsack enumerates every trace
distribution, component-local or not.)

## Layer 2: E-LAYER KILL (complete)

For each residue-passing (Y, u): every set E with supp(u) <= E <=
zero-locus(delta_Y) (2^7 to 2^13 sets) was tested against the FULL
pivot criterion (det H_EE = +-1, H_EE^{-1} H_{E,Ec} >= 0, Schur
H/H_EE >= 0) together with the trace match u = H_EE^{-1} H_{E,Y}.

    RESULT: ZERO criterion-passing E, for every (Y, u), on every
    configuration.  The base case is EMPTY on the standard
    (D6, 1/3, 1) algebra at m = 2, s = 1.

Combined with the realizable atlas and affine sweep: every realizable
periodic sector tested is now closed at the base-case level, and the
char-2 nonstandard sibling Lambda(2) has OP verified directly
(nonstandard_rfsi_op_probe).  The m = 2 core is DEAD.

## What remains on gate A

(i) Uniform proofs replacing s = 1 (and s = 2) representatives:
REALIZABLE-KILL (frequency >= 1) and the D_{3m} E-layer argument for
general m (extract WHY no E passes — likely unimodularity vs the
trace match on the fold structure; next unit); (ii) U > 0 for
frequency >= 1 families (only D6 m=2 has the full knapsack so far);
(iii) non-self-injective periodic components (injective mass);
(iv) the N'-induction reducing the general kernel case to the base
case; (v) nonstandard m >= 3.  Gate B (reciprocity) unchanged.

## Proposed ledger changes

- Record the E-layer kill (complete enumeration) and the important
  negative that the residue layer alone has 6 survivors per
  configuration; m = 2 core closed (standard by E-layer, nonstandard by
  direct OP).
