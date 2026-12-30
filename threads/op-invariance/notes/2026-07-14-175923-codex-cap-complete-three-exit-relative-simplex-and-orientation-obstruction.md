Date: 2026-07-14T17:59:23+09:00
Agent: codex
Type: theory
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: exterior projective wall; endpoint reduced-basis transgression; degree-two occurrence cube

# The cap-complete three-exit relative simplex returns the same pair seat and has no local unordered orientation

## 1. Outcome

The synchronized exterior endpoint has a finite cap-complete enlargement when
the own rail also has a distinct injective depth-two exit.  Put

```text
x=c_P,       y=c_R,       z=c_t=tau^(-2)(t),
U={x,y,z,d,q,t}.                                      (1.1)
```

Under the exact opposite-side predecessor criterion in Section 2, all six
five-faces of `U` have a universal literal good-family table.  Hereditary
`D4`, where the three rails have one further common terminal contact, and
`loop_two_exits`, where the selected exits cap internally into `t`, have
the same table cell by cell.  Thus the cap collision is not a defect of the
six-role face arithmetic.

Orient `U` by the displayed order `(x,y,z,d,q,t)`.  If `B_U` denotes the
alternating sum of the intrinsic S-side localized currents on its six
five-faces, then

```text
B_U=Pi_yz-Pi_xz+Pi_xy-N_xyz+C-C
   =partial H_U +(1/6)[xy].                           (1.2)
```

Every edge in `H_U` is an actual good-base Hasse cover.  In particular the
desired endpoint pair `xy=c_Pc_R` occurs with the correct intrinsic plus
sign in this orientation, and all cap side faces have been included with
`partial^2=0` at the support-simplex level.

This does **not** construct the missing occurrence generator `W`.  Equation
(1.2) transgresses the cap-complete face table back to exactly the same
residual pair seat `[c_Pc_R]/6`; it supplies no edge from `qa`.  Moreover the
top orientation line changes sign under `x<->y`, while the selected root pair
and the coefficient cell `[xy]` are unordered.  Hence no nonzero
root-swap-equivariant local orientation descends from this six-role data.
Ordered rail labels can choose a sign only after adding a global coherent
orientation and ownership rule.  Such a rule is not supplied locally and is
especially necessary when several wall claims map to one unlabelled support.

Thus the finite cap completion is classified, but it is a **conditional
relative simplex**, not an actual signed claimant differential.  The
remaining obstruction is nonlocal sign/ownership together with the original
`qa<->c_Pc_R` bridge.

## 2. Exact three-exit criterion and good family

Start from the exterior wall and the two selected rails

```text
P,R,t -> q -> a -> d,
P -> q -> u_P -> d -> x,
R -> q -> u_R -> d -> y,
t -> q -> a   -> d -> z,                             (2.1)
```

where `x,y,z` are distinct Q-injectives.  On the opposite factor side they
are projective roots.  The sufficient cap-complete predecessor criterion on
`U` is

```text
projective markers: x,y,z;
theta_U(d)=x+y+z;
theta_U(q)=0;
theta_U(t)=q.                                        (2.2)
```

Internal translates are allowed only with the standard factor convention:
`tau_U(v)` is ignored when `theta_U(v)=0`.  Criterion (2.2) also excludes an
extra predecessor/contact changing the three displayed words.

The factor-ladder audit is immediate.

- A set containing `q` is bad because the `q` word is `q,0`.
- A set containing `t` but not `q` has no predecessor; with `q` its word is
  `t,q,0`.  Hence no good set contains `q` or `t`.
- On `{x,y,z,d}`, the three roots are independent, and `d` is good exactly
  after at least one root is present.

Therefore the full good family in `U` is

```text
all subsets of {x,y,z};
B+d for every nonempty B subset {x,y,z}.             (2.3)
```

The roles `q,t` are literal spectators, not deleted from the support.

## 3. Complete five-face table

For two roots `r,s`, write

```text
Pi_rs=
 -1/6[r]-1/6[s]+1/6[rs]
 +1/6[rd]+1/6[sd].                                   (3.1)
```

This is the already audited two-exit packet.  Put

```text
N_xyz=
 -1/6[x]-1/6[y]-1/6[z]
 +1/6[xy]+1/6[xz]+1/6[yz].                          (3.2)
```

Finally let `C` be the current on the four active roles `{x,y,z,d}` in
(2.3).  The six faces, with the signs induced by the order in (1.1), are:

| omitted role | induced good family | current | sign |
|---|---|---:|---:|
| `x` | two roots `y,z`, with `d` after either | `Pi_yz` | `+` |
| `y` | two roots `x,z`, with `d` after either | `Pi_xz` | `-` |
| `z` | two roots `x,y`, with `d` after either | `Pi_xy` | `+` |
| `d` | Boolean family on `x,y,z` | `N_xyz` | `-` |
| `q` | the full family (2.3), with `t` spectator | `C` | `+` |
| `t` | the full family (2.3), with `q` spectator | `C` | `-` |

Thus the two unit-curvature cap faces cancel as **identical decorated
currents**, not merely as equal scalars.  The three two-root faces each have
augmentation `1/6`, the root-only face has augmentation zero, and the whole
alternating face current has augmentation `1/6`.

## 4. Actual-Hasse transgression

For distinct roots `r,s` define

```text
J_rs=(1/6)([r->rd]+[s->sd]),
partial J_rs=Pi_rs-(1/6)[rs].                        (4.1)
```

In the Boolean root face put

```text
J_N=(1/6)([x->xy]+[y->yz]+[z->xz]),
partial J_N=N_xyz.                                   (4.2)
```

The remaining pair difference is also an actual Boolean-Hasse boundary:

```text
K=(1/6)([xz->xyz]-[yz->xyz]),
partial K=(1/6)([yz]-[xz]).                          (4.3)
```

All covers in (4.1)--(4.3) occur in the literal families of Section 3.
Consequently, with

```text
H_U=J_yz-J_xz+J_xy-J_N+K,                            (4.4)
```

one obtains the absolute degree-zero identity

```text
Pi_yz-Pi_xz+Pi_xy-N_xyz
 =partial H_U+(1/6)[xy],                             (4.5)
```

which proves (1.2).  No zero-weight maximal base has been erased.

Equation (4.5) is also the sharp limitation: cap completion has not killed
the endpoint charge.  It has selected the same pair charge already isolated
by

```text
Xi_ext+Pi_xy
 =partial J_exit+(1/6)([xy]-[qa]).                   (4.6)
```

Nothing in (4.1)--(4.5) supplies the second endpoint `[qa]` or a
cross-support edge joining it to `[xy]`.

## 5. `partial^2=0` and the unordered-orientation obstruction

On exactly the six five-faces of a six-element set, a cap-complete top face
chain with zero codimension-two boundary is unique up to a scalar: its
coefficients are the alternating simplex-boundary coefficients.  Indeed,
each codimension-two face lies in exactly two five-faces, and its zero
coefficient forces their signs successively.  Thus Section 3 is not one
arbitrary choice among several local `partial^2=0` completions.

The transposition `x<->y` reverses this one-dimensional orientation line.
It fixes the unlabelled selected pair `{x,y}`, the actual coefficient vertex
`[xy]`, and all other semantic roles.  Therefore a local construction which
is equivariant under swapping the two selected satellite rails sends the
cap cycle to its negative but must fix its proposed output.  Over the
rational coefficient ring, the only such local map is zero.

This is a naturality obstruction, not a proof that no globally oriented
complex can exist.  One may orient each **ordered** rail claim, but the
corank-five occurrence count uses an unordered selected pair.  The two
orderings then carry opposite cap orientations.  Choosing one ordering
requires a globally coherent orientation local system, and forgetting rail
labels additionally requires a Cech/ownership theorem when several claims
land on one support.  Neither follows from the synchronized-exit hypotheses.

In particular, freely declaring the oriented simplex to be `W` would repeat
the destroyed-face-simplex error: its faces and Hasse covers are actual, but
its status as a sigma/claimant generator and its unlabelled owner are not.

## 6. D4 extra contact versus the loop internal cap

The two mandatory controls realize (2.2) with

```text
D4_star:
  (x,y,z,d,q,t)=(5,6,7,8,0,3);
  the three rails continue to the further common injective contact 4.

loop_two_exits:
  (x,y,z,d,q,t)=(4,5,3,7,0,6);
  x,y cap internally into t, while z is the own injective exit.           (6.1)
```

The extra D4 contact `4` lies outside `U`; the loop cap arrows do not change
the predecessor words (2.2).  Hence every S-side family and every current in
Section 3 is identical in the two controls.

The distinction reappears on the source side.  In the three-coordinate
support table obtained by replacing

```text
(P,R,a) -> (x,y,t),       q,d fixed,                 (6.2)
```

the alternating Q-minus-S scalar is

```text
D4_star:          5/6 - 1 - 1 + 1/6 = -1;
loop_two_exits:   5/6     - 1 + 1/6 =  0.           (6.3)
```

The extra D4 term is the Q-side unit current on `{P,R,t,q,d}` because `t`
is projective.  The analogous loop support has curvature zero because `t`
is nonprojective and belongs to the internal cap.  Both controls nevertheless
have the same S-side unit current on the three-exit face
`{x,y,z,d,q}=U-{t}`.

Thus pairing the D4 source unit directly to the three-exit unit is not a
universal cap law: in the loop there is no source unit to pair, and the two
unit faces `U-{q}` and `U-{t}` instead cancel inside the relative simplex.
Conversely, using only that internal cancellation misses the extra D4 source
term.  The terminal contact/cap phase is genuinely part of the global glue,
even though the local six-role face table is uniform.

The mixed faces in (6.2) have equal scalar Q/S values but different actual
currents, exactly as recorded in the 17:35 obstruction note.  Therefore
(6.3) is not itself a decorated cube cancellation.

## 7. Exact closed/open boundary

```text
CLOSED (conditional on (2.2)):
  the complete six-role S-side good family;
  all six five-face families, colors, weights, and signs;
  literal equality of the q-omitted and t-omitted unit currents;
  the cap-complete partial^2=0 support-face cycle;
  the actual-Hasse identity B_U=partial H_U+[c_Pc_R]/6;
  equality of this table across the D4 extra-contact and loop internal-cap
    controls;
  uniqueness of the local top face cycle and its root-swap orientation law.

NOT CLOSED:
  existence or injectivity/distinctness of the own exit c_t in every
    synchronized two-exit wall;
  promotion of the relative support simplex to an actual sigma/claimant cell;
  a root-swap-coherent global orientation and once-only support ownership;
  the cross-support qa<->c_Pc_R edge;
  the decorated mixed-face maps of the wall/exit cube;
  asynchronous, folded, collided, or valued exits;
  universal corank five.
```

## Proposed ledger changes

- Record the conditional three-exit cap-complete face theorem (2.2)--(3.2),
  realized identically in the D4 extra-contact and loop internal-cap controls.
- Record the actual-Hasse transgression (4.5): the complete six-face current
  reduces to the same `+[c_Pc_R]/6` seat, so it does not solve the reduced
  bridge.
- Add the local orientation no-go: the unique `partial^2=0` cap cycle is the
  simplex orientation line and is anti-invariant under swapping the unordered
  selected roots.  Any nonzero signed claimant therefore needs a global
  orientation/ownership law or additional asymmetric decoration.
- Keep the relative simplex explicitly distinct from an actual occurrence
  generator; do not promote its formal support boundary to `W`.
