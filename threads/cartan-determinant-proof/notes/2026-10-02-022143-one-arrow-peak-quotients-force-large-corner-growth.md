# One-arrow peak quotients force large corner growth

Date: 2026-10-02T02:21:43+09:00
Agent: /root
Status: proved/agent; the small-trace consequences reuse the preceding
source-checked theorem and certified finite lemma; not independently
audited or owner-checked

## Statement

Retain the split-basic, three-simple, negative-determinant,
global-dimension-at-most-three setup of proof Claim 65. Use its peak
notation l,r,s,m,n,a,h,c,d,delta,Delta. Suppose

    m,n>=2,       c=delta=0,       min(a,h)=1.

Put

    R=e_sAe_s,       b=(m-1)(n-1),
    H=dim R/[R,R],   g=dim rad(R)/rad(R)^2,
    gamma(R)=limsup_i (dim Tor_i^R(k,k))^(1/i).

The following assertions hold over every field in this split setting:

    2<=g<=H-1<=b,       H>=4.                        (1)

In the orientation a=1,

    gamma(R)>max{b,sqrt(Delta+2b)},       H>=5.       (2)

Consequently this orientation requires a noncommutative corner R,
dim R>=b+2, d>=3, and a non-Koszul associated graded algebra gr R.
In particular every commutative corner and every square-zero-radical
corner is excluded, with no bound on b or dim A.

In the orientation h=1, put

    kappa=(H-1)/min(m,n).

Then

    gamma(R)>=(kappa+sqrt(kappa^2+4(Delta+1+kappa)))/2. (3)

If min(m,n)=2, this also forces H>=5. If min(m,n)=3 and H=4,
the only possibility left by this argument is

    R=k direct_sum k^3,       rad(R)^2=0.            (4)

The general corner growth estimate (2) is the main new obstruction.
It applies to an unbounded family of peak multiplicities. The proof
does not enumerate putative negative algebras or impose a dimension cap.
Neither whole target case, (2,4) or (3,3), is settled.

An additional scalar-extension observation gives the existing bound
hd-Delta>=4 for arbitrary split-basic fields, without an algebraic
closedness assumption; see Section 7.

## 1. The quotient and the two terminal maps

We use the conventions and proved quotient description in
[the cyclic-corner note](2026-10-02-004835-cyclic-corner-obstruction-excludes-peak-excess-two.md),
Sections 1--2. Pass to the opposite of the original algebra and use
right-module Ext labels. Normalize the two retained vertices as p,q:

    x_1,...,x_rho,y_1,...,y_sigma:p->q,       z:q->p,
    x_i z=0,       z y_j=0.

These relations present B=A/Ae_sA exactly. Set

    a_0=rho+sigma,       b=rho sigma,
    m_0=rho+1,          n_0=sigma+1,
    Q=Be_p tensor_k e_qB,       Q'=Be_q tensor_k e_pB.

The unordered pair {m_0,n_0} is {m,n}. The algebra B has global
dimension three, and its right-projective-row Cartan matrix is

    C_B=[[n_0,a_0+b],[1,m_0]].                       (5)

The retained A-bimodule resolution gives a map

    theta:D_3 -> Q^b,       K=coker(theta),

where

    h=1: D_3=Q^d,       d=Delta+b+1;
    a=1: D_3=(Q')^d,    a_0 d=Delta+b+1.            (6)

For every left B-module W, write

    T(W)=Tor_2^A(B,W)=K tensor_B W,
    F(W)=Tor_3^A(B,W)=ker(theta tensor_B W).

The target used for the last kernel is Q^b tensor_B W. The trace
argument and cyclic-corner obstruction already give

    g>=2,       H-1<=dim HH_0(B,K)<=b.              (7)

Thus Delta>=3. All these inputs hold over arbitrary split fields.

## 2. The common hyper-Tor recurrence

Put e=e_s. Take a minimal free left R-resolution of k and tensor it
with Ae. Its positive homology modules

    L_i=Tor_i^R(Ae,k),       i>=1,

are left B-modules. The hyper-Tor argument in Section 2 of
[the preceding growth note](2026-10-02-015752-corner-betti-growth-excludes-peak-excess-three.md)
is independent of that note's particular quotient. It gives

    0 -> T(L_(i+1)) -> L_(i+2) -> F(L_i) -> 0,
    i>=1.                                          (8)

At least one right R-module e_jAe is nonprojective: otherwise all
entries of the s-th Cartan column would be divisible by Delta>1,
contradicting det C_A=-1. Over a finite-dimensional local algebra a
module of finite projective dimension is free. Therefore L_i!=0 for
every i>=1.

For every finite right R-module M, a composition series gives

    dim Tor_i^R(M,k)<=(dim M) dim Tor_i^R(k,k).       (9)

In particular any exponential lower bound forced on the dimensions
of the L_i is a lower bound for gamma(R).

## 3. The orientation a=1

Every bimodule map Q'->Q is a scalar multiple of the map tau sending
e_q tensor e_p to z tensor z. Let mu be the rank of the scalar matrix
of theta, so 0<=mu<=min(b,d). For a left B-module W put

    u=dim e_pW,       v=dim e_qW,
    r_W=rank(z:e_pW->e_qW).

Section 6 of the cyclic-corner note identifies the image of theta
with mu copies of B(z tensor z)B. Its tensor image has dimension
vector (sigma mu r_W,mu r_W). It follows that

    dim T(W)_p=n_0 b v-sigma mu r_W,
    dim T(W)_q=b v-mu r_W,
    dim F(W)_p=(a_0+b)d u-sigma mu r_W,
    dim F(W)_q=m_0 d u-mu r_W.                      (10)

The last two equalities follow either directly from the source of
theta or from the Euler identity for that same complex.

Apply (10) to L_i, and write u_i,v_i,r_i for the three resulting
integers. Set s_i=u_i-sigma v_i. The recurrence (8) gives

    s_(i+2)=b v_(i+1)+rho d u_i,                    (11)
    v_(i+2)=b v_(i+1)-mu r_(i+1)
             +m_0 d u_i-mu r_i.                    (12)

In particular s_i>=0 for i>=3. Since r_i<=v_i, equations (11)--(12)
imply, for i>=3,

    s_(i+2)=b v_(i+1)+rho d s_i+rho d sigma v_i,
    v_(i+2)>=(b-mu)v_(i+1)+m_0 d s_i
                +(sigma m_0 d-mu)v_i.              (13)

Every coefficient on the right is nonnegative; the coefficients b,
rho d, rho d sigma and m_0 d are positive. Therefore the vectors

    w_i=(s_(i+1),v_(i+1),s_i,v_i)^T

satisfy w_(i+1)>=M w_i, where

    M=[[0,b,    rho d, rho d sigma],
       [0,b-mu, m_0 d, sigma m_0 d-mu],
       [1,0,    0,     0],
       [0,1,    0,     0]].                         (14)

This matrix is irreducible. Each w_i is nonnegative and nonzero.
A positive left Perron eigenvector therefore proves that their
growth rate is at least the spectral radius chi of M. By (9),
gamma(R)>=chi.

The eigenvector equations identify chi as the unique positive root of

    f(X)=X^4-(b-mu)X^3
          -(d(a_0+b)-mu)X^2
          -d(b+rho mu)X-mu rho d.                  (15)

All coefficients after the leading coefficient are nonpositive, and
the coefficients of X^2 and X are strictly negative. Thus there is
exactly one positive root, including when mu=0. Direct substitution
and mu<=d give

    f(b)=mu(b+1)b^2-d(a_0+b+1)b^2-mu rho d(b+1)
         <=-d a_0 b^2-mu rho d(b+1)<0.

Consequently chi>b. Moreover, putting A_0=d(a_0+b)-mu,

    A_0>=Delta+b+1+d(b-1)>=Delta+2b,
    f(sqrt(A_0))<0.

Hence chi>sqrt(Delta+2b), proving the growth assertion (2).
The strict inequalities concern chi; no assumption that the limsup
defining gamma is an ordinary limit is needed.

## 4. Immediate exclusions in the orientation a=1

The normalized bar complex gives gamma(R)<=dim rad(R)=Delta-1.
Together with gamma(R)>b this implies Delta>=b+2. Since
a_0=rho+sigma<=rho sigma+1=b+1, equation (6) then gives d>2.

If R were commutative, then H=Delta, whereas (7) would give
Delta-1<=b. This contradicts the two growth bounds. In particular
rad(R)^2=0 is impossible, since a split local algebra with square-zero
radical is commutative.

If gr R is Koszul, its degree-i Koszul chain space is a subspace of
(rad(R)/rad(R)^2)^(tensor i), so its i-th Betti number is at most g^i.
The radical-filtration comparison for the bar complex gives

    gamma(R)<=gamma(gr R)<=g<=H-1<=b,

again a contradiction. This also excludes Koszul graded corners R.

## 5. The orientation h=1

Let t be the scalar rank of the matrix theta:Q^d->Q^b. Cancel t
invertible summand maps. The resulting map has the form

    theta':Q^(Delta+k+1) -> Q^k,       k=b-t,

and all its entries are radical endomorphisms of Q. The trace of a
radical endomorphism on HH_0(B,Q)=kz is zero: its two possible radical
factors give z y_j z=0 and z x_i z=0. Thus the induced trace map has
rank t, and (7) sharpens to

    k>=H-1.                                        (16)

The q-component of Q tensor_B W is e_qW. On this component the left
corner radical factors vanish, and each entry of theta' acts through

    J_q=rad(e_qBe_q)=span{zx_1,...,zx_rho},
    J_q^2=0.

For any e_qBe_q-module V, writing r=dim J_qV gives
r<=rho(dim V-r). The image of theta' on the q-component is contained
in (J_q e_qW)^k. Consequently

    dim T(W)_q >= k/(rho+1) dim e_qW
                 >= (H-1)/(rho+1) dim e_qW.         (17)

The Euler identity for the retained complex gives

    dim F(W)_q=(Delta+1)dim e_qW+dim T(W)_q.         (18)

The right R-module e_qAe is not free. Indeed, if it were free, then
e_qL_i=0 for every i>=1. Both T(L_i) and F(L_i) would be zero,
since their source and target are made of Q tensor_B L_i. Equation
(8) would make every L_i vanish for i>=3. This contradicts Section 2.

Thus v_i=dim e_qL_i>0 for every i>=1. Equations (8), (17), and (18)
give

    v_(i+2)>=kappa_0 v_(i+1)+(Delta+1+kappa_0)v_i,
    kappa_0=(H-1)/(rho+1).                          (19)

This positive recurrence and (9) give the corresponding positive-root
lower bound for gamma(R). Passing to the opposite algebra exchanges
rho and sigma, preserves the orientation h=1 and preserves gamma(R).
Choosing the smaller of rho+1 and sigma+1 proves (3).

## 6. The small-trace consequences

First suppose H<=3. The earlier cyclic-corner obstruction gives g>=2,
so necessarily H=3 and g=2. Since [R,R] is contained in rad(R)^2,
the degree-two trace calculation gives

    dim rad(R)^2/rad(R)^3<=1.

The bar-filtration and leading-monomial comparisons from Sections 4--5
of the preceding growth note now give gamma(R)<=2: the monomial
quadratic continuation graph has two letters and at most one edge,
so every cyclic path-ideal kernel has at most two such summands.
This argument uses neither a bound on Delta nor algebraic closedness.

In the orientation a=1 this contradicts gamma(R)>b>=2. In the
orientation h=1, (3), Delta>=3, and kappa>0 give gamma(R)>2.
This proves H>=4 in (1) over every split field.

For H=4 we reuse the local lemma proved in Sections 3--6 of the
preceding growth note:

    rad(R)^2!=0 implies
    Delta<=10 and gamma(R)<r_Delta,
    r_Delta=(1+sqrt(4Delta+9))/2.                    (20)

That lemma was stated over algebraically closed fields. It holds for
every split local R by scalar extension: Delta, H, all radical-layer
dimensions and all Betti numbers are unchanged after extending the
ground field to an algebraic closure. The extended algebra remains
local, with residue field the extended ground field. The literature
dimension bound and the certified monomial lemma therefore apply.

If instead H=4 and rad(R)^2=0, then Delta=4 and gamma(R)=3.

In the orientation a=1, (7) gives b>=3. In the square-zero case,
(2) gives gamma(R)>sqrt(4+6)>3. In the other case,

    sqrt(Delta+2b)>=sqrt(Delta+6)>=r_Delta
    for Delta<=10.

This contradicts (2) and (20), proving H>=5.

In the orientation h=1 with min(m,n)=2, kappa=3/2. The root in
(3) is strictly larger than r_Delta, because the latter solves
X^2-X=Delta+2. This excludes the nonsquare-zero case by (20).
At Delta=4 the root is also strictly larger than three, excluding
the square-zero case. Again H>=5.

Finally, if h=1, min(m,n)=3 and H=4, then kappa=1 and (3)
gives gamma(R)>=r_Delta. Equation (20) excludes rad(R)^2!=0,
leaving exactly (4). No exclusion of that last possibility is claimed.

## 7. Scalar extension and the existing excess bound

Let A be split basic over an arbitrary field k and let K be an
algebraic closure. The algebra A_K=A tensor_k K is split basic,
with rad(A_K)=rad(A) tensor_k K and the same Cartan matrix. Its
simple modules are scalar extensions of those of A. Tensoring their
projective resolutions shows gl.dim A_K<=gl.dim A; minimality is
preserved because radical entries remain radical. All Ext dimensions
and left and right projective Loewy lengths are unchanged.

The preceding theorem excluding peak excess three over algebraically
closed fields consequently applies to A_K, with the same chosen peaks
and the same m,n,h,d,Delta. It proves

    hd-Delta>=4 whenever m,n>=2                     (21)

over every split field. This is scalar extension of the recorded
theorem, not an additional classification or computation.

## Remaining scope

The inequality gamma(R)>b is not here contradicted for every
noncommutative local corner. In particular we have not proved a
general bound gamma(R)<=dim HH_0(R)-1. No such assertion is being
used. The h=1 branch also remains when its growth lower bound is
compatible with the actual corner. Quotients with a,h both greater
than one, nonzero c or delta, and the peak-unit-minor branch require
further arguments. The (2,4) target is unchanged.

## Canonical implications

- Record the uniform corner growth obstruction and small-trace
  consequences as proof Claim 66, separate from the quadratic trace
  and general excess statement of Claim 65.
- Give Claim 65's excess bound (21) its full split-field scope, and
  move its one-arrow corner assertions into Claim 66.
- Update the live route map with the excluded commutative and Koszul
  corners and the exact remaining growth obstruction.
- Keep both whole-cell targets open and the persistent goal active.

## Dependencies and computation scope

- [The cyclic-corner obstruction](2026-10-02-004835-cyclic-corner-obstruction-excludes-peak-excess-two.md):
  the exact one-arrow quotient, retained terminal maps, trace bound,
  and exclusion of cyclic corners.
- [Corner Betti growth](2026-10-02-015752-corner-betti-growth-excludes-peak-excess-three.md):
  the general hyper-Tor recurrence, bar comparisons, local small-trace
  growth lemma, and algebraically closed-field excess theorem.
- [The existing computation manifest](../../../results/cartan-determinant-proof/small-trace-corner-growth.md):
  the 71 monomial cases used only in (20). No new finite calculation
  or data file is needed for the arguments of this note.
