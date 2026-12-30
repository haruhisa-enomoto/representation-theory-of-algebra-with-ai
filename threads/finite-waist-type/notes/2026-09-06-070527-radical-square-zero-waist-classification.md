# An explicit classification in radical square zero

Date: 2026-09-06T07:05:27+09:00
Agent: codex
Evidence: proved/agent

## Statement

Let k be an infinite field, Q a finite quiver, and A=kQ/J^2, where J is
the arrow ideal. A has finitely many isomorphism classes of modules with
proper waists if and only if its separated quiver has neither parallel
arrows nor an undirected four-cycle.

The separated quiver has a source copy i+ and a target copy i- of each
vertex i, and one arrow i+ -> j- for every arrow i -> j of Q. A four-cycle
here means all four arrows i+ -> j-, i+ -> l-, h+ -> j-, h+ -> l-, where
i!=h and j!=l. It need not be induced. The original source and target
sets may overlap. Thus loops and oriented cycles in Q cause no ambiguity.

When the condition holds, every module with a proper waist is a thin
outward star or a thin inward star in the separated quiver. Its nonzero
top and radical spaces have dimension one at each chosen vertex, and all
chosen arrows can be normalized to 1. The exact number of isomorphism
classes is

```text
sum_i (2^(outdegree(i))-1) + sum_j (2^(indegree(j))-1) - number_of_arrows.
```

Degrees refer to Q, equivalently to the appropriate copies in its
separated quiver. The subtraction counts each single-edge module once.

In particular this gives an explicit structural classification for every
finite-dimensional algebra with radical square zero over an algebraically
closed field: pass to its basic algebra, which has the displayed form.
Equivalence of module categories preserves submodule lattices and hence
waists and their isomorphism classes. No representation-type restriction
is imposed. The proof below does not depend on the earlier algorithmic
criterion.

This statement is an authoring-agent derivation. No publication novelty
or owner verification is asserted. The general structural classification
in higher Loewy length remains unestablished here.

## 1. The waist is the radical

Write R=JM for the radical of a module M. If 0<N<M is a waist, then
N=R. Indeed, N and R are comparable. If R is strictly contained in N,
then N/R would be a nonzero proper waist in the semisimple module M/R.
That is impossible: a nonzero proper semisimple submodule has a nonzero
complement incomparable with it. Thus N is contained in R. The same
argument inside the semisimple module R, using J^2=0, gives N=R.

Consequently R is nonzero. It is a waist precisely when every vector
outside R generates a submodule containing R. Put T=M/R and write T_i
and R_j for the vertex spaces of these semisimple modules. Choose a
vector-space splitting M_i=T_i direct-sum R_i at each vertex. Every
arrow acts from its source top space to its target radical space and
kills every radical space.

Take a nonzero t in T_i and its lift x in the chosen summand of M_i.
The cyclic module Ax has vector-space decomposition kx direct-sum Jx.
Thus the waist condition implies Jx=R for every such t. In particular,
for every j with R_j nonzero, the vectors obtained by applying all
arrows i -> j to t must span R_j.

## 2. Modules when there are no parallel arrows

Assume Q has no parallel arrows. Fix i with T_i nonzero and j with R_j
nonzero. There must be an arrow i -> j, and its single value on any
nonzero t in T_i must span R_j. Therefore dim R_j=1, and the arrow
map T_i -> R_j has zero kernel. Hence dim T_i=1 as well.

It follows that both T and R are multiplicity-free. If I is the set of
vertices occurring in T and K the set occurring in R, then every one
of the |I|*|K| arrows from I to K must exist and act by a nonzero scalar.
No other arrows act nontrivially. Conversely every such representation
has R as a waist. To prove the converse, take any vector outside R and
project it to a vertex at which its top component is nonzero. Applying
the arrows from that vertex generates each one-dimensional component
of R, so its cyclic submodule contains R.

This describes all waist modules for quivers without parallel arrows,
including those with four-cycles: their separated support is a complete
bipartite graph, and every edge scalar is nonzero.

Isomorphisms induce separate changes of basis on T and R. Conversely
such changes of basis lift to an isomorphism of the modules. This remains
true when a vertex belongs to both I and K: the top and radical basis
changes are independent, and extra off-diagonal entries in an isomorphism
do not change the induced arrow maps.

Let a=|I| and b=|K|. Scale the bases to normalize all arrows in one
row and one column of this complete bipartite support to 1. The remaining
(a-1)(b-1) nonzero scalars classify the isomorphism classes uniquely.
Thus for each support the class set is parametrized by

```text
(k^*)^((a-1)(b-1)).
```

In the absence of a four-cycle, either a=1 or b=1. These are exactly
the outward and inward stars, and each such support gives one module.
There are 2^d-1 nonempty subsets of a vertex's d outgoing arrows, and
the analogous number for incoming arrows. Only the single-edge modules
occur in both lists. This proves the count formula and the positive
direction of the theorem.

## 3. Both forbidden configurations produce infinite families

If there are two parallel arrows i -> j, use one-dimensional top at i
and radical at j, with arrow coefficients (1,lambda) and every other
arrow zero. When i=j these are separate top and radical lines at the
same vertex. Every module has length two and its radical is a proper
waist. Any isomorphism induces scalar changes on top and radical, so
the ratio lambda is invariant. Infinitely many lambda in k give
infinitely many isomorphism classes.

If there are no parallel arrows but there is a four-cycle, take the
complete bipartite support with a=b=2 in Section 2. Its edge coefficients
can be normalized to

```text
1   1
1   lambda,     lambda in k^*.
```

The cross-ratio lambda is invariant under top and radical basis changes.
All modules have their two-dimensional radical as a proper waist.
This is an infinite family, completing the classification.

Over a finite field the negative directions do not apply: the general
dimension bound makes the number of waist-module classes finite for
every finite-dimensional algebra. The infinite-field hypothesis here
is essential to the classification's content.

## 4. Finite waist type can coexist with wild representation type

Take the quiver with a central source 0 and m distinct sinks, with one
arrow from 0 to each sink. Its path algebra already has J^2=0. The waist
modules are exactly the representations with a one-dimensional center,
a one-dimensional space at each sink in a nonempty chosen subset, and
all these arrow maps equal to 1. Thus the exact count is 2^m-1.

For m=4 this gives 15 waist-module classes, even though the algebra is
representation-infinite. One explicit infinite family has center k^2,
all four sink spaces k, and arrow maps

```text
(1,0), (0,1), (1,1), (1,lambda),     lambda in k.
```

The first three maps force any endomorphism on the center to be scalar,
and the last map distinguishes lambda up to isomorphism. Hence these
modules are indecomposable and pairwise nonisomorphic. They have no
proper waist, consistently with the classification.

For m=5 the algebra is wild, but it has only 31 waist-module classes.
Here is a direct representation embedding establishing wildness. A
finite-dimensional module over the free algebra k<x,y> is a vector
space V with two operators X,Y. Send it to the five-sink representation
with center V direct-sum V, every sink V, and maps

```text
[I 0], [0 I], [I I], [I X], [I Y].
```

A morphism between two such representations must be diag(F,F) at the
center and F at each sink: the first two arrows force a block diagonal
map, and the third forces equality of the blocks. The last two arrows
then say exactly F X=X' F and F Y=Y' F. The functor is therefore fully
faithful, exact, and preserves indecomposability and isomorphism classes.
It is given by a bimodule free of finite rank over k<x,y>, since its
vertex spaces are copies of that free algebra and its arrow matrices
have entries 0,1,x,y. It is a representation embedding in the usual
definition of wildness. More sinks retain wildness by putting zero at
the additional vertices. Hence there is an unbounded family of connected
wild algebras of finite waist type.

Every representation-finite algebra also has finite waist type, since
a module with a proper waist is indecomposable: in a decomposition
M=X direct-sum Y with X,Y nonzero, comparability with both summands
would force N=0 or M=N. Thus finite waist type is strictly weaker than
representation-finiteness, even within connected hereditary algebras.

## 5. What survives for arbitrary finite-dimensional algebras

For any ideal I, inflation from A/I to A preserves every module's
submodule lattice and isomorphism class. Therefore finite waist type
passes to quotients. The two configurations above in the ordinary
quiver obstruct finite waist type for every finite-dimensional split
basic algebra, by applying the result to A/(rad A)^2.

Their absence is not sufficient once the radical square can be nonzero.
For a counterexample to sufficiency, take the path algebra of the
diamond quiver

```text
1 -> 2 -> 4,
1 -> 3 -> 4,
```

with no relations. Its separated quiver has no parallel arrows and no
four-cycle; its radical-square-zero quotient has exactly six waist-module
classes by the formula. But the path algebra itself has infinitely many:
put k at each vertex and let the four arrow maps be 1,1,1,lambda with
lambda nonzero. Their top is the simple at 1, so their radical is a
proper waist. The ratio between the two path maps from 1 to 4 is an
isomorphism invariant and varies with lambda. This illustrates why
higher paths and relations matter for the remaining structural problem.

## Literature and interpretation

Auslander--Green--Reiten, *Modules with waists*, Illinois J. Math. 19
(1975), 467--478, Section 2, study the radical-square-zero case. Theorem
2.2 gives a necessary shape for waist modules under representation-finiteness;
Theorem 2.4 characterizes the stronger condition that every indecomposable
is simple or has a waist. These are distinct from finiteness of the class
of waist modules. The source reading for Section 2 is in
`references/derived/text/auslander-green-reiten-modules-with-waists-section-two.txt`,
printed pp. 471--474; the preceding derivative includes pp. 467--470.
The proof above is self-contained and does not rely on a transcription
of the source's diagrams or on those two theorem statements.

Green's 1977 *A note on modules with waists* extends that shape theorem
to all representation-finite Artin algebras. Neither checked source
supplies a general structural classification answering P9. The author's
[publication list](https://yunus.hacettepe.edu.tr/~keskin/Makale/Derya.htm),
checked on 2026-09-06, still lists D'Este--Kaynarca--Keskin Tütüncü,
*Some Algebras With Finitely Many Modules Having Proper Waists*, as
submitted (2025). No public manuscript was located. This source boundary
does not certify novelty of the elementary classification derived here.

The previous general P9 result establishes decidability over algebraically
closed fields. It does not give a structural description of all the
algebras satisfying the condition. “Algorithmic solution” should retain
that qualification. The present classification supplies such a description
in radical square zero and concrete examples showing that the property
occurs well beyond representation-finite algebras. No frequency or genericity
claim is meaningful without specifying a family and a sampling convention.

## Canonical implications

Add the structural criterion and count as Claim 2. Retain Claim 1 as the
general algorithmic result, and explicitly distinguish the general
structural classification from that algorithmic resolution. Record the
wild star family as evidence that finite waist type is not limited to
algebras with few indecomposable modules.
