# Two independent radical corners and morphisms on Dynkin kernels

Date: 2026-11-18T15:47:11+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be basic and finite-dimensional over an algebraically closed field.
In a sign partition put C=eAe, B=fAf, H=fAe and S=(rad B)H+H(rad C).
Suppose (rad B)S=S(rad C)=0 and the support of S is a matching of size
at most two: two different pairs have different source vertices and
different target vertices. If every integral g-vector in the closed
orthant is covered, only finitely many indecomposable two-term
presiltings occur in it. Each corner can have arbitrary dimension.

Thus stable brick Brauer–Thrall II holds if the hypothesis is satisfied
in every partition. In particular, when dim(rad A)²≤2 the only support
still to consider consists of two one-dimensional off-diagonal corners
with the same source or the same target.

## Two matrix spaces over one Dynkin representation

Assume integral coverage. The quiver Q of the first layer H/S is Dynkin.
On a compatible list of distinct indecomposable Q-representations,
write F for their sum with arbitrary multiplicities. At each corner
the [three endpoint sizes](2026-11-18-154453-arbitrary-semisimple-radical-layer-in-one-projective-corner.md#three-sizes-supported-at-the-two-endpoints)
still give the same tests. Changes from a radical map of target terms
contribute only to the corner with that target. Changes from a radical
map of source terms contribute only to the corner with that source.
The two translation spaces are independent. At each corner of dimension
at least two the full-rank direct first-layer arrow therefore reduces
its coefficient to dimension at most one throughout the list. A corner
of dimension one starts with its quotient functional, including if there
is no direct first-layer arrow.

Applying the kernel and quotient computation at each remaining corner
gives the relative matrix space

    Homₖ(P₁F,D₁F) ⊕ Homₖ(P₂F,D₂F)

with Aut_Q(F) acting through the four indicated functors. Each P is
the kernel of a joint map from one vertex to the direct sum along a
subset of its outgoing arrows. Each D is the cokernel of a joint map
into one vertex along a subset of its incoming arrows. An empty subset
is allowed. The proof below applies whenever these two natural matrix
spaces are obtained independently on a compatible Dynkin list, even
if the physical vertices in the four functors coincide.

Every multiplicity on the list has an open orbit in the full relative
space. At each individual label a diagonal matrix space must vanish
because the group consists of scalars. At two separate labels, all
off-diagonal morphisms act trivially on the two-label space: each
composition starts or ends at a zero diagonal block. The total
dimension of the two directions, counting both matrix spaces, is at
most one, since the vertex scalar group acts with a common scalar in
its kernel. If a matrix space occurs at all, its active source and
target factors are consequently lines.

## Joint kernels and quotients detect every morphism on their active lines

Let X,Y be distinct summands of the compatible Dynkin list. Suppose
f:X→Y is nonzero. The symmetrized Euler pairing of their distinct
positive roots is at most one, and equals
dim Hom(X,Y)+dim Hom(Y,X) by compatibility. Hence Hom(X,Y)=kf
and Hom(Y,X)=0. The map f is a monomorphism or an epimorphism by
[Happel–Ringel, Lemma 4.1](https://www.math.uni-bielefeld.de/~ringel/opus/tilted.pdf).

If f is an epimorphism its kernel K is indecomposable and rigid.
Indeed applying Hom(X,−), Hom(−,X) and Hom(−,Y) to its kernel
sequence gives Hom(K,X)=k, Ext¹(K,X)=0 and Hom(K,Y)=0. Here the
maps End(Y)→Hom(X,Y) and End(X)→Hom(X,Y) are isomorphisms.
Applying Hom(K,−) now gives End(K)=k and Ext¹(K,K)=0.
For a monomorphism the cokernel is indecomposable and rigid by duality.

Let P be one of the joint kernels and suppose P(X) and P(Y) are
lines. For a monomorphism P(f) is injective. For an epimorphism, the
joint outgoing arrow maps of X and Y have maximal rank since each
representation has an open orbit and the entries of distinct quiver
arrows vary freely. In each case the dimension at the source exceeds
the sum at the specified targets by exactly one. For K the two sizes
are equal. Its joint arrow map is likewise of maximal rank by rigidity,
so P(K)=0. The map P(f) is therefore injective in this case as well.
Dually every nonzero morphism acts nontrivially on a joint cokernel
whenever its values on X and Y are lines. This assertion holds without
any restriction on the original vertex dimensions.

## Which labels can be shared

Let Iᵣ be the active source labels of Pᵣ and Jᵣ the active target
labels of Dᵣ, for each nonzero matrix space. Each Iᵣ is disjoint
from Jᵣ. The intersections I₁∩I₂ and J₁∩J₂ cannot both occur: one
label from each would give two arrows with the same direction.
Likewise I₁∩J₂ and J₁∩I₂ cannot both occur, since they would give
two opposite arrows. Among the four intersections, all the nonempty
ones are consequently in a single row or column of this two-by-two
array. After choosing which matrix to reduce first, all labels shared
with the second belong to a single side of the first. This includes
empty intersections. If either entire matrix space vanishes, the
[single matrix proof](2026-11-18-154453-arbitrary-semisimple-radical-layer-in-one-projective-corner.md#one-remaining-coefficient-throughout-a-compatible-list)
suffices.

## The endomorphisms after the first reduction

First retain just T₁:P₁(F)→D₁(F). Projection of a full open orbit
gives an open orbit for T₁ at each multiplicity. The independent
incidence groups on I₁ and J₁ and the full cross matrix give a
bipartite poset of finite prinjective type by the
[weak-positivity criterion](2026-11-18-142219-stable-brick-brauer-thrall-with-one-dimensional-radical-square.md#finite-type-of-the-remaining-matrix-problem).
Labels outside these two sets split off. Thus first-matrix objects
W=(F,T₁) have finitely many indecomposable types. The endomorphisms
of W are precisely the quiver endomorphisms g of F with
D₁(g)T₁=T₁P₁(g). This is an idempotent-complete additive category:
splitting an idempotent on F splits both functor values and T₁.

For an indecomposable supported on active labels, every endomorphism
of W acts by the same scalar on the two active incidence spaces.
In fact the induced prinjective module is indecomposable, since
every decomposition of the matrix lifts to one of W. A finite-type
bipartite poset has an Auslander–Reiten quiver without oriented
cycles by [von Höhne and Simson, Theorem 1.2](https://doi.org/10.1006/jabr.1997.7261).
A nonzero radical endomorphism would give a returning path of
irreducible maps, by nilpotence of the radical of the endomorphism
algebra of the finite additive generator. Hence this indecomposable's
endomorphisms are scalars over k.

The same scalar acts on P₂(F) and D₂(F). Indeed all original labels
of W contributing to either of these spaces lie on a single active
side of the first matrix. On distinct such labels, vanishing on the
first active lines implies that the entire quiver morphism vanishes
by the joint kernel and cokernel lemma. Apply this to each entry of
the multiplicity blocks after subtracting the indicated scalar. At
equal labels the assertion follows from End_Q(Fₐ)=k. Labels which
are inactive for the second functor give zero entries on its values.
An indecomposable outside the first active labels is just one original
Dynkin summand and has scalar endomorphisms there as well.

## The second reduction

For each open first-matrix object write it as a direct sum of its
distinct indecomposable types with multiplicities. Every choice of
multiplicities on these types again has an open first-matrix orbit.
Indeed the tangent map to the orbit is g↦D₁(g)T₁−T₁P₁(g). Both its
domain and its target split into ordered blocks of the indecomposable
summands. Surjectivity on one sum with positive multiplicities of all
types in it implies surjectivity on each individual block and all
amplifications. Stabilizers are smooth, being open in their linear
endomorphism spaces.

Integral coverage gives an open full orbit over this open first
orbit for every such size. The remaining matrix is the unrestricted
map P₂(F)→D₂(F), with the automorphisms of W acting through these
two additive functors. The scalar property just proved forces
disjoint active labels and one-dimensional factors on each compatible
list of W, by testing one and two indecomposable labels as before.
The independence of their two incidence groups follows by lifting
each allowed multiplicity block separately and using the
Krull–Schmidt criterion for invertibility. The same bipartite poset
criterion now gives finite type over this list. Direct sums lift
through both reductions. Finitely many first-layer lists and finitely
many first-matrix indecomposable types give the orthant result.

## Consequence at radical square of dimension two

The [single-corner result](2026-11-18-154453-arbitrary-semisimple-radical-layer-in-one-projective-corner.md#the-two-dimensional-radical-square)
covers dimension at most one and a two-dimensional off-diagonal corner.
If the radical square has any diagonal dimension and total dimension
at most two, each cross layer has dimension at most one. Suppose the
square is supported on two distinct off-diagonal lines. Then the cube
vanishes. Otherwise choose a nonzero product along vertices i,p,q,j.
The two consecutive subproducts and the full product require square
corners (i,q), (p,j), (i,j). With just two positions, p=i or q=j.
In the first case the loop at i acts on the right of the line (i,j),
and in the second the loop at j acts on its left. That action is zero
by nilpotence, contradicting the nonzero triple product. The orthant
theorem thus applies if the two positions have different sources
and different targets, including when they cannot cross the same
sign partition.
