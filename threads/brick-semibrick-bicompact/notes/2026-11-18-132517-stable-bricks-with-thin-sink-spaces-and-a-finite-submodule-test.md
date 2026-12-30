# Stable bricks with thin sink spaces and a finite submodule test

Date: 2026-11-18T13:25:17+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Fix a top and socle partition X,Z of a basic finite-dimensional
algebra A over an algebraically closed field. Put C=eAe, B=fAf
and H=fAe for the corresponding sums of vertex idempotents. Use
modules generated on X and cogenerated on Z as in the
[partition theorem](2026-11-18-130746-top-and-socle-partitions-for-the-all-wide-criterion.md).

**Theorem.** Suppose all sink vertex dimensions of such a module are
at most one. Every nonzero indecomposable is stable for a strictly
signed integral weight, with arbitrarily prescribed positive rational
source weights up to common scaling. Infinitely many nonisomorphic
indecomposables with these sink bounds give infinitely many bricks
stable for one integral weight at one ordinary dimension vector.
No semisimplicity of the restriction to the sink algebra is needed.
The dual statements hold with thin source spaces.

When the sink restriction is also semisimple, a finite recursive test
decides whether there are infinitely many such indecomposables. Its
parameters are subquotients of fixed C-modules and ordinary spaces
of C-linear maps. A positive-dimensional parameter space gives the
stable family itself.

## Stability with prescribed source weights

Write U_x for the source spaces, Y_z for the sink spaces, and J for
the set of sinks with Y_z=k. Via the [hereditary restriction](2026-11-18-131917-stable-families-from-the-hereditary-quiver-of-a-top-and-socle-partition.md)
regard U_x as a subspace of ⊕_{z∈J} Homₖ(H_zx,k). For S⊆J denote by
U_x(S) its intersection with the summands labelled by S. Choose
positive rational numbers p_x and set

    g(S) = Σₓ p_x dim U_x(S).

An endomorphism of the hereditary representation is determined by its
scalars on J and exists exactly when their coordinate action preserves
each U_x. Full faithfulness identifies these with the A-endomorphisms.
An endomorphism with two distinct scalar entries gives a nontrivial
coordinate projection by polynomial interpolation. The representation
is indecomposable precisely when no proper nonempty S⊂J gives such a
projection. Since all p_x are positive, this is equivalent to

    g(S)+g(J∖S)<g(J)  for every proper nonempty S⊂J.                (1)

The equality in the decomposable case means
U_x=U_x(S)⊕U_x(J∖S) at every x. In particular indecomposables are
bricks. The active set J is nonempty for a nonzero module.

The function g is supermodular, since intersecting with two coordinate
subspaces and adding the results gives a subspace of the intersection
with their union, and the two intersections meet over their common
coordinates. For each permutation of J assign each z the increment of
g when z is added to its predecessors in that permutation. Let γ_z be
the average of this increment over all permutations. Then Σγ_z=g(J).
For every S, supermodularity implies that the sum of the increments
at its vertices is at least g(S): removing the intervening vertices
outside S can only decrease each increment. For a permutation putting
S last the sum is g(J)−g(J∖S), strictly greater than g(S) by (1).
Thus Σ_{z∈S}γ_z>g(S) for each proper nonempty S. All γ_z are positive
by this inequality on singletons, or by g(J)>0 when |J|=1.

Assign weight p_x at x and −γ_z at z, with arbitrary negative values
on inactive sinks. A subrepresentation with sink set S has source
spaces contained in U_x(S). The strict inequality proves stability
when S is nonempty and proper. With S empty the subrepresentation
is zero by column injectivity. With S=J a proper subrepresentation
has strictly less source weight. This proves stability for Q and A.
For fixed p the dimensions of all U_x(S) have finite ranges since
each joint column ambient space is bounded by Σ_z dim H_zx. Thus
both the ordinary vector and the constructed weight have finite
ranges. An infinite family has an infinite subfamily with both fixed.
Clearing denominators gives integral weights.

## Semisimple sink action and the initial submodule lattices

Pass from the triangular algebra C⊕H⊕B to C⊕H′⊕(B/rad B), where
H′=H/(rad B)H. Its modules in the partition are exactly those with
semisimple B-restriction. For each z put G_z=Dₖ(e_z H′), a left
C-module. At active sink spaces of dimension one, the columns together
give a C-submodule U⊆⊕_{z∈J}G_z. Conversely evaluation gives the cross
action of H′ from such a submodule. Generation means that each of its
labelled projections is nonzero. Two submodules give isomorphic modules
exactly when they differ by a scalar change at each sink. It is
convenient to include zero projections and to omit their labels when
forming the corresponding generated object.

If some G_z has infinitely many submodules, the case of that sink
alone supplies the stable family. This can be checked at the finite
vertex set of C. The submodule lattice of G_z is finite precisely
when each (G_z)_x is uniserial over e_xCe_x, including the zero
module. In that case a submodule is a choice among its finitely many
local radical powers at each x satisfying the off-diagonal invariance
conditions. Conversely an incomparable local pair gives infinitely
many local submodules of one dimension by taking simple lines modulo
their intersection, as in the [local radical quotient test](2026-11-18-132206-signed-stability-from-missing-projective-classes-and-critical-partitions.md).
The global submodules they generate have those exact x-coordinates.
This decides the initial case and gives finite lists when the test
continues.

## Adding one labelled sink

Process the sinks in any order. Assume that submodules in the preceding
direct sum have a finite list up to the coordinate scalars and choose
one representative P. Split it according to the indecomposable pieces
of its labelled module, writing P=⊕_a P_a as C-modules. The pieces
have disjoint sets of active labels. At those labels the torus elements
preserving P act by one independent scalar on each P_a. Indeed any
nonscalar action on a piece gives a coordinate projection, as in (1).
Conversely every choice of these scalars preserves the direct sum.

Let G stand for the new G_z. A submodule of P⊕G projecting onto P has
a projection L⊆G and an intersection K⊆L with the new summand. With
T=L/K it is uniquely of the form

    { (u,y) ∈ P⊕L : f(u)=y+K }

for a surjective C-map f:P→T. This follows by assigning to u the
coset of any of its lifts. For each pair K⊆L in the finite lattice,
and each set I of pieces on which f is to be nonzero, write
f_a:P_a→T for its components. When T≠0 the set of isomorphism classes
for these fixed choices is the jointly surjective open subset of

    ∏_{a∈I} ℙ Hom_C(P_a,T).                                         (2)

In fact the scalars preserving the old labelled submodule rescale
each f_a independently. A scalar on the new sink just rescales all
components together. There is no other identification because the
new sink has one dimension and its scalar does not change K or L.
Joint surjectivity is an ordinary full-rank condition on the assembled
linear map. Nonemptiness is decided by checking its maximal minors
as polynomials in coordinates of the indicated Hom spaces. For T=0
the only object for these choices is the split one.

If (2) is nonempty and has positive dimension, it gives an infinite
family. The pieces outside I split off. The remaining labelled
submodule with the new sink is indecomposable: preservation of its
graph forces the scalar at every a∈I to equal the new sink scalar,
since f_a is nonzero. Its vector is fixed by K and the P_a, and the
first part gives a common signed stable weight on an infinite subfamily.
If every nonempty space (2) is zero-dimensional, each supplies just
one class, and the finite list for the next step is now determined.
At a stage with an infinite family, all later sinks may be set to zero.
There are only finitely many stages. Inflation and the partition
correspondence give the ordinary A-modules in the stated conclusion.

For two distinct sinks this gives a particularly simple obstruction.
A common nonzero subquotient T of their two coefficient modules with
dim End_C(T)≥2 already yields a stable family. Choose P in the first
coefficient with an epimorphism P→T and K⊆L in the second with L/K=T.
Composing the epimorphism with the automorphisms of T varies its
projective class. Those automorphisms are open in End_C(T), hence
give infinitely many projective classes in (2). This construction
also applies in a vertex corner before extending back with a small
strict-sign perturbation as in the local radical quotient test.

## Canonical implications

At any candidate algebra one can detect every stable-family obstruction
coming from a semisimple, multiplicity-free sink side by this finite
test. Its dual treats the source side. The remaining multiplicities
matter even for hereditary algebras. For instance in the bipartite
extended Dynkin graph D̃₅ the two degree-three vertices are adjacent,
and each has coefficient two in the null root. Each side contains one
of them. A brick with all dimensions on either side at most one has
bounded vector by its joint columns or rows, and its vector cannot be
a nonzero multiple of the null root. The positive-semidefinite
hereditary form is then positive, so the brick has the unique open
orbit at its vector. Thus both thin-side lists are finite although the
null-root family is stable. This is the tame case of the partition
quiver theorem. For a prospective counterexample the unresolved
problem is to control the matrix changes of bases at repeated
multiplicities on a wild hereditary component.
