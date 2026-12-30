Date: 2026-07-13 02:34 JST
Agent: codex
Type: counterexample

# The parity-rail q5 formula is false for finite translation quivers

## Verdict

The proposed pure translation-quiver theorem

```text
M5_Q(O,O)=M5_S(O,O),
```

with the common value determined only by the two parity rails of a chain
`sigma`-orbit, is false.  There is a six-vertex unvalued finite translation
quiver with a length-five chain whose rails are disjoint, so the proposed
value is one, but

```text
M5_Q(O,O)=0,                 M5_S(O,O)=1.                 (0.1)
```

The obstruction is exactly one of the fed-set exclusions in
`lib/python/subcat/op_packet.py`: a foreign arrow enters the Q-wall middle
from the natural self satellite.  Parity rails classify the raw same-orbit
arrows, but do not determine incidences contributed by other arrow orbits.

This refutes only the stated finite-translation-quiver scope.  A three-row
mesh identity forces one vertex length to be zero, so the witness is not the
AR quiver of a representation-finite algebra.  The AR-scope self-exit
identity is not refuted here.

Permanent artifacts are:

```text
experiments/op-invariance/q5_self_exit_tq_counterexample.py
data/op-invariance/q5_self_exit_tq_counterexample.json
results/op-invariance/q5_self_exit_tq_counterexample.md
```

Reverification command:

```bash
bash tools/uv-run python \
  experiments/op-invariance/q5_self_exit_tq_counterexample.py
```

## 1. The translation quiver

Take vertices `y0,...,y5` and partial translation

```text
tau(y0)=y2,       tau(y1)=y3,
tau(y2)=y4,       tau(y3)=y5.                            (1.1)
```

Thus the projectives are `y4,y5` and the injectives are `y0,y1`.  The first
arrow orbit is

```text
O:
y1->y0, y2->y1, y3->y2, y4->y3, y5->y4,                (1.2)
```

with occurrence word `[y0,y1,y2,y3,y4,y5]`.  Add the foreign orbit

```text
C:
y1->y3, y5->y1, y3->y5.                                (1.3)
```

There are no loops or multiple arrows.  The predecessor/successor meshes are

```text
N^-(y0)={y1}=N^+(y2),
N^-(y1)={y2,y5}=N^+(y3),
N^-(y2)={y3}=N^+(y4),
N^-(y3)={y1,y4}=N^+(y5).                               (1.4)
```

Hence `N^-(x)=N^+(tau x)` for every nonprojective `x`: this is a genuine
unvalued finite translation quiver in the exact defining sense.  Notice
that (1.3) is a chain `sigma`-orbit with repeated endpoint word
`[y3,y1,y5,y3]`; its arrows form the oriented triangle

```text
y3 -> y5 -> y1 -> y3.                                  (1.5)
```

It is not a cyclic `sigma`-orbit.

## 2. Exact q5 calculation

The word (1.2) has `L=5`.  Its parity rails are

```text
E=(y0,y2,y4),             O=(y1,y3,y5),                (2.1)
```

which are disjoint.  The proposed rail classification therefore predicts
one diagonal self exit on each side.

At the Q wall the mesh triple is

```text
(P,u,b)=(y4,y3,y2),        P->u->b.                    (2.2)
```

The natural same-orbit satellite arrow is `b->y1`, namely `y2->y1`.
However the q5 fed set is

```text
(N^+(u) union N^+(b))
  minus (P union N^-(u) union N^-(b) union {b}).        (2.3)
```

The foreign arrow `y1->y3=u` puts `y1` in `N^-(u)`, so (2.3) removes the
natural satellite.  The adjacent same-orbit arrow `u->b` is separately
removed by `{b}`.  Thus `M5_Q(O,O)=0`.

In the reversed quiver the wall is `(y1,y2,y3)`.  Its natural diagonal
satellite is the reversed arrow `y3->y4`, corresponding to the original
arrow `y4->y3`; none of the fed exclusions applies.  Therefore
`M5_S(O,O)=1`, proving (0.1).  The verifier reconstructs both candidate
lists directly from `op_packet.py` rather than hard-coding these counts.

## 3. Why this is not an AR counterexample

Order the four mesh equations by targets `y0,y1,y2,y3`, and put every
predecessor term on the left.  Their coefficient matrix in vertex order
`(y0,...,y5)` is

```text
[ 1 -1  1  0  0  0 ]
[ 0  1 -1  1  0 -1 ]
[ 0  0  1 -1  1  0 ]
[ 0 -1  0  1 -1  1 ].                                  (3.1)
```

The sum of the last three rows is

```text
(0,0,0,1,0,0).                                         (3.2)
```

Consequently every mesh-additive function satisfies `ell(y3)=0`.  In
particular there is no strictly positive composition-length function, so
this translation quiver cannot be an AR quiver in the campaign scope.

This also pinpoints why the proposed rail argument failed: the foreign
incidence that removes the Q base completes the oriented triangle

```text
y3 -> y2 -> y1 -> y3,                                  (3.3)
```

and the same three local mesh rows already annihilate positivity.

## 4. Controls and search boundary

The permanent verifier also evaluates every eligible chain orbit in the 16
fixed genuine AR meshes of
`data/op-invariance/ladder_law_full_verification_v1.json`, plus both eligible
orbits in the genuine packet counterexample mesh
`data/op-invariance/corank4_packet_parity_counterexample.json`.  All 25
controls satisfy the proposed numerical rail formula and Q/S equality.  In
particular it includes:

- the three `L=5` D4 chains;
- the merged `L=7,c=1` lollipop chain;
- the period-three even rail in the `L=10` packet counterexample, where both
  counts are `1+floor((5-2)/3)=2`.

This is a finite control, not an AR proof.

The corrected equality-orbit search in
`genuine_tq_orbit_class_hunt.py` enumerates acyclic topological
presentations.  Its aggregate certificate therefore cannot contain (1.5),
and it does not test the new obstruction.  No claim made in that corrected
search is contradicted.

## 5. Correct boundary for the next proof

The rail calculation does determine a common number of **raw** diagonal
candidate arrows.  What is missing is control of the fed-set subtractions.
For an AR quiver, CBHR excludes transitive-triangle subtractions and the
proved 2-cycle lemmas exclude the relevant backarrows.  The only apparent
remaining subtraction is the base ascent

```text
y_(L-4) -> y_(L-2)       on Q,
y_2     -> y_4           on S.                           (5.1)
```

Balancing the two indicators in (5.1), with every fold and endpoint checked,
is the precise AR repair to audit.  This note does not claim that repair.

## Proposed ledger changes

None without owner instruction.  If this correction is recorded, mark the
parity-rail numerical theorem `refuted` in general finite translation-quiver
scope, cite the artifact triplet, and leave AR-scope q5 self-exit balance
open pending a complete audit of (5.1).
