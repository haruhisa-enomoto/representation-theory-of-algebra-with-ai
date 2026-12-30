# Rank-two original-source c=13 closure over GF(2)

Date: 2026-07-23T05:48:39+09:00
Agent: codex
Status: verified-computationally

## Outcome

The ten original-source coefficient cells with coordinate count `c=13` are
exhausted over `GF(2)`. All ten use the alternating `(2,2)` quiver.

| Cells | Ambient | Admissible | `det=-1` | Fixed | Changed | Actually inhomogeneous |
|---:|---:|---:|---:|---:|---:|---:|
| 10 | 81,920 | 78,080 | 6,448 | 244 | 6,204 | 751 |

Every determinant-`-1` point has a reachable syzygy-summand cycle for both
the algebra and its opposite. There are no bound hits. Across the 12,896
orientation checks, four cycles have length one and 12,892 have length two;
the search uses at most nine interned modules, six expansions, and discovery
depth three.

The determinant-`-1` counts by source seed orbit are

```text
27:32, 36:20, 37:32, 45:72, 58:272,
67:172, 69:2504, 73:2624, 122:688, 125:32.
```

These are raw parameter points, not algebra-isomorphism classes.

## Computation and conventions

The exact run used the `qpa-rust` Python binding 0.1.0 over `GF(2)`.
Paths multiply left to right in length-then-left-lexicographic order. Module
computations use right modules for `A` and `A^op`. QPA preflight passed.
The complete run took 160.93 seconds.

The tracked verifier is
[two-point-original-ambient-c7-c12-gf2-python-qpa.py](../../../experiments/cartan-determinant-counterexample/two-point-original-ambient-c7-c12-gf2-python-qpa.py);
despite its historical filename, it now has exact assertions through `c=13`.
The compact exact output is
two-point-original-ambient-c13-gf2.json.
It records the completed-program and output hashes, source-frontier hash,
search bounds, exact aggregate invariants, and canonical regeneration command.

## Updated recorded closure

Adding this layer, the original four-quiver source is closed through `c=13`.
Its `c=7,...,13` layers contain 85 cells, 158,720 assignments, and 20,307
admissible determinant-`-1` points.

Across every recorded rank-two `GF(2)` ambient package there are now

```text
556 cells,
206,896 raw assignments,
193,607 admissible assignments,
39,533 admissible determinant-minus-one assignments,
5,027 actually inhomogeneous determinant-minus-one assignments.
```

All 39,533 negative points are cycle-certified in both orientations.

## Canonical implications

- Claim 21 extends the original-source closure from `c<=12` to `c<=13`.
- The next untested original-source layer is `c=14`, with 11 cells and
  180,224 raw binary assignments.
- No counterexample occurs in the new layer.
