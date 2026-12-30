Date: 2026-07-16T17:34:16+09:00
Agent: claude
Type: correction
Campaign: universal-op-algebraically-closed
Strand: mesh-reciprocity

# Correction: tau-z adjunction is NOT the dominant matching move

Note `2026-07-16-155134` over-extrapolated from A-type cases.  The
mechanical coverage test of Phi(E) = E + {tau z} from S-not-C1(k-1)
into the right-hand terms:

    A2:        1/1        A3_lin:  5/6        A3_in:  4/5
    D4_sub:    5/72  (all three sinks; typical miss: E = {P_1},
                      {P_1, mid, ...} — arm-projective sets)

On branching trees the adjunction covers almost nothing.  Moreover the
matching is structurally MIXED: the left side has both an equal-grade
population (S-minus-Q failing C1: 56 on D4_sub) and the grade-drop
population (72), against right-hand 119 + 9; membership E in S-minus-Q
excludes E from BOTH right-hand terms, so no identity component exists
— every left element moves.  The pairing on branching trees must
combine tau-z adjunction (A-type corridors), swap-avoid swaps, and an
arm-redistribution move not yet identified.

STATUS: (STAR) verified on all six sinks as counts; the BIJECTION
constructing it is open (the three-step plan of 173818 stands but its
step (i) move is only the A-type special case).  Honest position:
gate B directed case = verified recursion + open four-way matching.

## Proposed ledger changes

- Correct 173818's "dominant move" claim; record coverage data; the
  matching remains open with three identified move types.
