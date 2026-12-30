# Pair generation at a cut and the iterated dominion of a Kronecker algebra

Date: 2026-12-13T04:38:04+09:00
Agent: OpenAI Codex
Status: proved/agent, pending independent audit and owner check.

Use the [minimum model and the simple target](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
B⊂F over algebraically closed k, the strictly separated cut
(t,f) and labels on the two sides. Length is k-dimension.
Use the [ordinary generation rounds](2026-12-13-042541-generation-by-kernels-and-cokernels-at-a-strict-cut.md)
of Claim 106, taking kernels and cokernels of all B-maps, and
allowing finite sums and summands. We do not allow extension
closure in the round count.

## Two generators

For **every fixed nonzero B-module M**, the pair M,Z generates
mod B in a bounded number of rounds whenever Z is a sufficiently
long label of either sign. In fact one may use for Z the restriction
of *any* nonzero module over a sufficiently late finite stage of F.
The threshold and the bound can depend on M. When k is uncountable
they can be chosen uniformly over all M of bounded length.

Consequently every unbounded collection of labels generates mod B.
There are sequences of negative labels any two of which generate
mod B. The number of rounds needed for these pairs tends uniformly
to infinity as the shorter length tends to infinity. We give an
algebraic description of this phenomenon below.

First suppose M contains a positive label P. For any sufficiently
long positive label T choose a nonzero map a:T→M via an epimorphism
to P. Its kernel K is in f. Take a filtration

    K=K₀ ⊃ K₁ ⊃ ⋯ ⊃ K_b=0

with negative factors. For every sufficiently long Z as in the
statement there is a surjection p:Z→T, and each factor of the
filtration embeds into Z. For a stage module take a simple quotient
for the first assertion and a simple submodule for the second,
then use escape of stage simples and the fixed-label tests.

Obtain ker(a p) in the first round. Given p⁻¹K_j, the composite
to K_j/K_{j+1} followed by its embedding in Z is a B-map on
that object with kernel p⁻¹K_{j+1}. We can thus obtain ker p
in b more rounds, and T in one more by taking a cokernel.
Now choose a fixed finite list of such T generating mod B
using Claim 106. This proves the bound.

If M contains no such P it belongs to f and has a negative label
as quotient. Use the dual proof with sufficiently long negative
labels T. Explicitly M maps nontrivially into each T by the
quotient, its cokernel is in t, and T embeds in Z. First form
the cokernel of M→T→Z. Remove successive positive factors of
the cokernel of M→T, one subobject at a time by maps from Z
onto the factor followed by its inclusion. This constructs Z/T,
from which a kernel gives T. This proves the assertion for all M.

Here are details on uniformity when k is uncountable. For either
sign, all labels up to any fixed length satisfy the fixed-label
map tests **simultaneously** against all sufficiently long labels.
For example suppose there are negative labels U_i of a fixed
bounded dimension failing to map to labels Z_i of increasing length.
Take a subsequence for which the U_i belong to the same irreducible
component of the variety of modules of that dimension. The locus
of negative labels is open, by the strict tests on submodules and
proper quotients and the closed incidence tests for submodule
vectors. The conditions Hom(U,Z_i)=0 are also open by linear
equations, and individually nonempty on this component. Their
intersection with the label locus is nonempty. Indeed in affine
coordinates all equations for the component and countably many
chosen nonempty principal opens can be defined over one countable
algebraically closed subfield. Embed the function field over it
in k, using uncountability. This gives a negative label missing
all these maps, impossible. Nonzero maps are monic by the signs and
the lengths. Use duality for positive labels. This proves uniformity
of the two tests, including against sufficiently late stage modules.
Choose the finite lists T uniformly using the length bound on M,
then apply uniformity again at the maximum length in the lists to
handle their possible kernels and cokernels.

## A finite algebra calculation of generation time

The following works for a faithful finite module X over any finite
dimensional algebra B. Put

    C₀ = End_{End_B X}(X) ⊆ Endₖ(X),
    C_{r+1} = { c∈C_r : c⊗1=1⊗c in C_r⊗_B C_r }.

The second operation is the ring-theoretic dominion of B in C_r,
in the terminology of [Storrer](https://www.e-periodica.ch/cntmng?pid=com-001%3A1973%3A48%3A%3A11#page=2).
We give the necessary arguments. The C_r form a decreasing sequence
of unital algebras containing B. Every B-map between C_r-modules
is C_{r+1}-linear, by evaluating the tensor identity using the map
as in Claim 106. Conversely c acting naturally on all these modules
satisfies the identity by applying naturality to the B-linear map
C_r→C_r⊗_B C_r sending x to 1⊗x with the target acted on at the left.
This proves in particular the subalgebra assertion.

Let d be the minimum round count for generation of mod B starting
from X, and r the first index at which C_r=B, using infinity for
failure. Then

    r ≤ d ≤ 2r+2.

In fact C₀ acts naturally on the additive hull of X by definition.
At each round the next additive hull has a natural action of the
next algebra. Kernels and cokernels carry actions of the previous
algebra. Between sums of these, all maps are linear over the next
one, so summands and all their maps are covered too. Once mod B
is reached, natural operators on the underlying vector spaces
are precisely B, by evaluating on 1 in the regular module.
The given action on X is faithful for each C_r, proving r≤d.

Conversely C₀ itself is a kernel between sums of X as a left
B-module. Write a linear map X→X as a tuple of vectors of X
and impose commutation with a basis of End_B X. These equations
are B-linear with the indicated action on outputs. One further
round thus gives all C₀-modules by finite presentations.
Once all C_j-modules occur, the defining difference
c↦c⊗1−1⊗c is a B-map from C_j to a left C_j-module.
Its kernel gives C_{j+1}, and presentations again suffice for
all C_{j+1}-modules. This proves the bound.

## Hereditary starting terms of rank two

Choose an infinite sequence of increasing negative wall labels as
in the [path category theorem](2026-12-12-170058-maps-across-lower-walls-free-paths-and-approximation-by-earlier-bricks.md).
Choose it sparsely enough that each pair U,V in order satisfies
pair generation, is faithful over B, and has m=hom_B(U,V)≥3.
The last condition is available by proportional multiplicity.
There are no reverse maps. On X=U⊕V the algebra End_B X
is the path algebra of the m-arrow Kronecker quiver.
As its left module X is projective, since the combined map
U^m→V for an arrow basis is monic. Indeed splitting off its
image as a vector space gives copies of the two vertex projectives,
with multiplicities

    |U|,         |V|−m|U|.

Both are positive since V is a brick distinct from U. Thus C₀
is Morita equivalent to the opposite path algebra, also Kronecker.

In particular, with B fixed, there are embeddings into algebras
Morita equivalent to hereditary two-simple algebras such that
the iteration above terminates at B but takes arbitrarily many
steps. Each fixed number of steps even leaves the minimum simple
dimension tending to infinity as |U| tends to infinity, by the
upper bound construction and Claim 106.

## Canonical implications

In all ranks one can test generation by a pair of labels and use a
hereditary algebra of rank two as the starting algebra for the
dominion calculation. This strengthens Claim 106 on ordinary rounds.
