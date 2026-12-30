# The terrain cycle defect is a cut-and-join statistic

Date: 2026-08-13T14:15:30+09:00
Agent: codex
Type: proof
Strand: QNEG

## Summary

In the outer-to-inner Froese--Renken factorization of a terrain graph `G`,
the cycle defect

```text
delta(G)={|E(G)|-|V(G)|+cyc(Pi(G))}/2
```

is exactly the number of edge transpositions that split a permutation cycle.
Consequently a D-cycle of genus `g` has exactly `g` split steps and
`|V(G)|-1+g` join steps.  In particular, genus one means literally one cut
among joins; it is not merely a numerical regrading by the Euler formula.

This strengthens the genus filtration in Claim 31 and supplies the useful
positive local statistic for a fixed-genus recurrence.

## Proof

Let `n=|V(G)|`, `m=|E(G)|`, and begin with the Froese--Renken base
permutation

```text
pi_0=(1,2)(3,4)...(2n-1,2n),
```

which has `n` cycles.  Process the `m` edge transpositions in any valid
outer-to-inner order.  Left multiplication by a transposition has exactly
two possibilities:

- if its two values lie in different cycles, it joins those cycles and
  lowers the cycle count by one;
- if they lie in the same cycle, it splits that cycle and raises the cycle
  count by one.

Write `J` and `S` for the respective numbers of join and split steps.  Since
every edge gives one step,

```text
J+S=m.
```

If `c=cyc(Pi(G))`, comparison of the initial and final cycle counts gives

```text
c=n-J+S.
```

Solving these two equations yields

```text
S={m-n+c}/2=delta(G),
J={m+n-c}/2.                                         (1)
```

This proves the assertion for every terrain graph.  When `Pi(G)` is a
D-cycle, `c=1` and Claim 31 identifies

```text
g={m-n+1}/2.
```

Equation (1) therefore gives `S=g` and `J=n-1+g`.

There is also a graph-level interpretation of the first cut.  Every prefix
of the outer-to-inner edge order is again terrain-like: if two prefix edges
cross, their forced outer edge belongs to `G` and has already been processed.
Before the first split, (1) gives defect zero for the prefix, so Claim 31
implies that the prefix graph is a forest.  Within a forest component the
partial permutation has one cycle, while different components support
disjoint cycles.  Hence the first split edge joins two vertices already in
the same forest component and creates the first graph cycle.

For a genus-one D-cycle the final graph is connected with `m=n+1`, hence has
cycle rank two.  Its fixed edge order therefore has exactly two
graph-redundant edges: the first is the unique split just described, and the
second is a join.  This gives a canonical ordered cut/heal pair for the
genus-one problem.  Deleting that pair need not preserve the terrain
condition, so no tree bijection is asserted at this stage.

## Canonical implications

- Strengthen Claim 31 by identifying its defect with the exact number of
  cycle-splitting transpositions.
- Treat genus one as a positive one-cut/one-heal construction problem.
