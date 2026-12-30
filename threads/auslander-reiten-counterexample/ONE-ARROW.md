# How to move a first self-extension out of positive degrees

Assume the quiver representations, projective resolutions and Ext
of a first course using Auslander, Reiten and Smalø. We will use complexes
to keep track of degree shifts. The only features of the singularity
category needed here will have short proofs on complexes.

Work with finite left modules over finite-dimensional algebras over a
field k. Choose q in k of infinite multiplicative order. In characteristic
zero take q=2. Starting with two parallel arrows we will construct a
finite-dimensional **symmetric** algebra T and a finite nonprojective
module Y with

    Extⁱ_T(Y,Y⊕T)=0     for all i>0.

This refutes the Auslander–Reiten conjecture (ARC) under the stated field
hypothesis. The proof has status `proved/agent`, pending independent audit
and owner review.

## What problem are we going to solve?

On the Kronecker quiver there is a family of representations on two lines
with arrows 1 and t. A point of this family has one first self-extension.
There are no maps or extensions between different points. We can arrange
for successive points to enter a single resolution, so that we get a
nonperfect module M with exactly the original first self-extension.
Here perfect for a module means finite projective dimension.

The hard step is to remove this last class without making the object
perfect. Our construction has two parts.

* We put two copies of an object at the ends of an arrow. To extend
  this diagram by itself, the two extensions at the ends must agree
  along the arrow. We arrange that agreement forces **both** extensions
  to split.
* That check concerns ordinary Ext. When we take syzygies a class can
  reappear. We compute its degree and choose the arrow to put it in
  degree −1. This gives the symmetric example too.

Here is the degree calculation we will explain. A line is one copy of k.

    comparison at the arrow       ordinary calculation    correction
    matching two extensions       a line at 0, two at 1    a line at 1
    deleting two endpoints        a line at d              a line at 1
    both together                 a line at d, two at d+1  a line at 2

We must glue using the class in degree d. The correction then reappears
on high syzygies in degree 2−d. So we want d=3. The construction gets
there by using the same first extension twice.

## 1. What can come back on taking syzygies?

A complex is perfect if it is represented by a bounded complex of finite
projective modules. We write O(X,Y) for the usual complex computing
derived Hom over the algebra A in question. Write [X,Y] for its cohomology
in all degrees. For modules this is Ext, with Hom in degree zero.
We use cochains, so [s] moves a class in degree i to degree i−s.
A cone of a map X→Y has underlying terms Y⊕X[1], with the map inserted
into the differential. A fibre is a cone shifted by [−1]. Each gives
the usual long exact sequence in cohomology.

For example, if [X,Y] is one line in degree two and [X,Z] is just
k in degree zero, applying O(X,−) to a short exact sequence
0→Y→Z→W→0 gives [X,W] in degrees zero and one. The degree-one
class is the one that maps to the degree-two class by the connecting
homomorphism. We will use this calculation with degree four in place
of degree two.

Take bounded-above resolutions by finite projectives for two bounded
objects X,Y. In a given degree of O(X,Y) a map has a component for every
position of the first resolution. Let I(X,Y) consist of those maps
having only finitely many nonzero components in that degree. Write Q
for the quotient complex. Thus

    I(X,Y) → O(X,Y) → Q(X,Y)

gives a long exact sequence. There are three useful rules.

1. We can calculate the correction I by
   `O(X,A) ⊗ᴸ_A Y`. Indeed maps out of a single finite projective P
   are Hom(P,A) tensored with the target. The tensor of complexes uses
   direct sums, which gives exactly the finite support condition.
   The projective resolution of Y computes the derived tensor.
2. If either argument is perfect, Q is acyclic. This is immediate
   using a bounded projective resolution on that side. All three
   calculations respect cones in either argument, as one sees by
   writing the two rows or columns for a cone. In particular replacing
   an object by one differing by a perfect cone does not change the
   cohomology of Q.
3. All calculations with external products over k, denoted by ⊠,
   factor for O and I when the objects and their regular duals
   O(X,A) are bounded in cohomology. For O one tensors projective
   resolutions and uses bounded targets. For I apply rule 1 and use
   those bounded regular duals. We use the same argument for O alone
   with bounded targets, without any condition on the regular duals.
   Here X₁⊠X₂ is just X₁⊗ₖX₂ with the two algebra actions in the
   separate positions. A complex is bounded in cohomology if its
   cohomology is zero outside a finite interval. In calculations
   we may replace it by a bounded complex by truncating at both ends
   using kernels and cokernels.

No identification of the quotient with another category is required.
For readers using singularity categories, H*Q computes the maps there.

Suppose we can construct a bounded object Z over Γ with bounded regular
dual and

    [Z,Z]=k,      H*I(Z,Z) is a line in degree zero,      Z nonperfect.  (1)

Then the map H⁰I→[Z,Z] is zero. A finite-support chain map factors
through a finite final segment of the target resolution, so an invertible
one would make Z a summand of a perfect object. Consequently H*Q(Z,Z)
consists of lines in degrees −1 and 0.

Why does this solve ARC? On a projective resolution P of Z take
X=coker(P^{−n−1}→P^{−n}) with n large. The remaining tail resolves X,
so Ext^{>0}(X,Γ)=0 by boundedness of the regular dual. Removing the
finite final segment leaves X[n]. Thus H*Q(X,X)=H*Q(Z,Z) by rule 2.
In particular X is nonprojective. In rule 1 for I(X,X) the dual
can now be replaced by Hom(X,Γ) in degree zero. Hence I(X,X) is
concentrated in nonpositive degrees up to quasi-isomorphism. The long
exact sequence gives, for i>0,

    Extⁱ(X,X) = HⁱQ(X,X) = 0,       H^{−i}I(X,X) = H^{−i−1}Q(X,X) = 0.

For the second equality use vanishing of ordinary negative Ext for
modules. Section 6 explains why these two vanishings give the symmetric
example. We will use (1) as our design criterion.

## 2. What we ask of the arrow

Take a finite algebra B, an exact k-linear endofunctor F on its
modules and a module N. Form the algebra Γ whose modules are diagrams

    F(A) → A'       with A,A' over B.

Concretely the two diagonal blocks are B and the lower-left block
is the bimodule F(B). Its right action is given by right multiplication
on the argument B. The functor is tensor by this bimodule, as one
checks on free presentations. Exactness makes it projective on the
right. Use two Γ-modules

    U = (0, N, 0),           V = (N, F(N), identity).

These are the left adjoints of taking the target and taking the
source, applied to N. In other words, maps from U into a diagram
are the same as maps from N to its target, and maps from V are
the same as maps from N to its source. Both adjoints are exact
and preserve projectives.
It follows that the two diagonal calculations for O and I are the
ones for N. The reverse calculations from V to U vanish. The forward
calculations from U to V are

    O_F(N)=O_B(N,F(N)),          I_F(N)=O_B(N,F(B)) ⊗ᴸ_B N.             (2)

For example a map from the induced target is specified by its map
into the target entry. When using a resolution of V that entry is
F applied to a projective resolution of N. Keeping only finite-support
maps gives the second formula by termwise evaluation. The same reasoning
gives the diagonal and reverse assertions. To bound the regular duals
it suffices to bound [N,B] and [N,F(B)], the only possible tests
against the columns of Γ.

We plan to have [N,N]=E consisting of the identity and a first
extension x, and I(N,N)=0. Let w be a class in Extᵈ(U,V) and set

    Z = cone( U[−d] → V )       using w.

The complex O(Z,Z) is the fibre of the difference of actions
from the two diagonal entries into O(U,V)[d]. Indeed on the induced
resolutions the reverse matrix entry vanishes termwise. In the
endomorphism complex of the cone, the other off-diagonal entry
is a subcomplex. The connecting map from the diagonal is composition
on the two sides with opposite signs.

So how many ordinary classes do we need from U to V? The two identities
must give the same nonzero class w. In degree one, the two copies of x
must give independent classes to kill both extensions, and span to
leave no cokernel. To get just k we therefore want exactly one class
in degree d and two in degree d+1, with those actions. Equivalently
we want the pairs of elements of E with equal scalar terms, shifted
to start in degree d.

For I the computation has just one term. Since the diagonal and reverse
entries vanish, applying I to the cone in the two arguments gives

    I(Z,Z) ≃ I(U[1−d],V) ≃ I_F(N)[d−1].                               (3)

Thus a line in degree j in (2) becomes a line in degree j−d+1 in (3),
and then contributes in degree j−d to Q when the comparison is zero.
We will get j=2. This explains the target d=3.

## 3. How to make two extensions independent

For now assume we have an algebra R with a source s and a module M
such that

    sR=k s,       sM=k,       [M,R] bounded,       I(M,M)=0,
    [M,M]=E=k·1 ⊕ k·x,        |x|=1.                                   (4)

Section 5 constructs these data from two parallel arrows. The line
at s lets us separate the scalar part from the extension part.
We want to allow the two copies to vary separately everywhere else,
while requiring agreement on this one line. Let S_s
be the simple at the source. It is injective. Every Y maps onto
S_s⊗ₖsY just by keeping its source space. Define

    W(Y) = Y ×_{S_s⊗ₖsY} (M⊗ₖsY).

This keeps Y and adds a copy of M for each source vector, identifying
the source spaces. The pullback is the kernel of the difference of
two surjections. The three functors in that difference are exact,
so W is exact. Take g:M→W(M) to be the diagonal.

Applying O(M,−) gives the pairs in E⊕E with common scalar term, since
[M,S_s]=k and the difference onto k is surjective. Precomposing g
with x gives (x,x). Applying W to x and then composing with g gives
(x,0), since an extension splits on vector spaces at s. These are
the required independent classes, in every characteristic.

For I_W(M) use the same kernel sequence but evaluate the three
functors on R before tensoring, as in (2). The identity contributes
I(M,M)=0. The other two functors give O(M,M) and O(M,S_s), since
sR⊗ᴸ_R M=k. Thus H*I_W(M) is the kernel of E→k, a line in degree one.
All regular tests are bounded by the same sequence. This is the
first row of the degree calculation.

If we stopped with W and g we would have d=0 and j=1. The first
extension would come straight back in Q. We need a way to delay the
ordinary calculation more than the correction.

## 4. How to delay only the ordinary calculation

We want to tensor the previous arrow with an operation that makes
one ordinary class in degree three and one correction in degree one.
Here is why deleting vertices can do this. Suppose an injective L
has only scalar endomorphisms. If we remove its simple socle P,
the connecting homomorphism brings the classes in [L,P] down one
degree. Removing the source of the resulting diagram can then
remove the unwanted scalar. For the correction we will arrange
that the first deletion already removes everything. The only
contribution will come from the second deletion. To make this
work we first need [L,P] to be a single line of controllable degree.

Adjoin a sink t to R by the row DM, where D is k-duality. A module
over the resulting algebra C is a triple

    (Y,V,Y→M⊗ₖV),        Y over R, V a vector space.

In fact specifying this map is the same as specifying DM⊗_R Y→V.
Write L=(M,k,identity) for the injective at t, P=(0,k) for the
simple projective there, and M⁰=(M,0). We have

    0 → P → L → M⁰ → 0.

For maps out of L, testing against L gives k by injectivity.
Testing against M⁰ gives E because forgetting the sink preserves
projectives and has exact right adjoint Y↦Y⁰. The map k→E sends
1 to 1. Thus the first extension x gives a single class in [L,P]
in degree **two**. The regular dual of L is bounded. Each projective
is an extension of an inflated projective by copies of P, allowing
zero in either position.

The inclusion P→L induces an isomorphism I(L,P)→I(L,L). Here are
the details of this point. On any Y over C delete the sink by taking
the quotient by P⊗ₖtY. On L the result is M⁰ and on C it is R with
the right action through C→R. The correction for this deletion is

    O_C(L,R) ⊗ᴸ_C L ≃ O_R(M,R) ⊗ᴸ_R M = 0.

The first step uses the same right adjoint and R⊗_C L=M, with R
a projective right C-module obtained by taking the old rows.
Consequently the removed subfunctor accounts for all of I(L,L).
Its contribution is O_C(L,P) since tL=k, proving the assertion.

Now take A=C⊗C with source u=(s,s) and sink v=(t,t). Put

    L₂=L⊠L,          P₂=P⊠P.

By the product rule [L₂,L₂]=k and [L₂,P₂] is one line in degree
**four**. Also I(L₂,P₂)→I(L₂,L₂) is still invertible.

On A-modules delete the sink v and the source u. More precisely
use the two exact sequences of exact functors

    0 → P₂⊗ₖvY → Y → Y₊ → 0,
    0 → Π(Y) → Y₊ → S_u⊗ₖuY → 0,

with S_u the injective simple at u. Here uL₂=vL₂=k.

* In O the first deletion leaves k in degree zero and a line in
  degree three, by the long exact sequence from the degree-four
  calculation. The second deletion removes the scalar, since the
  composite L₂→(L₂)₊→S_u is the source quotient.
* In I the first deletion leaves zero, by the isomorphism just
  proved. The second gives the fibre of zero mapping to k, a line
  in degree one. Indeed uA⊗ᴸ_A L₂=k, and [L₂,S_u]=k.

Thus H*O_Π(L₂) and H*I_Π(L₂) have exactly the desired degrees three
and one. The same exact sequences show [L₂,Π(A)] bounded. In general
using m copies would give 2m−1 and 1. Two are the first number of
copies that makes the ordinary degree exceed the total correction
degree 1+1, and they give precisely 3.

We can now specify every item in §2. Take

    B=A⊗R,       N=L₂⊠M,       F=Π⊠W,       w=z⊠g,

where z is any generator of H³O_Π(L₂). For the product of functors
take the tensor product of their bimodules. This gives an exact
functor on all B-modules, since the bimodules are projective on
the right. The calculations in (2) factor on the indicated
external products by the same tensor argument as in §1.

The two L factors contribute only identities to [N,N], and the
M factor makes I(N,N) zero. Boundedness of [N,B] and [N,F(B)] follows
from the factor bounds above. The ordinary mixed classes and their
actions are exactly those of §3 moved up three places by z. The
mixed correction is one line in degree 1+1=2. Thus (3) puts I(Z,Z)
in degree zero, and the difference of actions leaves [Z,Z]=k.
Finally M is nonperfect because I(M,M)=0 but [M,M]≠0. The same
argument works for N. Restricting Z to the source of the arrow
algebra gives N, and this restriction preserves projectives. This
proves nonperfectness of Z and completes (1).

## 5. Why the Kronecker point satisfies (4)

Let H be the path algebra of the two parallel arrows. On two lines
put the representation X_t=(1,t). Maps to X_u are the kernel of
the matrix with rows (1,−1),(t,−u). Its cokernel computes Ext¹
by the two-term quiver presentation, and there are no higher Ext.
Thus [X_t,X_u]=0 for t≠u and we get one line in degrees 0 and 1
each for t=u.

Let σ multiply the second arrow by q. Freely adjoining a square-zero
differential twisted by σ gives the algebra R₀. Its modules are
H-modules Y with an H-linear map d:σY→Y satisfying d σ(d)=0.
Explicitly R₀=H⊕J with J the invertible bimodule for σ, meaning
J⊗_H Y=σY. Use the bimodule actions for multiplication and J²=0.
Write bar for giving a module zero differential and M₀=bar X₁.
The free differential on Y has underlying module Y⊕σY and gives

    0 → bar σY → R₀⊗_H Y → bar Y → 0.                                 (5)

For Y=σⁱX₁ with i>0 the middle term has no maps in any degree
to M₀, by induction adjunction and the distinct parameters.
Repeated dimension shifting gives [bar σX₁,M₀]=0, since any given
Ext degree eventually becomes negative. Then i=0 in (5) gives
[M₀,M₀]=[X₁,X₁]=E.

We need the other direction too. As a left R₀, right H bimodule,

    R₀ ≃ Hom_H(R₀,J),     r ↦ (a ↦ projection of ar to J).

Indeed the H summand of the argument reads the J part of r, and
the J summand reads the H part by right multiplication. These
are all endomorphisms of the left H-module J since J is a twist
of H. This is coinduction. Therefore O_{R₀}(M₀,R₀) restricted on
the right to H is O_H(X₁,J), bounded above by one. Tensor it
over R₀ with the middle term of (5) for Y=σⁱX₁. The result is

    O_H(X₁,J) ⊗ᴸ_H σⁱX₁ ≃ O_H(X₁,σ^{i+1}X₁)=0     for every i≥0.

The isomorphism uses the finite projective resolution of X₁.
The tensor of the regular dual with any module has cohomology
bounded above by one, by taking a resolution of that module.
Thus on tensoring (5) the zero middle terms shift any fixed
degree up past this bound. We get I(M₀,M₀)=0.

It remains to supply an actual source. Choose either Kronecker
vertex e. Adjoin a vertex s to R₀ with one arrow to e and no
additional relations. A module over this algebra R is a map
V→eY with Y over R₀. Use M=(k→eM₀) with identity map.
Forgetting s has exact right adjoint Y↦(eY→eY) using the identity,
and exact left adjoint j adding a zero at s. Thus [M,M]=E. Moreover

    0 → jM₀ → M → S_s → 0,

where S_s has projective dimension at most one because the radical
of the source projective is j(R₀e). Its maps to M vanish in every
degree by the right adjunction, so I(S_s,M)=0 too. The left
adjunction gives I(jM₀,M)=I(M₀,M₀). For this equality restrict a
resolution of M to R₀, which preserves projectives, and apply
adjunction to its finite-support maps from an induced resolution.
The same adjunction gives bounded [jM₀,R]. This proves all of (4).

## 6. A module over a symmetric algebra

For an entirely module-theoretic description of the last cone,
w∈Ext³(U,V) specifies a short exact sequence

    0 → V → K → Ω²U → 0

by dimension shifting. Here Ω takes the kernel of a projective
cover. This is the unique nonsplit extension up to isomorphism
since Ext³(U,V) is one-dimensional. The two projective presentations
give a map U[−2]→Ω²U with perfect cone, by their connecting maps.
The extension triangle then gives a map Z→K with perfect cone,
using compatibility of w with dimension shifting. Thus K has the
same Q calculation. One may take X=Ω⁶K in §1. Indeed the regular
bounds of M and L are at most 1 and 2, respectively. The two
deletions give bound 4 at L₂ and the pullback gives bound 2
at M. This gives bounds at most 6 for U,V and hence K.

Put T=Γ⊕DΓ with the usual bimodule actions and square-zero second
summand. The functional (a,f)↦f(1) gives a symmetric nondegenerate
multiplication pairing. Set Y=T⊗_Γ X. Since positive Ext from X to
Γ vanishes, duality gives zero positive Tor of DΓ with X. Thus
tensoring a projective resolution of X with T resolves Y. By
adjunction and duality, for i>0,

    Extⁱ_T(Y,Y) = Extⁱ_Γ(X,X) ⊕ D H^{−i}I(X,X) = 0.

For the duality, the second summand before dualizing is computed
by maps from X to DΓ⊗ᴸ_Γ X, and the latter is D O_Γ(X,Γ).
Also Ext^{>0}_T(Y,T)=0 since T is self-injective. Reduction along
T→Γ takes Y to X and preserves projectives. This proves that Y
is nonprojective.

The field assumption entered only in (5) through the distinct
parameters. The construction from (4) works over any field. If
q has finite order, those parameters return and the proof of (4)
fails. The proof makes no field-independent claim for that input.
Over **every field**, [a different source of (4)](notes/2026-12-26-120908-two-adjoints-for-a-one-sided-sequence-give-the-symmetric-construction-over-every-field.md)
uses a growing sequence built from two Kronecker quivers. It needs
a separate argument with diagrams on the projective line.

For the version that moves an entire graded space of self-maps,
see [the general calculation](notes/2026-12-26-110646-deleting-both-ends-moves-the-reduced-self-extensions.md).
For an arbitrary module with eventual vanishing of self and regular
Ext and infinite projective dimension, there is a different
[construction by lifting complexes of class zero](notes/2026-12-26-114637-lifting-complexes-of-class-zero-and-the-role-of-an-even-cycle-in-auslander-reiten.md).

## 7. What else does the resolution do?

A useful check on the construction is to count its projectives.
With the Kronecker input give the twisted differential weight one
and the two original arrows weight zero. At each step of (5) one
more differential has been used. So the generators of position n
in the resolution of M have weights n or n−1. Taking external
products adds both positions and weights. Removing or adding the
vertices and taking the extension in §6 changes the difference
by only a bounded amount. Thus we can keep **every** sufficiently
high syzygy of K in one fixed interval of weights by moving its
weights down by n and adding the same constant.

This makes infinitely many modules over one ordinary algebra of
finite global dimension. Give each weight a copy of the vertices
and let each arrow increase the weight by its degree. Since the
two surviving classes of §1 have weight zero, the new shifts
prevent all positive extensions between different members.
They also keep the members pairwise nonisomorphic. This gives
arbitrarily large self-orthogonal sums of finite projective
dimension. The [proof and projective counts](notes/2026-12-26-125119-one-resolution-for-symmetric-auslander-reiten-and-unbounded-numbers-of-summands.md)
include the changes needed for the input over every field.

Another use of the growing sequence is to move **backwards**.
If we can make that operation stop at the first term, starting
farther out gives longer and longer finite projective resolutions.
The [backward construction](../representation-at-infinity/notes/2026-12-26-124439-how-a-missing-predecessor-gives-unbounded-finite-projective-dimensions.md)
explains the extra tests needed to stop and computes these dimensions.
For the Kronecker input of §5 the motion is an automorphism, so
it has no such stopping point.
