# Stability of bipartite extension families

Date: 2026-09-10T21:38:29+09:00
Agent: /root
Status: proved/agent; the stable-brick conjecture remains open

Let A be a finite-dimensional algebra over an algebraically closed field k,
in arbitrary characteristic. Dimension vectors below record composition
multiplicities in its n simple-module classes. A weight is in Z^n; stability
uses weight zero on the whole object and strictly negative weight on every
nonzero proper subobject.

## Setup and statement

Let (B_v) be a finite semibrick whose members are stable for one common
weight theta_0. Put beta_v=dimvec B_v and let D:ℚ^{Q_0}->ℚ^n have columns
beta_v. Choose a finite bipartite quiver Q, with every arrow going from I
to J, and linearly independent classes in Ext¹_A(B_i,B_j) for its parallel
arrows. The [extension construction](2026-09-10-203735-ext-cycles-generic-bricks-and-stability.md)
gives an exact fully faithful functor F from finite-dimensional Q
representations to A-modules, with

    0 -> direct_sum_(j in J) B_j tensor R_j
      -> F(R) -> direct_sum_(i in I) B_i tensor R_i -> 0.

For alpha=dimvec R, we have dimvec F(R)=D alpha.

**Theorem.** Fix alpha. If eta is an integral ambient weight and a
representation R of dimension alpha is stable for the quiver weight
psi=D^t eta, then F(R) is stable for

    omega=L theta_0+eta

for one sufficiently large integer L depending only on alpha, theta_0
and eta. The same L works for every psi-stable R of dimension alpha.
Conversely, if F(R) is omega-stable for an ambient weight omega, then
R is D^t omega-stable. Consequently, F(R) is stable for some weight
if and only if R is stable for a weight in the rational image of D^t.
Rational weights can be multiplied by a positive integer throughout.

In particular, if the beta_v are linearly independent over ℚ, every
quiver stability weight can be lifted, and its stable representations
of a fixed dimension vector give ambient stable modules for a common
weight. This is a statement about this extension functor and a common
initial stability weight. It is not automatic stability transport for
arbitrary exact fully faithful functors or arbitrary semibricks.

## Subobjects of weight zero

Write W_0 for the abelian category of theta_0-semistable A-modules.
The B_v are distinct simple objects of W_0. The object E=F(R) belongs
to W_0 since it is an extension of sums of these objects. Write its
displayed subobject and quotient as Y and X respectively.

We claim that subobjects N of E satisfying theta_0(dimvec N)=0 are
exactly F(R') for subrepresentations R' of R, with their indicated
embeddings. In one direction F(R') is filtered by the B_v, so has
weight zero. For the converse, N is semistable: its subobjects are
subobjects of E. Thus N belongs to W_0. Intersections and images in
the sequence Y->E->X can be calculated in W_0. As Y and X are
semisimple there, we obtain uniquely determined subspaces U_v of R_v
such that

    N intersect Y = direct_sum_(j in J) B_j tensor U_j,
    image(N->X)   = direct_sum_(i in I) B_i tensor U_i.

Call these two semisimple objects Y_U and X_U. Restrict the extension
class of E to X_U and push it out along Y->Y/Y_U. The resulting class
is zero: N/Y_U supplies a section. On its (i,j) component this class
is the sum of the selected independent Ext classes tensored with

    U_i -> R_i --R_a--> R_j -> R_j/U_j

over arrows a:i->j. Independence forces every displayed map to vanish.
Hence R_a(U_i) is contained in U_j for every arrow, so the U_v define
a subrepresentation R'.

The subobject F(R') has the same intersection with Y and image in X
as N. Their images in E/Y_U are two lifts of X_U through the same
split restricted extension. The difference of these lifts belongs to
Hom_A(X_U,Y/Y_U), which is zero by the semibrick assumption and the
disjoint source and sink sets. Thus the lifts coincide, and N=F(R').
This proves the claim. It does not say that every ambient subobject
of E is in the image of F: negative-weight subobjects need not be.

## Proof of weight transport

Suppose R is psi-stable, where psi=D^t eta. Then eta(D alpha)=0,
and theta_0(D alpha)=0. For any subobject N of E, semistability gives
theta_0(dimvec N)<=0. If equality holds and N is nonzero and proper,
the preceding claim gives a nonzero proper R' and

    eta(dimvec N)=psi(dimvec R')<0.

Otherwise theta_0(dimvec N)<=-1. Only finitely many integral vectors
e satisfy 0<=e<=D alpha coordinatewise. Take

    L > max { |eta(e)| : e integral, 0<=e<=D alpha }.

Then (L theta_0+eta)(dimvec N)<0 also in this second case. This proves
omega-stability uniformly in R. For the converse, exactness of F sends
every nonzero proper subrepresentation R' to a nonzero proper subobject,
whose omega-weight is (D^t omega)(dimvec R'). The whole weight is zero.
These are exactly the quiver stability inequalities. Finally, full
column rank of D makes D^t surjective over ℚ, proving the last assertion.

## An exact finite test for the cycle families

Assume Q is connected and take dimension alpha_v=1 at every vertex,
with all arrow scalars nonzero. A subset U of its vertices is successor
closed if every arrow starting in U also ends in U. The subrepresentations
are exactly these subsets. Therefore some member of this thin family is
stable for some ambient weight if and only if there exists eta in ℚ^n
such that

    eta(sum_v beta_v)=0,
    eta(sum_(v in U) beta_v)<0
        for every nonempty proper successor-closed U.

When the inequalities are feasible, the theorem supplies one integral
ambient weight making every member stable. When they are infeasible,
no member is stable for any ambient weight. Thus this is both a
sufficiency test and a numerical obstruction, independent of parameters.

If the beta_v are independent, feasibility follows explicitly. Give
vertex v the quiver weight outdegree(v)-indegree(v). The total is zero.
On a nonempty proper successor-closed U its sum is minus the number of
arrows entering U, which is strictly negative by connectedness. Lift
this weight through D^t and clear denominators.

If r=|Q_1|-|Q_0|+1>=1, the torus family obtained by setting spanning-tree
arrows to 1 has r independent parameters and pairwise nonisomorphic
members, by the extension construction. A feasible test therefore gives
a fixed-dimensional family of stable bricks, in every characteristic.
For two labels with independent dimension vectors, two independent
Ext¹ classes already suffice, provided the labels have a common
stability weight.

## The four-leaf configurations

The same transport also covers the non-thin configurations from Claim 7.
For a source of dimension two with four one-dimensional sinks, take four
nonzero maps with distinct kernel lines and quiver weights 2 at the
source and -1 at each sink. A one-dimensional source subspace maps
nontrivially to at least three sinks, giving weight at most 2-3<0.
A subrepresentation with source zero has negative weight; one with
the whole source must be the whole representation. Thus these are stable.
Four distinct lines in P¹ have a cross-ratio parameter, giving infinitely
many isomorphism classes over k.

Dually, for four one-dimensional sources mapping into a two-dimensional
sink with four distinct image lines, use weight 1 at each source and -2
at the sink. A one-dimensional sink contains at most one image line;
a proper subrepresentation with the full sink contains at most three
sources. These give strictly negative weights. If the five ambient
labels are stable for a common weight and their dimension vectors are
independent, both families therefore transport to stable brick families.

## A genuine failure of the finite test

For the three-arrow Kronecker algebra over C, let R_s have dimension
(1,1) and arrow scalars (1,s,s²), for s=0,1,2,3. These form a semibrick
of modules stable for theta_0=(1,-1). Choose the K_(2,2) Ext graph from
R_0,R_1 to R_2,R_3. Nonzero off-diagonal entries in the third arrow
give the extension classes; the explicit family is in the earlier note.

All four columns beta_v equal (1,1). Every induced quiver weight is
therefore constant. Its total can vanish only if it is zero, which
violates the strict inequality for a singleton sink. Equivalently,
the full family has dimension (4,4) and an embedded sink brick of
dimension (1,1). No stability weight is possible. This failure occurs
despite common stability of all four constituent bricks.

The ambient algebra has other stable families, including dimension
(1,1), so this is not a counterexample to the stable-brick conjecture.

## Sources and canonical implications

The conjecture being tested is Chindris–Kinser–Weyman's stable-brick
assertion, in the formulation of Mousavand–Paquette, *Hom-orthogonal
modules and brick-Brauer-Thrall conjectures*, arXiv:2407.20877v2,
`arxiv-source.tex`, lines 433–451. The local original CKW source,
*Module varieties and representation type of finite-dimensional algebras*,
arXiv:1201.6422v3, `dense-orbits.tex`, lines 601–610 and 668–674,
was reread: it proves the tame case and states the general multiplicity-free
conjecture. These are source checks, not new full-resolution or priority
claims. The proof of the transport statement is given above.

Claim 18 records the transport theorem and its exact cycle-family test.
It explains when the extension mechanism supplies stable families and
when the dimension vectors prevent them. It does not establish a common
initial stability weight or the feasibility of the inequalities for
an arbitrary brick family. Minimality of a brick-continuous dimension
alone has not supplied either assertion. The full pool goal remains
active; allocation and resolution counts are unchanged. The proof has
an authoring-agent check only. No computation, data artifact, manuscript
edit, or new permanent thread is involved.
