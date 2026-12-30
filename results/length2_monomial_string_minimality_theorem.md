# Length-2 Monomial String Minimality

## Statement

Within connected representation-finite length-2 monomial string/no-band algebras, with loops and parallel arrows allowed, the minimal non-Peck trace-top quotient-closed lattice has `11` indecomposables. At `11` indecomposables, the only non-Peck cases found are the bowtie relabelings.

This is a bounded theorem for the stated class, not a theorem over all representation-finite algebras or all string algebras.

## Reduction

Let `n = |Q_0|` and `m = |Q_1|`.

For a length-2 monomial quotient, no arrow is killed by the relations. Therefore the `n` simple modules and the `m` length-one arrow string modules give at least

```text
n + m
```

indecomposable modules.

If the underlying quiver is connected, then `m >= n - 1`, so

```text
indecomposables >= n + m >= 2n - 1.
```

Consequences:

- A counterexample with at most `10` indecomposables must have `n <= 5`.
- A counterexample with at most `11` indecomposables must have `n <= 6`.
- If `n = 6` and the count is at most `11`, then necessarily `m = 5`.

Thus the completed 5-vertex endpoint plus the 6-vertex 5-arrow layer covers every possible connected length-2 monomial string/no-band case with at most `11` indecomposables.

## Evidence

- `results/minimal_monomial_counterexample_search_general_v5a10_m11.md`: completed all possible arrow counts through `5` vertices.
- `results/minimal_monomial_counterexample_search_general_v6a5_m11.md`: checked the only possible 6-vertex layer at cap `11`.
- `results/minimal_monomial_counterexample_search_general_v6a6_m11.md`: confirms the 6-arrow layer adds no case at or below `11` indecomposables.

The v5 endpoint finds no non-Peck case below `11`; at `11`, the only non-Peck cases are bowtie relabelings.

The v6a5 run adds one new 6-vertex cap-`11` row:

```text
general_m6_02030
```

It is Peck, with rank polynomial:

```text
[1, 6, 20, 45, 75, 96, 96, 75, 45, 20, 6, 1]
```

Therefore the bowtie examples are minimal in this class.

## Remaining Scope

Open directions beyond this result:

- longer monomial relations;
- non-monomial string/gentle relations;
- non-string representation-finite monomial algebras;
- a structural proof explaining why the bowtie factor cannot appear alone as a full algebra in this class.
