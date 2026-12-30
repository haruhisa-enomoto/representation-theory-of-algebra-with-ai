Date: 2026-07-14T12:13:04+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: factor-tau ladder death geometry
Related strands: occurrence-current conservation; fixed-bounce current

# Corrected finite table for one hook destroyed by a fifth vertex

## 1. Outcome and correction boundary

This note classifies the factor ladder attached to one **decorated rooted
hook face** after its fifth vertex destroys the hook through the middle or
the endpoint.  The classification is finite at the level of the marked
occurrence `(face, hook, fifth vertex)`.

The proof does not use a nonsectional-bypass exclusion.  In particular, the
rows with residual `b` and `b+z` remain live.  This is the load-bearing
correction to the withdrawn exhaustion claim in
`2026-07-14-114619-codex-one-hook-two-arrow-residual-reduction.md` and its
corrections.

The strict table has two genuinely open nonfixed species:

```text
double-middle:       b,u,x,b+z,u,0;
endpoint return:     b,u+x,a,b,d,0.                    (1.1)
```

The first has no occurrence in the committed actual-AR control battery but
is not excluded by the presently valid AR constraints.  The second is the
one-arm truncation of the endpoint interlocked strip.  Consequently this
note proves a finite morphology theorem, not corank five or an `H_0`
exhaustion.

## 2. Setup and conventions

Let `D={a,u,b,x,z}` be rooted and suppose the rooted face

```text
F=D-{x}
```

contains the marked hook

```text
h=(a,u,b),
a->u->b,       tau b=a,
N_F^-(u)={a},  N_F^-(b)={u},  u notin P.              (2.1)
```

Assume that adjoining `x` destroys this hook and follow the distinguished
factor ladder starting at `b`.  The two contacts are

```text
(M) x->u,                 (E) x->b.                   (2.2)
```

They cannot coexist: the endpoint contact meshes to `a->x`, so simultaneous
`x->u` gives the transitive triangle `a->x->u` with chord `a->u`.

The **strict sector** below excludes an underlying-vertex collision and an
extra reverse edge which makes an AR 2-cycle.  Those occurrences are not
discarded; Section 7 records them as fixed/fold boundary rows.  All hooks and
arrows are occurrence-labelled.  Thus the table is unique for the decorated
triple `(F,h,x)`, although one five-set can carry several such markings.

We use only:

1. valuation-one mesh incidence and injectivity of `tau`;
2. the transitive-triangle prohibition and the fixed-member lemma for
   2-cycles;
3. the exact rooted extension dichotomy for a four-support hook;
4. the proved four-support hook/`T`/`F` theorem; and
5. termination of every positive factor ladder.

No synthetic marked quiver or computational census is a proof input.

## 3. Middle feeder: the exact residual bound

Assume `(M)`.  The first layers are

```text
L_0=b,
L_1=u,
L_2=x,
L_3=R=(theta_D x-tau_D u)_+.                         (3.1)
```

Put `y=tau u`.  The two predecessors `a,x` of `u` mesh to

```text
y->a,       y->x.                                     (3.2)
```

If `y` is in `D`, its occurrence in `theta_D x` is canceled in (3.1).
The arrow `a->x` is excluded by the transitive triangle
`a->x->u` with chord `a->u`.  The reverse arrow `u->x` is the fixed/fold
boundary.  Therefore, in the strict sector,

```text
R subset {b,z}.                                       (3.3)
```

This is the strongest bound supplied by the elementary AR constraints.  A
longer nonsectional path does not remove `b`.

## 4. Complete strict middle table

Put `r=tau x` when its translate is internal.  The four possible residuals
in (3.3) have the following exact dispositions.

### 4.1 `R=0`

Since `x` is nonprojective and rooted, its sole internal predecessor is the
canceled vertex `y`; necessarily

```text
y in {b,z},       N_D^-(x)={y},
word: b,u,x,0.                                          (4.1)
```

- `y=z` is the clean-diamond rail.  When `z` is the projective root and no
  inverse contact occurs, this is precisely the proved tau-corner diamond.
  Nonprojective `z`, a missing inverse translate, or an extra return is its
  already labelled wall/contact boundary.
- `y=b` is the four-support `T` rail: the arrows are

  ```text
  a->u->b->a,       b->x->u,
  tau b=a, tau u=b.                                   (4.2)
  ```

  When the four vertices are rooted and no replacement hook occurs, the
  four-support theorem identifies the packet as `T`.  With an extra root
  stem it is the inherited/root-suspended `T` boundary, not a primitive
  `T_sus` birth.

Thus residual zero contains both clean diamonds and lifted `T`; these must
not be identified.

### 4.2 `R=b`

Here

```text
L_4=(u-r)_+.
```

If `r!=u`, then the layers `b,u,x` repeat from `L_3`, contradicting ladder
termination.  Hence a dying occurrence has

```text
tau x=u,
word: b,u,x,b,0.                                      (4.3)
```

If `y` lies outside `D`, then `N_D^-(x)={b}` and the full support has the
replacement hook `(u,b,x)`.  If the full support is hookless, necessarily
`y=z`.  When `a` is nonprojective, rootedness forces `z` to be the projective
root; the face `D-a` is then a rooted hookless killed four-set and the
four-support theorem identifies it as `T`.  If `a` is projective instead,
deleting `z` exposes the replacement hook and the row is a two-face
hook/corridor collision.  Thus (4.3) supplies no new primitive endpoint,
but its multi-face allocation is not scalar.

### 4.3 `R=z`

If the ladder dies, then `a` is projective.  Otherwise the fourth vertex
`z` would be the projective root of the nonwall hook face and the layer
`L_3=z` would already hit the wall.

In the strict sector, rootedness and the transitive-triangle prohibition give

```text
N_D^-(z)={q},       q in {u,b}.                       (4.4)
```

Indeed, `a->z` would place the projective in the next layer, `x->z` is the
fixed reverse edge, and `u->z,b->z` cannot coexist because of the triangle
`u->b->z` with chord `u->z`.

The dying alternatives are exactly:

```text
q=u, tau x=u:        b,u,x,z,0;
q=b, tau x=b:        b,u,x,z,0;
q=b, tau x external, tau z=u:
                     b,u,x,z,b,0.                    (4.5)
```

For `q=u`, an uncanceled next layer contains the projective `a`; hence the
first row is necessary.  For `q=b`, if neither cancellation displayed in
(4.5) occurs, the states repeat and termination fails.

The second and third rows expose respectively the replacement hooks
`(b,z,x)` and `(u,b,z)`.  In the first row, an external `y=tau u` exposes
the replacement hook `(u,z,x)`.  Therefore the only strict hookless first
row has

```text
tau u=b,       tau x=u,
a->u->b->a,    b->x->u,    u->z->x.                  (4.6)
```

This is the long interlocked strip.  If additionally `tau z=x`, it is the
shortest three-rotation collision, the known reversal-self-dual lollipop.
Without that final collision it is an open occurrence continuation, not an
unconditionally self-dual motif.

### 4.4 `R=b+z`

Again `a` is projective.  The unique strict root predecessor of `z` is
`q=u` or `q=b`.  Since both `b,z` feed `x`, an internal `r=tau x` must feed
both of them by mesh incidence.  The singleton predecessor of `b` then
forces

```text
r=u,       q=u.                                       (4.7)
```

The next two layers are

```text
L_4=u,
L_5=(x-tau z)_+.
```

Termination therefore forces

```text
tau z=x,
word: b,u,x,b+z,u,0.                                  (4.8)
```

If `r` is external and `q=u`, the next layer retains the projective `a`, so
the distinguished ladder repairs.  If `r` is external and `q=b`, the
nonroot coefficient vector `(u,b,x,z)` evolves, after the forced `a`
cancellations, by

```text
(U,B,X,Z) |-> (B,X+Z,U,X),                            (4.9)
```

or by its immediate `tau z=u,x` specialization.  It never becomes zero;
the two specializations are periodic and the generic nonnegative orbit stays
nonzero.  Hence that branch is incompatible with factor-ladder termination.

The packet (4.8) is hookless in the marked support and is not clean diamond,
`T`, `F`, `H_sus`, or the ordinary lollipop.  It is the first genuinely new
middle-feeder candidate.  Its actual-AR realizability and component current
are open.

## 5. Complete strict endpoint table

Assume `(E)`.  Meshing gives `a->x`, and the simultaneous middle contact is
excluded.  If the old ladder dies, both `x` and `a` are nonprojective.  The
fourth vertex of the rooted hook face is consequently a projective `p` with

```text
p->a.                                                  (5.1)
```

In the strict sector,

```text
N_D^-(x)={a}.                                         (5.2)
```

Indeed, `p->x` and `u->x` give transitive triangles with chords `p->x` and
`u->b`, while `b->x` is the fixed reverse-edge boundary.  Thus

```text
L_0=b,
L_1=u+x,
L_2=a.                                                (5.3)
```

The only strict predecessor of `a` beyond `p` is the long return `b->a`;
reverse arrows from `u` or `x` are fixed 2-cycle boundaries.  Hence

```text
N_D^-(a)={p}       or       {p,b}.                    (5.4)
```

Every internal member of `{tau u,tau x}` is a predecessor of `a` by mesh
incidence.  The projective `p` must be one of these translates or the old
ladder repairs.

The strict dying rows are precisely:

| predecessor/translate state | factor word | disposition |
|---|---|---|
| `N^-(a)={p}`, exactly one arm has translate `p` | `b,u+x,a,0` | replacement hook `(p,a,u)` or `(p,a,x)` |
| `N^-(a)={p,b}`, `{tau u,tau x}={p,b}` | `b,u+x,a,0` | hookless co-diamond/wall-return corner |
| `N^-(a)={p,b}`, only one arm translates to `p`, and `tau a=t in {u,x}` | `b,u+x,a,b,d,0`, where `{t,d}={u,x}` | one-arm endpoint long-return strip |

For the last row, if `tau a` is external then the states

```text
u+x, a, b
```

repeat, contradicting termination.  This proves exhaustion of the strict
endpoint ladder.  The co-diamond contains the two endpoint markings of the
known lollipop when its ambient tau rail makes the shortest collision, but
that collision is extra data.  The co-diamond and one-arm long-return rows
remain open as decorated multi-face/current packets.

If `p` is not canceled, or if one of the forbidden extra predecessors places
`p` in an earlier layer, the distinguished endpoint ladder repairs.  The
full five-set may of course remain killed through a different marked face;
the table does not identify those two statements.

## 6. Four-support `T` and `F` audit

The table accounts for the exposing hook of a `T` packet.  Write the
four-support `T` as

```text
A1->P->A2->A1,       A1->r->A2,
tau A1=P, tau A2=A1.                                  (6.1)
```

Deleting `r` exposes the hook `(P,A2,A1)`.  Restoring `r` is exactly the
middle row `R=0,y=A1` in (4.2).  Therefore:

- a safe fifth spectator extending `T` is the lifted-`T` version of the
  residual-zero row, not a clean diamond;
- a fifth contact into `r` is the `R=z` row of the same table;
- a fifth contact already entering `A2` or `A1` destroys the exposing hook
  before `r` is restored.  Those are respectively the two-middle and
  endpoint raw cube/tangency faces.  They are not covered by a single
  decorated hook face and remain the exact lifted-`T` repair boundary.

Thus not every `T` fifth-contact reduces to clean diamond, replacement hook,
or lollipop; the last two raw faces must remain in the global current.

A four-support `F` has no visible hook.  Safe `F` persistence and its two
repair contacts therefore lie in the fixed component, not in the strict
single-hook table.  There is nevertheless one exact intersection: in the
endpoint case, the reverse edge `b->x` makes `b<->x`; since `b` is not fixed,
`x` is fixed.  Fixed mesh incidence then makes the face

```text
D-u={p,a,x,b}
```

the four-support fixed bounce with center `x`.  Hence this endpoint fold is
a lifted-`F` repair face, not a new nonfixed endpoint species.

## 7. Fixed/fold and primitive boundaries

- In the middle case, the reverse edge `u->x` makes `u<->x`.  The hook
  middle `u` cannot be fixed: fixed mesh incidence would force the outgoing
  hook arrow `u->b` back into `N^-(u)`, contradicting (2.1).  Hence `x` is
  fixed.  This is a labelled fixed collision, outside the strict table.
- In the endpoint case, `b->x` forces the lifted-`F` face just described.
- Equality of underlying rail positions is retained as an occurrence-cube
  edge/corner; it never licenses identifying two decorated markings before
  the signed sum.
- `H_sus` and `F_sus` do not occur under the hypotheses of Section 2,
  because the rooted killed face `F` is already present.  They appear only
  when occurrence transport reaches a wall at which that old rooted face
  disappears.  `H_sus` is the nonfixed visible-hook birth endpoint and
  `F_sus` the fixed subdivided-wall endpoint.  There is no primitive
  `T_sus`.

## 8. Current status and smallest next discriminator

The proved clean tau-corner exchange covers one row of (4.1), and visible
replacement hooks remain in the signed hook current.  The known lollipop
collision is reversal-self-dual.  These facts do not cancel the two open
words in (1.1), the hookless co-diamond without its shortest collision, or
the two raw lifted-`T` repair faces.

The smallest exact next discriminator is actual-AR realizability of the
double-middle packet (4.8).  If it is impossible, the proof must use an
actual constraint stronger than the invalid nonsectional-bypass argument.
If it is realizable, its required outside mesh arms and reversal charge give
the next two-arrow occurrence component.  In either case the one-arm
endpoint-return row and lifted-`T` cube faces remain explicit neighboring
boundaries.

## Proposed ledger changes

- Replace the withdrawn one-hook exhaustion by the corrected finite table
  (4.1)--(5.4), at `proved/agent` only after independent audit.
- Keep the double-middle word `b,u,x,b+z,u,0`, the one-arm endpoint-return
  word, the hookless co-diamond collision, and the two lifted-`T` raw repair
  faces open.
- Retain clean diamond, replacement-hook, lifted-`T`, lifted-`F`, lollipop,
  fixed/fold, and primitive suspended labels exactly as separated above.
- Do not promote corank five or an `H_0` exhaustion.
