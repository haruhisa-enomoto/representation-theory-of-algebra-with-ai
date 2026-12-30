Date: 2026-07-14T14:17:52+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: fixed-bounce current; global occurrence-to-five-set assembly

# Primitive `F_sus` subdividers are periodic, and the full packet balances

## 1. Outcome

The genuine primitive `F_sus` packet has no satellite-wall or collision
endpoint.  More precisely, in a Q primitive suspended fixed bounce

```text
D={P,z,a,c,v},
P->z->a,       a<->c<->v,
tau(c)=c,      tau(v)=a,
z-/->c,v,
```

the subdivider `z` lies on a nontrivial two-sided `tau`-cycle.  In
particular it is neither projective nor injective.  Its cycle is disjoint
from the fixed center, the periodic partner orbit, and the projective-to-
injective wall through `P`.

The load-bearing reason is the corrected periodic-feeder theorem in
`2026-07-14-131539-codex-periodic-feeder-hypothesis-and-fsus-status-correction.md`.
Two mesh rotations propagate `z->a` to

```text
tau(z)->tau(a).
```

If the forward `tau`-orbit of `z` met a projective, that projective would
feed the nontrivial periodic partner orbit of the fixed vertex `c`, which is
impossible.  Finiteness and injectivity of `tau` then put `z` on a cycle;
this also supplies the missing reverse-wall argument and excludes an
injective endpoint.

Consequently every genuine primitive `F_sus` occurrence belongs to the
cyclic satellite sector of the strict rise/fall theorem.  The only case
excluded there which can still occur is a projective-injective **base** wall
`P=I`.  The same cyclic calculation works for that case after retaining the
common filter `P-/->c` (equivalently `c-/->P`).

Thus the complete Q and S primitive `F_sus` counts agree, including all
wall and equality specializations.  Moreover a primitive birth has a unique
role labeling, so the occurrence equality is already an equality of
hookless killed five-sets, each with `H_0` weight one.  There is no remaining
`F_sus`-specific global multiplicity interface.  The inherited-packet
assembly and universal corank five remain open.

## 2. The partner orbit is genuinely periodic

The vertices `a,v,c` are distinct and

```text
a=tau(v),       a<->c<->v,       tau(c)=c.            (2.1)
```

Hence `a` lies in the image of `tau` and is noninjective.  It cannot be
projective: a projective on the 2-cycle `a<->c` would be injective by the
strict-wall theorem.  Therefore `tau(a)` is defined.  Also

```text
tau(a)!=a,                                             (2.2)
```

because otherwise `tau(a)=a=tau(v)` and injectivity would give `a=v`.

Mesh rotation around the fixed center keeps every translate of `a` a
2-cycle partner of `c`.  The corrected argument in the 13:15 note shows
that this orbit has neither projective nor injective endpoint; finiteness
makes it periodic.  Write it as

```text
tau(x_i)=x_(i+1)       (i modulo r),
a=x_i,                 v=x_(i-1),       r>=2.         (2.3)
```

Thus every `x_i` satisfies the exact hypotheses of the corrected
periodic-feeder theorem: it is in `im(tau)`, its translate is defined, and
it is not fixed.

## 3. Two rotations force the subdivider onto a cycle

Put

```text
z_0=z,       a_0=a.
```

As long as `z_k` is nonprojective, define

```text
z_(k+1)=tau(z_k),       a_(k+1)=tau(a_k).             (3.1)
```

The propagation of the displayed arrow uses two mesh incidences, not one.
From

```text
z_k->a_k
```

and nonprojectivity of `a_k`, the mesh ending at `a_k` gives

```text
a_(k+1)->z_k.                                         (3.2)
```

If `z_k` is nonprojective, the mesh ending at `z_k` then gives

```text
z_(k+1)->a_(k+1).                                     (3.3)
```

Suppose that `z_N` is the first projective reached by this forward orbit.
Equations (3.2)--(3.3), including the last rotation from `z_(N-1)`, give

```text
z_N->a_N.                                             (3.4)
```

But `a_N` is a nonfixed member of the periodic 2-cycle-partner orbit of
`c`, lies in `im(tau)`, and has defined translate.  Thus (3.4) is exactly a
projective feeder forbidden by the corrected theorem.  This contradiction
shows that every `z_k` is nonprojective and every forward translate exists.

The AR quiver is finite, so

```text
tau^i(z)=tau^j(z)
```

for some `0<=i<j`.  Every intermediate translate is defined, and `tau` is
injective on the nonprojective indecomposables.  Cancelling `tau` exactly
`i` times gives

```text
z=tau^(j-i)(z).                                       (3.5)
```

Therefore `z` itself, rather than merely a later translate, lies on a
`tau`-cycle.  The preceding member of that cycle is a `tau`-preimage of
`z`; hence `z` is noninjective.  This is the separate reverse-wall
argument: a Q primitive subdivider cannot be an injective nonprojective
satellite endpoint.

The same proof applies to every member of the subdivider orbit.  Arrow
reversal gives the S statement.  A projective subdivider, including a
projective-injective one, was already excluded directly by the same feeder
theorem because it itself points to `a`.

## 4. Collision and equality audit

Let `Z` denote the `tau`-cycle of `z` and `X` the partner cycle (2.3).
Every equality state excluded from the strict rise/fall theorem is now
forced absent.

### 4.1 Fixed center

If a member of `Z` equalled `c`, injectivity of powers of `tau` and
`tau(c)=c` would give `z=c`.  This contradicts distinctness in the
five-set.  Thus

```text
Z cap {c}=empty.                                      (4.1)
```

### 4.2 Partner rail

If one member of `Z` equalled one member of `X`, the two finite `tau`-
cycles would coincide.  Mesh rotation around the fixed center gives

```text
x_j<->c
```

for every `j`.  Hence the original `z` would satisfy `z->c` and `c->z`,
contrary to the primitive center filter.  Therefore

```text
Z cap X=empty.                                        (4.2)
```

This removes not only the displayed collisions `z=a,v`, but also every
same-partner-orbit fifth occurrence which the earlier equality table had to
retain conditionally.

### 4.3 Base wall

Let

```text
W_0=P,...,W_m=I,       tau(W_k)=W_(k-1)               (4.3)
```

be the base wall chain.  A member of a periodic `tau`-orbit cannot equal a
`W_k`, since its forward iterates remain nonprojective whereas `W_k`
reaches the projective `P` after `k` steps.  Thus

```text
Z cap {W_0,...,W_m}=empty.                            (4.4)
```

In particular the equality rows `z=P,I` never occur for a genuine
primitive suspended bounce.

### 4.4 Fixed satellite

The cycle `Z` cannot have period one in a primitive occurrence.  If
`tau(z)=z`, the two rotations (3.2)--(3.3) propagate `z->x_i` to
`z->x_(i+1)` around the whole partner cycle.  In particular `z->v`,
contrary to the rise condition.  Hence

```text
period(Z)>=2.                                         (4.5)
```

The optional arrow `v->z` remains harmless.  It is outgoing from the
vertices whose predecessor sets define the dying word, and the old partner
is absent from the unique good face.  The strict rise/fall proof correctly
does not weight by this bit.

Together, (4.1)--(4.5) prove that every genuine primitive occurrence is
nonmarker, nonfixed, and collision-free on a cyclic satellite component.

## 5. The projective-injective base wall

When `m>=1`, the projective `P` is noninjective.  A contact `P->c` would,
because `c` is fixed, also give `c->P`; the strict-wall 2-cycle theorem would
make `P` injective.  Thus the strict proof automatically has

```text
P-/->c.                                               (5.1)
```

The remaining case is

```text
m=0,       P=I.                                       (5.2)
```

Here a 2-cycle `P<->c` is no longer forbidden.  It is not an additional
primitive endpoint: it repairs both sides.  Indeed, if `P->c`, fixedness of
`c` gives `c->P`, and the Q factor ladder starting at `v` is

```text
v, c, v+P, ... ,                                      (5.3)
```

so it reaches the projective wall instead of dying.  Dually the S ladder
reaches the same injective `I=P`.  Thus both primitive indicators carry the
common filter

```text
beta=1-[P->c]=1-[c->P].                               (5.4)

The other apparent primitive-face filter remains automatic.  If `P->v`,
mesh incidence gives `a->P`, and

```text
P->z->a->P
```

is an oriented triangle.  The standard sectional-cycle test forces
`tau(z)=a` or `tau(a)=P`.  The first gives `z=v` by injectivity; the second
makes the projective-injective `P` lie in `im(tau)`, hence noninjective.
Both are impossible.  Therefore

```text
P-/->v                                                (5.5)
```

also when `P=I`.  The direct chord `P->a` is excluded by the transitive
triangle `P->z->a`.

No other step in the strict primitive-face proof uses noninjectivity of the
base wall.  With the common factor (5.4), the Q and S rise/fall descriptions
therefore remain exact for `m=0`.

## 6. Completed cyclic rise/fall count

Let the subdivider cycle have period `d` and retain the partner period `r`.
Index both cyclically by

```text
tau(z_t)=z_(t+1),       tau(x_i)=x_(i+1).
```

Put

```text
e_t=[P->z_t],       g_t=[z_t->I],
h_(t,i)=[z_t->x_i], k_(t,i)=[x_i->z_t],
rho_t=1-[z_t->c].                                    (6.1)
```

Mesh incidence gives the exact relations

```text
h_(t,i)=h_(t+1,i+1),
k_(t,i)=h_(t+1,i),
e_t=g_(t-m+1).                                        (6.2)
```

For `m>=1`, the last identity is obtained by the successive two-mesh
diamonds along (4.3).  For `m=0`, it is the single mesh identity

```text
P->z_t  iff  z_(t+1)->P,
```

so it reads `e_t=g_(t+1)`, exactly the same formula.  All indices exist
because `Z` is cyclic.  Fixedness of `c` makes `rho_t` constant on `Z`.

For a fixed `t`, the Q primitive births are exactly the rises

```text
(1-h_(t,i-1))h_(t,i).                                (6.3)

Put

```text
s=t-m+1.
```

The S primitive births at `s` are exactly the falls

```text
k_(s,j)(1-k_(s,j+1)).                                (6.4)

By (6.2),

```text
k_(s,j)=h_(s+1,j)=h_(t,j+m-2),                       (6.5)

so the S word is a cyclic shift of the Q word.  A cyclic binary word has
the same number of rises and falls.  Multiplying by the matching factors

```text
e_t=g_s,       rho_t=rho_s,       beta_Q=beta_S       (6.6)

therefore proves equality componentwise.  Explicitly,

```text
beta sum_t e_t rho_t sum_i (1-h_(t,i-1))h_(t,i)
=
beta sum_s g_s rho_s sum_j k_(s,j)(1-k_(s,j+1)).      (6.7)
```

This includes `m=0`, every relative period, and every possible contact word.
There is no satellite-wall truncation because Section 3 proved that the
satellite coordinate is cyclic.

## 7. Occurrence count equals set count

I independently rechecked the uniqueness input from
`2026-07-14-100321-codex-corank5-primitive-birth-classification.md`.
For a rooted killed five-set with no rooted killed four-face, accessibility
of rooted sets and union-closure of good deleted sets give exactly one
rooted four-face `G`.  Its omitted vertex `v` is therefore intrinsic.

In the `F_sus` row the remaining roles are then forced:

```text
c is the unique predecessor of v in D,
a=tau(v),
P is the unique projective of D,
z is the remaining vertex.                            (7.1)
```

Thus one primitive Q set gives exactly one decorated Q rise occurrence.
The dual statement gives exactly one decorated S fall occurrence.  This
also handles partner period two: although the set contains both partner
vertices, only the orientation with `z->a` and `z-/->v` is a rise.

The full `F_sus` support is hookless and contributes

```text
H_0(D)=1.                                             (7.2)

Its unique rooted four-face is good, so there is no inherited killed-face
multiplicity and no face/edge/corner allocation to perform.  Equation
(6.7) is consequently already equality of the primitive `F_sus` summands
in the Q and S killed-five-set counts, not merely equality of an
overcounting occurrence statistic.

## 8. Corrected endpoint status

The complete endpoint table is now

| proposed endpoint | actual status |
|---|---|
| Q subdivider projective, including projective-injective | impossible by the corrected projective-feeder theorem |
| Q subdivider injective but nonprojective | impossible because Section 3 puts it on a two-sided `tau`-cycle |
| dual S projective/noninjective endpoint | impossible by reversal of the same cycle theorem |
| later projective or injective satellite wall | impossible; the entire subdivider orbit is periodic |
| `z=P,I,c,x_j` or another wall/partner equality | impossible by (4.1)--(4.4) |
| fixed satellite cycle | has no rise and hence no primitive packet |
| projective-injective base wall `P=I` | balanced by (6.7), with common repair filter (5.4) |

No genuine `F_sus` endpoint remains open.  What remains open in the
corank-five campaign is the inherited nonfixed wall current and its global
occurrence-to-set assembly; this note removes the primitive fixed-bounce
birth from that interface but does not solve the other packets.

## Proposed ledger changes

- Strengthen the strict `F_sus` row: every genuine primitive subdivider
  lies on a nontrivial `tau`-cycle, so all satellite wall, marker, and
  equality endpoints are absent.
- Extend the cyclic rise/fall theorem to the projective-injective base wall
  `P=I` using the common center-repair filter `1-[P->c]`.
- Record the complete primitive `F_sus` Q/S equality at set level: the role
  labeling is unique and each support contributes one `H_0` unit.
- Remove `F_sus` wall endpoints and its primitive global-assembly interface
  from the live gate.  Keep the inherited-packet signed assembly and
  universal corank five open.
