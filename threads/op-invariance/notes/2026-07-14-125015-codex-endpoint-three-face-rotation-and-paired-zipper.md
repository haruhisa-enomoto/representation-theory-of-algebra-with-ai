Date: 2026-07-14T12:50:15+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: factor-tau ladder death geometry; lifted exceptional packets

# Strict endpoint three-face rotation and the paired sigma zipper

## 1. Outcome and scope

This note independently audits the strict co-diamond and one-arm endpoint
rows in
`2026-07-14-121304-codex-corrected-single-hook-residual-table.md`, together
with the synchronization in
`2026-07-14-121951-codex-single-hook-table-concurrent-synchronization.md`.
The audit gives an exact labelled normal form with the following consequence:

> Every strict endpoint support carries exactly three rooted killed
> four-faces.  The two endpoint markings and the third middle-feeder marking
> rotate through the same residual packet already present in the middle
> table.

Thus the endpoint rows introduce no fourth strict residual morphology.  The
co-diamond lollipop is the shortest boundary collision of this three-face
packet, and its complete arrow orbit is reversal-self-dual.

This is a morphology and labelled-arrow-transport theorem.  It is **not** a
signed-current cancellation theorem.  The missing statement is the
paired-zipper safety-transition lemma isolated in Section 7: raw mesh
transport carries present arrows, but does not by itself carry all induced
nonarrow conditions or the signed face/edge/corner allocation.

No nonsectional-bypass exclusion is used anywhere below.

## 2. Strict endpoint normal form

Relabel a strict endpoint support as

```text
D={p,a,w,d,b},
p,b -> a -> w,d -> b,                                (2.1)
tau b=a,       tau w=p.
```

Here `w` is the unique wall arm among the two old arms: its translate is the
projective root `p`; `d` is the other arm.  The strict display gives

```text
N_D^-(a)={p,b},
N_D^-(w)=N_D^-(d)={a},
N_D^-(b)={w,d}.                                      (2.2)
```

Put

```text
q=tau d,       t=tau a.                              (2.3)
```

The root `p` is the unique projective in `D`: each of `a,w,d,b` occurs
strictly before its distinguished positive ladder dies.  Injectivity of
`tau`, distinctness, and the strict fixed/fold exclusions leave

```text
q=b                         (co-diamond),
```

or `q` outside `D` (one-arm).  In the latter case termination forces
`t` to be one of `w,d`.  Indeed, if both `q` and `t` remain external, the
ordered positive states recur rather than die.

For completeness, direct mesh recurrence gives the endpoint word

```text
q=b:              b, w+d, a, 0;
q outside, t=w:   b, w+d, a, b, d, 0;
q outside, t=d:   b, w+d, a, b, w, 0.                (2.4)
```

If `q,t` are both external, the states `b,w+d,a` repeat.  This is the
termination obstruction just used; it is independent of any bypass claim.

Finally, the mesh of `w`, using `tau w=p` and
`N_D^-(w)={a}`, gives

```text
N_D^+(p)={a}.                                        (2.5)
```

This small equality is what makes the face count in the next section exact.

## 3. Exactly three rooted killed faces

There are precisely three rooted four-subsets obtained by deleting a vertex
of `D` and carrying an old hook killed by the restored vertex:

| deleted vertex | old hook in the four-face | role of restored vertex |
|---|---|---|
| `w` | `(a,d,b)` | endpoint contact |
| `d` | `(a,w,b)` | endpoint contact |
| `b` | `(p,a,w)` | middle feeder |

All three are rooted: the first two contain the paths
`p->a->d->b` and `p->a->w->b`, respectively, while the third contains
`p->a->w`.  Each displayed triple has its required singleton predecessor
inside its four-face by (2.2).

There are no further rooted killed faces.  Deleting `a` leaves `p` without
an outgoing arrow in the induced support by (2.5), so the face is unrooted.
Deleting `p` removes the unique projective root.  Since a five-set has only
five four-faces, this exhausts the possibilities.

This proof also shows why the third face cannot be dropped as a bookkeeping
artifact: it is always rooted and its hook is exactly `(p,a,w)`, regardless
of whether the opposite arm `d` is injective or whether `q` is an external
projective wall.

## 4. Rotation into the middle residual table

Start the factor ladder at the wall arm `w` for the third, middle-marked
face.  Its first terms are

```text
w, a, b, (w+d-t_D)_+, ...                            (4.1)
```

where `t_D` denotes the contribution of `t` when it lies in `D`.  The five
strict rows are therefore:

| endpoint data | middle-face word | residual role |
|---|---|---|
| `q=b`, `t` outside | `w,a,b,w+d,a,0` | double-middle `R=b+z` |
| `q=b`, `t=w` | `w,a,b,d,0` | `R=z`; lollipop collision |
| `q=b`, `t=d` | `w,a,b,w,0` | `R=b`; return 3-cycle |
| `q` outside, `t=w` | `w,a,b,d,0` | one-arm `R=z` continuation |
| `q` outside, `t=d` | `w,a,b,w,0` | one-arm `R=b` continuation |

In the first row the exact role map to the double-middle packet of
`2026-07-14-121221-codex-double-middle-contact-core-and-lifted-t-boundary.md`
is

```text
(a_dm,u_dm,b_dm,x_dm,z_dm,y_dm)=(p,a,w,b,d,t).       (4.2)
```

Consequently

```text
tau u_dm=t,  tau b_dm=p,  tau x_dm=a,  tau z_dm=b.
```

The two formal optional returns become `w->p` and `d->p`.  The length
constraint in the double-middle analysis excludes `d->p` as an actual
return; `w->p` can remain.  This row also inherits the bounded result of
`2026-07-14-123920-codex-rbz-it-abcd-bounded-nonrealizability.md`: no
unvalued type-A--D completion occurs for `n<=8`.  That bounded computation
is not a general nonrealizability proof.

The second row has the induced lollipop core

```text
p->a->w->p,     w->b->a,     a->d->b,                (4.3)
tau w=p,        tau a=w,      tau b=a,       tau d=b.
```

When `d` is injective this is the terminal shortest genuine lollipop.  The
third row instead closes the return orbit

```text
b->a -> d->b -> a->d -> b->a.                        (4.4)
```

Thus all strict endpoint rows are three-face rotations of `R=b+z`, `R=z`,
or `R=b`, rather than new residual species.

## 5. The paired sigma zipper

For an arrow `r->s`, write

```text
sigma(r->s)=tau s -> r
```

when the mesh translate is defined.  For the two endpoint arrows

```text
alpha_r=(r->b),       r in {w,d},
rho=(b->a),
```

mesh incidence gives the exact labelled identities

```text
sigma alpha_r   = a->r,
sigma^2 alpha_r = tau r -> a,
sigma^3 alpha_r = t -> tau r,                        (5.1)
sigma rho       = t->b=alpha_t       if t in {w,d},
sigma^2 alpha_d = rho                if q=b.          (5.2)
```

These identities give a paired zipper, one strand for each arm.  They are
reversible on a collision-free interior and require no synthetic-quiver
completion.

In the lollipop collision `q=b,t=w`, with `d` injective, the two strands
merge into the complete orbit

```text
d->b, a->d, b->a, w->b, a->w, p->a, w->p.            (5.3)
```

It begins at the injective wall `d` and ends at the projective wall `p`.
Reversal has the exact role map

```text
(p,a,w,b,d)_Q  <->  (d,a,b,w,p)_S.                   (5.4)
```

It preserves, with labels, the two endpoint markings and the third
middle-feeder marking.  This proves reversal self-duality of the shortest
lollipop packet.

For `q=b,t=d`, (4.4) is a closed three-cycle without its own wall.  Its
coupling to the wall-arm strand is not automatically a signed cancellation.
For `q` outside `D`, the wall strand ends at `t->p`, while the free strand
continues through

```text
d->b, a->d, q->a, t->q, ... .                         (5.5)
```

This split is the one-arm zipper rather than a failure of mesh transport.

## 6. Wall, fold, and lifted-marker audit

The strict theorem deliberately separates the following boundary events.

### 6.1 Reverse edges and lifted `F`

For an endpoint contact `x->b`, adding the reverse `b->x` creates a
2-cycle.  Since `b` is nonfixed (`tau b=a!=b`), the fixed-member lemma makes
`x` fixed.  Fixed mesh incidence then supplies the paired arrows through
`x`, and the face obtained by deleting the other arm is the four-support
`F` packet centred at `x`.  This is a lifted-`F` repair, not another strict
nonfixed endpoint row.  Reverse edges on both arms give the corresponding
double-`F` boundary.

Likewise `q=d` makes `d` fixed and enters the lifted-`F` boundary.  The
remaining equalities involving `q,w,t` are fixed/collision folds and retain
their occurrence labels.  They must be handled by the fixed-`F` transition;
the marker wall-switch obstruction and its corrected `E` row remain open as
recorded in
`2026-07-14-124249-codex-fixed-f-marker-wall-switch-obstruction.md` and
`2026-07-14-124422-codex-fixed-f-marker-e-row-correction.md`.

### 6.2 Lifted `T`

A lifted-`T` marker is not an interior point of (2.1), because the strict
hook source `a` is nonprojective.  When transport reaches the wall where the
hook source itself is projective, the exact surviving old-`T` packet is the
one audited in
`2026-07-14-122201-codex-lifted-t-role-map-hostile-audit.md`:

```text
P->u->b->P,       b->x->u,       s->b,       s=tau x,
surviving word:   x,b,u,x,0.                              (6.1)
```

In the endpoint variables of the corrected single-hook table the role map is

```text
(a,u,b,x_fifth,z_fourth)=(P,u,b,s,x).                 (6.2)
```

Thus lifted `T` is a separate projective-hook-source boundary, not a sixth
strict `(q,t)` row.

### 6.3 Primitive suspended walls

Every support in Sections 2--5 already has the three rooted killed faces of
Section 3.  Projective or injective endpoints of its zipper are therefore
inherited walls, not primitive `H_sus` packets.  A primitive `H_sus` can
appear only at a transition where the old rooted face itself disappears.

## 7. Exact remaining obstruction: paired-zipper safety transition

The needed next lemma can now be stated without hiding the gap.

**Paired-zipper safety-transition lemma.**  Along a maximal paired sigma
zipper, the complete induced-display weight of a labelled occurrence can
change only at the following enumerated events:

1. the co-diamond collision `q=b`, with `t` outside, `t=w`, or `t=d`;
2. a projective or injective wall;
3. a fixed/reverse fold, producing lifted `F` or double `F`;
4. a projective hook-source wall, producing the lifted-`T` marker or the
   ordinary repair;
5. disappearance of the old rooted face, producing primitive `H_sus`; or
6. the outside-arm branch of the double-middle packet.

Here “complete induced-display weight” includes distinct labels,
root/coroot access, all singleton-predecessor and induced-nonarrow
conditions, exactly-three-face multiplicity, and the signed allocation to
face, edge, and corner occurrences.

Equations (5.1)--(5.5) prove the present-arrow part of this statement, but
not the safety part.  In particular, sigma transport does not by itself rule
out a new cross-arrow farther along the zipper.  Such an arrow can be a
nonsectional bypass, so the corrected CBHR input does not exclude it.  This
is the same kind of safety gap exposed at the fixed-`F` wall switch.

Even when all three marked faces are transported bijectively, their identity
as morphologies does not establish the desired `+faces-edges+corners`
coefficient.  A signed occurrence-to-set allocation through the enumerated
transitions is still required.  Therefore this note supplies the exact
endpoint transport skeleton and its boundary list, but does not claim a
`Q/S` current bijection or corank-five OP.

## Proposed ledger changes

- Add at `proved/agent` the strict endpoint normal form and exact
  three-rooted-killed-face theorem of Sections 2--3 after coordinator audit.
- Record that all strict co-diamond and one-arm endpoint rows rotate into the
  existing middle residual species `R=b+z`, `R=z`, and `R=b`, with the exact
  double-middle role map (4.2).
- Record the complete reversal-self-dual lollipop sigma orbit (5.3)--(5.4)
  and keep the closed-return and split one-arm zippers as uncancelled
  occurrence components.
- Name the paired-zipper safety-transition lemma of Section 7 as the exact
  remaining endpoint-to-current obstruction; do not infer absent
  nonsectional cross-arrows from CBHR.
- Keep lifted `F`, double `F`, lifted `T`, primitive `H_sus`, and the
  double-middle outside-arm branch as distinct boundary packets.  Do not
  promote the result to signed-current cancellation or corank-five OP.
