# Result: dimension-eleven three-simple closure

Date: 2026-07-23T05:47:44+09:00
Agent: codex
Status: proved/agent (structural theorem); verified-computationally (GF(2) audit)

## Outcome

Let `A` be a split basic finite-dimensional algebra over an arbitrary field,
with exactly three simple modules. If `A` has finite global dimension and
`det C(A)=-1`, then

```text
dim_k A >= 12.
```

Thus all 13 necessary dimension-11 Cartan/quiver pair orbits from claim 22
are excluded. This closes the former nonmonomial dimension-11 frontier; it is
not merely a closure of selected coefficient charts.

## Exclusion mechanism

The 13 pair orbits divide exactly as follows:

| Mechanism | Pair orbits | Reason |
|---|---:|---|
| Pure self second syzygy | 9 | For `A` or `A^op`, the exact `(C,R)` formula gives `Omega^2(S_i) = S_i^2` |
| Radical-power support contradiction | 2 | Claim 19 requires `J^4 != 0` or `J^5 != 0`, but every path of that length has a zero radical-square subpath corner |
| Positive radical grading | 2 | `J^4=0` and the radical layers split multiplicatively; one row uses an arrow-lift transvection |

For arrows `R_st` from `s` to `t`, the proof uses the exact corner matrix

```text
H_ts = C_ts - delta_ts - R_st = dim_k e_t J^2 e_s.
```

A nonzero path must have every contiguous subpath nonzero, so `H` provides a
relation-independent support test even for inhomogeneous presentations.

The full proof, including the row-by-row table and the grading construction,
is [2026-07-23-054744-three-simple-dimension-eleven-closure.md](../../threads/cartan-determinant-counterexample/notes/2026-07-23-054744-three-simple-dimension-eleven-closure.md).

## Complete GF(2) presentation audit

An independent length-left-lexicographic Gröbner-cell enumeration includes the
pure-quadratic degenerations omitted by the earlier cubic-nontip census:

```text
29 fixed-label cells,
71 ambient assignments,
62 exact fixed-tip dimension-11 determinant-minus-one points,
46 path-length-homogeneous points,
16 genuinely inhomogeneous points.
```

The language enumeration is exhaustive: every pair pattern has only three or
four normal-path slots above the arrows, whereas a normal length-four word in
a loopless quiver forces at least five distinct normal contiguous subwords of
length at least two. Longer normal words are therefore impossible too.

Wilson excludes the 46 homogeneous points. QPA certifies a reachable
syzygy-summand two-cycle for both `A` and `A^op` at all 16 inhomogeneous
points. The other nine assignments gain an extra tip and have dimension 10.
This computation corroborates the theorem but is not a dependency of its
field-independent proof.

## Artifacts

- Structural table verifier:
  [three-simple-dimension11-structural-exclusion.py](../../experiments/cartan-determinant-counterexample/three-simple-dimension11-structural-exclusion.py)
  and JSON.
- Complete binary cell verifier:
  [three-simple-dimension11-complete-gf2-python-qpa.py](../../experiments/cartan-determinant-counterexample/three-simple-dimension11-complete-gf2-python-qpa.py)
  and JSON.
- Necessary frontier:
  [three-simple-low-dimension-frontier.py](../../experiments/cartan-determinant-counterexample/three-simple-low-dimension-frontier.py)
  and JSON.

The QPA audit used the `qpa-rust` Python binding 0.1.0 over `GF(2)`, with
left-to-right path products and right modules for both orientations.

## Boundary

This proves no assertion for four or more simples, nonsplit algebras, or the
new dimension-12 frontier. It does not produce a Cartan-determinant
counterexample.
