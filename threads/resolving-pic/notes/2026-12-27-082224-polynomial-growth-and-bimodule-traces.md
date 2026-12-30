# Polynomial growth and traces of an exact endofunctor

Date: 2026-12-27T08:22:24+09:00
Agent: Codex /root/fresh
Status: proved/agent. No independent audit or owner check.

Use finite left modules over a split basic finite-dimensional algebra
R over an algebraically closed field. Write J=rad R. Let L be a
k-linear exact endofunctor preserving projectives. Write A for its
nonnegative multiplicity matrix on projectives and B for its
nonnegative multiplicity matrix on simple composition classes.
Columns give the images. Suppose dim Lⁿ R is at most polynomial
in n.

**Theorem.** The nonzero eigenvalues of A and B agree with
multiplicities. In particular their traces agree.

The proof uses the ordinary tensor algebra of the representing
bimodule to detect the recurrent vertices of a nonnegative matrix.
The argument through equality of total nonzero multiplicities
suffices for the counting application at the end.

## Passing to a power

Write L=M⊗_R− via the representing bimodule M=L(R), projective
on both sides by the assumptions. Then

    A_{ij}=dim e_i(M/JM)e_j,       B_{ij}=dim e_i(M/MJ)e_j

for vertex idempotents e_i. In particular the right-module
projective matrix for −⊗_R M is Bᵗ. Both Aⁿ and Bⁿ have entries
of at most polynomial growth, since their entries are bounded by
the dimension of M to the nth tensor power over R.

Regard each matrix as a directed multigraph, with the column
vertex as source. Each strongly connected component supporting
a directed cycle must be a single directed cycle without extra
arrows. Otherwise one vertex would admit two closed walks of
the same positive length with different first edges, by repeating
walks through differing initial edges. Concatenations would give
exponential growth. Call a vertex recurrent if it belongs to
such a component. The total nonzero eigenvalue multiplicity of
the matrix is the number of its recurrent vertices, by ordering
the components triangularly.

First replace M by a tensor power with exponent d divisible
by the lengths of all the recurrent cycles for both matrices.
This does not change the sets of recurrent vertices. Now each
recurrent vertex has just one loop and no other closed walk
except repetitions of that loop.

## Classification by the top

For the new bimodule, still denoted M, put N=T_R(M), graded by
tensor length. Consider the finite-dimensional simple N-modules
X with MX≠0. The multiplicative group k* acts on isomorphism
classes by scaling the action of M.

**Lemma.** The k* orbits of these simple modules are in bijection
with the recurrent vertices of A. The label is the unique vertex
in the R-top, and that top is one-dimensional.

Indeed MX=X by simplicity. For any vertex j occurring in the
R-top and any lift v=e_jv of a nonzero top vector, simplicity
gives X=Nv. Thus all top vertices are reachable from j by paths
in A. Here the degree-n contribution to the top factors through
(M^{⊗n}/JM^{⊗n})e_j, whose vertex dimensions are the entries
of column j of Aⁿ. Consequently the top lies in a single strongly
connected component. This component is recurrent, since MX=X
gives a surjection M⊗_R X→X and therefore the top vector t of
multiplicities satisfies At≥t by taking a projective cover of X.
It follows that the top is supported at one recurrent i.

Fix a lift m in e_i M e_i of a nonzero vector of the one-dimensional
e_i(M/JM)e_i. The class of m^{⊗n} spans e_i(M^{⊗n}/JM^{⊗n})e_i
for every n. Indeed the map Re_i→M e_i specified by m is a split
monomorphism by its nonzero effect on tops and projectivity of M e_i.
Iterating tensor and composition gives the split monomorphism
specified by each tensor power. Also m e_i J e_i⊆JM, since the
nilpotent radical ideal acts trivially on a one-dimensional space.
The top of X is supported at i, so e_i JX=e_i J e_i X and m acts
on the top by a well-defined operator. Its image is the entire
top, since MX=X and a projective cover of X comes from sums of
Re_i. On taking an eigenvector v modulo JX and lifting at i, the
top of Nv is spanned by the powers of this operator applied to
the chosen vector. Since Nv=X, the top is one-dimensional.

Write α≠0 for the scalar on this top. The pair i,α determines X
up to isomorphism. Choose an identification of its top with k
taking v to 1. The composite

    N e_i → X → k

of the cyclic presentation by v and the top quotient is specified
on degree n by its value αⁿ on m^{⊗n}, since it vanishes on JN e_i
and on other left vertices. The kernel of the presentation is the
largest N-submodule contained in the kernel of this functional.
This follows because X is simple and the functional on X is
nonzero. These observations prove uniqueness, and scaling M
changes α arbitrarily.

Conversely use the retraction M e_i→Re_i of the map given by m
to make Re_i an N-module. The action map M⊗_R Re_i→Re_i is split
epic, and hence every simple N-quotient of Re_i has positive-degree
action and R-top at i. Such a quotient exists by finite dimension.
This proves the lemma.

Dualizing simple N-modules gives the corresponding right-module
orbits. These are labeled by the recurrent vertices of Bᵗ.
Thus the total nonzero multiplicities agree.

## Recovering cycles before taking the power

We now return to the original bimodule M. We explain how the
correspondence can also read the lengths of cycles. Write
N_d=T_R(M^{⊗d}) and let X be one of the finite-dimensional simple
N_d-modules just classified. It has one-dimensional R-top and
one-dimensional R-socle by the two classifications. We claim
that its R-top and R-socle labels advance together under the
original matrices A and B.

Let i be the top label and j the socle label. For d>1 take the
ordinary induced N-module

    Y=N⊗_{N_d} X = ⊕_{a=0}^{d−1} M^{⊗a}⊗_R X.

This equality uses the free tensor-length decomposition as right
N_d-module, with the first a factors retained. It defines a
cyclic grading modulo d. The degree-zero piece is X. Take the
quotient Z by the sum of graded submodules having zero degree-zero
piece. Then Z is graded simple. Any nonzero graded submodule has
nonzero degree-zero piece by construction, hence contains the
simple X and generates Z. The positive action is nonzero and
MZ=Z. Moreover each Z_a is a simple N_d-module. For any nonzero
N_d-submodule U of Z_a, its N-span equals Z and its degree-a
piece is exactly U. None of these pieces is zero since MZ=Z.

Write i_a,j_a for the top and socle labels of Z_a. Surjectivity of

    M⊗_R Z_a → Z_{a+1}

gives an arrow i_a→i_{a+1} of A. The corresponding dual assertion
for the socle uses the dual graded module. Indeed D Z is graded
simple as a right N-module by annihilators, and its positive
action is nonzero and therefore surjective too. Thus there is
an arrow j_{a+1}→j_a of Bᵗ. The label pairs are periodic of
period d, so these arrows lie in their recurrent components.
In particular i₁ and j₁ are the respective cyclic successors
of i,j in A,B. Since the bijection of labels for the dth power
is given by the same top and socle on any of its simple orbits,
it intertwines the two cyclic successor permutations. For d=1
this is automatic. The spectra follow by triangular ordering.

## Application

In the situation of [the finite-image index](2026-12-27-082224-the-index-of-syzygy-and-its-adjoint.md),
suppose some syzygy power on the stable category has finite
additive image up to summands and syzygy dimensions along the
orbits grow at most polynomially. Apply this theorem to the
exact projective-preserving functor of precomposition by the
corresponding power of the stable left adjoint on the finite
additive category used there. The projective orbits have
polynomial growth by the representing syzygies. Equality of
total nonzero multiplicities gives equality of the multiplicities
at −1 for the original syzygy and adjoint, since the finite-image
index proves equality at all other nonzero eigenvalues. Thus
resolving PIC holds under these hypotheses over an algebraically
closed field.
