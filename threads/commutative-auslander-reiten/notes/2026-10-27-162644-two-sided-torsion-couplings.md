# An exact two-sided torsion coupling and its uniform filtered obstruction

Date: 2026-10-27 16:26:44 JST
Agent: /root/dg_realization, with /root and /root/structural_route; recorded by /root.

Status: new constructing arguments are `proved/agent`, without independent
audit or owner checking. `/root/dg_realization` constructed the two-sided
Maurer--Cartan polynomial below. Root supplied the half-degree shift that
makes every perturbation term strictly positive. `/root/structural_route`
then proved the uniform filtered first-Ext obstruction, cited separately.
The A-side comparison matrices and torsion identities retain
`/root/canonical_engineering` provenance.

This gives an actual family with nonzero extension classes in both
directions between the previously separated coefficient-free and
nonfree parts. All higher terms cancel as matrix identities. Nevertheless
the entire family has first self-Ext dimension at least 315 in its smallest
mixed instance. Thus it supplies neither a rigid module nor an ARC witness.

## 1. Fixed ring and resolution input

Use D=Q[epsilon]/epsilon^2, the actual A-direction deformation A_D of the
JS Gorenstein ring, and U=coker [[u,w],[z,v]]. Thus

    A_D=Q[u,v,w,z,t,epsilon]/(epsilon^2,u^2,v^2,wz,
      2uw+vw,uz+vz,w^2+2ut-vt-epsilon*w,
      z^2+ut-vt,wt,zt,t^2),

with commuting variables. The ring and U are D-free of rank twelve.
The nonnegative resolution P of U has differentials
D_A(2^(i-1))=[[u,2^(i-1)w],[z,v]].

Take the coefficient ring B_alpha and N=B^p direct_sum L_alpha^q as in [the signed cone construction](2026-10-27-154123-signed-cone-cancellation-and-polynomial-deformation.md), and put R=A_D tensor_D B via epsilon to v_B.
At alpha=2 the ring R has dimension 96. Let Q be the direct-sum B-free
resolution of N, with its B^p free summand only in degree zero.
The tensor total complex F=P tensor_D Q is an R-free resolution of
M=U tensor_D N.

In the standard endomorphism dg algebra, put tau=C6, with components

    tau_i=[[0,2^i*w],[0,0]],
    H_i=-[[w,-2^i*t],[0,0]], dH=epsilon*tau.

Let eta be the simultaneous coefficient parameter comparison on L^q,
whose components are [[0,0],[alpha^j*x_B,0]], and let S have constant
L components diag(v_B+z_B,0)/(alpha-1). Both are zero on the free
coefficient block. The earlier exact construction gives

    d eta=0, dS=v_B*eta,
    Z=H tensor eta+tau tensor S,
    W=H^2 tensor eta/alpha,
    d(sZ+s^2 W)+(sZ+s^2 W)^2=0.                         (1)

In particular tau^2=tau*H=0 strictly. The earlier signed interaction
note gives the full conventions and the proof of (1); those constructing
proofs are not independently rechecked here.

## 2. Cross maps supported in coefficient degree zero

Let F0:L^q to B^p be any B-linear map, and G0:B^p to L^q any B-linear
map. They give closed degree-zero comparison maps on Q supported only
in homological degree zero. For F0 this uses F0*dQ1=0; for G0 the free
source has no positive resolution terms. Put

    T0=[[0,F0],[G0,0]], T_j=0 for j>=1.                 (2)

Then dT=0. Also

    eta*T=0                                            (3)

as a complete comparison sequence, because every component would use
T in a positive source degree. The other composition T*eta need not
vanish. Thus (3) includes the dual map h=(x_B,z_B), whose opposite
composition with eta required a nonzero homotopy in the previous test.

The degree-one element X_T=tau tensor T is closed. From (3) and the
strict A-side identities,

    X_T^2=0,
    X_T Z=Z X_T=0,
    X_T W=W X_T=0.                                     (4)

For example X_T Z has factors tau*H or tau^2, while Z X_T has factors
eta*T or tau^2. The same reasoning handles W. These are literal zero
matrix sequences, not merely zero classes in Ext.

Consequently

    Delta(s,r)=sZ+s^2 W+r*tau tensor T                  (5)

satisfies the Maurer--Cartan equation exactly. One may use independent
parameters for F0 and G0, or finitely many such cross maps: every product
between their perturbations contains tau^2 and is zero. The coefficient
products F0 G0 and G0 F0 themselves need not vanish. In particular the
unweighted evaluation f(e1)=v_B is allowed; its A-side factor makes the
full product zero.

## 3. Explicit ordinary presentation

For p=q=1 order Q0 as B followed by the two free generators covering L.
Two useful choices are

    F0=f=(v_B,y_B), G0(1)=e1,
    T0=[[0,v_B,y_B],[1,0,0],[0,0,0]],

or

    F0=h=(x_B,z_B), G0(1)=e1,
    T0=[[0,x_B,z_B],[1,0,0],[0,0,0]].                  (6)

These introduce both directions. The exact total resolution is ordered
as

    F_n=direct_sum_(j=0)^n P^(n-j) tensor Q^j,

with j increasing and the P basis first within each block. Start from
the pure-cone differential in the preceding signed interaction note.
For i=n-j>=1, its block to the same j in F_(n-1) is

    D_A(2^(i-1)) tensor I+s*tau_(i-1) tensor S_j
      +r*tau_(i-1) tensor T_j.                         (7)

Only j=0 has a new T term. Its block to j-1, for j>=1, is unchanged:

    (-1)^i [I tensor dQ_j+s*H_i tensor eta_(j-1)
                    +(s^2/alpha)*H_i^2 tensor eta_(j-1)]. (8)

In (7)--(8), Q1 to Q0 uses D_B(alpha) with a zero free row; its eta
matrix has lower-left x_B in the L rows. All positive coefficient
degrees have two-by-two blocks as specified in section 1. At alpha=2,
S_j has scale one and the last term in (8) has coefficient s^2/2.
Equations (7)--(8) specify every differential and, in particular, an
ordinary six-generator, ten-relation presentation at p=q=1.

## 4. Flatness, regular-target Ext, and minimality

The strict identities prove that (7)--(8) form a complex, but exactness
also needs justification. Root's shifted filtration gives it uniformly.
Give the ring variables degree one, the free coefficient generators
degree minus one half, and the L generators degree zero. Equivalently
double all degrees and use integer shifts minus one and zero.

Every map L to B has coefficient degree at least one, so F0 has shifted
internal degree at least one half. Every map B to L has coefficient
degree at least zero, so G0 also has shifted degree at least one half.
Tau has degree zero; Z has degree one and W degree two. Therefore
every perturbation in (5) strictly raises internal degree.

The original tensor resolution is the associated graded of (7)--(8),
and every term has a finite filtration. Successive lifting through it
proves exactness in positive homological degrees over the polynomial
parameter ring and at every specialization. The cokernel has a finite
filtration with constant associated graded and is free over the
parameter ring. This is an ordinary flat module family.

The dual filtered complex likewise has the original dual as associated
graded. Its positive cohomology vanishes by the recorded regular-target
vanishing of the induced module. Thus all specializations satisfy

    Ext_R^n(M_(s,r),R)=0 for n>0.                       (9)

Every differential entry remains in rad R, so these resolutions are
minimal, of ranks

    rank F_n=2p+4q(n+1).

The smallest mixed instance has length192 over R96 and initial ranks
6,10,14. Every specialization is nonprojective.

## 5. Both first-order coupling classes are nonzero

At s=r=0 write X=U tensor_D B and Y=U tensor_D L. The minimal D-complex
for RHom_(A_D)(U,U) contains the two-term block [D --epsilon--> D] in
degrees zero and one. For the cross Hom complexes it gives respectively

    Hom_B(L,B)/v_B Hom_B(L,B) in Ext_R^1(Y,X),
    L/v_B L in Ext_R^1(X,Y).                            (10)

The first assertion uses Ext_B^{>0}(L,B)=0; the second uses projectivity
of the B source. The class tau tensor F0 maps to F0 in the first
quotient, and tau tensor G0 to G0(1) in the second.

The linear dual maps f,h are not v_B multiples in Hom_B(L,B), whose
lowest degree is one. A top vector e1 is not in v_B L. Therefore both
classes in (6) are nonzero. The original projector onto X cannot lift
to the first-order simultaneous deformation with both cross parameters
nonzero: its commutator with that deformation has these nonzero off-
diagonal Ext components. This proves a genuine change of the previous
direct-summand structure near the origin. No blanket assertion of
ordinary indecomposability at every scalar specialization is made.

There is now a separate native check at alpha_B=2 and the pure-cone
specialization s=1. The canonical agent's
[native cross-Ext record](../../../results/commutative-auslander-reiten/js-mixed-cone-cross-ext.md) compute both cross
Ext^1 dimensions as69 and both cross Ext^2 dimensions as64. They verify
that tau tensor h and tau tensor e1 are nonzero classes there as well:
adding the indicated cocycle increases the two boundary ranks from59
to60 and from251 to252. The first two comparison components have zero
mutual products. That last finite check calibrates the displayed maps;
the all-degree zero product is the strict tau^2 identity in section 2.

## 6. The entire positive filtered family is nonrigid

The structural agent independently developed the appropriate half-shift
filtered Ext estimate. Its full constructing proof is in

[the positive filtered obstruction](2026-10-27-162644-positive-filtered-mixed-obstruction.md),

especially its shifted tables, finite-filtration argument and signed
family application. With the same free shift minus one half it gives
for every strictly positive filtered deformation of this seed

    dim Ext_R^1(M',M')
      >=43p^2+44pq+227q^2+1.                            (11)

This includes every specialization of (5), every choice of the cross
maps in section 2, and arbitrary further strictly positive corrections
retaining the same associated graded module. At p=q=1 it gives315.
This is that agent's `proved/agent` conclusion, preserved without a
new independent audit; no native Ext dimension is substituted for it.

Thus the new two-sided coupling really exists, satisfies the independent
regular-target requirement, and changes the original splitting, but it
does not achieve rigidity. The obstruction applies to the whole filtered
class, not just one failed parameter value. Another positive cross-term
correction cannot evade it. A subsequent construction must change the
degree-zero linear part or another hypothesis of the filtered bound.

The native cross-space certificate is complete. Its finite scope is separate from the all-parameter argument (11).

## Canonical implications

Genuine bidirectional coupling and all-order integration are available in arbitrary multiplicity, but the whole specified positive filtered class remains nonrigid. Another positive correction cannot remove the obstruction. The construction is not an ARC witness or a universal positive proof.
