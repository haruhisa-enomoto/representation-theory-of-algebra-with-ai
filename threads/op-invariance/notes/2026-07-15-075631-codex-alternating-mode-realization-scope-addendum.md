Date: 2026-07-15T07:56:31+09:00
Agent: codex
Type: correction
Strand: marked-ideal-factors
Campaign: universal-op-algebraically-closed
Related strands: cumulative-refinement, relative-op

# Addendum: the alternating mode is a formal kernel, not a realized control defect

## Scope clarification

The alternating vector

```text
delta_s=c_b(-1)^s binom(b,s)
```

in
`2026-07-15-075257-codex-native-prefix-fubini-and-alternating-mode-obstruction.md`
is the unique **formal** one-dimensional kernel left after discarding the
`r=0` row of the binomial prefix transform.  No nonzero instance of this mode
is realized by any recorded exact control.

Indeed the permanent cumulative-marked artifact records equality of the
complete marked polynomials, not merely equality of the nonempty-prefix rows,
for

```text
A2,
inward A3,
D4 star,
lollipop,
crossing,
uncrossed double fork.
```

Consequently every rank `b` in those six controls has

```text
c_b=[q^b](R_Q-R_S)=0
```

and hence `delta_s=0` for every mark size.  They realize only the zero vector
in the formal kernel.

The kernel calculation nevertheless gives a rigorous no-go: Boolean
prefix-incidence identities alone have no algebraic way to exclude a nonzero
OP defect.  It does **not** prove that the alternating pattern is compatible
with nonnegative marked counts, tau-category realizability, or an actual
representation-finite algebra.  Realizability of a nonzero mode is exactly as
open as finding an OP counterexample in the present campaign.

## Verification

An in-memory integer check verified the stated triangular inverse and kernel
for every `0<=b<=25`.  Independently, the stored artifact

```text
data/op-invariance/cumulative_marked_mobius_probe.json
```

was read back and its plus/minus marked coefficient maps were compared
entrywise for all six controls; every map agreed.  This addendum makes no new
computational claim beyond that permanent artifact.

## Proposed ledger changes

- When recording the alternating-mode obstruction, call it the unique formal
  kernel of the nonempty-prefix transform.  State explicitly that every
  recorded exact control has `c_b=0`, so no nonzero alternating mode is
  currently realized.
