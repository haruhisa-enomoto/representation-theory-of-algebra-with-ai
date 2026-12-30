# One-binomial field comparison

Date: 2026-07-21T11:22:11+09:00
Agent: codex

## Result

The one-binomial and binomial-plus-monomial strata from claim 2 were recomputed
over `GF(3)` and the rationals. The exact finite scope is 290,369 presentation
orbits per field, hence 580,738 new field/presentation classifications.

Both new fields reproduce the `GF(2)` result exactly:

| outcome per field | count |
|---|---:|
| not 1-Gorenstein | 290,343 |
| terminal assignment not well-defined | 1 |
| terminal assignment nonbijective | 11 |
| Auslander--Gorenstein | 14 |
| counterexample | 0 |
| resolution cutoff | 0 |

For each of the six strata, the SHA-256 hash of the complete non-comment
survivor certificate is identical in all three fields. Thus the same candidate
identifiers have the same terminal maps and witness details, not merely the
same aggregate counts.

The field selector uses the same generator and delegates every quotient and
module calculation to Rust QPA. Odd-characteristic and rational runs are
deliberately limited to the one-binomial families: the multi-binomial
canonicalizer records the full relation subspace over `GF(2)` and would not be
a valid deduplicator over another field.

Commands, exact strata, conventions, counts, and certificate hashes are in
[`one-binomial-field-comparison.md`](../../../results/ar-map-counterexample/one-binomial-field-comparison.md).

## Algebraically closed consequence

All algebras are split basic. Claim 3 therefore transfers the `GF(3)`
classification to its algebraic closure and the rational classification to
every characteristic-zero field extension. Together with claim 4, the
coefficient-one presentations in this scope have no counterexample over
algebraically closed fields of characteristics zero, two, or three.

## Canonical implications

- Admit the exact three-field boundary as claim 5.
- Deprioritize further prime-field repetition of coefficient-one relations.
- Prioritize genuine relation parameters or controlled oriented cycles.
