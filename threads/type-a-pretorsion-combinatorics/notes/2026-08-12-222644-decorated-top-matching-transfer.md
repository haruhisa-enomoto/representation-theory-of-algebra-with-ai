# The decorated opener transfer for image-closed matchings

Date: 2026-08-12T22:26:44+09:00
Agent: codex
Type: theorem with exact transfer evaluation
Strand: TOP-MATCH

## Summary

Claim 69 characterizes image-closed boundary matchings by two forbidden chord
patterns: a binary crossing and an enclosing chord around a same-endpoint-type
crossing pair.  This note converts that characterization into an exact
positive transfer for every orientation word.

Scan the chord endpoints from left to right.  An open chord carries

1. the direction at its opening cut; and
2. a prefix barrier recording which older open chords must disappear before
   it may close with the opposite direction.

Opening a chord appends an undecorated entry.  Closing a chord applies one
binary suffix test and one barrier test, then updates later barriers by a
prefix maximum.  The coefficient of the empty state after `2r` cuts is
exactly the number of image-closed top-boundary rank-`r` families.

For the bipartite orientation the transfer gives

```text
1, 3, 12, 56, 289, 1600, 9330,
56622, 354698, 2280100, 14975779, 100169523,
680580345, 4687449115                              (1)
```

through rank fourteen.  The first seven terms independently agree with the
complete perfect-matching census in Claim 68.  The transfer theorem is
`proved/agent` and field-independent; the displayed rank-eight through
rank-fourteen evaluation is `verified-computationally` by the exact positive
recurrence.

## 1. Decorated open states

Let `w=w_1...w_(2r)` be an orientation word on the cuts.  During a left-to-
right scan, list the currently open chords in order of their opening cuts:

```text
1,2,...,h.
```

The state is

```text
sigma=((epsilon_1,b_1),...,(epsilon_h,b_h)),       (2)
```

where `epsilon_j in {L,R}` is the direction at the opening cut of chord `j`,
and

```text
0<=b_j<=j-1.                                       (3)
```

The meaning of `b_j` is:

> If chord `j` later closes with direction opposite to `epsilon_j`, then all
> currently surviving chords in positions `1,...,b_j` must close first.

Thus `b_j` is a prefix barrier.  The empty state has weight one before the
scan.

## 2. The two transitions

Suppose the current cut has direction `delta`.

### Opening

Opening a new chord gives

```text
((epsilon_1,b_1),..., (epsilon_h,b_h),(delta,0)).  (4)
```

### Closing

Choose an open chord `j`.  The close is allowed exactly when

```text
epsilon_k != delta       for every k>j,            (5)
```

and

```text
epsilon_j != delta  implies  b_j=0.                (6)
```

Condition (5) is Claim 69's binary rule.  Every later opener makes a crossing
with chord `j`; equality of its opening direction with the present closing
direction would give equal inner-arrow directions.

If `epsilon_j=delta`, delete entry `j` and make no other change before
reindexing.  If `epsilon_j!=delta`, first set

```text
b_k <- max(b_k,j-1),       k>j,                    (7)
```

and then delete `j`.  Finally, every surviving barrier which formerly
contained position `j` decreases by one:

```text
b_k <- b_k-1       if b_k>=j.                      (8)
```

All other barriers remain fixed.  Equal target states have their positive
integer multiplicities added.

## 3. Why the barrier is exact

Assume `epsilon_j!=delta`.  By (5), every later opener has the only other
direction, namely `epsilon_j`.  Closing chord `j` now supplies the first
closing endpoint of a possible same-endpoint-type crossing pair.  Every
older chord in positions `1,...,j-1` is a possible enclosing chord.  If a
later chord `k` also closes with direction `delta` before one of those older
chords, the endpoint order is

```text
e<a<b<c<d<f,
```

with opening directions `epsilon_j,epsilon_j` and closing directions
`delta,delta`; this is exactly Claim 69's ternary pattern.  Equation (7)
records all these potential enclosing chords.

The blocker set is always a prefix.  It begins as a prefix in (7); unions of
prefixes are taken by `max`; and deleting an opener transforms a prefix into
the prefix described by (8).  Hence the single integer `b_k`, rather than an
arbitrary subset of open chords, is complete state information.

Condition (6) rejects a ternary pattern precisely when its later crossing
chord tries to close while an enclosing chord still survives.  Conversely,
every rejection by (6) has a definite earlier triggering close and a
surviving prefix blocker.  Those three chords have Claim 69's forbidden
six-endpoint order and direction pattern.  Thus the transfer rejects exactly
the binary and ternary forbidden patterns and nothing else.

It follows from Claim 69 that

```text
# image-closed top-boundary matchings for w
 = coefficient of the empty state after scanning w.  (9)
```

This proves the transfer for an arbitrary orientation word.  Claim 68's
exterior-arrow independence is also visible: neither forbidden pattern can
use the first or last cut direction as one of its constrained inner/type
positions.

## 4. Bipartite evaluation

For the alternating word, exact state aggregation gives

```text
r    image-closed matchings    reachable decorated states
1                 1                         2
2                 3                         5
3                12                        12
4                56                        32
5               289                        90
6              1600                       257
7              9330                       739
8             56622                      2141
9            354698                      6221
10          2280100                     18107
11         14975779                     52804
12        100169523                    154118
13        680580345                    450152
14       4687449115                   1315678
```

The state counts are not asserted to be minimal.  Claim 71 subsequently
identifies every barrier vector with the preorder parent code of a plane
forest, giving a Catalan state universe and a direct colored-forest history
model.  A catalytic functional equation, signed fraction,
determinant/Pfaffian, or still simpler object model remains open.

Exact artifacts:

- [`experiments/type-a-pretorsion-combinatorics/top_boundary_decorated_transfer.py`](../../../experiments/type-a-pretorsion-combinatorics/top_boundary_decorated_transfer.py)
- `data/type-a-pretorsion-combinatorics/top_boundary_decorated_transfer_v1.json`
- [`results/type-a-pretorsion-combinatorics/top_boundary_decorated_transfer_v1.md`](../../../results/type-a-pretorsion-combinatorics/top_boundary_decorated_transfer_v1.md)

## Canonical implications

- Add the arbitrary-word decorated opener recurrence (2)--(9) as Claim 70.
- Extend the bipartite image-closed matching sequence from rank seven to rank
  fourteen with exact positive-transfer certificates.
- Replace O9's search for a transfer by the sharper problem of interpreting
  and compressing it.  Claim 71 supplies the first Catalan forest
  interpretation and rules out a positive Jacobi moment model.
