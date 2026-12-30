Date: 2026-07-16T15:30:20+09:00
Agent: claude
Type: experiment
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# Complete base-case kill on (D4, 1, 1): zero residue survivors

Experiment `experiments/op-invariance/d4_full_base_case_kill.py`,
closing the projective-mass gap (opened by the Conjecture P refutation,
note 161028) for the D4 frequency-1 family representative.

Method as in the D6 core kill (note 151304): full Hom matrix built
combinatorially for every valid configuration of ZD4/tau^5 (all
C(20,4) = 4845 four-subsets filtered by det K = +-1, H >= 0, positive
diagonal: exactly 20 valid configurations), then complete enumeration
of ALL trace vectors obeying the base-case dimension equality
(131 per configuration, projective mass included).

    RESULT: ZERO residue-passing (Y, u) on every configuration —
    stronger than the D6 core (which had 6 residue survivors needing
    the E-layer): at frequency 1, the dimension-equality knapsack plus
    the package residue already annihilates everything.  No E-layer
    needed.  Base case EMPTY on (D4, 1, 1) at n = 5, all traces.

Combined status of the periodic base-case corner on realizable
representatives, all traces (stable + projective mass):

    (D6, 1/3, 1) m=2:  KILLED (E-layer, note 151304)
    (D4, 1, 1) n=5:    KILLED (residue, this note)
    stable-supported traces on D4tri/D5/D6/E6/E7 reps: KILLED
      (freq1 sweep, zero survivors; E8 + singular cases still running)

Projective-mass traces on the remaining families (D5, D6-freq-1, E6,
E7, E8, twisted) still need either their configuration models (the
C(N, k) search only scales to D4/D5) or Lemma A'/Lemma B proofs — the
uniform road.  The pattern (residue already empty at frequency 1) is
consistent with the folded analysis: frequency >= 1 components are
"long" and cannot even host the dimension-equality residue.

## Proposed ledger changes

- Record the (D4, 1, 1) complete kill; base-case corner now closed on
  both families with full per-algebra models.
