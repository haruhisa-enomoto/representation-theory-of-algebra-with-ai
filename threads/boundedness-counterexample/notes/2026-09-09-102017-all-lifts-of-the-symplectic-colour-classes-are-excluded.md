# All lifts of the selected symplectic noncentral class fail the common-arrow test

Date: 2026-09-09T10:20:17+09:00
Agent: /root/boundedness_construction and /root; independent lift/action audit by /root/gsc_n2/tau_orbit_transport_audit
Status: proved/agent; independent mechanism audits passed
Scope: every characteristic-two field, even m>=6, every lift of the
specific classes xi_i below. No classification of all noncentral
degree-two classes or arbitrary even-syzygy maps is asserted.

## 1. A precise noncentral candidate and all of its lifts

Use B=k[x,y]/(xy,x^p-y^q), p=m-2, q=p+1, D=2m-3,
A=B^(tensor m), Y=B/(x-y), U_i=B_i tensor Y_else, E_i=rad U_i,
and C_i=(B/xB)_i tensor (B/yB)_else. Here m=2r+2>=6,
Q=m-1=2r+1, char k=2. Write u_i:E_i->U_i and epsilon_i:U_i->k.

The checked unit degree-one extension of Y is alpha, with comparison
coefficients alternating 1 and x^(p-2)-y^(q-2). The latter vanishes
on Y since p>=4. Thus

    Ext_A^*(U_i,U_i)=U_i tensor Lambda(alpha_s:s!=i)
                              tensor k[t_s:s!=i],

where deg alpha_s=1, deg t_s=2, and t_s is the high-relation period.
This follows from the explicit rank-one resolution and graded Kunneth;
no presentation of the whole simple Ext algebra is assumed here.

Choose for each i an alternating scalar form v_i of rank Q-1 on the
Q alpha variables, whose radical vector has every coordinate nonzero.
For example, take v_i=sum_(s<t,s,t!=i)alpha_s alpha_t. Its alternating
matrix has every off-diagonal entry1. For odd Q its radical is spanned
by the all-ones vector, and every coordinate deletion is nondegenerate.
Choose a_i!=i and put

    L_i=sum_(s!=i)t_s,
    xi_i=y_(a_i)L_i+v_i in Ext_A^2(U_i,U_i).            (1)

Consider every f_i in Ext_A^2(E_i,E_i) satisfying

    u_i[2] f_i=xi_i u_i.                              (2)

Represent f_i by an actual Omega_A^2 E_i->E_i, extended stably by zero
on the other-colour summands of M=P direct-sum direct-sum_i Omega^2 E_i,
with P projective. The assertion is that none of these choices admits
common arrows B_i:M->L with ker B_-i=C_i, coker B_-i=E_i and
pi_i B_i=f_i. No frame, epimorphy, or total-cokernel assumptions enter.

Such lifts do exist: the radical-period term in (1) disappears after
the top map, while the scalar form v_i is obtained by pulling back
the same products of simple degree-one classes xi_(x_s). Hence there
is a commuting square between xi_i on U_i and that simple-end class
on k. The morphism-of-triangles axiom gives a lift satisfying (2).

## 2. Every possible simple-end class and its effective action

Conversely, any f_i satisfying (2), together with xi_i, completes to
a morphism of the triangle E_i->U_i->k->E_i[1]. It therefore induces
some eta_i in Ext_A^2(k,k) with

    eta_i epsilon_i=epsilon_i[2]xi_i.                 (3)

Only its action on Ext_A^*(k,U_l) is needed. The following local
degree-one and degree-two calculation identifies all that freedom.

The first two differentials of the simple resolution over B are

    d_1=(x,y),
    d_2=((y,0),(0,x),(x^(p-1),-y^(q-1))).

The comparison lifting Y->k has columns (1,-1) in degree1 and
(y^(q-2),-x^(p-2),1) in degree2. Hence pullback sends degree-one
coordinates (a,b) to a-b and degree-two coordinates (a,b,c) to c.
A lift of the degree-one coordinate xi_x through P_2->P_1 has columns
(0,1),(0,0),(x^(p-2),0); postcomposition with xi_y gives the first
degree-two basis class. The xi_y lift has columns (0,0),(1,0),
(0,-y^(q-2)); postcomposition with xi_x gives the second basis class.
These identities follow by multiplying the displayed columns by d_1.

The two degree-one classes act on Ext_B^n(k,Y) by the same exterior
operator: isomorphism from even to odd degree and zero from odd to even
degree. Here is the short all-degree rank proof. Let K_x=B/(y,x^2).
The rank-one Y resolution applied to K_x has alternating maps x and0,
so dim Ext_B^n(Y,K_x)=1. Both modules are self-dual, hence the reverse
Ext dimension is1 too. In the source sequence 0->k->K_x->k->0,
the ranks r_n of xi_x satisfy r_n+r_(n-1)=1 and r_(-1)=0; thus they
alternate1,0. The analogous source sequence 0->k->Y->k->0 represents
xi_x+xi_y. Since Ext_B^n(Y,Y) has dimension2, its connecting ranks
are all zero, so xi_y has the same action as xi_x in characteristic2.
It follows that both cross products above act zero. The third
degree-two class is the high period and acts as the period-two
isomorphism. These are also the exact base actions recorded in the
[canonical degree-one colour-complex proof](2026-09-09-080610-exact-colour-ext-complexes-from-second-order-deformations.md).

Thus, in degrees at most2, the effective action on every Y target
factors through the exterior generator alpha_s and the period t_s.
The local kernels of the Y-top pullback act zero. Tensoring shows
that every eta_i satisfying (3) has effective form

    eta_i=v_i+alpha_i w_i+lambda_i t_i,               (4)

where w_i is a scalar linear form in the other alpha variables and
lambda_i is a scalar. Additional classes whose local action is zero
are immaterial. The free target factor l deletes its positive-degree
variables. The free source factor i in U_i deletes all its own
positive-degree variables, which accounts for exactly the freedom
displayed in (4).

For a target l!=i, v_i restricted to the other Q-1 variables is a
nondegenerate symplectic form. Every alpha_i w_i term can be removed
by a shear

    alpha_s -> alpha_s+c_s alpha_i, s!=i,l,

fixing alpha_i and all period variables. Nondegeneracy supplies the
coefficients c_s. This exterior algebra automorphism preserves the
positive-i submodule J_i=(alpha_i,t_i). Hence, when lambda_i=0,
all w_i give exactly the same image Hilbert series on J_i as w_i=0.

The canonical source-LES quotient is J_i with its degree shifted by1:
in source degree n it comprises simple resolution indices of total
degree n+1 and positive i-coordinate. If lambda_i!=0, multiplication
by lambda_i t_i plus the exterior two-form is generically a unit:
the form has square zero and t_i is invertible over the period
fraction field. It is therefore injective already on J_i. Its image
has the full leading rank fraction1.

## 3. Exact self and cross diagonal-block image series

Set

    c_0=D*2^Q, d=c_0/2, d_R=2^Q, C=2^m-1=2d_R-1,
    V(z)=(1-z)^(-Q),
    T(z)=(2z)^r(1+z)/(1-z^2)^Q,
    b_n=binom(n+Q-1,Q-1), a_n=binom(n+Q-2,Q-2).

On Lambda(alpha_s:s!=i), multiplication by v_i has homology
Hilbert series (2z)^r(1+z). Indeed a symplectic pair contributes
the differential 1->alpha beta, with two degree-one homology classes;
tensor the r pairs and the extra radical variable. After adjoining
the periods, its image series is (V-T)/(1+z^2).

The coefficient y_(a_i) is a free square-zero variable in U_i. On
each two-dimensional coefficient block, (1) has the matrix

    [[v_i,0],[L_i,v_i]].

The homology of this matrix is the v_i homology modulo L_i, in the
second coefficient. Since L_i is regular on that polynomial-free
homology, the image series before the global socle quotient is

    [c_0 V-d(1-z^2)T]/(1+z^2).

The image intersection with soc U_i tensor Lambda(alpha)k[t] is
L_i ker v_i+im v_i in its second coefficient. Its source-indexed
series is V-z^2(V-T)/(1+z^2)=(V+z^2 T)/(1+z^2). Consequently the
self image series is exactly

    H_self(z)=[(c_0-1)V-(d+(1-d)z^2)T]/(1+z^2).      (5)

This is independent of the choice of lift: every self Ext class from
E_i to U_i is the restriction of one from U_i, and (2) fixes its
action. The coefficient/exterior algebra on U_i is graded commutative,
so the above multiplication computes that action.

Now fix l!=i. The cross A-module splitting proved in
[the cross Ext decomposition](2026-09-09-094216-cross-ext-module-splitting-and-the-nonlinear-period-obstruction.md)
has canonical first summand

    A_i,l^n=(R/soc R) tensor F_(Q-1)^n,
    R=Y^(tensor m), dim R=2d_R.

Its action is fixed by xi_i. The surviving L_i is nonzero, the
coefficient y_(a_i) remains a free square-zero coefficient, and the
deleted v_i is symplectic on Q-1 variables. Its exterior homology
series is (2z)^r. The same coefficient calculation gives

    H_A(z)=(1-z)[C V-(d_R+(1-d_R)z^2)T]/(1+z^2).     (6)

For lambda_i=0, the quotient action is fixed up to the shear above.
The positive-i index contributes z/(1-z) before the source shift,
and the remaining form acts on the other Q-1 variables. Thus

    H_K(z)=(V-T)/(1+z^2).                            (7)

The generic ratio T/V at z=1 is tau=2^(-r). Therefore the self
image has leading fraction d-1+kappa, where kappa=(1-tau)/2, and
the quotient image has fraction kappa. If lambda_i!=0, its quotient
fraction would instead be1. Comparing common-arrow leading defects
at any target l!=i with that target's self row therefore forces
lambda_i=0 for every row. This eliminates all the remaining freedom
in (4) as far as the image series (7) is concerned.

## 4. Off-diagonal lift terms are too small to repair the next coefficient

The A-module splitting is not required to respect the chosen lift.
In a splitting, its cohomology action has block form

    [[d_A,u],[0,d_K]].

The rank is rank d_A+rank d_K plus the rank induced by u from
ker d_K to coker d_A. The complement is semisimple, so A-linearity
puts u into the socle of the target first summand. Since

    dim soc(R/soc R)=m,

the additional rank in source degree n is between0 and m a_(n+2).
This bound applies to every lift satisfying (2), regardless of the
off-diagonal cohomology map and without assuming that its square is zero.

The source dimensions are e_self(n)=(c_0-1)b_n and
e_cross(n)=b_n+C a_n. Let D_self(n) be the self adjacent-rank defect
and D_base(n) the cross defect calculated from H_A+H_K alone. Direct
substitution of (5)-(7) shows that

    D_self(n)-D_base(n)
      =[d-1-(c_0-3)2^(-r)]a_n+O(n^(Q-3)).           (8)

Here are explicit generating-function details to fix the coefficient.
Put A(z)=c_0-2-C(1-z) and
B(z)=(d-1)(1+z)-d_R-(1-d_R)z^2. The defect-difference series is

    (1-z)/(1+z^2) * [ z A(z)V(z)-(1+z)B(z)T(z) ].

At z=1, A=c_0-2 and B=c_0-3, giving (8). The possible pole of T
at z=-1 has order Q-1; the additional factor1+z lowers its order
in this defect difference to Q-2. It contributes only O(n^(Q-3)),
so no alternating term of the displayed a_n order is omitted. Other
roots from 1+z^2 can contribute at most bounded terms.

The actual cross defect exceeds D_base by at most

    m(a_(n+1)+a_(n+2))=2m a_n+O(n^(Q-3)).

But r>=2 gives

    d-1-(c_0-3)2^(-r) >= (c_0-1)/4 >2m.

At m=6 the left side is287/4, whereas 2m=12. For larger even m
the inequality only strengthens. Thus the self defect is strictly
larger than the actual cross defect for all sufficiently large n.
This contradicts the common-arrow identity, which requires equality
for every n>=3, and proves the claimed all-lifts exclusion.

## 5. Scope and continuation boundary

The chosen classes have honest lifts and pass the first leading-rank
test. The obstruction uses the next coefficient and includes all their
simple-end freedom and all off-diagonal lift ambiguity. It does not
exclude a different degree-two exterior form, a different nonlinear
coefficient term, or arbitrary classes in Ext_A^2(E_i,E_i).

The lift classification, symplectic shear and quotient image series were
independently checked by /root/gsc_n2/tau_orbit_transport_audit. The full
coefficient-matrix homology, socle intersection, next asymptotic coefficient
and pole bounds were independently checked by /root. No finite Ext cutoff
or algebra computation was used.

## Canonical implications

Claim 101 now also excludes every lift of these symplectic noncentral
classes. Their leading-rank compatibility does not extend to the necessary
full common-arrow identities. Arbitrary noncentral classes, other same-colour
multiplicities and cross-colour maps remain outside this theorem. The
simultaneous bimodule realization and Boundedness remain unresolved.
No data output was produced.
