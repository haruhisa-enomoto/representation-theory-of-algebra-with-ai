Date: 2026-07-16T21:08:34+09:00
Agent: codex
Type: counterexample
Campaign: representation-directed graded OP
Strand: filtered boundary transport
Related strands: Claim 110, augmented Schur bars, Iyama characteristics

# One-support-edge gate realization fails already in inward A3

## Outcome

The reversed rank-one bar pivot explains the one-unit grade shift in the
Claim 110 cross identity, but it cannot by itself be the state-level gate
comparison.  Consider the smallest literal support-incidence model:

```text
LHS state E -> same-grade RHS state E,
LHS state E -> shifted RHS state E-{x}.
```

These are respectively the only identical-support wall edge and the only
one-selected-object pivot edge compatible with the displayed grades.  The
resulting bipartite graph has no perfect matching on any of the six fixed
endpoint frames.  More strongly, it already has isolated LHS states:

| control | LHS/RHS states | maximum matching | isolated LHS |
|---|---:|---:|---:|
| inward hereditary `A3` (each of two frames) | `6/6` | `4` | `2` |
| hereditary `D4` (each of three arm frames) | `88/88` | `55` | `26` |
| equioriented hereditary `A4` | `36/36` | `19` | `15` |

Thus no two-term comparison whose differential is supported only on these
literal edges can realize the cross identity.  Complete multi-rung AR
characteristics are necessary already in inward `A3`; the phenomenon is not
caused only by the three-arm D4 cap.

This does not refute the filtered hammock-dual bar construction in
`2026-07-16-210029-codex-filtered-hammock-dual-bars-and-common-endpoint-corner.md`.
It determines how that construction must be used: the reversed pivot atom
supplies a local shifted subquotient, but the state differential must run
through the full Iyama characteristic and can connect nonadjacent supports
after intermediate occurrence terms are totalized.

## Exact model

For a double-boundary state `E` in the remaining vertex set, write

```text
L(E)=Q'' and D1 and not(C1 and rho>=0 and C2),
H(E)=S'' and not C1,
S(E)=S'' and D1 and D2 and not(C1 and rho>=0).
```

The cross identity counts `L(E)` at grade `|E|`, `H(E)` at displayed grade
`|E|+1`, and `S(E)` at grade `|E|`.  Hence the literal one-support-edge graph
has left vertices `{E:L(E)}` and two kinds of right vertices, with edges

```text
E -- H(F) iff F proper-subset E and |E-F|=1,
E -- S(F) iff F=E.                                      (1)
```

No package, sign, or Hom condition is relaxed in this audit.  Formula (1)
only tests whether the already proved state counts can be the boundary of the
single-pivot support cube.

For example, in the inward-A3 frame `(omega,z)=(1,3)`, the two LHS supports

```text
{4,5},             {2,4,5}
```

are isolated under (1).  In the arm-rotated frame `(1,5)`, the corresponding
witnesses are `{3,4}` and `{0,3,4}`.  The smallest stored D4 witness in frame
`(1,4)` is `{5,6,7,8,9}`, and the A4 witness is `{0,5,6}`.

Because an isolated LHS generator has zero differential in every two-term
complex supported on (1), equality of the two total dimensions cannot be
realized by such a complex even though the grade profiles agree.

## Consequence for the filtered route

There are now three distinct levels, which must not be conflated.

1. The augmented bar provides the canonical support filtration and the exact
   shifted tensor quotient for adding one selected object.
2. Hammock duality reverses that quotient into the shifted dual subcomplex,
   explaining the handedness and grade shift.
3. The gate-state comparison cannot stop there: it must retain the
   intermediate radical layers, mesh diagonals, and wall terms of a complete
   characteristic.  Only after those terms are totalized may the comparison
   return to the free modules on closure states.

This agrees with the old A3 mixed clause: its required map passes through the
middle of `0->1->2->5->0` and is invisible to literal support adjacency.
Likewise, it agrees with the D4 instruction to use the identity on the
unminimalized occurrence pair rather than a top-first anti-diagonal map.

## Reproducibility and status

The permanent verifier now computes the graph, a maximum matching, both
degree histograms, and a minimal isolated witness for every endpoint frame:

```text
uv run python experiments/op-invariance/double_boundary_schur_pivot.py
```

- script: `experiments/op-invariance/double_boundary_schur_pivot.py`;
- certificate: `data/op-invariance/double_boundary_schur_pivot.json`, key
  `one_support_edge_model` in each case;
- summary: `results/op-invariance/double_boundary_schur_pivot.md`.

Status is `verified-computationally` in exactly the six fixed frames.  The
logical implication for a two-term complex supported only on (1) is exact.
No claim is made against longer characteristic transport, nonlocal support
edges, or OP.

## Proposed ledger changes

1. Record the one-support-edge model as refuted by isolated LHS states already
   in inward A3.
2. Refine the active filtered gate: the reversed bar pivot supplies the local
   shift, but the comparison differential must traverse complete Iyama
   characteristics before returning to closure-state generators.
3. Retain D4 as the branching/occurrence control, not as the first reason a
   one-pivot state map fails.
