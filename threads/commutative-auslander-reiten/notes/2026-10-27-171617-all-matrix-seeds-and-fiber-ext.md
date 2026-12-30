# All matrix pairs in the C3/C9 construction

Date: 2026-10-27 17:16:17 JST
Agent: /root/canonical_engineering; recorded by /root.
Root identified the consequence for complete resolutions and coefficient
lifts. The original matrix construction and degree-zero intertwiner formula
are `/root/dg_realization`'s work. The polynomial coefficient lift and its
Bockstein consequence are `/root/structural_route`'s work, as cited below.
Status: proved/agent; not independently audited or owner-checked.

## 1. A normal form without a restriction on the matrices

Let k be a field of characteristic zero. Let G be the recorded JS algebra
with parameter 2 and degree-one variables u,v,w,z,t. Its quadratic relations are

    u²=v²=wz=wt=zt=t²=0,
    2uw+vw=0, uz+vz=0,
    w²+2ut-vt=0, z²+ut-vt=0.

All variables commute. The degree-two basis may be taken as
uv,uw,uz,ut,vt; G has Hilbert function (1,5,5,1).

Fix any r>=1, any matrices J,K in Mat_r(k), and any c in k, including c=0.
Use row vectors a=(a1,...,ar) and b=(b1,...,br) of degree-zero generators.
Let E(c;J,K) have the r relations in each of

    u a + z b + t a J = 0,
    c w a + v b + t b K = 0.                         (1)

Equivalently its column presentation matrix is

    [[u I+t J, c w I],
     [z I,     v I+t K]].

The relations (1) are linearly independent: the a-u and b-v coefficients
supply pivots. Thus E_0 and E_1 have dimensions 2r and 8r.

In degree two put gamma=uz a and delta=vt a. Multiplying (1) by the five
variables gives exactly the following eight independent elimination rules:

    ut a=0,       vt b=0,       uw a=0,       uz b=0,
    ut b=gamma,   uw b=(c/2)delta,
    uv a=-delta J,              uv b=-gamma K.        (2)

For precision, the first four rules come from t times the first relation,
t times the second, w times the first, and z times the second. Then z times
the first and w times the second give the next two rules, and v times the
first and u times the second give the final two. The remaining multiplied
relations, u times the first and v times the second, follow from (2).
The eight eliminated coordinates are distinct in the ten coordinates
(uv,uw,uz,ut,vt) on a,b. Consequently there is no residual condition on
J,K,c and no relation on gamma,delta: E_2 has dimension 2r.

Both gamma and delta are killed by every degree-one variable. The only cases
not immediate from the displayed ring relations are

    z gamma = u z² a = uv t a = -delta J t = 0,
    u delta = uv t a = -delta J t = 0.

Thus E has no higher pieces, and for every matrix pair and every c,

    H_E(t)=2r+8r t+2r t²,       dim E=12r.            (3)

No triangularity, nilpotence, genericity or commutativity condition on J,K
is used.

## 2. Complete resolutions for every matrix pair

For every integer n put c_n=2^(n-1), s_n=(-1)^(n-1), and

    d_n=[[u I+s_n t J, c_n w I],
         [z I,         v I+s_n t K]].                (4)

All products d_n d_(n+1) are zero. The diagonal terms use u²=v²=wz=t²=0;
the off-diagonal terms use 2uw+vw=0, uz+vz=0, wt=zt=0. Products of J and K
need not commute and impose no condition.

The cokernel of every d_n is E(c_n;s_n J,s_n K), hence has length 12r by
(3). Both source and target of d_n are G^(2r), of length 24r. Therefore
its image and kernel each have length 12r. The containment supplied by
zero consecutive products is consequently equality. This proves exactness
in every integer degree. Since G is Artinian Gorenstein, the dual complex
is exact as well. In particular E=E(1;J,K) has the resulting linear
complete resolution for every J,K.

## 3. The complete positive self-Ext profile of the fiber

Write x=r², and let

    d=dim_k{H in Mat_r(k): HJ=JH and HK=KH}.

Then 1<=d<=x. The graded self-Hom complex has dimensions 4x,16x,4x on
cochains whose values on a free generator lie in E-degrees 0,1,2.

On degree-zero values, a cocycle for Hom(d_n,E) is a constant matrix F
with F d_n=d_1 G' for another constant matrix G'. Comparing the u and v
coefficients makes F and G' block diagonal; comparing z identifies their
two diagonal blocks. Comparing w then gives (c_n-1)H=0 for this common
block H. Thus for n>=2 the map is injective. For n=1 the remaining t
coefficient is precisely HJ=JH and HK=KH, giving kernel dimension d.

The map on degree-one values is surjective onto the degree-two values for
every n>=1. This can be checked using (2) for the target E(1;J,K). Terms
involving the source matrices J,K vanish on the test values below, since
wt=zt=0. On a pair of values (M,N), the two outputs are therefore uM+zN
and c_n wM+vN. The choices

    (M,N)=(za,0), (0,wb), (wb,-za/2), (0,za)

produce respectively

    (gamma,0), (0,-delta),
    (0,(1-4c_n)gamma/2), (delta,-gamma).

Since c_n=2^(n-1) and n>=1, 1-4c_n is nonzero. These span all four types
of socle output, independently in each generator coordinate. Thus the
middle differential rank is 4x. The map on degree-two values is zero.

It follows for all matrix pairs, with the indicated internal degrees,

    H_End_G(E)(t)=d+12x t+4x t²,
    H_Ext_G^1(E,E)(t)=8x+d,
    H_Ext_G^n(E,E)(t)=8x t^(1-n),       n>=2.          (5)

This is a symbolic all-degree proof. The small native r=2 calculation
calibrates it but is not the source of its all-matrix scope.

## 4. Polynomial lifts and square-zero first Bocksteins

The recorded A-direction polynomial ring replaces w²+2ut-vt by
w²+2ut-vt-epsilon*w. The proof in
[the polynomial lift proof](2026-10-27-171617-polynomial-matrix-lifts-and-bocksteins.md)
constructs this ring as a free module of rank 12 over k[epsilon]. Its
specialization R_N over D_N=k[epsilon]/epsilon^N is therefore free of rank 12.
The first five ring relations used in the product calculation in Section 2
are unchanged, so (4) is still a complex over every R_N.

Filter by powers of epsilon. Its associated graded is a finite sum of copies
of the exact fiber complex of Section 2. Hence the lifted complex and its
dual are exact. The cokernel E_N has associated graded E tensor_k D_N and
is free over D_N of rank 12r: lift a fiber basis and use the resulting
surjection together with the associated-graded length. The fiber normal
form above removes the earlier nilpotent-or-generic restriction from this
application of the polynomial lift.

For N=2 let C=Hom_(R_2)(P_E,E_2), a bounded-below complex of finite free
D_2 modules. Homogeneous unit cancellation gives a graded minimal complex
homotopy equivalent to C. Its free-generator degrees are the fiber
cohomology (5). In particular it has terms

    Cmin^0 = D[0]^d + D[1]^(12x) + D[2]^(4x),
    Cmin^1 = D[0]^(8x+d),
    Cmin^2 = D[-1]^(8x),
    Cmin^n = D[1-n]^(8x), n>=2.                      (6)

Here D[j] denotes a generator in internal degree j. Homogeneous minimal
differentials are epsilon times scalar matrices. Let their first three
scalar ranks be a,b,c. Only the middle D[1] block in degree zero can map
nontrivially.

Use the same module/resolution lift over D_3 and cancel homogeneous units
there. Its first differential matrices have form epsilon*T_i plus
higher epsilon terms. The coefficient of epsilon² in each consecutive
product gives T_(i+1)T_i=0. This is the structural agent's Bockstein argument;
it is now applicable to every pair J,K by Sections 1 and 2. Consequently

    a+b <= 8x+d,        b+c <= 8x.                    (7)

The polynomial lift, not finite Ext data alone, supplies these relations.
No assertion that the coefficient ring B8 itself lifts over D_3 is made.

## Canonical implications

Every matrix pair is allowed in the seed construction. The exact complete resolution and all-degree fiber profile replace the earlier nilpotent-or-generic restriction; arbitrary further module engineering is still outside this assertion. The [uniform mixed bound](2026-10-27-171617-uniform-matrix-seed-mixed-obstruction.md) uses these profiles to exclude the specified positive filtered constructions.
