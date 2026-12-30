# A zero-attached coefficient summand in the coupled core

Date: 2026-10-24T22:49:26+09:00
Agent: /root/geometric_orientation

The exact 417-dimensional core and 521-dimensional pullback are constructing inputs of /root/graded_realization. The subsequent tail closure was co-developed with /root and /root/field_reductions.
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation, search, canonical edit, or Git operation is used.

The actual 417-dimensional T_rel, its full cover, and its attachment
are constructing inputs of `/root/graded_realization` in
`2026-10-24-224926-both-source-operators-give-an-exact-next-projective-kernel.md`, SHA256
`eaa548a37e75e04207342d5d618291d67ef77b99c9a1b897736e13fcb8962617`.
Their fullness is not re-proved. The parent owns the downstream Qa
cover and projective-dimension conclusion; `/root/field_reductions`
owns the Rbar cover and its split comparison. This note extracts an
actual summand and constructs its full approximation.

## 1. Actual appended summands

Use the W42 source G and H=Hom_B(G,-). The supplied T_rel lies in
F3_p plus F3_q plus F1_h. It retains all first U and appended N
coordinates. Its second P1_p and P1_q coordinates are respectively
lambda c+mu d and nu c+omega d. The remaining condition is the Qa
equation

    j(o_py)+j(o_qx)+k(o_h1)+(mu+nu)h2=0.           (1)

Old M never enters an appended N. New evaluation enters N_p,N_q
only through the Z projection of the corresponding second source.
That projection is zero on c,d and on all second P0/Z0 coordinates,
whose coefficient parameters are radical. Therefore inclusions and
coordinate projections give actual inflated B-direct summands

    T_rel=N_p direct_sum N_q direct_sum T_core.   (2)

No analogous splitting of N_h is asserted. The supplied attachment is

    tau_H=a_p(u_p)+pr_H(n_p)+a_q(u_q)+a_h(u_h).

It is zero on N_q. Hence the actual 521-dimensional pullback
ker[Q_H plus T_rel -> H_y^+] splits N_q as a B-module. The nonzero
N_p attachment is left untouched. This uses an actual zero attachment,
not just a dimension or a direct-sum class.

## 2. The eight-dimensional core of N

N has coefficient spaces (xT,xT,T), g,g' with gJ(t)=xt and gc=gd=0,
and Z_b. At vertex2 the two directions 1_T,y_T are outside every
radical image into that vertex. They are actual simple direct summands.
Consequently

    N=D_x direct_sum Z_b direct_sum S2^2,
    D_x=P1/(xT-row plus kc plus kd), dim D_x=8.    (3)

D_x has row xT at all three vertices and the g a' chain. The row
is J_y through 1->x,y->z; the g coefficient action is the full
quotient J1->xT, rather than coefficient augmentation.

For the actual generator J=(I/I^2,T/I^2,T/I^2), the coefficient map
j_x:J->D_x, s->xs, is well-defined because xI^2=0. Let

    q_x:P1 plus J ->D_x                           (4)

be the quotient on P1 and j_x on J. It is epic.

## 3. Fullness on the actual generator

Projective-source maps lift through the quotient P1. Maps from Z,J,X
and every X_i land in the coefficient row, because g has nonzero
coefficient action and a' is injective. They lift through j_x: the
unit parameter lifts through 1 in T/I^2, and z lifts through y.
The same observation handles S2 at vertex2. S0 and Y have no maps
by a-injectivity.

For Z0, the ad relation forces its vertex0 image into kz; lift it
through y in J0. For Axy, write its two images as v,w in xT.
The relations w ad=0 and w ac+v ad=0 force both into kz. Both lift
through y in J0 and satisfy the source relations because the radical
square of T/I^2 vanishes. Thus these nonprojective source maps also
factor (4).

An inflated-target map from F_i^N factors the actual quotient
D_i=O_i plus X_i plus S2^(b_i). Every summand of O_i is P0,P1,Y,Axy
or Z0, already handled; the appended N is killed. This proves fullness
for all five coefficient sources.

Finally every W42 map factors Etr plus V5. For an Etr map, let
alpha,beta be the g coefficients in its p,q images. The vertex2
relation qJ(t)=pJ(xt) forces beta=0. The qc equation makes the h2
image -alpha x, and h2 ad=0 forces alpha=0. The remaining p image
is arbitrary in xT, the q image is in kz by qd, and h2 maps zero.
They lift to J by the parameters 1,y for the p image and y for the
q socle image. For V5, coefficient annihilation excludes g. Its
c relation forces the h_x chain to map zero, while g_q d=0 leaves
only a kz image for g_q, again lifting through y in J. This proves
fullness of (4) for the final source as well.

## 4. Exact kernel and represented syzygy

The c,d vectors in the P1 term give two simple kernel summands.
Every other kernel vector lies in its coefficient row plus J. At
vertices1,2 it is a pair

    (t,s) in T plus T/I^2, x(t+s)=0.

There is a unique scalar r such that

    s=-t mod I^2+r x.                             (5)

At vertex0, s belongs to I/I^2, so t belongs to I. Multiplication by
x or y acts on t in the usual way and kills r; a,a' transport both.
Thus these coordinates identify the coefficient kernel with X plus
Q_a as actual R-modules. All these modules are inflated, so this
is also a B-identification. We have the exact full sequence

    0 -> X plus Q_a plus S2^2 -> P1 plus J -> D_x ->0.           (6)

Applying H preserves exactness by fullness. Since X,S2,P1,J belong
to G, it follows that

    Omega H(D_x) is H(Q_a) modulo projectives.    (7)

D_x is indecomposable because its top is the single simple S1.
It is not in add G: its nonzero coefficient action separates it from
the only same-sized inflated J, and it differs from every other
listed indecomposable. Likewise Q_a is not in add G: it has dimension3
and nonzero a, whereas the dimension3 generator Y has a=0,b nonzero.
Here is the precise projectivity test, without assuming full faithfulness
on all B-modules. If H(V) were projective for either inflated target V,
it would be H(G0) for G0 in add G, and Yoneda on add G would represent
the isomorphism by a map f:G0->V. Its R component identifies ann(G0)
with V, since Hom_B(R,-) is the annihilator of the square-zero ideal.
Every nonzero kernel meets that annihilator: either its ideal image is
nonzero and lies there, or the whole kernel lies there. Hence f is
monic; the same R component makes it epic onto the inflated V. Thus
f is an isomorphism, contradicting V not in add G. Therefore H(D_x)
and H(Q_a) are nonprojective.

## 5. Attributed downstream return

The parent constructs the full quotient-plus-radical cover

    Z0 plus Z ->Q_a,

whose actual graph kernel is Rbar=rad Z0, dimension16. The added W42
maps into Q_a have zero vertex0 image and factor Z; the coefficient
maps factor the displayed cover. Thus its represented syzygy is H(Rbar).

The next full map is P1^2 plus W42 ->Rbar, obtained by composing the
R0 cover with its quotient. Its kernel K' is the preimage of the ac,ad
simples. The parent's specified sections are the actual annihilated
vectors pc and pd-haa' in W42. `/root/field_reductions` constructs the
full-cover and split-comparison proof. They give

    K'=K_R0 direct_sum S2^2,
    Omega H(Rbar) is Omega H(R0) modulo projectives.

These downstream statements retain their constructing provenance;
they are not independently audited here. Together with the zero-attached
N_q summand, (3),(7) give the concrete chain

    Omega^2 H(R0) contains H(D_x),
    Omega H(D_x) ~= H(Q_a),
    Omega H(Q_a) ~= H(Rbar),
    Omega H(Rbar) ~= Omega H(R0),

where the equivalences allow projective summands. The parent owns the
resulting projective-dimension contradiction and checkpoint synthesis.
This note supplies the previously missing map-level extraction and
full N-tail reduction; it does not replace the 417-dimensional core
by unrelated inflated summands or assume right exactness of H.
