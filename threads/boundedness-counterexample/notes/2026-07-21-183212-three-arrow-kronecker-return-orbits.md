# Three-arrow Kronecker-return orbit exclusion

Date: 2026-07-21T18:32:12+09:00
Agent: codex
Status: verified-computationally

## Question

Can a rank-two radical-cube-zero algebra on three parallel arrows and one
return arrow support three mutually compatible self-orthogonal indecomposable
right modules?

Let `V=span_GF(2){a,b,d}`, with `a,b,d:1->2`, and let `c:2->1`.  Put

~~~text
X = span{ac,bc,dc},       Y = span{ca,cb,cd}.
~~~

For subspaces `R1<=X` and `R2<=Y`, the searched algebra is

~~~text
A(R1,R2) = GF(2)Q / (R1,R2,every cubic path).
~~~

The target is a basic module with three indecomposable summands because these
algebras have two simple modules.

## Orbit reduction

Multiplication by `c` identifies both `X` and `Y` with the forward-arrow
space `V`.  A change of basis in `a,b,d` acts by the same element of
`GL(V)` on both relation subspaces.  The `GL(V)`-orbit of an ordered pair of
subspaces is determined by

~~~text
(dim R1, dim R2, dim(R1 intersection R2)).
~~~

Conversely, two ordered pairs with the same triple admit bases adapted to the
two subspaces and their intersection, hence lie in the same orbit.  There are
20 feasible triples for a three-dimensional space.  Each has a coordinate
representative, so the program's 20 monomial masks represent every arbitrary
uniform quadratic relation system in this family, rather than only the
monomial systems.

Every searched algebra is representation-infinite: its radical-square-zero
quotient has a three-arrow Kronecker component in the separated quiver.

## Computation

The Rust/QPA harness enumerated all indecomposable right modules through the
stated total vector-space dimension.  For each source module it closed the
indecomposable syzygy types under first syzygy.  Ext vanishing against each
target was then checked on every type in this finite closure, controlling all
positive degrees rather than only a finite initial Ext range.

Across all 20 orbit representatives through summand dimension four, the
program found:

~~~text
2,964 indecomposable occurrences
   41 self-orthogonal occurrences
    6 mutually compatible pairs
    0 compatible triples
    0 unresolved closures
~~~

The seven orbit types in which `R1=V` or `R2=V` were extended through summand
dimension five.  They contributed:

~~~text
4,562 indecomposable occurrences
   25 self-orthogonal occurrences
   12 mutually compatible pairs
    0 compatible triples
    0 unresolved closures
~~~

The maximum number of self-orthogonal indecomposables in one representative
was three in the dimension-four run and four in the dimension-five run.  The
compatibility graphs remained triangle-free.

The dimension-four output was byte-identical to an earlier run.  The seven
dimension-five rows exactly matched the union of two earlier independently
executed split batches.  The durable hashes are:

~~~text
4b574defa5728adf1c8142fa097fe7a630cd4ed35fd9c4432df26e9cd809e2ae
94bc2c3dfcabe39dc182d24f8c59a174a53899dfee0b5814ed23dec590a14f78
~~~

Complete dimension-six enumeration of the radical-square-zero representative
and focused Auslander--Reiten transforms were stopped without output after
explicit runtime bounds.  They support no mathematical conclusion and are
not part of the verified scope.

## Canonical implications

This excludes a boundedness counterexample through summand dimension four for
every algebra in the three-arrow Kronecker-return radical-cube-zero family,
including arbitrary quadratic relation subspaces.  When one of the two
quadratic relation spaces is full, the exclusion reaches summand dimension
five.  It does not address larger modules or other rank-two quivers.
