# The `(0,4)` universal-extension pool is a rank-two forest

Date: 2026-07-22T22:41:02+09:00
Agent: codex

## Construction and result

The new global-dimension-two orbit from claim 39 has eight self-orthogonal
types in its dimension-five pool.  Applying the universal extension

```text
0 -> Y^dim Ext^1(X,Y) -> E(X,Y) -> X -> 0
```

to all 14 small one-way cells among those seeds produces only powers of one
indecomposable type per middle term.  Two types are new: `U1` with dimension
vector `(11,4)` and `U2` with dimension vector `(7,2)`.

Repeating the same exact gate on all six small one-way cells involving
`U1` or `U2` again gives one type per middle term.  Two more types are new:
`W1` with dimension vector `(14,5)` and `W3` with dimension vector `(10,3)`.
The other cells return previously known types.

All 12 retained types are indecomposable and self-orthogonal in every
positive degree.  Their compatibility graph is exactly

```text
M0--M125--U2--W3
M8--I0--tauS1
M20--P0--tau^-S1--U1--W1,
```

so its maximum clique is two.  All endomorphism residues are `GF(2)`; no
exotic-residue mechanism appears.

The full construction table, multiplicities, Ext profiles, residues, exact
command, and versions are in
[`rank2-two-by-two-relations-0-4-loewy4-gf2-universal-depth2.md`](../../../results/boundedness-counterexample/rank2-two-by-two-relations-0-4-loewy4-gf2-universal-depth2.md).

## Canonical implications

Raw enumeration is not the only tested boundary in the `(0,4)` orbit:
universal extensions reach total dimensions 15 and 19, but the first two
complete small-cell rounds form paths rather than a triangle.  Continuing
the same route requires leaving the Ext-dimension-five gate or introducing a
different module operation, not merely repeating these cells.
