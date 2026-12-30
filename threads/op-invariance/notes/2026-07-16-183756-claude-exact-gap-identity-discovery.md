Date: 2026-07-16T18:37:56+09:00
Agent: claude
Type: experiment
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# Discovery: the budget "inequality" is an exact identity (gap = 1)

Deep-inspection census (explicit kernels, intertwiner Homs) of the
general form delta_A(K) > dim Ext^1(A,K) at every feasible
first-missing instance:

    A3:   gap = delta_A(K) - Ext^1(A,K) = 1   in 20/20 instances
    Nak3: gap = 1                              in 12/12 instances

The budget bound is not an inequality that happens to hold — the two
sides differ by EXACTLY 1 in every instance.  (In all 32 instances
the kernel A is a rigid brick, [A,A] = 1, so the data cannot yet
distinguish the candidate identities

    gap = 1,     gap = [A,A],     gap = [A,A] - dim Ext^1(A,A).)

Consequences: a PROOF should compute both sides exactly rather than
bound them — the right statement is an Euler-characteristic-type
identity for the cover sequence against the Dirichlet Green's data,
with the +1 as the class of the cover extension (its non-splitting =
the [Q notin add E] certificate).  Note the principal-trace theorem
(182441) proved gap >= [A,A] - Ext^1(A,A) in its stratum — consistent
with all three candidates on bricks.

Discriminating experiment (next unit, flagged before any proof
attempt): hereditary D4 (subspace orientation), X = the (1,1,1,1)
module, Q = S_4 (sink simple), A = S_1 + S_2 + S_3 decomposable with
[A,A] = 3: candidate identities predict gap = 3 vs gap = 1.  Requires
extending the stress-test framework with the 12 explicit D4
representations — a permanent-experiment job, not an inline one.

## Proposed ledger changes

- Record the exact-gap discovery (32/32); proof target upgraded from
  inequality to identity; D4 discriminating experiment queued.
