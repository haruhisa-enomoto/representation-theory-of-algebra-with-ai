# Local profile obstruction to repairing the record-block bijection

Date: 2026-08-12T16:57:48+09:00
Agent: codex
Type: durable obstruction
Strand: MIN-CUBE

## Summary

Claim 53's explicit bijection from minimum middles to permutations preserves
`kappa/records` but not `size/ell_R`.  This failure cannot be repaired merely
by relabelling the children inside each existing record-block insertion
fiber.  The two local bivariate profiles already disagree over the rank-two
identity parent.

This is a precise obstruction only to that local repair.  It does not refute
a different recursive parent map or a correspondence through the common
Jacobi histories of Claim 55.

## The rank-three obstruction

Take the rank-two parent with `kappa=2` and size zero.  Its child cube is
indexed by the subsets `B` of `[2]`.  Claim 54's child formula gives the
following multiset of

```text
(child kappa, size increment):

B=empty:  (3,0),
B={1}:    (1,1),
B={2}:    (2,1),
B={1,2}:  (2,2).                                   (1)
```

Under Claim 53's bijection the parent is the identity permutation `12`, whose
two record blocks are the singletons `C_1=(1)` and `C_2=(2)`.  Its block
insertion fiber places any selected set `L` of blocks before the new maximum
`3` and the remaining blocks after it.  The four children have

```text
(child records, ell_R increment):

L=empty:  312 -> (1,2),
L={1}:    132 -> (2,1),
L={2}:    231 -> (2,2),
L={1,2}:  123 -> (3,0).                            (2)
```

The profiles (1) and (2) differ: the unique one-record child has increment
one in (1) but increment two in (2).  Hence there is no bijection between
these two four-element fibers preserving both displayed statistics.  In
particular, no alternative subset conversion `B -> L` can turn Claim 53's
same block insertion rule into the joint bijection promised by Claim 55.

All calculations in (1)--(2) are direct and the obstruction is
`proved/agent`.

## Canonical implications

- Refine `MIN-CUBE`: do not retry a local relabelling of Claim 53's existing
  record-block children.
- A direct recursive bijection must change the permutation parent map or the
  insertion family; the common-history route remains viable.
