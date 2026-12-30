Date: 2026-07-14T11:50:16+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: fixed-bounce current; factor-tau ladder death geometry

# Compactifying the fixed-F current by marker priority

## 1. Outcome

This note compactifies the finite satellite chains left by the strict
fixed-F interior theorems.  Projective/injective fifth-vertex markers are
not additional ad hoc endpoints: marker priority is exactly the
inclusion-exclusion convention for the union of the marker, wall-exit, and
old-partner faces of the occurrence cube.  The square/cube Stokes law
therefore pairs every collision-free satellite-wall endpoint after the
already proved repair and `F_sus` faces are retained.

The remaining equality collisions admit a short exact table.  A collision
with the fixed center or periodic partner is cyclic and has no wall charge;
a collision with the projective wall transports to the corresponding
injective-wall collision; a projective-injective satellite is the common
marker corner.  Thus the compactified occurrence current has no unnamed
fixed-F endpoint.

This proves the componentwise fixed-bounce occurrence identity.  It does
not close universal corank five: the synchronized ledger's nonfixed ordered
single-hook/lollipop boundary remains open, and a final assembly must still
audit multiplicities when several killed faces occur in one five-set.

## 2. Root-token union

For a Q fixed-bounce core

```text
C_Q={P,c,a,v},       P->a, a<->c<->v,
tau c=c, tau v=a,                                    (2.1)
```

let `z` be a fifth occurrence outside the displayed core.  On the
F-preserving locus, define the three access-face indicators

```text
M_Q(z)=[z projective],
E_Q(z)=[P->z],
V_Q(z)=[v->z].                                        (2.2)
```

The exact root-token theorem says that a persistent fifth vertex is in the
union of these three faces.  The two arrow faces `E_Q,V_Q` cannot coexist:
`P->z` would have the nonsectional bypass
`P->a->c->v->z`.  A marker can lie on either arrow face, so marker priority
is the disjoint convention

```text
T_Q
 = M_Q
   + (1-M_Q)E_Q
   + (1-M_Q)(1-E_Q)V_Q.                               (2.3)
```

Equivalently, before using `E_Q V_Q=0`, this is the Boolean union

```text
M_Q+E_Q+V_Q
 -M_QE_Q-M_QV_Q-E_QV_Q
 +M_QE_QV_Q.                                          (2.4)
```

The dual S token has faces

```text
M_S(z)=[z injective],
E_S(z)=[z->I],
V_S(z)=[z->v*],                                       (2.5)
```

with the identical union convention.  Safety multiplies (2.3)--(2.5) by
the indicator that no predecessor set read by the F ladder is enlarged.
When safety changes, the boundary is exactly one of the disjoint `R_c,R_v`
repair contacts classified in the repair-transport note.

## 3. The compactified occurrence box

Fix the decorated wall chain which transports the F core, a satellite
`tau`-chain from its injective to its projective wall, and the periodic
partner orbit.  Retain occurrence indices even if underlying vertices
repeat.

There are three boundary coordinates.

1. The F wall coordinate has Q face `P` and S face `I`; its arrow face is
   `E_Q/E_S`.
2. The satellite chain has projective Q face and injective S face; these are
   `M_Q/M_S`.
3. The interlocked partner/satellite arrow coordinate has Q and S faces
   `V_Q/V_S`.

Two mesh rotations shift all active occurrence coordinates simultaneously.
On every collision-free component the raw occurrence predicate is invariant
under that shift.  The square/cube Stokes theorem therefore gives equality
of the two boundary **unions**, with signs

```text
faces - pairwise intersections + triple intersection. (3.1)
```

But (3.1) is exactly (2.4).  Thus marker priority is not a change in the
quantity counted by Stokes; it is its disjoint face convention.

The specializations used here have already been proved separately:

```text
E face:       wall-exit transport through the fixed bridge;
V face:       interlocked-strip bijection;
R_v edge:     next interlocked mesh;
R_c edge:     periodic constant-weight repair;
fixed V fold: balanced double-F repair;
subdivided E/V corner: cyclic F_sus rise/fall.         (3.2)
```

Consequently the only possible new terms in compactification are the marker
faces and their intersections with (3.2).  The cube law supplies each such
edge/corner once, exactly as in (2.4).

More concretely, a finite interlocked arrow component has the form

```text
B_(-1), A_0, B_0, A_1, ..., B_(L-1), A_L,             (3.3)

A_t: x_(r+t)->z_t,
B_t: z_(t+1)->x_(r+t),                                (3.4)
```

where `z_0` is injective and `z_L` is projective.  The first occurrence is
the S marker/old-partner edge and the last is the Q marker/old-partner edge.
If a wall-exit orbit ends at the same vertex, it supplies the corresponding
marker/wall-exit edge; if both do, (2.4) supplies the triple corner.  No
endpoint is counted twice.

## 4. Projective-injective and collision table

The following table exhausts the folds of the compactified fixed-F box.
`z` always denotes the labelled fifth occurrence, not merely its underlying
vertex.

| endpoint/fold | local meaning | disposition |
|---|---|---|
| `z` projective, noninjective | Q satellite face `M_Q`; it may also be an `E_Q` or `V_Q` endpoint | counted once by (2.3); its decorated run continues to the S boundary unless cut by a listed repair/collision |
| `z` injective, nonprojective | dual S satellite face `M_S` | dual of the preceding row |
| `z` projective-injective | satellite chain has length zero; Q and S marker faces are the same labelled corner | the two marker boundary contributions coincide; arrow overlaps are the edge/corner terms of (2.4) |
| F wall `P=I` | projective-injective wall for the fixed-bounce core | the nonfixed fixed-center packet is excluded by the corank-four configuration/strict-wall lemma; no ordinary F component occurs |
| `z=P` at the Q wall | fifth occurrence collides with a core vertex | zero-set collision factor on the lower wall/marker corner; wall transport carries the equality component to `z=I` |
| `z=I` at the S wall | dual core collision | paired upper corner of the preceding row |
| `z=c` | fifth occurrence collides with the fixed center | `tau`-fixed cyclic equality component; no wall face |
| `z=x_i` or `z=x_(i-1)` | fifth occurrence collides with one of the displayed partners | equality propagates around the periodic partner orbit; Q and S collision positions are cyclic shifts and have equal signed boundary |
| `z=x_r` on the same partner orbit but outside the two displayed positions | valid same-orbit fifth vertex, possibly with folded arrow visits | kept as a decorated occurrence; only the two preceding equality positions are excluded |
| `c<->z` reaches a satellite wall | center-repair/marker intersection | impossible on a nontrivial chain by the fixed-neighbor wall lemma; a projective-injective singleton is the common marker/repair corner already listed |
| `v<->z` | old-partner reverse fold | balanced double-F repair; not a marker residue |
| `P->z->a` with direct `P->a` absent | subdivided wall | primitive `F_sus` corner, balanced by the second cyclic rise/fall theorem |

Why no further equality row is possible: if two internal `tau`-chain
occurrences agree, injectivity of `tau` propagates their equality along the
common portion of the chains.  It either yields the same wall-chain corner,
a periodic same-orbit fold, or a fixed occurrence.  These are exactly the
rows above.  The collision predicate

```text
1-[z=core occurrence]                                 (4.1)
```

is invariant under simultaneous occurrence shift, so multiplying the cube
weight by (4.1) moves its lost contribution to the displayed edge/corner and
does not create an interior defect.

## 5. Safety at the compactified faces

It remains to check that marker priority has not hidden a repair.

- A center blocker is `z->c`, equivalently `c->z`; it is the `R_c` face.
  Its nontrivial orbit is periodic and is already balanced.  At a
  projective-injective singleton it occurs on both marker faces.
- An old-partner blocker is `z->v`, equivalently `a->z`; it is the `R_v`
  face.  On a chain it is the next state of (3.3), while its fixed fold is
  the double-F repair.
- A wall exit and old-partner exit cannot coexist while the direct F wall
  contact is present.  When that direct contact is replaced by a subdivision,
  the corner is exactly `F_sus`.

Thus restricting the cube weight to the F-preserving locus breaks a
decorated component only along one of the already labelled faces in (3.2).
There is no unclassified safety endpoint at a marker.

## 6. Fixed-bounce component law

For a fixed center, periodic partner orbit, decorated satellite component,
and F wall chain, let `Phi_F` be the Q-minus-S signed occurrence boundary
with:

```text
persistent root tokens counted by (2.3)/(2.5),
repair contacts retained with their boundary sign,
F_sus retained as the subdivided-wall corner,
double-F folds counted with occurrence multiplicity,
collisions multiplied by (4.1).                       (6.1)
```

The face/edge/corner identity above proves

```text
Phi_F=0                                                (6.2)
```

for every such decorated component.  This is componentwise and
non-target-strength: it concerns one fixed center, one partner orbit, one
satellite occurrence component, and one wall chain.  Summing (6.2) closes
the fixed-bounce occurrence sector only.

The proof is occurrence-level.  If a five-set exposes several F faces, its
face multiplicity is retained until the global hook/F inclusion-exclusion
assembly; the double-fixed theorem identifies the first such overlap.  No
claim of a setwise bijection or of universal corank-five equality is made.

## 7. Consequence

The fixed span-three gate is closed.  Its apparent interior offset was the
missing reverse edge of the interlocked strip; repairs, suspended births,
markers, and collisions are exactly the lower-dimensional faces required to
compactify that strip.

The active campaign gate is now the nonfixed ordered single-hook component,
whose genuine length-four lollipop is the three-step rail-collision endpoint
identified in the double-fixed comparison note.

## Proposed ledger changes

- Mark the fixed-bounce occurrence component as closed at `proved/agent`:
  strict old-partner transport, both repair species, the double-fixed fold,
  strict `F_sus`, marker compactification, and the collision table combine to
  the component law (6.2).
- Remove the fixed span-three packet from the active T2 gate; retain the
  nonfixed ordered single-hook/lollipop component and final multiplicity
  assembly as open.
- Keep universal corank five open.
