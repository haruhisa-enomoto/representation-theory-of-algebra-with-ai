# Minimal Hall obstruction and the coloured-crown reduction

Date: 2026-08-30T18:50:10+09:00

Agent: Codex (GPT-5.6)

## Scope and status

Continue with the two-fold component--orbit Hall graph of Claim 53.  This
note proves the precise finite-graph reduction furnished by a Hall failure.
It uses no covering theory and no representation-theoretic classification.

The reduction is `proved/agent`.  It does **not** prove that the resulting
coloured crown is pre-sectional or impossible.  That orientation step, and
universal acyclicity of the two incidence graphs, remain open.

## 1. Minimal deficiency is exactly one

Write `L` for the two labelled copies of the finite arrow-translation
orbits and `R` for the resources: the monic and epic incidence components,
together with one correction token at every type `00` or `33` mesh.  Suppose
the graph has no matching saturating `L`.  By Hall's theorem there is a set
`U subset L` with

```text
|N(U)|<|U|.
```

Choose `U` inclusion-minimal with this property.  For every `u in U`,
minimality and `N(U minus {u}) subset N(U)` give

```text
|U|-1 <= |N(U minus {u})| <= |N(U)| <= |U|-1.
```

Consequently

```text
|N(U)|=|U|-1,
N(U minus {u})=N(U)  for every u in U.                 (1)
```

Thus the minimal obstruction has deficiency exactly one.  The second
identity says more: no resource in `N(U)` is private to a single labelled
demand.  Every right vertex of the induced graph on `U union N(U)` has
degree at least two.

The induced graph is connected.  Otherwise, write its components as
`U_i union R_i`.  If there were at least two components, each `U_i` would be
a proper subset of `U`, so minimality would give `|R_i|>=|U_i|`.  Summing
would contradict `|N(U)|=|U|-1`.

Every left vertex also has degree at least two.  Indeed, a finite
arrow-translation orbit starts with an epic arrow out of an injective and
ends with a monic arrow into a projective.  These occurrences belong to an
epic and a monic incidence component, respectively, and the two resources
are distinct because they have different colours.  Hence the induced
bipartite graph has minimum degree at least two on both sides.

A finite graph of minimum degree at least two contains a cycle, but here one
gets more.  Put `k=|U|` and let `e` be the number of induced edges.  The left
degree bound gives `e>=2k`, while the graph has `2k-1` vertices and is
connected.  Its cycle rank is therefore

```text
e-(2k-1)+1 >= 2.                                        (2)
```

Moreover, for every `u in U`, every subset of `U minus {u}` satisfies Hall
and the two sides of the induced graph after deleting `u` both have size
`k-1`.  Hence

```text
the graph obtained by deleting any one left vertex has a perfect matching.
                                                               (3)
```

We have therefore proved:

> Every failure of the two-fold Hall condition contains a simple alternating
> cycle of labelled finite arrow orbits and component/correction resources.
> More precisely, it contains a connected left-factor-critical core of
> deficiency one and cycle rank at least two.

The use of labelled copies is essential here.  Minimality is taken among
subsets of those copies, not among unlabelled arrow orbits.

There is also a symmetric form which retains both copies.  Since the two
labelled demands belonging to one orbit have identical neighborhoods, the
two-fold Hall condition is equivalent to

```text
|N(T)| >= 2|T|                                           (4)
```

for every set `T` of **unlabelled** finite arrow orbits.  If `(4)` fails and
`T` is inclusion-minimal among its failures, then `|T|>=2` and, for every
`O in T`,

```text
2|T|-2 <= |N(T minus {O})| <= |N(T)| <= 2|T|-1.
```

It follows that the symmetric deficiency

```text
2|T|-|N(T)|
```

is either one or two.  If it is two, no resource is private to one
unlabelled orbit; if it is one, each orbit has at most one private resource.
After restoring both labelled copies, even an orbit-private resource has
degree two.  The resulting symmetric induced graph is connected, has
minimum degree at least two, and has cycle rank at least the symmetric
deficiency plus one.  Thus it has cycle rank at least two, and at least three
in the deficiency-two case.

An isolated alternating cycle is consequently not the full obstruction.
Such cycles may occur in a Hall graph which nevertheless has a saturating
matching.  The load-bearing datum is the whole core in `(1)`--`(3)`, or
equivalently two or more coupled cycles together with its deletion
matchings.

## 2. Endpoint collisions and interior exits

The two-expansion inequality has a representation-theoretically sharper
form.  For a finite arrow orbit `O`, let

```text
e(O) = the epic incidence component containing its injective-start arrow,
m(O) = the monic incidence component containing its projective-end arrow.
```

These are distinct resources.  For a set `T` of unlabelled orbits, put

```text
B(T)={e(O),m(O) | O in T},
X(T)=N(T) minus B(T).
```

Thus `X(T)` consists of all additional monic/epic components and all
monochromatic correction tokens met by the orbits.  If `mu_R(T)` is the
number of the `2|T|` endpoint incidences which land in `R in B(T)`, define

```text
kappa(T)=sum_(R in B(T))(mu_R(T)-1)
        =2|T|-|B(T)|.                                   (5)
```

The number `kappa(T)` is exactly the boundary collision count: every second
and subsequent selected endpoint in one component contributes one.  Since
`N(T)` is the disjoint union of `B(T)` and `X(T)`, one has

```text
|N(T)|>=2|T|  if and only if  |X(T)|>=kappa(T).          (6)
```

Consequently the two-fold Hall theorem is **equivalent** to the family of
collision--exit inequalities `(6)`.  This is not another sufficient
strengthening; it is the same target with the two canonical boundary units
removed.

When the incidence graphs are forests, a component containing `mu` selected
endpoint arrows has a unique minimal subtree spanning them.  Building that
subtree from its `mu` marked endpoints needs exactly `mu-1` component-joining
operations, the summand of `kappa(T)` at that component.  The remaining
representation-theoretic lemma can therefore be stated precisely:

> Across all selected endpoint subtrees, assign every joining step to a
> distinct resource in `X(T)` met by the selected theta orbits.

If this assignment exists for every `T`, `(6)` proves Hall.  A failure is a
no-exit configuration: there are more endpoint joins than distinct interior
components or monochromatic passages available to discharge them.  This is
the capacity information which an arbitrary crown does not retain.

## 3. Canonical lift when the incidence graphs are forests

Assume now that `G_m` and `G_e` are forests, as required in Claim 53's
conditional terminal argument.  Fix a simple alternating cycle supplied by
Section 1.

- At an incidence-component resource, the two adjacent orbit demands select
  arrow occurrences in that component.  Join them by the unique path in the
  component tree.
- At a type `00` or `33` correction resource, join the selected occurrences
  through the marked monochromatic mesh.  This is a second, marked capacity
  at that mesh, distinct from merely using its incidence component.
- At a labelled orbit demand, join the occurrences selected by its two
  neighboring resources along the unique interval of the finite
  arrow-translation orbit.

Concatenating these pieces gives a closed coloured walk in the port complex
of the Auslander--Reiten quiver.  Its pieces alternate between finite
`theta`-orbit intervals and fixed-kernel or fixed-cokernel strand paths; a
correction token is retained as a marked monochromatic passage.  Call this
walk the **coloured crown** of the obstruction.  It may revisit an underlying
Auslander--Reiten vertex or use both labelled copies of one orbit, so it is
not silently identified with an oriented cycle.

Applying the construction to a cycle basis lifts the entire bicyclic core to
a coupled family of coloured crowns, with shared demand and resource pieces
retained.  This proves the exact implication

```text
incidence forests + failure of two-fold Hall
  => matched bicyclic coloured-crown core.               (7)
```

No covering, unfolding, or finite-cover separation occurs in `(7)`.

## 4. The remaining orientation lemma

The crowns in `(7)` are not yet paths in the oriented Auslander--Reiten
quiver.  A fixed-charge smoothing crosses a two-arm mesh through opposite
arms, whereas arrow translation follows the two arms belonging to the same
middle summand.  At a three-arm incidence vertex a crown may also turn
between two upper ports or two lower ports.  These are precisely the turns
which prevent one from invoking Liu's Proposition 1.16 immediately.

The remaining representation-theoretic statement must therefore use the
collision shortage in `(6)` to do one of the following without passing to a
cover:

1. show directly that a monochromatic incidence cycle is impossible; and
2. show that the matched bicyclic core from the Hall failure contains an oriented
   pre-sectional closed subpath, or derive the same finite-degree/no-hook
   contradiction directly from its two coupled crowns.

Both distinctions are load-bearing.  An uncoloured cycle, or a closed walk
after forgetting upper/lower ports, is not enough for Liu's theorem; nor is
an arbitrary single coloured crown, because it need not encode Hall
deficiency.

The last warning is already visible in Claim 49's exact bidirected-three-star
example.  Its cloned Hall graph has two connected components, each with

```text
(labelled demands,resources,edges,cycle rank)=(6,7,30,18).
```

Each component has positive Hall slack one, and the full graph has a
left-saturating matching.  Thus even eighteen independent graph cycles in
one connected piece do not force a representation-theoretic contradiction.
The remaining lemma must use the **shortage of resources** in `(1)` or `(6)`
to force a closed no-exit propagation; cycle rank alone cannot do so.

## Canonical implications

- Add the minimal-deficiency and coloured-crown implication as Claim 54.
- Add the endpoint-collision/interior-exit equivalence `(5)`--`(6)` as
  Claim 55.
- Replace the informal phrase "a minimal Hall failure has no private
  resource" in Claim 53's evidence note by the exact labelled-demand
  statement `(1)`.
- Keep crown orientation as an open representation-theoretic lemma; do not
  count the graph reduction as terminal positivity.
