# All scalar quadratic forms with a free radical-period term are excluded

Date: 2026-09-09T11:43:00+09:00
Agent: /root, with /root/boundedness_construction; formula audit by /root/gsc_n2/tau_orbit_transport_audit
Status: proved/agent; independently checked by /root
Scope: characteristic two, m>=6, every scalar exterior two-form in
the specified class, and every own-colour lift of that class. No
restriction on its rank, coordinate-deletion ranks, or simple-end
freedom is imposed. This is not a classification of all noncentral
classes or arbitrary cross-colour maps.

## 1. Statement

Use the fixed polarized data

    B=k[x,y]/(xy,x^p-y^q), p=m-2, q=p+1, D=2m-3,
    A=B^(tensor m), Y=B/(x-y),
    U_i=B_i tensor Y_else, E_i=rad U_i,
    C_i=(B/xB)_i tensor (B/yB)_else,
    u_i:E_i->U_i, epsilon_i:U_i->k.

Assume char k=2 and m>=6. Put

    Q=m-1, c0=D*2^Q, d=c0/2, d_R=2^Q, C=2d_R-1.

The checked resolution and Kunneth computation give

    Ext_A^*(U_i,U_i)
      =U_i tensor Lambda(alpha_s:s!=i) tensor k[t_s:s!=i],
    deg alpha_s=1, deg t_s=2.

Here the t_s are high-relation periods and alpha_s are the unit
degree-one Y extensions. Their squares vanish since p>=4.

Choose, independently for each colour i:

* an index a_i!=i;
* any scalar linear period form L_i in the t_s, s!=i, including zero;
* ANY scalar exterior two-form v_i in the alpha_s, s!=i.

No support or rank condition is imposed on L_i or v_i. Set

    xi_i=y_(a_i)L_i+v_i in Ext_A^2(U_i,U_i).          (1)

Consider every f_i in Ext_A^2(E_i,E_i) with

    u_i[2]f_i=xi_i u_i.                              (2)

Such lifts exist: the radical period term disappears after the top
map, while v_i is pulled back from the same products of simple
degree-one classes. The resulting commuting square completes to a
morphism of triangles.

Represent f_i by an actual map Omega_A^2 E_i->E_i and extend it
stably by zero to the other-colour summands of

    M=P direct-sum direct-sum_i Omega_A^2 E_i,

where P is arbitrary projective. Then no common-arrow diagram exists
with ker B_-i=C_i, coker B_-i=E_i and pi_i B_i=f_i. Epimorphy,
a particular frame, and the total-B cokernel are not prescribed.

The rank series below use Yoneda precomposition in source degree n.
For n>0 these equal the ranks of actual Ext^n precomposition by the
chosen syzygy maps. Degree-zero unstable Hom out of a syzygy is not
identified with Ext^2. The common-arrow identity is only used for
n>=3, where both adjacent ranks have the required interpretation.

The proof uses the exact all-class block diagonalization in
[the invariant cross-Ext splitting](2026-09-09-113436-every-own-colour-extension-preserves-the-cross-ext-splitting.md).
It strengthens the previous maximal-rank symplectic test to arbitrary
scalar two-forms, including rank two and zero. The radical-period term
still has the specific free-coefficient form y_(a_i)L_i in (1).

## 2. Every simple-end possibility

Every f_i in (2) admits a compatible eta_i in Ext_A^2(k,k). Its
effective action on all Y targets has exactly the form

    eta_i=v_i+alpha_i w_i+lambda_i t_i,              (3)

where w_i is a scalar linear form in the other alpha variables and
lambda_i is scalar. Terms acting zero on every Y target are omitted.

For completeness, the local source comparison has degree-one column
(1,-1) and degree-two column
(y^(q-2),-x^(p-2),1), in the simple resolution with

    d1=(x,y),
    d2=((y,0),(0,x),(x^(p-1),-y^(q-1))).

Thus Y-top pullback sends local degree-one coordinates (a,b) to a-b,
and degree-two coordinates (a,b,c) to c. On Ext_B^*(k,Y), both
degree-one coordinates act as the same exterior operator (even to
odd isomorphism, odd to even zero), and their cross products act zero.
The third degree-two class is the period isomorphism. Tensoring gives
(3); the own source factor i is free and deletes all its positive
variables. The exact local comparisons and the all-degree action
proof are in
[the all-lifts symplectic proof](2026-09-09-102017-all-lifts-of-the-symplectic-colour-classes-are-excluded.md),
Section 2. No presentation of the whole simple Ext algebra is assumed.

Fix a cross target l!=i. Delete its variables, and let v' be v_i
on the remaining Q-1 variables other than i. Write rank v'=2r'.
The relevant quotient is the positive-i ideal

    J_i=(alpha_i,t_i)

in the exterior/period algebra on the Q surviving variables, with
its degree shifted down by one. Its graded dimension series is
V(z)=(1-z)^(-Q).

If lambda_i!=0, (3) is injective on J_i: its square is
lambda_i^2 t_i^2, since the exterior two-form has square zero in
characteristic two, and J_i is free over the period ring. This gives
quotient leading rank fraction one.

If lambda_i=0, use a shear fixing alpha_i and all periods to remove
the component of w_i lying in the support of the alternating form v'.
Choose a symplectic basis for v' and then a basis of its radical.
There are exactly two remaining possibilities:

    nu=0: eta acts as v',
    nu=1: eta acts as v'+alpha_i beta,               (4)

where beta is one of the radical variables of v'. The second case
occurs precisely when the residual w_i outside that support is
nonzero. These exterior changes preserve J_i and the full grading.
In particular the shear does not incorrectly remove a radical
component of w_i when v' is degenerate.

## 3. Exact image series of the three blocks

Use

    V=(1-z)^(-Q), tau=2z/(1+z)^2,
    phi=(1+z^2)/(1+z)^2.

If a scalar exterior two-form has rank 2r, its multiplication
differential has homology ratio tau^r relative to the full exterior
and period algebra. Each symplectic pair has differential
1->alpha beta and two degree-one homology classes; unused radical
variables and periods are free factors. All image series below are
indexed by SOURCE degree. Here and below, a leading coefficient means
the coefficient of the pole (1-z)^(-Q) at z=1. It does not assert a
pointwise rank asymptotic: maximal-rank forms may also have a pole of
the same order at z=-1. Equality of eventual rank identities forces
equality of these coefficients at z=1 regardless of other poles.
Nonnegative image ranks give nonnegative leading coefficients by
letting real z approach one from below.

First a common-arrow diagram would force every L_l to be nonzero.
If L_l=0, its self action is pure exterior multiplication, with
image series (c0-1)(1-tau^(r_l))V/(1+z^2), where rank v_l=2r_l.
Its self adjacent-defect leading coefficient is

    -(c0-1)2^(-r_l)<-1,

because r_l<=floor(Q/2) and c0=D*2^Q. Every cross leading defect
coefficient is at least -1: its source dimension has leading
coefficient one, and its image ranks are nonnegative. This is already
a contradiction. Thus assume L_l!=0 for all l in the rest of the proof.

Let rank v_l=2r_l for the self target U_l. The exact self image series is

    H_self=
      [(c0-1)-(d+(1-d)z^2)tau^(r_l)]V/(1+z^2).       (5)

Here is the coefficient calculation. Split the free coefficient
variable y_(a_l) from U_l. On each two-dimensional coefficient block,
multiplication by (1) has matrix

    [[v_l,0],[L_l,v_l]].

Its homology is the v_l homology modulo L_l in the second coefficient.
The form L_l is regular on the polynomial-free exterior homology.
Before quotienting by soc U_l, the source image series is
[c0 V-d(1-z^2)tau^(r_l)V]/(1+z^2). Its image intersection with the
socle coefficient has series
[V+z^2 tau^(r_l)V]/(1+z^2), since that intersection is
L_l ker(v_l)+im(v_l). Subtraction gives (5).

For the canonical cross summand, the coefficient algebra is
R=Y^(tensor m), of dimension 2d_R, its quotient is R/soc R, and
the exterior form is v' of rank 2r'. The surviving L_i is nonzero
unless it vanishes under this particular target deletion. When it
survives, the same calculation gives

    H_A=(1-z)
       [C-(d_R+(1-d_R)z^2)tau^(r')]V/(1+z^2).        (6)

If the deleted L_i is zero, the actual canonical image series is

    H_A^pure=C(1-tau^(r'))(1-z)V/(1+z^2).

Its difference from the right side of (6), regarded as a formal
free-period comparison, is exactly

    H_A-H_A^pure=(d_R-1)(1-z)V tau^(r').             (6a)

The action on this summand is fixed by xi_i. These computations do
not depend on a choice of its lift.

For the quotient block J_i, put T_K for its homology series under
the action (4). If nu=0, the positive i-index factors separately,
so

    T_K=tau^(r')V.

If nu=1, isolate alpha_i,beta and t_i. Before regrading, the ideal
(alpha_i,t_i) is free over k[t_i] with basis

    alpha_i, alpha_i beta, t_i, t_i beta.

Multiplication by alpha_i beta maps t_i to t_i alpha_i beta and
kills the other basis vectors. Its homology has the free generators
alpha_i and t_i beta, together with alpha_i beta modulo t_i.
After shifting down by one and adjoining the beta period, its series is

    (1+z+z^2-z^3)/(1-z^2)^2.

Relative to the domain series (1-z)^(-2), its homology ratio is
tau+(1-z)phi. Tensoring the r' symplectic pairs and the unused
variables therefore gives

    T_K=[tau^(r'+1)+(1-z)phi tau^(r')]V.

In either case the source quotient image series is

    H_K=(V-T_K)/(1+z^2).                            (7)

The degree-zero and low-degree terms are included; this is the exact
rank identity for a square-zero degree-two multiplication on J_i.

## 4. Leading ranks determine the applicable quotient case

On a self target U_l, formula (5) gives leading image coefficient

    d-1+kappa_l, kappa_l=(1-2^(-r_l))/2,

times b_n=binom(n+Q-1,Q-1). The self adjacent-rank defect consequently
has leading coefficient 2kappa_l-1. The canonical cross block (6)
has one lower growth degree and does not affect this coefficient.

A nonzero lambda_i in (3) would make the quotient image coefficient
one and the cross defect coefficient one, whereas 2kappa_l-1<0.
Thus a common-arrow diagram forces every lambda_i=0.

For (4), the quotient leading image coefficient is
(1-2^(-(r'+nu)))/2. Equality with the self defect at target l forces

    r_l=r'+nu.                                      (8)

This comparison is made separately at each target. Neither constant
form ranks across colours nor constant deletion ranks are assumed.
If (8) fails for any ordered pair, the diagram is already impossible.

## 5. A pole at z=1 gives the final contradiction

By the universal block-diagonal theorem the ACTUAL cross rank series
for every lift is exactly the sum of its canonical and quotient
image series. There is no additional map between the two cohomology
pieces. First use H_A as in (6); the case (6a) is treated below.
Substitute (8) into (7) to write

    T_K=[tau^(r_l)+nu(1-z)phi tau^(r')]V.

Let D_gap(z) be the generating series of self adjacent-rank defect
minus this actual cross defect. The source dimension series are
(c0-1)V and V+C(1-z)V. Equations (5)-(7) give exactly

    D_gap=(1-z)V/(1+z^2) * F(z),                    (9)

where

    A0(z)=c0-2-C(1-z),
    F(z)=z A0(z)-(d-1)(1+z)^2 tau^(r_l)
         +(1+z)[d_R+(1-d_R)z^2+nu phi]tau^(r').       (10)

For nu=0, relation (8) gives r'=r_l and

    F(1)/2=d-1-(c0-3)2^(-r_l).                     (11)

For nu=1, it gives r'=r_l-1 and

    F(1)/2=d-1-(c0-5)2^(-r_l).                     (12)

If r_l=0 then nu=0 and (11) is 2-d, which is nonzero. If r_l>=1,
(11) is at least 1/2 and (12) is at least 3/2. Hence F(1) is never
zero in any possible case. These rational numbers are coefficients
of dimension generating functions, not elements of k.

Because Q>=5, equation (9) therefore has a nonzero pole of order
Q-1 at z=1. But the common-arrow rank identity holds for every
source degree n>=3, and would make D_gap a polynomial of degree at
most two. This is impossible. Other poles, including possible
alternating contributions at z=-1, cannot remove a pole at z=1.
No asymptotic sign or parity estimate is needed.

If L_i vanishes at this target deletion, (6a) increases D_gap by

    (1+z)(d_R-1)(1-z)V tau^(r').

The coefficient of the pole of order Q-1 at z=1 therefore increases
from F(1)/2 by 2(d_R-1)2^(-r'). For r_l>=1 this adds a positive
number to an already positive coefficient. For r_l=0, equation (8)
forces r'=nu=0, and the coefficient becomes

    (2-d)+2(d_R-1)=2d_R-d!=0,

because d=D*d_R/2 and D>=9. Thus the actual pure-form cross case
also has a nonzero pole and cannot satisfy the common-arrow identity.

This proves the assertion for every tuple of scalar quadratic forms
v_i, every scalar period form L_i, and every lift (2).

For the rank-two case with r_l=r'=1, nu=0, and L_i surviving
the target deletion, the exact gap simplifies further to

    D_gap=z/[(1+z)(1-z)^(Q-1)].                     (13)

A hypothetical additional off-diagonal rank could have had the
positive integral series z/[(1-z^2)^2(1-z)^(Q-3)], whose adjacent
sum equals (13). The universal diagonalization theorem explains why
that numerical repair cannot be supplied by an actual lift.

## 6. Boundary

The result allows every scalar quadratic rank and support pattern,
and all simple-end or lift ambiguity. It retains the specific free
coefficient radical-period term y_(a_i)L_i, and one second-syzygy
source copy per colour. The L_i themselves may be arbitrary or zero.
It does not exclude arbitrary coefficient-valued quadratic forms,
arbitrary radical-period tuples, multiple noncentral source copies,
or stable maps between different colours.

The universal block-diagonal lemma is a separate reusable result and
does not have these coefficient or degree restrictions. A next
construction must still satisfy its compatibility conditions and the
actual common-kernel and transgression equations. No Boundedness
counterexample or full classical resolution is claimed here.

## Canonical implications

This strengthens the noncentral clause of boundedness-counterexample:101
to all scalar quadratic forms and all their actual lifts, for every
m>=6 in characteristic two. No rank or support hypothesis remains on
the scalar quadratic or period forms. The theorem retains the single
free coefficient y_(a_i) and one second-syzygy source per colour.
The full Boundedness construction and classical resolution goal remain
open. No algebra computation or data output was used.
