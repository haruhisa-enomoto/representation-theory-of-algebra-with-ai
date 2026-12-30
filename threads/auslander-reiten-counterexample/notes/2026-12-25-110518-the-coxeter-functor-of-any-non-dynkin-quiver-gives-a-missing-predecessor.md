# The Coxeter functor of any non-Dynkin quiver gives a missing predecessor

Date: 2026-12-25T11:05:18+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## Statement

Let Q be any finite connected acyclic quiver of non-Dynkin type,
over any field of characteristic zero. Choose **any source** p.
Take the simple there and repeatedly apply the positive Coxeter
functor, reflecting at every vertex in sink order. This sequence
lifts to a sequence on the universal deformed preprojective algebra.
One full turn is a Morita equivalence between two central opens.
The initial representation belongs to the first. Extension to
the second kills the entire category supported at p.

In particular this is input for [the missing-predecessor
construction](../../representation-at-infinity/notes/2026-12-24-103701-losing-the-first-representation-produces-ordinary-counterexamples.md) of an ordinary finite-dimensional
algebra with a one-dimensional injective simple of infinite grade.
The input uses no added weights on arrows. The finite directed
algebra for the adjunction can use 3n(n+3) vertices, n=|Q₀|.
This counts the stage before the square-zero extension and
ordinary realization. The output algebra is different from kQ.

The criterion on the graph is sharp for this Coxeter construction.
We use the equivalent formulation that 2I−A is not positive
definite for the symmetric adjacency matrix A counting edges
with multiplicities. See [Krause, Representations of quivers via
reflection functors](https://arxiv.org/abs/0804.1428v2), local
TeX lines 1057–1069 for the diagram criterion, lines 818ff for
Coxeter functors. The reflections on deformed preprojective
algebras are those of Crawley-Boevey and Holland, as recalled in
[Crawley-Boevey–Kimura](https://arxiv.org/abs/2108.00795v1),
local TeX lines 417–433 and the section on reflection functors.
We give the needed formulas over central operators, and the
finite-window argument including graphs with leaves, below.

## 1. A numerical fact about ordinary reflection

Use the real Euler form

    ⟨x,y⟩ = ∑ x_i y_i − ∑_{i→j} x_i y_j

for the orientation currently in use. Choose δ>0 with Aδ≥2δ.
Indeed a unit vector maximizing xᵗAx can be replaced by its
absolute values. It is an eigenvector of eigenvalue ≥2, and
connectedness makes it strictly positive. It is used for an
inequality only, never as a scalar in the algebra.

Write s_i for reflection on dimension vectors, replacing x_i
by ∑_j A_{ij}x_j−x_i. At a sink the ordinary reflection takes
the kernel of the incoming row. On an indecomposable other than
the sink simple the row is onto, since a complement to its image
splits off. The outgoing column of the result is injective.
Taking its cokernel recovers the original representation. Thus
reflection preserves indecomposability on this domain and acts
by s_i. The source version is dual.

An indecomposable with ⟨x,δ⟩<0 can be reflected at successive
sinks indefinitely. A sink simple would have value δ_i>0,
and after reflecting, the change in the value, using the new
orientation, is

    (s_i x)_i (2δ_i−(Aδ)_i) ≤ 0.

Dually ⟨δ,x⟩<0 allows indefinite reflection at sources. In
particular the source simple at p admits the whole forward
sequence, since δ_p−(Aδ)_p<0.

Order the sinks i₁,…,i_n with p last. This is a reverse
topological order, and repeating the order gives admissible
sinks forever. For each step a of the infinite word put

    β_a = s_{i₁} ⋯ s_{i_{a−1}} e_{i_a}.

This is the dimension vector obtained by starting just before
step a with the sink simple there, then reflecting at sources
back through all previous steps. Its initial value of ⟨δ,−⟩
is negative. Hence β_a is nonzero, nonnegative and has some
support outside p, since at the original orientation a vector
supported at the source p would have nonnegative value. This
last conclusion is what will keep every required parameter
invertible.

## 2. One Coxeter turn on two open sets

Reserve one central variable z_i per vertex. Double Q and let
a* denote the reverse of a. Give the two directions of each edge
opposite signs ε_a=±1. Use left modules, with products written
in composition order. Over k[z₁,…,z_n] impose

    ∑_{a:i→j} ε_a a* a = z_i e_i                             (all i),  (1)

where the sum takes all outgoing arrows in the double.
Denote the algebra by R. For representations z_i acts as an
endomorphism of the entire representation, not just at i.

The dual action r_i on parameters is

    z′_i=−z_i,          z′_j=z_j+A_{ij} z_i       (j≠i).

On the open where z_i is invertible, write X for the space at i,
Y for the sum of the neighbors with multiplicities, A₀:X→Y for
the outgoing column and B₀:Y→X for the signed incoming row. Then
B₀A₀=z_i. Replace X by ker B₀, A₀ by the inclusion I, and B₀
by −z_i times the projection P with

    I P = 1 − A₀ z_i⁻¹ B₀.

Use the transformed central operators on all spaces. The new row
times column is −z_i. The column times row changes from A₀B₀
to A₀B₀−z_i. At each neighboring vertex the relevant diagonal
blocks enter (1) with a minus sign, giving exactly r_i.
Repeating identifies the new kernel with the original X via A₀
and recovers B₀ as well. All formulas are natural and work in
arbitrary dimensions. To agree literally with the ordinary
reflection at a sink, let D be the diagonal signs in B₀ and
use DI and −z_i PD for the new column and row. This conjugates
the new column times row by D, leaving the diagonal blocks
unchanged. The same convention applied twice still returns X,
now by DA₀. The map D identifies ker B₀ with the kernel of
the unsigned incoming row, carrying the new outgoing maps
to its coordinate projections. Use this convention throughout.

Let f be the product of the n linear forms z·β_a for one turn.
Let g be the corresponding product for the reverse word. The
composition gives an equivalence of all modules over

    R[1/f]  →  R[1/g].                                                (2)

Indeed the successive tested operators are precisely the factors
of f, by duality. After the reflections the reverse steps test
their negatives in reverse order. This is a k-linear Morita
equivalence with the stated inverse.

At the source simple take λ_p=0 and λ_j=1 for j≠p as the
values of z. This satisfies (1). By §1 each λ·β_a in the
infinite word is a **positive integer**, hence nonzero in k.
So (2) can be iterated forever on this seed. At each turn the
representation on the original quiver is the corresponding
Coxeter iterate. Positive integral choices away from p work
equally well.

The first factor of g is z_p. On any representation supported
at p, (1) makes z_p zero. Hence the entire such category is
killed by extension to the second open. This is stronger than
just failing to find a predecessor among the Coxeter iterates.

If 2I−A is positive definite, the integral reflections generate
a finite group: the images of each basis vector lie in a bounded
ellipsoid of integral points. Thus the return on parameters has
finite order. An infinite forward sequence would return to the
initial parameters after a positive number of turns, although
every positive turn lies on the second open. This excludes a
missing initial point of this kind. In characteristic p the
integral matrices likewise have finite order after reduction
modulo p, even for transcendental parameter values. This last
obstruction concerns additive Coxeter reflections.

## 3. Why the homogeneous preprojective algebra suffices

We verify the filtration condition needed to pass to finite
layers. This step avoids a choice of nonoverlapping leading
backtracks, which may be impossible on trees.

Put Π equal to (1) with z=0, graded by length. For each initial
vertex b let V_l(i)=e_i Π_l e_b. The last-arrow description gives

    V_{l−1}(i) → ⊕_{a:i→j} V_l(j) → V_{l+1}(i) → 0.                  (3)

The first map has entries ε_a a, the second entries a*. Take
V_{−1}=0. Indeed relations occurring before the last arrow
have already been imposed, leaving precisely the final
backtrack sums.

The first map is injective. To see this form the bipartite
double of the unoriented graph, with a left and right copy of
each vertex and one edge i_left to j_right for each oriented
edge i→j of the doubled quiver. Place V₀ on the sink side and
V_{−1} on the source side, starting at a sink simple. Reflect
at all sources, taking cokernels, then repeat on the other
side. The duplicated vector δ satisfies the same inequality
on this graph. The source argument of §1 applies at every step.
The new incoming arrows are the quotient maps of the individual
summands, which are precisely the last-arrow maps in (3). At
each step one may multiply outgoing maps by the signs needed
in (3) before taking the cokernels. This rescales individual
arrows by units, an equivalence preserving indecomposability.
It does not affect injectivity. This proves the assertion by
induction, including for a disconnected bipartite double.

Filter R by giving each arrow and each central variable degree
one. Then

    gr R = Π ⊗ₖ k[z₁,…,z_n].                                         (4)

Here are details ensuring that the lower terms create no hidden
relations. On the direct sum of the V_l tensored with the
polynomial ring construct arrow actions with prescribed top
length part, inductively on l. Keep the usual maps on V₀.
Assume actions on lengths <l are fixed and (1) holds on lengths
<l−1. On V_l start with the homogeneous arrows. For each i the
error on V_{l−1}(i) has length at most l−1, since the top
length l+1 cancels and lower corrections decrease the expected
length by at least two. Its total filtration is at most l,
including the z_i term. Correct the row of a* on the middle
term of (3) by the negative of this error on the image of the
injective first map. Extend over a k-linear complement and then
polynomial-linearly. This changes no earlier equation, has
output length ≤l−1 and total filtration ≤l on the original
degree-l generators. Each arrow occurs in just one row of
corrections. Thus all equations hold. Acting on the initial
generator at b has the prescribed leading term on every
homogeneous path times a monomial. Doing this for every b
proves injectivity of the natural surjection in (4).

## 4. The finite layers

The following argument extends the [ordinary layer criterion](2026-12-25-001249-ordinary-localizations-and-morita-equivalence-suffice-for-arc.md#why-the-finite-directed-algebra-suffices)
beyond its hypothesis on leading words. A filtration by path
length with quadratic relations suffices if the associated
graded diagonal has a finite free resolution relative to the
vertices with generators of internal degrees at most h≥2.
Indeed use the same graded lists of vertex pairs to form
filtered bimodule terms. Begin with multiplication. Successively
lift the differentials on generators and correct the square
to zero in lower filtration. The error is a cycle in the earlier
terms. At its largest degree use exactness of the graded
resolution to subtract a lift of a preimage. Strict decrease
terminates. The same procedure on cycles proves exactness
in each filtration bound. The Rees resolution, repetition and
truncation to layers 0,…,h in the cited proof now apply verbatim.
The Rees terms are free on their symbols relative to the vertex
ring over the homogenizing variable, using any adapted bases.
The relations of filtration ≤2 suffice to recognize repeated
modules by the invertible links.

For completeness Π has the diagonal resolution with vertex,
arrow and relation symbols in degrees 0,1,2. The arrow maps
to the difference of its two placements in the vertex term.
The relation maps to the sum of its formal two-letter derivatives
(one position marked at a time). To see exactness at the arrow
term, modulo these derivatives the universal path derivation
descends to Π. It identifies that quotient with the kernel of
multiplication on the vertex term: on a sum ∑ x⊗y in the kernel
the inverse uses ∑ (dx)y for the convention da↦a⊗1−1⊗a.
The Leibniz rule checks both composites. Injectivity at the
relation term follows by taking the highest right coefficient
length in a kernel element. The terms marking a* in a*a increase
the right coefficient length by one. For each fixed left basis
coefficient their map is the injective column of (3), and terms
marking a do not reach that length. Finally tensor the resolution
with the polynomial diagonal resolution on z_i⊗1−1⊗z_i. This
last resolution is the tensor product over k of the one-variable
two-term resolutions. By (4) we can use h=n+2.

Thus the two restriction functors in (2) embed fully faithfully
on derived categories in the directed algebra B of n+3 layers.
They are localizations at perfect tests, by inverting links and
the linear factors of f or g. The seed is read by one vertex
at p. Requiring the links and support at p gives the test
subcategory annihilated by the second localization, by central
flatness. This proves the counterexample assertion via
[the shift theorem](../../representation-at-infinity/notes/2026-12-24-103701-losing-the-first-representation-produces-ordinary-counterexamples.md).

For the single-copy assertion write g=z_p g₀. Every factor of
g₀ is nonzero at λ: after the initial reverse step at p, which
leaves λ unchanged, each newly visited vertex has its original
positive value plus nonnegative contributions from earlier
visits to distinct vertices. Pre-invert g₀ on the right input
of the [single-copy argument](2026-12-25-002010-inverting-the-parameter-at-one-vertex-suffices-for-a-single-copy.md).
The dual of the seed is still local. Next invert z_p only
at the sum e of the vertices other than p. Since z_p∈ReR by
(1), the cohomology of the fibre of full inversion of z_p
is killed by z_p on this intermediate category. The telescope
calculation there gives compactness of the second chart in
this category. The same lift therefore works on B⊗W with the
three-vertex auxiliary W.
