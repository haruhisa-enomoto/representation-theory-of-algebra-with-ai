# Hierarchical canonical half-cancellation through rank five

Date: 2026-08-13T09:38:52+09:00
Agent: codex
Type: computational mechanism
Strand: QNEG

## Summary

The canonical-lift half-cancellation conjecture is now verified exactly for
`r<=5`. More importantly, the matching has a visible hierarchy. A natural
row-parity coordinate matching removes all but `52` of the `15366524`
noncanonical terrain graphs at `r=5`; only `26` short alternating-path
switches are needed to finish it.

Thus the rank-five result is not a black-box maximum matching on fifteen
million vertices. It gives a plausible all-rank architecture:

1. eliminate odd-left rows by local Boolean toggles;
2. eliminate the remaining even-left deviations;
3. absorb a small secondary critical family by bounded alternating-path
   corrections.

## 1. Why left-endpoint parity is natural

Every canonical lift `L(H)` has only edges whose one-based left endpoint is
even. This follows directly from the sparse-lift construction in Claim 4.
It is therefore natural to protect the canonical core while first scanning
all coordinates whose one-based left endpoint is odd.

On `TLbar_(2r)\K_r`, use the coordinate order

```text
odd one-based left endpoint, lexicographically;
even one-based left endpoint, lexicographically.          (1)
```

At a scanned edge `e`, pair all still-unmatched `G,G triangle {e}` for which
both graphs remain terrain-like and noncanonical. This is a disjoint one-edge
matching, and every pair contributes `q^d(1+q)` to the rank polynomial.

Order (1) is already perfect for `r<=3`. At `r=4` it leaves one even and one
odd critical graph. They are connected by a length-three alternating path,
so one switch makes the matching perfect.

At `r=5`, order (1) gives

```text
15366524 objects -> 7683236 pairs + 52 criticals.
```

The criticals split as `26` even and `26` odd. Sequential breadth-first
augmentation matches them with `22` paths of length `3`, one of length `5`,
and three of length `7`.

Status: `verified-computationally` for every graph in the closed strata
`1<=r<=5`.

## 2. Exact BDD certificate

Directly materializing the rank-five flip graph would obscure the structure.
Instead, use one Boolean variable for every nonpath edge. The terrain class is
the model set of the Horn clauses

```text
not {a,c} or not {b,d} or {a,d},       a<b<c<d.       (2)
```

A reduced ordered binary decision diagram represents (2) exactly. The BDD
model count at `r=5` is `15366679`, and removal of the `155` explicitly
constructed canonical lifts leaves `15366524` models.

Let `F` be the current family and let `F_0,F_1` be its cofactors at the next
edge variable. The contexts paired at that coordinate are exactly

```text
F_0 intersect F_1.                                    (3)
```

Removing both copies of (3) is precisely the coordinate matching, not a
parity-only surrogate. Iterating (3) produces the `52` exact critical masks.
The verifier then searches the same BDD-defined flip graph for alternating
paths and records every vertex on every switch. It verifies after each switch
that old matching edges and new flip edges alternate, and at the end that all
vertices have a symmetric one-edge partner.

The full rank-five BDD uses `749480` nodes and completes in a few seconds in
the recorded environment. No open-ended enumeration or sampling is involved.

## 3. Combinatorial meaning

The canonical core has size `G_10=155`, while its complement has more than
fifteen million objects. Nevertheless, the fixed local order (1) compresses
the entire obstruction to `52` graphs. This is substantially stronger
evidence than equality of even and odd cardinalities or a generic maximum
matching certificate.

It also explains how the earlier decimation failure should be interpreted.
Fiberwise cancellation was too rigid, but the defect is secondary and sparse
after the right coordinates are exposed first. The augmenting paths reorganize
earlier local pairs without changing the canonical Genocchi core.

The open proof problem is now concrete: describe the residual family after
(1) recursively, and construct its alternating-path switches uniformly. The
small path lengths through `r=5` suggest local correction templates, but no
all-rank bound is yet proved.

## 4. Evidence

- `experiments/type-a-pretorsion-combinatorics/terrain_hierarchical_half_cancellation.py`;
- `data/type-a-pretorsion-combinatorics/terrain_hierarchical_half_cancellation_v1.json`;
- `results/type-a-pretorsion-combinatorics/terrain_hierarchical_half_cancellation_v1.md`.

## Canonical implications

1. Raise the exact object-level half-cancellation boundary from `r<=4` to
   `r<=5`.
2. Use odd-left-first coordinate matching plus secondary alternating paths as
   the primary constructive route.
3. Keep the all-rank matching open; the finite BDD certificate does not prove
   uniform bounded correction length.

