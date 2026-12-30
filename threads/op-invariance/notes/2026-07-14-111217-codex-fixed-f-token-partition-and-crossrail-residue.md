Date: 2026-07-14T11:12:17+09:00
Agent: codex
Type: theory
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: factor-tau ladder death geometry; boundary-moment current

# Fixed-F fifth tokens and the three-mesh cross-rail residue

## 1. Verdict and scope

This note continues the isolated fixed-strip equation (6.7) of
`2026-07-14-104651-codex-degree-two-occurrence-cube-and-fixed-strip-residue.md`.
It proves an exact local partition of every fifth-vertex occurrence attached
to a four-support fixed bounce.  The partition includes projective markers,
the two possible root-arrow occurrences, and the two possible repair
contacts.  It also identifies the primitive `F_sus` configuration as the
wall-contact subdivision at which the ordinary fixed-bounce face disappears.

The partition does **not** close the fixed-strip identity.  After simultaneous
transport of the wall contact and the fifth-vertex contact, the only root
channel not landing on its dual channel is the old-partner exit.  It lands
three partner meshes before the required dual old partner.  Thus the precise
remaining packet is a degree-two, occurrence-labelled cross-rail return of
span three.  This is the same offset as the contact

```text
y_(L-5)->y_(L-2)
```

isolated independently in
`2026-07-14-104641-codex-five-hook-overlap-and-second-current-gate.md`.
Short wall strips give corner/fold degenerations of the same packet; they are
not a separate mechanism.

Universal corank five and the fixed-strip identity remain open.

## 2. A fixed-bounce core

Fix a Q-side fixed-bounce occurrence

```text
C={P,c,a,v},
P->a,  c<->a,  c<->v,  tau v=a,  tau c=c,  P-/->v,
N_C^-(v)={c},  N_C^-(c)={a,v}.                         (2.1)
```

The chord `v->P` is optional.  The factor ladder is

```text
v,c,v,0.                                                (2.2)
```

Let `z` be an occurrence whose underlying vertex is outside `C`.  The
displayed ladder persists after adding `z` exactly when

```text
z-/->c,       z-/->v.                                  (2.3)
```

Indeed, these are exactly the two predecessor sets read by (2.2).

Mesh incidence turns the two excluded access directions into the two repair
directions:

```text
N^-(c)=N^+(c),       N^-(v)=N^+(a),                    (2.4)
```

because `tau c=c` and `tau v=a`.  Consequently

```text
a->z  iff  z->v,       c->z  iff  z->c.                (2.5)
```

All equalities here count arrow occurrences.  In valuation one this agrees
with the displayed zero-one notation.

## 3. Exact root-token theorem

Give projectivity priority over arrow provenance.  Define the following
three sets of persistent fifth occurrences:

```text
M_Q(C)={z outside C:
          z projective and (2.3)},

E_Q(C)={z outside C:
          z nonprojective, (2.3), P->z},

V_Q(C)={z outside C:
          z nonprojective, (2.3), v->z}.                (3.1)
```

Here `M` means a wall marker, `E` a wall exit, and `V` an old-partner exit.

**Root-token theorem.**  The rooted fifth vertices preserving the fixed
bounce (2.1) are the disjoint union

```text
A_Q(C)=M_Q(C) disjoint-union E_Q(C) disjoint-union V_Q(C).  (3.2)
```

In particular, the exact counted persistent quantity at this fixed
occurrence is

```text
|A_Q(C)|=|M_Q(C)|+|E_Q(C)|+|V_Q(C)|.                   (3.3)
```

Proof.  With only one outside vertex, a nonprojective `z` is rooted exactly
when it receives an arrow from one of `P,c,a,v`.  The exits from `a` and `c`
are forbidden by (2.5), so only `P->z` and `v->z` remain.

These two arrows cannot coexist.  If they did, the arrow `P->z` would have
the bypass

```text
P->a->c->v->z.                                         (3.4)
```

That bypass is nonsectional at `a->c->v`, since `tau v=a`.  The CBHR arrow
bypass theorem says that a bypass of an arrow in a representation-finite AR
quiver is sectional, a contradiction.  Equivalently, this is the standard
finite-type no-bypass obstruction used in the corank-four proof.  Marker
priority removes the harmless overlap of projectivity with an arrow mode.
This proves (3.2).

The dual statement is literal.  For the aligned S core, written in the
original orientation as

```text
C*={I,c,a*,v*},       a*->I,
c<->a*, c<->v*,      tau a*=v*,                        (3.5)
```

the persistent corooted fifth occurrences are the disjoint union

```text
M_S(C*)={z injective and safe},
E_S(C*)={z noninjective, safe, z->I},
V_S(C*)={z noninjective, safe, z->v*}.                 (3.6)
```

Here safety means that the two outgoing sets read by the reversed ladder do
not acquire `z`.

## 4. The repair tokens are also exact

Define Q-side repair contacts

```text
R_c(C)={z outside C: z->c},
R_v(C)={z outside C: z->v}.                            (4.1)
```

Every member of either set is automatically rooted: by (2.5), respectively
`c->z` or `a->z`.  It destroys the displayed four-face ladder by adding a
predecessor of `c` or `v`.  Conversely, every fifth vertex which destroys
that displayed ladder lies in one of these sets.  Hence the exact number of
lifted fixed-bounce repairs is

```text
|R_c(C)|+|R_v(C)|,                                     (4.2)
```

and there is no overlap term.  Indeed, if both contacts occurred, then
`c->z` and `a->z` would both occur by (2.5), so

```text
a->c->z,       a->z
```

would be a forbidden transitive triangle.  Thus

```text
R_c(C) cap R_v(C)=empty.                               (4.3)
```

This is stronger than merely saying that repair is the complement of
persistence: it gives the two occurrence labels and proves their mutual
exclusion.  The dual repair contacts are obtained by reversing all arrows.

## 5. The suspended wall corner

An `F_sus` birth has the occurrence display

```text
D={p,z,a,c,v},
p->z->a,       a<->c<->v,
tau v=a,       tau c=c,
N_D^-(v)={c},  N_D^-(c)={a,v},                         (5.1)
```

together with the good/unique-rooted-face condition of
`2026-07-14-100321-codex-corank5-primitive-birth-classification.md`.
Its ladder is again `v,c,v,0`.

Thus `F_sus` is exactly a subdivision of the ordinary wall contact
`p->a`.  It is not an extension of an existing fixed-bounce face: the chord
`p->a` is absent in (5.1).  If both `p->a` and `p->z->a` occurred, they would
form a forbidden transitive triangle.  This explains why suspension must be
kept as a cube-corner token rather than folded into the repair count (4.2).

The possible backward contact `v->z` is not ruled out by the dying ladder.
If it occurs, (5.1) is precisely the wall corner at which the marker/wall
exit and old-partner-exit labels can coexist: the no-bypass proof in Section
3 used the direct wall contact `p->a`, which has disappeared here.  Therefore
the optional `v->z` corner of `F_sus` belongs to the cross-rail packet below;
it cannot be silently assigned to either scalar count.

## 6. Simultaneous wall transport

Use the fixed-center strip notation

```text
tau x_i=x_(i+1),
X_0=P,...,X_m=I,       tau X_k=X_(k-1).                (6.1)
```

At a Q rise at index `i`, put

```text
a=x_i,       v=x_(i-1).                                (6.2)
```

The fixed-strip bridge forced by mesh rotation is

```text
x_(i-k+1)->X_k->x_(i-k),       0<=k<=m.                (6.3)
```

The aligned S occurrence is at

```text
j=i-m+1,
a*=x_j,       v*=x_(j+1)=x_(i-m+2).                   (6.4)
```

Let a satellite chain be indexed by `tau z_q=z_(q+1)`.  For arrow
occurrences, inverse mesh rotation gives

```text
sigma^(-1)(X_0->z_q)=z_q->X_1,
sigma^(-2)(X_0->z_q)=X_1->z_(q-1),                    (6.5)
```

and therefore

```text
sigma^(-(2m-1))(P->z_q)=z_(q-m+1)->I.                 (6.6)
```

Thus the wall-exit label lands on the dual wall-exit label with exactly the
same shift which transports the fixed-bounce core.  If the satellite chain
terminates before this shift, the endpoint is a projective or injective
marker.  This is the marker face of the square/cube Stokes law, not an extra
kind of token.

For the old-partner exit, the same calculation gives

```text
sigma^(-(2h+1))(x_(i-1)->z_q)
   =z_(q-h)->x_(i-h-2).                                (6.7)
```

After the **required simultaneous** wall shift `2m-1`, take `h=m-1`:

```text
sigma^(-(2m-1))(x_(i-1)->z_q)
   =z_(q-m+1)->x_(i-m-1).                              (6.8)
```

But the dual old partner is `x_(i-m+2)`, by (6.4).  The discrepancy is

```text
(i-m+2)-(i-m-1)=3.                                    (6.9)
```

Rotating the satellite arrow alone for only `2m-7` steps would reach the
desired partner orientation when `m>=4`, but at that time the fixed-bounce
core is still three wall meshes from `I`.  It is therefore not a bijection
of Q and S fifth tokens.  Equation (6.9) is the load-bearing correction to
that tempting but false shortcut.

## 7. Occurrence-component formulation of the residue

Fix the center occurrence `c`, partner orbit `(x_i)`, wall strip `(X_k)`,
and a decorated satellite arrow orbit `R`.  A Q cross-rail token is a tuple

```text
(R,i,q; x_(i-1)->z_q)                                  (7.1)
```

such that the fixed-bounce core (2.1) occurs, `z_q` is outside the core and
nonprojective, and

```text
z_q-/->c, z_q-/->x_(i-1), P-/->z_q.                   (7.2)
```

The last condition is automatic from the no-bypass argument but is retained
as provenance data.  The corresponding desired S token is

```text
(R,j,q-m+1; z_(q-m+1)->x_(j+1)),
j=i-m+1.                                               (7.3)
```

Raw simultaneous transport instead produces

```text
(R,j,q-m+1; z_(q-m+1)->x_(j-2)).                       (7.4)
```

The exact unresolved occurrence is therefore the span-three cross-rail
contact

```text
z_(q-m+1):  x_(j-2) <- z_(q-m+1)  [desired target x_(j+1)].  (7.5)
```

Equivalently, on a chain occurrence rail it is the return
`y_e->y_(e+3)`, with handedness determined by which rail is the satellite.
This is the same occurrence offset as `rho_Q=y_(L-5)->y_(L-2)` in the
five-hook overlap audit.

Let `X_Q(R)` and `X_S(R)` be the sets of valid tuples (7.1) and (7.3),
respectively.  The fixed-F component charge left after the raw cube and the
wall-exit/marker faces is

```text
Delta_R^cross=|X_Q(R)|-|X_S(R)|,                       (7.6)
```

with any repair contact from Section 4 and any suspended corner from Section
5 retained as a labelled boundary face of the same component.  No equality
`Delta_R^cross=0` is proved here.  Proving the fixed-F identity requires a
componentwise signed-zero law pairing (7.4) with (7.3), including precisely
those repair and suspended faces.  Merely summing all fifth-vertex
availabilities would be target-strength bookkeeping and is not used.

## 8. Folds, cyclic satellites, and optional chords

The residual (7.6) is occurrence-labelled.

- A repeated underlying vertex does not branch transport.  The map
  `(alpha,e)->(sigma^2 alpha,e+2)` is a partial injection on decorated
  visits.  A lollipop therefore gives several finite decorated runs, not a
  many-valued continuation.
- A cyclic satellite orbit has no projective/injective marker endpoint.
  The shift acts cyclically.  It may still carry the span-three contact
  (7.5); cyclicity removes wall charge but does not identify partner
  positions separated by three unless the period itself does so.
- Folds `z=P,c,x_i,x_(i-1)` are excluded faces of (7.1), not discarded
  multiplicities.  If a translated occurrence first hits one of them, that
  is a diagonal/edge/corner term in the occurrence cube.  Periods one, two,
  or three can therefore collapse (7.5), but only as explicit folds.
- The optional fixed-bounce chord `v->P` is the preceding wall-contact bit.
  It does not alter (2.3), (3.2), or (4.1).  Transport can be stratified by
  this bit, so it introduces no new root-token species.  It can, however,
  coincide with a short folded instance of (7.5), which must retain its
  occurrence label.
- For `m<=3`, formula (6.8) remains the simultaneous-transport statement;
  some wall and partner occurrences coincide before an ordinary interior
  span-three corridor exists.  These are exactly short cube corners/folds,
  not evidence that the offset disappears.

Thus the audit includes projective markers, cyclic satellites, lollipop
folds, core collisions, and the optional `F` chord.  None supplies the
missing signed-zero identity.

## 9. Consequence

The isolated fixed-bounce equation is narrowed from an arbitrary weighted
rise/fall mismatch to one explicit second-current packet:

```text
projective/injective markers and wall exits: raw cube faces;
c- and v-repairs: the disjoint contacts (4.1);
F_sus: the subdivided wall corner (5.1);
only unpaired interior provenance: the span-three old-partner return (7.5).
```

This is compatible with the global corner-current picture, but it does not
prove that the repair and suspended boundary charges cancel the cross-rail
charge.  The next attack should use a two-arrow occurrence component whose
state contains both the wall-contact orbit and the old-partner-contact orbit;
a one-arrow decorated run cannot see the three-mesh discrepancy.

## Proposed ledger changes

- Add as `proved/agent` the exact fixed-bounce root-token partition
  (3.1)--(3.3) and the mutually exclusive repair partition (4.1)--(4.3).
- Refine the fixed-strip residual: after simultaneous wall transport the
  old-partner channel has the uniform three-mesh discrepancy (6.8)--(6.9),
  equivalently the span-three cross-rail contact (7.5).  This is the same
  second-current obstruction already exposed by the five-hook overlap
  packet.
- Keep equation (6.7), fixed-F balance, and universal corank five open.
