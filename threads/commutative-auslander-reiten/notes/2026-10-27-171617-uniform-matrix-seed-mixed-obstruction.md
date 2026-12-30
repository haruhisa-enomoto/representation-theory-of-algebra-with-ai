# Mixed coefficients for arbitrary C3/C9 matrix seeds

Date: 2026-10-27 17:16:17 JST
Agent: /root and /root/canonical_engineering; recorded by /root.
Status: proved/agent, with a finite native calibration.
No independent audit or owner check.

Constructing provenance: `/root/canonical_engineering` derived the fiber normal
form, the small native fiber calculation, and the mixed cochain counts below.
Root supplied the general symbolic bound independently as new construction
work and identified the all-matrix complete-resolution upgrade.
`/root/dg_realization` supplied the exact matrix complexes and cross tensor
comparison. `/root/structural_route` supplied the polynomial coefficient lift,
the square-zero first Bocksteins, and the earlier filtered-Ext method.

## 1. Statement and scope

Work over a characteristic-zero field k. Let R_A be the recorded nonsplit
A-direction ring over D=k[epsilon]/epsilon², at JS parameter 2. Let B=B8 at
parameter 2, epsilon mapping to v_B, and R=R_A tensor_D B. Thus R has dimension
96 over k. Fix arbitrary J,K in Mat_r(k), r>=1. Let E be the R_A module with
presentation

    [[u I+t J, w I],
     [z I,     v I+t K]].

The companion proof [the all-matrix normal form](2026-10-27-171617-all-matrix-seeds-and-fiber-ext.md) shows that this construction
has a complete resolution for every matrix pair, without a nilpotence or
genericity restriction. E is D-free of rank 12r and has k-dimension 24r.
Put A_E=E tensor_D B and V_E=E tensor_D L; both have dimension 96r.

Let p,q>=0 with p+q>0. Give the free coefficient generators of A_E degree
-theta, keep those of V_E in degree zero, and choose rational 0<theta<1.
For every strictly positive filtered algebra/module pair whose associated
graded pair is

    (R, A_E^p direct_sum V_E^q),

there are at least

    [44x+2d-3(a+b)]p² + [48x-4d]pq + [228x-d]q² + 1  (1)

first self-extensions, where x=r², d is the common centralizer dimension of
J,K, and a,b are the first two scalar Bockstein ranks defined in Section 2.
In particular there are at least

    r²(19p²+44pq+227q²)+1.                            (2)

The conclusion allows simultaneous filtered ring changes and arbitrarily
many strictly positive corrections. It does not cover an arbitrary module
having no such filtration or a further nonpositive change of leading data.
It is an obstruction to this whole engineered family, not a general ARC
resolution.

## 2. The minimal D-complex and why its rank inequalities hold

Set C=Hom_(R_A)(P_E,E), using the displayed linear complete resolution in
nonnegative degrees. Because E is D-free, every term of C is finite free
as a D module. Reduction modulo epsilon is the fiber Hom complex. Homogeneous
unit cancellation therefore gives a minimal graded free D complex with

    Cmin^0 = D[0]^d + D[1]^(12x) + D[2]^(4x),
    Cmin^1 = D[0]^(8x+d),
    Cmin^n = D[1-n]^(8x), n>=2.                      (3)

D[j] denotes a generator in internal degree j. The generator counts are the
symbolically proved fiber Ext profile in [the all-matrix normal form](2026-10-27-171617-all-matrix-seeds-and-fiber-ext.md), not an
extrapolation of the r=2 calculation.

The degree-zero D[0]^d and D[2]^(4x) summands have zero differential and split
off as complexes. Write Cmid for the remaining complex. Its first three
ranks are 12x, N=8x+d, 8x, in internal degrees 1,0,-1. Its differentials
are epsilon*T_i. Put

    a=rank T_0, b=rank T_1, c=rank T_2.

The [polynomial R_A/module lift](2026-10-27-171617-polynomial-matrix-lifts-and-bocksteins.md) exists over every k[epsilon]/epsilon^N.
Over the cube of the parameter, minimal-complex products force
T_(i+1)T_i=0. Consequently

    a+b<=8x+d, b+c<=8x, and 1<=d<=x.                 (4)

This argument, attributed to the structural agent and extended to all matrix
pairs by the normal form, is essential. The rank inequalities are not inferred
from dimensions of dual-number cohomology alone.

The first three cohomology Hilbert series of C are

    H_C^0 = d+(d+12x-a)t+16x t²+4x t³,
    H_C^1 = (8x+d-b)+(8x+d-a)t,
    H_C^2 = (8x-c)t^-1+(8x-b).                       (5)

For example, in degree one the lower-weight cycles are ker T_1 and the
upper-weight quotient is coker T_0. The other formulas follow in the same
way. No assumption of multiplicative formality is made.

## 3. The coefficient Hom complex

Let T=Hom_B(Q_L,L), with the known rank-two linear resolution of L. In every
cohomological degree j its top and radical have dimensions 4 and 12, in
internal degrees -j and 1-j. The differential kills the radical. Its rank
on the top is 3 at j=0, and 4 at every j>=1. Multiplication by v_B is
injective on the four-dimensional top and kills the radical. The kernel
of the first coefficient differential on the top is the one-dimensional
scalar endomorphism space, on which v_B is nonzero.

These are the recorded coefficient-module facts: End_B(L)=1+12t,
Ext_B^1(L,L)=9, Ext_B^n(L,L)=8t^(1-n) for n>=2, and the explicit v_B action.
They also follow immediately from the linear coefficient resolution and
its recorded top ranks.

The additive tensor comparison is

    RHom_R(V_E,V_E) = C tensor_D T.                  (6)

The equality denotes the recorded chain-homotopy model, not a claim about
its Yoneda multiplication. The total tensor resolution is valid because
E is D-free. In each total degree there are finitely many terms.

For cross terms, the positive coefficient Ext groups vanish and the
comparison reduces to C tensor_D L or C tensor_D Hom_B(L,B). Their graded
D-module structures are

    L = D[0]^2 + k[1]^4,
    Hom_B(L,B) = D[1]^2 + k[2]^4.                    (7)

Also B=D[0]+D[1]^3 as a graded D module. Thus the A_E self terms are (5)
multiplied by 1+3t, and the forward cross terms are twice (5) plus 4t times
the corresponding fiber cohomology. Reverse cross terms are their degree-one
shifts. This comparison for the reverse direction uses the bounded-below
quasi-isomorphism Hom_B(L,B) to RHom_B(L,B); tensoring with the termwise
D-free bounded-below C preserves it by the first-quadrant filtration.

## 4. Counting the V_E terms without constructing a large module

Write r0=12x, r1=8x+d, r2=8x for the first three ranks of Cmid.
In total degree n=1 or 2, Cmid tensor T has only two internal weights,
1-n and 2-n. The lower-weight cochains are top cochains of total dimension
4 times the sum of r0 through rn. The upper-weight cochains are radical
cochains of dimension 12 times that sum; their outgoing differential is zero.

In the lower-weight cycle equation, injectivity of the coefficient top
maps in positive degrees successively kills every component except the
last one. The last component must be a scalar coefficient endomorphism,
and its remaining equation is T_n times that scalar vector. Hence its
cycle dimensions are r1-b and r2-c. There are no incoming cochains in
these lower weights.

For upper weight in total degree one, the incoming rank is 3r0+a.
For upper weight in total degree two, it is 4(r0+r1)-(r1-b).
Subtracting these ranks gives respectively

    12(r0+r1)-(3r0+a)=204x+12d-a,
    12(r0+r1+r2)-[4(r0+r1)-(r1-b)]=264x+9d-b.

Finally, the split degree-zero D[0]^d and D[2]^(4x) terms in (3) contribute
d shifted copies and 4x doubly shifted copies of coefficient cohomology.
The resulting exact unshifted profiles are

    End(V_E): d+(12x+12d-a)t+148x t²+48x t³,
    Ext1(V_E): (8x+10d-b)+(204x+12d-a)t+36x t²,
    Ext2(V_E): (8x+8d-c)t^-1+(264x+9d-b)+32x t.        (8)

For End, the same direct count says that Cmid contributes r0-a in weight
one and 12r0 in weight two. Formula (8) retains the actual nonflat coefficient
complex; it does not replace C by its cohomology before tensoring.

## 5. The other profiles and the filtered bound

For A_E the profiles are

    End: d+(4d+12x-a)t+(52x+3d-3a)t²+52x t³+12x t⁴,
    Ext1: (8x+d-b)+(32x+4d-a-3b)t+(24x+3d-3a)t²,
    Ext2: (8x-c)t^-1+(32x-b-3c)+(24x-3b)t.            (9)

For the forward cross direction A_E to V_E they are

    Hom: 2d+(24x+6d-2a)t+80x t²+24x t³,
    Ext1: (16x+2d-2b)+(48x+6d-2a)t,
    Ext2: (16x-2c)t^-1+(48x-2b).                     (10)

The reverse profiles are t times (10). Under the free shift -theta, the
forward ones gain t^theta and the reverse ones gain t^-theta. All cross
first-Ext weights remain strictly positive.

The second self-Ext of the whole mixed seed has maximum internal weight one.
Therefore all first-Ext classes in weights at least one have no outgoing
positive-filtration differential. Their total dimension is

    (56x+7d-4a-3b)p² +(96x+12d-4a)pq
        +(240x+12d-a)q².                            (11)

Any incoming differential comes from End in weight strictly below two.
That space has dimension

    (5d+12x-a)p² +(48x+16d-4a)pq
        +(13d+12x-a)q².                            (12)

The identity survives, so the combined ranks of all such incoming
spectral-sequence differentials are at most (12) minus one. Subtracting
from (11) gives (1). The filtration is finite in every bar-cochain degree,
so its spectral sequence converges in the required degrees; a bound
uniform in cohomological degree is unnecessary.

Using (4), the p² coefficient is at least 20x-d>=19x, the pq coefficient
at least 44x, and the q² coefficient at least 227x. This proves (2).

## 6. Exact r=2 calibration and the shift-only dead end

For J=E12 and K=0, the previous native R_A calculation gave x=4,d=2 and
a=6,b=4,c=4. The new native fiber calculation gives

    End_G(Ebar)=2+48t+16t²,
    Ext_G^1(Ebar,Ebar)=34,
    Ext_G^2(Ebar,Ebar)=32t^-1.

The exact mixed profiles then become

| Group | A_E | V_E | A_E to V_E |
|---|---|---|---|
| End/Hom | 2+50t+196t²+208t³+48t⁴ | 2+66t+592t²+192t³ | 4+96t+320t²+96t³ |
| Ext1 | 30+118t+84t² | 48+834t+144t² | 60+192t |
| Ext2 | 28t^-1+112+84t | 44t^-1+1070+128t | 56t^-1+184 |

The reverse cross column is shifted by one. These larger mixed-module
profiles are deductions from Sections 2--5, not direct native calculations
on 192-dimensional modules. The positive filtered bound is

    150p²+184pq+910q²+1,

including 1245 at p=q=1.

Simply shifting the earlier A=U_B and V=U tensor L can increase the support
of a chosen graded extension to the full ring width. It does not change its
ordinary cross class, which still has positive weight for the independent
free -theta/L-zero filtration. Thus no native test of a shift-only old cross
extension was justified. The C3 leading-data change was a genuine new pilot;
the calculation and general argument above now exclude its positive mixed
couplings as well. Further work must change leading data outside this entire
matrix family or use corrections for which no applicable positive filtration
has been supplied.

## 7. Finite certificate and evidence limits

The [updated C3 result](../../../results/commutative-auslander-reiten/js-c3-matrix-seed.md) records exact generation, replay and corrupted-certificate rejection. Its standalone [program](../../../experiments/commutative-auslander-reiten/js_c3_matrix_seed.py) produces the local certificate `data/commutative-auslander-reiten/js-c3-matrix-seed.json`. The finite native scope is Q, r=2, J=E12, K=0, in degrees zero through two over both R_A and its fiber. The all-size conclusions use the proofs above, not an extrapolation of these finite ranks.

## Canonical implications

Every positive filtered mixed construction from any C3/C9 matrix seed retains nonzero first self-Ext, at every matrix size and coefficient multiplicity. This extends the obstruction to changed linear parts and simultaneous filtered ring changes. Adjacent syzygy parameters, nonpositive corrections, and different associated graded constructions require separate arguments.
