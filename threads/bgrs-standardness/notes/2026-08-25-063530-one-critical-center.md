Date: 2026-08-25T06:35:30+09:00
Agent: codex
Type: theory

# Two critical singular pairs cannot have the same middle object

## Statement

Let `P=vec(A)` be representation-finite and let `L` be a normed
multiplicative base category for `A`.  Suppose

```text
a:x -> m,       b:m -> y,       ab=0 in P,
l:z -> m,       r:m -> w,       lr=0 in P
```

are critical singular arrow pairs: their products in `L` are nonzero.  Then
the two pairs are equal.  In particular, every object is the middle object of
at most one critical singular pair.

## The local return and the five-arrow source

Distinct critical pairs share no arrow, so if the pairs above were different,
the four arms `a,l,b,r` would be pairwise distinct.  Their sources and targets
away from `m` are also pairwise distinct on each side, because a distributive
category has at most one irreducible ray between fixed endpoints.

The absorption relations give nonzero nilpotent local rays `theta,phi` at
`m` such that

```text
ab = a theta b != 0,             lr = l phi r != 0        (1)
```

in `L`.  Let `eta` be the first nonidentity ray of the cyclic local radical
at `m`.  Both `theta` and `phi` are powers of `eta`.  Hence (1) implies

```text
a eta,   l eta,   eta b,   eta r                         (2)
```

are all nonzero.

Introduce a formal loop `t:m->m` for `eta` and retain the four arms.  Let `D`
be the base category on these five generators with exactly the path
equalities and zero paths inherited after `t` is sent to `eta`.  Work after
binary comparison saturation.  No arm has a linear path relation because it
is irreducible, and a linear relation for `t` is precisely a contracted proper
factorization comparison.  Thus the defining ideal of `D` lies in the square
of its arrow ideal.

The radical-square-zero quotient of `D` has separated-quiver component

```text
       x^+       z^+
          \     /
            m^- -- m^+
                   / \
                 y^- w^-
```

which is the affine double fork.  On dimension `2` at `m^-` and `m^+` and
dimension `1` at the four leaves, its representation space has dimension
`12`, whereas every base-change orbit has dimension at most

```text
2^2+2^2+4-1=11.
```

Thus `D/rad^2 D`, and hence `D`, is representation-infinite.

## Composite local return and cleaving

If `eta` is represented by a composite stable return path, subdivide the
formal loop `t` by that path.  Putting the old space at every inserted vertex,
one old arrow matrix on the first segment, and identities on the remaining
segments gives a fully faithful exact embedding from `D`-modules into modules
over the subdivided source.  The latter is therefore representation-infinite.

The occurrence functor to `P` is cleaving.  Zero reflection holds because all
inherited zero paths were imposed.  A factorization in `P` through the wrong
arm compares two contexts in one uniserial Hom flag; its proper comparison is
a saturated binary gate, and equality is already an inherited relation.  The
dual argument treats the other end.  Hence the representation-infinite source
cannot cleave into representation-finite `P`, a contradiction.

Evidence status: **proved/agent**.  This is the local-loop double-fork argument
from the distinct-wall switch lemma with the cross products omitted; those
cross products were never needed for the radical-square-zero source.

## Consequence for centered normalization

For each critical center `m` there is now one absorption element `theta_m`
and one centered unit

```text
u_m^2=1-theta_m.
```

Different centers cause no ambiguity at an object.  Together with the
no-shared-arrow theorem, this makes the simultaneous centered changes on the
two critical arms completely local.  A later correction of a primitive local
return can conflict only through a composite stable path, not through a
second critical pair at the same center.

## Canonical implications

- Each object supports at most one critical wall.
- The local square-root parameter attached to a critical center is unique.
- Any remaining interaction between two walls must travel through a genuine
  stable path; it cannot be hidden in two different zero pairs at one object.
