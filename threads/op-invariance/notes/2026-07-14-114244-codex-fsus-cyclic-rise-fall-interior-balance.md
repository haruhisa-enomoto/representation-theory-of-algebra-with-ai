Date: 2026-07-14T11:42:44+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: factor-tau ladder death geometry; fixed-bounce current

# Suspended fixed bounces balance by a second cyclic rise/fall law

## 1. Result

This note closes the strict nonmarker, collision-free interior of the
subdivided-wall `F_sus` boundary.  For one fixed center, periodic partner
orbit, wall-contact orbit, and satellite occurrence, Q-side primitive
`F_sus` births are the rises of a cyclic partner-contact word.  The aligned
S-side births are the falls of a cyclic shift of the same word.  The
fixed-center repair filter is constant along the relevant satellite orbit,
so it does not disturb the equality.

The optional old-partner arrow into the subdividing vertex is genuinely
unrestricted but does not change the dying predecessor sets or the primitive
face condition.  It therefore needs no extra scalar correction in this
interior count.

Together with the interlocked-strip and double-fixed-repair theorems, this
removes every strict fixed-F interior packet.  What remains in the fixed
sector consists only of satellite walls/markers and labelled collisions with
the wall, center, or partner rail.  Their finite corner identity is not
proved here.

## 2. Occurrence coordinates

Fix a `tau`-fixed center `c`, a periodic nonfixed partner orbit, and a wall
chain:

```text
tau c=c,
tau x_i=x_(i+1)                     (i modulo r),
X_0=P,...,X_m=I,  tau X_k=X_(k-1).                    (2.1)
```

Let `(z_t)` be a satellite occurrence chain or cycle, indexed by

```text
tau z_t=z_(t+1)                                       (2.2)
```

when defined.  Put

```text
e_t=[P->z_t],
g_t=[z_t->I],
h_(t,i)=[z_t->x_i],
k_(t,i)=[x_i->z_t].                                   (2.3)
```

All brackets count decorated arrow occurrences.  Mesh rotation gives

```text
h_(t,i)=h_(t+1,i+1),
k_(t,i)=h_(t+1,i).                                    (2.4)
```

Transport through the wall chain gives

```text
e_t=g_(t-m+1).                                        (2.5)
```

These equations remain valid with repeated underlying vertices because the
indices label occurrences.

## 3. Q primitive births are rises

Assume first that all five underlying vertices below are distinct, `z_t` is
nonprojective, `P` is a strict noninjective wall vertex, and there is no
fixed/fold contact between `z_t` and `c` or the partner orbit.  For an index
`i`, put

```text
a=x_i,       v=x_(i-1),
D_Q(t,i)={P,z_t,a,c,v}.                               (3.1)
```

Suppose

```text
e_t=1,
h_(t,i-1)=0,       h_(t,i)=1,
z_t-/->c.                                             (3.2)
```

Then the induced display is

```text
P->z_t->a,       a<->c<->v,
tau v=a,         tau c=c,
N^-_(D_Q)(v)={c},
N^-_(D_Q)(c)={a,v}.                                   (3.3)
```

The direct arrow `P->a` is excluded by the transitive triangle
`P->z_t->a`.  The arrow `P->v` would have the nonsectional bypass

```text
P->z_t->a->c->v,                                     (3.4)
```

whose last three vertices fail sectionality because `tau v=a`.  The arrow
`P->c` would put the strict noninjective projective `P` on a 2-cycle with
the fixed center `c`, impossible by the strict-wall lemma.  Mesh incidence
also identifies `c->z_t` with `z_t->c`, so the last exclusion in (3.2) is
two-sided.

The only rooted four-face is

```text
G=D_Q(t,i)-{v}={P,z_t,a,c}.                            (3.5)
```

Indeed, removing `c`, `a`, or `z_t` disconnects one of the nonprojective
vertices from `P`, using (3.2)--(3.4); removing `P` leaves no projective
root.  The face `G` is good.  Its relevant predecessor data are

```text
theta_G z_t=P,
theta_G a=z_t+c,
theta_G c=a,       tau_G c=c.                          (3.6)
```

Thus the ladders from `z_t`, `a`, and `c` reach `P`; explicitly the ladder
from `c` begins

```text
c,a,z_t,P.                                             (3.7)
```

Possible translates of `a` do not remove the displayed `P` term; an
internal translate which could do so would force one of the already excluded
contacts in (3.2)--(3.4).

Consequently (3.3) is precisely a primitive `F_sus` birth, with ladder
`v,c,v,0`.  Conversely, every strict Q primitive `F_sus` occurrence has
the form (3.1)--(3.2).  Therefore, for fixed `t` with `e_t=1` and fixed
center filter, Q births are exactly the cyclic rises

```text
h_(t,i-1)=0, h_(t,i)=1.                               (3.8)
```

An arrow `v->z_t` is allowed.  It is outgoing from the two vertices whose
predecessor sets occur in (3.3), and `v` is absent from the good face `G`;
hence it changes neither the dying ladder nor the primitive-face check.

## 4. S primitive births are shifted falls

Put

```text
s=t-m+1.                                              (4.1)
```

By (2.5), `e_t=1` gives `g_s=1`.  In the original orientation, an S-side
primitive suspended fixed bounce has the dual subdivided wall path

```text
x_j->z_s->I                                           (4.2)
```

and the next partner must not point into `z_s`.  Hence its two partner
conditions are

```text
k_(s,j)=1,       k_(s,j+1)=0.                         (4.3)
```

They are the falls of the cyclic word `i |-> k_(s,i)`.  By (2.4),

```text
k_(s,j)=h_(s+1,j),
h_(s+1,j)=h_(t,j+m-2).                                (4.4)
```

Thus (4.3) counts falls in a cyclic shift of the Q word
`i |-> h_(t,i)`.

The dual of the argument in Section 3 proves that every strict occurrence
satisfying (4.2)--(4.3) is a primitive S-side `F_sus` birth and that every
such birth occurs this way.

## 5. The center filter transports

Let

```text
r_t=1-[z_t->c].                                       (5.1)
```

Since `c` is fixed, mesh rotation gives

```text
[z_t->c]=[c->z_t]=[z_(t+1)->c]                        (5.2)
```

at every interior satellite position.  Therefore `r_t=r_s` whenever the
satellite segment from `t` to `s` avoids a wall.  This is exactly the strict
interior hypothesis.  The same filter multiplies both cyclic words.

For any cyclic binary word, the number of rises equals the number of falls.
Equations (3.8), (4.3)--(4.4), and (5.2) consequently give

```text
# Q strict F_sus(t,c,partner,wall)
 =
# S strict F_sus(s,c,partner,wall).                    (5.3)
```

This is componentwise in the fixed center, satellite wall-contact
occurrence, periodic partner orbit, and wall chain.  It is strictly weaker
than the global corank-five identity.

## 6. Periods, optional arrows, and boundaries

Partner periods two and three require no separate table: (3.8) and (4.3)
are identities of decorated cyclic words.  A constant word has no packet;
every nonconstant word has equal rise and fall counts.

The optional contact `v->z_t` can vary with `i`.  It does not enter either
indicator in (3.8), because both values correspond to the same primitive
birth.  There is therefore no need to assume that this optional bit is
preserved by a chosen rise-to-fall matching.

The proof excludes exactly the following boundary cases.

1. `z_t` or `z_s` reaches a projective/injective satellite wall, producing a
   marker face rather than an interior occurrence.
2. A wall vertex is projective-injective, so the strict-wall exclusion of a
   center contact needs its separate fixed-wall corner.
3. `z_t` coincides with `c`, a partner occurrence, or another displayed
   vertex; the five-set collision factor becomes a labelled cube edge or
   corner.
4. The center-contact run in (5.2) ends at the satellite wall; this is the
   corresponding repair/marker corner.

There is no remaining strict `F_sus` interior defect.

## 7. Consequence

The fixed-bounce package now has three proved interior pieces:

```text
old-partner persistence: interlocked-strip bijection;
fixed reverse edge: balanced double-F repair;
subdivided wall: F_sus cyclic rise/fall balance.       (7.1)
```

The fixed-sector gate has therefore been reduced to a finite
wall/marker/collision identity.  The genuine nonfixed long lollipop remains
the three-step collision endpoint of the same interlocked occurrence engine,
but it is not one of the fixed packets in (7.1).

## Proposed ledger changes

- Add the strict `F_sus` component balance (5.3): Q primitive suspended
  fixed bounces are rises of `h_(t,-)`, while S births are falls of a cyclic
  shift of that word; the center filter is orbit-constant.
- Record that the optional old-partner arrow does not change the primitive
  `F_sus` indicator.
- Reduce the fixed-F gate to satellite wall/marker and labelled collision
  corners.  Keep that finite endpoint identity and universal corank five
  open.
