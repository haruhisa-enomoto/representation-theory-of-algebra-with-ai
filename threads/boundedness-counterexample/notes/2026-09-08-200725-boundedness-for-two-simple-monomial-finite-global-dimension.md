# Boundedness for two-simple monomial algebras of finite global dimension

Date: 2026-09-08T20:07:25+09:00
Agent: codex /root; independently audited by /root/boundedness_construction and /root/phantom_presilting
Status: proved/agent

Let A=kQ/I be a finite-dimensional monomial algebra with at most two
vertices and finite global dimension, over any field. Every finite
self-orthogonal right A-module U satisfies pd U<=1 or id U<=1. Hence
U has a classical tilting or cotilting completion and at most |Q_0|
nonisomorphic indecomposable summands. The left-module assertion follows
by duality. This proves Boundedness for this class, without asserting
the conjecture for arbitrary algebras or publication novelty.

The [classification and terminal-syzygy proof](2026-09-08-200725-two-simple-monomial-finite-global-dimension-classification.md)
identify A with an alternating block algebra. Products below are in
traversal order. No finite computation is a proof dependency.

## Four gates and normalized blocks

Consider an even generalized Fibonacci algebra with 2p+2 blocks,
p>=0. Let r be the first forward-block multiplicity and s the last
backward-block multiplicity. A nonzero self-orthogonal module U with both
projective and injective dimensions >=2 satisfies the aggregate gates:

    a:U_0 -> U_1^r is onto,  ker a=(rad U)_0;
    d:U_1^s -> U_0 is injective,  im d=(soc U)_0.

The strengthened top gate follows from the last two positive Ext groups.
If pd U=ell>=2, the terminal-syzygy proof identifies the image of the
last differential inside Q_(ell-1)=P_0^u direct-sum P_1^v as the specified
sum of all first-block copies of P_1, with u>0. The cycles in
Hom(Q_(ell-1),U) are (ker a)^u direct-sum U_1^v. Each boundary, on a
P_0 component, takes values in (rad U)_0 because the preceding
differential is radical. Thus Ext^(ell-1)(U,U)=0 forces ker a to lie
in (rad U)_0. Conversely every incoming arrow kills every first-block
arrow, so (rad U)_0 is contained in ker a. The last Ext group gives
surjectivity of a. Applying the same proof to the opposite block order
and DU gives the displayed injectivity and socle equality for d.

The extreme relations give a composed with d equal to zero.
Put U_1=Y, dim Y=y>0, and normalize

    U_0=Y^s direct-sum Z direct-sum Y^r,  dim Z=z,

so a is the projection and d the inclusion. An inner backward arrow
has blocks (C,A,0):Y->Y^s direct-sum Z direct-sum Y^r; an inner forward
arrow has blocks (0,B,J):Y^s direct-sum Z direct-sum Y^r->Y. The A
arrows are jointly onto Z and the B arrows jointly injective.

For backward block i and forward block j with j>=i, the zero products
give BA=BC=JA=JC=0. The reverse order with i>j gives AB=0.
Each displayed equation applies to every pair of arrows in the
specified blocks.

## Flag deformations, including all block multiplicities

Assume p>=1 throughout the flag and Euler argument.

Let u_i,v_i be the multiplicities of inner backward/forward block i.
Let F_i be the sum in Y of images of every B and J arrow in forward
blocks j>=i. Then F_j is contained in F_i when j>=i, and every A,C
arrow in backward block i kills F_i.

Fix all extreme arrows and all A,B arrows. Independently vary, for
every backward arrow in block i,

    delta C:Y/F_i -> Y^s,

and for every forward arrow in block i,

    delta J:Y^r -> F_i.

These satisfy every linearized relation. For example, in a descending
product with j>=i, delta J_j A_i=0 because im delta J_j is contained
in F_j subset F_i subset ker A_i; B_j delta C_i=0 and J_j delta C_i=0
because delta C_i kills F_i; delta J_j C_i=0 because C_i kills F_i.
The reverse-order relation AB=0 is unchanged. The two terms in the
linearization of JC each vanish separately.

Writing f_i=dim F_i, the resulting space D has dimension

    y sum_i [s u_i (y-f_i)+r v_i f_i]
      >= y^2 sum_i min(s u_i,r v_i)
      >= p min(r,s) y^2.

Selecting just one arrow in each block also gives the last bound.
Including all other arrow images in F_i is essential for validity
against relations involving those unselected arrows.

## Exact boundary and endomorphism dimensions

Let V be the inner representation (Y,Z;A,B), e=dim End(V), and let t
be the dimension of the image of End(U)->End(V). The map records
the diagonal blocks (alpha,delta). Its kernel consists exactly of
the unrestricted block eta:Y^r->Y^s: the other off-diagonal blocks
beta:Z->Y^s and gamma:Y^r->Z vanish by the joint A and B gates.
Hence

    dim End(U)=rs y^2+t,  1<=t<=e<=y^2.

The last inequality follows because End(V)->End(Y) is injective,
using joint surjectivity of A. No surjectivity of End(U)->End(V)
is used.

Infinitesimal base changes fixing all extreme and inner arrow matrices
form a vector space L of dimension rs y^2+(r+s)yz+e. Its differential
has kernel End(U), so its boundary image has dimension

    (r+s)yz+e-t.

Every boundary that belongs to D lies in this image: its differential
is zero on each of the arrows fixed in the definition of D, which is
exactly the condition defining L. Thus rigidity implies

    p min(r,s)y^2 <= (r+s)yz+e-t,
    dim End(U) <= (rs+1-p min(r,s))y^2+(r+s)yz.       (1)

Moreover z=0 is impossible already from rigidity: the left side of
the first inequality is >=y^2, while e-t<=y^2-1.

The standard identification of Ext^1 with linearized relation
solutions modulo changes of vertex bases is purely linear algebra
(equivalently, extensions written in upper triangular block form).
It does not require an algebraically closed field or smooth-orbit
arguments.

## Weighted Cartan estimate

Write R_r=[[1,r],[0,1]] and L_s=[[1,0],[s,1]]. The right-projective
Cartan matrix is

    C=R_r M L_s,   M=[[a,b],[c,d]]=L_u N R_v,

where u,v are the first and last inner multiplicities and N is the
possibly empty product of the remaining alternating elementary
matrices. It has nonnegative entries and diagonal entries >=1.
All these matrices have determinant one. At x=(r+s)y+z, the Euler
quadratic form d x^2-(C_12+C_21)xy+C_11 y^2 expands to

    chi(U,U)=K y^2+L yz+d z^2,
    K=a-rb-sc+rsd,
    L=(r+s)d-b-c.

Direct multiplication gives

    K=(su-1,s) N (rv-1,r)^t >=rs.

Indeed both vectors are componentwise nonnegative, and the last
diagonal contribution is rs N_22>=rs. Also d-b>=1 and d-c>=1:
if N=[[A,B],[C,D]], these differences are

    d-b=(u-1)(Av+B)+Cv+D,
    d-c=(uA+C)(v-1)+uB+D.

Thus d>=2 and L>=r+s. Comparing with (1) gives

    chi(U,U)-dim End(U)
       >=(p min(r,s)-1)y^2+d z^2>0,

because rigidity already forced z>0. This contradicts
self-orthogonality and finite global dimension.

Therefore every self-orthogonal module over an even block algebra
with at least four blocks has projective dimension at most one or
injective dimension at most one.

## Odd and small block counts

With an odd number of blocks at least three, the extreme gates give
x>=r y and y>=s x. Since x,y>0 and r,s>=1, this forces r=s=1 and x=y.
The two extreme forward arrows are isomorphisms. The relations with
the first one kill every backward arrow. Thus U inflates from an
m-arrow Kronecker representation of dimension (y,y), with m>=2.
Its Kronecker Euler self-pairing is (2-m)y^2<=0, while its endomorphism
space is nonzero. It has nonzero Ext^1, and inflation preserves
nonsplit extensions. This contradicts rigidity.

Counts zero and one are semisimple or hereditary. For two blocks,
suppose again pd U,id U>=2 and apply the four gates. There are no
inner arrows, so Z=0 and rad U has vertex spaces (Y^s,Y), with the
last arrows the coordinate inclusions. Therefore rad U is isomorphic
to P_1^y. Its top quotient is S_0^(ry), and S_0 has the projective
resolution 0->P_1^r->P_0->S_0->0. Both rad U and this top quotient
have projective dimension at most one; their extension U does too,
contrary to pd U>=2. This proves the same dichotomy for two blocks.
A one-vertex finite-global-dimension monomial algebra has no loops by
the arrow-deletion argument, and is the semisimple algebra k.

Consequently the dichotomy holds for all block counts and the entire
module U, including all its cross-Ext conditions. If pd U<=1,
Bongartz completion makes U a summand of a classical tilting module;
if id U<=1, dual completion gives a classical cotilting module.
Such a completion has precisely |Q_0| indecomposable types. This
proves the asserted bound over every field.

## Canonical implications

Claim 64 now covers all two-simple monomial algebras of finite global
dimension, including every ordinary and weighted Fibonacci algebra.
The earlier strict-middle and noncanonical module regions are closed
in all dimensions. Their derived retraction in claim 73 remains a
separately reusable construction, but is unnecessary for this proof.
General Boundedness, monomial algebras of infinite global dimension,
and nonmonomial algebras remain outside this result. Arbitrary
presilting complexes are not identified with module objects here.
