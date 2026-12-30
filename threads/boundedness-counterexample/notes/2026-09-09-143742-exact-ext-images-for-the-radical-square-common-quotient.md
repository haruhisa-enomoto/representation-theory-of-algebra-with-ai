# The length-m-plus-one common quotient has exact tensor Ext images

Date: 2026-09-09T14:37:42+09:00
Agent: /root/boundedness_construction, with /root; finalized by /root
Status: proved/agent; the Ext dimensions and exact augmentation images
independently audited by /root/gsc_n2/tau_orbit_transport_audit
Scope: finite right modules over every field, m>=5. Exact common-quotient data;
the common-arrow half and its transgression remain unconstructed.

## 1. A different quotient half

Set p=m-2, q=p+1, D=2m-3 and

    B=k[x,y]/(xy,x^p-y^q), A=B^(tensor m), Y=B/(x-y),
    R=Y^(tensor m), Q=R/(rad R)^2.

The common quotient Q has dimension m+1. Retain the polarized modules
U_i=B_i tensor Y_else and C_i=(B/xB)_i tensor (B/yB)_else, but replace
their previous radical kernels by

    E'_i=ker(U_i->R->Q)
        =(x_i-y_i)U_i+(rad U_i)^2.                    (1)

In particular E'_i is not rad U_i; its quotient inside rad U_i is k^m.
The fibre product

    L_1={(z_i) in direct-sum_i U_i : their images in Q agree}

realizes the quotient half, with disjoint coordinate kernels E'_i,
P=0, residual quotient Q, and
L_1/(direct-sum_(j!=i) E'_j)=U_i. This follows from the general fibre
product construction already recorded in the canonical note
[the common-quotient construction](2026-09-09-055019-polarized-quotients-and-the-common-middle-obstruction.md).
No maps B_i or common middle are asserted by this quotient construction.

The dimension of E'_i is D*2^(m-1)-(m+1). It contains the simple socle
of U_i and therefore has that same socle, so it is indecomposable.
The element x_i^2 acts nontrivially on x_i-y_i in E'_i, including
p=3, whereas x_h^2 acts zero for h!=i. Thus these kernels are pairwise
nonisomorphic.

For clarity, reserve r=m-1 for the number of nonfree tensor factors and
write

    V_s(z)=(1-z)^(-s), P_s(z)=(1-z^2)^(-s),
    b_n=[z^n]V_r, p_n=[z^n]P_r.

## 2. The required old probes have infinite tails

Let Z=B/(x+y^(q-1)) and W_i=B_i tensor Z_else. The exact-zero-divisor
resolutions and source comparison maps from the
[polarized probe calculation](2026-09-09-052130-even-periodic-pairings-and-nrs-realization-obstructions.md) give
dim Ext_B^n(k,Z)=1 in every degree. The simple class
eta=xi_x+xi_y acts as an isomorphism in every local degree: xi_x is
the even-to-odd map and xi_y the odd-to-even map, up to a nonzero sign.

The radical sequence of the new quotient is

    0->k^m->Q->k->0,                                 (2)

whose m connecting components are eta_s=xi_(x_s)+xi_(y_s).
On Ext_A^*(k,W_i), eta_i is zero because the i-th target is injective.
Every other eta_s shifts its local index isomorphically. Hence the
connecting row

    Ext_A^n(k,W_i)^m -> Ext_A^(n+1)(k,W_i)

is onto for every n>=0. Indeed every positive-degree tensor coordinate
has a positive index in some nonfree factor and can be obtained using
that one summand of the row. Tensor signs do not affect surjectivity.

The LES of (2) consequently gives

    dim Ext_A^n(Q,W_i)=m b_n-b_(n+1)>0, n>=1,
    dim Hom_A(Q,W_i)=2.                              (3)

The positivity follows also from
m-b_(n+1)/b_n=(r n+1)/(n+1)>0. Thus Q supplies infinite positive
Ext tails against EVERY old obstruction probe W_i. Unlike the earlier
choice Q=R, this quotient is not rejected by that necessary residual-
tail condition.

Every U_h has zero positive Ext into W_i: its Y-to-Z factors have
alternating maps which are a unit multiple of y and y^(q-1), an exact
positive complex; the remaining B factors are projective or injective.
Thus, for every h and n>=1,

    Ext_A^n(E'_h,W_i)=Ext_A^(n+1)(Q,W_i),
    dim Ext_A^n(E'_h,W_i)=m b_(n+1)-b_(n+2).

## 3. Exact Ext of Q at the new tensor probes

Put N=B/(x-y^2), T_i=B_i tensor N_else. Use the checked rank-one
N resolution and local source maps from the
[three-dimensional probe calculation](2026-09-09-084921-a-three-dimensional-probe-bounds-all-odd-syzygy-middles.md). On Ext_B^*(k,N), eta acts as
the exterior parity map: even-to-odd is an isomorphism, odd-to-even
is zero. Hence

    Ext_A^*(k,T_i)=Lambda(alpha_s:s!=i) tensor k[t_s:s!=i]

as a module for these effective exterior and high-period operations.
Its Hilbert series is V_r. The image of the connecting row in (2)
is exactly the positive-exterior part in degree n+1; its dimension is
b_(n+1)-p_(n+1). The cokernel in degree n has dimension p_n.

Thus, for ALL n>=0,

    g_n:=dim Ext_A^n(Q,T_i)
       =m b_n-b_(n+1)+p_n+p_(n+1).                  (4)

For n=0 this is 2, since b_1=r and p_1=0. Equivalently its generating
series is

    G(z)=m V_r(z)+P_r(z)+(P_r(z)-V_r(z))/z.          (5)

The last expression has no negative power. Its coefficient at the
real pole (1-z)^(-r) at 1 is r+2^(1-r). In particular these probes
also see infinite tails, with the same pole order as the simple module
but a substantially larger coefficient.

## 4. Exact augmentation images by symmetric duality

The ranks of Ext_A^n(Q,T_i)->Ext_A^n(U_h,T_i), induced by U_h->Q,
are as follows:

    A_i(z)=(2+r z)P_r(z),                            (6)
    A_h(z)=(2+(r-1)z)P_(r-1)(z), h!=i.              (7)

Here each generating series records the rank in source degree n.
These are actual image ranks, including degree zero.

To prove them, use symmetric duality. R is a Frobenius quotient module
and DQ identifies with

    soc^2 R=span{coefficient monomials of degree at least m-1}.

Also DT_i is isomorphic to T_i. The map Q<-R dualizes to the actual
coefficient inclusion soc^2 R->R. Resolve T_i by its tensor product
resolution. At a nonfree factor,

    Hom_B(P_N,Y): Y --epsilon--> Y --0--> Y --epsilon--> ... .

Choose the strict vector-space chain projection onto cohomology which
selects epsilon in even degree and 1 in odd degree. It kills the
contractible pairs 1_even->epsilon_odd. Tensor these projections and
use identity on the free i-th coefficient Y_i. The resulting projection
computes cohomology and only selects already present coefficient
monomials; it never lowers their radical degree.

Consequently an arbitrary total cycle with coefficients in soc^2 R
can hit only the following canonical cohomology representatives:

* all nonfree indices even, with either coefficient1 or epsilon_i;
* exactly one nonfree index odd, with coefficient epsilon_i only.

Every such representative is itself a cycle with coefficients in
soc^2 R, so the containment is an equality. This proves the image
series (2+r z)P_r for the inclusion into R. It also excludes hidden
contributions from sums of different tensor components.

The dual of U_i->R is the factor-i inclusion Y_i->B_i with image
ann(x_i-y_i), taking 1 to x_i^(p-1)+y_i^(q-1) and epsilon_i to the
socle. Since the source factor of T_i there is free, this is injective
on the indicated cohomology. This gives (6).

For h!=i the analogous inclusion is at factor h. Its target B_h is
injective, so every positive h-index dies on cohomology. At h-index 0
the socle coefficient maps nontrivially to soc B_h. Thus one keeps
exactly the preceding sectors with h-index 0: this removes one period
variable and one possible odd index, proving (7).

## 5. The new kernels have explicit probe dimensions

Let a_h(n) be the coefficient of A_h(z). Kunneth gives

    dim Ext_A^n(U_i,T_i)=D b_n,
    dim Ext_A^n(U_h,T_i)=6[z^n]V_(r-1), h!=i.

The LES of 0->E'_h->U_h->Q->0 now gives exact dimensions in every
degree:

    dim Ext_A^n(E'_h,T_i)
       =dim Ext_A^n(U_h,T_i)-a_h(n)+g_(n+1)-a_h(n+1). (8)

Since g_0=a_h(0)=2, the generating series can be written without a
low-degree correction:

    H_(E'_i,T_i)=D V_r-A_i+(G-A_i)/z,
    H_(E'_h,T_i)=6 V_(r-1)-A_h+(G-A_h)/z, h!=i.      (9)

Their coefficients at the real pole (1-z)^(-r) are respectively

    D+r-(r+1)2^(1-r),  and  r+2^(1-r).              (10)

Both source Ext growth and the augmentation image have changed from
the Q=k case. In particular the old radical-module map decomposition
and its rank-one simple quotient cannot be reused for E'_h. Equations
(4), (6)--(9) supply exact input and quotient sizes for an investigation
of the new common-arrow half.

The first required discriminator is therefore passed: the residual Q
has all necessary infinite tails, and the quotient half exists. The
actual common middle, omitted kernels C_h, maps and transgression basis
remain open. No counterexample or full realization is claimed.

## Canonical implications

This establishes the exact quotient and tensor-image part of
`boundedness-counterexample:104`. The [odd-middle theorem](2026-09-09-143742-odd-syzygy-exclusion-and-colourwise-multiplicity.md)
gives the additional colourwise multiplicity obstruction. The common
middle, omitted kernels and actual transgression basis remain open.
All assertions here are mathematical proofs; no algebra computation or
data output is used.
