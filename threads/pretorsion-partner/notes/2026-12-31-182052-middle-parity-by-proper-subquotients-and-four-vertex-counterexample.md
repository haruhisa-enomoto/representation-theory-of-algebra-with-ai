# Computing middle parity from proper subquotients and a four-vertex counterexample

Date: 2026-12-31T18:20:52+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent for the formulas, refuted by hand for the proposed
converse, without independent audit or owner check. Section 5 explicitly
retains the evidence scope of the earlier numerical input.

Let A be a representation-finite finite-dimensional algebra over a field,
and put

    H_A(z)=∑_{(T,F)∈PT(A)} z^{|ind(T∩F)|}.

We give a recursion for H_A(−1) using only the incidence of proper
submodules and quotients of indecomposables. It simplifies to a sum over
vertex supports when A has radical square zero and is given by a quiver.
In particular, over every field the connected radical-square-zero algebra

    1→2,  2→3,  3→2,  3→4,  4→3,  4→1                         (1)

has H_A(−1)=1 and admits **no** move of the
[reduction class of Claim 62](2026-09-23-173637-middle-parity-identity.md).
This refutes the proposed converse in O9. Sections 1–4 are entirely
mathematical and use no census.

## 1. A local recursion in arbitrary finite type

Use right modules. Give each indecomposable X two membership bits
t_X=[X∈T], f_X=[X∈F]. Process the indecomposables in order of increasing
composition length. When reaching X the following four bits are determined
by strictly shorter modules. A module is called selected on a side if
all of its indecomposable summands are selected on that side.

* a is 1 when every proper quotient of X is selected on the t side.
* b is 1 when every proper submodule of X is selected on the f side.
* c is 1 when the sum of all proper t-selected submodules is X.
* d is 1 when the intersection of the kernels of all maps onto proper
  f-selected quotients is zero.

At X impose precisely

    c≤t_X≤a,       d≤f_X≤b,
    (t_X,f_X)=(0,0) allowed only if a=b=0.                       (2)

Indeed t_X≤a and its dual are necessary for closure. The other bounds
are necessary by closure under quotients and submodules of finite sums.
They suffice too. If an indecomposable X is a quotient of a sum of
t-selected modules, every component image is t-selected by the upper
bounds on the summands of the domain. If none is onto then c=1, forcing
t_X=1. The dual argument treats f. The remaining exclusion is exactly
the [critical-quotient pair criterion](2026-12-31-180806-critical-quotients-suffice-for-minimum-partners.md).
This proves (2).

Always c≤a on an admissible shorter history. If c=1, compose the
generating epimorphism with projection onto an indecomposable summand
of any proper quotient. Its component images are selected, so (2) at
that shorter summand puts it on the t side. Similarly d≤b. The signed
weight at X is −1 on (1,1) and 1 otherwise. Summing over the choices in
(2), the four unnormalized signed moments of X are

| Monomial | Signed sum |
|---|---|
| 1 | 1−bc−ad |
| t_X | a(1−b)−ad |
| f_X | b(1−a)−bc |
| t_X f_X | −ab |

For instance with a=b=1 the choices start as 10,01,11 with weights
1,1,−1. Each of c,d removes one of the two positive choices.
When a or b vanishes there is a unique choice with positive weight.

Starting with 1, eliminate the indecomposables in **decreasing** length
using this table, reducing squares of bits to themselves and expanding
Boolean functions of shorter bits as multiaffine polynomials. The scalar
left at the end equals H_A(−1) by finite summation. In particular if all
indecomposables of maximum length are removed together, their local
factor is the product of 1−bc−ad. This gives an invariant from proper
subquotients alone even when no simple projective, simple injective or
projective-injective exists.

## 2. Separated components for radical square zero

Let A=kQ/rad² in finite type. Form the separated quiver with vertices
i⁺,i⁻ and arrows i⁺→j⁻ for each i→j. Use the simple parameters
x_{i⁺}=t_{S_i} and x_{i⁻}=f_{S_i}. Fix these parameters and perform the
signed summation over all nonsimple indecomposables using (2).

Here are details of why it factors over the connected separated
components. A nonsimple indecomposable has socle equal to radical,
since a simple in the socle disjoint from the radical would split off.
Choosing vector-space complements at each vertex describes it by the
separated representation on its top and its radical, the arrows being
the original maps. The bottom spaces are spanned by the incoming images
and the outgoing maps on each top space are jointly injective. These are
exactly the separated representations with no simple direct summand.
Conversely the direct sums of the two spaces at each vertex with the
given arrows recover a module. Direct decompositions correspond since
they pass to the top and radical, and conversely separated decompositions
give direct sums of modules.

Between nonsimple indecomposables maps induce the separated maps on top
and radical and any such map lifts by the chosen complements. Additional
components from top to radical do not affect surjectivity, detected on
the top, or injectivity, detected on the socle. Thus the nonsimple
indecomposable quotients and submodules are the corresponding separated
quotients and submodules. In a,c only simple quotients from the top
require t-bits. Simple submodules cannot help generate the top of a
nonsimple indecomposable. Dually in b,d only simple submodules from the
socle require f-bits. In all these tests one may use indecomposable
summands separately, since a quotient projects to each summand and
each summand of a submodule embeds. Generation by several images is
tested on the top, and separation by maps on the socle. This proves
the asserted independence, including when both signs of a vertex
belong to one component.

Write Z_G(x) for the resulting nonsimple sum on a separated subquiver G,
and z(G)=Z_G(1). These functions multiply over disconnected components.
Setting x_v=0 deletes that separated vertex. Indeed any nonsimple X
using it then has one upper bound a or b equal to zero and thus one
choice of weight 1. Smaller-support data avoiding v are unaffected, as
all proper subquotient tests for them still avoid v. This argument uses
the recursion on the separated graph with independent boundary bits,
so it also works for formal assignments with both simple parameters zero.
Equivalently it can be carried out on the bipartite path algebra of the
separated graph itself, assigning each simple its missing opposite bit 1.
Thus

    Z_G(1_D)=z(G[D]),        D⊆vertices of G.

Let μ(G) be the coefficient of the full monomial in this Boolean function,
including μ(∅)=1. In particular

    μ(G)=∑_{D⊆V(G)} (−1)^{|V(G)|−|D|} z(G[D]).

The coefficient on any subset is μ of its induced graph, and μ
multiplies over components. For a simple module the signed moments of
1,t,f,tf are 1,0,0,−1. Hence the only surviving monomials select both
or neither separated copy of every ordinary vertex. Writing Qˢ for the
separated graph we obtain the support formula

    H_A(−1) = ∑_{S⊆Q₀} (−1)^|S| μ(Qˢ[S⁺∪S⁻]).                    (3)

For a vertex deletion the change is exactly the sum of the terms whose
sets contain that vertex.

## 3. The first four path coefficients

Write P_n for the alternating separated path on n vertices. Its nonsimple
indecomposables are the intervals of at least two vertices, by the
elementary [Dynkin root description](2026-12-31-181233-dynkin-root-coordinates-and-d4-branch-forcing.md).
Indeed the type A form is half the sum of squares of successive
coordinate differences with zero endpoints, so the positive roots are
precisely the intervals. For these thin intervals all tests in (2) depend
only on the orientation and containment of intervals. A connected
subinterval is a submodule if all cut arrows point into it, and a quotient
if they point out. Sums cover the relevant top coordinates and joint
kernels are tested on the socle coordinates. This also gives field
independence for longer paths.

We claim

    μ(P₁)=μ(P₂)=0,         μ(P₃)=μ(P₄)=−1.                       (4)

All simple parameters are set equal to one when computing z. A single
vertex or edge gives z=1 by the table. Each edge E has signed moments
1,0,0,−1, writing m_E=t_E f_E for its last monomial.

On a three-vertex path with inward arrows and edges A,B the full module
has a=1, b=f_A f_B, c=t_A t_B, d=0. Its signed factor is 1−m_A m_B.
Summing over the independent edge choices gives z(P₃)=0. Duality gives
the same value for outward arrows.

For P₄ orient 1→2←3→4 and name the consecutive edges A,B,C. Let X and Y
be the left and right triples. Conditional on the edges the triples
are independent, with signed sums and last moments

    Z_X=1−m_A m_B,       sum m_X=−f_A f_B,
    Z_Y=1−m_B m_C,       sum m_Y=−t_B t_C.

The full interval has

    a=t_X t_C,       b=f_A f_Y,       c=t_A t_Y,       d=f_X f_C.

For example the maximal proper submodules are Y and A⊕S₄, and the
two top coordinates must be generated from A and Y respectively.
Dually the maximal proper quotients for the tests are X and S₁⊕C.
Its signed factor is 1−m_A m_Y−m_X m_C. Summing over both triples
therefore gives

    Z_X Z_Y + m_A t_B t_C Z_X + m_C f_A f_B Z_Y.

The last two terms vanish on summing the edges, because t_C and f_A
respectively have zero moment. The first term gives 1−1−1−1=−2.
Thus z(P₄)=−2. Boolean inversion, removing the empty contribution and
the two induced triples, gives μ(P₄)=−2−1+2=−1 as claimed.

## 4. The counterexample and the doubled three-vertex path

For the quiver (1) the separated graph is the disjoint union

    1⁺ — 2⁻ — 3⁺ — 4⁻,         2⁺ — 3⁻ — 4⁺ — 1⁻.

Hence A is representation-finite by the elementary correspondence of
§2. It is connected. Every vertex has positive in- and out-degree, so
there is no simple projective or injective. No edge is a component of
the separated graph. Such a component would be necessary for a nonsimple
projective-injective, since its radical would be simple and its injective
hull would have simple top. Thus no reduction move applies.

In (3) each selected vertex contributes one point to each path. One- and
two-vertex sets give zero by (4). A three-vertex set contributes only
if its omission removes an endpoint from each path. Exactly vertex 1
has this property, and that term is −1. The full set contributes
μ(P₄)²=1. Together with the empty set this gives

    H_A(−1)=1−1+1=1.

For the radical-square-zero doubled A₃, the separated graph consists
of two copies of P₃ with one copy of each ordinary vertex in each.
Only the empty and full sets contribute. Equation (3) gives
1−μ(P₃)²=0 over every field.

## 5. The earlier −6 example

For the quiver 1→2, 1→3, 2→1, 2→3, 3→1 the separated graph is

    2⁻ — 1⁺ — 3⁻ — 2⁺ — 1⁻ — 3⁺.

No two ordinary vertices yield a connected four-vertex subpath, and
any disconnected four-vertex induced graph has coefficient zero by
(4). Thus (3) reads 1−μ(P₆). The
[previous verified GF(2) value −6](../../../results/pretorsion-partner/pretorsion_middle_parity.md)
fixes μ(P₆)=7. This numerical input retains its recorded computational
status. The path calculation in §3 proves field independence of the
recursion and hence transfers the same value to any field, conditional
only on that finite input. More generally for a three-vertex quiver with
separated graph P₆, (3) gives −6 minus the number of pairs of vertices
whose two copies each induce a connected four-vertex path. This accounts
for the −6, −7 and −8 cases of the earlier table.
