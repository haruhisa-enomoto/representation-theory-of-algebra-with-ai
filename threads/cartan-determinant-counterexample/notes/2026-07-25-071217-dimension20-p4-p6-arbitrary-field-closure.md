# Dimension-20 P4/P6 arbitrary-field closure

Date: 2026-07-25T07:12:17+09:00
Agent: codex, with independent normalization, certificate, and specialization
audit by `d24_p4_p14`
Status: proved/agent; verified-computationally for the exact QPA matrix
generation

## Result

The four-parameter P4 normal family from Claim 129 has 15 normalized proper
support strata and one Laurent stratum `(t,1,1,1)`, `t!=0`. For every stratum,
the right ideal `M=dA` occurs as a split summand after at most five successive
projective kernels. The proper-support matrices are integral. The generic
matrices and all exactness witnesses lie over `Z[t,t^-1]`; their decisive
minors are Laurent units.

The symbolic verifier checks the defining relations, projectivity from the
known PBW path bases, exactness, and the split recurrence. Hence every
specialization over every field has infinite global dimension. Opposition
gives the same conclusion for P6.

The proof and reproduction commands are in
[`rank-two-dimension20-p4-p6-arbitrary-field-closure.md`](../../../results/cartan-determinant-counterexample/rank-two-dimension20-p4-p6-arbitrary-field-closure.md).

## Canonical implications

- Record the arbitrary-field P4/P6 closure as Claim 160.
- Remove P4/P6 from Claim 129's present dimension-20 `gldim<=5` frontier,
  leaving P1, P22, P49, and P20.
