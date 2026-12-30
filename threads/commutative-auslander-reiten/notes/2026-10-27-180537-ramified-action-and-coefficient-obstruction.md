# A central coefficient deformation can fail to lift through a commutative action

Date: 2026-10-27T18:05:37+09:00
Agent: /root/structural_route and /root/canonical_engineering; integrated by /root.
Constructing provenance: /root/structural_route proposed the monogenic
ramification test, developed the full-choice lifting obstruction and its
explicit detecting functional. /root/canonical_engineering found the
ramification equation and developed the full block-variation argument;
its separate native calculation is not used as an extrapolation here.
The coefficient algebra, dual maps, parameter deformation and centrality
of its Ext class retain the existing canonical provenance listed below.
Status: proved/agent; not independently audited or owner-checked.
No universal nonrigidity theorem or ARC counterexample is asserted.

## 1. The question and the result

For N_B=B^p direct_sum L^q, the simultaneous parameter deformation of
the L summands gives a class eta in Ext_B^1(N,N) that commutes with
End_B(N). That centrality ensures compatibility with individual
endomorphisms only up to homotopy. It does not make every action of a
finite free commutative B-algebra lift through the deformation.

The construction below proves this failure already for p=q=1. It gives
a commutative local B-algebra R, free Frobenius of rank four over B,
and an action on N=B direct_sum L such that

    eta is not in the image of
    Ext_R^1(N,N) -> Ext_B^1(N,N).                       (1)

All first-order corrections to the R action are allowed in proving (1).
The failure is not merely a nonzero residual for one selected lift.
The module N remains nonrigid; an independent action tangent is exhibited
below. Thus (1) obstructs a proposed proof method, not ARC itself.

## 2. The full-choice obstruction for a general action

Let N_s be a flat first-order B-module deformation of N over
k[s]/s^2, representing eta. In the parameter family used below the
endomorphism spaces

    E_s=End_(B tensor k[s]/s^2)(N_s)

form a free deformation of E=End_B(N): the known bases of Hom(L_a,B),
Hom(B,L_a), and End(L_a) vary freely near a=2. This ensures that every
individual endomorphism lifts, but does not yet preserve products.

For p>0 the scalar copy of B in E_s is injective and is a free direct
summand over k[s]/s^2. Choose a k-linear trivialization of E_s that
fixes this scalar copy and the identity. Write its multiplication as

    x *_s y=xy+s*mu(x,y).

Associativity says that mu is a Hochschild two-cocycle; the fixed
scalar embedding says mu(b,b')=0 for b,b' in B. There is no assertion
that mu(b,x)=0 for arbitrary x: E_s need not be a trivial deformation
as a B-module.

Given a B-algebra action rho:R->E, put

    kappa(r,r')=mu(rho(r),rho(r')).

A lift rho+s*theta, keeping B fixed in this trivialization, exists
exactly when

    theta|_B=0,
    d theta=-kappa,                                   (2)

where d is the Hochschild differential with coefficients in the
R-bimodule E induced by rho. Thus the precise obstruction belongs to
the second cohomology of the restriction-kernel complex

    ker(C^*(R,E) -> C^*(B,E)).                          (3)

This is the kernel of restriction of k-linear Hochschild cochains;
it is not an assertion of ordinary B-relative Hochschild flatness.
Changing the trivialization while fixing B changes kappa by a
coboundary in (3). Changing the action lifts gives exactly the
corrections in (2). Vanishing of this class is therefore equivalent
to lifting the specified coefficient deformation through the action.

For a monogenic action R=B[t]/(t^m-b), the test is more concrete.
Choose a B-linear lift T_s of the operator T=rho(t). Its relation
defect has the form

    T_s^m-rho_s(b)=s*K.

All other lifts are T_s+s*S, with S in E. The defect changes by

    D_T(S)=sum_(i=0)^(m-1) T^i S T^(m-1-i).             (4)

Thus the lift exists if and only if -K lies in the image of (4).
This includes diagonal, off-diagonal, radical, and socle corrections
to T. The nonzero class in its cokernel is the explicit form of (3)
for this presentation.

## 3. A rank-four commutative Frobenius action

Work in characteristic zero with alpha=2. Choose any root mu in an
algebraic closure of Q of

    P(mu)=2mu^4+3mu-2=0,

and take k=Q(mu). The degree-four field assertion is proved in Section 8 below;
irreducibility is not needed for the symbolic obstruction. The root is neither zero nor 2/3, since
P(0)=-2 and P(2/3)=32/81.

Use

    B=k[v,x,y,z]/(v^2,z^2,xy,vx+2xz,vy+yz,
                  vx+y^2,vy-x^2),
    L=L_2=coker [[v,y],[2x,z]].

Write p0=vx, q0=vy, r0=vz for the basis of soc B. The usual generators
of L are e1,e2. The dual maps and top maps are

    f=(v,y), h=(x,z): L->B,
    g:B->L,          g(1)=e1+mu*e2.

Set F=f+h, G=g, and on N=B direct_sum L let

    T=[[0,F],[G,0]].

The free-block product is multiplication by

    b=FG=v+x+mu*y+mu*z.

Since m_B^2 L=0, one has

    T^4=[[b^2,0],[0,0]]=b^2*id_N.                      (5)

Consequently

    R=B[t]/(t^4-b^2)                                  (6)

acts on N by t=T. The ring is commutative and free over B with basis
1,t,t^2,t^3. The coefficient-of-t^3 functional gives a perfect
B-valued pairing: its Gram matrix on that basis is the anti-identity
matrix. Thus R/B is Frobenius. The maximal ideal is (m_B,t), since
t^8=b^4=0, so R is local. Its k-dimension is 32; N has dimension 16.

The existing regular-target input and Frobenius adjunction give
Ext_R^{>0}(N,R)=0. N is nonprojective by its dimension over the local
ring R. These observations make it a relevant test action, but they
do not assert self-orthogonality.

## 4. The coefficient parameter and its relation defect

Vary the module parameter a near 2, leaving B fixed:

    L_a=coker [[v,y],[a*x,z]],
    h_a=(x,(2/a)z), f=(v,y),
    N_a=B direct_sum L_a.

Write c=2/a. More generally take

    F=f+lambda*h_a,
    G(1)=e1+mu*e2.

Then FG is multiplication by

    v+lambda*x+mu*y+c*lambda*mu*z.

Its square has socle coordinate vector

    Q(lambda,mu,c)=
      (2lambda-mu^2-c*lambda^2*mu,
       lambda^2+2mu-2c*lambda*mu^2,
       2c*lambda*mu).                                 (7)

Allowing an overall scalar sigma in FG replaces this by sigma^2 Q.
The original action is at sigma=lambda=c=1 and the chosen quartic
root mu. The fixed relation in (6) uses the original value Q(1,mu,1).

Take a=2+s, so c=1-s/2. The displayed F_a,G define a B-linear lift
of T to N_a. By (5), its relation defect K has free-block socle
coordinate

    -Q_c/2,                                          (8)

evaluated at lambda=c=1. Its L block is zero, because every socle
element of B annihilates L_a.

## 5. Why every possible correction is included

Consider an arbitrary S in End_B(B direct_sum L) in (4), with m=4.
If S is block diagonal, each term T^i S T^(3-i) is off-diagonal.
It therefore contributes zero to the free-to-free block of D_T(S).

For an off-diagonal S, the free-block variation of T^4 is

    2b*(delta F*G+F*delta G).

A socle-valued delta F, or a radical-valued delta G, makes the
parenthesized quantity lie in m_B^2, and its product with b is zero.
Only the degree-one part of delta F and the top part of delta G
matter. They have respectively two scalar coordinates in f,h and
two scalar coordinates in e1,e2.

These four coordinates give exactly the three effective infinitesimal
parameters sigma,lambda,mu in (7). Their fourth direction rescales F
and G inversely and does not change FG. It follows that the projection
of the entire image of D_T to the free-block socle is exactly

    span_k(2Q,Q_lambda,Q_mu),                           (9)

at the chosen point. No omitted matrix block can enlarge (9).

## 6. An explicit detecting functional

Define a linear functional on soc B, in coordinates p0,q0,r0, by

    ell=(mu*(2mu-1),
         mu^2*(mu-1),
         mu^4-mu^3+mu^2-2mu+1).                       (10)

Direct polynomial identities at lambda=c=1 give

    ell(Q)=ell(Q_lambda)=0,
    ell(Q_mu)=-(2mu^4+3mu-2)=0,
    ell(Q_c)=-mu*(3mu-2) !=0.                         (11)

For example twice the row vector in (10) is the cross product of Q
and Q_lambda. The last identity is already a polynomial identity
without imposing P(mu)=0. Equations (10)--(11) make the obstruction
independent of a rank convention or a selected system of corrections.

Compose ell with the free-block socle projection of End_B(N). By (9)
it annihilates every correction D_T(S), while (8) has value

    mu*(3mu-2)/2 !=0.

Thus K is nonzero in coker D_T, proving (1). This is an actual
nonzero lifting obstruction after all available correction choices.
It occurs for a commutative monogenic finite free Frobenius algebra.
Commutativity therefore does not force the general class (3) to vanish.

## 7. Another first extension survives

The construction does not provide a rigid module. There is an explicit
action deformation with the coefficient module fixed.

The three columns 2Q,Q_lambda,Q_mu in (9) have rank exactly two:
their determinant vanishes at P(mu)=0, while replacing the last
column by Q_c gives a nonzero determinant by (11). Thus a nonzero
vector (delta sigma,delta lambda,delta mu) keeps sigma^2 Q fixed to
first order. Varying F,G accordingly gives an R-module deformation
on the fixed coefficient module B direct_sum L.

Such a nonzero effective variation cannot be an infinitesimal change
of B-module basis. For a B-linear basis change, only its diagonal
scalar blocks affect the lowest return and top components of [S,T].
They rescale F and G inversely, leaving all three effective parameters
sigma,lambda,mu unchanged. Off-diagonal blocks contribute to diagonal
blocks of the commutator; higher diagonal blocks contribute only to
socle returns or radical-valued forward maps. Consequently the
nonzero kernel direction above gives a nonzero class in Ext_R^1(N,N).

This agrees with the existing theorem that every action on B plus L
over a finite free commutative B-algebra is nonrigid. The new point is
that the particular central coefficient class eta can be obstructed
even though another first extension survives. A general nonrigidity
proof for larger p,q must therefore permit replacement deformation
directions; it cannot rely solely on lifting this diagonal parameter.

## 8. The complete restriction image has dimension eight

This section is the constructing work of /root/canonical_engineering,
using exact native rational linear maps for the full coefficient deformation
space, at the request of /root. It supplements the symbolic obstruction
above; it is not an independent audit. Write K=k=Q(mu).

This is a degree-four field. Modulo 5, the monic reduction is X^4-X-1.
It has no roots. A factorization into monic quadratics would have the form
(X²+aX+b)(X²-aX+d), with bd=4, a(d-b)=4, and b+d-a²=0.
The pairs (b,d)=(2,2),(3,3) fail the second equation. For (1,4) and (4,1),
the second equation forces a=3 and a=2 respectively, and the last equation
has value one. Thus the reduction is irreducible, proving the assertion.

All coefficient first self-extensions have internal degree zero. They are
represented by arbitrary changes of the four maps top(L)→rad(L): 48 scalar
directions. Degree-zero changes of the top and radical bases have dimension
4+36=40 and a one-dimensional scalar kernel, giving 39 boundaries. Hence the
coefficient Ext1 has dimension nine.

For an arbitrary one of these 48 deformations, a homogeneous lift F' has
8 coefficients on top(L)→B_1 and 18 on rad(L)→B_2. A lift of G is determined
by the two top coordinates of its new value at 1. Thus there are 28 correction
variables. Write A_b:K²→K^6 for the original coefficient arrow matrices,
U:K²→B_1 and W:K^6→B_2 for F, and g=(1,mu) for G. The complete relevant
linear equations are

    A_b W' + delta(A_b) W = U' multiplication_by_b,
                                                    b=v,x,y,z,        (12)
    2b*(g U' + g' U)=0 in B_2.                       (13)

Equation (12) comprises 24 scalar equations; (13) comprises three. All other
B-linearity equations hold automatically by the degree supports. A solution
gives a genuine first-order action: take diagonal corrections zero, use
F+epsilon F' and the lifted G, and retain the deformed two-layer L. Conversely
an arbitrary action lift has such a homogeneous component. Giving the free
coefficient generator degree -1/2 makes T homogeneous of degree 1/2; other
components cannot cancel (12) or the degree-two part of (13). Thus (12)–(13)
are a necessary and sufficient system for the restriction-lifting problem.

The native rational calculation, using the four-dimensional field
representation, gives:

| Space/map | Dimension or rank over K | Dimension or rank over Q |
|---|---:|---:|
| coefficient arrow directions | 48 | 192 |
| coefficient gauge image | 39 | 156 |
| correction variables/equations | 28 / 27 | 112 / 108 |
| correction map | 26 | 104 |
| correction plus all parameter right sides | 27 | 108 |

Every coefficient boundary is verified to have its right side in the
correction image. The obstruction therefore descends to coefficient Ext1
and has rank one, with kernel dimension eight. Equivalently,

    dim_K im[Ext_R^1(N,N) → Ext_B^1(N,N)] = 8.         (14)

Here Ext_B^1(N,N)=Ext_B^1(L,L), since all positive terms involving a free
summand vanish. The standard first-order representation/self-extension
correspondence makes (14) a statement about actual Ext, not merely a parameter
count. The certificate saves a native basis of the nine coefficient classes,
the resulting 36-by-4 rational obstruction matrix, and eta's coordinates.
Its K-span maps onto the one-dimensional obstruction.

The eight-dimensional image and the nonzero relative action class of
Section 7 imply dim_K Ext_R^1(N,N)≥9. The full self-Ext dimension has not
been computed.

The [native computation package](../../../results/commutative-auslander-reiten/js-full-end-ramification.md)
constructs the rational 64-dimensional realization of N and the commuting
operators representing mu and t, checks their defining relations, and
records the full obstruction map on a basis of all nine coefficient Ext
classes. The dimensions over K are dim R=32 and dim N=16; over Q they
are 128 and 64. The finite certificate and its replay support exactly
this action and first-order restriction map.

## Provenance and remaining scope

The coefficient basis and dual maps, including h_a, are in
[the free/nonreflexive coefficient construction](2026-10-27-145619-free-and-nonreflexive-coefficient-summands.md).
The centrality of eta in coefficient Ext is the constructing calculation
recorded in [the adjacent-ladder note, Section 7](2026-10-27-172925-adjacent-ladders-and-summand-obstructions.md).

The monogenic ramification test was proposed by /root/structural_route.
/root/canonical_engineering supplied the quartic critical-point equation,
the Jacobian determinant, and the argument that arbitrary action
corrections reduce to (9). The functional (10), the restriction-kernel
description (3), and the replacement tangent in Section 7 were developed
by /root/structural_route. Their proofs are included above. The parallel
native full-action calculation has separate finite scope and provenance;
it is not required to infer the all-choice symbolic obstruction.

The target statement that every finite free commutative B-algebra action
on B^p plus L^q is nonrigid remains open for general p,q. This note
settles the narrower lifting question negatively and supplies an exact
finite compatibility test for a given action.

## Canonical implications

Centrality in coefficient Ext does not suffice to lift that class through a
commutative action. This example supplies a nonzero compatibility constraint
with all correction choices included, and exactly quantifies its remaining
coefficient directions. It does not contradict the existing nonrigidity
result for B⊕L. The monogenic algebra is a relative complete intersection,
so using this obstruction in an ARC construction requires another operation
and control of both the eight surviving coefficient directions and the
relative action directions. No ARC counterexample or universal theorem follows.
