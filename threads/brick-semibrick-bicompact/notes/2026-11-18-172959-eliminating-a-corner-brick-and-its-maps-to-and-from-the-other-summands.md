# Eliminating a corner brick and its maps to and from the other summands

Date: 2026-11-18T17:29:59+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let i be a loopless vertex of a basic finite-dimensional algebra A
over an algebraically closed field, e=1−eᵢ and B=eAe. Write F for
the quotient of coinduction by intermediate extension, a vector
space at i. A cogenerated lift X(M,U) has M=eX, U⊆F(M), and its
maps are the corner maps taking the specified subspaces into one
another. The same analysis works in a fixed successive radical
layer at a vertex with loops, with F that additive layer functor.
[The lift and its Hom formula](2026-11-18-170640-brick-families-after-deleting-one-loopless-vertex.md#submodules-over-the-corner).

**Theorem.** Suppose infinitely many A-bricks restrict at a loopless
deletion to sums from a fixed finite list of indecomposables. If
each restriction uses at most two distinct types, one of them a
brick in each mixed sum, and all endomorphism algebras on the list
are commutative, A has an infinite semibrick of one ordinary vector.
The two types in a mixed sum may have maps in either or both directions.

The reduction used for this theorem applies also when the remaining
corner module is arbitrary. It removes one corner brick from the
restriction, retains all morphisms of the lifts, and quotients
the remaining corner Hom spaces by maps factoring through copies
of the removed brick.

## The two subspaces after removing all copies of one brick

Fix a B-brick D with F(D)=k, choosing a basis of this line.
Write M=N⊕(D⊗E), where N has no summand D, and m=dim E. Set

    G=F(N),   S=im(Hom_B(D,N)→G),   P=im(Hom_B(N,D)→G*),
    T=P*,     π:G→T,                 C=ker π / S.

Here π is evaluation. Assume the two displayed maps defining S
and P are injective. This holds for a brick lift with m>0 and
F(M)≠0: any element acting by zero on F(M) preserves U, so its
scalar lift is zero. It also holds with m=0 when D is both a
quotient and submodule of M: compose with the given epimorphism
or monomorphism and use faithfulness on End_B(M). Since no
composite D→N→D can be invertible, P annihilates S. For different
N,N' satisfying these assumptions, the corner maps N→N'
factoring through sums of D act as exactly Homₖ(T,S'), with
that ideal detected faithfully by F. Indeed composition identifies
S'⊗P with its tensor space of maps G→G'.

For the following reduction take subspaces U⊆G⊕E satisfying

    U ∩ (S⊕E)=0,                 (π⊕1)U=T⊕E.                      (1)

Every brick lift with m>0 and M different from D satisfies (1).
The maps M→D and D→M yield the whole rectangle of linear maps
T⊕E→S⊕E acting on G⊕E. If the first intersection in (1) is
nonzero, choose a nonzero rank-one map landing in it. If the
second projection is not onto, choose a nonzero rank-one map
killing its image. Either one preserves U, while its factorization
through one D precludes an invertible corner map. The same proof
works with m=0 if both S and P are nonzero, for example when D
is a common submodule and quotient.

Define U⁺ to be the projection of U in G/S, ignoring its E-part.
Define U⁻={x∈ker π : (x,0)∈U}. Then

    U⁺→T is onto,       U⁻∩S=0,       (U⁻+S)/S ⊆ U⁺∩C,
    dim(U⁺∩C)−dim U⁻=m.                                             (2)

Indeed projection identifies U with U⁺. On the subspace U⁺∩C
the E-component of the unique lift is onto E by (1), with kernel
the image of U⁻. In particular m≤dim C.

Conversely, given the two spaces in (2), lift U⁺ linearly to G,
using U⁻ as the specified lift of its image in C. On U⁺∩C choose
an epimorphism to E with kernel that image and extend it linearly
to U⁺. Taking the graph of these two maps gives (1).

For two sets of data the exact morphism space of their lifts is

    { [a]∈Hom_B(N,N')/[add D] :
        a(U⁻)⊆U'⁻,       ā(U⁺)⊆U'⁺ }.                             (3)

Here [add D] denotes maps through sums of D and ā is the induced
map on G/S. On U⁻ the action uses F(a) on ker π; a factored
map vanishes there and vanishes modulo S' everywhere. A map of
the original lifts induces (3) by projecting to N,N'. Conversely
start with any representative a of a class in (3). For (x,y)∈U
there is a unique (x',y')∈U' with x'≡F(a)x modulo S', by the
identification of U' with U'⁺. The map (x,y)↦(x'−F(a)x,y')
vanishes on the kernel of U→T⊕E, since that kernel is U⁻ and
a carries it into U'⁻. Thus it factors uniquely through T⊕E
as a linear map to S'⊕E'. Its four entries give respectively
the correction to a through D and the three remaining corner
blocks. They are available and unique by the tensor description
and the two injectivity assumptions. This constructs the desired
map independently of the chosen representative. Composition in
(3) is composition modulo [add D]. In particular different choices
in constructing U in (2) give isomorphic lifts.

For a brick-discrete A and a brick-finite B this reduction removes
a quadratic-dimensional space of corner endomorphisms from every
sufficiently large cogenerated brick. Indeed M surjects onto and
contains Dʳ for a B-brick D and r≥c dim M by the [common-copy
bound](2026-11-18-124136-common-brick-multiplicities-and-extensions-with-projectives.md#a-common-brick-over-brick-finite-algebras).
The nonzero composite through a copy of D acts nontrivially on
F(M), so F(D)≠0. Distinct lines in F(D) would give a fixed-vector
brick family, hence dim F(D)=1. The exceptions F(M)=0 are among
the finitely many intermediate extensions of corner bricks. The
difference between dim End_B(M) and dim(End_B(N)/[add D]) is

    (dim S + m)(dim P + m) ≥ r².

The remaining conditions are the two subspaces in (2); the
quadratic estimate alone does not bound their stabilizers.

## One remaining summand type with square-zero endomorphism radical

Suppose N=Vⁿ with V indecomposable and different from D; take
n,m>0. Suppose F(V)=G₀ is faithful for H=End_B(V) and its
nonzero radical acts by the whole space Homₖ(T₀,Z₀), where
Z₀=(rad H)G₀ and a vector-space splitting G₀=T₀⊕Z₀ is chosen.
The radical kills Z₀. Write P₁⊆G₀* and S₁⊆G₀ for the corner
maps V→D and D→V, respectively. Assume they are faithful on
these Hom spaces, as is necessary in any input brick.

Every mixed brick must have P₁⊆T₀* and S₁⊆Z₀. Indeed the radical
maps T₀ⁿ→Z₀ⁿ force U to project onto T₀ⁿ and meet Z₀ⁿ in zero.
In particular dim U≤n dim T₀+m. By (1), dim U≥n dim P₁+m.
If an element of P₁ were nonzero on Z₀, right composition with
the full radical would place all of T₀* in P₁ as well, contradicting
dim P₁≤dim T₀. Dually (1) gives dim U≤n(dim G₀−dim S₁), while
surjectivity onto T₀ⁿ gives the opposite lower bound n dim T₀.
An element of S₁ outside Z₀ would generate all of Z₀ under the
radical, contradicting dim S₁≤dim Z₀.

Choose splittings T₀=T'⊕T'' with T'=ann(P₁), and Z₀=Z'⊕S₁.
Then for some decomposition E=K⊕Q every mixed brick is equivalent
to the subspace

    U = { (t, z(k), k+h(t')) : t∈T₀ⁿ, k∈K },
    z:K→(Z')ⁿ injective,           h:(T')ⁿ→Q surjective.           (4)

Here t' is the projection of t onto (T')ⁿ. To obtain (4), the
kernel of projection U→T₀ⁿ is a graph over a subspace K⊆E since
U∩Z₀ⁿ=0. The available corner maps E→S₁ⁿ remove the component
of this graph in S₁ⁿ, and (1) makes the resulting z injective.
In a linear section of the projection remove K-components by
using the graph just described. Maps (T'')ⁿ→E remove the
remaining E-components on (T'')ⁿ, and the full radical T₀ⁿ→Z₀ⁿ
removes the Z₀-components of the section. The joint surjectivity
of (1) says that h is onto Q.

The endomorphisms in (4) consist of triples a∈End(kⁿ), d_K∈End K
and d_Q∈End Q with

    a z=z d_K,                    d_Q h=h a,

and independent entries in

    Hom(Q,K),        Hom((T'')ⁿ,K),        Hom(Q,S₁ⁿ).              (5)

To verify this, on t and on Z₀ⁿ the diagonal acts by the same a.
A map on E must preserve K by (4). Its remaining off-diagonal
entry is b:Q→K. The E→S₁ⁿ entry kills K since a z and z d_K
lie in (Z')ⁿ; its restriction to Q is an arbitrary c:Q→S₁ⁿ.
The (T'')ⁿ→E entry lands in K by the equation on Q; write it
as p:(T'')ⁿ→K. On the linear section from T₀ⁿ the radical entry
is now uniquely prescribed by

    t ↦ z(p(t'')+b h(t'))−c h(t').

Every such choice gives an endomorphism. The same equations with
target spaces and maps in the appropriate slots compute maps
between two subspaces in this form.

Consequently a mixed brick must use K=0 or Q=0. If both Hom
directions between V and D are nonzero, (5) forces both K=0 and
Q=0, contradicting m>0. If K=0, then S₁=0 and the surviving
maps h form a representation of the quiver with dim T' arrows
from kⁿ to kᵐ, collectively surjective. If Q=0, then P₁=0
and the surviving z gives dim Z' arrows from kᵐ to kⁿ, collectively
injective. In both cases the original Hom equations are exactly
the quiver equations. For at least two arrows, n=m=1 and arrow
values (1,λ,0,…) give a fixed-vector infinite semibrick. With
one arrow only n=m=1 can give a mixed brick, and there is one
such orbit in the stated orientation. With zero arrows the
specified injection or surjection is impossible.

## The commutative case

To prove the theorem assume A has no fixed-vector infinite
semibrick. It is brick-discrete by the [component criterion of
Mousavand and Paquette](https://arxiv.org/abs/2407.20877v2).
Choose an infinite subfamily with a fixed set of summand types
and orientation, dualizing the generated case. For a single
indecomposable V with commutative H, the [commutative action
theorem](2026-11-18-171924-extensions-split-on-a-corner-and-commutative-endomorphism-actions.md#a-commutative-endomorphism-algebra-on-one-summand)
excludes any brick lift of Vⁿ for n>1, and all lifts with n=1
have bounded dimension. If both mixed types are bricks the
[finite list of corner bricks theorem](2026-11-18-170640-brick-families-after-deleting-one-loopless-vertex.md#the-poset-of-summands-and-the-kronecker-family)
already gives a family. Otherwise denote the brick by D and the
nonbrick by V. Both their coefficients are nonzero with faithful
action, and dim F(D)=1. The commutative action theorem leaves
exactly the full square-zero action just treated or the regular
module F(V)=k[z]/(z³) over H=k[z]/(z³).

For the cubic action, zero Hom in both directions gives the
[cubic and line plane family](2026-11-18-171044-stable-brick-families-at-a-loopless-vertex-with-local-uniserial-corners.md#planes-on-at-most-four-branches);
its Hom calculation uses only the two regular coefficients and
orthogonality. Otherwise put d=dim Hom_B(V,D)+dim Hom_B(D,V)≥1
and v=dim U. The scalar kernel of End_B(M)→Homₖ(U,F(M)/U) gives

    1 ≥ v²−(3n+m)v+3n²+m²+d nm
      ≥ 3n²/4 + 3m²/4 + (d−3/2)nm
      ≥ (n²+m²)/2.

Thus a mixed brick requires n=m=1, d=1 and v=2. The equality in
the first bound gives a full-dimensional orbit in the irreducible
Grassmannian, hence at most one such orbit. Together with (4)–(5)
this proves the theorem. In particular infinite restrictions on
these two fixed types cannot be accounted for by maps between a
corner brick and a commutative nonbrick summand.
