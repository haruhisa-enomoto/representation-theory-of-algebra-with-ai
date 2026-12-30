# Universal pair evaluation and the absence of squares for a greedy basis

Date: 2026-12-29T15:53:17+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check.

For the antecedent matrix obstruction see the [rank-three calculation](2026-12-16-144908-two-unit-coefficients-in-every-weight-quadrilateral.md).

At a fixed strictly separated torsion pair (t,f) choose a positive
additive length d on ordinary modules and a parameter s>0. Write
p(X)=|θ[X]| on either side, and

    c(X)=max(p(X),s d(X)).

Use the [greedy selection](2026-12-20-074803-selecting-labels-by-length-and-absolute-weight.md)
of classes of labels at this cost, breaking ties arbitrarily.
The pair argument needs only that the two selected classes are
independent modulo all classes strictly cheaper than each new
selection in the greedy ordering. In particular it applies to
greedy selections using the entire set of labels below any fixed
cost. Use ordinary filtrations in t and f by their respective
labels.

## A pair on one side

For any two selected negative labels A,B, any two nonzero maps

    A → Z ← B,            Z∈f,

are jointly monic. Dually for two selected positive labels C,D
and any Y∈t, two nonzero maps Y→C and Y→D are jointly epic.

Indeed replace Z by the sum of the two images. If the embeddings
are not jointly monic then

    [A]+[Z/A] = [B]+[Z/B].

The two quotients are in t since they are proper quotients of
negative labels. The first has d strictly less than d(B) and
p strictly less than p(A), and the other has the reverse bounds.
Thus every label in the two filtrations has cost strictly less
than max(c(A),c(B)). This makes the later of A,B dependent,
which is impossible. Dualize for the second assertion.

For instance every common negative successor of A,B has d
strictly greater than d(A)+d(B), since a negative label cannot
be the direct sum of A,B. Every common negative predecessor U
has p strictly greater than p(A)+p(B). Indeed take the pushout
Z=(A⊕B)/U. If Z admits a nonzero f-quotient then A,B map to
this quotient nontrivially, since the quotient of Z by either
is in t. Their images still meet along U, contrary to the joint
assertion. Thus Z belongs to t, giving the claimed strict bound.

## No four Hom edges on a greedy basis

Now assume the minimum model and s sufficiently small. The
Hom graph of the two signs of a greedy basis contains no square.
Here an edge is any nonzero map N→P from a negative to a positive.

Suppose otherwise with negative vertices A,B and positive C,D.
For any ordinary matrix

    π : A⊕B → C⊕D

write E for its image, Y=tE for the torsion radical and Z=E/Y.
By pair evaluation, Y equals the direct sum of the target
summands to which it projects nontrivially. Indeed the assertion
is immediate for one summand and the pair argument gives the
result for two. Likewise Z receives an isomorphism from the
direct sum of the source summands mapping nontrivially to it.
As in the [matrix decomposition](2026-12-29-155317-cones-of-incidence-matrices-at-an-independent-weight-list.md), the two short
exact sequences through E have zero Yoneda product: the kernel
sequence splits on Z and the cokernel sequence splits on Y
under E≅Y⊕Z. Thus cone π is the direct sum of its cohomologies.

On the other hand for nonzero entries and varying cross ratio,
these cones are mutually orthogonal bricks. Use verbatim the
matrix argument of [the edge calculation](2026-12-29-150802-cones-of-maps-across-the-two-lists-at-a-weight-cutoff.md), in the tilt
at t. All these cones lie in that tilt since the ordinary kernel
belongs to f and cokernel to t. The one-dimensionality of each
nonzero edge and injectivity of the two products follow from
the greedy selection theorem, and acyclicity applies as all
four labels belong to 𝒦. Thus every such cone must be pure.
Their common signed composition class fixes the degree, and in
either degree the underlying ordinary modules belong to 𝒦.
For shifted kernels this follows from p bounded by the sum of
the four weights, uniformly small as s tends to zero. The
equal-class test contradicts orthogonality.

In particular the same argument works at an arbitrary small
weight cutoff when one takes a greedy selection there in
increasing d among all retained labels. In the pair proof both
quotients have strictly smaller d than the larger selected label,
and all their factors are retained by the p inequalities.

## The first-extension graph

There is no square in the graph of nonzero Ext¹(P_j,N_i) either.
Here no pair-evaluation hypothesis is necessary: it suffices that
the two sides separately be semibricks in 𝒦 with Hom(P_j,N_i)=0,
extension dimensions at most one and nonvanishing mixed products
at each such edge. Thus the entire weight cutoff lists have
this property.

Indeed on a square form ordinary extensions of P=C⊕D by N=A⊕B
using four nonzero entries. Any morphism of two such extensions
gives a map N→P by restriction and projection. Its pullback of
the second class vanishes, in particular on the two diagonal
entries in Ext¹(N,N). On each diagonal this is a zero sum of
mixed products at one fixed N_i and the semibrick of P_j. The
dual of [acyclicity](2026-12-20-055153-mixed-yoneda-products-at-a-semibrick-of-endpoints.md)
shows each summand vanishes. Equivalently use independence of
the simultaneous traces at C,D and cyclicity. Thus the map N→P
is zero. Only the two diagonal endpoint matrices remain, and
they must respect both row and column scalars. Distinct cross
ratios give zero Hom between ordinary extension middles of the
same class, a contradiction.
