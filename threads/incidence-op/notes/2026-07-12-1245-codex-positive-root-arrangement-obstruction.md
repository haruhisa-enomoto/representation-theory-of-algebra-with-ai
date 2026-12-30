Date: 2026-07-12 12:45 JST
Agent: codex
Type: computation

# Positive-root hyperplane arrangements do not count quotient-closed subcategories

## Question

For a representation-directed algebra, the indecomposable dimension vectors
are the positive roots of its Tits form.  A natural attempt to extend the
hereditary Coxeter-arrangement mechanism is

```text
|L_Q(A)| = number of chambers of
           { dim(M)^perp : M in ind A }.                         (1.1)
```

The paired experiment

```text
experiments/incidence-op/root_arrangement_obstruction.py
data/incidence-op/root_arrangement_obstruction.json
results/incidence-op/root_arrangement_obstruction.md
```

tests (1.1) exactly on the campaign battery.  Its command is

```text
bash tools/uv-run python experiments/incidence-op/root_arrangement_obstruction.py
```

## Exact computation

For integer normal vectors `v_1,...,v_N` in `Z^d`, the script evaluates the
characteristic polynomial of the central arrangement by the subset-rank
formula

```text
chi(t) = sum_{J subseteq [N]} (-1)^|J| t^(d-rank{v_j:j in J}).    (2.1)
```

Zaslavsky's theorem then gives the chamber number as
`(-1)^d chi(-1)`.  Ranks in (2.1) are computed modulo `p=1000003`.  This is
an exact rational-rank certificate here: every vector entry has absolute
value at most the value recorded in the JSON, and the displayed Leibniz
bound `r! B^r` for every possible nonzero `r`-minor is strictly below `p`.
Hence a rationally nonzero minor cannot vanish modulo `p`; the reverse
implication is automatic.

The resulting counts are:

| algebra | indecomposables | `|L_Q|` | root-arrangement chambers |
|---|---:|---:|---:|
| radical-square-zero `A3` control | 5 | 18 | 18 |
| commutative diamond incidence algebra | 11 | 168 | 160 |
| `poset_n5_01_02_03_04_13_23` | 18 | 1536 | 1440 |
| `poset_n5_01_02_03_04_13_14_23` | 19 | 1800 | 1680 |

Thus (1.1) already fails for the four-element diamond, by `168-160=8`.
The two nontrivial five-element battery cases fail by 96 and 120.

## Consequence

Representation-directedness, uniqueness of indecomposables at positive
roots, and the Tits form do not by themselves turn weak OP into ordinary
root-hyperplane chamber counting.  Nor can (1.1) be repaired by a single
invertible change from dimension coordinates to projective, Euler, or other
`K_0` coordinates: an invertible linear transformation preserves the
arrangement intersection matroid and therefore preserves (2.1) and the
chamber number.

This obstruction concerns only the naive arrangement mechanism.  It does
not obstruct a Coxeter-word/Bruhat mechanism that also remembers the order
of the indecomposables in an Auslander--Reiten window.

## Proposed ledger changes

- Add to Dead ends: the hyperplanes perpendicular to the positive-root/
  indecomposable dimension vectors do not count quotient-closed
  subcategories for representation-finite incidence algebras; the
  commutative diamond has 168 quotient-closed subcategories but 160
  chambers.  Any fixed invertible `K_0` coordinate change has the same
  obstruction.
- Add the paired computation above as exact evidence for the stated four-case
  scope.
