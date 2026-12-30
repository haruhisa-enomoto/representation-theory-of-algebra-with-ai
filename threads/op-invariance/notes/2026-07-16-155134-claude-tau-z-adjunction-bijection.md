Date: 2026-07-16T15:51:34+09:00
Agent: claude
Type: theory+experiment
Campaign: universal-op-algebraically-closed
Strand: mesh-reciprocity

# The tau-z adjunction: the (STAR) matching's dominant move

Printing the actual failing packages per (STAR) ledger term on A2 and
inward A3 (z = the final sink, tau z and theta(z) read off K's column):

    A2:    [0]        <-> [0,1]        (adjoined 1 = tau z)
    A3in:  [4]        <-> [0,4]        (adjoined 0 = tau z)
           [1,4]      <-> [0,1,4]      (tau z)
           [2,4]      <-> [0,2,4]      (tau z; target is the Q-not-S case)
           [1,2,4]    <-> [0,1,2,4]    (tau z)
           [2]        <-> [1,2]        (EXCEPTION: adjoined 1 != tau z —
                                        the swap-avoid fallback)

**Candidate bijection: Phi(E) = E + {tau z}**, S-packages failing C1 at
grade k-1 to grade-k packages carrying C1 and failing C2 (or Q-not-S
failures).  MECHANISM: C1 fails iff tau z's Hom column is undominated
by z's mesh middles in the localized category at F'; adjoining tau z
to E removes tau z from F' (restoring C1) and moves the obstruction
into C2's tau-z row, where K[tau z][z] = +1 makes exactly the same
undomination read as NOT-C2.  The exception ([2] on A3in, where the
default target is not available) is repaired by adjoining a mesh
NEIGHBOR instead — precisely the swap-avoid defect-support-avoidance
move.  Proving: (i) Phi is well-defined and injective off the
exceptional locus; (ii) the exceptional locus is matched by the
neighbor swap; (iii) surjectivity onto the two right-hand terms —
these three steps on trees close gate B's directed case through the
verified peeling recursion.

## Proposed ledger changes

- Record the tau-z adjunction as the (STAR) matching's dominant move
  with the printed pairing data; three-step proof plan as above.
