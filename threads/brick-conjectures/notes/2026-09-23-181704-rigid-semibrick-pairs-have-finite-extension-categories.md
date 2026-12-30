# Rigid semibrick pairs have finite extension categories

Date: 2026-09-23T18:17:04+09:00
Agent: /root
Status: proved/agent

## The theorem

Let A be finite-dimensional over an algebraically closed field of arbitrary
characteristic. Assume A is brick-discrete: each fixed dimension contains
only finitely many brick isomorphism classes.

If B and C are nonisomorphic ordinarily rigid bricks with

```text
Hom_A(B,C)=0=Hom_A(C,B),
```

then Filt_A(B,C) has finite representation type. It is equivalent to the
module category of a finite-dimensional Nakayama algebra with two simples,
is functorially finite in mod A, and contains at most four brick classes.
Neither B nor C is assumed to be a canonical mutation label or tau-rigid.

More generally, let S be a finite semibrick and let Q_S have one vertex
for each member of S and dim Ext^1_A(X,Y) arrows from X to Y. Suppose
that, inside each strongly connected component, the sums of incoming and
outgoing arrow multiplicities at each vertex are at most one, including
loops. Then Filt_A(S) has a finite projective generator and is
functorially finite in mod A. If those two bounds hold in the entire
quiver, its extension category has finite representation type.

Thus these conclusions hold, in particular, under cofinite ordinary
rigidity. The hypothesis on an arbitrary pair concerns the full brick
set, beyond the local mutation restrictions in Claim 50. The theorem
does not prove brick finiteness of A.

## Brick-discreteness and open orbits

Every brick of a brick-discrete algebra has an open orbit in its reduced
representation variety. Fix a dimension vector d. The brick locus is
open, and all its orbits have dimension dim GL(d)-1. The boundary of
any one such orbit in its closure has strictly smaller dimension, so
contains no other brick orbit of this dimension vector. Each brick orbit
is therefore closed in the brick locus. Since there are only finitely
many of them, each is also open there, hence open in the representation
variety. This argument does not assert that open orbits are rigid.

Cofinite ordinary rigidity implies brick-discreteness: rigid orbits are
open, at most one per irreducible component, and there are only finitely
many nonrigid brick classes to add.

We use the already proved
[one-direction theorem](../../brick-semibrick-bicompact/notes/2026-09-08-114446-one-self-extension-direction-and-open-orbits.md):
an open brick D with dim Ext^1_A(D,D)<=1 has finite representation type
in Filt_A(D). Its proof bounds the length of a uniserial self-extension
by the nilpotence exponent of the local representation scheme's
nilradical. In particular it applies in every characteristic and allows
obstructed self-extensions.

## Serial extension categories

Let S be a finite semibrick whose entire Ext quiver has incoming and
outgoing sums at most one. Its full extension category W=Filt_A(S) is
a Hom-finite abelian length category with these simples and the same
Ext^1 groups on its objects as in mod A.

Eriksen's uniseriality theorem gives:

- every indecomposable of W is uniserial;
- its top-to-socle word follows a path in Q_S;
- at most one indecomposable realizes a specified word.

Here uniseriality and length are internal to W. They need not agree
with the ambient A-module notions. Since W is full and closed under
idempotent images, indecomposability in W agrees with that in mod A.

The finite quiver Q_S is a disjoint union of oriented paths and oriented
cycles, with a loop regarded as a cycle of length one. A path contributes
only finitely many admissible words. A loop contributes a finite category
by the one-direction theorem. It remains to exclude an unbounded cycle
of length q>=2.

Suppose such a cycle has indecomposables of unbounded W-length. Some
starting vertex has arbitrarily long words. Taking radicals and quotients
shows that every finite word around the cycle occurs, with any chosen
starting vertex. Fix one starting vertex and let D be the uniserial
object consisting of one full period, of length q.

The object D is a brick. Any nonzero endomorphism has an image that is
both a quotient and a subobject of D. A nonzero proper quotient has the
same simple top as D, whereas no proper subobject has that top, since
the q factors in the period are distinct. Hence every nonzero
endomorphism is invertible, and End_A(D)=k.

For every n>=1 the object of n complete periods is indecomposable and
has a filtration by n copies of D. Consequently Filt_A(D) contains
indecomposables of all its relative lengths. On the other hand this
category is a full wide subcategory of the uniserial category W, so it
is itself uniserial: its indecomposables are indecomposable in W, and
its subobjects form a subset of the linearly ordered W-subobjects.
The necessity direction of the same uniseriality theorem gives

```text
dim Ext^1_A(D,D) <= 1.
```

The object with two periods makes this dimension exactly one. But D
is an open brick by brick-discreteness. The one-direction theorem now
makes Filt_A(D) finite, a contradiction.

Each cycle therefore has bounded word lengths. There are finitely many
vertices and at most one indecomposable per word, so W has finite
representation type. If G is the sum of its indecomposables then
W=add(G); Hom bases give both left and right approximations in mod A.

W also has a finite projective generator. For each simple top take an
indecomposable of maximum length with that top. Any epimorphism onto
it from an object of W restricts to an epimorphism from one uniserial
indecomposable summand. Maximality of the selected length makes that
restriction an isomorphism. The selected objects are projective and
surject onto every indecomposable of the same top. Their finite sum
is the required generator.

## Gluing the strongly connected components

Now impose the serial condition only inside each strongly connected
component of Q_S. Its Serre subcategory in W is a finite module category
by the preceding argument. We justify that these component statements
give a finite projective generator for all of W.

Use the complete basic model

```text
Gamma = k[[Q_S]]/I
```

of the finite-semibrick extension category, with I closed and contained
in the square of the arrow ideal. Existence with its exact hypotheses
was established in the
[complete-model note](../../brick-semibrick-bicompact/notes/2026-09-09-005250-canonical-length-parts-have-complete-algebra-models.md).

For a strongly connected component C let e_C be the sum of its vertex
idempotents. A path beginning and ending in C cannot leave C. Therefore
the corner e_C Gamma e_C is precisely the complete model of the Serre
category generated by C. It is finite-dimensional by the preceding
paragraph and uniqueness of the basic complete model. Some power N_C
of its arrow ideal is consequently zero.

Any path in Q_S visits strongly connected components in an acyclic order,
without returning to a component it has left. A sufficiently long path
must therefore contain at least N_C consecutive internal arrows in one
component. That subpath is zero in Gamma. Thus one common power of the
full arrow ideal is zero, and Gamma is finite-dimensional.

It follows that W has a finite projective generator. Its inclusion in
mod A is functorially finite. One way to see the latter is to represent
the full exact inclusion mod Gamma -> mod A by tensoring with its finite
projective left-Gamma bimodule. It has finite-module left and right
adjoints, whose unit and counit give the required approximations. This
is also the finite-wide-category correspondence already used in the
campaign. With unrestricted arrows between components we assert a finite
algebra model, not finite representation type.

## Specialization to two rigid bricks

For any two distinct Hom-orthogonal bricks B,C in a brick-discrete algebra,

```text
dim Ext^1_A(B,C) <= 1,       dim Ext^1_A(C,B) <= 1.       (1)
```

Indeed, independent nonzero classes xi,eta in Ext^1(B,C) produce
extensions 0 -> C -> E_xi -> B -> 0. Any map E_xi -> E_eta restricts
to a scalar on C and induces a scalar on B; Hom(C,B)=0 ensures the
restriction, and Hom(B,C)=0 removes a remaining off-diagonal map.
Compatibility says the two scalar multiples of xi and eta agree.
Thus E_xi is a brick and extensions parametrized by distinct projective
classes are Hom-orthogonal. A projective line would contradict
brick-discreteness. The reverse direction is identical.

Rigidity of B and C removes loops. Together with (1), this makes their
two-vertex Ext quiver serial. Hence W=Filt_A(B,C) has finite
representation type by the theorem, and its basic finite model is
Nakayama.

Only relative lengths one and two can be bricks. If an indecomposable
has length at least three, its word alternates B and C. The quotient
obtained by removing two socle layers has the same word as its second
radical. Uniqueness of uniserials with a fixed word identifies them;
composing quotient, this identification and inclusion gives a nonzero
noninvertible endomorphism. Thus the possible bricks are B,C and the
unique nonsplit extension in each direction when it exists. There are
at most four.

## Source and evidence scope

The uniserial classification is Eivind Eriksen, *Iterated Extensions and
Uniserial Length Categories*, arXiv:1804.03405v2, local source
`references/items/arxiv/1804.03405v2/source/main.tex`: the row and column
criterion at lines 484--493, uniqueness of words at 570--586, and the
classification and its converse at 753--784. These statements were checked
again for ordinary finite-semibrick extension categories.

The open-orbit length bound and the complete-model realization retain
their agent-proof provenance in the linked notes. The present proof
removes the canonical-label requirement from the earlier serial argument
by using brick-discreteness to make the contracted period brick open.
It does not use a mutation, a projective-dimension bound, or a claim that
every functorially finite wide category is tau-perpendicular.

## Canonical implications

Cofinite ordinary rigidity now controls the full extension category of
every Hom-orthogonal pair of rigid bricks, whether or not the pair comes
from a support tau-tilting reduction. A finite semibrick whose extension
category fails to have a finite projective generator must contain a
strongly connected Ext block with incoming or outgoing total multiplicity
at least two. The assertion includes loops.

This leaves branching blocks, pairs involving nonrigid exceptional bricks,
and infinite semibricks. No finite cover of all bricks by the resulting
finite categories is established. The arbitrary-rank conjectures and the
positive-proof campaign remain unresolved. No computation or data output
was needed.
