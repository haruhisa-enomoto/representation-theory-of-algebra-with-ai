# The wide lattice of a string algebra from walks and colors

Date: 2026-12-23T12:02:51+09:00
Agent: Codex
Status: proved/agent

This answers [ENO-038](../QUESTIONS.md#eno-038) affirmatively. It applies
to every finite-dimensional gentle algebra, more generally every string
algebra kQ/I with finite-dimensional quotient, over any field k. The
model is combinatorial. Its order test applies to infinite semibricks.
For finite semibricks it terminates using only words and equality of
colors. We also give the corresponding rule for
[ENO-049](../QUESTIONS.md#eno-049).

## The model

Use the convention that an arrow acts from its tail to its head.

* Take strings, including a point at each vertex, up to reversal with
  inversion. These are reduced walks with arrows and their formal
  inverses avoiding the zero paths and their inverses. Use also
  primitive nonempty cyclic walks all of whose powers are strings,
  up to rotation and inversion. Fix one representative for each such
  band word.
* Attach to each band word a separate copy of a color set P. For the
  correspondence to modules take P to be the monic irreducible
  polynomials over k other than t. A change of orientation replaces a
  polynomial by the monic reciprocal. With representatives fixed just
  equality of colors at the same band matters.
* Use the path test below on each word against itself. For a string keep
  the word if its only unmarked path is the diagonal. For a band keep
  all its colors if it has **no** unmarked path, and otherwise discard
  the word from the brick list. On the retained vertices draw loops.
  Draw an arrow from one distinct vertex X to another Y exactly when
  there is an unmarked path in the test from X to Y.
* Elements are arbitrary sets S of vertices with no arrows between
  distinct members. To compare S≤T, take every x∈S. Every vertex
  receiving an arrow from x must receive an arrow from T, and every
  vertex sending an arrow to x must send an arrow to T. Loops count.
  This is the complete wide lattice in inclusion order. Thus meets and
  joins are characterized within the model by the greatest common
  lower and least common upper bounds for these tests. In particular,
  the order on sets is generally different from subset inclusion.

The comparison can be made separately for each x using only strings
with at most as many positions as x and bands of at most that period.
A string with m letters has m+1 positions, a band of period m has m.
For finite S,T use only the colors appearing at each retained band in
the input plus one fresh color at that band. The bound and this reduction
are justified below.

## Path test from X to Y

Keep all positions of X,Y, even when a vertex repeats. A letter gives a
directed edge labeled by its arrow, pointing in the direction of the arrow,
which can be opposite to the traversal. A band wraps around. At each
position, any specified arrow is used at most once incoming and once
outgoing by reducedness.

Make an auxiliary graph with nodes (i,j) for positions of X and Y at
the same vertex. For each arrow a:v→w, position i of X at v and position
j′ of Y at w, look for edges

    i −a→ i′ in X,              j −a→ j′ in Y.

If both exist join (i,j) and (i′,j′) by an undirected edge. If only the
first exists mark (i′,j′). If only the second exists mark (i,j).
Otherwise do nothing. Keep parallel edges. A path means a whole
noncyclic connected component, including an isolated node. It is
unmarked if none of its nodes is marked.

Here are the reasons for the rule, with the standard module classification
as input. The finite indecomposables are precisely the strings and the
bands with an indecomposable Laurent module k[t,t⁻¹]/(pᵉ), e≥1. This is
the Butler–Ringel string classification in this scope. For an arbitrary
field and the identification of orientations see
[Crawley-Boevey, arXiv:1308.6410v2](https://arxiv.org/abs/1308.6410v2),
source,
lines 88–118, 307–365. Finite-dimensional modules are finitely controlled
and infinite words are excluded by dimension. The morphism and brick
criteria for gentle algebras are classical. Compare Crawley-Boevey,
Krause and Geiß as presented by
[Chan–Demonet, arXiv:2009.10266v1](https://arxiv.org/abs/2009.10266v1),
source,
lines 2535–2593 and 2647–2679. We give the short verification for this
form of the test.

At a position put a copy of k for a string, or of the Laurent module as
a vector space for a band. All edge maps are invertible, taken to be
identities except for one edge of the band, chosen to give monodromy t
in the fixed traversal direction. Write f_ji for a block of a map
between the two modules. The equation Y(a)f=fX(a) in row j′ and column i
is exactly

    Y(a)_{j′j} f_ji = f_{j′i′} X(a)_{i′i},

omitting missing terms. Hence a mark forces zero, and an edge identifies
blocks via invertible transport. Each node has degree at most two, since
a matching incidence at one word has at most one partner in the other.
On an unmarked path one block is completely free.

A cycle uses both incidences in each word throughout, so both words are
bands. Its projections run without backtracking and match their periodic
walks. By primitivity and the representative convention, the words agree
and the matching is diagonal. A reduced cyclic word cannot equal a
rotation of its inverse. A reflection would fix a letter, requiring it
to be self-inverse, or interchange adjacent letters, forcing cancellation.
Thus the cycle contributes precisely the intertwiners of the two
monodromies. There is a nonzero one just for equal p, regardless of the
exponents.

For a string against itself the diagonal gives the scalars. Any other
unmarked path gives a noninvertible nonzero endomorphism. Its projections
are intervals without backtracking and a full matching could only be the
identity, since reversal of a nonempty reduced word cannot give the same
word. For a band against itself the cycle gives the Laurent endomorphisms,
a field exactly for e=1. Any unmarked path again yields a nonunit.
Indeed a path of at least one full period in edges would match the two
periodic walks forever, so would lie in a cycle. With fewer vertices
than the period it misses a source position. If it visits exactly a
period of positions, its projections are bijections. Choose the free
block invertible. Transport would give an isomorphism permuting the
positions, so the omitted closing edge must match as well. This follows
directly by applying the arrow equations at the remaining incidence.
That makes the component cyclic, a contradiction.

This proves the brick list and the full directed Hom graph on it. The
[neighborhood criterion](2026-12-23-120251-neighborhoods-of-bricks-and-inclusion-of-wide-and-ie-classes.md) now proves the asserted parametrization
and comparison rule. It is essential to include arrows in both directions
in the two containment tests, even though a single directed arrow between
two distinct vertices already prohibits their simultaneous selection.

## Uniformity and finite tests

All color sets have cardinality max(ℵ₀,|k|). For finite k use Euclid's
argument on irreducible polynomials, and for infinite k count the linear
ones. The graph and thus the lattice are invariant under independent
permutations at each band. They are isomorphic for the same bound quiver
over any two fields with the same color cardinality. In particular every
finite field gives the same lattice as the algebraic numbers.

To justify the word-length bound even for a color of large degree,
transport the graph by color bijections to an algebraically closed field
of the same infinite cardinality, for instance the algebraic closure of a
rational function field on that many variables over the rationals. There
all brick labels are linear. Ambient composition length equals the
number of positions because the algebra is split basic. Apply the
two-sided bound of [formula (2)](2026-12-23-120251-neighborhoods-of-bricks-and-inclusion-of-wide-and-ie-classes.md) there and transport back.
There are only finitely many underlying words in this bound. Unused
colors at any one of them are interchangeable while fixing a finite
input, proving the fresh-color rule. For an infinite T and a fixed x,
one can similarly partition each color set by membership in T and by
equality with x where applicable, checking one representative per nonempty
part for the witnesses. This uses the indicated set information about T.

**Example.** For the Kronecker quiver with parallel arrows a,b, the band
a b⁻¹ has a diagonal two-edge cycle and no other self-component. Any
subset of its colors is allowed. Its wide order among these subsets is
ordinary inclusion since different colors have no maps between them.
In contrast the pair of vertex simples dominates all these subsets.
Every nonzero module has a simple quotient and a simple submodule.
This exhibits the need for colors and the difference between the two
orders even in a two-vertex example.

## The IE lattice

For images and extensions retain all words on the generator side,
including the discarded strings. Compute their two sets of brick neighbors
by the same test. For a band use one generator per color with e=1,
since e does not affect either set. For a band with an unmarked self-path
there is no brick at its word, so its colors can all be identified on
the generator side. Take distinct coordinatewise unions of generator
pairs and order by containment. The [IE classification](2026-12-23-120251-neighborhoods-of-bricks-and-inclusion-of-wide-and-ie-classes.md) proves
that this gives the full IE lattice. In particular the same field
invariance holds. The direct comparison of finite families of these
generators uses the same word-length bound by (1) and the same
transport of colors.

The targeted literature check included the two string sources above,
Enomoto on the κ-order, Enomoto–Sakai on IE and Asai on semibricks,
with forward lookups on 2026-12-23. The [question page](https://haruhisa-enomoto.github.io/questions/#wide-subcategories)
also points to the tiling-algebra case and geometric module models.
No priority claim is made for the underlying classifications or their
combination.
