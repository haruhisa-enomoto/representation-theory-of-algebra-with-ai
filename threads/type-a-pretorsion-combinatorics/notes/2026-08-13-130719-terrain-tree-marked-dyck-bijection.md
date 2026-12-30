# A direct marked-Dyck bijection for terrain trees

Date: 2026-08-13T13:07:19+09:00
Agent: codex
Type: proof and bijection
Strand: QNEG

## Summary

There is an explicit recursive bijection

```text
{terrain trees on [n]}
  <--> {Dyck paths of semilength n-1 with an arbitrary subset
        of their non-ground up-steps marked}.         (1)
```

This upgrades Claim 27 from a generating-function identification to an
object-level generalized-Catalan theorem.

The construction factors through ordered forests of plane rooted trees whose
non-root edges are colored `L/R`.  The two canonical terrain decompositions
are

```text
T = Seq(B),
B = X times Seq({L,R} times B),                       (2)
```

where `T` denotes terrain trees, `B` denotes terrain trees containing their
outer edge, and size is the number of edges.  The second line identifies an
outer-edge tree with one `L/R`-edge-colored plane rooted tree; the first line
identifies an arbitrary terrain tree with an ordered forest of them.

If `rho(G)` is the number of outer-edge pieces in the first decomposition,
then the bijection sends `rho` to the number of returns of the Dyck path to
ground.  Hence, for `n>=2` and `1<=r<=n-1`,

```text
#{G:rho(G)=r}
 =2^(n-1-r) {r/(2n-2-r)} binom(2n-2-r,n-1-r).       (3)
```

Equations (1)--(3) are `proved/agent`.

## 1. The outer-piece sequence

Let `G` be a terrain tree on the ordered interval `[a,b]`, with at least two
vertices.  Let `p` be the largest neighbor of `a`.  The edge `{a,p}` is an
outer edge of the induced prefix `[a,p]`.

No edge joins a vertex strictly between `a` and `p` to a vertex strictly
after `p`: such an edge would cross `{a,p}` and the terrain condition would
force a neighbor of `a` larger than `p`.  It follows that `G` is the one-point
gluing at `p` of

```text
an outer-edge terrain tree on [a,p],
a terrain tree on [p,b].                              (4)
```

Iterating (4) on the suffix gives a unique ordered sequence of outer-edge
pieces.  Conversely, gluing any ordered sequence of outer-edge trees at
successive endpoints creates no new crossing between pieces.  This proves
the first line of (2).  The sum of the piece sizes is `|V(G)|-1`.

## 2. An outer piece is a colored plane tree

Let `H` be an outer-edge terrain tree on `[a,b]`.  Delete `{a,b}`.  The two
remaining components contain `a` and `b`; color every internal vertex `L` or
`R` according to its component.  This gives a binary word.  Split it into
maximal monochromatic runs.

For each run, its vertices together with the endpoint of the same color
induce a terrain tree.  As proved in Claim 27, distinct runs of one color can
interact only through their common endpoint: otherwise a path avoiding that
endpoint and a path of the opposite color would contain a crossing whose
forced outer edge reconnects the two components away from `{a,b}`.

Apply the outer-piece sequence decomposition of Section 1 to the terrain tree
carried by each run.  Flatten the resulting sequences in run order and retain
the run color on every outer piece.  The result is an arbitrary ordered
sequence

```text
((epsilon_1,H_1),...,(epsilon_s,H_s)),
epsilon_i in {L,R}, H_i in B.                         (5)
```

Conversely, group any sequence (5) into maximal constant-color runs.  Glue
the outer pieces within each group by Section 1, place the resulting run
trees consecutively, attach an `L` run at `a` and an `R` run at `b`, and add
the edge `{a,b}`.  The only crossings between opposite-color run trees use
edges incident with both endpoints and are completed by `{a,b}`.  This
reverses the construction.

The outer edge itself supplies one root token `X`.  Therefore (5) proves the
second line of (2).  Recursively, it says exactly that an outer-edge terrain
tree is a plane rooted tree: its ordered children are the `H_i`, and the edge
to child `H_i` has color `epsilon_i`.

## 3. From a colored plane forest to a marked Dyck path

Apply Section 2 to every outer piece in the sequence from Section 1.  This
turns `G` into an ordered forest of plane rooted trees with every non-root
edge colored `L/R`.  Add one uncolored super-root whose ordered children are
the roots of the forest.

Use the standard contour encoding of the resulting plane tree: traversing an
edge away from the super-root gives an up-step, and traversing it back gives
a down-step.  Edges from the super-root start at ground and remain uncolored.
Every other up-step starts above ground; mark it exactly when its edge color
is `R` (and leave it unmarked for color `L`).

The forest contains `n-1` colored-tree vertices, so the super-rooted tree has
`n-1` edges and the contour word has semilength `n-1`.  This constructs the
forward map in (1).

Conversely, apply the usual contour inverse to a marked Dyck path.  Its
ground-level up-steps become the uncolored edges incident with a super-root,
and every other edge receives color `L/R` according to whether its up-step is
unmarked or marked.  Remove the super-root, invert Section 2 on each forest
component, and finally invert the outer-piece gluing of Section 1.  Every
step is canonical, so the maps are mutually inverse.

## 4. The return refinement

The outer pieces in Section 1 are precisely the children of the added
super-root.  In the contour word, each child contributes one primitive Dyck
factor.  Thus `rho(G)` equals the number of returns to ground.

Let `B(x)` count outer-edge pieces by size.  Claim 27 and (2) give

```text
B=x/(1-2B)=x Cat(2x),
T(x,y)=1/{1-yB(x)},                                  (6)
```

where `y` records `rho`.  For `m=n-1`,

```text
[x^m y^r]T=[x^(m-r)]Cat(2x)^r.
```

The classical Catalan-power coefficient

```text
[x^d]Cat(x)^r={r/(2d+r)}binom(2d+r,d)
```

with `d=n-1-r` proves (3).

## Canonical implications

- Add the direct marked-Dyck bijection and its return refinement.
- Narrow the remaining tree problem to finding a simple marked-Dyck
  statistic corresponding to the terrain path-edge statistic of Claim 28.
