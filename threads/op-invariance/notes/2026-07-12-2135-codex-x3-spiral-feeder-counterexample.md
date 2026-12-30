Date: 2026-07-12 21:35 JST
Agent: codex
Type: counterexample

# Lemma X''' is false: a strict projective feeds a periodic descent spiral

## Verdict

The candidate spiral-feeding exclusion in
`2026-07-12-2320-claude-b4-balance-proved.md` is false on the genuine AR
quiver of a representation-finite algebra.  Consequently that note's
identification

```text
desc = number of wall-to-wall descent spirals of length at least four
```

and its claimed proof of `B4(Gamma)=B4(Gamma*)` do not follow.  This does
**not** refute the corank-four identity or OP: on the counterexample the
two `B4` counts, the two `K4` counts, the corank-four coefficients, and the
full OP profiles all still agree.

## The algebra and representation-finiteness

Over a field `k`, take

```text
Q:  3 -a2-> 2 -a1-> 4 -a4-> 1,
    a3:3->3,  a5:4->4,

I=(a1 a4, a2 a1, a3^2, a5^2).
```

This is the old census presentation `general_m4_00197`, used here only as
a hostile test of the new lemma.  The shared exact string certificate
recognizes a gentle string algebra with no band and exactly 20 strings up
to inverse.  Hence it is representation-finite; the certificate is
combinatorial and field-independent.  Independently, QPA reconstructs 20
indecomposables, and the complete projective/injective/translation/mesh
record is identical over `GF(2)` and `GF(3)`.

## The local AR certificate

Use QPA's one-based knitting indices.  Modules `1,2,3,4` are projective;
module `3` is not injective.  The relevant translation data are

```text
tau(9)=13,   tau(13)=16,   tau(16)=9,
```

so `(9,13,16)` is a periodic tau-cycle.  The almost-split sequence ending
at module `13` has middle term

```text
M9 direct-sum P3.
```

Equivalently, the AR quiver has arrows

```text
P3 -> M13,       M9=tau^{-1}(M13) -> M13.
```

Thus the strict projective `P3` feeds the descent-carrying position
`w=M13`, but

```text
tau^2(w)=tau(M16)=M9 != P3.
```

In the zero-based certificate the tuple

```text
(P,w,tau^{-1}w,tau^2w)=(2,12,8,8)
```

is the unique Q-side violation.  The reversed/S-side tuple in the same
mesh coordinates is `(5,12,15,15)`.  The length data expose the failed
proof step: `len(w)=3`, `len(tau w)=2`, `len(tau^{-1}w)=1`, and
`len(P)=4`, so mesh additivity is the valid equality

```text
len(tau w)+len(w)=2+3=1+4=len(tau^{-1}w)+len(P).
```

There is no wall-to-wall monotonicity contradiction because the descent
spiral is periodic.  The proof sketch for X''' silently treated every
descent spiral as having projective and injective ends; this example has a
periodic three-cycle with an external strict-wall feeder.

## `B4` and OP survive aggregate-wise

Direct four-subset ladder enumeration and direct double-hook counting give

```text
                 Q side     S side
raw events          3          3
descent events      1          1
ptau events         0          0
B4=raw-desc-ptau    2          2
direct B4           2          2
rooted four-sets   68         68
killed K4          23         23
covered             45         45
```

The full independently recomputed profile is

```text
[1,4,11,25,48,80,119,160,195,218,224,212,185,149,110,74,45,24,11,4,1]
```

for `R_Q(A)`, `R_S(A)`, and `R_Q(A^op)`.  Therefore the witness refutes
only X''' and the proposed local classification of descent corrections.
It does not refute `B4` balance, corank four, or OP.

## Correct pivot

The descent sector must be split at least into:

1. wall-to-wall tau-chain spirals, where a top-skip argument may still
   apply; and
2. periodic tau-orbit spirals with external strict projective/injective
   feeders.

The second class cannot be excluded by length defects.  In this example
its Q and S feeder incidences balance as a packet.  A repaired `B4` proof
therefore needs an aggregate periodic-orbit feeder identity, or must couple
these incidences to the cyclic hook/packet corrections; it cannot use
`desc = # long wall-to-wall spirals`.

## Reproducibility

Run from repository root:

```text
bash tools/uv-run python experiments/op-invariance/x3_spiral_feeder_counterexample.py
```

Artifacts:

- verifier: `experiments/op-invariance/x3_spiral_feeder_counterexample.py`;
- complete certificate: `data/op-invariance/x3_spiral_feeder_counterexample.json`;
- readable summary: `results/op-invariance/x3_spiral_feeder_counterexample.md`.

The JSON includes the entire AR arrow set, projective/injective flags,
translation, every almost-split middle term, projective radicals, module
lengths, both X''' tuples, both direct `B4/K4` calculations, and the OP
profiles.

## Proposed ledger changes

Do not promote the corank-four assembly.  If the owner records this
progress, mark Lemma X''' and the asserted formula
`desc = # {long descent spirals}` as `refuted`, cite this note plus the
paired certificate/verifier, and keep `B4` balance and corank four open:
they survive this witness but need a different proof, including the
periodic feeder sector above.
