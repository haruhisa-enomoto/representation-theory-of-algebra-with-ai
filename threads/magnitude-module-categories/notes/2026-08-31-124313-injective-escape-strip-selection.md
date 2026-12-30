# Injective escape-strip selection and path decomposition

Date: 2026-08-31T12:43:13+09:00

Agent: Codex (GPT-5.6)

## Scope and status

This note proves the first global capacity consequence of Claims 75 and 78.
After contracting ordinary two-middle factor-order intervals, every nonlocal
three-middle cover has two distinct opposite-colour escape strips, while
each strip can be offered to at most two such covers.  A direct Hall count
therefore selects one distinct escape strip for every nonlocal cover.
With those choices, the selected switch graph is a disjoint union of directed
paths: indegree and outdegree are at most one, and Claim 78 excludes cycles.

The result is `proved/agent` and cover-free.  It removes the escape-interval
reuse obstruction left after Claim 77.  It does not yet prove Claim 71's
boundary-leaf inequality, because the ends of the selected paths must still
be paired and counted at one-meshes, finite arrow-orbit boundaries, and
crossing mixed hooks.

## 1. Ordinary strips

For each fixed indecomposable cokernel, take the total order of monic
occurrences from Claim 31 and retain only the consecutive covers realized by
ordinary two-middle smoothings.  Its connected components are the **monic
ordinary strips**.  Define epic ordinary strips dually for each fixed kernel.
Equivalently, these are Claim 61's maximal fixed-charge two-mesh intervals,
now allowed to consist of one occurrence.

Every ordinary strip is a finite path.  In the direction toward its near
factor-order extremum, its internal covers are all ordinary smoothings.  For
a nonsimple charge that extremum is the canonical one-middle anchor.  At most
one cover leaving its near end is nonlocal: if two nonlocal covers
occur in one fixed-charge order, the ordinary interval between them is a
separate strip.  Thus, after contraction, every strip is the source of at
most one nonlocal-cover transition.

An epic strip can occur as an escape from a monic cover only through its
upper epic endpoint at a three-middle mesh.  Its other possible
three-middle endpoint is lower.  Hence it is an eligible escape strip at at
most one mesh.  Dually, a monic strip can be an escape only through its
lower monic endpoint at at most one mesh.

These assertions remain true if ordinary strips are cut further at the
mixed two-mesh boundary of a chosen hook-cut block union.

## 2. The escape incidence graph has degrees `(2,at most 2)`

Let `C` be the set of all nonlocal three-middle factor-order covers, in both
colours.  Let `S` be the set of ordinary strips.  Join `c in C` to a strip
when that strip contains one of Claim 75's two complementary escape
occurrences for `c`.

Every left vertex has degree exactly two.  Claim 75 supplies the two
escapes.  They belong to distinct strips: on the monic-to-epic side they are
two different upper epic ports of the same three-mesh, while one epic strip
has at most one upper three-mesh endpoint.  The dual argument applies in the
other colour.

Every right vertex has degree at most two.  Consider an epic strip and its
unique possible upper epic escape port, of index `i`.  A monic nonlocal
cover can use this port only when its near lower monic port has one of the
two indices different from `i`.  For each such near occurrence there is at
most one immediate farther term in its total factor order.  Thus at most two
nonlocal covers offer this epic strip.  The argument for a monic strip is
dual.

For every subset `T` of `C`, count the incidence edges between `T` and its
neighborhood `N(T)`.  The left degrees give exactly `2|T|` edges, while the
right degree bound gives at most `2|N(T)|`.  Therefore

```text
|N(T)|>=|T|.                                           (1)
```

Hall's theorem yields an injective choice

```text
sigma:C -> S,
```

where `sigma(c)` is one of the two actual escape strips of `c`.

## 3. The selected switch graph is a path forest

Contract every ordinary strip to one vertex.  For each nonlocal cover `c`,
draw one directed edge from the strip containing its farther occurrence to
the chosen escape strip `sigma(c)`.  A source strip has outdegree at most
one by Section 1.  Injectivity of `sigma` gives indegree at most one.

Claim 78's rank `g` is constant on every contracted ordinary strip and
strictly decreases across each selected edge.  Hence the directed graph has
no cycle.  A finite graph with indegree and outdegree at most one and no
directed cycle is a disjoint union of directed paths and isolated vertices.

Thus all nonlocal covers can be resolved simultaneously without reusing an
escape interval and without producing an alternating cycle.  No depth
comparison or equality classification is needed.

The same proof works for any union of hook-cut blocks after cutting ordinary
strips at crossing mixed hooks.  Such a cut only divides right vertices of
the escape incidence graph and cannot increase their degrees.

## 4. Remaining endpoint count

The selected path forest has four kinds of ends:

1. canonical mono/epi anchor ends at one-middle meshes;
2. projective and injective boundary ends paired by a finite arrow-translation
   orbit;
3. ends at crossing mixed hooks of a chosen block union; and
4. unused three-middle port ends created when a nonlocal cover is rerouted.

The first and third kinds are Claim 71's `u+b` leaf supply.  The second and
the three-middle endpoint bookkeeping encode its `f+t` demands.  What
remains is an exact pairing lemma showing that, after the injection `sigma`,
each finite orbit and three-mesh consumes at most one distinct path end and
that every nonempty block-union component retains one additional end.  This
is now a finite endpoint accounting problem on a path forest; escape-strip
reuse and directed cycles are no longer possible obstructions.

## Canonical implications

- Add the `(2,at most 2)` escape incidence theorem and its saturating
  matching to the claim catalog.
- Replace the open escape-interval reuse bound after Claim 77 by the
  injective selection `sigma`.
- Use the selected path forest as the input to the remaining endpoint
  pairing for `(BL)`.
