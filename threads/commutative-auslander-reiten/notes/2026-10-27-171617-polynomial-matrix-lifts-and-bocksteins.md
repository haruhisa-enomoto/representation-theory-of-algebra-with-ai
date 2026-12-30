# Polynomial lifts of the same-parameter matrix seeds

Date: 2026-10-27 17:16:17 JST
Agent: /root and /root/structural_route; recorded by /root.
Constructing provenance: /root proposed the epsilon-cubed lift,
supplied the twelve-element multiplication table and the resulting
Bockstein rank strategy, and obtained a separate finite native pilot.
/root/structural_route developed the polynomial free-basis proof, the
fiber Hom profiles, and the uniform lifting/rank argument below.
The C3/C9 matrix complexes and their original nilpotent/generic
exactness retain /root/dg_realization and /root provenance.
Status: proved/agent, not independently audited or owner-checked.
The proof is symbolic and does not depend on the motivating finite probe.

Scope: Section 6 incorporates the all-matrix normal-form proof of /root/canonical_engineering. With that
input, the flat lifts, fiber profiles and Bockstein inequalities below
hold for every pair J,K, not only the two classes treated in the original
construction of Sections 2–3.

## 1. The A-direction ring is free over the polynomial parameter

Let T=Q[e], with e an indeterminate, and define

    R_T=T[u,v,w,z,t]/(
      u^2,v^2,wz,2uw+vw,uz+vz,
      w^2+2ut-vt-e*w,z^2+ut-vt,wt,zt,t^2).

There is no relation e^2=0. The algebra R_T is free of rank twelve over T.
A basis is

    1,u,v,w,z,t,c=uv,h=uw,j=uz,a=ut,b=vt,sigma=uvt.      (1)

Besides the unit, the nonzero products between the positive basis
elements are the following and their symmetric versions:

    uv=c, uw=h, uz=j, ut=a,
    vw=-2h, vz=-j, vt=b,
    w^2=-2a+b+e*w, z^2=-a+b,
    u*b=v*a=t*c=sigma,
    w*h=sigma+e*h,
    z*j=sigma.                                         (2)

All other such products are zero. In particular all five variables
annihilate sigma, and all products between two of c,h,j,a,b vanish.
The parameter e acts through the coefficient ring T.

Here is a finite construction proof. The displayed quotient relations
reduce every quadratic monomial to the listed elements. Multiplying
them once gives the cubic products in (2): for example

    w*h=u*w^2=u*(-2ut+vt+e*w)=sigma+e*h,
    z*j=u*z^2=u*(-ut+vt)=sigma.

The vanishing of uvw follows by multiplying 2uw+vw by u, and the
vanishing of uvz follows by multiplying uz+vz by v. These and wt=zt=t^2=0
give all remaining zero cubic products. They also give the stated zero
products involving sigma and between two quadratic basis elements.
Thus the twelve elements span over T.

To prove independence, start instead with a free T-module on (1) and
define the five operators U,V,W,Z,T0 by (2), including their action on 1.
They commute and satisfy the ten defining relations. The only nonzero
cubic commutation comparisons, apart from exchanging the factors in
sigma=uvt, are

    WU(w)=UW(w)=sigma+e*h,
    WV(w)=VW(w)=-2sigma-2e*h,
    ZU(z)=UZ(z)=sigma,
    ZV(z)=VZ(z)=-sigma.

All other comparisons on a positive basis element either vanish on
both sides or reduce immediately to one of these by (2). On the unit,
commutation follows from the symmetric quadratic table. The defining
operator relation with e is also explicit: W^2+2UT0-VT0-eW vanishes
on 1,u,v,w,h and on every other basis element; on u and v the nonzero
terms are respectively

    (sigma+e*h)-sigma-e*h,
    (-2sigma-2e*h)+2sigma+2e*h.

The relation Z^2+UT0-VT0 and the remaining zero-product relations follow
from the same table. Consequently the presented quotient acts on this
free module. Applying that action to 1 sends each of the twelve
spanning monomials to its namesake basis vector. A linear relation
among them in R_T would annihilate 1, so every coefficient is zero.
This proves freeness as well as the multiplication table.

The construction base-changes to any Q-algebra with a specified element
e. In particular for every N>=1,

    D_N=k[e]/e^N,
    R_N=R_T tensor_T D_N

is free of rank twelve over D_N. Its fiber is the original G12 ring.
This proves the polynomial lift directly; the root's dimension-36
native D_3 pilot is supplementary evidence, not a necessary premise.

## 2. The matrix resolutions lift through every D_N

Use the recorded C3/C9 matrices

    D_i=[[u,2^(i-1)w],[z,v]],
    L3=diag(t,0), L9=diag(0,t).

For r-by-r matrices J,K over k, put

    D_i(J,K)=D_i tensor I_r
       +(-1)^(i-1)(L3 tensor J+L9 tensor K).             (3)

All integers i are permitted. The source construction gives the
comparison identities and the zero products of L3,L9. They hold in
R_T itself: they use u^2=v^2=wz=0, 2uw+vw=uz+vz=0 and
wt=zt=t^2=0, none of which involve the value or nilpotence order of e.
Thus consecutive products in (3) are zero over every R_N.

There are two claimed classes of matrix pairs.

* J,K are jointly nilpotent. Their common finite invariant flag gives
  fiber complexes whose successive quotients are copies of the source
  complete U-resolution. Hence the fiber complex and its dual are exact.
* J,K are the generic pair with independent indeterminate entries over
  their rational-function field. At J=K=0 each fiber differential has
  rank 12r in a space of dimension 24r. A maximal-rank minor remains
  nonzero over that field; consecutive products zero force the ranks
  to be exactly 12r. The same argument applies to the dual complex.

The second item is the root's existing generic-minor construction
applied to the fiber. It treats each arbitrary index over a single
rational-function field. It does not assert one open set of scalar
specializations working for every index, or exactness for every pair.

Filter the complexes over D_N by powers of e. Since R_N is D_N-free,
each associated graded complex is a copy of the exact fiber complex.
Finite-filtration lifting therefore proves exactness, and dual
exactness, over D_N for every N. Define

    E_N(J,K)=coker D_1(J,K).

The free resolution over R_N is also a free resolution over D_N.
After tensoring with k it is exact in positive degree, so
Tor_1^(D_N)(E_N,k)=0. A finite module over the Artinian local ring D_N
with this property is free. Thus E_N is D_N-free of rank 12r.

In particular the entire pair (R_2,E_2) lifts to a flat pair over D_3.
The proof actually supplies all N. No assertion that B8 itself lifts
to order three is involved: this lift concerns the A-direction ring
and its matrix seed before the base change e->v_B.

## 3. A uniform fiber Hom profile

Let bar(E)=E_N/eE_N. Set

    m=r^2,
    d=dim_k End_gr(bar(E))_0.

The recorded degree-zero coefficient comparison identifies d with the
dimension of the simultaneous centralizer of J,K. For a generic pair,
d=1; for a jointly nilpotent pair it is the ordinary centralizer
dimension, with 1<=d<=r^2.

For both classes of pairs, the following graded profiles hold:

    H_End_G(bar(E))=d+12m*t+4m*t^2,
    H_Ext_G^1(bar(E),bar(E))=8m+d,
    H_Ext_G^n(bar(E),bar(E))=8m*t^(1-n), n>=2.           (4)

For jointly nilpotent J,K, filter both the resolution and its target
by the common invariant flag. Give Hom the target-minus-source
filtration. The associated graded Hom differential is a direct sum
of r^2 copies of the source U-to-U differential. In the source Hom
complex the middle-to-socle map is surjective, of rank four, at every
nonnegative cochain index. The top-to-middle map is injective, of rank
four, at each positive cochain index. Injectivity and surjectivity
lift through a finite filtration, so the corresponding ranks for
bar(E) are both 4m in these degrees.

In cochain degree zero the top kernel has dimension d by definition,
so that top-to-middle rank is 4m-d. The dimensions of the top, middle
and socle parts of every Hom term, with the cohomological grading
shift omitted, are respectively 4m,16m,4m. Subtracting the ranks gives
End in degrees zero, one, two as d,12m,4m. In positive cohomological
degree the injective top map and surjective incoming middle map remove
the outer weights. The middle cohomology is 8m+d in degree one and
8m thereafter. Its internal degree is 1-n. This proves (4).

For the generic pair, the same full-rank top and middle maps have
maximal minors nonzero at J=K=0. They remain full rank over the
rational-function field. The source dimension and the separate
degree-zero centralizer formula then give exactly the same profile,
with d=1. Again this is not a claim for arbitrary scalar pairs outside
the jointly nilpotent and generic classes.

## 4. The Bockstein maps form a complex

Take C_N=Hom_(R_N)(P_(E_N),E_N). Each term is D_N-free. Split off
contractible unit entries to obtain its minimal graded D_N-complex.
Reduction modulo e identifies the remaining generator spaces with
the fiber cohomology in (4). Thus their degrees and ranks are

    degree 0: D_N^d at internal0,
              D_N^(12m) at internal1,
              D_N^(4m) at internal2;
    degree 1: D_N^(8m+d) at internal0;
    degree i>=2: D_N^(8m) at internal1-i.                (5)

The cancellations are graded and may be made over D_3; reduction gives
a minimal model over D_2. In that D_2 model the only possible entries
are e times constant matrices. Denote them by

    T0:k^(12m)->k^(8m+d),
    T1:k^(8m+d)->k^(8m),
    Ti:k^(8m)->k^(8m) for i>=2.                        (6)

The internal0 and internal2 generators in cochain degree zero have
zero differential over D_2. Over D_3 a degree-two term e^2*S0 can
also start from the internal2 generators; it does not affect (6).

Since the D_3 differential squares to zero, its coefficient of e^2
from two successive degree-one entries is zero. Therefore

    T_(i+1) T_i=0 for every i>=0.                      (7)

This is the extra conclusion that cannot be read from a D_2 complex
alone: e^2=0 there would impose no equation on those products. The
flat order-three lift supplies it.

Writing rho_i=rank T_i, (7) gives the uniform inequalities

    rho_0+rho_1 <=8r^2+d,
    rho_i+rho_(i+1)<=8r^2 for i>=1.                    (8)

These are exactly the first-Bockstein rank bounds available to the
root and canonical agent's general mixed filtered-Ext calculation.
They hold for every jointly nilpotent pair and over the generic-pair
field, at arbitrary matrix size r, not just the finite r=2 example.

The conclusion concerns the additive minimal complex and its first
Bocksteins. It does not assert dg formality or the vanishing of higher
multiplications. The coefficient module may subsequently be nonflat
over D_2; its derived tensor contributions must still be retained.

## 5. Status of the earlier three-factor offset proposal

The tentative module shape

    0->V[-1]->M->E->0,  0->V->E->A->0

with the first E-extension in internal degree zero and the next
extension in internal degree one is not a surviving construction.
Root and /root/dg_realization observed during development that the
alternative free/L shift makes its component arrows positive:
the A->V arrow gains theta>0, the V->V arrow retains weight one,
and its homogeneous A->V correction has weight 1+theta. Thus the
entire three-block construction is subject to the original positive
filtered bound at p=1,q=2, namely at least 1040 first self-extensions.
Its nonnegative formal Euler polynomial alone did not establish an
open route. No candidate or canonical claim is based on that proposal.

The new content of this note is instead the all-order polynomial lift,
the all-size fiber profile, and the resulting rank inequalities for
genuinely changed same-parameter degree-zero matrix seeds. The adjacent
parameter ladder, which has negative-weight classes and possible unit
cancellations, is a different construction requiring its own coefficient-deformation analysis.

For that frontier there is one exact tail statement that does extend
without a new cross calculation. Write M_s for the normalized R_2-module
with presentation D(2^s), s an integer. The recorded complete resolution
identifies M_s with Omega^s(M_0), with the corresponding internal shift.
Consequently, for n>0 and n+s-t>=2, stable dimension shifting gives

    Ext_(R_2)^n(M_s,M_t)
      = Ext_(R_2)^(n+s-t)(M_0,M_0)
          with the compensating internal shift.

These identifications are D_2-linear. The right side is the established
D_2-free rank-eight high tail. Its generator has internal degree
1-(n+s-t); the compensating shift makes the cross-tail generator degree
1-n. Therefore every undeformed finite direct sum of these syzygies has
an eventually D_2-free cross tail, uniformly beyond its finite orbit
span. Its minimal D_2-Hom complex has zero differential sufficiently
far to the right.

This does not give the same conclusion for a new mixed extension of
those summands. Adjacent parameters have an identity class in first Ext
of internal degree -1. A coupling using that class is precisely in a
weight that can connect successive pure high Ext spaces. The isotypic
argument had no such module tangent. Thus a nonzero linear Bockstein is
not excluded for the changed mixed module; possible projective
cancellations and its full transferred differential must be treated.
The polynomial ring lift alone does not erase this additional tangent.

## 6. Attributed extension to every matrix pair

The [all-matrix normal form](2026-10-27-171617-all-matrix-seeds-and-fiber-ext.md), constructed by /root/canonical_engineering, supplies the extension to every pair J,K. Its argument is incorporated with that provenance and without independent audit.

Sections 1–3 there establish, over every characteristic-zero field and
for arbitrary r-by-r matrices J,K, the fiber Hilbert function
(2r,8r,2r), complete exactness of the signed matrix complex and its dual,
and precisely the fiber Hom/Ext profile (4). The proof gives explicit
normal forms and full-rank Hom directions; it is not an extrapolation
from the native r=2 calculation. Its constructing provenance and
proved/agent status are retained, without an independent audit here.

These are exactly the inputs used by the polynomial lifting argument.
Therefore Sections 2 and 4 now apply to every matrix pair J,K: E_N is
D_N-free of rank 12r for every N, and the first Bockstein maps satisfy
(7) and (8). The earlier nilpotent and generic hypotheses are not part
of the final combined statement.

The separate constructing calculation in
[uniform mixed bound](2026-10-27-171617-uniform-matrix-seed-mixed-obstruction.md), by /root and
/root/canonical_engineering, combines these inequalities with the
positive filtered mixed-coefficient argument and obtains

    dim Ext_R^1(M,M)>=r^2*(19p^2+44pq+227q^2)+1

for its stated positive filtered family with coefficient multiplicities
p,q, p+q>0. This note supplies the ring lift and Bockstein inputs to
that calculation; it does not independently audit or repeat the mixed
bound. The all-matrix scope and lack of any final size cutoff are part
of the resulting combined construction-level obstruction.

## Input provenance

The original matrix complexes, generic construction and centralizer formula are in [the matrix-seed note](2026-10-27-162846-degree-zero-matrix-seeds.md). The [all-matrix normal form](2026-10-27-171617-all-matrix-seeds-and-fiber-ext.md) supplies the stronger fiber profiles with /root/canonical_engineering provenance. The polynomial table and lift strategy were supplied by /root; the polynomial-basis and Bockstein arguments above were developed by /root/structural_route. The [mixed bound](2026-10-27-171617-uniform-matrix-seed-mixed-obstruction.md) preserves its own joint constructing provenance.

## Canonical implications

The matrix construction lifts flatly through every truncated polynomial coefficient ring, and its first Bockstein maps form a complex. These strengthen the all-matrix seed construction and supply the uniform rank inequalities used in the mixed-family obstruction. They do not assert that the coefficient ring B8 lifts to order three.
