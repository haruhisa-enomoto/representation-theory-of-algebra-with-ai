# Fontaine--Plamondon exceptional unitary-frieze bound

Date: 2026-08-19T00:52:04+09:00
Agent: Codex (GPT-5)
Status: verified-computationally

## Question and scope

The paragraph at Fontaine--Plamondon, arXiv:1409.3698v2, TeX lines
386--392, concerns the four exceptional types `E6`, `E7`, `E8`, and `F4` and
states the following formal conjecture:

> The value of a frieze at a node in a Dynkin diagram is less than the maximal
> value of the node over the set of unitary friezes, that is, friezes obtained
> by evaluating all cluster variables in a given cluster to `1`.

The next sentence calls this an upper bound.  Accordingly, and because a
maximizing unitary frieze itself gives equality, the verifier checks the
mathematically coherent intended relation `<=`, not a literal strict
inequality.  It checks every positive integral frieze in each of the four
exceptional types and every node.

Paper URL: https://arxiv.org/abs/1409.3698v2

## Conventions and encoding

The initial nodes use the Fontaine--Plamondon/Zhang numbering.  The `E_n`
diagram has edges

```text
1--4--3--2,    4--5--...--n,
```

and is oriented so that its exchange relations include
`x_4 x_4' = x_1 x_3 + x_5`.  Type `F4` is oriented so that
`x_3 x_3' = x_2^2+x_4`.

A seed is represented by its exchange matrix and ordered `d`-vectors.  The
unordered `d`-vector cluster is its exact finite-type identifier.  Mutation of
exchange matrices, `d`-vectors, and values is performed with exact Python
integers and `Fraction`s.

For every cluster, specializing that cluster to all ones and reversing a
shortest mutation path gives the corresponding unitary point in the fixed
initial chart.  Non-unitary points are generated from the complete
Gunawan--Muller elementary-core classification:

- the `D4` and `D6` cores are generated from the all-spoke oriented-cycle
  cluster with every spoke assigned a proper divisor of the puncture valence;
- the `B3` core used in `F4` is obtained by folding the invariant `D4` core;
- the four interior `E8` points are the four tuples listed by Zhang at
  arXiv:2503.08800v1, TeX lines 1435--1476.

For every seed and every subcluster deletion with a matching core, the verifier
sets the deleted subcluster to `1`, assigns the core values on the complement,
and reverses the mutation path.  It deduplicates the resulting fixed-chart
points.  Horizontal translation preserves both friezes and unitary friezes,
so the fixed-chart maximum at node `i` is the maximum along the corresponding
row of the repetition quiver.

## Implementation

- Program: `experiments/paper-conjecture-resolutions/verify-fontaine-plamondon-exceptional-frieze-bound.py`
- Backend: CPython 3.12.11, standard library only
- Arithmetic: exact integers and rational numbers; no randomness
- Exact command from the repository root:

```text
UV_CACHE_DIR=/tmp/hc-uv-cache uv run python experiments/paper-conjecture-resolutions/verify-fontaine-plamondon-exceptional-frieze-bound.py
```

## Output

- Machine-readable artifact:
  `data/paper-conjecture-resolutions/fontaine-plamondon-exceptional-frieze-bound.json`
- Certificate/verifier:
  `experiments/paper-conjecture-resolutions/verify-fontaine-plamondon-exceptional-frieze-bound.py`

The exact census is:

| Type | Unitary | All | Non-unitary extensions |
|---|---:|---:|---|
| `E6` | 833 | 868 | 35 from `D4` |
| `E7` | 4,160 | 4,400 | 220 from `D4`, 20 from `D6` |
| `E8` | 25,080 | 26,952 | 1,596 from `D4`, 272 from `D6`, 4 interior |
| `F4` | 105 | 112 | 7 from `B3` |

The nodewise maxima over unitary friezes and over all friezes are identical:

| Type | Unitary maxima = all-frieze maxima |
|---|---|
| `E6` | `(26, 13, 69, 307, 69, 13)` |
| `E7` | `(102, 33, 419, 6425, 816, 142, 19)` |
| `E8` | `(2137, 196, 20163, 2820839, 134632, 9341, 599, 40)` |
| `F4` | `(10, 63, 307, 26)` |

The seed engine independently recovers the known cluster counts for `A2`,
`A3`, `D4`, and `D5`.  It also verifies each of Zhang's four interior `E8`
points through all 25,080 cluster charts: every cluster-variable value is an
integer at least two, and their largest value is 41.

## Result

The intended non-strict Fontaine--Plamondon bound holds at every node for all
positive integral friezes of types `E6`, `E7`, `E8`, and `F4`.  Since the
unitary friezes are included among all friezes, the two nodewise maxima are in
fact equal in every case.

## Canonical implications

This exact finite computation, together with the complete literature
classification of the friezes being enumerated, proves the formal conjecture
at the exceptional-type scope established by its immediately preceding
paragraph.
