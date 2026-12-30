Date: 2026-07-16T18:33:20+09:00
Agent: claude
Type: experiment+refutation
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# Stress test of the afternoon chain: case-2 structure REFUTED,
# core theorems verified at the representation level

Owner-flagged: several rounds of quick lemmas without deep mechanical
inspection.  Permanent experiment
`experiments/op-invariance/afternoon_chain_stress_test.py` re-derives
the whole chain with NO Hom-counting shortcuts: Hom spaces by
intertwiner equations over GF(32003), minimal right approximations by
functor-radical computation, kernels as actual subrepresentations; on
hereditary A3 and cyclic Nakayama rad^2 (n = 3), all subsets.

## REFUTED before it entered the record

The case-2 "Nakayama argument" (T_0 is a quotient of X, K a quotient
of A) is FALSE.  Counterexample: E = {[0,2],[1,1]}, X = [0,2],
Q = [0,1]: the minimal cover is T_0 = [0,2] + [1,1] with
dim T_0 = 4 > 3 = dim X.  The error: right-minimality of an
approximation gives "no direct summand of T_0 inside ker g", NOT
"ker g <= rad T_0"; Nakayama's lemma was applied without superfluity.
(The would-be note was interrupted by the owner before commit — the
stress test confirms the interruption was warranted.)

## VERIFIED at representation level (zero violations)

    T1 u-mesh recursion (182002):        A3 + Nakayama, all E, all W
    T2 Schur = K_FF^{-1} (182154):       both algebras, all unimod E
    T3 cover decomposition (180014):     25/25 real covers
    T4 factoring inequality (175641):    all first-missing pairs
    T6 singleton theorem (174643):       both algebras, all singletons
    T8 general inequality (182441):      16/16 on A3 with real kernels

    T7 no-splitting bound: NOT mechanically tested (needs composition
    ranks for [Q,K]); its proof is short but should be machine-checked
    next window before further use.

## Standing corrections ledger for today

Theorem P (proved->refuted), tau-z dominance (overclaimed->corrected),
timestamps (hallucinated->renamed), case-2 structure (refuted before
commit).  Pattern: single-pass module-theoretic arguments have a high
error rate; numerical/pivot arguments and machine-verified identities
have held.  RULE (memory): no module-theoretic lemma enters the
record without either a machine check on the two census algebras or
an explicit "UNVERIFIED" flag.

## Proposed ledger changes

- Record the stress-test experiment; case-2 structural claim refuted;
  T1-T4, T6, T8 verified at representation level; T7 pending.
