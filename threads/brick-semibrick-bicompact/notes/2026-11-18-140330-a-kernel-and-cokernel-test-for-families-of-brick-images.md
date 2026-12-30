# A kernel and cokernel test for families of brick images

Date: 2026-11-18T14:03:30+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be a basic finite-dimensional algebra over an algebraically closed
field. Fix an epimorphism p:P→X and a monomorphism i:X→N with X a finite
brick. Put K=ker p, C=coker i, and write h(U,V)=dim Hom_A(U,V). Define

    b(p,i)=h(P,N)−h(P,X)−h(X,N)+1−h(K,C).

**Theorem.** If b(p,i)>0, images of ordinary maps P→N include infinitely
many nonisomorphic bricks of the dimension vector of X. If X is stable
at a weight θ, the images can all be taken stable at that same weight.
The modules P and N are arbitrary. Positive b is therefore a sufficient
test for ordinary or stable brick Brauer–Thrall II at a single finite
image, including images on a wild graph of entries.

## The local equations for retaining the image dimension vector

Work in the affine space Hom_A(P,N) at f₀=ip. Choose, at each ordinary
vertex, a vector-space complement to K in P and to iX in N. Their
first blocks identify the vector spaces X on both sides via f₀.
For f on the open set where its first blocks are invertible, Gaussian
row and column operations depending regularly on f transform its
matrix to

    diag(1_X, S(f)) : X⊕K → X⊕C .

All these are changes of vertex bases. The residual matrix S(f) is
vertexwise, has S(f₀)=0, and vanishes precisely when the ordinary
image vector is [X]. The source and target changes of basis also
transform the arrow matrices of P and N. Write a_K(f) and a_C(f)
for the lower-right blocks of these transformed arrow actions. The
full matrices intertwine diag(1_X,S(f)); their lower-right equations
give

    a_C(f) S(f) = S(f) a_K(f)

in the corresponding vertex spaces for every arrow. At f₀ the
coefficients are the actions on the ordinary kernel K and quotient C.
In particular the simultaneous system on a variable residual matrix
has solution space of dimension h(K,C) at f₀. A minor exhibiting
that rank is still invertible on an open neighborhood. There the
system expresses all pivot coordinates of S(f) as linear combinations
of its remaining h(K,C) coordinates, with regular coefficients.
Hence the fixed-image-vector locus in this neighborhood is cut out
by at most h(K,C) regular functions. This uses only the arrow
intertwining equations for S(f). Multiplication relations for the
new lower-right blocks away from S=0 are unnecessary.

Every local irreducible component through f₀ has dimension at least
h(P,N)−h(K,C), by the height bound on an ideal with this many
generators. The first-order residual map at f₀ is the restriction
and projection

    d : Hom_A(P,N) → Hom_A(K,C),      t ↦ (N→C) t|_K .

This is the [first transfer of a rank change](2026-08-11-053927-rank-jump-descends-to-bricks.md#the-first-transfer-map).
The bound on the number of actual local equations also controls
higher-order rank changes when that first transfer vanishes.

## Varying the image module

On the fixed-vector locus the images form a family of ordinary
A-modules, using the pivot columns for vertex bases. Brickness is
open there by upper semicontinuity of End. On a neighborhood of f₀
one also has h(P,X_f)≤h(P,X) and h(X_f,N)≤h(X,N). If the original
X was θ-stable, impose stability on this neighborhood as well:
the incidences of submodules with a forbidden vector are closed by
projectivity of the vertex Grassmannians.

For a fixed brick Z occurring as an image, the maps P→N with image
isomorphic to Z are parametrized by epimorphisms P→Z and monomorphisms
Z→N. The fibre over a composite consists of a single free orbit
of Aut_A(Z)=k×, since the intermediate image identifies the two
factorizations. The dimension of this isomorphism locus is therefore
h(P,Z)+h(Z,N)−1. In the neighborhood just chosen it is at most
h(P,X)+h(X,N)−1. If b(p,i)>0, finitely many such loci cannot cover
any of the local components through f₀. This proves both assertions
in every characteristic.

## The extension classes measured by the test

Consider the map Hom(P,X)⊕Hom(X,N)→Hom(P,N) sending (u,v) to iu+vp.
Its kernel is naturally End(X), using the epic p and the monic i;
its image lies in ker d. The quotient of ker d by this image is
canonically the subspace of Ext¹_A(X,X) killed both by pullback
along p and by pushout along i. Indeed t∈ker d restricts on K to
iq for some q:K→X. Push out 0→K→P→X→0 along q. The resulting class
is killed by p, and pushing it out along i kills it because t extends
iq to P. Conversely a class killed by p is represented by such
a q, and vanishing after i supplies the extension t. The class is
zero exactly when q extends to u:P→X, in which case t−iu factors
through p. Thus the numerical excess b(p,i) equals the dimension
of these doubly killed self-extensions minus dim coker d.

If P is projective and N injective, every self-extension is counted.
In that case restriction Hom(P,N)→Hom(K,N) is onto, and the cokernel
of Hom(K,N)→Hom(K,C) is Ext¹(K,X)=Ext²(X,X). The test then gives the
usual first-minus-second extension bound. General P,N can isolate
different self-extensions at the same ordinary brick.

## The obstruction in a wild graph of entries

For the [canonical hereditary presentation](2026-11-18-140054-brick-brauer-thrall-for-images-of-matrices-on-a-tame-bipartite-quiver.md#recovering-module-maps-from-the-scalar-matrices)
of a brick X in Fac G∩Sub H, let P and N be its evaluation source
and coevaluation target. Write R_X for the associated quiver brick.
Here h(P,X) and h(X,N) are the sums of squares of the source and sink
multiplicities, and h(P,N) is the corresponding sum over arrows.
Consequently

    b(p,i)=dim Ext¹_Q(R_X,R_X)−dim Hom_A(K,C).

In a brick-discrete algebra the right side is nonpositive for every
such presentation. The wild three-arrow graph in the E₆ example
illustrates why the graph by itself is insufficient. For a generic
map G→H there the image is G, the kernel is zero, and the source
and target Hom dimensions in the factorization already account for
all three parameters. In a remaining unbounded all-wide sequence,
the finite observation classes have wild graphs and each ordinary
brick satisfies the kernel-to-cokernel bound. Establishing a strict
violation for some framing, or controlling the families when higher
rank-change equations obstruct the deformations, remains open.
