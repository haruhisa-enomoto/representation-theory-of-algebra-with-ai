# Bridges form one-anchor paths and normalize with folds

Date: 2026-08-27T06:38:11+09:00
Agent: codex
Status: proved/agent

## Statement

Form the directed bridge-incidence graph whose vertices are the endpoint
objects of genuine unramified bridges and whose edges are their connector
arrows.  Then:

1. every component is a consistently oriented finite path;
2. every such path contains at most one completed fold base; and
3. if `char(k)≠2`, all completed folds and all genuine bridges can be
   normalized simultaneously by same-ray loop changes while preserving the
   zero-detecting property.

The proof uses a mixed `D̃₄` star, an elementary even-cycle obstruction,
and one explicit Tits vector on a two-anchor tree.  It requires no bridge or
fold overlap census.

## 1. No two bridges have the same terminus or origin

Suppose two distinct bridges end at `x`:

```text
σ ↻ y ─g→ x ↺ τ,             φ ↻ z ─h→ x ↺ τ.          (1.1)
```

Claim 58 makes all five displayed maps ordinary-quiver arrows, and Claim 54
gives

```text
P(x,y)=0=P(x,z).                                        (1.2)
```

Nondeepness of either unramified bridge gives

```text
τ²≠0,             gτ≠0,             hτ≠0.               (1.3)
```

Unfold a mixed four-star with incoming occurrence arrows `τ,g,h` and one
outgoing copy of `τ`.  Its three length-two paths map to the rays in
`(1.3)`.

This occurrence is ray-protected.  The maximal incoming-branch table asks
whether two of `τ,g,h` factor through one another.  The quiver arrows
`g,h` cannot factor through each other.  Neither can be a positive
target-radical multiple through `τ`, because each is a full bridge
generator.  Conversely, a factorization of `τ` through `g` or `h`
requires one of the reverse Hom-spaces in `(1.2)`.  Absorbing endpoint
endorays into the residual factor gives the endpoint-generation version of
the same table, so Claim 37 applies.

The central-`2`, four-leaf-`1` dimension vector has Tits value zero.
Claims 12, 37, and 4 therefore contradict finite type.  Two bridges cannot
have one terminus.  The opposite-algebra argument excludes a common origin.

## 2. There is no directed bridge cycle

Suppose the bridge graph had a directed cycle

```text
x₀→x₁→⋯→x_(m−1)→x₀.                                    (2.1)
```

Retain in the radical-square-zero quotient the loop at every `x_i` and the
bridge arrow to `x_(i+1)`.  In the separated graph, each source copy
`x_i⁺` is joined to `x_i⁻` by its loop and to `x_(i+1)⁻` by the bridge.
These edges form one undirected even cycle.  Claim 3 contradicts finite type.
For a two-cycle, the reverse-Hom assertion of Claim 54 already gives the
contradiction.

Every vertex now has in-degree and out-degree at most one.  A finite
connected component is a path or a directed cycle, and Section 2 excludes
the latter.  This proves assertion 1.

## 3. One bridge path has at most one fold anchor

Suppose a bridge component contains two fold bases.  Take the minimal
directed subpath between them:

```text
x₀→x₁→⋯→x_m,                  m≥1,                      (3.1)
```

with folds based at `x₀,x_m`.  At each endpoint cut its simple fold cycle at
one nonbase vertex.  Claim 55 gives two full return segments between that
vertex and the base.

These four fold segments remain separated from the bridge spine.  If one
factored through another bridge vertex, replacing it in its nonidentity
cycle complement would give a path in the competing fold class passing
through a nonbase vertex which carries a bridge loop.  The strengthened
noiseless-class argument in Claim 57 excludes this.  Reverse factorizations
of bridge arrows or base loops contradict their irreducibility, and endpoint
factorizations of full fold segments contradict fullness.  Hence the
following radical-square-zero source--sink occurrence is ray-protected.

Its separated graph has the loop/bridge spine

```text
x₀⁻—x₀⁺—x₁⁻—x₁⁺—⋯—x_m⁻—x_m⁺,                           (3.2)
```

and at each end one fold segment attaches a direct leaf to the inner spine
vertex, while the other attaches a length-two arm through the outer spine
vertex.  The graph is a tree with two trivalent vertices.

Assign dimension `2` to every vertex on the path between the two trivalent
vertices.  At each end assign dimension `1` to the direct leaf and to both
vertices of the length-two arm.  The central weight-`2` path contributes

```text
4
```

to the Tits value: each additional weight-`2` vertex and edge cancel.  At
each end the direct leaf contributes `1−2=−1`, while the length-two arm
contributes

```text
1²+1²−(2·1+1·1)=−1.
```

Thus the total Tits value is

```text
4−2−2=0.                                                (3.3)
```

Claim 37 gives the Hom retraction, and Claims 12 and 4 contradict finite
type.  A bridge path has at most one fold base, proving assertion 2.  Claim
55 also shows directly that no nonbase fold-cycle vertex can be any bridge
vertex, since every bridge vertex carries a quiver loop.

## 4. Simultaneous exact normalization

Assume `char(k)≠2`.  First apply Claim 56 independently at every fold base.
By Claim 57 the fold supports are vertex-disjoint, so the loop changes
commute and make every fold cycle value the literal square of its base loop.

Now take one directed bridge path

```text
x₀ ─g₀→ x₁ ─g₁→ ⋯ ─g_(m−1)→ x_m.                      (4.1)
```

Each `g_i` is bitransit, so Claim 11 gives an isomorphism between its two
effective endpoint corner rings.  If the path contains no fold base, choose
an arbitrary same-ray loop representative at one vertex and transport it
successively along `(4.1)`.  If it contains a fold base, keep its already
normalized loop fixed and transport forward and backward from that anchor.
Section 3 says there is no second prescribed anchor.  The transported loop
representatives satisfy literally

```text
r_i g_i=g_i r_(i+1)                                    (4.2)
```

on every bridge.

All changes made in this procedure are same-ray changes of primitive corner
loops.  Such a loop is bitransit.  It belongs to no singular pair, whose two
members are one-way by Claim 24.  Therefore every singular pair used by
Claim 34 stays literally zero; nonsingular zero products are independent of
representatives.  Since every zero-ray path contains a singular pair, full
zero detection is preserved.  This is also the exact stability calculation
recorded in Claim 41.

Fold cycles contain no base loop as a cycle arrow, so propagation away from
an anchor does not disturb their already exact square relations.  Assertions
1--3 are proved.

## Canonical implications

- Fold and bridge carriers admit one simultaneous exact correction away
  from characteristic two.
- Their correction changes preserve the globally zero-detecting
  presentation.
- The remaining semi-normalization problem consists only of the ordinary
  nonfold, nonbridge contour rows and their mixed correction incidence.
