Date: 2026-07-16T20:00:06+09:00
Agent: claude
Type: experiment
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# Residue census: the K-in-add-E rider is empirically void; big
# kernels are the norm, so (D)-big must go through ladders

Battery over A3, cyclic Nakayama rad^2 (n = 3, 4), Lambda(2,3),
Lambda(2,4), Lambda(3,3): all unimodular E with a feasible
minimal-dimension missing quotient, actual covers and kernels
computed (187 instances):

- delta_K(K) = 0 (the K-in-add-E signature): ZERO instances.  The
  (**) rider (ii) never bites in practice; its proof remains open
  but it obstructs nothing in any tested configuration.
- dim K >= dim Q in 156/187 instances: BIG KERNELS ARE THE NORM.
  Consequence: the trace-identification corollary (dim < dim Q)
  rarely applies to whole kernels; since the earlier diagonal
  census showed (D) holds at EVERY outside vertex regardless (min
  exactly 1 on five periodic algebras), the big-W case of (D) must
  be proved by the ladder-termination route, not dimension counting.
  Residue (iii) is hereby folded into the ladder program.

Updated (**) state: [(D) small-W and W = Q: PROVED] + [(D) big-W:
ladder route, verified everywhere] + [off-diagonal accounting (i)] +
[rider (ii): empirically void, proof open].

## Proposed ledger changes

- Record the residue census; (iii) folded into the ladder program.
