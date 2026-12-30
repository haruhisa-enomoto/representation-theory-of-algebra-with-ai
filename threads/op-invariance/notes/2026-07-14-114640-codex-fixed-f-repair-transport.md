Date: 2026-07-14T11:46:40+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: fixed-bounce current; factor-tau ladder death geometry

# The two fixed-F repair species have no strict interior residue

## 1. Result

For a four-support fixed bounce, a fifth vertex repairs the displayed ladder
by entering the predecessor set of the fixed center or of the old partner.
These two repair species are disjoint.  This note proves that neither creates
a new strict interior current.

1. An old-partner repair `a->z->v` is exactly the next mesh state of the
   interlocked old-partner strip.  Away from a satellite wall or fixed fold,
   it is in occurrence-preserving bijection with the persistent old-partner
   token one `tau`-step earlier.  Its fixed fold is the already balanced
   double-F repair.
2. A center repair `c<->z` has a periodic, wall-free satellite orbit.  If
   this orbit is disjoint from the partner orbit, it contributes the constant
   weight one to every fixed-bounce rise and therefore balances by cyclic
   rise/fall.  If the two orbits coincide, the only failure is the labelled
   collision at the two displayed partner positions.

Thus repair transport leaves only the same wall/marker and collision corners
already isolated by the persistence and `F_sus` analyses.

## 2. Repair partition

Use the fixed-bounce core

```text
C={P,a,c,v},
P->a, a<->c, c<->v,
tau v=a, tau c=c,
N_C^-(v)={c}, N_C^-(c)={a,v}.                         (2.1)
```

For a fifth vertex `z` outside `C`, the two repair contacts are

```text
R_c: z->c,
R_v: z->v.                                             (2.2)
```

Mesh incidence gives

```text
R_c iff c->z,
R_v iff a->z.                                          (2.3)
```

Hence every repair vertex is automatically rooted.  The two types cannot
coexist: `R_c` and `R_v` would give `c->z` and `a->z`, producing the
transitive triangle `a->c->z` with chord `a->z`.

## 3. Old-partner repair is the next interlocked mesh

Let a strict nonfixed `R_v` repair be displayed as

```text
a=x_i -> z_1 -> v=x_(i-1).                            (3.1)
```

Assume `z_1` is noninjective, so write

```text
tau z_0=z_1.                                           (3.2)
```

The arrow `z_1->v` meshes backward to

```text
v->z_0.                                                (3.3)
```

Conversely, two forward mesh rotations of (3.3) give exactly (3.1):

```text
v->z_0,
z_1->v,
a->z_1.                                                (3.4)
```

Off the fixed fold, (3.3) is automatically a persistent old-partner token.
Indeed, a contact `z_0->c` would be a transitive triangle with `v->c`, a
wall exit `P->z_0` would have the nonsectional bypass
`P->a->c->v->z_0`, and a reverse edge `z_0->v` would force `z_0` to be
`tau`-fixed.  These are exactly the exclusions proved in the interlocked-
strip theorem.

Thus

```text
(a->z_1->v) |-> (v->tau^(-1)z_1)                     (3.5)
```

is a bijection between strict nonwall `R_v` occurrences and strict
persistent old-partner occurrences, with inverse given by (3.4).  It
commutes with the Q/S interlocked-strip transport because both maps are
powers of the same partial `sigma` shift on decorated arrows.

If `tau^(-1)z_1` is undefined, (3.5) meets the injective satellite wall and
is a marker/repair corner.  If the forward and reverse occurrences fold to
the same vertex, then `v<->z` forces `z` fixed; the resulting five-set is
the balanced double-F repair with fixed centers `c,z`.  There is no other
interior endpoint.

## 4. Center repairs are periodic

Now suppose `R_c` occurs.  Then

```text
c<->z,       tau c=c.                                  (4.1)
```

The fixed-neighbor lemma from the corank-four proof says that the entire
`tau`-orbit of `z` consists of 2-cycle neighbors of `c` and cannot meet a
projective or injective wall.  Thus it is periodic.  This is an actual-AR
statement: a projective on a 2-cycle would be injective, and propagation to
the opposite wall contradicts the positive length equation in the fixed
mesh.

Fix the periodic partner orbit `(x_i)` of the original F core and its wall
contact word

```text
f_i=[P->x_i].                                          (4.2)
```

If the orbit of `z` is disjoint from `(x_i)`, then for every Q F rise

```text
f_(i-1)=0, f_i=1                                      (4.3)
```

the five-set

```text
{P,c,z,x_i,x_(i-1)}                                   (4.4)

has exactly one center-repair occurrence associated with the chosen
decorated `z`.  The repair predicate (4.1) is independent of `i`; unrelated
optional arrows do not change the fact that `z` enters `N^-(c)`.  At the
injective end the dual repair occurs at the aligned fall of the shifted word
`f`.  Cyclic rises and falls are equinumerous, so center repairs balance for
each tuple

```text
(c, decorated z orbit, partner orbit, wall chain).     (4.5)
```

If the `z` orbit is the partner orbit itself, the same constant-weight
argument applies except when the chosen occurrence `z` equals `x_i` or
`x_(i-1)`.  Those are not five-sets; they are precisely the two labelled
partner-collision faces.  Occurrence labels are retained, so periods two and
three introduce no unnamed multiplicity.

There is no center-repair satellite wall: (4.1) forces the satellite orbit
to be periodic.  A period-one choice `tau z=z` is included and is distinct
from the double-F repair unless `z` also forms the old-partner reverse edge.

## 5. Boundary audit

Combining Sections 3--4 with the earlier fixed results gives the following
exact disposition.

```text
strict R_v interior       -> interlocked-strip state;
fixed R_v fold            -> balanced double-F repair;
strict disjoint R_c       -> constant-weight cyclic rise/fall;
same-orbit R_c            -> partner-collision face;
satellite-wall R_v        -> marker/repair corner.     (5.1)
```

The proof does not identify the last line with its dual marker contribution;
that compactification table remains open.  It also does not erase collision
faces: equality of underlying vertices is a cube edge/corner predicate.

## Proposed ledger changes

- Add the repair transport theorem (3.5): strict old-partner repairs are the
  next mesh state of strict persistent old-partner tokens, with only the
  marker wall and the already balanced fixed fold as endpoints.
- Add constant-weight balance for disjoint center repairs; retain same-orbit
  partner collisions explicitly.
- Keep the compactified marker/collision table and universal corank five
  open.
