Date: 2026-07-14T11:33:33+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: factor-tau ladder death geometry; fixed-bounce current

# The fixed reverse-edge fold is a balanced double-F repair, not the long lollipop

## 1. Outcome

The interlocked-strip theorem left a `tau`-fixed reverse-edge boundary:
starting from a fixed-bounce core, the fifth vertex `z` could satisfy both
`v->z` and `z->v`.  This note closes that boundary.

The reverse edge forces `z` to be a second fixed center.  The resulting
five-set is rooted and good, and its only rooted killed four-faces are the
two F faces obtained by deleting one fixed center.  These double-F repair
folds balance under reversal componentwise by the same cyclic rise/fall law
as the corank-four fixed-strip theorem, now applied to an unordered pair of
fixed centers.

The genuine nonfixed long lollipop found in the actual-AR controls is related
but distinct.  Its terminal four arrows are the same three-step interlocked
arrow segment with a rail collision after three rotations.  In a fixed-F
core that collision would create a forbidden transitive triangle.  Thus the
fixed and nonfixed gates share one occurrence engine but do not collapse to
one local configuration.

The satellite-wall/collision and `F_sus` endpoints remain open.

## 2. The forced double-fixed diagram

Start with the fixed-bounce core

```text
C={P,a,c,v},
P->a, a<->c, c<->v,
tau v=a, tau c=c, P-/->v,
N_C^-(v)={c}, N_C^-(c)={a,v}.                         (2.1)
```

The chord `v->P` is optional.  Adjoin a distinct vertex `z` and assume

```text
v->z,       z->v.                                     (2.2)
```

Since `v` is not fixed, the fixed-member lemma for AR 2-cycles gives

```text
tau z=z.                                               (2.3)
```

Mesh incidence now forces

```text
a->z,       z->a.                                     (2.4)
```

Indeed, `z->v` and `tau v=a` give `a->z`; because `z` is fixed, every
incoming arrow at `z` is paired with the reverse outgoing arrow.

There are no arrows between `c` and `z`.  The arrow `z->c` would give the
transitive triangle `v->z->c` with chord `v->c`, while `c->z` would give
`a->c->z` with chord `a->z`.  Likewise `P->z` is excluded by
`P->a->z`, and `z->P` by `z->P->a` with chord `z->a`.  The exact internal
predecessor sets are therefore

```text
N_D^-(a)={P,c,z},
N_D^-(c)={a,v},
N_D^-(z)={a,v},
N_D^-(v)={c,z},                                       (2.5)
```

for `D={P,a,c,z,v}`.  Thus the nonwall part is the square of 2-cycles

```text
      c
     / \
    a   v
     \ /
      z                                                  (2.6)
```

with every displayed edge bidirected, `c,z` fixed, and `tau v=a`.

## 3. The five-set is good

Let `theta_D` be the predecessor operator in `D`.  It is enough to show that
the positive factor-tau ladder from every nonprojective member reaches `P`.
The first relevant layers are as follows.

For `a`, the first layer already contains the wall:

```text
a,       P+c+z.                                       (3.1)
```

For the two fixed centers,

```text
c,       a+v,
(theta a+theta v-tau c)_+=P+c+2z;

z,       a+v,
(theta a+theta v-tau z)_+=P+2c+z.                     (3.2)
```

For `v`,

```text
v,       c+z,
(theta c+theta z-tau v)_+=a+2v,
(theta(a+2v)-tau(c+z))_+=P+2c+2z.                    (3.3)
```

All coefficients displayed are nonnegative and every ladder reaches `P`.
The optional chord `v->P` changes none of the predecessor vectors in
(2.5).  Also, whether `tau a=v` or `tau a` lies outside `D` is irrelevant,
because the wall is reached before that translate is read.  Hence `D` is
good.

Deleting `z` recovers the original fixed-bounce F face with center `c`.
Deleting `c` gives the same F face with center `z`:

```text
{P,a,z,v},       P->a, z<->a, z<->v,
tau v=a, tau z=z.                                      (3.4)
```

Both are rooted and killed.  Deleting `a` or `P` is unrooted.  Deleting `v`
leaves a rooted good face: the ladders from `c,z` reach `P` in two steps.
Thus (3.4) and its `c` analogue are exactly the two rooted killed faces.

This proves that the reverse-edge occurrence is an `L->A` double-F repair,
not an F persistence token and not a primitive birth.

## 4. Componentwise reversal balance

Fix an unordered pair `{c,z}` of distinct `tau`-fixed centers, a periodic
partner orbit

```text
tau x_i=x_(i+1),
```

and a wall chain from `P` to `I`.  If both centers are 2-cycle neighbors of
one `x_i`, mesh rotation makes both centers 2-cycle neighbors of every
member of the partner orbit.

Let

```text
f_i=[P->x_i].                                         (4.1)
```

At every cyclic rise `f_(i-1)=0,f_i=1`, the five-set

```text
{P,c,z,x_i,x_(i-1)}                                   (4.2)
```

is exactly the double-F repair above.  Conversely every Q double-F repair
determines the unordered center pair, partner orbit, wall chain, and rise.
At the injective end, the corresponding S double-F repair is indexed by the
aligned cyclic fall.  A cyclic binary word has equally many rises and falls.
Therefore Q and S double-F repairs agree for each fixed tuple

```text
({c,z}, partner orbit, wall chain).                    (4.3)
```

If repair faces are counted with center occurrence multiplicity, every
five-set in (4.2) contributes two on both sides.  If they are counted as an
unordered overlap edge, every five-set contributes one on both sides.  Thus
the balance is valid in either occurrence normalization.  The optional
chord bit does not affect goodness or the multiplicity and creates no extra
boundary.

## 5. Exact comparison with the long lollipop

The nonfixed long lollipop occurring in the actual-AR controls has vertices
`a,u,b,x,z`, arrows

```text
a->u->b->a,
b->x->u,
u->z->x,                                               (5.1)
```

and translations

```text
tau b=a, tau u=b, tau x=u, tau z=x,                    (5.2)
```

with `a` projective and `z` injective.  Its factor ladder from `b` is
`b,u,x,z,0`.

The terminal four arrows of its single interlocked sigma orbit are

```text
b->x,
u->b,
a->u,
b->a.                                                  (5.3)
```

Compare the first four arrows forced from a fixed old-partner exit:

```text
v->z_0,
z_1->v,
a->z_1,
z_2->a,       tau z_0=z_1, tau z_1=z_2.               (5.4)
```

The identification

```text
(v,z_0,z_1,z_2)=(b,x,u,b)                             (5.5)
```

turns (5.4) exactly into (5.3).  Hence the long lollipop is the
three-rotation rail-collision `z_2=v` of the same two-arrow component.

That collision cannot occur in the fixed-F sector.  It would make the last
arrow in (5.4) equal to `v->a`, while the fixed center already supplies the
path

```text
v->c->a.                                               (5.6)
```

The arrow `v->a` would be a forbidden transitive chord.  This is an
actual-AR exclusion, not a failure seen only in the control corpus.

There is also a direct invariant distinction.  The long lollipop has no
`tau`-fixed support vertex under (5.2), whereas the double-F repair has two
fixed centers and `F_sus` has one.  The long lollipop is killed, the
double-F repair is good, and `F_sus` is a primitive killed birth.  They are
three different boundary strata even though the first and third share the
interlocked sigma engine.

## 6. Consequence

The `tau`-fixed reverse-edge entry can be removed from the open fixed-F
boundary list: it is the balanced double-F repair of Sections 2--4.  The
genuine length-four nonfixed lollipop should instead be treated as the
three-step collision endpoint of the general interlocked single-hook
component.  The remaining fixed-F endpoints are satellite marker/collision
faces and the subdivided-wall `F_sus` corner.

## Proposed ledger changes

- Add the double-fixed repair theorem: a reverse old-partner edge forces a
  second fixed center; the resulting five-set is good with exactly two
  killed F faces, and these packets balance componentwise by cyclic
  rise/fall for unordered center pairs.
- Link, but do not identify, the nonfixed long lollipop with fixed-F: it is
  the three-rotation rail-collision of the same interlocked arrow component,
  and the fixed center excludes that collision by a transitive triangle.
- Reduce the open fixed-F boundary to satellite wall/collision faces and the
  `F_sus` subdivided-wall corner.  Keep their endpoint identity and universal
  corank five open.
