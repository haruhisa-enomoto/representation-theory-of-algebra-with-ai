# Exact cubic corner growth and the trace-bound obstruction

Date: 2026-10-02T02:34:20+09:00
Agent: /root
Status: proved/agent; the proposed universal trace-growth upper bound is
refuted by an explicit auxiliary algebra, with a QPA certificate;
not independently audited or owner-checked

## Statement

Use the hypotheses and notation of proof Claim 66 in the orientation
a=1. Thus m,n>=2, c=delta=0, and the single peak arrow runs from
the left peak to the right peak. Put

    R=e_sAe_s,       Delta=dim R,
    b=(m-1)(n-1),    a_0=m+n-2,
    gamma(R)=limsup_i (dim Tor_i^R(k,k))^(1/i).

There is an integer mu with 0<=mu<=min(b,d) such that gamma(R)
is exactly the unique positive root of

    G(X)=X^3-(b-mu)X^2-d(a_0+b)X-db-mu(Delta+1).     (1)

Here mu is the rank of the scalar matrix defining the actual retained
terminal bimodule map. The statement holds over every split field.
In particular it sharpens the preceding necessary growth inequalities to

    gamma(R)>max{b,sqrt(d(a_0+b))}
             >=max{b,sqrt(Delta+2b+1)}.             (2)

The equality (1) excludes any such corner whose Betti growth has
algebraic degree greater than three over Q, or is transcendental.
It does not prove that no local algebra has the required growth.

A natural proposed shortcut, gamma(R)<=dim HH_0(R)-1 for every
finite-dimensional split local algebra, is false. Section 4 gives a
sixteen-dimensional local monomial algebra R_5 with

    dim HH_0(R_5)=6,       5<gamma(R_5)<26/5.         (3)

Its growth has algebraic degree five, so (1) nevertheless excludes
this particular algebra as a corner in the stated branch. This is
an auxiliary obstruction to a proof shortcut. Both full Cartan
determinant target cases remain open.

## 1. Exact arrow ranks in the retained resolution

Use the normalized quotient, Q,Q',rho,sigma, and the functors T,F
from [the preceding note](2026-10-02-022143-one-arrow-peak-quotients-force-large-corner-growth.md).
In particular b=rho sigma, a_0=rho+sigma, m_0=rho+1,
n_0=sigma+1 and a_0 d=Delta+b+1. The last map is

    theta:(Q')^d -> Q^b,

whose entries are scalar multiples of tau(e_q tensor e_p)=z tensor z.
Its scalar matrix has rank mu. For a left B-module W put
u=dim e_pW, v=dim e_qW, and r=rank(z:e_pW->e_qW).
The exact formulas already proved are

    T(W): (n_0 b v-sigma mu r, b v-mu r),
    F(W): ((a_0+b)d u-sigma mu r, m_0 d u-mu r).     (4)

We also need the ranks of z on these two modules. On the left
projective Be_p, multiplication by z maps its p-component onto its
one-dimensional q-component. Thus z is onto on Q tensor_B W,
and hence on its quotient T(W). Therefore

    rank(z|T(W))=dim T(W)_q.                        (5)

The image of z on Be_q is span{zx_1,...,zx_rho}. All the
vectors x_i tensor w in (Q')^d tensor_B W belong to F(W): every
entry of theta sends them to x_i z tensor z w=0. They already
map onto the entire z-image of the source. Hence

    rank(z|F(W))=rho d u.                           (6)

Apply these facts to L_i=Tor_i^R(Ae_s,k). Write u_i,v_i,r_i for
its p-dimension, q-dimension and z-rank. The hyper-Tor sequences

    0 -> T(L_(i+1)) -> L_(i+2) -> F(L_i) -> 0

give additive dimension formulas. Since z is onto on the submodule
T(L_(i+1)), the snake lemma identifies the cokernel of z on L_(i+2)
with the cokernel of z on F(L_i). Equivalently, its z-rank is the
sum of the ranks on the submodule and the quotient. Using (4)--(6),
we obtain, for every i>=1,

    u_(i+2)=n_0 b v_(i+1)-sigma mu r_(i+1)
               +(a_0+b)d u_i-sigma mu r_i,
    v_(i+2)=b v_(i+1)-mu r_(i+1)+m_0 d u_i-mu r_i,
    r_(i+2)=b v_(i+1)-mu r_(i+1)+rho d u_i.          (7)

Unlike the previous lower estimate, this is an exact recurrence.

## 2. The common eventual cubic recurrence

For z_i=(u_i,v_i,r_i)^T, equation (7) has the form

    z_(i+2)=P z_(i+1)+D z_i,

where

    P=[[0,n_0 b,-sigma mu],
       [0,b,    -mu],
       [0,b,    -mu]],

    D=[[(a_0+b)d,0,-sigma mu],
       [m_0 d,   0,-mu],
       [rho d,   0,0]].                            (8)

The six-by-six companion matrix with block rows (P,D) and (I,0)
has characteristic polynomial X^3 G(X). One can compute it as
det(X^2 I-XP-D); using b=rho sigma and a_0 d=Delta+b+1 gives (1).
Cayley--Hamilton therefore implies, for all sufficiently large i,

    z_(i+3)=(b-mu)z_(i+2)+d(a_0+b)z_(i+1)
                    +(db+mu(Delta+1))z_i.           (9)

The coefficients of the last two terms are strictly positive, and
the first is nonnegative. The scalar companion matrix of (9) is
primitive: its directed graph has cycles of lengths two and three.
Since dim L_i=u_i+v_i>0 for all i>=1, Perron--Frobenius applied
to this scalar recurrence gives

    lim_i (dim L_i)^(1/i)=the positive root of G.    (10)

The positivity in (9) also gives uniqueness of the positive root.
No estimate of the unrecorded connecting maps in the hyper-Tor
sequences is used; the surjectivity in (5) fixes the needed rank.

## 3. A finite-global-dimension ambient algebra detects corner curvature

Here is a general observation. Let A have finite global dimension,
let e be an idempotent with split local corner R=eAe, and define
gamma_R(M)=limsup_i (dim Tor_i^R(M,k))^(1/i) for finite right
R-modules M. Then

    gamma_R(Ae)=gamma_R(k).                         (11)

One inequality follows from a composition series of Ae over R.
For the other, induce the right R-simple to the finite right A-module
N=k tensor_R eA. Its restriction Ne is k. Take a finite projective
A-resolution of N and apply the exact functor (-)e. This gives a
finite exact resolution of k by modules in add(Ae).

Successive long exact Tor sequences bound, for n larger than the
length D of this resolution,

    dim Tor_n^R(k,k)
       <=sum_(j=0)^D dim Tor_(n-j)^R(P_j e,k),       (12)

where the P_j are its A-projectives. Each P_j e is a summand of a
finite direct sum of Ae. Finite sums, finite shifts and fixed
multiplicities do not increase the exponential growth rate, proving
the other inequality in (11).

In the present setup Tor_i^R(Ae_s,k)=L_i. Equations (10)--(11)
prove (1). Evaluating G at b gives

    G(b)=mu b^2-db(a_0+b+1)-mu(Delta+1)<0,

since mu<=d. If X=sqrt(d(a_0+b)), the cubic and linear terms of
G(X) cancel and the remaining value is negative. Thus the positive
root is larger than both quantities in the first maximum in (2).
Finally d(a_0+b)=Delta+b+1+db>=Delta+2b+1.

## 4. The trace-growth upper bound fails

Let R_5 have one vertex and five loops x_1,...,x_5. Impose

    x_i x_j=0 for i>=j,       every cubic word=0.    (13)

Its basis consists of 1, the five loops and the ten words x_i x_j
with i<j. Hence its radical layers have dimensions 1,5,10.
Every nonzero quadratic word is [x_i,x_j], because x_j x_i=0.
All commutators lie in the square of the radical. Therefore

    [R_5,R_5]=rad(R_5)^2,       dim HH_0(R_5)=6.     (14)

Put M_i=x_i R_5. Each M_i has simple top, and M_5 is the simple
module. The kernel of the projective cover R_5->M_i is the direct sum

    direct_sum_(j<=i) M_j
       direct_sum k^(binomial(5-i,2)).              (15)

Indeed, the remaining generators of the annihilator of x_i are
the quadratic words x_j x_k with i<j<k. Their path ideals are
simple and have disjoint bases from each other and from the earlier
letter ideals. This proves (15) over every field.

Since k=M_5, the full syzygy transition matrix on M_1,...,M_5 is

    M=[[1,0,0,0,6],
       [1,1,0,0,3],
       [1,1,1,0,1],
       [1,1,1,1,0],
       [1,1,1,1,1]].                               (16)

The i-th Betti number of k is the last coordinate of M^i 1.
The matrix is irreducible, so gamma(R_5) is its spectral radius.
The positive rational vectors

    v=(911/106,335/53,525/106,250/53,625/106)^T,
    w=(1095685/32117,2437630/96351,1929980/96351,
       615160/32117,2284880/96351)^T

satisfy

    Mv-5v=1,       (26/5)w-Mw=1.                  (17)

They certify 5<gamma(R_5)<26/5 without floating-point eigenvalues.
Equations (14) and (17) refute the proposed universal inequality
gamma(R)<=dim HH_0(R)-1.

The characteristic polynomial of M is

    F(X)=X^5-5X^4-5X^2+4X-1.                       (18)

It is irreducible over Q. Modulo five it becomes X^5-X-1.
For any root alpha in an algebraic closure of F_5, Frobenius gives
alpha^(5^j)=alpha+j; its orbit has length five. Thus that degree-five
polynomial is irreducible over F_5, and (18) is irreducible over Q.
The number gamma(R_5) consequently has algebraic degree five and
cannot satisfy (1). The exact growth theorem excludes R_5 as a
corner in the present branch, even though the proposed trace bound
fails on it.

The algebra R_5 has one simple and infinite global dimension. It is
not asserted to be a negative Cartan algebra or to arise as a corner
of one. Its role is to identify the failed upper-bound step precisely.

## 5. Computational certificate and scope

The path proof above establishes the auxiliary example over every
field. As a finite exact check, Python QPA over QQ constructs (13),
checks its dimension and multiplication, and certifies all five
kernel decompositions (15) by explicit injective direct-sum maps
onto the actual QPA kernels. SymPy verifies (17)--(18) over the
rationals.

The [computation manifest](../../../results/cartan-determinant-proof/trace-growth-shortcut-obstruction.md)
records the engine versions, certificate, and exact commands. Its
scope is this one specified algebra and five reusable kernels, not
a finite prefix of a resolution or a search over negative algebras.
Field independence comes from the path bases in (13)--(15), not
from the rational computation alone.

## Canonical implications

- Strengthen Claim 66 in the a=1 orientation from a lower growth
  bound to the exact positive cubic root (1), retaining its other
  consequences and the separate h=1 estimate.
- Replace the live proposal of a general trace-growth bound by its
  explicit refutation. The new cubic equality remains valid and is
  stronger than the lower estimate used to motivate that proposal.
- Keep both whole-cell targets open. Further progress must exploit
  the exact cubic, additional ambient-module compatibility, or a
  different route; the false universal trace bound cannot close
  the argument.
