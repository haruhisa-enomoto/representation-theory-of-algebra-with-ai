# Mixed tensor equalities for powers of the projectively trivial ideal

Date: 2026-12-16T11:10:44+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the minimum model over algebraically closed k, the small tilted
heart h=f[1]*t at the strict cut of B, the large tilted heart
H=Ind h and the original interval limit R. Use left modules. Write
𝒫 for projectively trivial maps in h, the ideal of maps that lift
through every epimorphism onto their target. We use
[Claim 103](2026-12-13-024816-projectively-trivial-maps-in-the-finite-tilted-heart-and-the-interval-limit.md)
and the duality
[a𝒫ᵐ=0 iff ℐᵐa=0](2026-12-15-224401-vanishing-of-projectively-trivial-maps-out-of-an-object-and-a-change-of-heart.md)
for the opposite ideal of injectively trivial maps. No escape
assumption is made.

## Statement

For m≥1 there are algebras S_m and T_m over B, with S₁=T₁=R.
They have compatible maps from higher to lower indices over B,
and each contains B. They come from the left and right module
categories respectively. Here is a test valid for all i,j≥1.

In T_j⊗_B S_i, take the pairs

    (t,s)∈T_j × S_i       with       t⊗1 = 1⊗s.                  (1)

Their projections to S_i and T_j are exactly the images of
S_{i+j}→S_i and T_{i+j}→T_j respectively. In particular

    𝒫^{i+j}=0    iff    the pairs in (1) are (b,b) for b∈B.       (2)

The equalizer condition includes the injectivity of both unit
maps when the pairs are exactly this diagonal. At i=j=1 we get

    𝒫²=0    iff    the dominion of B in R is B,                   (3)

where the dominion consists of the r∈R with r⊗1=1⊗r. In this
case the universal derivation over B identifies R/B with
ker(R⊗_B R→R). The mixed statement retains the algebras at the
two indices. No injectivity of their transition maps is needed.

## The traces in the large heart

For Y∈H let L_m Y be the sum in H of the images of maps

    W → X → Y,        W,X∈h,     (W→X)∈𝒫ᵐ.

The quotient Y/L_m Y is killed by 𝒫ᵐ, in the sense of having
zero trace. In fact the trace functor sends epimorphisms onto
epimorphisms. Given a map X→Y as above and an epimorphism onto
Y, pull back the epimorphism to X. A finite object of h maps
into the pullback and onto X, by finite generation of X and
H=Ind h. The map W→X lifts to this cover within 𝒫ᵐ. This uses
the finite Hom argument of Claim 103 for 𝒫 and then lifting the
last arrow of a product. This proves the assertion. Consequently
the objects killed by 𝒫ᵐ are closed under quotients as well as
subobjects. We have

    L_j(L_i Y)=L_{i+j} Y.                                         (4)

For the inclusion from left to right, a map from X into the
trace factors through the image of one finite row defining it.
Lift a map in 𝒫ʲ with target X through the pullback of that
row, by the same argument. The converse just groups a product.

Put E_m=L_m(B[1]). Since E₁=R/B with the usual connecting map
into B[1] by Claim 103, E_m is a subobject in H of a module in
lim→ t and itself lies in lim→ t. The quotient B[1]/E_m is a
shift S_m[1] with S_m∈t^⊥. Ordinary cohomology gives

    0 → B → S_m → E_m → 0.                                       (5)

Any B-map B→U with U∈t^⊥ and L_m(U[1])=0 extends uniquely
to S_m by the quotient property. Apply this to U=S_m. For
each x∈S_m use the extension taking 1 to x as right
multiplication by x. Uniqueness gives a unital associative
algebra containing B. It also makes the quotient maps between
the shifts algebra maps before shifting. Indeed the two
possible composites giving right multiplication agree on B,
so agree by the same uniqueness. This produces (5) as a
sequence of B-bimodules using the right action of B on B[1].

On right modules use the cut (D f,D t), where D is k-duality.
Take the opposite algebra of the corresponding construction
and denote it by T_m, with B acting on the right in (5).
Thus S₁=T₁=R by the trace calculation and its opposite.
On finite objects of h, vanishing of L_m is equivalent to
vanishing for the corresponding opposite object under (D−)[1],
by the ideal duality at the identity.

We will use the precise test

    𝒫ᵐ=0  iff  S_m=B  iff  im(S_m→R)=B.                          (6)

Indeed if this image is B the map E_m→E₁ is zero on ordinary
modules by (5). It is monic in H, hence E_m=0. If 𝒫ᵐ contains
a nonzero map, it contains a nonzero endomorphism of a finite
sum M of copies of one sufficiently late lower tilting generator.
Precompose by an epimorphism in h from such a sum, and lift
through one on the target, using the argument of Claim 103.
Some map M→B[1] detects this endomorphism by postcomposition.
Indeed Ext¹_B(M,B)=D N for N=τM and translation on these
endomorphisms is faithful by the Nakayama equivalence on the
two resolutions. Thus E_m≠0. This proves (6) and the opposite
test holds for T_m.

## A quotient on ordinary torsion modules

For every W∈lim→ t we have

    H⁰(W/L_j W) = T_j ⊗_B W,                                     (7)

via the ordinary unit. The quotient on the left is in H.

First take W finite in t. Since T_j/B belongs on the right to
lim→ D f, the unit to the right side is onto. We show its target
is the largest ordinary quotient of W killed by 𝒫ʲ. Use the
dual identification

    D(T_j⊗_B W) = Hom_{Bᵒᵖ}(T_j,D W) ⊆ D W,

where restriction to 1 gives the inclusion. In the opposite
large heart take the image of a finite row of shifted maps
from T_j[1] to (D W)[1] whose values at 1 span the displayed
subspace. This image is a shift V[1] of an ordinary submodule
of D W. Indeed it is a quotient of sums of shifts, so has
only degree −1 cohomology, and its injection in the heart
gives an ordinary injection. It is killed by the opposite
power since T_j[1] is. Every vector of V is therefore the
value at 1 of a map T_j→V by (5) on the right. Hence V is
exactly the displayed subspace. The opposite test now shows
the tensor quotient of W is killed by 𝒫ʲ. For any other
ordinary quotient killed by 𝒫ʲ its dual embeds in D W and
all its vectors likewise lie in that subspace. This gives
the maximum.

The left side of (7) has the same property. It is an ordinary
quotient of W killed by 𝒫ʲ since H⁰ is the quotient in the
canonical short exact sequence of an object of H. Every map
to a finite member of t killed by 𝒫ʲ factors through it, first
by the trace quotient, then by H⁰. This proves (7) on t.
Pass to filtered unions of finite torsion submodules, using
finite presentation of the test objects in h and compatibility
of cohomology with these filtered colimits. Equivalently
H⁰(L_j W) maps into W with ordinary image the sum of the
images of the maps defining L_j on these finite submodules.

## The tensor comparison

By (4), E_{i+j}=L_j E_i. Apply (7) to W=E_i. The ordinary
image of E_{i+j} in E_i is precisely the kernel of
E_i→T_j⊗_B E_i. Using (5), this says an s∈S_i is in the
image from S_{i+j} exactly when 1⊗s belongs to the image of

    T_j → T_j⊗_B S_i,       t ↦ t⊗1.

This proves one projection of (1). Apply the same argument
on the other side, interchanging the indices. The pairs form
a subalgebra under componentwise multiplication by the two
outer actions. Now (6) gives (2), and multiplication detects
the two units in R⊗_B R, giving (3). In fact the universal
derivation R→ker(R⊗_B R→R) is always onto as a linear map
here since (R/B)⊗_B(R/B)=0. The tensor square of R over B
is thus spanned by its two unit images, which proves the
assertion on R/B.

## Canonical implications

The two quotients at the same index are not identified by
this argument beyond index one. The tensor tests concern
their images and make no replacement of images in H by
ordinary subobjects.
