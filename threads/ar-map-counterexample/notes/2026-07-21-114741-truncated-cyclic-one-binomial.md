# Truncated cyclic one-binomial search

Date: 2026-07-21T11:47:41+09:00
Agent: codex

## Result

An exhaustive Rust-QPA search over `GF(2)` tested all 4,448 presentation orbits

```text
A = GF(2)Q / (J^L, p+q)
```

where `Q` is a connected simple directed quiver with an oriented cycle on
three or four vertices, `L` is three or four, and `p,q` are distinct parallel
paths of lengths at least two and strictly below `L`.

Every candidate fails the necessary 1-Gorenstein gate: for at least one
indecomposable injective, its Rust-QPA projective cover is not injective. Thus
none reaches a well-defined bijective terminal assignment, and no
counterexample or resolution cutoff occurs.

| vertices | truncation | presentations |
|---:|---:|---:|
| 3 | `J^3` | 3 |
| 4 | `J^3` | 281 |
| 3 | `J^4` | 34 |
| 4 | `J^4` | 4,130 |

Rust enumerates and canonicalizes presentations, while Rust QPA constructs
each quotient and performs every module calculation. The dense four-vertex
`J^4` slice was partitioned by arrow count to prevent Gröbner cost from hiding
progress; the slices exactly partition all 4,130 presentations.

The full scope, commands, conventions, per-slice counts, and compact
certificate are recorded in
[`truncated-cyclic-one-binomial-gf2.md`](../../../results/ar-map-counterexample/truncated-cyclic-one-binomial-gf2.md).

Claim 3 transfers the same classifications to the algebraic closure of
`GF(2)` because these quotients are split basic.

## Canonical implications

- Admit this exact cyclic boundary as claim 6.
- Do not scale the unstructured radical-truncation family to larger quivers:
  it uniformly misses the necessary 1-Gorenstein locus.
- Generate future cyclic candidates from a construction known to preserve
  1-Gorensteinness, then use Rust QPA for the terminal-map and Auslander tests.
