Date: 2026-08-25T07:29:47+09:00
Agent: codex
Type: theory

# A trivalent Fox core develops into an affine parameter circuit or a power fold

## Purpose

This note proves the face-complete development lemma left open in the theta
audit.  The key correction is not to regard a pairwise cycle in a theta as a
dual Fox chain.  Instead, use it only to choose a circuit of actual local-ray
intertwiners.  Its separated parameter graph supplies a forbidden closed
chain or a cleaving affine square.  An omitted third Fox face either
does nothing to this source, supplies an already contracted comparison, or
identifies two tracks and hence is a fold.

Fix one positive grade excess `Delta` throughout.

## Local descriptions of a correction column

Let `(s,omega)` be a marked correction pair, with

```text
s,omega:x->y,             omega<s,
gr(omega)-gr(s)=Delta.
```

Uniseriality supplies at least one of the descriptions

```text
omega=lambda s,           omega=s rho,                    (1)
```

where `lambda` and `rho` are nonidentity local rays at `x` and `y` of
grade `Delta`.  There is at most one local ray in either description, by
fixed-grade uniqueness.  If both descriptions occur, then

```text
lambda s=s rho!=0,                                        (2)
```

so the column is a stable intertwiner from the local occurrence
`(x,lambda)` to `(y,rho)`.  Thus a column has a local-description graph which
is either one vertex or one edge; in particular it is a tree.

Now let `s=uv!=0` be a stable product.  Suppose that the corresponding Fox
row has the left outer face

```text
u'v=omega.                                                (3)
```

If `u'=lambda u`, then (3) identifies the local description `(x,lambda)`
with the left description of `(s,omega)`.  If `u'=u tau`, compare it with a
description in (1).  In the right-cyclic case, cancellation in

```text
u tau v=uv rho
```

gives the actual intertwiner

```text
tau v=v rho.                                              (4)
```

In the left-cyclic case, cancellation gives

```text
lambda u=u tau.                                           (5)
```

The right outer face is dual.  If both outer faces meet at the middle
object, fixed-excess uniqueness identifies their two middle local rays;
this is precisely the thin-switch fusion lemma.  It follows that:

> Replacing a two- or three-face stable Fox row by all of its local
> descriptions and the intertwiners (2), (4), and (5) replaces the row
> vertex by a connected tree.  Every edge of this tree is an actual nonzero
> ray equality in `P`.

For a core critical wall

```text
alpha beta=0,
alpha'=alpha tau,       beta'=tau beta,
```

the two correction faces have the common local occurrence `(m,tau)`.  Its
row vertex is replaced by the two-edge tree through that occurrence.  This
uses the unique critical-center theorem.

Evidence status: **proved/agent**, by the displayed cancellation arguments,
fixed-excess uniqueness, and thin-switch fusion.

## Expanding a terminal support does not lose its circuits

Work in a finite comparison-saturated terminal support.  Remove every
one-face/unit row and pivot the core wall matching as in the assembly note.
Let `G` be the bipartite support graph of a support-minimal dual obstruction
over the prime field.  A selected row brings all its nonzero Fox faces, and
column balance gives every selected column at least two selected incidences.

Expand each row and column vertex of `G` by its local-description tree from
the preceding section, attaching each old incidence at its corresponding
description.  Call the expanded multigraph `Gamma`.  Collapsing all the
inserted trees recovers `G`; hence this is a homotopy equivalence of graphs
and preserves circuit rank.  At a same-oriented `p`-pronged column, all
prongs attach to the actual same marked correction column.  No artificial
sector or stable gate is inserted.

The core-wall matching reduction already proves that a tree of stable
components glued through wall ports is harmless.  Therefore a dual class
whose normalized wall pairing is nonzero has a wall-bearing cyclic gluing.
Its expansion in `Gamma` contains a reduced circuit meeting a local
occurrence descended from a wall.  Identity edges in the expansion may be
contracted.  The result is either

1. a circuit containing an actual nonidentity intertwiner edge; or
2. one local marked track encountered repeatedly, the folded alternative.

This is the exact point missed by the shortest-band attempt.  A pairwise
theta circuit still need not be a dual chain, but the vertex-tree expansion
shows that it is a legitimate circuit of actual ray intertwiners.

Evidence status: **proved/agent**, using the core-wall matching/tree-gluing
reduction and elementary graph contraction.

## A nonfolded parameter circuit gives a closed chain or affine square

Take a simple nonfolded circuit in `Gamma`.  Write its local occurrences as

```text
(m_i,tau_i),             i in Z/rZ,
```

and its nonidentity intertwiner edges as stable rays or stable paths `q_i`.
Their orientations may vary; each edge carries an equality of the form

```text
tau_i q_i=q_i tau_j!=0                                  (6)
```

or the corresponding reversed form.

Form the separated parameter graph `H`.  For each circuit occurrence
`(m_i,tau_i)`, give `H` two vertices `m_i^+` and `m_i^-` and the edge labeled
`tau_i` between them.  For each circuit intertwiner `q_i:m_i->m_j`, add the
edge labeled `q_i` from `m_i^+` to `m_j^-`; use the dual signed endpoints when
the orientation is reversed.  Thus `H` has `2r` vertices and `2r` edges.
Some connected component contains a cycle.

Choose a shortest cycle in that component.  At a `+` vertex its two
neighboring labels have a common source in `P`; at a `-` vertex they have a
common target.  They are factor-incomparable.  A proper comparison is one of
the gates contracted in the terminal support, while equality is precisely a
fold.

The cycle is even.  A two-edge cycle is impossible in the nonfolded case,
because two rays in one Hom flag are comparable.  If its length is at least
six, its cyclic labels are exactly a closed Jans--Roiter chain: neighboring
labels alternate between common source and common target and admit none of
the comparison triangles.  Repetition gives an infinite chain, contrary to
the no-infinite-chain theorem.

The only remaining length is four.  The four labels define a functor from
the bipartite orientation of `tilde A_3` to `P`.  This functor is cleaving by
the ray-category factor criterion.  It reflects zero because its source has
no composable nonidentity arrows.  If the image of one source arrow factors
through the image of a neighboring source arrow, those two labels are
factor-comparable at their common source or target, contrary to terminality.
The source is representation-infinite: with dimension one at its four
vertices, the four arrow scalars have a one-parameter cross-ratio, or
equivalently the representation space has dimension four while every orbit
has dimension at most three.  This contradicts representation-finiteness of
`P`.

Therefore no nonfolded parameter circuit occurs.  Notice that the circuit
labels may be composite rays; the cleaving criterion compares the four whole
source-arrow images, so no subdivision or global occurrence-category
closure is needed.

Evidence status: **proved/agent**, using the no-infinite-chain theorem and
the displayed four-square factor check.

## The only failed circuit source is a power fold

It remains to analyze a circuit for which the occurrence source has a linear
identification.  Proper factorizations were comparison-contracted, so choose
the first equality of two occurrence tracks.  Cutting there either leaves a
smaller nonfolded circuit, which was just excluded, or every intervening
route is stable and the same marked track is encountered successively.  In
particular, an intervening route cannot cross another core wall: its unique
critical center supplies a distinct local-description vertex, and the segment
from the repeated track to that vertex and back contains a nonfolded
parameter circuit.  This is exactly the multi-port possibility left open in
the odd-branch audit.

In the latter case the terminal power-fold lemma applies.  All return rays
lie in one Hom flag; a strict comparison is a contracted chord, so they are
equal and the cyclic word is a genuine order-`q` power.  The present circuit
construction also closes the earlier composite-return audit: the intervening
routes are actual stable intertwiners and all wrong-arm comparisons were
saturated before the source was formed.  Thus the fixed higher-bicycle
residue excludes `q>=3`.  The sole survivor is `q=2`, whose exact correction
is the centered square root when `2` is invertible.

Evidence status: **proved/agent**, using the terminal power-fold and
higher-bicycle lemmas.

## Face-complete development theorem

Combining the preceding sections gives the required theorem.

> **Parameter-circuit development theorem.**  In one fixed-excess terminal
> correction support for a representation-finite ray category, every
> wall-bearing trivalent Fox core contracts through unit trees, yields a
> forbidden closed-chain/affine-square parameter circuit, or is one genuine
> power fold.  The second alternative is impossible; the third has order
> two.

Equivalently, the actual relative wall class has no rational obstruction and
no odd-primary obstruction.  Indeed, over `Q` or `F_p` for odd `p`, a
nonzero obstruction has a dual support-minimal vector with nonzero wall
pairing.  Prime-field row expansion gives the graph above.  Forests have unit
eliminations, a nonfolded circuit is impossible, and an order-two fold is
invertible.  Rank is unchanged by extension from the prime field to the
algebraically closed coefficient field.

This proves the previously open face-complete development lemma without
classifying a contour and without pretending that a pairwise theta cycle is
itself a Fox chain.

## Canonical implications

- The relative period class is rationally zero and has only two-primary
  torsion.
- A third face omitted from a chosen circuit is harmless for the separated
  parameter cycle: it is external, a comparison, or a fold.
- The composite power-return cleaving check is now unconditional in the
  terminal support.
- The remaining campaign task is the formal increasing-excess assembly and
  final isomorphism audit.
