Date: 2026-07-16T17:50:19+09:00
Agent: claude
Type: experiment
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# False-E entry census (hereditary A3): where the gates break

Inline exact census on hereditary A3 (1->2->3; H from the knitted mesh
inverse, cross-matched against the interval Hom formula).  All ten
non-closed 2-subsets and all non-closed 3-subsets FAIL the gates
(exactness re-confirmed at |E| <= 3, zero mismatches).  The breaking
entries, E = {intervals}, missing = first absent left-truncation:

    {[1,1],[1,3]} miss [1,2]:  Schur ([3,3],[1,2]) = -1
    {[1,1],[2,3]} miss [2,2]:  Schur ([3,3],[1,2]) = -1
    {[1,2],[1,3]} miss [1,1]:  Schur ([2,2],[1,1]) = -1
    {[1,2],[2,2]} miss [1,1]:  gate1 ([2,2],[1,1]) = -1
    {[1,2],[2,3]} miss [1,1]:  gate1 ([2,3],[1,1]) = -1
    {[1,2],[3,3]} miss [1,1]:  Schur ([2,2],[1,1]) = -1
    {[1,3],[2,2]} miss [1,1]:  Schur ([2,3],[1,1]) = -1
    {[1,3],[2,3]} miss [1,1]:  gate1 ([2,3],[1,1]) = -1
    {[1,3],[3,3]} miss [1,1]:  gate1 ([3,3],[1,1]) = -1
    {[2,3],[3,3]} miss [2,2]:  gate1 ([3,3],[1,2]) = -1

Readings: (i) every failure is a SINGLE -1 (minimal violations —
consistent with a bijective/telescoping mechanism); (ii) when the
missing truncation is itself outside-detectable at a simple's column,
the failure sits AT that column ([1,1]-column cases); (iii) otherwise
the failure relocates to a WITNESS column ([1,2]) — a module whose
trace through E is forced negative at the E-member covering the
missing quotient (e.g. E = {[2,3],[3,3]}, miss [2,2]: trace of [1,2]
through E = (1,-1): the [3,3]-coordinate is -1 because [1,2] maps to
[2,3]'s quotient-range only through the missing [2,2]).  The
ABSORPTION LEMMA's general proof should therefore construct, from a
missing top-truncation Q of X in E, a witness module W (= an
extension of Q by E-socle material) whose numerical trace through E
is forced negative at the covering member — negativity certified by
the actual Hom count [X', W] being too small to carry the composite.

## Proposed ledger changes

- Record the entry census; witness-module construction is the
  ABSORPTION LEMMA's designated proof mechanism.
