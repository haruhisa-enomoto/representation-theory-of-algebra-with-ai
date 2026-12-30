# Dimension-sixteen `(3,3)` quartic-overlap bound

Date: 2026-07-23T16:13:20+09:00
Agent: codex
Status: proved/agent
Independent derivations: `g43a42_classifier`,
`dim16_22_quadratic_classifier`, and `dim16_22_seed_deformations`

## Outcome

In the dimension-sixteen `(3,3)` arrow-pair frontier, both cubic Peirce
layers are one-dimensional. A general tensor-overlap lemma then makes each
generated quartic Peirce layer at most one-dimensional. Consequently the
two profiles having a two-dimensional quartic corner,

```text
G=(8,7): (1,2 | 1,1 | 1,2),
G=(7,7): (2,2 | 1,1 | 0,2),
```

are impossible over every field. This removes nine of the seventeen cells,
including seven of the twelve cells that remained after the zero-tail
grading exclusion. The live `(3,3)` frontier is exactly five numerical
cells in the three profiles

```text
G=(8,6): Aker=(7,5),(7,6),(8,5),
G=(8,5): Aker=(7,5),
G=(7,6): Aker=(7,5).
```

## Tensor-overlap lemma

Let `U,V` be finite-dimensional vector spaces and take nonzero tensors

```text
h in U tensor V tensor U,
f in V tensor U tensor V.
```

Then

```text
dim ((k h tensor V) intersect (U tensor k f)) <= 1,       (1)
dim ((k f tensor U) intersect (V tensor k h)) <= 1.       (2)
```

It is enough to prove (1). If the intersection contains a nonzero tensor,
write it as

```text
h tensor eta = xi tensor f.                               (3)
```

Projection of (3) along the first tensor factor shows that
`h=xi tensor B` for some `B in V tensor U`; projection along the last
factor then gives `f=B tensor eta`, after absorbing a nonzero scalar. Thus
the common tensor is

```text
xi tensor B tensor eta.
```

Any second nonzero common tensor gives another decomposition of the fixed
nonzero `h` with a pure first factor and of the fixed nonzero `f` with a
pure last factor. The two pure-factor lines are unique, so the second tensor
is proportional to the first. This proves (1), and (2) is the same argument
with `U,V` interchanged.

## Application to the radical-graded algebra

Use the notation of claim 49, with arrow spaces `X,Y`. Let the duals of the
two degree-three Peirce layers be the lines

```text
C0*=k h <= X* tensor Y* tensor X*,
C1*=k f <= Y* tensor X* tensor Y*.
```

Multiplication from either adjacent cubic layer onto a degree-four layer is
surjective. Dualizing the two multiplication maps embeds the degree-four
duals into

```text
D0* <= (C0* tensor Y*) intersect (X* tensor C1*),
D1* <= (C1* tensor X*) intersect (Y* tensor C0*).          (4)
```

Equality need not hold: a new homogeneous quartic relation can kill a class
in the universal overlap. Only the inclusions in (4) are used here.

The lemma applied to (4) gives

```text
g4^0<=1,       g4^1<=1.                                  (5)
```

The profiles `G=(8,7)` and `G=(7,7)` both have `g4^1=2`, contradicting
(5). No choice of actual quadratic kernel or quadratic-to-quartic tail can
alter this radical-graded overlap dimension, so every cell in those two
profiles is excluded.

## Canonical implications

- Remove the complete `G=(8,7)` and `G=(7,7)` profiles from the
  dimension-sixteen `(3,3)` frontier.
- Replace the twelve-cell nonzero-tail frontier by the five cells displayed
  above.
- Retain the three remaining profiles; the overlap bound is sharp at their
  numerical quartic dimensions.
