Date: 2026-08-25T06:00:19+09:00
Agent: codex
Type: theory

# A terminal side switch cannot join two distinct critical walls

## The active switch

Fix one positive excess.  Let

```text
a:x -> m,             b:m -> y,             ab!=0        (1)
```

be consecutive arrows in stable transport.  Suppose that `a` is the first
arrow of the critical pair `a r` and `b` is the second arrow of the distinct
critical pair `l b`:

```text
r:m -> w,             l:z -> m,
a r=0=l b.                                               (2)
```

Assume that the two wall corrections occur as the two outer faces of the
same fixed-excess stable gate over (1).  By thin-switch fusion there is one
first local radical ray `tau` at `m` such that

```text
a tau b!=0,
a tau r!=0,           l tau b!=0.                         (3)
```

The last two inequalities are the two critical absorption products.  In
particular all four one-sided products

```text
a tau,   l tau,   tau b,   tau r                         (4)
```

are nonzero.

We work after binary circuit saturation and contraction of every proper
factorization comparison.  This is the terminal meaning of *chordless*
below.

## The formal double fork

Introduce temporarily a formal loop `t` at `m` and the four arms in (2):

```text
                  r
             x -a-> m ----> w
                    ^
                  l |      | b
                    z      v
                           y

                    t:m->m.                              (5)
```

Let `D` be the finite base category whose path equalities and zero paths are
exactly those inherited from the substitution

```text
t |-> tau,       (a,l,b,r) |-> (a,l,b,r)                  (6)
```

inside `P`, restricted to the displayed generators.  In a chordless
occurrence no generator in (5) is identified with a path of length at least
two.  For the four arms this follows from irreducibility; for `t` such an
identification is precisely a proper factorization comparison for the local
return.  Hence the defining ideal of `D` lies in the square of the arrow
ideal.

It follows that `D/rad^2 D` is the radical-square-zero category on the
five-arrow quiver (5).  Its separated quiver has one connected component

```text
       x^+       z^+
          \     /
            m^- -- m^+
                   / \
                 y^- w^-
```

the affine tree with two adjacent trivalent vertices (type `tilde D_5`).
It is representation-infinite without invoking a list: on the dimension
vector `2` at `m^-` and `m^+` and `1` at the four leaves, the hereditary
representation space has dimension

```text
4+4*2=12,
```

whereas every base-change orbit has dimension at most

```text
2^2+2^2+4-1=11.
```

The ordinary separated-quiver construction transfers this one-parameter
family to radical-square-zero modules.  Thus `D/rad^2 D`, and hence `D`, is
representation-infinite.

## Subdividing the local return

The ray `tau` need not be a quiver loop.  Choose a stable irreducible path

```text
T:m -> ... -> m,              ray(T)=tau.                 (7)
```

Replace the formal arrow `t` in `D` by the path `T` and subdivide every
relation containing `t`; call the resulting occurrence category `D_T`.
There is a fully faithful exact functor

```text
D-mod -> D_T-mod:                                             (8)
```

put the old space at `m` at every inserted vertex, put the matrix of `t` on
the first arrow of `T`, and identities on the remaining arrows.  A module
morphism on the inserted vertices is forced to be its component at `m`.
Thus indecomposability and isomorphism classes are preserved, and `D_T` is
representation-infinite.

This is the same subdivision argument used for a composite bicycle return,
but here the cleaving check is local and complete.  Map `D_T` to `P` by (6)
and the chosen path (7).  Zero reflection holds by the definition of the
inherited path relations.  If the image of a source morphism factors through
the image of a source arrow although the source morphism does not, the two
contexts are comparable in the appropriate uniserial Hom flag.  Their proper
comparison is one of the binary circuit gates inserted during saturation.
It would be an uncontracted chord, contrary to terminality.  Equality is
already one of the inherited path relations.  The dual argument treats the
other end of an arrow.  Hence

```text
D_T -> P                                                     (9)
```

is cleaving.

A representation-infinite category cannot cleave into a
representation-finite ray category.  We have proved:

### Distinct-wall switch exclusion

In a comparison-saturated support-minimal correction component, no active
chordless `+`-to-`-` switch can join two distinct critical pairs.

Evidence status: **proved/agent**, using the fixed affine-tree dimension
count, the subdivision embedding (8), and the displayed factor-lifting
check.

## Consequence for fully ported contours

Every branch of an essential fully ported stable contour begins with a
`+` arrow and ends with a `-` arrow, by wall-transport rigidity.  At its
first sign change, two consecutive arrows `a,b` satisfy (1).  Their critical
pairs cannot coincide: if they did, `ab` itself would be the critical zero
pair, contradicting stability.  Thus the switch is between distinct walls
and is excluded by the lemma.

Consequently:

> A comparison-saturated terminal component contains no essential stable
> contour whose entire boundary is ported by distinct wall occurrences.

This removes the last alternative in the single unfolded port-cycle
reduction.  It also excludes the geometrically admissible five-column
Smith-`3` seed

```text
[1 1 0 0  0]
[0 0 1 1  0]
[1 0 1 0 -1]
[0 1 0 0 -1]
[0 0 0 1 -1],                                           (10)
```

whose determinant is `3`: its two-sided third row is exactly the forbidden
distinct-wall switch, while its other two stable rows are the deterministic
one-sided returns.

## Remaining assembly audit

The local obstruction is now gone.  To finish the relative theorem, one must
still turn the local statement into the following global separation claim:

> after two-face transport contractions, a homology component cannot connect
> two distinct port circles without containing a terminal opposing-side
> switch.

A simple port cycle has this property by the existing directed-run
reduction.  The outstanding check is a simultaneous mod-`p` surface with
several boundary circles: a three-face tile can split sheets before any one
boundary component closes.  The expected proof is to take a shortest path
between two wall labels in the dual incidence surface; same-side transport
is deterministic, so the first change of label is the switch excluded above.
This shortest-path argument has not yet been written out and is not included
in the proved statement.

## Canonical implications

- A local `+`-to-`-` gluing of two different walls is impossible in a
  terminal representation-finite component.
- A fully ported essential contour cannot survive comparison saturation.
- The smallest raw odd Smith block compatible with composite output labels
  is excluded by this local source, not merely by formal matrix sparsity.
- The remaining task is global separation of several boundary circles in a
  mod-`p` incidence surface; no further local contour type remains.
