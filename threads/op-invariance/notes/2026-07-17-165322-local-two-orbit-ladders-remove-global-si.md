Date: 2026-07-17T16:53:22+09:00
Agent: codex
Type: proof
Strand: Coxeter/mesh injectivity
Related strands: killed-green-duality

# Local two-orbit ladders remove the global `ZDelta` embedding import

## Outcome

The global structure import `[SI]` used in the Coxeter/mesh route is not
needed for the split-orbit and mesh-positivity argument.  The required facts
are pairwise, and follow directly from the translation axiom in any finite
acyclic translation quiver with no multiple arrows and with a nonempty middle
in every mesh:

> **Two-orbit ladder theorem.**  Between any two distinct `tau`-orbits joined
> by an arrow there is one maximal alternating ladder.  After choosing its
> orientation and indexing the two orbits, its arrows are exactly
>
> ```text
> a_r -> b_r -> a_(r+1)
> ```
>
> whenever the displayed vertices exist.  The union of the two orbits is
> totally ordered by the path order, and its two-letter word has only an
> initial and a terminal constant run; all internal runs alternate.

Consequently the interleaving/comparability lemma, the exact
window-equals-mesh-middle lemma, the split-word interval-alternation, and the
identity between the split local word mesh and the principal mesh matrix all
hold without a globally consistent choice of heights around cycles of the
orbit graph.  Thus holonomy around such cycles is irrelevant to this proof
route.

For an Auslander--Reiten quiver of a representation-directed algebra, all
hypotheses are automatic.  The AR quiver is finite and acyclic; every genuine
mesh has nonzero middle; and it has no multiple arrows by ASS, *Elements I*,
Proposition IV.4.9 (`references/derived/text/assem-simson-skowronski-elements-I.txt`,
lines 10204--10229).  The argument below also shows directly that its orbit
quiver has neither loops nor parallel arrows.  The definition of the orbit
quiver used here is ASS IX.4.6, same extracted corpus, lines 28986--29000.

## 1. Arrow orbits and the projective boundary

Let `Gamma` be a finite acyclic translation quiver without multiple arrows.
Because there are no multiple arrows, its polarization is unique.  If

```text
alpha : x -> y
```

has nonprojective target, write

```text
sigma(alpha) : tau y -> x
```

for the paired mesh arrow.  Conversely, if `x` is noninjective, every arrow
out of `x` is paired with a unique arrow into `tau^(-1)x`.  The orbits of this
partial operation `sigma` are the alternating arrow ladders.

Every such arrow orbit has a unique arrow whose head is projective.  Indeed,
successive applications of `sigma` alternately move the two endpoints toward
the projective ends of their finite `tau`-orbits, and stop exactly when the
current head is projective.  Uniqueness follows from injectivity of `sigma`.
Hence the `sigma`-orbits of arrows are in bijection with the arrows of the
orbit quiver in ASS IX.4.6: the representative of an arrow orbit is its unique
arrow `x -> p` ending at a projective `p`.

Assume, as is true in an AR quiver, that for every consecutive pair
`z, tau^(-1)z` in one orbit the mesh has a middle.  Then there is a directed
path

```text
z -> middle -> tau^(-1)z.
```

Thus each `tau`-orbit is itself totally ordered by the path order.

There can be no loop in the orbit quiver.  A terminal representative
`x -> p` with `x` in the orbit of `p` either is a loop in `Gamma`, or closes
the directed path from the projective `p` along its orbit to `x`.

There can also be no two parallel orbit-quiver arrows.  Suppose their
terminal representatives are

```text
x -> p,       y -> p
```

with `x,y` in the same `tau`-orbit.  Since `Gamma` has no multiple arrows,
`x != y`; interchange them so that `y=tau^(-d)x` with `d>=1`.  There is a
directed path from `x` to `y` along that orbit.  Moreover, `tau^(-1)x` exists,
and the translation axiom applied to the successor `p` of `x` gives an arrow

```text
p -> tau^(-1)x.
```

It follows that

```text
p -> tau^(-1)x -> ... -> y -> p
```

is an oriented cycle, a contradiction.  Therefore there is exactly one
arrow orbit between two adjacent vertex orbits.

## 2. The alternating ladder

Let the unique orbit-quiver arrow between two adjacent orbits be represented
at the projective boundary by

```text
i_d -> j_0,
```

where `i_0,j_0` are the projective vertices and
`i_r=tau^(-r)i_0`, `j_r=tau^(-r)j_0`.  Shift the first indexing by putting
`a_r=i_(d+r)` and `b_r=j_r`; then the boundary arrow is
`a_0 -> b_0`, while the first orbit may have the initial vertices
`a_(-d),...,a_(-1)`.

The translation axiom propagates the boundary arrow.  If `a_(r+1)` exists,
the equality between successors of `a_r` and predecessors of `a_(r+1)`
gives

```text
b_r -> a_(r+1).
```

If then `b_(r+1)` exists, the corresponding equality at `b_(r+1)` gives

```text
a_(r+1) -> b_(r+1).
```

Induction gives every existing rung.  There are no other arrows between the
two orbits, since Section 1 proved that there is only one arrow orbit.

Using the same-orbit mesh paths when one of the two vertices in a rung is
absent, the path order on the union is therefore the restriction of

```text
a_(-d) < ... < a_(-1) < a_0 < b_0 < a_1 < b_1 < a_2 < b_2 < ... .
```

After one orbit ends, the remaining terminal vertices form one same-orbit
chain.  This proves both total comparability and the claimed
interval-alternating form.  In particular, if `a_r=tau a_(r+1)`, the only
vertex of the adjacent orbit that can lie strictly between them is `b_r`,
and it does so precisely when

```text
a_r -> b_r -> a_(r+1)
```

is the corresponding part of the mesh.  This is the intrinsic form of the
window lemma; no ambient grading on `ZDelta` is required.  An additional path
in the reverse order would combine with these local paths to make an oriented
cycle.

## 3. Consequences for splitting and the principal mesh

Let `D` be a selected vertex set and split every old `tau`-orbit at omitted
vertices into maximal selected runs, as in
`2026-07-17-160743-split-orbit-reduction-interval-alternating-frontier.md`.
For two runs over adjacent old orbits, their two-letter projection is the
restriction of the ladder in Section 2 to two intervals.  Hence it is
interval-alternating.  If the two runs have no inherited arrow, their
intervals are separated in the ladder order, so every occurrence of one run
precedes every occurrence of the other.  This is exactly the input used by
the separated-edge lemma in the proof of split-word reducedness.

The local word-mesh identity is also immediate.  Consecutive occurrences of
one run are exactly selected vertices joined by an inherited `tau`-step.
Between such occurrences, every adjacent run contributes at most one vertex,
and Section 2 says that this vertex occurs exactly when it is the inherited
mesh middle.  At the first occurrence of a run, the last earlier occurrence
of an adjacent run is likewise exactly the predecessor joined to it by the
boundary rung.  Thus, column by column, the local word mesh has the same
diagonal, arrow, and translation entries as the selected principal mesh:

```text
K(Q_D^split;t) = K_DD(t).
```

Therefore both the split-orbit theorem in the cited note and the
coefficientwise positivity theorem in
`2026-07-17-162632-interval-alternating-mesh-positivity-theorem.md` apply to
the AR quiver of every representation-directed algebra without assuming a
global full embedding in a repetition quiver.

## 4. Exact status of the former source import

ASS, *Elements I*, Proposition VIII.1.5 (same corpus, lines 22963--23004)
does prove the full `ZSigma` embedding when the connected translation quiver
contains a section.  It does not cover a sectionless finite component.
Bongartz--Gabriel covering theory constructs the universal cover and
classifies coverings; this is logically different from producing a globally
single-valued height on the original orbit graph.  No global sectionless
embedding theorem is used or claimed here.  The local ladder theorem proves
all the structural input actually needed by the split/mesh route even if
global cycle holonomy were nonzero.

## Proposed ledger changes

- Replace `[SI]` in the split-orbit/mesh-injectivity route by the proved local
  two-orbit ladder theorem above.
- Record that equal or adjacent orbit letters are intrinsically path-comparable,
  two-letter projections are interval-alternating, and the split local word
  mesh equals the principal AR mesh without a global `ZDelta` embedding.
- Retain ASS VIII.1.5 only as the exact source for the stronger global
  statement in the section case; do not claim a source-pinned global theorem
  for sectionless components.
