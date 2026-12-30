# Row-parity critical section over the Genocchi core

Date: 2026-08-13T09:50:03+09:00
Agent: codex
Type: computational structure
Strand: QNEG

## Summary

The odd-left-first matching has a much stronger relation to right-covered
terrain graphs than its global signed sum suggests. Through `r=4`, its
critical set projects bijectively onto `RCT_r`. At the first corrected rank
`r=5`, it still contains one rank-preserving representative over every
right-covered projection, plus a single sign-opposite correction between two
projection fibers.

This turns the canonical half-cancellation mechanism into two explicit tasks:

1. transport the chosen representative inside each right-covered fiber to
   the canonical sparse lift;
2. match the sparse projection-level correction fibers.

Both tasks are completed exactly through `r=5` by the alternating paths in
the hierarchical matching certificate.

## 1. The full parity-first matching

On all of `TLbar_(2r)`, scan the nonpath edges in the order

```text
odd one-based left endpoint first;
even one-based left endpoint second;
lexicographic order within both blocks.               (1)
```

Let `S_r` be the critical set. Exact BDD evaluation gives

```text
 r    #S_r    even criticals    odd criticals
 1       1          1                 0
 2       1          0                 1
 3       3          3                 0
 4      17          0                17
 5     157        156                 1.
```

For `r<=4`, even-vertex projection restricts to a bijection

```text
S_r -> RCT_r.                                         (2)
```

The critical representative need not be the canonical lift: at `r=4`, one
of the `17` representatives differs from its canonical lift by a
rank-preserving two-edge exchange.

## 2. The first secondary projection defect

At `r=5`, the `157` critical graphs occupy `156` projection fibers. Every
one of the `155` right-covered graphs occurs. Their fibers have size one,
except for

```text
H_star={15,25,35,45},                                 (3)
```

whose fiber has two even criticals, one of them its canonical lift. There is
one additional non-right-covered projection

```text
H_def={15,25},                                        (4)
```

whose fiber consists of one odd critical. Thus the two exceptional fibers
contribute `+2-1=+1`, just as one ordinary right-covered fiber should. All
other right-covered fibers contribute one even critical.

Consequently the signed critical projection distribution is the indicator
of `RCT_5`, corrected by

```text
+[H_star]-[H_def].                                    (5)
```

The global signed sum is still `155=G_10`, but (5) exhibits why this is not
an independent positive collapse of each projection fiber.

Status: `verified-computationally` on all `15366679` graphs in
`TLbar_10`, represented by the exact BDD.

## 3. Rank-preserving transports

Among the `154` singleton right-covered fibers at `r=5`:

```text
129 critical representatives equal the canonical lift;
 22 differ from it in two edges;
  3 differ from it in four edges.
```

Every representative has the same edge rank as its canonical lift. The
differences are auxiliary mixed-edge slides within even-left rows. After the
canonical lift is removed, the corresponding complement criticals are joined
by `22` alternating paths of length three and three paths of length seven.
Equivalently, in the full matching these are rank-preserving transports of
length four and eight from the selected representative to the canonical one.

Finally, the extra representative over (3) and the odd representative over
(4) are joined by the unique cross-projection alternating path, of length
five. Switching all these paths leaves exactly the canonical lifts critical;
deleting them then gives the perfect complement matching.

## 4. Emerging all-rank formulation

The stable target is no longer a formula for each raw decimation fiber. It is
a critical-section theorem for (1):

- one rank-correct representative over every right-covered projection;
- a sparse sign-balanced family of additional projection defects;
- row-local transports to the canonical sparse lifts;
- secondary paths matching the remaining defects.

Only the finite range `r<=5` is established. In particular, neither sparsity
of the higher defect family nor bounded transport length is yet proved.

## 5. Evidence

- `experiments/type-a-pretorsion-combinatorics/terrain_hierarchical_half_cancellation.py`;
- `data/type-a-pretorsion-combinatorics/terrain_hierarchical_half_cancellation_v1.json`;
- `results/type-a-pretorsion-combinatorics/terrain_hierarchical_half_cancellation_v1.md`.

The artifact stores the full critical masks, projection groups, replacement
distances, coordinate stages, and augmentation paths.

## Canonical implications

1. Refine O1 from generic maximum matching to a critical-section and
   transport problem.
2. Record (5) as the first projection-level defect of the parity-first
   section.
3. Preserve the distinction between verified rank-five structure and the
   open all-rank sparsity/transport statement.
