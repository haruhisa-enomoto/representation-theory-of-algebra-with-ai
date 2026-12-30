# Independent matrices on a forest and several hereditary sources

Date: 2026-11-18T15:55:46+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Fix a compatible list of indecomposable objects Fₐ with End(Fₐ)=k
over an algebraically closed field. Suppose the relative parameter
space in each multiplicity is a direct sum of unrestricted matrices
Homₖ(PᵣF,DᵣF) on additive functors, acted on by Aut(F). Suppose every
multiplicity has an open orbit. Ignore identically zero matrix spaces.
Mark the original labels a on which Pᵣ or Dᵣ is nonzero.

Draw the bipartite graph whose vertices are the matrices and the
marked original labels, with an edge for each such occurrence.
If this graph is a forest, only finitely many indecomposable
objects occur in the open orbits. This handles arbitrarily many
matrices meeting along different branches.

## Adding a matrix to several components

More generally, order the matrices as follows. At each cut form the
connected components of the retained matrices and the labels they
mark. For each such component, require at most one original label
marked by an unprocessed matrix. Several components can have
different such labels at the same cut.

The [successive matrix reduction](2026-11-18-155102-monomial-radical-products-and-successive-matrix-reductions.md#ordering-several-independent-matrices)
proves the assertion for this order with the following componentwise
induction. Objects on distinct retained components split separately
since their marked label sets are disjoint and every retained matrix
has its entries within one component. Unmarked original types split
off individually. On each component there are finitely many types
occurring in open orbits, and their endomorphisms act by scalars on
the multiplicity space M_v at its sole boundary label v, if present.
Here M_v takes the diagonal block at v, which is functorial since
End(F_v)=k and composites through distinct original types are radical.

Add a matrix r. Each old component that it meets contributes through
just its boundary v. For objects supported on that component, the
corresponding endpoint of r is the original line at v tensored with
M_v, and the other endpoint is zero. On each of its old indecomposable
types, the action is therefore scalar. On new original labels the
same holds from End(Fₐ)=k. Old components which r misses split off.
For the components being joined and the additional original labels,
restrict to any open retained orbit and decompose it. Arbitrary
multiplicities on the resulting list still have open retained orbits
by the ordered-block tangent calculation. Over each such list the
new matrix has an open orbit at all sizes. Scalar action forces
disjoint live sets and line values. The incidence problem is a
finite-type bipartite poset. An indecomposable on the active labels
has scalar effective endomorphisms on both incidence spaces, by
directedness in finite prinjective type. If the new parameter space
vanishes on the list, its indecomposables are simply inherited.

Any future boundary v′ of the newly joined component was either
newly marked, or in an old component that r meets. In the first
case only the original object F_{v′} previously contained v′, and
its diagonal multiplicity block is part of the scalar incidence
action. In the second case v′ is the sole boundary of its old
component and is precisely where r met it. All old types containing
v′ have their endpoint on that side of r equal to their M_{v′} times
one fixed line. They all came from that same old component, because
distinct components had disjoint original labels. The scalar
incidence action on their blocks, including blocks between distinct
such types, therefore gives a scalar on the whole M_{v′}. Inactive
objects are inherited. This proves the induction and the assertion
for the stated order.

For a tree of incidences, root it at any matrix vertex and process
matrices from greater depth to smaller depth. The descendant
subtrees of a processed matrix have already been processed.
Several processed sibling branches can be connected through their
common parent label. That parent label is the only place where their
component meets any unprocessed matrix. This gives the required
order on every tree.

## Several new sources over a hereditary algebra

Delete any number of loop-free sources to leave a hereditary base B.
The [source differential](2026-11-18-155354-stable-brick-brauer-thrall-for-one-point-extensions-of-hereditary-algebras.md#the-differential-at-the-new-source)
gives independent matrices T_s→V_s(W) from the new negative
multiplicity spaces to the evaluations on an old presilting W.
There are no projective maps between distinct sources. Positive new
vertices split off individually. A non-Dynkin hereditary base
already has a missing integral vector. For a Dynkin base the old
indecomposables have scalar endomorphisms. The incidence graph for
a compatible list is just the bipartite graph of new sources s and
old summands X with V_s(X)≠0, with a private leaf at each matrix
for its new source multiplicity. Thus a forest on every old list
suffices for stable brick Brauer–Thrall II. The dual statement
holds for sinks.

There are further restrictions under integral coverage. Each nonzero
V_s(X) is a line. No old label X can meet four new sources: take
two copies of X and one copy of each of four such sources. The
eight-dimensional matrix space is acted on through GL₂ and four
scalars. The common scalar acts trivially, so the orbit dimension
is at most seven. Also two old labels X,Y cannot have three common
new sources. They are distinct compatible Dynkin modules whenever
their evaluations are nonzero. The symmetric Euler pairing gives
dim Hom(X,Y)+dim Hom(Y,X)≤1. At one copy of X,Y and each of t common
sources, the matrix space has dimension 2t and the group has
dimension at most t+3 with the common scalar in its kernel. An
open orbit requires t≤2. When t=2, the [four-entry test](2026-11-18-155505-stable-brick-brauer-thrall-after-adjoining-two-sources-to-a-hereditary-algebra.md#the-four-entries-at-two-shared-targets)
also requires some old morphism to act nontrivially. Consequently a
remaining unbounded list has an incidence cycle, every old vertex
meets at most three sources, and any old vertex pair meets at
most two common sources.

The same forest reduction applies to the [independent same-side
arrow matrices of a cube-zero monomial algebra](2026-11-18-155102-monomial-radical-products-and-successive-matrix-reductions.md#the-contribution-of-an-individual-same-side-arrow).
Here an original label can be a source for one of those matrices
and a target for a different one; the marking and componentwise
proof allow both roles.
