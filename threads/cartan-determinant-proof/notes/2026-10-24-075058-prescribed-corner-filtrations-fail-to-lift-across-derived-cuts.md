# A prescribed good corner filtration need not lift across a derived cut

Date: 2026-10-24T07:50:58+09:00
Agent: /root/graded_realization (construction); /root (integration)
Status: proved/agent; not independently audited or owner-checked.
The concrete counterexample is over Q, with parameters lambda=1, mu=2.
No computation is used.

There is a thirteen-dimensional split basic algebra A of global dimension
four with an idempotent e such that, for D=eAe and C=A/AeA,

    C=Q,
    Ae tensor_D eA -> AeA is an isomorphism,
    Tor_i^D(Ae,eA)=0 for every i>0,
    pd(Ae_D)=pd(_D eA)=1.

Both C and D have good positive filtrations. Nevertheless one specified
good filtration H of D has this property:

    No positive filtration F of A restricting to H, or to any positive
    integral rescaling of H, has det C_(gr_F A)(t)=1.          (1)

Thus finite incident resolutions and source Tor vanishing do not extend
Claim 100 for prescribed filtrations, even when both prescribed fibres
and the source have finite global dimension. The obstruction is an actual
rank-one tensor differential whose nonzero scalar becomes zero in every
permitted special fibre.

This does NOT refute existence of some good or determinant-unit filtration
of A. A has a good balanced path grading. Moreover an explicit different
filtration of A has determinant one while its corner has nonconstant
graded Cartan determinant. That last example prevents interpreting the
detector below as an automatic obstruction to all filtrations of A.

## 1. A Tor-orthogonal pair of modules of projective dimension one

Use right modules and traversal-order paths. Let

    D=k(a,b:0->1, v:1->0)/(av,vb).

Its basis is

    e0,e1,a,b,v,bv,va,bva.

This is the Happel algebra of global dimension three used in the
[projective-cut theorem](2026-10-24-073446-projective-stratifying-cuts-lift-determinant-unit-filtrations.md). Its two
right projectives P0=e0D and P1=e1D have respective bases

    P0: e0,a,b,bv,bva;
    P1: e1,v,va.

For a scalar rho, let M_rho be the right D-module with one-dimensional
spaces at both vertices and arrow maps

    a=1,       b=rho,       v=0.

Its projective resolution is

    0 -> P1 --(b-rho a)--> P0 -> M_rho -> 0.                 (2)

The three basis images are b-rho a, bv, bva, so the first map is
injective. Let N_mu be the vector-space dual of M_mu, as a left module.
If mu is nonzero, it also has projective dimension one. An explicit left
resolution is

    0 -> D e0 --right multiplication by (b-mu a)--> D e1
      -> N_mu -> 0.                                        (3)

The images of e0,v,bv are b-mu a, -mu va, -mu bva, which are independent.

Tensoring (2) with N_mu gives the map between one-dimensional spaces

    e1 N_mu --(b-lambda a)--> e0 N_mu,
    scalar mu-lambda.                                      (4)

Choose lambda and mu distinct and nonzero. Then (4) is an isomorphism,
and consequently

    M_lambda tensor_D N_mu=0,
    Tor_i^D(M_lambda,N_mu)=0 for every i>0.                  (5)

From now on take k=Q, lambda=1 and mu=2. The argument also works over any
field admitting two distinct nonzero scalars; this extra scope is not
needed for (1).

## 2. The thirteen-dimensional source and its stratifying cut

Add a vertex f, an arrow m:f->0 and an arrow n:1->f. Define A by

    av=0,       vb=0,
    mb=lambda ma,       bn=mu an,       nm=0.                (6)

The consequences (mu-lambda)man=0 and mu van=0 give man=van=0.
The complete basis consists of the eight displayed D basis vectors and

    ef,m,ma,n,an.                                          (7)

One way to verify the presentation and the dimension at once is to form
the block algebra with diagonal blocks k,D, off-blocks M_lambda,N_mu,
and both pairings zero. The first pairing is legitimately zero because
M_lambda tensor_D N_mu=0 by (5). Every path in (6) reduces to the thirteen
vectors in (7) and the D basis, while that block algebra realizes them as
independent vectors.

Put e=e0+e1. Then C=A/AeA=k, and multiplication identifies

    Ae tensor_D eA ~= AeA,

block by block: the D, M_lambda and N_mu blocks are the canonical
identifications, and the remaining block is zero by (5). Moreover

    Ae_D ~= D direct_sum M_lambda,
    _D eA ~= D direct_sum N_mu.

Equations (2)--(5) give the claimed projective dimensions and all higher
Tor vanishings. The source-row ordinary Cartan matrix, in order f,0,1, is

    [1 1 1]
    [1 2 3]
    [1 1 2],

of determinant one.

## 3. Actual source resolutions: global dimension exactly four

Write P_i=e_iA now. Their dimensions are 3,6,4 for i=f,0,1.
Let M0 denote the two-dimensional A-module supported on 0,1 with a=1,
b=v=0 and zero action at f. Multiplication gives

    0 -> P1 --b--> P0 -> M0 -> 0.                           (8)

Indeed the images of the basis e1,v,va,n of P1 are

    b,bv,bva,mu an,

which are independent. Thus pd M0=1.

The radical of P_f is M_lambda with zero action through f. It has
resolution

    0 -> P1 --(b-lambda a)--> P0 --m--> rad P_f -> 0.        (9)

The first map has basis images

    b-lambda a, bv, bva, (mu-lambda)an,

again independent. All differential entries are radical, so (9), followed
by P_f->S_f, is minimal and gives pd S_f=2.

Next,

    rad P1=vA direct_sum nA ~= M0 direct_sum S_f.

Therefore pd S1=3. Finally the projective cover

    P1 direct_sum P1 -> rad P0

sends its generators to a,b. Its kernel has basis

    (v,0),       (va,0),       (mu n,-n).

The first two span M0, and the last spans S_f, because nm=0. Consequently

    Omega^2 S0 ~= M0 direct_sum S_f,
    pd S0=4.

Thus gldim A=4. This establishes the required source scope through finite
minimal resolutions, rather than through an unverified deformation or
the ordinary determinant.

## 4. The prescribed good corner grading

Give D the grading

    w(a)=2,       w(b)=1,       w(v)=1.

Every nonzero path product has additive weight. The associated graded is
the same algebra D, so this is a good filtration. Rescaling by any positive
integer L gives the graded Cartan matrix

    P(t)=[1+t^(2L)      t^L+t^(2L)+t^(4L)]
         [t^L          1+t^(3L)          ],

with det P(t)=1.

Consider any positive filtration F on A whose restriction to D is this
rescaled filtration. Each incident Peirce space is one-dimensional. Write

    w(m)=u,       w(ma)=u+x,
    w(n)=z,       w(an)=z+y,

where u,z are positive integers. Since a and b act nontrivially on both
incident modules, multiplicativity forces

    x>=2L,       y>=2L.                                    (10)

This describes all the needed module constraints; no diagonal-basis
assumption on the three-dimensional D block is being added.

Both graded incident modules have zero action by b. Their action by a may
be nonzero if the corresponding inequality in (10) is equality, and is
zero otherwise. Their tensor product over the graded D is always nonzero:
before balancing, its two vertex tensors span a two-dimensional space;
balancing by a imposes at most one relation, while b and v impose none.
Thus

    (gr M_lambda) tensor_(gr D) (gr N_mu) != 0,

although the source tensor in (5) is zero. No compatible filtered
resolutions can make this particular tensor identification strict.

## 5. The stronger determinant obstruction for every such filtration

The full graded Cartan matrix is

    [1        t^u              t^(u+x)]
    [t^(z+y)  1+t^(2L)         t^L+t^(2L)+t^(4L)]
    [t^z      t^L              1+t^(3L)].

Since det P(t)=1, its determinant equals

    1-t^(u+z) Q_(x,y)(t),                                  (11)

where

    Q_(x,y)(t)
      = t^y(1+t^(3L)) -(t^L+t^(2L)+t^(4L))
        -t^(x+y+L) +t^x(1+t^(2L)).                         (12)

Under (10), the coefficient of t^L in (12) is -1 and no other term has
that degree. Thus Q_(x,y) is never zero. Equations (11)--(12) prove (1)
for every positive rescaling and every compatible filtration of A.
In particular there can be no good fibre extending that prescribed
corner filtration.

At the smallest module gaps x=y=2L, formula (12) simplifies to

    Q_(2L,2L)(t)=t^(2L)-t^L,
    det C_(gr_F A)(t)=1+t^(u+z+L)-t^(u+z+2L).               (13)

Here the tensor defect is exactly one rank-one source isomorphism. With
the induced filtrations, (4) goes from degree u+z+L to degree u+z+2L.
Its Rees matrix is the nonzero scalar mu-lambda times the L-th power of
the Rees parameter. Its cokernel has length L over k[t], and its special
fibre differential is zero. This is the precise finite-resolution pivot
that fails; adding coordinate changes or contractible projective terms
cannot remove the intrinsic nonzero tensor product proved above.

## 6. All successful corner-unit choices in this example

The obstruction is not confined to the single ratio 2:1. The complete
answer among filtrations for which the induced D filtration itself has
graded determinant one is as follows:

    A has graded determinant one exactly when
    w(a)=w(b)=x=y.                                         (14)

Here w(v),u,z are arbitrary positive weights, and the three composite D
weights must be their path sums. In particular a balanced good corner
grading does lift.

To see that this includes arbitrary corner flags and changes of adapted
coordinates, put U=e0De1=span(a,b,bva) and zeta=bva. For every
u0=alpha a+beta b+gamma zeta not in k zeta, either

    bv u0=alpha zeta,       or       u0 va=beta zeta

is nonzero. Hence zeta has strictly greater filtration degree than every
such u0. The induced flag on U/k zeta therefore has two weights h<=k.
If h<k and its high line is neither ka nor kb, choose a vector on that
line with both coefficients nonzero. Multiplication by v on its two sides
forces both bv and va to have weight at least k+w(v). But the determinant
has a negative term of degree h+w(v), with no possible positive term at
that degree. Such a flag is not determinant-unit.

Thus every determinant-unit corner flag is adapted to the intrinsic path
basis a,b,v,bv,va,bva. Put

    A0=w(a), B0=w(b), V0=w(v),
    R=w(bv), S=w(va), Z=w(bva).

Multiplicativity gives R>=B0+V0, S>=V0+A0 and
Z>=max(R+A0,B0+S). Its determinant is one precisely when

    {R,S,R+S}={V0+A0,V0+B0,V0+Z}

as multisets. The largest terms force R+S=V0+Z. The two remaining
terms and the inequalities then give

    R=B0+V0,       S=V0+A0,       Z=A0+B0+V0.                (15)

For any such corner filtration, incident multiplicativity says
x,y>=max(A0,B0). The Schur correction of (11) is now

    Q(t)=t^y(1+t^(V0+A0))
         -(t^A0+t^B0+t^(A0+B0+V0))
         -t^(x+y+V0)+t^x(1+t^(V0+B0)).                    (16)

If A0!=B0, its lowest term is -t^min(A0,B0), so it cannot vanish.
If A0=B0=h, differentiation at t=1 gives

    Q'(1)=x+y-2h.

Since x,y>=h, vanishing forces x=y=h, and substitution shows Q=0.
This proves (14). The argument concerns all positive filtrations with
the original primitive idempotents, not just diagonal choices in a
conveniently sheared arrow basis.

The balanced choice gives an actual grading of A: take a,b,v,m,n of
degree one, so ma and an have degree two. All relations (6) are homogeneous.
The graded algebra is A itself and has global dimension four.

## 7. Why this detector does not by itself exclude arbitrary unit filtrations

An A-unit filtration need not have a unit corner filtration. The same
source gives an explicit example. In the path-basis notation just used,
let the incident weights be u,u+x,z,z+y and put T0=u+z. The full
determinant is

    1+t^R+t^S+t^(R+S)
      -t^(V0+A0)-t^(V0+B0)-t^(V0+Z)
      -t^(T0+y)-t^(T0+y+S)
      +t^(T0+A0)+t^(T0+B0)+t^(T0+Z)
      +t^(T0+x+y+V0)-t^(T0+x)-t^(T0+x+R).                 (17)

If T0=V0, the three terms involving the cross-block D basis cancel
directly, and (17) factors as

    (1+t^R-t^(V0+y))(1+t^S-t^(V0+x)).                      (18)

Thus setting R=V0+y and S=V0+x makes it one, provided the multiplication
inequalities still hold. A concrete choice is

    A0=2, B0=1, V0=2, u=z=1,
    x=y=2, R=S=4, Z=6.                                   (19)

All inequalities hold. The full graded Cartan determinant is one, while
the corner determinant is

    1+t^4-t^3.

No claim of finite global dimension is made for this particular graded
fibre. It is a determinant-unit certificate, and it shows exactly why
requiring a prescribed unit corner is a genuine additional condition.

## 8. Reach of finite detector families

The pair in this note detects an imbalance between the two intrinsic
parallel-arrow directions, but it does not force the original source
to have no successful filtration. Every finite collection of modules of
this form is simultaneously compatible with the balanced a=b grading.
If several pairs are attached with all right parameters different from
all left parameters, the cross tensor groups also vanish by the same
scalar calculation, and the balanced grading still accommodates all of
them. This particular family cannot produce an incompatible finite set
of weight requirements.

For a different nongradable corner, a proposed finite detector argument
would face two separate tasks: make the module pairs force incompatible
conditions for every possible corner flag, and prevent full-algebra
determinant cancellation from using a nonunit corner as in (18)--(19).
Neither is established here. The strongest negative result is (1), with
the complete conditional successful cone (14). Universal determinant-unit
filtration existence remains open.

The construction and proof are due to /root/graded_realization. No
computation is used. Independent mathematical audits remain deferred.

## Canonical implications

The projectivity hypothesis in Claim 100 cannot be replaced by finite
incident projective dimensions and Tor vanishing while retaining an
arbitrary prescribed corner filtration. Any further lifting argument must
permit changing the corner filtration or impose additional compatibility.
The full-algebra unit determinant can also compensate for a nonunit
corner, so corner-unit existence is not a necessary part of a successful
filtration certificate.
