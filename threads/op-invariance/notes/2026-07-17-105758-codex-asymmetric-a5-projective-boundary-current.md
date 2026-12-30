Date: 2026-07-17T10:57:58+09:00
Agent: codex
Type: computation
Strand: representation-directed zero-flux
Related strands: bounded-harmonic gates, characteristic transport, weak OP

# The asymmetric A5 Shapley current lies on positive projective-radical cuts

## Outcome

The canonical `q=1` Shapley current from
`2026-07-17-103754-codex-canonical-shapley-mesh-current.md` was computed
exactly on the hereditary zigzag `A5` control.  Its bounded-harmonic box has
`24,883,200` states, considerably beyond the earlier exact controls, and its
extended translation has three characteristics of unequal lengths.  This is
the first exact asymmetric control with two independent chiral cuts.

The Q and S endpoint totals are both `720`.  The characteristic current is

```text
(-78190813/180180,
  127822949/180180,
 -12408034/45045).
```

Let `b_p` be the projective-radical boundary which puts minus the number of
indecomposable summand occurrences of `rad P` on the characteristic of `P`
and puts one on the characteristic of each radical occurrence.  For the
projectives `0` and `2` in this control,

```text
rad P_0 = [1],       b_0 = (-1,1,0),
rad P_2 = [3,1],     b_2 = (0,2,-2).
```

The current has the exact positive decomposition

```text
(78190813/180180) b_0 + (6204017/45045) b_2.           (1)
```

Thus the earlier `(-r a,a,...,a)` observations on inward `A3`, `D4`, and
loop-two-exits were not forced merely by a single branch or by arm symmetry.
The direction of the current is again the direction of projective radical
transport, now at two independent cuts.

## Certificate

The permanent triplet is

```text
experiments/op-invariance/shapley_a5_zigzag_branch_current.py
data/op-invariance/shapley_a5_zigzag_branch_current.json
results/op-invariance/shapley_a5_zigzag_branch_current.md
```

Run it with

```text
bash tools/uv-run python experiments/op-invariance/shapley_a5_zigzag_branch_current.py
```

The script reconstructs the Hom matrix, height, Nakayama pairing, and
extended-translation characteristics.  It enumerates the box in mixed-radix
chunks, aggregates every Shapley interaction type in exact integer counts,
forms the rational vertex and characteristic currents, checks equality of the
Q/S totals, and verifies `(1)` exactly.

## Strength audit

This does **not** prove weak OP and does not by itself supply a new lemma.  In
this control `b_0,b_2` span the full plane of characteristic vectors whose
coordinate sum is zero.  Consequently bare membership in the span of mesh
boundaries is equivalent here to the already-known equality of total Q and S
counts.  A universal statement of the form "the current is a sum of branch
boundaries" would repeat weak OP unless it also constructed the coefficients
locally without assuming that the total current is zero.

The positivity in `(1)` is a genuine mechanism discriminator.  It suggests
that a useful theorem would have to express the coefficient on a projective
radical cut as a manifestly nonnegative count or as the mass of an explicit
configuration-dependent slide through a complete AR characteristic.  This
fits the independently identified leftmost/rightmost subword slide in the
hereditary case.  Merely solving for boundary coefficients after computing
the current is not progress toward the proof.

## Proposed ledger changes

- Add the exact asymmetric zigzag `A5` control to the evidence for the
  canonical Shapley current: its two independent coefficients on
  projective-radical boundaries are strictly positive.
- Record the strength audit: existence of an unspecified mesh-boundary
  decomposition can be OP-equivalent whenever those boundaries span the
  zero-sum characteristic space.  Require a local coefficient construction
  or state-level transport before promoting this target as a proof lemma.
- Keep weak OP and graded OP open.
