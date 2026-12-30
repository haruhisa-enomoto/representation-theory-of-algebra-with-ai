# A balanced socle-boundary network fails the exact rank identity

Date: 2026-09-09T12:18:35+09:00
Agent: /root, with /root/boundedness_construction; independent audits by /root/gsc_n2 and /root/gsc_n2/tau_orbit_transport_audit
Status: proved/agent
/root/gsc_n2/tau_orbit_transport_audit independently audited Sections 4--6
Scope: characteristic two, m>=6. One explicit network of actual degree-two
maps between colours. Its leading Ext-rank defects agree at every original
target U_l, but its exact adjacent-rank identities do not. No assertion
about arbitrary cross-colour maps or common-middle realizations is made.

Independent record: `balanced-network-exterior-and-pole-independent-audit.md`.

## 1. The actual map family

Use the fixed polarized data

    B=k[x,y]/(xy,x^p-y^q), p=m-2, q=p+1,
    A=B^(tensor m), Y=B/(x-y),
    U_i=B_i tensor Y_else, E_i=rad U_i,
    u_i:E_i->U_i, epsilon_i:U_i->k,
    s_i:k->E_i, delta_i:k->E_i[1],
    Q=m-1, c0=(2m-3)2^Q, c_half=c0/2,
    d_R=2^Q, C=2d_R-1,
    V(z)=(1-z)^(-Q), tau(z)=2z/(1+z)^2.

The maps s_i and delta_i are the socle inclusion and the connecting map
of 0->E_i->U_i->k->0. Let lambda_j:E_j->k pick x_j on its top and
kill y_j and the other top generators. Let xi_s denote the simple
degree-one x-coordinate class, and let chi_s denote the high-relation
degree-two period. On a Y target these act as alpha_s and t_s, respectively.

For every row i choose four distinct indices a,b,c,d other than i, and
choose e outside {i,a,b,c,d}. Such an e exists because m>=6. The choices
may vary freely between rows. Set

    v_i=alpha_a alpha_b+alpha_c alpha_d,
    L_i=sum_(s!=i) t_s,
    xi_i=y_e L_i+v_i in Ext_A^2(U_i,U_i).

Choose an own-colour class phi_i in Ext_A^2(E_i,E_i) completing the
commuting augmentation square with U_i-end xi_i and simple end

    eta_i=v_i.

This completion exists: the radical coefficient y_e disappears under
augmentation, and the scalar exterior products pull back from the
displayed simple degree-one products. We select this compatible simple
end; the statement does not quantify over other simple-end choices.

Define the off-colour components, all of degree two, by

    f_(i,a)=s_i chi_a lambda_a + delta_i xi_c lambda_a,
    f_(i,b)=delta_i xi_c lambda_b,
    f_(i,c)=delta_i xi_a lambda_c,
    f_(i,j)=0 for the remaining j!=i,
    f_(i,i)=phi_i.                                      (1)

Composition includes the indicated derived shifts. Equivalently choose
actual syzygy representatives on M=direct-sum_j Omega_A^2 E_j and any
projective stabilization. The socle and boundary terms at source a
are in the SAME component; their target selectivity below is what makes
the rank calculation separate them. This is an actual class family,
not a prescribed table of numerical ranks.

## 2. The exact action needed here

The preceding note
[the cross-colour action theorem](2026-09-09-120822-socle-maps-realize-every-cross-colour-lifting-obstruction.md) proves

    s_i^*:Ext^n(E_i,U_l)->Ext^n(k,U_l)
       is zero for l!=i and the coefficient-top quotient for l=i.

The self source-LES boundary delta_i^* is zero on Ext^n(E_i,U_i).
At l!=i it projects onto the canonical quotient

    K_(i,l)^(n+1) subset Ext^(n+1)(k,U_l),

which consists of the tensor resolution indices with positive i-index.
The fixed decomposition is

    Ext^n(E_i,U_l)=A_(i,l)^n direct-sum K_(i,l)^(n+1),
    A_(i,l)^n=(Y^(tensor m)/soc) tensor F_(Q-1)^n.

Every own-colour class preserves this splitting. This is the actual-map
theorem in
[the invariant cross-Ext splitting](2026-09-09-113436-every-own-colour-extension-preserves-the-cross-ext-splitting.md).

For lambda_j, at the target U_j its pullback is injective in every
degree. Indeed s_j lambda_j extends to multiplication on U_j by

    x_j^(p-1) product_(s!=j) y_s.

The induced multiplication on U_j/soc U_j has rank one in every
resolution slot, and s_j^* is onto in that slot. At another target U_l,
lambda_j^* is exactly the even-j-index map into the source-LES quotient:
it is represented by alpha_j, and every nonzero image is detected there.
The local proof projects E_j to rad B_j and uses the connecting
class xi_x of its top functional. Its odd-index action is zero already
locally. Thus these statements control the actual maps, not only their
images on an associated graded object.

Consequently, on a cross target different from a,b,c the boundary
components in (1) are exactly the quotient column

    alpha_a alpha_c, alpha_b alpha_c, alpha_a alpha_c.

They vanish on the canonical A summand. At a target equal to their
source colour, the corresponding lambda pullback instead remains
injective; thus a boundary with simple factor xi_s supplies the single
exterior operator alpha_s there. At a target s the factor xi_s acts zero
because that target has the free B_s factor.

## 3. All leading defects agree

By a leading coefficient we mean the coefficient of the pole
(1-z)^(-Q) at z=1. This usage does not assume pointwise asymptotic ranks
when another root of unity can contribute a pole.

The pure own-colour self image has leading coefficient c_half-1+3/8.
The added socle component increases it by 1/8, as the exact calculation
in Section 4 proves. Therefore the full self image has leading
coefficient c_half-1/2. Since the self Ext source has coefficient c0-1,
its adjacent-rank defect has leading coefficient zero.

For a cross target l, the canonical A summand has one lower pole order.
The quotient source has coefficient one. Its joint image has coefficient
1/2 in every case:

* Outside {i,a,b,c,d}, the column is (ab+cd,ac,bc), of rank 8 on the
  16-dimensional exterior algebra on a,b,c,d.
* At l=a or b, the boundary at that source gives the linear operator c.
  All surviving quadratic operators are multiples of c, so the joint
  rank fraction is 1/2.
* At l=c, the corresponding boundary gives the linear operator a, and
  all remaining operators are multiples of a.
* At l=d, the column is (ab,ac,bc), of rank 4 on the exterior algebra
  on a,b,c, hence again fraction 1/2.

Every cross adjacent-rank defect therefore also has leading coefficient
zero. This calculation works independently in each row; no compatibility
between the choices of four indices in different rows is needed.

## 4. Exact self correction and the socle-quotient guard

Let v=ab+cd and abbreviate the independent coefficient variable y_e by
epsilon. Write U_i=W direct-sum epsilon W, with dim W=c_half and
soc U_i=epsilon soc W. Before quotienting the socle, the own map is

    [[v,0],[L_i,v]].

The coefficient-top projection of its kernel on U_i/soc U_i is exactly
im(v), in every source degree. Indeed the epsilon-coordinate kernel
equation, after taking coefficient top, is

    L_i z_top=v y_top.

The subspace im(v) is a scalar exterior subspace tensored with the
polynomial period ring. Its quotient is polynomial-free, so im(v) is
L_i-saturated. Hence z_top lies in im(v). Conversely any z_top=vh is
attained by the source pair (vh,L_i h): its image is already zero before
passing to the socle quotient. The removed socle has zero coefficient
top and changes none of this argument.

The added socle component acts on that kernel by chi_a alpha_a.
The period chi_a is injective and does not change its source-degree rank.
On im(v), the alpha_a image consists of the two exterior monomials

    a c d and a b c d.

Their preimages in im(v) have degrees two and three, respectively.
Thus the EXACT additional self rank series is

    S(z)=z^2/(1+z)^3 V(z).                            (2)

This is not merely a generic coefficient calculation. It includes the
source grading, the socle quotient, and the common kernel with the own
component. The boundary term in the same source-a component is zero
at the self target, so it cannot change this calculation.

## 5. Exact quotient ranks at an outside target

Fix any row i and choose l outside {i,a,b,c,d}; such an l exists.
It may equal e. The surviving period form L_i is nonzero, even after
deleting l, and the coefficient variable y_e still acts as a free Y
variable in the canonical cross coefficient module.

On the exterior algebra on a,b,c,d the source-rank Hilbert polynomials
are

    rank(v):             1+4z+z^2,
    rank(v,ac,bc):       1+4z+3z^2.                  (3)

In degree zero both ranks are one; in degree one both are four. In
degree two the pure form is one functional, whereas the three
functionals from v,ac,bc are independent. All source degrees at least
three are killed. Periods and the other exterior factors are free.
The positive i-index factor in K_(i,l), shifted down by one, is also
free and independent of a,b,c,d. Hence the exact quotient rank series
of the full column and of its original own component are

    H_K^new=(1+4z+3z^2)/(1+z)^4 V,
    H_K^old=(1+4z+z^2)/(1+z)^4 V.

The boundary correction is therefore

    B(z)=2z^2/(1+z)^4 V(z).                         (4)

There is no unidentified interaction with the canonical summand:
the own component is diagonal in the fixed splitting, the boundary
components factor through K, and at this outside target all of their
nonzero images are detected by their respective source-LES quotients.
The socle part in (1) is zero at this target.

## 6. The next coefficient is incompatible

Let H_l,self be the image series of row l at U_l and H_i,l that of
row i at U_l. The common-arrow identity requires

    Delta(z)=(1+z)(H_l,self-H_i,l)
             -[(c0-1)V-(C(1-z)+1)V]

to be a polynomial of degree at most two: its coefficients vanish in
every degree n>=3. These are ranks indexed by the Yoneda source degree;
in positive degrees they agree with the actual syzygy-map Ext ranks.

Before the added cross components, both the self form and the
outside-deleted form have rank four. The exact coefficient computation
in Section 5 of
[the scalar quadratic calculation](2026-09-09-113728-all-scalar-quadratic-colour-classes-are-excluded.md)
gives for the coefficient of (1-z)^(-(Q-1)) in the old Delta

    c_half-1-(c0-3)/4 = c0/4-1/4.                        (5)

All row-self corrections have the same series (2), regardless of their
four labels. At our outside target the row-i cross correction is (4).
Thus the change to Delta is exactly

    (1+z)(S-B)=-z^2(1-z)/(1+z)^3 V.

Its coefficient at that pole is -1/8. The new Delta therefore has
the NONZERO coefficient

    c0/4-3/8                                        (6)

at the pole of order Q-1. Since Q>=5, Delta cannot be a polynomial
of degree at most two. The actual network (1) cannot be realized by
common arrows with omitted kernels C_i and cokernels E_i, even though
every leading defect test passes. No assumption on the total cokernel,
epimorphy, a chosen frame, or projective stabilization was used.

## 7. Arbitrary source-factor perturbations do not repair the network

The same contradiction holds after changing ANY existing off-colour
component in (1) by an arbitrary source-factor term

    t_(i,j) u_j, t_(i,j) in Ext_A^2(U_j,E_i), i!=j.

The own component is kept fixed. Such source-factor terms act zero
at every target U_l with l!=i, by Section 7 of
[the cross-colour action theorem](2026-09-09-120822-socle-maps-realize-every-cross-colour-lifting-obstruction.md).
Thus every cross image rank in the above computation is unchanged.

At the self target U_i, each new source-factor image lies in the
canonical A_(j,i) summand of its output. The original socle component
in output a is detected injectively in K_(a,i). Projecting the modified
column onto its unchanged own output and this K_(a,i) component
therefore recovers the whole original self action. The original
boundary components are zero at the self target. Consequently the
self rank can only increase, in each source degree:

    H_i,self^new=H_i,self^old+R_i(z),
    every coefficient of R_i(z) is nonnegative.     (7)

This is a projection argument even when a new source-factor term is
added in the SAME component as the old socle term. It does not assume
rank additivity of those terms.

At our outside target U_l the modified exact defect is therefore

    Delta_new=Delta_old+(1+z)R_l(z).

The old defect tends to positive infinity as real z increases to 1,
by (6), and the added series is nonnegative there. The relevant
series converge for 0<=z<1: all these ranks are bounded by the known
polynomial-growth Ext dimensions of the fixed sources. Thus the
new defect cannot be a polynomial of degree at most two. This proof
does not require pointwise asymptotic ranks or a bound on the
possible new leading coefficient.

## 8. Remaining scope

This is a combined nonliftable/source-zero map family, with both types
in one cross-colour component. It goes beyond appending socle maps to
the previously closed natural own-colour systems. Its failure occurs
in the exact next coefficient, not at the leading rank.

Every cross-colour class splits into a source-factor part, a socle-factor
part, and a boundary part. Source-factor perturbations alone cannot
repair this network, as Section 7 proves. Other choices of its boundary
and socle parts, other own-colour classes, different networks, multiple
copies, and arbitrary common middles remain outside this result.

## Canonical implications

This is an actual combined cross-colour family beyond pure socle
augmentation of natural operators. It satisfies every original target's
leading rank identity but fails the next coefficient. Arbitrary
source-factor perturbations of its off-colour components cannot repair
it, even when added in the same component. Other boundary and socle
choices, own-colour classes and middle types remain available.
This construction obstruction does not resolve Boundedness.
No algebra computation or data output was used.
