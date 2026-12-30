Date: 2026-07-14T11:55:52+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: fixed-bounce current; factor-tau ladder death geometry

# Repair after the bypass correction: the overlap is a wall ascent

## 1. Result

The nonsectional-bypass correction exposed two precise gaps in the fixed-F
current:

1. a nonprojective fifth vertex could be both a wall exit and an old-partner
   exit for an ordinary F core;
2. the local suspended-F display appeared to require an additional
   primitive-face filter excluding an arrow from the wall directly to the
   old partner.

Both gaps can be resolved without misusing the bypass theorem.  The correct
input is absence of a **sectional oriented cycle**.

- Every strict nonprojective wall/old-partner overlap is forced to be the
  second wall vertex `X_2`.  It is the endpoint of the wall-ascent strip and
  reflects bijectively to the dual overlap at `X_(m-2)`.
- The extra direct-wall arrow in the suspended-F display is impossible: its
  mesh creates an oriented triangle whose only two possible failures of
  sectionality lead respectively to a vertex collision or to a projective
  which is simultaneously injective and noninjective.

Thus the raw interlocked and strict `F_sus` interior theorems can be used
after replacing the false nonsectional-bypass exclusions by the arguments
below.  Geometric uniqueness of root provenance remains false: the overlap
exists, but it is now classified and balanced.

The projective-marker triple `M cap E cap V` and labelled equality corners
remain part of the marker cube and are not claimed to vanish here.

## 2. Ordinary-F wall/old-partner overlap

Fix an ordinary Q fixed-bounce core

```text
C={P,a,c,v},
P->a, a<->c<->v,
tau c=c, tau v=a.                                     (2.1)
```

Let `z` be a distinct nonprojective fifth vertex satisfying

```text
P->z,       v->z,       z-/->c,       z-/->v.         (2.2)
```

Write

```text
z_1=tau z.                                             (2.3)
```

Mesh incidence applied to the two arrows into `z` and to `v->z` gives

```text
z_1->P,
z_1->v,
a->z_1.                                                (2.4)
```

Hence there is an oriented triangle

```text
P->a->z_1->P.                                         (2.5)
```

The length-two path `a->z_1->P` is sectional because `P` is projective and
`tau P` is undefined.  If both other length-two paths were sectional, (2.5)
would be a sectional oriented cycle, impossible in an actual
representation-finite AR quiver.  Therefore

```text
tau z_1=P       or       tau a=z_1.                   (2.6)
```

The second alternative is a collision.  Since `tau z=z_1`, injectivity of
`tau` would give `z=a`, contrary to the fifth-vertex hypothesis.  Thus

```text
tau^2 z=P.                                             (2.7)
```

Let

```text
X_0=P,...,X_m=I,       tau X_k=X_(k-1)                (2.8)
```

be the wall chain determined by the occurrence component.  Injectivity of
`tau` and (2.7) give

```text
z_1=X_1,       z=X_2.                                 (2.9)
```

In particular the overlap exists only for `m>=2`.  The arrows in (2.2) and
(2.4) include

```text
X_1->P,       P->X_2,                                 (2.10)
```

the initial ascent and skip arrows, and

```text
a->X_1->v,       v->X_2,                              (2.11)
```

the alternative interlocked mesh row.

## 3. Reflection gives the dual overlap

Mesh rotation propagates (2.10) along the entire wall chain:

```text
X_k->X_(k-1)               (1<=k<=m),
X_(k-1)->X_(k+1)           (1<=k<m).                  (3.1)
```

The ordinary fixed-center bridge propagates (2.11) as

```text
x_(i-k+1)->X_k->x_(i-k).                              (3.2)
```

For the aligned S core put

```text
j=i-m+1,
a*=x_j,       v*=x_(j+1)=x_(i-m+2).                  (3.3)
```

At `k=m-2`, equations (3.1)--(3.2) give

```text
X_(m-2)->I,
X_(m-2)->v*.                                          (3.4)
```

Thus `X_(m-2)` is exactly the dual simultaneous wall exit and old-partner
exit.  Reversing the argument starts from any strict S overlap and recovers
`X_2`; hence

```text
X_2  <->  X_(m-2)                                     (3.5)
```

is a bijection on decorated overlap occurrences.

For `m=2`, (3.5) pairs the Q vertex `I` with the S vertex `P`; for `m=3`
the two vertices are `X_2,X_1`; for `m=4` the occurrence is reflection-
fixed.  These are legitimate endpoint specializations, not missing short
cases.  A reverse old-partner edge would force `X_2` fixed, contrary to
`tau X_2=X_1`, so the strict safety filter is preserved.  The center blocker
is excluded by the transitive triangle `v->X_2->c` with chord `v->c`.

This classifies and balances the nonmarker `E cap V` edge.  It does not say
that `E cap V` is empty.

## 4. The apparent extra primitive-F filter

Now consider the local Q suspended-F display

```text
D={P,z,a,c,v},
P->z->a,       a<->c<->v,
tau c=c,       tau v=a,
z-/->c,        z-/->v.                                (4.1)
```

The direct chord `P->a` is excluded by the transitive triangle
`P->z->a`.  The bypass correction left open the possibility

```text
P->v.                                                  (4.2)
```

Assume (4.2).  Meshing it across `tau v=a` gives

```text
a->P.                                                  (4.3)
```

Together with (4.1), this creates the oriented triangle

```text
P->z->a->P.                                           (4.4)
```

As before, the length-two path ending at the projective `P` is sectional.
Absence of a sectional oriented cycle forces

```text
tau z=a       or       tau a=P.                       (4.5)
```

In the first alternative, `tau z=tau v`; injectivity gives `z=v`, a
forbidden collision.  In the second alternative, the arrow `c->a` meshes to

```text
P->c.                                                  (4.6)
```

Since `c` is fixed, (4.6) also gives `c->P`; hence `P<->c`.  A projective
on a 2-cycle is injective.  But `P=tau a` lies in the image of `tau` and is
therefore noninjective.  This contradiction excludes (4.2).

Consequently the conditions used in the strict suspended-F note really do
give the unique rooted face: the missing direct-wall-to-old-partner filter is
automatic, but for the oriented-cycle reason above, not because of a
nonsectional bypass.  The strict `F_sus` cyclic rise/fall balance from
`2026-07-14-114244-codex-fsus-cyclic-rise-fall-interior-balance.md` is
therefore restored after replacing its invalid paragraph by this section.

The dual proof is obtained by reversing arrows and exchanging projective and
injective walls.

## 5. Corrected fixed-F state

After the bypass correction and this repair, the following are proved.

```text
raw old-partner A/B strip and Q/S bijection;
nonmarker E cap V edge = reflected wall-ascent packet;
R_v = next interlocked mesh, with E overlap retained;
R_c = periodic center-repair component;
fixed reverse edge = balanced double-F repair;
strict F_sus = cyclic rise/fall component.             (5.1)
```

What remains before reasserting marker-compactified fixed-F closure is the
literal cube-corner audit for:

```text
projective/injective marker intersections with E and V,
the triple M cap E cap V,
and equality folds z=P,I,c,x_r.                        (5.2)
```

The abstract cube law predicts their signs, but this note does not repeat
the endpoint table or promote the withdrawn equation `Phi_F=0`.

## Proposed ledger changes

- Add the actual-AR overlap classification (2.7)--(3.5): every strict
  ordinary-F wall/old-partner overlap is the second wall-ascent vertex and
  balances by reflection.
- Restore the strict `F_sus` rise/fall theorem using the oriented-cycle proof
  in Section 4, not the invalid bypass argument.
- Keep only the marker triple/equality-corner compactification in (5.2) open
  for the fixed-F component.
