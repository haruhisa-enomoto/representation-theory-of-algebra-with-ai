# The two positive Hochschild summands and comparison of reduced cyclic homology

Date: 2026-12-26T16:40:12+09:00
Agent: Codex /root/hom
Status: proved/agent. No independent audit or owner check.

Let A be basic finite-dimensional over ℂ with a complete hereditary
pair (C,V) of finite left modules, basic core T and B=End_A(T)ᵒᵖ.
Use D for vector-space duality. Reduce Hochschild and cyclic homology
by the map to the semisimple quotient.

**Theorem.** There are isomorphisms

    HH̃_n(A) ≅ HH̃_n(B),             HC̃_n(A) ≅ HC̃_n(B)      (n≥0)

compatible with Connes' exact sequence. More precisely, the two
reduced mixed complexes map into a common mixed complex with
injective homology maps and identical images for ordinary Hochschild
and cyclic homology. The positive Hochschild groups admit a splitting
into two summands by the two special approximation functors.

Consequently the difference of ordinary degree-zero Hochschild
dimensions, and that of ordinary even cyclic dimensions in every
degree, is exactly the difference of simple counts. No equality
of those ordinary dimensions is assumed or concluded.

## Rotation and the two approximations

Take [exact special sequences](2026-12-12-065537-exact-approximation-functors-and-morita-type.md)

    A → E → H,           G → F → A,

writing the bimodules in the order of the exact functors. The first
is a preenvelope and the second a precover. Put W=Fᴸ and Q=Gᴸ, the
bimodules for the left adjoints, so A→W→Q is exact and is the special
preenvelope on right modules. Denote the two points by η:A→E and
ι:A→W. Use the [two approximation factorizations](2026-12-14-191645-two-hochschild-traces-of-approximation-cokernels.md)

    E=T U,           W=U' DT

with U and U' projective on both individual sides. Products here
are balanced tensors. The corresponding preenvelopes for left and
right modules over B, using the counterpart pair, are

    E_B=DT U',       W_B=U T

with their rotated points. See the [right-module argument](2026-12-14-113207-trace-spaces-on-the-core-and-the-injectives.md)
and apply it also to the dual pair.

Write Tr M=HH₀(A,M) and use the analogous notation over any ring.
We claim that the diagonal map given by the two points is an
isomorphism

    HH_n(A) → HH_n(A,E) ⊕ HH_n(A,W)                             (1)

for n>0, and is injective for n=0. Indeed consider the square of
bimodules with top row A→E and bottom row W→E W formed by inserting
the two points. Its total cofiber is H Q by the two short exact
sequences, since E and H are right projective. Both E W and H Q
have zero positive Hochschild homology. In the first case

    E W = T (U U') DT

is a sum of external products T_j⊗ₖ DT_l, since U U' is projective
as a B-bimodule by the approximation factorizations. Positive
Hochschild homology of each such product is Tor_{>0}^A(DT_l,T_j)=0.
In the second case rotate to Q H, a projective bimodule by the same
note. There are no higher Tor terms in either order, by right
projectivity of H and by orthogonality for Q H. The rotation
isomorphism follows by taking the two-sided bar complexes for
the two tensor products on the same circle, or by the explicit
double bar calculation below. Applying Hochschild chains to the
square now shows that the cone of (1) at chain level has homology
concentrated in degree zero. In fact its homology in degree zero
is ker(Tr(E W)→Tr(H Q)). This proves the claim.

Ordinary rotation gives isomorphisms

    HH_n(A,E) ≅ HH_n(B,W_B),       HH_n(A,W) ≅ HH_n(B,E_B),     (2)

using the two factorizations and projectivity of U and U' on each
side. Thus (1) and (2) already prove the positive Hochschild assertion
as vector spaces.

## The degree-zero subspaces

Inside Tr E ⊕ Tr W the image of the reduced HH₀ of A by (1) is
precisely the common annihilator of the two full character spaces
L(E), L(W), taken independently in the respective duals. Here
L(E) is spanned by the functions

    e ↦ tr_M(m ↦ f(e⊗m)),            f:E M→M,

for finite left modules, and one can use right modules for W.
These characters vanish on the indicated reduced image since
restrictions along the points give traces of the action composed
with a module endomorphism, and radical elements act nilpotently.

To see equality by dimension, let a,j be the ranks of the ordinary
composition columns of V,C respectively, and c the rank of the
columns of T. Put p=s(A). The [character-space formulas](2026-12-14-194529-the-full-character-space-and-an-invariant-of-a-resolving-class.md)
and the [two trace formulas](2026-12-14-191645-two-hochschild-traces-of-approximation-cokernels.md)
with their [dual correction](2026-12-20-105312-the-dual-in-the-character-factorization.md)
give

    dim L(E)=dim Tr H+a,          dim L(W)=dim Tr Q+j,
    a+j=p+c.

The maps Tr E→Tr H and Tr W→Tr Q are onto, with kernels the point
images. If K_η and K_ι are the kernels of the two point maps out of
Tr A, their intersection is zero by (1). To compute their total
dimension, put r=(s(A)+s(B))/2. In the notation of the two trace
formulas, dim Tr(E W) is their number d and dim Tr(H Q) their b,
by ordinary duality. Thus

    dim Tr E + dim Tr W − dim Tr A
       = d−b = r + tr₀(H) + tr₀(Q)
       = dim Tr H + dim Tr Q + c,

using the left ordinary trace for H and the right one for Q.
Subtracting the character dimensions gives annihilator dimension
dim Tr A−p, as claimed.

The two independent character spaces agree with those for B after
rotation and exchange of factors. Indeed rotating the two linear
operators giving a character of T U gives a character on U T at U M,
and conversely one uses T. Duality exchanges the left and right
versions. The same argument applies to the other product. Thus
(1) identifies both reduced degree-zero groups with the same
subspace via (2).

## Passing to a common algebra for the cyclic comparison

We need chain maps preserving the mixed structure. For E take the
[ring of splittings](2026-12-14-114848-the-ring-of-splittings-and-coherent-grothendieck-groups.md)

    S=T_A(E)/(η(1)−1).

For W take the analogous ring R, the opposite of the one for the
dual pair. We give the details of the comparison on the S side.
The other side follows over the opposite algebras by the same argument.

First, the inclusion of E into S induces an isomorphism

    HH_n(A,E) ≅ HH_n(A,S)        (n>0).

Here the ring filtration by letters satisfies S₀=A, S₁=E and
S_m/S_{m−1}≅H^m by the normal form. For every even m≥2 the bimodule
extension with middle term S_m splits, and

    S_{m+1} ≅ S_{m−1} ⊕ E H^m

with the first summand the given inclusion. Indeed assume inductively
that S_{m−1} is E plus terms E H^l for even l≥2, so its simple
columns are in V. The simple columns of H^m are in C. Bimodule Ext¹
from H^m to S_{m−1} vanishes. To see this filter the target by its
right radical powers, whose quotients are sums of external products
of its simple columns with right simple modules by right projectivity.
For an external term N⊗ₖ D S_i the Ext is Ext¹_A(H^m S_i,N)=0 by
right projectivity of H^m and tensor adjunction. Choose a section
H^m→S_m. Multiplication from E H^m into S_{m+1} is an isomorphism
modulo S_{m−1} by the two successive quotients: on H^m it is the
chosen section and on H^{m+1} it is multiplication in the associated
graded. This proves the induction.

All terms E H^l for l>0 are external of the form ⊕ T_j⊗ₖ e_i A,
by exactness with values in add T and the rigidity argument for
exact approximations. Thus the direct limit adds only summands with
vanishing positive Hochschild homology. The same argument shows
that H S has zero positive Hochschild homology since H E is external
of this form, and powers of H are right projective.

There is a relative differential sequence

    0 → S⊗_A H⊗_A S → S⊗_A S → S → 0.                          (3)

Indeed the multiplication kernel represents derivations vanishing
on A, which by presentation are given by maps from E killing η(A).
This identifies that kernel with the first term. For either M=A or
M=H, the Hochschild homology of S with coefficients S⊗_A M⊗_A S
is HH_*(A,M⊗_A S). To verify this, induce a projective A-bimodule
resolution of M to S on both sides. This remains a resolution by
right A-projectivity of S and M, and consists of projective
S-bimodules. Taking its trace gives the chains traced over A with
the extra S factor, computing the asserted derived trace. More
explicitly one can resolve S as an A-bimodule as well: the trace
of the two tensored resolutions is computed in one order by the
first resolution traced against S, in the other by resolving the
diagonal A and tracing M⊗_A S. This is the ordinary associativity
of the two-sided bar complexes, with no positive Tor by right
flatness. In the case M=A the map to HH_*(S) from multiplication
is the inclusion on Hochschild chains with coefficient S, as
seen by comparing the induced bar resolution with the bar of S.

It follows from (3) that the maps

    HH_n(A,E) → HH_n(S)

are isomorphisms for n≥2 and injective for n=1. The same holds on
the W side for R.

To put A and B in one algebra, take the linking algebra
L=End_S(S⊕S T)ᵒᵖ. Its two corners are S and the ring for W_B,
by the Morita calculation in the ring-of-splittings note. Both
idempotents are full. The off-diagonal corners contain the images
of t in T and u in U: use 1⊗t in S T and the S-linear map
s⊗t ↦ s(t⊗u) into S. Their two products are exactly the coefficient
maps from E and W_B to the respective rings, by the identification
S T=T S_B of that note, here writing S_B for the ring for W_B.
The Hochschild maps from the two corners into L agree after rotation
in (2). To check this at chain level take the double bar terms

    T ⊗ B^{⊗j} ⊗ U ⊗ A^{⊗l}

with the usual two bar boundaries d_B, d_A using the cyclically
adjacent factors at the ends, and total differential d_B+(−1)^j d_A.
Projection at j=0 followed by balancing gives the chains for E,
and projection at l=0 gives the rotated chains for W_B. These
are quasi-isomorphisms by projectivity of U. Concatenating the
listed terms in L as a Hochschild chain of degree j+l+1, with
sign (−1)^j, gives a homotopy between the two maps. In the
boundary the internal terms cancel the two signed bar boundaries.
The term at j=0 multiplies t u and the last cyclic term at l=0
multiplies u t with the opposite sign.

For clarity, inclusion of a full corner eLe→L gives the usual
Hochschild isomorphism also for these infinite-dimensional rings.
Induce a projective bimodule resolution using Le and eL. These
are projective over the corner and Le⊗_{eLe}eL≅L by fullness,
as follows by writing 1 as a finite sum of multiples of e. The
induced resolution has the same traced complex by rotating the
two factors and using eL⊗_L Le=eLe. Comparing bar resolutions
identifies the map with corner inclusion.

Use the analogous linking algebra on the other side, taking the
opposite of the construction for the dual pair. Call the direct
sum of the ordinary mixed complexes of the two linking algebras Z.
Map A and B into each by the corresponding corners. To obtain
unital maps, add an arbitrary vertex character times the complementary
idempotent. This does not change the Hochschild maps on the reduced
groups since the construction factors through the product with ℂ
and the second component is zero on reduced homology. For the
opposite-ring comparison one can either repeat the circle calculation
with the factors reversed, or reverse the Hochschild bar chains,
with the usual sign (−1)^{n(n+1)/2} in degree n. We use actual
unital algebra maps into the two linking algebras for the mixed maps.

Thus the reduced mixed complexes X of A and Y of B map to Z.
Their Hochschild maps are isomorphisms in degrees ≥2, injective
in degree one, and have identical images in all degrees. We next
justify injectivity in degree zero and the cyclic conclusion.

## A mixed-complex argument

For a finite-dimensional split basic complex algebra the reduced
periodic complex is acyclic. Here are details for the ingredient used
below. Project the ordinary bar chains to the normalized chains
relative to the vertex algebra D₀, whose terms are

    (A ⊗_{D₀} J^{⊗_{D₀} n}) / [D₀,−],          J=rad A.

This respects b and Connes' operator by the formulas inserting a
unit and cyclically rotating. It gives a Hochschild quasi-isomorphism
by comparing bar resolutions, since the relative bar terms are
projective by semisimplicity of D₀ on both sides and the normalized
relative bar is exact by insertion of the unit before normalization.
It gives the same comparison after reducing, using the split vertex
projection. A Hochschild quasi-isomorphism of nonnegative mixed
complexes induces a periodic quasi-isomorphism: in the cone solve
for a boundary successively from low to high homological degrees,
using b-acyclicity each time and the product convention for periodic
chains.

In the reduced relative chains filter by total radical degree of all
factors. At fixed associated degree the number of radical letters
is bounded, and the Hochschild boundary merging two radical letters
reduces this number. At fixed positive letter number m the remaining
two terms are copies of the cyclically balanced space of m radical
letters, one with a vertex first and one with a radical letter
first. The two periodic arrows are 1−τ and 1+τ+⋯+τ^{m−1}, where
τ is signed cyclic rotation with sign (−1)^{m−1}. They give an
exact complex in characteristic zero by averaging. The finite
filtration at fixed total degree proves acyclicity there. Finally
lift successively through total radical degrees. This converges in
the product of the chain spaces, since radical nilpotence bounds the
total degree at each chain degree. This proves the needed acyclicity
and applies to X,Y.

To see injectivity on HH₀, suppose a b-cycle x₀ of X maps to a
boundary in Z. Complete x₀ inductively to a periodic cycle whose
image is a periodic boundary. Namely, write f:X→Z, and start with
f x₀=b y₁. Given

    f x_{2j}=b y_{2j+1}+B y_{2j−1},      b x_{2j}=−B x_{2j−2},

where B denotes Connes' operator and negative terms are zero, the
class of B x_{2j} maps to zero. By positive Hochschild injectivity
choose x_{2j+2} with b x_{2j+2}=−B x_{2j}. The difference
f x_{2j+2}−B y_{2j+1} is closed. By Hochschild surjectivity in
degree 2j+2 adjust x_{2j+2} by a cycle so the difference is a
boundary and choose y_{2j+3}. Periodic acyclicity of X makes the
resulting cycle a boundary, so x₀ was a b-boundary. The same
argument applies to Y.

Replace Z in degree zero by the inverse image of the common HH₀
image, leaving all higher chain spaces unchanged. This is a mixed
subcomplex Z' through which both maps factor. It has the same positive
Hochschild groups. Now either cone of the maps into Z' has Hochschild
homology concentrated in degree one, there canonically

    U = HH₁(Z') / im HH₁(X) = HH₁(Z') / im HH₁(Y).

Its cyclic homology is zero in even degrees and canonically U in
each odd degree, by the ordinary exact sequence, with periodicity
an isomorphism in the odd degrees. Every such odd class lifts to
a periodic cycle of the cone: extend a representing finite cyclic
chain successively to higher odd chain degrees since the obstructions
are positive even Hochschild classes and vanish. The connecting map
to ordinary cyclic homology of X or Y is therefore zero by periodic
acyclicity, using truncation of a periodic cycle and naturality.
Consequently both ordinary cyclic maps into Z' are injective and
onto in even degrees. In odd degree 2m+1 their common image is the
kernel of

    HC_{2m+1}(Z') → HC₁(Z') → U,

where the first map is m-fold periodicity and the second is the
quotient HH₁(Z')→U, well defined since the Connes image of HH₀(Z')
lies in the common degree-one image. This proves the comparison
in the theorem, using Z' as the common mixed complex. All maps
respect Connes' sequence.

## Scope

The positive Hochschild splitting and the reduced comparisons remove
the common radical contribution to degree zero. They leave precisely
the two semisimple summands of dimensions s(A) and s(B). Their
equality is the remaining counting problem.
