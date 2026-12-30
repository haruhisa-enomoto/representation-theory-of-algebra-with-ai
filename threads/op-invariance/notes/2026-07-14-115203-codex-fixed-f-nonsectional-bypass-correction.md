Date: 2026-07-14T11:52:03+09:00
Agent: codex
Type: correction
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: fixed-bounce current; factor-tau ladder death geometry

# Correction: nonsectional bypasses are not excluded

## 1. Load-bearing error

Several fixed-F notes misread the Chaio--Bautista--Hernandez--Rizzo bypass
result.  The cited result excludes a **sectional** bypass of an irreducible
arrow.  It does not say that every bypass must be sectional, and it does not
exclude a deliberately nonsectional bypass.  Such bypasses occur in genuine
cyclic AR components; the actual long-lollipop control is already a concrete
warning.

Therefore every argument of the form

```text
there is an arrow plus a nonsectional longer path,
therefore the arrow is impossible
```

is invalid.  Length-two transitive triangles remain excluded: their bypass
path is automatically sectional in the situations used below.  Mesh
incidence, the fixed-member lemma for 2-cycles, strict-wall 2-cycle
exclusions, and injectivity of `tau` are unaffected.

This correction withdraws the affected conclusions in the notes listed
below.  Universal corank five remains open, and the fixed-F component is not
closed.

## 2. Correction to the root-token partition

In
`2026-07-14-111217-codex-fixed-f-token-partition-and-crossrail-residue.md`,
Section 3 claimed that the two arrows

```text
P->z,       v->z                                      (2.1)
```

cannot coexist because `P->z` has the nonsectional bypass

```text
P->a->c->v->z,       tau v=a.                         (2.2)
```

That exclusion is invalid.  The exact surviving statement is only the
Boolean access union

```text
z projective  OR  P->z  OR  v->z                     (2.3)
```

on the F-preserving locus.  It can be made disjoint by an arbitrary declared
priority, for example

```text
marker first, then wall exit, then old-partner exit,   (2.4)
```

but (2.4) is bookkeeping, not uniqueness of geometric provenance.  The
overlap (2.1) is a genuine new edge of the occurrence cube.

The repair partition remains valid.  A center repair and an old-partner
repair are mutually exclusive by the transitive triangle
`a->c->z` with chord `a->z`.

## 3. Correction to the interlocked-strip theorem

In
`2026-07-14-112908-codex-fixed-f-interlocked-strip-interior-bijection.md`,
the mesh identities

```text
A_t: x_(i-1+t)->z_t,
B_t: z_(t+1)->x_(i-1+t),
sigma(A_t)=B_t, sigma(B_t)=A_(t+1)                    (3.1)
```

and the aligned arrow map

```text
x_(i-1)->z_0
  |-> z_(-m+4)->x_(i-m+2)                             (3.2)
```

remain correct as a bijection of raw decorated arrow incidences.

The following accompanying assertions do not remain proved.

- `P->z_0` need not be absent; it can coexist with `A_0` through the
  nonsectional bypass (2.2).
- Dually, `z->I` need not be absent from an S old-partner occurrence.
- Hence (3.2) does not by itself transport the disjoint root-token type after
  applying marker/wall-exit priority.
- The boundary list in that note is not exhaustive: it omitted the
  wall-exit/old-partner overlap (2.1) and its dual.

Two safety statements survive.  The contact `z->c` is excluded in the
presence of `v->z` by the transitive triangle `v->z->c` with chord `v->c`.
The reverse edge `z->v` forces `z` to be `tau`-fixed by the fixed-member
lemma.  Thus (3.2) closes the raw old-partner incidence, not the compactified
root-token current.

## 4. The double-fixed/lollipop note survives

The conclusions of
`2026-07-14-113333-codex-double-fixed-f-repair-and-lollipop-collision.md`
do not use a nonsectional-bypass exclusion.

- If `v<->z`, then `z` is fixed and mesh incidence forces `z<->a`.
- The missing arrows used there are excluded by length-two transitive
  triangles.
- The displayed ladders prove that the double-F five-set is good.
- Its cyclic rise/fall balance remains valid.
- The long lollipop is the three-rotation rail collision, and adjoining a
  fixed center would create the transitive triangle `v->c->a` with chord
  `v->a`.

This package remains proved/agent.

## 5. Correction to the `F_sus` rise/fall claim

In
`2026-07-14-114244-codex-fsus-cyclic-rise-fall-interior-balance.md`, the
conditions

```text
P->z_t,       z_t-/->x_(i-1),       z_t->x_i,
z_t-/->c                                             (5.1)
```

give the local suspended-F ladder, but they do not guarantee that it is a
**primitive** birth.  The note excluded

```text
P->v,       v=x_(i-1),                                (5.2)
```

using the nonsectional bypass

```text
P->z_t->x_i->c->v.                                   (5.3)
```

That exclusion is invalid.  If (5.2) occurs, deleting `c` can leave another
rooted four-face, so the unique-rooted-face argument fails.  The exact Q
primitive indicator must include the extra filter

```text
P-/->x_(i-1).                                         (5.4)
```

The dual S indicator has the corresponding extra outgoing-to-`I` filter.
The unweighted cyclic rise/fall proof in the note did not transport these
filters.  Therefore its claimed strict `F_sus` balance is withdrawn.  The
mesh equations for the words `h,k`, the local ladder display, and the
orbit-constant fixed-center filter remain valid.

## 6. Correction to repair transport

In
`2026-07-14-114640-codex-fixed-f-repair-transport.md`, the local mesh
equivalence

```text
a->z_1->v
  <-> v->tau^(-1)z_1                                (6.1)
```

remains a bijection of raw decorated repair/exit incidences away from the
satellite wall.  Center-repair periodicity and its constant-weight
collision-free rise/fall balance also remain valid.

What is withdrawn is the claim that the occurrence on the right of (6.1)
has no simultaneous wall-exit provenance.  The overlap `P->z_0,v->z_0`
is not excluded.  Thus repair transport leaves an additional pair-edge
state, besides the marker and fixed-fold endpoints.

## 7. Withdrawal of the marker compactification conclusion

`2026-07-14-115016-codex-fixed-f-marker-compactification.md` was written
before this audit completed and must not be used as a proof of fixed-F
closure.

Its Boolean union formula

```text
M union E union V
= faces - pair edges + triple corner                  (7.1)
```

is correct, as is the abstract cube Stokes law.  The note incorrectly set
the `E cap V` edge to zero by the nonsectional-bypass argument.  Consequently
it did not transport all pair/triple states and its equation `Phi_F=0` is
unproved.  The collision table remains a useful list of marker faces, but it
is not an exhaustive signed-zero proof until the following states are added:

```text
ordinary-F overlap:
  P->a, a<->c<->v, P->z, v->z,
  z-/->c,v;                                           (7.2)

dual overlap:
  a*->I, c<->a*,v*, z->I, z->v*;

primitive-F filter edge:
  P->v in the local display (5.1),
  and its dual.                                       (7.3)
```

The subdivided-wall `F_sus` corner does not exhaust (7.2): in `F_sus` the
direct contact `P->a` is absent, whereas (7.2) retains it.

## 8. Correct fixed-F checkpoint

The proved fixed-F package after this correction is:

```text
raw old-partner interlocked-arrow bijection;
disjoint center/old-partner repair classification;
raw old-partner-repair mesh transport;
balanced double-fixed repair fold;
periodic disjoint center-repair balance;
abstract marker/exit/old-partner cube identity.        (8.1)
```

The exact remaining local packet is smaller than the original arbitrary
span-three mismatch but nonempty:

```text
the E cap V wall-exit/old-partner pair edge (7.2),
coupled to the extra primitive-F filter edge (7.3),
with marker and collision corners retained.           (8.2)
```

This is the correct bounded target for the next fixed-F wave.  It may be a
specialization of the genuine nonfixed lollipop/tube component, but no such
identification is proved here.

## Proposed ledger changes

- Do not promote root-provenance uniqueness, strict `F_sus` balance, repair
  exhaustion, or marker-compactified fixed-F closure.
- Retain the raw interlocked-strip identities, the double-fixed theorem, and
  the unaffected repair statements at their actual proved scope.
- Replace the fixed-F gate by the explicit coupled edge packet (8.2).
