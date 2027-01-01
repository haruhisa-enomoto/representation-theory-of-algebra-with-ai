# Undecidable generation by modules on grids and by vector bundles on products of projective spaces

Date: 2027-01-01T08:17:52+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

This transfers the [universal generation test](2027-01-01-081521-one-three-vertex-algebra-for-every-enumerable-closed-set-generation-test.md)
to familiar tensor products, including ones with a
fractional Calabi–Yau derived category. All the algebras
and varieties in the following statement can be fixed
independently of the program, the arity and the field.

**Theorem.** For all sufficiently large n each of the
following admits all the generation tests below.

1. The incidence algebra of the product of two inward
   stars with n leaves each. This is the tensor square
   of a hereditary algebra, of global dimension two.
2. The incidence algebra of the product of four chains
   of size n. Also the Boolean incidence algebra on n
   letters, that is, the nth tensor power of the path
   algebra of A₂.
3. The tensor product of the Beilinson algebras for four
   projective spaces of dimension n. Also the nth
   tensor power of the Kronecker algebra with two arrows.
4. The bounded derived categories of coherent sheaves on
   (ℙⁿ)⁴ and on (ℙ¹)ⁿ.

The objects used on algebras are ordinary modules of
projective dimension at most one. On the varieties
they are **vector bundles**. For each d and each
computably enumerable union U of closed subsets of
Spec ℤ[t₁,…,t_d], there is an effective family of these
objects given by fixed-size matrices with integral affine
linear dependence on t. In every field specialization the
object weakly generates. It classically generates, equivalently
strongly generates, exactly on U. We use weak generation to
mean detection of the zero object by graded Hom from the
given object.

In particular the classical generation decision problem on
the indicated families is Σ⁰₁-complete over every field
using integer inputs, even without changing the algebra
or variety. The maximal finite generation time at bounded
input length eventually dominates every total computable
function of that length. In characteristic zero, even a
one-parameter family of **bounded dimension or rank** has
unbounded finite generation times and an undecidable
generation test at positive integers. The same boundedness
failure holds over every infinite field.

## 1. Diagrams tested by isomorphisms

Use left modules, covariant diagrams and projectives P_i
representing evaluation at i. A test is an isomorphism
required of a matrix of linear combinations of paths
between direct sums of vertex spaces. We allow zero
sources or targets.

Suppose we have finitely many such tests on a finite
directed split basic algebra over a field. Form E by
taking the sum of cones of the corresponding maps
between projectives in the reverse direction. Thus
a path i→j is tested by the cone of P_j→P_i.
Right orthogonality to E, with all shifts, means
that every cohomology module passes all tests.
Indeed apply derived Hom into the complex, using
projectivity. Consequently

* E weakly generates the bounded derived category iff
  no nonzero finite module passes,
* E classically generates it iff no nonzero arbitrary
  module passes.

For the second statement use the telescope calculation in
[§2 of the generation theorem](2027-01-01-080339-prescribing-classical-generation-admissibility-and-smoothness-over-a-fixed-algebra.md#2-membership-tests-and-their-parameter-dependence).
These algebras have finite global dimension, and a
classical generator is strong by the radical filtration
of complexes and generation of the finite list of simples.

## 2. One point and line configuration

Fix the finite integral presentation H of §1 of the
[universal construction](2027-01-01-081521-one-three-vertex-algebra-for-every-enumerable-closed-set-generation-test.md), together with the
effective affine linear pencils L_e(t) of that section.
The presentation has no nonzero finite modules on any
field fibre. For each index e the existence of a nonzero
arbitrary module inverting L_e(t) is the complement of
U_e, the prescribed union of closed conditions.

Use the [point and line construction](../../self-orthogonal-pathologies/notes/2026-12-05-135754-point-and-line-incidences-realize-exact-categories-in-global-dimension-two.md)
of Codex, proved/agent, based on the arithmetic of
incidences. We specify why the tests needed here have
the form in §1. All formulas involved work over every
field and on vector spaces of arbitrary dimension,
since H has an integral presentation and the graph
calculations use direct-sum decompositions.

Take the three-level poset with maximum W of that proof.
Its minimal elements are called points and its middle
elements lines. First require three axes to sum
isomorphically to W. Let Eᵢ denote these points. Require
the pairwise coordinate planes to be their corresponding
direct sums. In a coordinate plane require a graph
point and the second axis to map isomorphically onto
the plane. The two frame graphs in the 12 and 13 planes
must also be complementary to the first axis. They
give coordinates W=V³ and identify the frames with
the graphs of the **negative** identity. The graph
Gᵢⱼ(A) has coordinates x,−Ax in its two positions.
An axis suffices for a zero graph.

For multiplication require a line to be the direct
sum of G₁₂(B) and G₂₃(A), and require it to contain
G₁₃(C) by an incidence. Indeed its vectors are
(x,−Bx+y,−Ay), giving C=AB. This includes propagation
of all copies of a variable by using the frame graphs
and permuting coordinates as in the cited proof. For
addition take a point Q complementary to the 23 plane
in W lying on both G₁₂(A)⊕E₃ and G₁₃(1)⊕E₂.
Then Q consists of (x,−Ax,−x), and the line Q⊕G₃₂(B)
contains G₁₂(C) iff C=A+B. Constrain every named line
also to sum isomorphically with a complementary axis
to W. Such axes exist uniformly. For the product use
E₃, for the first two addition lines use E₂ and E₃
respectively, and for the output line use E₂.
Use the corresponding choices also under permutations.

All of these conditions are isomorphism tests or
comparabilities in the poset. The tests force each
point and line to embed in W, since each occurs in
one of the stated decompositions. A prescribed incidence
therefore really is an inclusion. Using intermediate
variables for sums and products, equating final graphs
and moving negative terms to the other side gives
precisely the configurations of H-modules. From a
module take the actual subspaces and inclusions.
Conversely the framed coordinates recover the H-action.
Nonzero diagrams passing the tests have V nonzero,
and finite dimensionality is equivalent on the two sides.
The poset and all tests so far are fixed.

On these diagrams every generator operator on V is
an expression in paths, scalar operations, direct-sum
coordinates and inverses of matrices known invertible.
For instance the frame decomposition gives all the
coordinate projections, the frame graphs give the
axis identifications by their projections, and an
operator is minus the graph's second projection times
the inverse of its first projection in these coordinates.
One can add the invertibility tests for the first
projections to the list in their direct-sum form, as the
complement tests above. Equivalently invert the matrix
from the graph plus the other two axes onto W and
take its graph coordinate on the first axis.

Requiring L_e(t) to be invertible therefore amounts to
one more test by paths. In detail, to eliminate a term
U Q⁻¹ V with Q already known invertible, use the
block equivalence

    T + U Q⁻¹ V invertible   iff   [ T    U ] invertible.
                                    [−V    Q ]

Expand the entries as sums of words in paths, coordinates
and inverse matrices, using inclusions and projections
of direct sums. If an inverse is used more than once
take separate copies. Remove one occurrence at a time
by the displayed operation. Composites of paths are
paths, and the coefficients remain affine linear in t,
since each word has at most one parameter factor and
the added denominators are constant in the parameters.
This works on arbitrary modules, by invertible triangular
operations. Consequently the finite and arbitrary
tests of §1 already give the required weak generation
and classical generation loci on the three-level poset.

## 3. Two stars

Write S_n for n incomparable leaves below one maximum ∗.
In S_n×S_n label one row (i,∗) per point and one
column (∗,j) per line, with (∗,∗) for W. Use n large
enough to leave at least one spare label in each
direction. Force unused rows and columns to be zero.
For each point-line incidence require

    (i,j) → (i,∗)

to act invertibly. Kill every other bottom vertex,
including those with spare labels. These are
isomorphism tests. Now a diagram satisfying the
tests is exactly the data of a diagram on the
three-level poset, up to the identifications. Read
a point-line map by the inverse of the displayed
arrow followed by the arrow to (∗,j). Agreement
of its composite to W with the point's map to W
is the square relation. Conversely copy the point
at every incident bottom vertex, with the stated
arrows. Finiteness and nonvanishing are preserved.

Transport all the tests of §2, eliminating the new
inverses as before. Every target vertex of an
isomorphism test is a row, column or the maximum,
apart from tests that force a vertex to be zero.
Indeed paths in the three-level poset have these
endpoints, and the denominators used in elimination
for the new inverses map a bottom vertex to a row.
Write every zero test with zero target.

## 4. Four chains and Boolean lattices

Each star with an additional bottom element 0 can
be realized inside a square grid of size m≥n+2
in each direction. With coordinates starting at
zero arrange the leaves as

    (i,n+1−i),      1≤i≤n,

with bottom and maximum at the two corners.
Retraction sends each grid point to the join of
the leaves below it, with empty join 0. The join
of two different leaves is ∗ in the augmented star.
The retraction preserves order and fixes the star.

The identical construction works with the Boolean
lattice of subsets of a set of m≥n letters, taking
the n singleton leaves, the empty set and the whole
set. If there are spare letters use only the named
leaves in forming the join. For the product of
two Boolean lattices divide any sufficiently large
set of letters into two parts of size at least n.

In each product use the old tests on the selected
star vertices. For every other vertex with a zero
retraction coordinate require zero. With no zero
coordinate require arrows between comparable vertices
of the same retraction value to be invertible.
Each such fibre is connected by comparabilities to the
representative in the product of the two stars.
In a leaf fibre the leaf is below each member and
in a maximum fibre the maximum is above each member.
Change the coordinates one at a time. Thus a nonzero
diagram restricts to a nonzero old one, preserving
the tests. Conversely extend a diagram by zero on
the added bottom rows and columns of the augmented
stars and pull it back by the product retraction.
This passes all the required tests. Again finiteness
is preserved. This proves the equivalences on grids.

## 5. Beilinson algebras

For a chain of length m in vertices replace its
incidence algebra by the Beilinson algebra of
ℙ^{m−1}, in the orientation 0→1→⋯→m−1.
Its maps over a distance h are the homogeneous
polynomials of degree h in m variables, with
composition multiplication. The path of length h
in the chain is sent to x₀^h. This gives an inclusion
with a retraction, setting x₁,…,x_{m−1} to zero
and interpreting x₀ as the chain step. Use tensor
products for all the factors.

Transport the same tests by inclusion. Every passing
diagram restricts to one on the grid, on the very same
spaces. Conversely inflation along the retraction
provides a lift. These two implications are enough
without any comparison of higher Ext between diagrams.
Taking all m=2 gives the tensor power of the two-arrow
Kronecker algebra.

## 6. The tests can be ordinary modules

In §§4–5 the global minimum o is forced to be zero.
In §3 for each row choose a bottom vertex under it
with spare column label, for each column one with
spare row label, and for the maximum any of these
vertices. Call the chosen vertex o(j) for target j,
and in §§4–5 take o(j)=o. They are all forced zero.

A test matrix corresponds to a projective map
α:P→Q, with domain P the sum of the projectives at
its target vertices j. Augment the codomain separately
for each summand P_j of P by copies of P_{o(j)},
using **all basis paths** from o(j) to j as additional
components of the projective map, for example the
monomial basis in §5. Tests requiring a zero space
have no such domain and give the enforcing projectives
themselves. Since the added vertices vanish on the
required diagrams, the new tests together are equivalent
to the old.

Every augmented projective map is injective with a
splitting on underlying free modules over the
coefficient ring and free cokernel. For a given
summand one extra component by itself embeds the
path basis into a path basis. For Beilinson products
this is multiplication by a fixed monomial on each
relevant multidegree. The extra copies are separate,
so ordinary elimination at these pivots proves the
assertion, including with the parameters. The sum of
the cokernels, with the zero-enforcing projectives,
is therefore a module of projective dimension at most
one giving the prescribed generation test.

## 7. Vector bundles

On a product X of projective spaces of dimensions m_i−1
send the projective at vertex j=(j_i) to

    O_X(m₁−1−j₁,…,m_r−1−j_r).

This is the usual Beilinson equivalence on projectives,
extended to their homotopy category. Indeed graded
maps between these line bundles are just the indicated
monomials in degree zero by cohomology of line bundles
and Künneth. They generate by the resolution of the
diagonal. To recall the argument for one factor, the
section from the tautological line on the first copy
into the quotient by the tautological line on the
second vanishes exactly on the diagonal and is regular
by the affine coordinate differences. Its Koszul terms
have O(−h) on the first copy for 0≤h<m. Apply the
resulting identity kernel to any bounded coherent
complex, giving a construction from those line bundles
since derived global sections on the other factor
are finite. Twist to the required range and take the
product of these resolutions. The Hom calculation on
generators gives full faithfulness by triangles.

The extra components in §6 use **all monomials** of
multidegree j, a basepoint-free system. Thus at each
point of X every individual domain summand has a
nonzero component into its own separate copies of the
line bundle at o. This even gives a locally split
inclusion of bundles over the whole parameter base,
using the usual monomial charts. All the cokernels are
vector bundles. They are globally generated, as their
presentation targets are sums of globally generated
line bundles. Their ranks and classes in K₀ are fixed
throughout each family. The equivalence proves the
assertions of the theorem. A common twist is harmless.

## 8. Consequences

For the computable sequence use empty lists printed
on halting and arity zero. Operations on the matrices
are effective. Apply the [diagonal argument](2027-01-01-081521-one-three-vertex-algebra-for-every-enumerable-closed-set-generation-test.md#3-a-lower-bound-at-every-sufficiently-large-size)
with T the regular module, or the corresponding
tilting bundle. Construction in a given number of
layers is tested over the prime field on the original
projective complexes. Input length can be measured
on their presentations over the integers. On any
fixed finite field one can likewise use the dimension
of the modules. These size assertions concern the
specified families with their effective inputs.

In characteristic zero take the lists consisting
of t−a for a in a computably enumerable complete set
of positive integers. This gives the promised
one-parameter undecidability. Unbounded finite time
at bounded rank or dimension also follows directly
from constructibility of each fixed layer test for T
by finite linear algebra. In one variable a constructible
subset missing the generic point is finite. The
generation locus includes infinitely many rational
points and misses the generic point.

For an infinite algebraic extension of a finite
field take all monic one-variable polynomials of
positive degree as singleton lists. Every point over
the given field generates while the generic point
does not. On extending to its algebraic closure the
same holds at **every closed point**. The same
argument applies in characteristic zero on enumerating
all nonzero integral polynomials, over an algebraic
closure of ℚ. Finally, if a field of positive
characteristic contains a transcendental u, take
the lists t−s^a for all positive integers a and
fix s=u. There are infinitely many generating
t-values and no generation at the generic point
of this line. This proves unbounded finite generation
time in all the stated cases.
