# All natural central degree-two operator maps fail the even-middle realization

Date: 2026-09-09T09:49:21+09:00
Agent: /root/boundedness_construction and /root; independently audited by /root/gsc_n2 and /root/gsc_n2/tau_orbit_transport_audit
Status: proved/agent; independently audited
Scope: every field of characteristic2, m>=5, arbitrary A-coefficients
on the indicated natural degree-two operators, and diagonal maps from
the second-syzygy middle. General extension classes and cross-colour
components remain outside the theorem.

## 1. Strengthened statement

Retain the fixed polarized data

    B=k[x,y]/(xy,x^p-y^q), p=m-2, q=p+1, D=2m-3,
    A=B^(tensor m), Y=B/(x-y),
    U_i=B_i tensor Y_else, E_i=rad U_i,
    C_i=(B/xB)_i tensor (B/yB)_else,
    M=P direct-sum direct-sum_i Omega_A^2 E_i,

where P is projective, m>=5 and char k=2. Let chi_s and psi_s be
the natural cohomology operators for x_s^p-y_s^q and x_s y_s.

For arbitrary coefficients r_(i,s),t_(i,s) in A, set

    theta_i=sum_s r_(i,s)chi_s+sum_s t_(i,s)psi_s.      (1)

Let f_i:M->E_i represent theta_i(E_i) on the i-th summand and be
stably zero on every other summand. Then there is no common-arrow
diagram

    B_i:M->L, ker B_-i=C_i, coker B_-i=E_i,
    pi_i B_i=f_i.                                    (2)

The total-B cokernel and the projectively factoring parts of the maps
are unrestricted. Epimorphy of the f_i and a prescribed frame are not
assumed.

This integrates the radical-coefficient argument and its scalar extension.
The cross A-module splitting used below is proved and independently audited in
[the cross Ext splitting](2026-09-09-094216-cross-ext-module-splitting-and-the-nonlinear-period-obstruction.md),
Sections1-4. The common-arrow identity and exact augmentation dimensions
are in the canonical notes
[proof note](2026-09-09-063852-ext-growth-excludes-projective-and-radical-middles.md),
[proof note](2026-09-09-075724-all-degree-augmentation-vanishing-for-polarized-radicals.md),
and [proof note](2026-09-09-084921-a-three-dimensional-probe-bounds-all-odd-syzygy-middles.md).

The natural-operator construction is David Eisenbud, "Homological algebra
on a complete intersection, with an application to group representations,"
Trans. AMS 260 (1980),35-64, DOI10.1090/S0002-9947-1980-0570778-7.
The construction in Section1, printed pp39-40, and Proposition1.3 with
Corollaries1.4-1.5, printed pp40-41, give degree-two chain maps, homotopy
naturality, well-defined Ext actions and commutation. These were visually
verified against original PDF pages6-7 in the owner's Benson copy;
Section2 of [the all-field linear theorem](2026-09-09-094216-linear-radical-period-maps-cannot-realize-the-even-middle.md) gives
the source path and prepared derivative. The complete-intersection
presentation is a regular sequence after localizing the ambient
polynomial ring at its variable maximal ideal; this does not change A.

The cross splitting is due to /root/boundedness_construction; the
Frobenius parity and derivative arguments were proposed by /root and
independently verified. The scalar extension was derived independently
along these two proof strands. /root/gsc_n2 and its child independently
audited the load-bearing mechanisms.

## 2. Off-colour scalar high-period coefficients are impossible

Put Q=m-1, c_0=D*2^Q, C=2^m-1, and

    b_n=binom(n+Q-1,Q-1), a_n=binom(n+Q-2,Q-2).

For target U_l the exact dimensions are

    dim Ext_A^n(E_l,U_l)=(c_0-1)b_n,
    dim Ext_A^n(E_i,U_l)=b_n+C a_n, i!=l.              (3)

The common-arrow condition requires all defects

    h_i,l(n-1)+h_i,l(n)-dim Ext_A^n(E_i,U_l), n>=3,    (4)

to agree, where h_i,l(n) is the image rank of theta_i on Ext. For
positive n these are exactly the ranks of Ext_A^n(f_i,U_l).

Suppose some r_(i,s), s!=i, has a nonzero scalar residue. On the
self target U_i the operation is multiplication by a period-linear
coefficient in

    (U_i/soc U_i) tensor k[t_s:s!=i].

Its scalar part is a nonzero linear form. Over the fraction field
this is a unit, because the rest is radical in the local coefficient
algebra. The matrix is injective already over the polynomial ring,
whose coefficient module is free. Thus h_i,i(n)=(c_0-1)b_n exactly
and its defect is (c_0-1)b_(n-1). No psi term cancels that scalar part: on Y
its effective coefficient is epsilon when p=3 and zero when p>=4.

For any other row h at the same target U_i, the image rank cannot
exceed the dimension of its source group. Its defect is therefore
at most b_(n-1)+C a_(n-1), by (3). Since c_0-2>C and b_n>=a_n,
this is strictly smaller for every n>=3. Consequently every
off-colour r_(i,s) is radical.

Only the scalar residue lambda_i of r_(i,i) can remain. Write

    theta_i=lambda_i chi_i+theta_i^rad,               (5)

where theta_i^rad has radical coefficients on all chi_s and arbitrary
coefficients on the psi_s. To check their action explicitly, the lifted
Y periodic pair satisfies

    (x-y)(x^(p-1)+y^(q-1))
        =(x^p-y^q)+xy*(y^(q-2)-x^(p-2)).

On U_l this gives psi_s=epsilon_s chi_s for p=3 and s!=l,
and psi_s=0 for p>=4 or s=l. Multiplying by any A-coefficient
preserves the radical-coefficient property. Thus every psi term has
the same effective form as a radical high-period term on all targets.
Let e_i be1 if lambda_i!=0 and0 otherwise.

## 3. The own-colour scalar has an exact cross quotient action

Fix i!=l. The canonical source-LES filtration has first summand

    A_i,l^n=(R/soc R) tensor F_(Q-1)^n,
    R=Y^(tensor m),

and semisimple quotient

    K_i,l^(n+1)=ker[Ext_A^(n+1)(k,U_l)
                         ->Ext_A^(n+1)(U_i,U_l)].

It splits as A-modules, with dim K_i,l^(n+1)=b_n, though not
necessarily as modules for the cohomology operators.

Under Kunneth, Ext_A^*(k,U_l) has one copy of k for each resolution
index in the Q factors other than l. The augmentation kernel K_i,l
is exactly the span of indices with i-coordinate at least1.
Indeed the factor-i augmentation has no target positive cohomology,
while every other surviving factor augmentation is injective.

The operator chi_i shifts that i-coordinate by2 and is an isomorphism
on each one-dimensional factor Ext_B^a(k,Y). One direct verification
is to use its injective socle comparison to Ext_B^a(Y,Y): chi_i is
the period-two identity there, and naturality makes the map on
Ext_B^a(k,Y) nonzero in every degree. Thus chi_i acts injectively
on the canonical quotient K_i,l.

On A_i,l, chi_i acts zero, because the i-th factor of U_i is free.
Every term of theta_i^rad kills a chosen semisimple complement by
the cross splitting: an A-linear operator sends such a complement
into the socle, which its radical coefficient kills. Therefore the
rank is exactly

    h_i,l(n)=e_i b_n+k_i,l(n),                        (6)

where k_i,l(n) is the rank of theta_i^rad on A_i,l^n. When e_i=1,
the quotient map is injective, so its image of dimension b_n is
independent of the image from A_i,l; possible off-diagonal components
cannot change the sum. When e_i=0, the semisimple complement is killed.

The first-summand image has an integer finite Hilbert numerator

    sum k_i,l(n)z^n=P_i,l(z^2)/(1-z)^(Q-1).           (7)

Here is the finite-numerator justification, also used for the self group
in the next section. The coefficient matrix has entries linear in the
degree-two period variables and is identical on each parity basis
summand. Temporarily assign degree1 to those variables. Its image is
a finitely generated graded submodule of a finite free polynomial
module. Its Hilbert numerator is an integer polynomial divisible by
w, because the image begins in degree1. Removing that factor shifts
back to source degree. The Q-1 parity variables contribute (1+z)^(Q-1),
which cancels that factor in (1-z^2)^(Q-1), proving (7). The identical
argument with Q variables proves the self formula (8).

For completeness, the generic coefficient rank r_i,l=P_i,l(1) is
either zero or odd. Over the fraction field of the period ring, the
matrix is multiplication by v in rad R on R/soc R. Let lambda:R->k
extract the socle coefficient. If v is nonzero and nonsocle, perfectness
of the Frobenius pairing and ann(rad R)=soc R give u in rad R with
lambda(uv)!=0. When lambda(v)!=0, rescale u so that v'=(1+u)v has
lambda(v')=0; otherwise take v'=v. Unit multiplication preserves rank.
Every x in R satisfies x^2=scalar(x)^2 in characteristic2. Therefore
the pairing (x,y)|->lambda(v'xy) is alternating and has even rank,
equal to the rank of multiplication by v'. Every nonzero ideal of R
contains its one-dimensional socle, so the induced rank on R/soc R
is one smaller, hence odd. If v is zero or socle, the induced map is
zero. This argument works over the indicated fraction field too.

Zero generic rank means the entire polynomial matrix is zero over
its integral-domain coefficient ring, so all k_i,l(n) vanish exactly.

## 4. The common scalar flag and mod-four comparison

The own operator chi_l vanishes on the self target U_l. Thus, as
before, for an integer polynomial P_l,

    sum h_l,l(n)z^n=P_l(z^2)/(1-z)^Q,
    h_l,l(n)=P_l(1)b_n-2P_l'(1)a_n+O(n^(Q-3)).        (8)

Equation (6) shows that the leading b_n coefficient of the cross
defect is 2e_i-1. For any two rows i,h choose a third target l;
equality of their defects forces e_i=e_h. Such a target exists
because m>=5. Hence all flags equal a common e in {0,1}.

Comparing the self leading coefficient with the cross coefficient
now gives

    P_l(1)=c_0/2-1+e.                                (9)

The self next coefficient is -P_l(1)-4P_l'(1), congruent to1-e
modulo4. By (6)-(7), the cross next coefficient is

    2r_i,l-C-e,

which is congruent to2r_i,l+1-e modulo4. Equality forces r_i,l
even. Its zero-or-odd alternative gives r_i,l=0 for every i!=l.
Therefore (6) simplifies to the exact formula

    h_i,l(n)=e b_n for every i!=l.                    (10)

## 5. The same even-numerator contradiction finishes both flags

Fix a target l. Equations (3)-(4) and (10) require

    h_l,l(n-1)+h_l,l(n)
        =(c_0-2+2e)b_n-(C+e)a_n, n>=3.              (11)

The required polynomial lemma is as follows:
if Q>=4, H(z)=P(z^2)/(1-z)^Q with P a polynomial, and its
coefficients satisfy h_(n-1)+h_n=A b_n-B a_n for every n>=3,
then A=2B. Indeed the low-degree error has degree at most2, so

    (1+z)P(z^2)=A-B+Bz+V(z)(1-z)^Q, deg V<=2.

The even polynomial G=(1-z^2)P(z^2) has degree at most Q+3.
Its third derivative has zeros at1 and-1 of multiplicity at least
Q-2, and a zero at0 because it is odd. These exceed its degree
bound Q when Q>=4. Therefore G is quadratic, P is constant,
and the linear terms force A-B=B. The derivatives are taken over
Q on dimension polynomials, not over the original field.

Apply this to (11). It gives

    c_0-2+2e=2(C+e), hence c_0-2=2C.

With c_0=D*2^Q and C=2^(Q+1)-1 this means D=4, contradicting
D=2m-3>=7. The contradiction handles both scalar flags and proves
the strengthened theorem.

## 6. Exact boundary

All A-linear combinations of the specified natural degree-two
operators are excluded, with arbitrary coefficients and projective
stabilization. This includes the radical, linear, and nonlinear
period families considered earlier, in characteristic2.

The result does not assert that every degree-two extension class of
E_i is such an operator combination. Noncentral classes, maps from
other-colour summands, and general even-syzygy middles remain open
within this construction. No full classical conjecture is resolved
by this exclusion.

The source-indexed ranks at n=0 are the cohomology-operator ranks;
they are not assertions about unstable Hom into a second syzygy.
Every actual common-arrow identity used above has n>=3, so its
ranks occur in positive degrees where dimension shifting is exact.

The complete proof, including the arbitrary-coefficient extension, was
independently checked by /root/gsc_n2. Its child separately checked the
own-colour quotient injection and polynomial contradiction. No algebra
computation or data output was used.

## Canonical implications

Claim 101 excludes every diagonal second-syzygy map arising from an
A-linear combination of these natural degree-two operators in
characteristic two. The companion linear theorem also applies outside
characteristic two. Noncentral extensions and cross-colour maps remain
outside this obstruction. The simultaneous bimodule realization,
Boundedness and the classical campaign goal remain unresolved.
