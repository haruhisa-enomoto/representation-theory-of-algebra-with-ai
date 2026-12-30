Date: 2026-07-14T13:15:39+09:00
Agent: codex
Type: correction
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: fixed-bounce current; factor-tau ladder death geometry

# Correction: the feeder theorem needs a two-sided tau-orbit hypothesis

## 1. Audit verdict

The application in
`2026-07-14-130724-codex-ordinary-fixed-bounce-periodic-feeder-exclusion.md`
is correct: an ordinary fixed bounce cannot occur in an actual
representation-finite AR quiver over an algebraically closed field.
Consequently the ordered two-wall correlation attached to ordinary fixed-F
faces has empty actual-AR support.

The standalone theorem in its Section 2 is nevertheless stated too broadly.
From

```text
tau u=u,       u<->x,       P->x with P projective
```

one cannot call the partner orbit periodic unless `x` is first known to lie
in the image of `tau` (equivalently here, to lie on a two-sided tau-orbit).
The strict-wall theorem says that a projective in a 2-cycle is injective; it
does not exclude a projective-injective endpoint.  Thus it does not by itself
turn an arbitrary 2-cycle partner into an internal translate.  The sentence
"a translate in the image of `tau` is noninjective" applies to successive
translates, but not to an initial partner for which image membership has not
been established.

This is a hypothesis correction, not a counterexample to the ordinary-F
conclusion.  That application has the missing image hypothesis literally:
its active partner is `a=tau v`.

## 2. Exact safe periodic-feeder theorem

Let `u` be tau-fixed and let `x` be a distinct 2-cycle partner,

```text
tau u=u,       u<->x.
```

Assume

```text
x in im(tau),       tau x is defined,       tau x != x,              (2.1)
```

and suppose that a projective `P` has an arrow `P->x`.  Then this fragment
is not AR-realizable.

Here is the periodicity step with every wall hypothesis explicit.  Since
`x in im(tau)`, it is noninjective.  If it were projective, the strict-wall
2-cycle theorem would make it injective, a contradiction.  Hence `x` is
nonprojective and its forward translate is defined.  Mesh rotation keeps
each forward translate a 2-cycle partner of `u`.  Every such translate lies
in `im(tau)`, so it is noninjective; if it were projective, strict-wall would
again make it injective.  Thus the forward orbit cannot end at a projective.

For the reverse direction write `x=tau x_{-1}`.  The vertex `x_{-1}` is
nonprojective and is again a 2-cycle partner of `u`.  If it were injective,
the dual strict-wall theorem would make it projective, a contradiction.
Thus it is noninjective and has a tau-preimage.  Iteration excludes an
injective endpoint in the reverse direction.  Finiteness now makes the
partner orbit periodic.  The last clause of (2.1) makes its period `r>=2`.

For `r>=3`, cyclically label `tau x_i=x_(i+1)` and `P->x_1`.  With
`U=ell(u)` and `X_i=ell(x_i)`, the mesh at `x_1`, mesh rotation to the
projective radical, and the projective defect give

```text
X_1+X_2 >= U+ell(P) >= U+1+X_2,
```

so `X_1>=U+1`.  The mesh at `x_(r-1)` gives
`X_(r-1)+X_0>=U`, while the fixed mesh contains all partner occurrences:

```text
2U >= sum_i X_i
   >= X_(r-1)+X_0+X_1
   >= 2U+1.
```

This is exactly the proved R9 argument, with the three used orbit members
distinct.  For `r=2`, the projective feeder is exactly R11.  Its alternating
wall reduction and depth-one four-sequence proof, with all multiplicities
and extra middles retained, are in
`2026-07-12-2156-codex-period2-depthone-exclusion.md` and the independent
audit
`2026-07-12-2212-codex-period2-depthone-independent-audit.md`.

One may replace the first two clauses of (2.1) by "`x` is nonprojective":
if such an `x` were injective, the dual strict-wall theorem would also make
it projective, so `x` is noninjective and hence belongs to `im(tau)`.
The condition `tau x!=x` must still be retained; R9/R11 concern nontrivial
partner orbits, not a second tau-fixed vertex.

## 3. Why the ordinary fixed-bounce application passes

In an ordinary fixed-bounce core

```text
C={P,c,a,v},
P projective,       P->a,
a<->c<->v,          tau c=c,       tau v=a,
P-/->v,
```

the vertices are distinct and `a=tau v`, so `a in im(tau)`.  Hence `a` is
noninjective.  If it were projective, strict-wall applied to `a<->c` would
make it injective; therefore `a` is nonprojective and `tau a` is defined.
Moreover `tau a!=a`: otherwise

```text
tau a=a=tau v
```

and tau-injectivity gives `a=v`.

Thus `a` satisfies the corrected theorem (2.1), and the arrow `P->a` is
impossible.  This proves the ordinary Q fixed-bounce exclusion.  Arrow
reversal proves the ordinary S exclusion.

Equivalently, on every genuine nontrivial periodic partner orbit of a fixed
center, every projective contact word

```text
f_i=[P->x_i]
```

is identically zero.  Hence both two-wall correlations in the 12:48
checkpoint vanish before any occurrence quotient.  The five-state marker
table remains a valid conditional role table but has no ordinary actual-AR
fixed-F base on which to occur.

The same corrected theorem excludes a projective subdivider `z` in

```text
P->z->a,       a<->c<->v,       tau c=c, tau v=a:
```

the arrow `z->a` is itself a projective feeder of the nontrivial periodic
partner orbit.  Thus this marker degeneration is not merely nonprimitive;
it is unrealizable.

## 4. Exact status of primitive F_sus

The feeder theorem does **not** remove a genuine primitive `F_sus` birth.
Its root path is

```text
P->z->a,       P-/->a,
```

and the primitive-birth theorem already makes `P` the only projective in
the five-set, so the subdivider `z` is nonprojective.  There is therefore no
projective feeder of `a`.

The strict nonmarker, collision-free `F_sus` current is not a new live
problem.  It is already balanced by the cyclic rise/fall theorem in
`2026-07-14-114244-codex-fsus-cyclic-rise-fall-interior-balance.md`, read
through the bypass withdrawal and the corrected primitive-face proof in
`2026-07-14-115552-codex-fixed-f-overlap-ascent-and-fsus-filter-repair.md`
and Section 4 of
`2026-07-14-121218-codex-fixed-f-cubical-realization-gap.md`.  Those notes
prove that Q primitive births are rises of the partner-contact word and the
aligned S births are falls of a cyclic shift, with the center filter
transported.

What is not supplied by the periodic-feeder theorem is a new proof of every
endpoint specialization excluded by that strict theorem.  In particular,
the recorded strict proof sets aside projective-injective base-wall and
satellite-wall endpoints.  Labelled collision and center-contact states may
still occur in the larger inherited fixed-F transition complex, but they
are not genuine primitive five-set `F_sus` births: the five vertices of a
primitive birth are distinct, its displayed predecessor data exclude the
center contact, and its subdivider is nonprojective.

Accordingly the safe status is:

```text
ordinary fixed-F current:                         empty actual-AR support;
projective F_sus subdivider:                      impossible;
strict primitive nonmarker F_sus rise/fall:       already proved balanced;
remaining F_sus work:                             only genuine wall-endpoint
                                                  specializations and its
                                                  interface with the global
                                                  signed assembly.
```

Universal corank five remains open.

## Proposed ledger changes

- Record ordinary fixed-bounce nonrealizability using the corrected
  periodic-feeder theorem with `x in im(tau)` and `tau x!=x`; do not state
  it for an arbitrary 2-cycle partner.
- Remove ordered two-wall ordinary-F phase transport from the live gate:
  both correlations have empty actual-AR support.
- Record a projective `F_sus` subdivider as unrealizable, not merely lifted
  F.
- Preserve the already proved strict primitive `F_sus` rise/fall current;
  do not list that interior theorem as open.  Keep only its genuine wall
  endpoints/global signed-assembly interface at open status.
