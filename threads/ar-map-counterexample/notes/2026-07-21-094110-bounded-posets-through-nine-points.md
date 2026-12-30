# Bounded-poset search through nine points

Date: 2026-07-21T09:41:10+09:00
Agent: codex

## Result

An exhaustive source-faithful Rust-QPA computation over `GF(2)` found no
counterexample to the AR-map characterization among incidence algebras of
bounded posets with at most nine points.

Every bounded `n`-point poset is obtained uniquely up to isomorphism by
adjoining a minimum and maximum to an unlabeled `(n-2)`-point poset. The Rust
generator canonicalizes the strict relation under all permutations and obtains
the standard interior-poset counts

```text
1, 1, 2, 5, 16, 63, 318, 2045
```

for interior sizes zero through seven. Thus the computed scope contains all
2,451 isomorphism classes of bounded posets on 2--9 points.

For each incidence algebra `A=GF(2)R`, Rust QPA constructs the actual quotient
algebra and right modules. It checks that the projective cover of every
indecomposable injective is injective, computes every minimal projective
resolution, reads the decomposition of its last nonzero term, and tests whether
the terminal assignments form a permutation. In every bijective case it also
computes the injective dimensions of the indecomposable projectives. If `P(j)`
occurs in degree `d` of the projective resolution of an indecomposable
injective, the program checks `id(P(j))<=d`; dualizing the direct sum of these
resolutions gives the corresponding Auslander bounds. Incidence algebras have
finite global dimension, so passing those bounds gives Auslander regularity.

The exact outcome is:

| points | total | not well-defined | nonbijective | Auslander regular |
|---:|---:|---:|---:|---:|
| 2 | 1 | 0 | 0 | 1 |
| 3 | 1 | 0 | 0 | 1 |
| 4 | 2 | 0 | 0 | 2 |
| 5 | 5 | 1 | 1 | 3 |
| 6 | 16 | 6 | 4 | 6 |
| 7 | 63 | 33 | 19 | 11 |
| 8 | 318 | 207 | 87 | 24 |
| 9 | 2,045 | 1,562 | 433 | 50 |

There were no 1-Gorenstein failures, as expected for bounded incidence
algebras, and no resolution reached the cutoff `2n+2`. The program calibrates
against the diamond and pentagon cases; its complete 8-point aggregate also
matches the earlier original GAP/QPA sweep.

The durable program, per-candidate certificates, commands, hashes, conventions,
and backend provenance are recorded in
[`bounded-posets-through-9.md`](../../../results/ar-map-counterexample/bounded-posets-through-9.md).

## Scope limit

This is `verified-computationally` only over `GF(2)`. It does not exclude
characteristic-dependent counterexamples over an algebraically closed field,
bounded posets with at least ten points, or non-incidence algebras. The current
canonicalizer is factorial in the interior size and becomes the bottleneck at
ten points; the Rust-QPA module classification itself is fast enough to scale.

## Canonical implications

- Admit the exact finite boundary as claim 1 of this thread.
- Treat bounded-poset incidence algebras through nine points over `GF(2)` as an
  exhausted search stratum.
- For a ten-point extension, replace the canonicalizer before increasing the
  QPA workload; in parallel, prioritize structurally different nonmonomial
  1-Gorenstein families.
