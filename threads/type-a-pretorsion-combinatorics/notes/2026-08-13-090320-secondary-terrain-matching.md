# Perfect secondary matchings for the first terrain corrections

Date: 2026-08-13T09:03:20+09:00
Agent: codex
Type: computational mechanism
Strand: QNEG

## Summary

The correction fibers which refute the naive signed-decimation conjecture do
admit an object-level cancellation. Their independent fiber matchings are not
compatible: the surviving representatives generally differ in many edges,
and one `m=10` fiber has three greedy criticals of mixed parity. Nevertheless,
rematching the union of each sign-opposite pair with the projection-defect
edge first gives a perfect coordinate matching.

The same rule works for all three first correction pairs:

```text
scan {2,8},
then scan all non-even-even nonpath edges in reverse lexicographic order.
```

Here `{2,8}` is the lift of the compressed projection edge `{1,4}`. Every
matched pair differs by one edge. Thus the secondary cancellation is a
rank-compatible Boolean pairing and gives a coefficientwise-positive
`(1+q)` quotient for each correction-pair union.

## 1. The three correction pairs

Use the projection masks and fibers from Claim 23. The paired unions and their
sizes are

```text
m=9:   (0,4),       81305+51221  =132526;
m=10:  (72,76),     289139+178637=467776;
m=10:  (584,588),   151237+102005=253242.
```

Within each pair, the compressed projections differ exactly by `{1,4}` and
the corresponding terrain cores differ in whether the even-even edge `{2,8}`
is prescribed.

## 2. Coordinate matching

For an ordered coordinate list, scan its edges in order. At a coordinate `e`,
pair every two still-unmatched graphs `G,G triangle {e}` which both lie in the
chosen union. Pairs from distinct stages are disjoint, and each has rank
polynomial `q^d(1+q)`.

For each of the three unions, take the coordinate order

```text
{2,8} first,
all non-even-even nonpath edges afterward in reverse lexicographic order.
                                                               (1)
```

The exhaustive verifier finds no critical graph. The numbers of pairs are

```text
66263, 233888, 126621,
```

which are half the union sizes above.

Consequently, writing `P_H(q)` for the full rank polynomial of the fiber over
`H`, each polynomial

```text
P_0(q)+P_4(q),
P_72(q)+P_76(q),
P_584(q)+P_588(q)
```

is `(1+q)` times a polynomial with nonnegative integer coefficients. Their
exact `(1+q)`-valuations are `1,2,1`, respectively. Formula (1) explains the
first factor in every case.

Status: `verified-computationally` for all `853544` graphs in the three pair
unions.

## 3. Why this is a genuinely new layer

If one first matches inside each decimation fiber, the `m=9` correction
fibers each leave one critical graph but those two graphs differ in seven
edges. At `m=10`, the fiber over mask `584` leaves three critical graphs,
whereas the fiber over mask `588` leaves one. Hence the correction cannot be
removed by simply toggling `{2,8}` on the already chosen fiber survivors.

Putting `{2,8}` first changes the earlier pairings throughout the fibers. The
reverse scan then completes the rematching. This is exactly the hierarchy
suggested by the failed delta conjecture: projection-level defect coordinates
must act before the lower-level coordinates whose critical representatives
they reorganize.

## 4. Evidence

- `experiments/type-a-pretorsion-combinatorics/terrain_secondary_matching.py`;
- `data/type-a-pretorsion-combinatorics/terrain_secondary_matching_v1.json`;
- `results/type-a-pretorsion-combinatorics/terrain_secondary_matching_v1.md`.

The verifier regenerates all objects from the `42271` eight-vertex cores and
records every nonempty matching stage.

## Canonical implications

1. Strengthen Claim 23 with a perfect rank-compatible matching for all first
   correction pairs.
2. Replace a scalar signed-support interpretation by a hierarchical matching
   program: expose a projection defect edge, then match lower-level variables
   in reverse order.
