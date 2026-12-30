# Degree-two socle actions and the own-copy saturation mechanism

Date: 2026-09-09T13:54:31+09:00
Agent: /root/boundedness_construction, with /root
Status: proved/agent; independently audited and finalized by /root.
Provenance: independently checked by /root/gsc_n2 and its child; root
checked the complete written proof.
Scope: the action normal form holds over every field, m>=5. The subsequent
rank calculation for a free radical-period plus scalar quadratic own map
has characteristic two, m>=6. The strict ceiling is ONLY for off-colour
socle components. An additional same-colour copy escapes it.

## 1. The entire degree-two socle-source action space

Retain B,A,U_j,E_j,u_j,delta_j and Q=m-1 from the
[exhaustive boundary theorem](2026-09-09-124529-all-degree-two-boundary-actions-and-exact-column-ranks.md). Write kappa_j=lambda_(x_j), nu_j=lambda_(x_j)+lambda_(y_j),
and nu_r=lambda_(y_r) for r!=j. Their connecting classes are xi_j
and eta_r=xi_(x_r)+xi_(y_r), respectively. Let theta_j in Ext^1(E_j,k)
have connecting class chi_j. The high period chi_s acts as t_s, and
xi_(x_s) acts as alpha_s on the simple Ext module; xi_(y_s) acts as
-alpha_s. All exterior actions are RIGHT actions, in the displayed order.

Set

    H_j^2=span{t_s, alpha_s alpha_t : s,t!=j, s<t}.

Every gamma in Ext_A^2(E_j,k), modulo classes whose actions on all
Ext_A^n(k,U_l) vanish, has a unique normal form

    gamma = Z kappa_j + c chi_j kappa_j
             + ell theta_j + sum_(r=1..m) Z_r nu_r,             (1)

where Z,Z_r belong to H_j^2, c is scalar, and ell is a scalar linear
form in alpha_s, s!=j. Each expression means the corresponding simple
Yoneda classes composed before the indicated functional or theta_j.
This is an action quotient, not an equality with every representative
in the extension space.

At the self target U_j, the action is the coefficient operator

    q_x(Z+Z_j)+q_y Z_j+sum_(r!=j) q_r Z_r,                    (2)

where q_x,q_y,q_r are the independent basis of soc^2 U_j/soc U_j
dual to the m+1 top generators. The c and ell terms vanish there.

At a cross target U_l, l!=j, delete its variables and use the fixed
canonical/quotient splitting. The actual action has two parts:

    K part: Z^(l) alpha_j+t_j(c alpha_j+ell^(l)),
    A part: sum_r q_r^cross pi_j^0 Z_r^(l).                  (3)

Here pi_j^0 sets alpha_j=t_j=0, and q_r^cross is the product of
all coefficient variables except r in R/soc R. These are genuine
canonical corrections, even when the effective simple connecting
class vanishes. Formula (3) includes them rather than passing only
to the source-LES quotient.

The detected action quotient has dimension

    (m+1)[Q+binom(Q,2)]+m = m(m^2+1)/2.                    (4)

The full extension space has dimension m(m+1)(7m+5)/6, so its
all-target action-ghost subspace has dimension m(2m^2+6m+1)/3.

## 2. Exhaustiveness and actual-action proof

The source augmentation is onto in every degree. Therefore

    Ext_A^2(E_j,k)
      =ker[Ext_A^3(k,k)->Ext_A^3(U_j,k)].                    (5)

The augmentation kernel as a module over the simple Yoneda algebra
is generated in degrees one and two: by the m+1 connecting top
functionals, and the own high class chi_j. For each Y factor this
follows directly from the source LES of 0->k->Y->k->0: its kernel
is the image of multiplication by eta in every degree. At the free
factor j the positive simple Ext ideal is generated through degree
three by xi_x,xi_y,chi_high.

For the latter low-degree assertion one can use the minimal Tate
resolution with degree-one generators e_x,e_y and degree-two divided
power generators T_low,T_high. Their differentials are

    d e_x=x, d e_y=y,
    d T_low=y e_x,
    d T_high=x^(p-1)e_x-y^(q-1)e_y.

For an explicit check, degree-minus-one comparison derivations can be
chosen with

    theta_x(e_x)=1, theta_x(e_y)=0,
    theta_x(T_low)=-e_y, theta_x(T_high)=-x^(p-2)e_x,
    theta_y(e_x)=0, theta_y(e_y)=1,
    theta_y(T_low)=0, theta_y(T_high)=y^(q-2)e_y.

Their graded anticommutators with d vanish. On the degree-three basis
e_x T_low, e_y T_low, e_x T_high, e_y T_high, the augmented products
xi_x xi_y xi_x and xi_y xi_x xi_y detect the two low coordinates,
with nonzero coefficient -1; chi_high xi_x and chi_high xi_y detect
the two high coordinates. They are independent over every field.
Thus no new generator in degree three is needed.
Tensoring the factorwise augmentation kernels proves the assertion
used in (5).

Consequently every gamma is a sum of degree-two simple classes times
the top functionals and degree-one simple classes times theta_j.
Their actual actions were already determined in the boundary note:
kappa_j is pure quotient alpha_j at cross targets, every nu_r is
canonical q_r pi_j^0, and theta_j is pure quotient t_j. Replace all
simple operators by their effective exterior/period actions. Terms
killed in every target are action ghosts. The remaining terms reduce
exactly to (1), giving (2)--(3).

The period and exterior degree-two coordinates are independent in
each self resolution slot. Hence (2), already on degree-zero input,
detects all Z,Z_r parameters. Once these vanish, a cross target
detects the degree-three polynomials t_j(c alpha_j+ell), and the
union of cross targets detects all their coefficients. This proves
uniqueness and (4). The dimension of (5) is

    binom(2m+2,3)-binom(m+1,3)=m(m+1)(7m+5)/6,

which gives the ghost count.

The m=5 case causes no extra action. Possible odd-step coefficients
epsilon_s in the Y self-resolution are killed by the coefficient q_r:
they either square an already present variable to zero or become
the full socle, which is removed. This is the same exact guard as
in the exhaustive degree-two boundary proof.

## 3. All effective degree-three obstructions are realized

Fix i!=j and consider s_i gamma:E_j->E_i[2]. It acts zero at every
target other than U_i. At U_i its action factors through the coefficient-
top projection from Ext_A^*(E_i,U_i) to Ext_A^*(k,U_i).

The possible quotient actions in (3) are exactly

    (J_j)_3, J_j=(alpha_j,t_j),

inside Gamma_i=Lambda(alpha_s:s!=i) tensor k[t_s:s!=i]. Every
degree-three element of J_j has the form

    alpha_j Z + t_j ell',

where Z is a quadratic exterior/period expression and ell' is linear.
The overlap is the single monomial alpha_j t_j. The normal form realizes
all these expressions. It does NOT realize arbitrary cubics avoiding j
as homogeneous degree-three quotient operators for this fixed source.

The canonical part of the socle action at U_i factors through pi_j^0,
and so has one lower pole order than its quotient part. This observation
is essential for the leading-rank statements that follow.

## 4. A strict ceiling for off-colour socle copies

Assume characteristic two and m>=6. Keep one own-colour map whose
U_i-end is

    xi_i=epsilon L+v,

where epsilon is one free Y coefficient variable, L is a nonzero
scalar period form, and v is a scalar exterior two-form of rank 2r>0
on the Q off-i variables. Put

    kappa=(1-2^(-r))/2, c0=dim U_i, d=c0/2.

The own self-image has leading coefficient d-1+kappa. The coefficient-
top projection of its kernel is EXACTLY im(v), degree by degree:
the matrix [[v,0],[L,v]] gives L z_top=v y_top, and im(v) is
L-saturated over the period ring. Conversely (vh,Lh) realizes every
such top. Removing the coefficient socle creates no extra top classes.

Append any finite number of socle maps s_i gamma whose source colours
j are DIFFERENT from i. Their possible additional leading self rank
is at most

    kappa-2^(-Q).                                           (6)

Indeed localize at the period fraction field. Every degree-three
operator in (J_j)_3 has odd exterior degree: it is linear times a
period or cubic. It kills the full exterior top omega. The element
omega lies in im(v) because v is nonzero. Hence every finite column
has a common nonzero kernel on im(v), even with different source
colours and arbitrary coefficients. The rank of im(v) is
kappa*2^Q, so its column rank is at most kappa*2^Q-1.
Dividing by 2^Q gives (6). Canonical socle corrections are period-torsion
through pi_j^0 and do not contribute to this leading coefficient.

The bound is attained as a leading coefficient. Fix one j!=i and take
the actual socle components with quotient operators

    t_j alpha_s, for every s!=i.

For s=j use chi_j kappa_j in (1), and otherwise use xi_s theta_j.
Their common kernel on im(v) is exactly the exterior top times the
period ring. Thus the strict gap is not merely a loose dimension bound.

Source-factor additions in off-colour outputs have only canonical
self images and hence do not change the leading estimate. If a common
diagram existed while only these off-colour socle components were
added, the required cross-quotient fraction would satisfy

    rho <= 1-2^(-r)-2^(-Q).                                 (7)

A boundary coefficient-linear span of dimension s at a source-target
has fraction 1-2^(-s). Thus (7) forces s<=r-1; every nonzero high
boundary coefficient, which gives fraction one at a third target,
is excluded. For rank four, boundary linear spans remain at most
one-dimensional despite arbitrary off-colour socle copies.

This ceiling is not asserted for additional same-colour socle copies.

## 5. A same-colour socle-period copy escapes the ceiling

Choose s!=i and one of the nonzero coefficient-top functionals nu_r.
On an ADDITIONAL copy of Omega_A^2 E_i, use

    g_i=s_i chi_s nu_r in Ext_A^2(E_i,E_i).                   (8)

It is zero at every cross target, by the all-degree socle-restriction
theorem. At its self target, it is coefficient-top projection followed
by the nonzero coefficient q_r (or q_x+q_y when r=i) and the injective
period t_s. Thus it is injective on the coefficient-top image im(v)
of the original own kernel. Appending this separate output gains ALL
kappa in leading self rank, rather than the bound (6).

More precisely its exact additional source-rank series is

    z^2 H_v(z),

where H_v is the source-rank series of multiplication by v on the
simple exterior/period module. This is the Hilbert series of im(v):
the period t_s is injective and does not change source ranks.
The new own output is kept separate from the original xi_i output;
no unproved rank-additivity claim for a sum in one component is used.

For rank four the attainable required cross fraction therefore rises
to 2kappa=3/4. Two-dimensional boundary linear columns are now allowed
by the leading test. This is an actual mechanism outside the fixed-own-
copy scaffold: a noncentral primary own map is combined with an extra
socle-period own component. The earlier exclusion of columns consisting
entirely of natural operators does not cover this mixture.

## 6. Remaining exact problem

The normal form makes all degree-two socle actions explicit. Off-colour
ones obey a strict odd-exterior ceiling; a same-colour socle-period copy
removes that ceiling by an even period action. Neither statement gives
the common-arrow diagram. The stronger tensor-probe criterion in the linked note excludes the
own-annihilating family, even though an actual rank-two network passes
every original polarized-target rank identity.

No new fixed numerical example is promoted here. The distinction
between same-colour and off-colour socle sources is load-bearing and
must be retained in any use of the bounds.

## Canonical implications

This strengthens boundedness-counterexample:102 with the complete socle-action
quotient. The strict ceiling applies to off-colour socle sources; a separate
own-colour socle-period map supplies the full coefficient-top image.
The [tensor-probe theorem](2026-09-09-135431-a-tensor-probe-forces-surviving-own-colour-actions.md) records the stronger obstruction.
No classical resolution, algebra computation, or data output is claimed.
