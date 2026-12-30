Date: 2026-07-13 00:55 JST
Agent: codex
Type: proof

# Signed forest mesh switching: the exact local cancellation, the D4 shared-middle packet, and the folded-lollipop collision

## 0. Outcome

The signed-Eulerian forest route has a genuine local cancellation rule.
Write

```text
Phi=I-B=I-Theta^+ + Tau^+.
```

For a simply-laced mesh

```text
a=tau(x) -> y -> x,
```

the matrix `B` gives weight `-1` to the tau shortcut `a->x` and weight
`+1` to both arrows in the mesh backtrack `a->y->x`.  In the adjugate
path-cycle expansion of a signed all-minors forest numerator, inserting or
deleting the unused middle vertex `y` is therefore an exact
weight-reversing local bijection.

This switch explains all three mandatory controls.

1. In hereditary A3 it cancels the two one-mesh surplus pairs; the remaining
   top-wall/bottom-wall pair is the isolated packet `abc <-> xyt`.
2. In the hereditary D4 transversal packet, all three arm switches use the
   same central middle.  Their overlap is exactly the nonlinear `2^3`
   packet, and the all-middle terminal state has no opposite-wall anchor,
   forcing the simultaneous jump to the all-bottom state.
3. In the folded lollipop, the negative two-cycle `(1,5)` and its expanded
   positive three-cycle `(1,3,5)` cancel in the unmarked determinant.  When
   the marked root path already occupies vertex `3`, the expansion collides
   with that path and the positive two-cycle state survives.  This gives an
   exact forest-level explanation of the lollipop crossing between distinct
   decorated components.

The local switch is proved below, but it does **not** give a global OP proof.
Two obstructions are now precise rather than heuristic:

- simultaneous switches can share an occupied middle, so a naive product of
  local forest involutions is not confluent (D4);
- after cancellation, the surviving signed path multiplicities are not one
  per accepted support (lollipop).  OP counts the Boolean condition that all
  harmonic coordinates are positive, not their magnitudes.

Thus the next object, if this route is continued, must be a decorated
path-cycle/mesh complex with collision cells and a separate Booleanization
mechanism.  Merely canceling all available negative tau shortcuts is
insufficient and is not claimed to be progress equivalent to OP.

Throughout this note the three controls are split, simply-laced, and have no
tau-fixed diagonal term.  The local lemma extends after choosing decorated
dual arrows in a valued mesh, but basis-independence and multiple-arrow
packets are not proved here.

## 1. From the all-minors forest sum to path-cycle states

Use the signed Eulerian augmentation from
`2026-07-12-2357-codex-signed-eulerian-activity-geometry.md`.  If
`H=diag(h)` is the positive module-length vector, then the grounded block on
`D` is

```text
L_D=H_D Phi_D H_D.
```

The directed all-minors matrix-tree theorem gives

```text
det L_D=(product_(i in D) h_i^2) det Phi_D.                    (1.1)
```

Every ordinary irreducible arrow has positive forest weight and every
off-diagonal tau shortcut has negative weight.  Cramer's numerator for the
root harmonic measure at `s` is the signed weight sum of forests in which
`s` flows to the root.

For local cancellation it is cleaner to expand the same numerator by the
adjugate.  Put `Phi_D=I-B_D`.  For `s,t in D`, the standard self-avoiding
path expansion is

```text
(Phi_D^(-1))_(s,t)
 = 1/det(Phi_D)
   sum_(P:s->t simple) b(P) det Phi[D minus V(P)],              (1.2)
```

where `b(P)` is the product of the signed `B`-edge weights.  Expanding the
remaining determinant gives

```text
det(I-B_R)
 = sum_(C collection of vertex-disjoint directed cycles in R)
       (-1)^|C| product_(C in C) b(C).                         (1.3)
```

Vertices not lying on the marked path or a displayed cycle use their
diagonal `1`.  Thus an adjugate state consists of

```text
(a simple marked path to the appropriate old wall,
 a vertex-disjoint collection of directed cycles,
 all other vertices unused/fixed).                             (1.4)
```

On the S side the paths go from `s` to an old injective.  On the Q side one
uses the transposed network, so the paths go from `s` to an old projective.
Equations (1.2)--(1.3) are exactly another organization of the marked
all-minors forest sum, not a new closure criterion.

There is also a direct forest-cylinder reading in an acyclic induced
network.  Normalize each outgoing edge at `i` by `h_i^2`.  The mesh and wall
length equations make the signed outgoing weights sum to one.  Once the
root path is fixed, all off-path outgoing choices therefore sum to one, and
the forest numerator reduces to the signed path sum (1.2).  In a cyclic
network the forbidden functional cycles create the determinant factors
(1.3); this is precisely where the lollipop collision occurs.

## 2. The local mesh-switch lemma

Assume the mesh contains one decorated pair of arrows

```text
a=tau(x) --rho--> y --lambda--> x.                             (2.1)
```

In the split simply-laced controls,

```text
B_(a,x)=-1,       B_(a,y)=B_(y,x)=+1.                          (2.2)
```

Fix `D`, a marked start and wall endpoint, and all other path-cycle data.
Consider the following two families of adjugate states:

```text
T: the marked path or one displayed cycle uses a->x,
   and y is unused;

M: the same component instead uses a->y->x.                    (2.3)
```

> **Local mesh-switch lemma.**  Insertion/deletion of `y` is a
> weight-reversing bijection `T <-> M`.  It preserves `D`, the marked start,
> the wall endpoint, and every other path/cycle component.

Proof.  If the shortcut lies on the marked path, its contribution changes
from `-1` to `(+1)(+1)`, so the state weight changes sign.  If it lies on a
cycle, the cycle contributes `-b(C)` in (1.3); replacing the negative
shortcut by the two positive arrows again changes `b(C)` by `-1` and hence
changes the state weight by `-1`.  Since `y` is unused, insertion preserves
vertex-disjointness.  Deletion is visibly inverse.  QED.

This lemma is deliberately local.  If several middle vertices are
available, or several shortcuts want to use the same middle, the domains of
the local switches overlap.  Choosing a first switch without a confluence
proof does not define a global involution.  If the middle vertex already
lies on the marked path or another cycle, insertion is illegal; that is an
**occupied-middle collision state**.

For a mesh with multiplicities, expand the matrix entries into decorated
arrows and choose a dual arrow pair in (2.1).  The displayed cancellation
still holds for that pair.  Different choices and the surplus cross-pairs
form a larger packet; no canonical or basis-independent matching is asserted
here.

## 3. Exact A3 cancellation and support packet

Use the hereditary A3 fork labels

```text
(a,b,c,x,y,t)=(0,1,2,3,4,5),
```

with `a,b,c` projective and `x,y,t` injective.  Direct evaluation of the
ambient Euler matrix gives

```text
Q-only rank-three supports:  abc, aby, bcy,
S-only rank-three supports:  ayt, cxy, xyt.                    (3.1)
```

All other accepted supports are common to Q and S; the full table is also
recorded in
`2026-07-13-0044-codex-complementary-basis-balls-and-packet-obstruction.md`.

The local switch sees the four one-mesh states exactly.

- On `D=aby`, the S path sum at `b` contains

  ```text
  b->y       with sign -1,
  b->a->y    with sign +1,
  ```

  and the two cancel.  The transpose cancellation occurs on the paired
  S-only support `ayt`.
- On `D=bcy`, the same calculation uses the other middle of the mesh and is
  paired with `cxy`.
- `abc` contains no old injective, while `xyt` contains no old projective.
  These are the uncanceled wall states.

Consequently identity on the common accepted supports, together with

```text
abc <-> xyt,        aby <-> ayt,        bcy <-> cxy,            (3.2)
```

is an exact grade-preserving A3 support packet.  The first pair is the
multi-pivot wall packet; it cannot arise from one local principal pivot.
This is a complete construction for A3, not a proposed general theorem.

## 4. D4: three switches sharing one middle

Use the alternating-star labels

```text
c_0=0, c_1=8, c_2=4,
(a_(1,0),a_(1,1),a_(1,2))=(1,9,5),
(a_(2,0),a_(2,1),a_(2,2))=(2,10,6),
(a_(3,0),a_(3,1),a_(3,2))=(3,11,7).                            (4.1)
```

The already-proved transversal packet is

```text
D_Q(S)={c_0}
       union {a_(j,1):j in S}
       union {a_(j,0):j notin S},

D_S(S)={c_1}
       union {a_(j,1):j in S}
       union {a_(j,2):j notin S},       S proper subset {1,2,3},

D_S({1,2,3})={c_2,a_(1,2),a_(2,2),a_(3,2)}.                    (4.2)
```

See `2026-07-12-2333-codex-coxeter-star-slice-packet.md` for the
classification proof.  The forest switch explains its nonlinear feature.

In the reversed Q network, selecting the middle arm `a_(j,1)` exposes the
negative boundary shortcut

```text
a_(j,1) -> a_(j,0),
```

whose mesh expansion is

```text
a_(j,1) -> c_0 -> a_(j,0).                                    (4.3)
```

Every selected middle arm uses the **same** central vertex `c_0`.  Dually,
on the S side the shortcut

```text
a_(j,1) -> a_(j,2)
```

expands through the common center `c_1`.  Thus the three apparent armwise
involutions overlap at one outgoing central forest choice.  This is not a
product of three independent two-state switches; its support states form the
whole `2^3` packet.

This boundary cancellation is exact in the all-minors forest normalization,
even though the boundary vertex itself is absent from `Phi_D`.  On Q, the
relevant lengths are

```text
h_(a_(j,1))=3,       h_(a_(j,0))=1,       h_(c_0)=4.
```

Hence the normalized shortcut has weight `-1/3`, while the two backtrack
steps have weights `4/3` and `1/4`, whose product is `+1/3`.  Equivalently,
the whole shortcut cylinder, with the outgoing choice at `c_0` summed out,
has weight `(-1/3)*1`, and it cancels the cylinder in which
`a_(j,1)->c_0->a_(j,0)` is fixed.  The D4 signed network is acyclic, so no
cycle exclusion changes this calculation.

On S the corresponding lengths are `3,2,5`; the normalized weights are

```text
-2/3                  for a_(j,1)->a_(j,2),
(5/3)(2/5)=+2/3       for a_(j,1)->c_1->a_(j,2).       (4.4)
```

Thus each arm cancellation is individually exact.  The obstruction is not
weight mismatch: it is that two arm cylinders both sum over, and then try to
fix, the one outgoing choice at the common center.  Their domains intersect,
so performing one changes the packet available to the next.

For proper `S`, at least one bottom arm `a_(j,2)` is selected.  It anchors
`c_1`, and hence every selected middle arm, to the injective wall.  For
`S={1,2,3}`, the tempting state

```text
{c_1,a_(1,1),a_(2,1),a_(3,1)}
```

has no old injective at all.  It is S-rejected, and the packet terminates at
the simultaneous all-bottom state in (4.2).  This recovers exactly the
exceptional terminal cascade from the forest viewpoint.

The shared central middle is the first confluence obstruction to a naive
global sign-reversing forest involution.  Resolving it requires a higher
packet cell, not an ordering of three independent cancellations.

## 5. Folded lollipop: an occupied-middle cycle collision

The unique corank-four lollipop surplus pair uses the deleted supports

```text
D_Q=(0,1,3,6),             D_S=(1,2,3,5).                       (5.1)
```

The ambient principal blocks, in the displayed orders, are

```text
Phi_(D_Q) = [1 -1  1  0]       alpha_(D_Q)=(1,1,0,0),
            [0  1 -1 -1]
            [0  0  1  0]
            [0  0  0  1]

Phi_(D_S) = [ 1 0 -1  1]       beta_(D_S)=(0,1,1,0)^T.
            [ 0 1  0  0]
            [ 0 0  1 -1]
            [-1 0  0  1]                                      (5.2)
```

Both determinants are one, and direct triangular/Cramer calculation gives

```text
Phi_(D_Q)^(-T) alpha_(D_Q) = (1,2,1,2)^T,
Phi_(D_S)^(-1) beta_(D_S)  = (1,1,2,1)^T.                      (5.3)
```

The Q block is acyclic.  In the reversed network its paths are

```text
start 0:  (0),
start 1:  (1), (1,0),
start 3:  -(3,0) +(3,1,0) +(3,1),
start 6:  (6,1), (6,1,0).                                    (5.4)
```

The first two paths at start `3` are the shortcut/backtrack pair and cancel,
leaving (5.3).

The S block has signed `B=I-Phi` edges

```text
1->3  (+),       1->5  (- tau),
3->5  (+),       5->1  (+).                                  (5.5)
```

Therefore its only nontrivial determinant cycles are

```text
C_2=(1,5),          cycle weight -b(C_2)=+1,
C_3=(1,3,5),        cycle weight -b(C_3)=-1.                  (5.6)
```

The local mesh switch inserts/deletes the middle `3`; hence `C_2` and
`C_3` cancel and `det Phi_(D_S)=1`.

Now mark start `2`.  Its trivial path ends at the injective wall and leaves
vertices `1,3,5` unused, so both cycles in (5.6) remain available and still
cancel.  The coordinate is one.

Mark start `3` instead.  The trivial wall path `(3)` already occupies the
mesh middle.  The state

```text
(marked path (3), cycle (1,5))                                (5.7)
```

has weight `+1`, but its switch partner would be the cycle `(1,3,5)`, which
is illegal because it collides with the marked path at `3`.  Thus (5.7)
survives in addition to the trivial state and gives the exceptional value
`2` in (5.3).

This is the smallest exact **occupied-middle collision**.  It also explains
why the folded lollipop's Q and reversed-S marked contributions live in
distinct decorated components: the S representative carries an off-path
cycle using a repeated mesh occurrence, while the Q representative is a
staggered acyclic path packet.  A bare-vertex reflection cannot identify
them.

## 6. What has and has not been achieved

The local mesh-switch lemma is an actual sign-reversing cancellation derived
from the signed all-minors formulation.  It is not merely a restatement of
OP.  The three controls isolate the complete obstruction list visible at
first contact:

```text
boundary:     no usable middle or no opposite-wall anchor          (A3),
branching:    several switches share one middle                    (D4),
collision:    the middle is occupied by the marked path/cycle      (lollipop).
```

However the surviving adjugate weights are not support masses.  In the
lollipop pair, the positive coordinate vectors are `(1,2,1,2)` and
`(1,1,2,1)`; their entry sums and multiplicity patterns already differ.
The principal-cone predicate remembers only that every entry is positive.
Thus even a complete cancellation of all switchable tau states would still
need a new, nonlinear step turning each positive vector into one accepted
support.

A plausible successor is a decorated Morse/packet complex whose cells are

```text
(support D, marked wall path, disjoint cycles,
 chosen mesh occurrences, occupied-middle collision flags),              (6.1)
```

with the local switch as its first differential and higher cells resolving
shared-middle overlaps.  To prove OP it would additionally need a
forward/reverse theorem after Booleanization by entrywise positivity.  No
such global complex, confluence theorem, or Booleanization theorem is proved
here; that package remains OP-strength.

## Proposed ledger changes

None without owner instruction.  If later recorded, the local mesh-switch
lemma and the explicit lollipop occupied-middle calculation are
`proved/agent`; the A3 and D4 constructions are scoped packet controls.  Keep
the global decorated forest/activity theorem and general OP open.
