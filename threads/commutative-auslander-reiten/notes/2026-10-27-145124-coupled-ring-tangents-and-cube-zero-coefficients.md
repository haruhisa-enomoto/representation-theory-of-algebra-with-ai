# Residual negative ring tangents for the Jørgensen–Şega pair

Date: 2026-10-27 14:51:24 JST
Agent: /root/structural_route; recurrence and cube-zero consequence by /root; promoted by /root
Status: proved/agent for the deductions; verified-computationally for
the complete weight-minus-one conormal space over Q at alpha=2.
No independent audit or owner check.

## 1. Normalization and the residual question

Write u,v,w,z,t for the five degree-one generators of G_alpha. Use
the following order of its ten quadratic relations:

    r1=u^2,             r2=v^2,              r3=wz,
    r4=alpha*uw+vw,     r5=uz+vz,
    r6=w^2+alpha*ut-vt, r7=z^2+ut-vt,
    r8=wt,              r9=zt,               r10=t^2.

The source algebra has Hilbert series 1+5z+5z^2+z^3. Its modules
U_a have the supplied complete rank-two resolution with

    D_i=[[u,c_i*w],[z,v]],       c_(i+1)=alpha*c_i.

The construction and exactness of that resolution are used at the
existing recorded status in
[the bounded-fiber note](2026-10-27-142129-bounded-fiber-extensions-and-isotypic-lifts.md).

Root's scalar-correction recurrence is included in the appendix.
Its constructing-agent conclusion is used without an independent
audit: after translating u,v,w,z, every weight-minus-one lift of
the rank-two differentials has unchanged matrices D_i. The
remaining relation correction f must satisfy

    f(r1)=...=f(r5)=0,

and each f(r6),...,f(r10) is a linear form. This leaves 25 possible
coefficients before the conormal compatibility equations.

## 2. The exact finite conormal calculation

Work over Q with alpha=2. Let S=Q[u,v,w,z,t] and I=(r1,...,r10).
A first-order commutative deformation with relation corrections f
is flat exactly when these corrections define an S-linear map
I->G=S/I. In degree -1, its values on the quadratic generators
are linear forms.

Only polynomial syzygies of total degrees three and four can
impose conditions: the image of a homogeneous syzygy of total
degree d lies in G_(d-1), which is zero for d>=5. The ten quadrics
are linearly independent, so there is no condition in degree two.

The native-QPA program `experiments/commutative-auslander-reiten/js_residual_conormal.py` computes these two syzygy
spaces using the truncated polynomial algebra S/m_S^5. Truncation
changes neither degree three nor degree four. It computes kernels
of the native multiplication maps

    S_1^10 -> S_3,       S_2^10 -> S_4,

obtaining dimensions 16 and 80, respectively. Substituting the
25 residual coefficients into all those syzygies gives a native
linear map from Q^25 to Q^160. Its kernel has dimension four.
No module or polynomial syzygy operation is reimplemented in the
host language; the host assembles matrices from native products,
and native QPA computes all kernels and ranks.

The resulting space is precisely

    f(r6)=A(2u-v)+B*w,
    f(r7)=C(u-v)+D*z,
    f(r8)=C*w,
    f(r9)=A*z,
    f(r10)=(A+C)*t,                                  (1)

with A,B,C,D in Q. Translation of t is the line

    A=C=lambda,       B=D=0.

Consequently the residual pair tangent modulo coordinate gauge
has dimension three. Convenient representatives are

    T_w: f(r6)=w;
    T_z: f(r7)=z;
    T_t: f(r7)=u-v, f(r8)=w, f(r10)=t,                (2)

all other relation values being zero. These are genuine residual
directions, not further translations of coordinates.

The initial exact run took 0.043 seconds. A source-independent
replay from the resulting certificate took 0.044 seconds and
matched the full constraint matrix and tangent basis. It has
precisely Q, alpha=2 scope.

## 3. Symbolic necessity of the four-parameter shape

There is also a useful field-independent derivation of the necessary
shape, assuming alpha has infinite multiplicative order. Let L_i
denote f(r_i). The following polynomial syzygies have zero images:

    (alpha*u+v)r6 - w*r4 - alpha^2*t*r1 + t*r2=0,
    (u+v)r7 - z*r5 - t*r1 + t*r2=0,
    t*r4-(alpha*u+v)r8=0,
    t*r5-(u+v)r9=0,
    t*r3-z*r8=0,               t*r3-w*r9=0,
    t*r8-w*r10=0,              t*r9-z*r10=0,
    z*r6-w*r3-(alpha*u-v)r9=0,
    w*r7-z*r3-(u-v)r8=0,
    t*r6-w*r8-(alpha*u-v)r10=0,
    t*r7-z*r9-(u-v)r10=0.

Use the independent degree-two basis uv,uw,uz,ut,vt, with

    vw=-alpha*uw, vz=-uz,
    w^2=-alpha*ut+vt, z^2=-ut+vt,
    u^2=v^2=wz=wt=zt=t^2=0.

The first two syzygies force

    L6=A(alpha*u-v)+B*w,      L7=C(u-v)+D*z.

The next four force L8=F*w and L9=H*z: any remaining u,v
coefficient is killed by alpha+1, which is nonzero. The next two
force L10=J*t, using alpha-1 nonzero. The last four give H=A,
F=C, and J=A+C. Thus (1), with 2 replaced by alpha in L6, is
necessary in every characteristic. No division by 2 is involved.

Sufficiency of this shape for every alpha is not claimed from
this argument alone. The complete conormal computation proves
sufficiency at the stated rational point alpha=2. This separation
avoids extrapolating a finite rank computation to other parameters.

## 4. These tangents give actual flat pairs over dual numbers

For any linear combination f of the three directions (2), form

    R_f=Q[epsilon,u,v,w,z,t]/(epsilon^2,
                            r_i-epsilon*f(r_i), 1<=i<=10).

The conormal calculation makes R_f flat over Q[epsilon]/epsilon^2,
of rank twelve. One direct description of the deformation ideal
is the set of elements a+epsilon*b with a in I and b mod I=-f(a).
S-linearity of f makes it an ideal and gives the usual exact
sequence 0->G->R_f->G->0 with multiplication by epsilon. This
also proves flatness of the displayed generators-and-relations
description.

The fixed first five relations make D_i D_(i+1)=0 over R_f for
every integer i. The resulting complete complex is exact: its
subcomplex epsilon*P and its quotient P/epsilon*P are both the
source complete complex over G. The dual complex is exact by
the same argument. Its cokernel M_f is free of rank twelve over
the dual numbers, because the positive half is a free resolution
whose reduction remains exact. Thus the three-parameter tangent
family supplies actual nontrivial simultaneous ring/module lifts,
with all-degree complete rank-two resolutions.

Give epsilon and the five variables degree one. Flatness gives

    H_(R_f)=1+6z+10z^2+6z^3+z^4,
    H_(M_f)=2+10z+10z^2+2z^3.

Moreover soc(R_f)=epsilon*soc(G): an element annihilated by epsilon
lies in epsilon R_f by flatness, and annihilation by the remaining
radical reduces to the source socle condition. Hence every R_f
is Gorenstein. The existing graded-width theorem already excludes
all-positive self-Ext vanishing for M_f, since its width three is
less than the ring socle degree four. This does not yet determine
whether the high self-Ext tail changes, which is the separate
engineering discriminator below.

## 5. Weight minus two has no residual direction

At weight -2 a correction to a degree-one differential would have
negative internal degree, so it is absent. The first five relation
values again vanish. Write f(r_i)=kappa_i in k for i=6,...,10.
The two explicit syzygies

    z*r6-w*r3-(alpha*u-v)r9=0,
    w*r7-z*r3-(u-v)r8=0

give

    z*kappa6-(alpha*u-v)*kappa9=0,
    w*kappa7-(u-v)*kappa8=0

in G_1. Independence of u,v,w,z forces kappa6=kappa9=kappa7=
kappa8=0. Finally t*r8-w*r10=0 forces kappa10=0. This is a
symbolic proof valid for all the source parameters, in every
characteristic. Weight at most -3 has no possible nonzero value
on a quadratic relation.

Thus, after root's resolution normalization, weight -1 is the only
possible negative pair tangent; at Q, alpha=2 its quotient has
exactly the three directions (2).

## 6. Induced high Hom differential: parallel constructing result

The separate completed calculation by /root/canonical_engineering
constructs all three basis pairs R_f,M_f natively and checks their
dimensions, Hilbert functions and coefficient freeness. Its initial exact
Hom ranks for c=1,2,4,8,16,32,64 were

    15,16,16,16,16,16,16

in each of the three cases. These are maps D(c) on M_f^2 of
dimension 48. The agent preserves its own calculation and
provenance separately in the completed return and certificate under
[the coupled-module note](2026-10-27-144759-negative-ring-deformations-and-unchanged-ext-tails.md) and [its manifest](../../../results/commutative-auslander-reiten/js-coupled-module-tangent.md).

The following all-parameter rank argument was supplied here for
that continuation. Each matrix is affine in c. If its rank is at
most 16 at eighteen distinct rational c-values, every 17-by-17
minor, a polynomial of degree at most seventeen, vanishes
identically. Thus the rank is at most 16 for every c. Reduction
modulo epsilon has rank eight away from the two source exceptions
c=1 and c=1/4. Coefficient freeness then gives rank at least
2*8=16. In particular the high geometric values c=2^n, n>=1,
all have rank exactly sixteen.

This is a finite certificate for an all-degree conclusion; it
does not infer it from merely observing a constant finite prefix.
The agent's completed eighteen-point certificate uses c=0,...,17:
all three directions have rank sixteen at every sample except
c=1, where the rank is fifteen. Its source-independent replay
completed successfully. The complete argument and manifest are
in [the coupled-module note](2026-10-27-144759-negative-ring-deformations-and-unchanged-ext-tails.md) and its manifest; this
note invokes them at their recorded constructing/computed status.

It follows that the high Bockstein is zero on each basis direction.
The first-order Bockstein is linear in the pair tangent, so it
vanishes for every combination in (2). No separate sampling of
all parameter combinations is needed for that linear statement.
The agent further identifies every high Hom differential as a
split rank-eight map over the dual numbers. Consequently
Ext^n_(R_f)(M_f,M_f) is free of rank eight over the dual numbers
for every n>=2, throughout the three-parameter residual family.

## 7. Precise input to the cube-zero coefficient argument

The following consequence was constructed by /root, using the
completed conormal and high-Hom certificates as explicit finite
dependencies. Let k have characteristic zero, let B be a split
commutative Artinian local k-algebra with m_B^3=0, let R be a
finite flat commutative B-algebra with special fiber G_2, and let
M be B-free with special fiber U^r for U=coker D(1), r>=1. The required
interface from this note is the full first-order pair tangent
classification, not a grading on the deformed ring R.

For a B-free module with fiber U^r, the positive minimal Hom
complex over B has ranks 8r^2 in degrees at least two. Its fiber
cohomology has internal degree 1-n in degree n. Therefore only a
weight-minus-one first-order pair tangent can give a linear
differential between consecutive high terms. For the isotypic
fiber, Ext_G^1(U^r,U^r)_{-1}=0 makes the lift over a fixed
first-order ring unique up to gauge; the ring-induced map is the
single-copy map tensored with Mat_r(k).

The preceding completed Bockstein certificate makes every
such linear high differential zero. Minimal differentials
therefore have entries in m_B^2. For n>=3, m_B F^n consists of
cycles and the incoming image has dimension at most 8r^2, since
it factors through F^(n-1)/m_B F^(n-1). Consequently

    dim_k Ext_R^n(M,M) >= (dim_k m_B-1)*8r^2.

The field and square-zero coefficient cases use the separate
observation that the high minimal differential is then zero, so
the positive tail is still nonzero. For all other such B,
dim_k m_B>=2 and the displayed bound is positive. Thus every pair
in this stated class fails self-orthogonality. For the
eight-dimensional coefficient algebra the bound is 48r^2.
This preserves root's constructing provenance; it is not an
independent audit or a claim about higher coefficient nilpotence.


The passage from a single copy to r copies includes an existence point.
The obstruction to lifting U^r over a fixed first-order ring is the
obstruction for U tensored with the identity matrix. If the first one
vanishes, each diagonal entry makes the single-copy obstruction vanish.
Thus a single-copy lift exists; the vanishing of Ext¹ of internal degree
minus one makes its r-fold lift the unique one in that weight up to gauge.
The conormal and Bockstein matrices have rational coefficients, so their
kernel and zero-map assertions persist over every characteristic-zero
field. This justifies the stated field scope beyond the native Q instance.

The conclusion also applies to every fiber U_(2^s)^r, s an integer.
Indeed any commutative finite flat R over B with Gorenstein fiber G₂ is
Frobenius over B: lift a Frobenius linear functional of the fiber and
use Nakayama on its perfect-pairing matrix. Hence a B-free R-module and
its R-dual are B-free, have zero positive regular-target Ext, and identify
with their double duals. They are totally reflexive. Stable syzygies and
cosyzygies remain B-free and reduce to the corresponding fiber shifts.
Taking an appropriate stable shift changes U_(2^s)^r to U_1^r and
preserves every positive self-Ext. There is no grading assumption on R
in this reduction. This extension of the source-parameter scope is due
to /root.

## Canonical implications

Arbitrary flat commutative ring deformations with cube-zero coefficient
radical cannot produce self-orthogonality from an isotypic G₂ syzygy fiber
in characteristic zero. For the JS coefficient ring the lower bound is
48r² in every degree at least three. This closes the isotypic case even
when the deformed ring has no grading with B in degree zero. Mixed fibers,
other fiber rings and larger coefficient Loewy length remain outside this
assertion. The finite conormal certificate is described in
[its computation manifest](../../../results/commutative-auslander-reiten/js-residual-conormal.md).

## Appendix: root's resolution normalization argument

This argument was supplied by /root and is included here to make the dependency self-contained. Its
provenance and proved/agent status are unchanged.

Write the constant correction to D_i as

    E_i=[[a_i,b_i],[h_i,d_i]],

and write mu:G_1 times G_1 -> G_1 for the symmetric multiplication
correction. The four entries of
D_i E_(i+1)+E_i D_(i+1)+mu_matrix(D_i,D_(i+1)) are

    (11) u(a_i+a_(i+1))+z*b_i+c_i*w*h_(i+1)
         +mu(u,u)+c_i*mu(w,z),
    (12) u*b_(i+1)+v*b_i+c_i*w*(d_(i+1)+alpha*a_i)
         +c_i*(alpha*mu(u,w)+mu(w,v)),
    (21) z*(a_(i+1)+d_i)+v*h_(i+1)+u*h_i
         +mu(z,u)+mu(v,z),
    (22) z*b_(i+1)+v*(d_i+d_(i+1))+alpha*c_i*w*h_i
         +alpha*c_i*mu(z,w)+mu(v,v).

Comparing coefficients in (11) and (22) gives

    mu(w,z)=e*w+g*z,
    mu(u,u)=A_u*u+t0*w+f*z,
    mu(v,v)=D_v*v+alpha^2*t0*w+f*z,
    b_i=-f-c_i*g,             h_i=-e-alpha*t0/c_i,
    a_i+a_(i+1)=-A_u,        d_i+d_(i+1)=-D_v.

Comparing u coefficients in (12) at infinitely many distinct c_i
forces f=0, and comparing u coefficients in (21) forces t0=0.
Put

    A=-A_u, D=-D_v,
    C=-(alpha*mu(u,w)+mu(w,v))_w,
    F=-(mu(z,u)+mu(v,z))_z.

Then d_(i+1)+alpha*a_i=C and a_(i+1)+d_i=F. Substitution yields

    (alpha-1)*a_i=F-A-D+C.

Thus a_i=a and d_i=d are constant, and

    E_i=[[a,-c_i*g],[-e,d]].

These are exactly the corrections obtained by translations of
u,w,z,v. No division by two is used. After applying these
translations the D_i are unchanged, which forces the first five
relation corrections to vanish. The remaining t translation is
the one gauge line removed in Section 2.
