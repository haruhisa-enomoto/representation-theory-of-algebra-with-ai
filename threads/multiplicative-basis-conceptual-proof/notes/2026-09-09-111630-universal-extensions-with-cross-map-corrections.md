Date: 2026-09-09T11:16:30+09:00
Agent: Codex
Status: proved/agent; independent proof audit passed

# Universal extensions with nonzero cross maps

Let A be a finite-dimensional algebra over an algebraically
closed field k of arbitrary characteristic. Work with finite-dimensional
right modules. Let S be a brick and X,Y nonzero indecomposables satisfying
Hom_A(S,X)=Hom_A(S,Y)=0. Put R=End(X), T=End(Y),
E_X=Ext_A¹(X,S), E_Y=Ext_A¹(Y,S), and assume E_X≠0.

Let W be the universal extension

0→S⊗D E_X→W→X→0

defined by the canonical tensor in E_X⊗D E_X. The [direct universal-extension argument](2026-09-09-105135-combining-orthogonal-extension-endpoints.md) gives a surjective algebra map End(W)→R with
square-zero kernel Hom_A(X,S⊗D E_X), so W is indecomposable.

Define a map

ρ:Hom_A(Y,X)→Hom_k(E_X,E_Y),   ρ(h)(e)=h^*e.

Make Hom_k(E_X,E_Y) an R-T bimodule by

(r·g)(e)=g(e r),   (g·t)(e)=g(e)t.

Then im ρ is a subbimodule: left multiplication corresponds to composing
h with r:X→X, and right multiplication to composing h with t:Y→Y.
Put C_XY=coker ρ, with this bimodule structure.

## The exact cokernel and the surviving Hom obstruction

There is a natural injection

C_XY → Ext_A¹(Y,W)

whose image is stable under End(W) and End(Y); the left action factors
through the surjection End(W)→R. Indeed, the Hom long exact sequence
of the displayed extension contains

Hom(Y,X)→Ext¹(Y,S⊗D E_X)→Ext¹(Y,W).

Identifying the middle term with D E_X⊗E_Y≅Hom_k(E_X,E_Y), the first
map sends h to the pullback of the canonical tensor, namely the linear
map e↦h^*e. This is exactly ρ. Exactness yields the injection of its
cokernel. Naturality and preservation of the displayed kernel by every
endomorphism of W give the stated actual endpoint actions.

On the other hand, applying Hom(−,Y) yields the exact identification

Hom_A(W,Y)≅Hom_A(X,Y),

because Hom(S,Y)=0. Thus the condition Hom(X,Y)=0 remains necessary
for this particular pair W,Y to be a detector; universal extension has
not removed these forward maps. No vanishing of Hom(Y,X) is needed.

If Hom(X,Y)=0 and C_XY is nonuniserial as an R-T bimodule, then W,Y
is a corrected detector. The actual submodule action is equivalent to the
R-T action, since the map from End(W) is onto and its kernel acts by zero.
Its families have lengths q(dim E_X·length(S)+length(X)+length(Y))
for every q≥1. This is a sufficient condition; C_XY need not exhaust
Ext¹(Y,W), so its uniseriality is not a negative verdict on that pair.

Retaining Hom(X,Y)=0, there are two usable sufficient tests. First,

dim E_X·dim E_Y−rank ρ > max(dim R,dim T)

implies nonuniseriality of C_XY by the one-sided uniseriality bound for
local endpoint bimodules. Second, suppose E_X and E_Y are uniserial on
their right sides, both of dimension at least two. In
M=D E_X⊗E_Y let J be the radical of R⊗T^op. If im ρ⊂J²M,
then the first radical layer of M/im ρ still has dimension two, as in
the previously checked tensor-filtration argument. This also gives a
detector, even when ρ is nonzero.

## A direct example with a nonzero correction term

Let Q have vertices 1,2,3, loops a at 1 and c at 2, and arrows
h:1→2, β:1→3, δ:2→3. Use path-order products and relations

a²=c²=0,   ah=hc,   hδ=aβ.

Call this algebra A. Its corners have bases

A_11=(1,a), A_22=(1,c), A_33=(1), A_12=(h,ah),
A_13=(β,aβ), A_23=(δ,cδ),

and all remaining corners vanish. In particular dim A=11. The relations
give ahδ=hcδ=0, so the listed products close. For an independent model,
take B=R_2⊗k(1→2), where R_2=k[t]/t², and the right B-module
X_0=(R_2→R_2) with arrow map multiplication by t. The triangular algebra
with diagonal blocks B,k and bridge D X_0 has exactly the displayed
presentation and corner bases: h acts on the bridge by the dual of t.
This verifies independence as well as spanning. Every corner is uniserial
under its endpoint actions, so A is distributive by the ideal-component
lattice argument. Minimal representation infinity is not asserted.

Let S=S_3. Inflate the two right B-projectives to A:

X=(R_2,R_2,0; h=id),   Y=(0,R_2,0).

Both have dual-number endomorphism rings. Their Hom spaces satisfy
Hom(X,Y)=0, while Hom(Y,X) has basis h,hc and dimension two.
Also Hom(S,X)=Hom(S,Y)=0.

For i=1,2, the A-projective cover of the inflated B-projective has
kernel e_i(D X_0), a two-dimensional sum of S. Maps from that cover
to S are zero, so Ext_A¹(X,S)=(X_0)_1=R_2 and
Ext_A¹(Y,S)=(X_0)_2=R_2, naturally as right endpoint modules. Pullback
along h is multiplication by t between these two spaces, and pullback
along hc is zero. Thus im ρ is the one-dimensional space spanned by
m_t:R_2→R_2, x↦tx; the correction is nonzero.

Write g_ij for the linear map taking the jth basis vector to the ith,
with the basis (1,t) indexed by 0,1. In M=Hom_k(R_2,R_2), left t
acts by precomposition and right t by postcomposition. The element g_01
generates M under the two actions. Its left and right images are g_00
and g_11, and their mixed image is g_10=m_t. Thus

JM=span(g_00,g_11,g_10),   J²M=k g_10=im ρ,   J³M=0.

Consequently C_XY has dimension three and a two-dimensional radical,
with radical square zero. It is nonuniserial even after the cross-map
correction. The universal extension W is precisely e_1 A: its spaces
are R_2 at vertices 1,2,3, with h=β=id and δ=t. It has length six.
The pair W,Y gives affine families of length 8q for every q≥1.

In this example the cokernel is the entire Ext_A¹(Y,W). Indeed,
Ext_A¹(Y,X)=0: the projective cover of Y has a kernel supported at 3,
while X has zero space there. The long exact sequence therefore has
no further term contributing to Ext¹(Y,W). Both endpoint endomorphism
rings of W,Y are R_2, so this entire Ext has whole top dimension one
and contains the two-dimensional radical detector.

The example verifies a nontrivial action of reverse Hom; it is not an
example in the minimal-infinite class and does not resolve universal
detection. Indeed, J_A²=span(ah,aβ,cδ) is nonzero and its quotient retains the
separated four-cycle 1+—2−—2+—3−—1+. The
[separated-cycle criterion](2026-09-09-102525-simple-extension-detectors-from-separated-cycles.md)
therefore proves this proper quotient representation-infinite.

## Dependencies and scope

The proof uses the directly proved universal-extension endomorphism
description, the elementary long exact sequence for Hom and Ext,
the [local-bimodule numerical bound](2026-09-09-102525-fixed-endpoint-extension-orbits-and-nonuniseriality.md),
and the [refined extension embedding](2026-09-09-094028-extension-subbimodules-and-ambient-radical-loss.md).
No classification, no-gap, BT, standardness, covering, computation, or
characteristic restriction is used. The remaining task is universal
extraction; this theorem permits nonzero reverse maps but does not remove
the forward Hom obstruction or handle all finite torsion configurations.

## Canonical implications

The bounded result and its scope passed an [independent audit](2026-09-09-111630-independent-audit-of-universal-extensions-with-cross-map-corrections.md).
Reverse Hom maps can be retained through the cokernel. Forward Hom
vanishing and universal extraction remain separate requirements; the active
detector proposal is still open.
