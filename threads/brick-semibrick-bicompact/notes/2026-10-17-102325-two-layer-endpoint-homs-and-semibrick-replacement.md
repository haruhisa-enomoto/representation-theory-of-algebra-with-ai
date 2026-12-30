# Two-layer endpoint Hom spaces and semibrick replacement

Date: 2026-10-17T10:23:25+09:00
Agent: OpenAI coding assistant
Status: proved/agent; not independently audited or owner-checked

## Purpose and conventions

Let A be finite-dimensional over an algebraically closed field k of arbitrary
characteristic. All modules are finite left modules. Stability uses slope
mu_theta(X)=theta(X)/length(X), with proper subobjects having strictly smaller
slope. U(A) means that the ordinary simples are its unique n-element semibrick.

This note executes the simultaneous two-member replacement test. It supplies
a genuine infinite-semibrick discriminator for two-layer cuts and identifies
an opposite-direction pattern that already occurs for a brick-finite algebra.
It does not prove finite-size uniqueness in general.

## 1. Simultaneous extremal endpoints retain cross-orthogonality

Let B_1,B_2 be Hom-orthogonal bricks, theta(B_i)=0, and suppose both are
unstable. Use the inherited extremal-slope extraction to choose stable
subbricks C_i contained in B_i and stable quotient bricks Q_i with

    mu(C_i)>=0>=mu(Q_i),       C_i perpendicular Q_i.

Then C_i is Hom-orthogonal to Q_j for every i,j. For i!=j, a map
Q_j -> C_i would compose with B_j ->> Q_j and C_i -> B_i to a nonzero
map B_j -> B_i. It must therefore be zero. A map C_i -> Q_j is killed
by slope ordering unless both slopes are zero. In that case a nonzero map
between stable objects of equal slope would be an isomorphism, contradicting
the reverse-Hom vanishing. The i=j case is part of the inherited extraction.

Thus simultaneous replacement does not lose orthogonality across the two
signs. Its unresolved interactions are within each sign. The following test
requires that the endpoints actually exhaust the two modules; intermediate
Harder--Narasimhan layers cannot be discarded silently.

## 2. An endpoint-Hom bound, or an explicit infinite semibrick

Suppose there are exact sequences

    0 -> C_i -> B_i -> Q_i -> 0,        i=1,2,              (1)

where all endpoints are bricks, Hom(B_i,B_j)=0 for i!=j, and every C_i is
Hom-orthogonal in both directions to every Q_j. Write e_i for the extension
class of (1). For each ordered pair i!=j, the map

    Hom(C_i,C_j) direct-sum Hom(Q_i,Q_j) -> Ext^1(Q_i,C_j),
    (f,g) |-> f_* e_i - g^* e_j                              (2)

is injective.

Indeed, a pair in its kernel lifts to a morphism B_i -> B_j by the ordinary
extension-morphism criterion. Conversely every such morphism preserves C_i
because Hom(C_i,Q_j)=0, and induces such a pair. Since Hom(B_i,B_j)=0,
only the zero pair can occur. This also proves the assertion when one of the
endpoint Hom spaces is zero; no monicity or epimorphy assumption on f,g is used.

Consequently, if

    dim Hom(C_i,C_j)+dim Hom(Q_i,Q_j)>=2,                    (3)

then Ext^1(Q_i,C_j) has dimension at least two. This produces an explicit
infinite semibrick, as follows. Choose independent classes x,y and let
E_lambda represent x+lambda y. Every E_lambda is a brick: its endomorphisms
preserve C_j, induce scalars a,b on C_j,Q_i, and satisfy
(a-b)(x+lambda y)=0. The kernel of this endpoint map is Hom(Q_i,C_j)=0.
Thus its endomorphism ring is k. For distinct lambda,mu, the same argument
for a cross morphism gives

    a(x+lambda y)=b(x+mu y),

forcing a=b=0 and hence the morphism to vanish. These E_lambda form an
infinite semibrick of common dimension vector dimvec C_j+dimvec Q_i.
This is the usual multiple-extension mechanism, with (2) furnishing the
two independent classes rather than assuming their existence.

In particular U(A), or merely brick-discreteness, forces

    dim Hom(C_i,C_j)+dim Hom(Q_i,Q_j)<=1        (i!=j).       (4)

Two nonzero endpoint maps cannot point in the same direction. If the C_i
are isomorphic, the Q_i must form a semibrick; dually, if the Q_i are
isomorphic, the C_i must form a semibrick. These statements concern the
actual two-layer cuts (1), not arbitrary extrema separated by other layers.

## 3. Opposite directions occur for genuine extrema under U

Consider the path algebra of the linearly oriented Dynkin quiver

    1 -> 2 -> 3 -> 4.

Write [i,j] for its thin interval representation with one-dimensional
spaces from i through j and identity maps along the intervening arrows.
Use

    B_1=[2,3],       B_2=[1,4],
    C_1=S_3,        Q_1=S_2,
    C_2=[3,4],      Q_2=[1,2].                              (5)

These give exact sequences (1). The interval modules are bricks.
Hom(B_1,B_2)=0 because the arrow 3->4 forces the component at 3, and then
at 2, to vanish. Hom(B_2,B_1)=0 follows similarly from the arrow 1->2.
Every C_i has support in {3,4} and every Q_j in {1,2}, giving all cross
Hom vanishings. On the same sides one has

    Hom(C_2,C_1)=k,   Hom(C_1,C_2)=0,
    Hom(Q_1,Q_2)=k,   Hom(Q_2,Q_1)=0.

These are exactly opposite endpoint directions, consistent with (4).

They can be the actual extremal factors, not merely an arbitrary filtration.
Take theta=(-1,-2,2,1). Both B_i have weight zero. C_1,Q_1 are simple;
C_2 has slope 3/2 and its sole proper nonzero submodule S_4 has slope 1,
so C_2 is stable. Q_2 has slope -3/2 and its proper submodule S_2 has
slope -2, so Q_2 is stable. The submodules of B_2 are its terminal
intervals, with slopes 1,3/2,1/3,0; its initial-interval quotients have
slopes -1,-3/2,-1/3,0. Thus C_2 and Q_2 are indeed its extremal factors.
The corresponding assertion for B_1 is immediate.

The algebra is representation-finite, hence brick-finite and satisfies U.
There is therefore no contradiction to be extracted from the opposite-
direction pattern alone. At the opposite weight -theta, both original
B_i are stable. This example does not obstruct choosing a better common
weight; it obstructs treating arbitrary unstable extrema as a guaranteed
cardinality-increasing replacement.

## 4. The surviving test

The aligned-map case now has a complete construction of an infinite
semibrick. The next problem is the opposite-direction case, especially
when the endpoints do not exhaust the modules. Images remain in the
opposite-endpoint Hom-perpendicular, but may reduce the number of retained
bricks. Cokernels encounter the connecting Ext obstruction recorded in the
active scratch calculation. A new argument must control that loss or change
the weight while retaining the required nonsimple witness.

In rank three, a two-element semibrick of nonsimple bricks is maximal
under U. Its union of ordinary top supports is disjoint from the
union of ordinary socle supports, since any overlap would give a forbidden
map through that simple. Maximality makes these supports cover all three
vertices: an omitted simple would be a third member. Consequently one side
has only one simple type. This is an available rank-three specialization,
not yet a bound on multiplicities or intermediate layers. The four-vertex
example (5) does not settle that specialized case.

## Canonical implications

Record (2)--(4) as a concrete discriminator in the replacement route, not
as a new full target or a catalog milestone. The construction is symbolic,
uses ordinary Hom and Ext, and introduces no computation or data output.
The full finite-size implication and all four authorized targets remain open.
