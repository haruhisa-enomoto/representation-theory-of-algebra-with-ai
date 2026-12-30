# Correction to the alternating-component mark diagnostic

Date: 2026-08-30T21:09:14+09:00

Agent: Codex (GPT-5.6)

## Scope and status

This note corrects the finite evidence recorded in
`2026-08-30-203133-alternating-component-mark-reduction.md`.  The abstract
alternating-component construction and its open-component count remain
proved.  The former computation did not enforce the distinct-middle-index
condition in Claim 57 and its two mark-bound conclusions are false for the
corrected deterministic opposed matching.  The correction and the new
749-state profile are `verified-computationally`.

## 1. The indexing error

An arrow occurrence is stored as

```text
("arrow", source, target, occurrence).
```

At a three-mesh, an upper port has form `(tau X,B_i)` and a lower port has
form `(B_j,X)`.  The opposed condition is therefore

```text
upper.target != lower.source,
```

that is, tuple positions `2` and `1`.  The initial verifier compared position
`1` on both tuples, hence `tau X` with `B_j`.  This usually differs regardless
of `i=j`, so same-arm splices were admitted.  Dually, the epic comparison was
wrong for the same reason.

The verifier now compares `(2,1)` for upper-monic to lower-monic matching and
`(1,2)` for lower-epic to upper-epic matching.  Inspection of the six-point
shared-resource example confirms that each selected pair now has distinct
middle indices.

## 2. What survives

Claim 58's graph construction does not use the erroneous coordinate test once
a legitimate Claim 57 matching is supplied.  Its conclusions remain:

- the alternating multigraph is a union of paths and cycles;
- its number of open components is exactly
  `R=sum_(X nonmonochromatic)(q_X-p_X-1)`; and
- a matching from the monochromatic `00/33` meshes to open components met by
  their selected passages proves terminal nonnegativity.

With the corrected lexicographically first opposed matching, the exact
749-state corpus still has no failure of this smaller Hall graph.  There are
5,327 open resources and 355 monochromatic demands in total.  In the 351
nonvacuous states, the minimum distinct-resource degree is one in 19 states,
two in 188, and three in 144.  Every state has a left-saturating matching.

## 3. What fails

The proposed sufficient two-mark conditions were

```text
at least two open passage occurrences at every monochromatic mesh;
at most two marked passage occurrences on every open component.
```

The corrected deterministic decomposition refutes both.

For the positive-definite six-point incidence algebra `incidence_6_16`, whose
order relation is

```text
0<1, 0<2, 0<3, 0<4, 0<5, 1<4, 1<5, 2<3,
```

the unique `00` demand has only one open passage.  The same failure occurs in
the hereditary `D8` orientations with masks

```text
24,40,48,56,72,80,88,96,104,112,120.
```

For `incidence_6_78`, with order relation

```text
0<4, 0<5, 1<3, 1<5, 2<3, 2<5, 3<5, 4<5,
```

all three passages of its unique `33` demand lie on one open alternating
component.  Thus its component mark load is three.

Using the other derangement uniformly does not give a uniform repair: on the
displayed witnesses it exchanges a one-open-passage profile with a
three-passages-on-one-component profile.  This is not an exhaustive theorem
about every simultaneous local choice, but it removes the two-mark shortcut
as the canonical proof target.  The exact surviving target is Hall for the
smaller demand--open-component graph.

Evidence:

- [`alternating-component-mark-diagnostics.md`](../../../results/magnitude-module-categories/alternating-component-mark-diagnostics.md)
- [`verify_alternating_component_mark_diagnostics.py`](../../../experiments/magnitude-module-categories/verify_alternating_component_mark_diagnostics.py)
- local output
  `data/magnitude-module-categories/alternating-component-mark-diagnostics.json`

## Canonical implications

- Correct Claim 58 from the two-mark criterion to the exact
  alternating-component Hall criterion.
- Withdraw the finite two-mark evidence and record the 13 explicit failures.
- Keep the alternating open-component realization of reserve as the live
  simplification; the universal Hall/no-exit theorem remains open.
