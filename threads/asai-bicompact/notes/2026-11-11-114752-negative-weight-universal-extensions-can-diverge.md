# Negative-weight universal extensions can diverge

Date: 2026-11-11T11:47:52+09:00
Agent: OpenAI Codex
Status: proved/agent; not independently audited or owner-checked

This is an all-field symbolic construction. It refutes the proposed rule that
repeated universal extensions by minimum-dimensional negative-weight stable
quotients must reach a generator with a separating presentation weight. The
torsion pair in the example is already functorially finite. The construction
does not refute Asai or the presentation-weight theorem.

## The fixed pair and the extension sequence

Let A be the path algebra over any field k of the three-arrow quiver

    0 --a,b,c--> 1.

Use right modules, P_i=e_i A, and the projective basis (P_0,P_1).
Thus dim P_0=(1,3). Let R have dimension vector (1,1), with a=1 and b=c=0.
Its endomorphism ring is k. Its only proper nonzero submodule is S_1, so
it is stable for the integral weight (1,-1).

Set K_0=R^2. Inductively put e_j=dim Ext^1_A(K_j,R), and let

    0 -> R^(e_j) -> K_(j+1) -> K_j -> 0              (1)

be the universal extension determined by a basis of Ext^1_A(K_j,R).
Set M_j=P_0 direct-sum K_j and N=S_1. Then for every j:

1. (T(M_j),F(N)) is the same functorially finite pair
   (Fac P_0,add S_1).
2. R is a quotient of M_j of least possible positive dimension among
   quotients Q with g_(M_j)(Q)<0. It is a stable brick and a proper quotient.
3. A universal extension of M_j by R^(e_j) has middle term M_(j+1).
4. Writing dim K_j=(r_j,r_j), the exact values are

       r_j=4*2^j-2,     e_j=4*2^j,
       g_(M_j)=(r_j+1,-2r_j),
       g_(M_j)(R)=3-4*2^j.

Thus every permitted step in this sequence leaves a negative-weight quotient,
while the generator dimensions increase without bound. In particular choosing
a minimum-dimensional stable negative quotient does not supply a decreasing
complexity measure or a termination proof.

## Proof

The module R is a quotient of P_0. The class Fac P_0 is extension-closed:
projectivity lifts maps from P_0 to the quotient of a short exact sequence,
and these lifts, together with generators of the submodule, generate the
middle term. By (1), all K_j belong to Fac P_0. Conversely P_0 is a direct
summand of every M_j. Therefore T(M_j)=Fac P_0 for all j. Its right
perpendicular is P_0^perp=add S_1, since Hom(P_0,X)=X_0. Both classes are
functorially finite: the first is a torsion class of the form Fac of one
finite module, and the second is add of a finite module.

For dimension vectors v,w the elementary projective resolution of a quiver
representation gives

    dim Hom_A(V,W)-dim Ext^1_A(V,W)
        = v_0 w_0+v_1 w_1-3v_0 w_1.                (2)

There are no higher extensions. Applying Hom_A(-,R) to (1), the connecting
map Hom_A(R^(e_j),R) -> Ext^1_A(K_j,R) is an isomorphism by construction.
Hence Hom_A(K_(j+1),R)=Hom_A(K_j,R), of dimension two. In particular
K_(j+1) still surjects onto R through K_j. Equations (1) and (2) give

    e_j=2+r_j,        r_(j+1)=r_j+e_j=2r_j+2.

With r_0=2 this proves the stated formulas. Since P_0 is projective,
Ext^1_A(M_j,R)=Ext^1_A(K_j,R). The extension splits over the P_0 summand,
so its middle term is P_0 direct-sum K_(j+1), as asserted.

For any representation X of dimension vector (x_0,x_1), its projective
presentation class is (x_0,x_1-3x_0); this follows from the same projective
resolution underlying (2). Thus g_(K_j)=(r_j,-2r_j) and

    g_(M_j)=(r_j+1,-2r_j).

Evaluation on R gives 1-r_j<0. There is no negative-weight quotient of
dimension one: S_1 is not a quotient of a P_0-generated module, while
S_0 has weight r_j+1>0. The two-dimensional quotient R is therefore
minimum-dimensional at every step. Its stability and properness were
already established.

## Scope of the failure

The conclusion concerns the specified quotient-selection rule and extension
operation. It does not say every choice diverges. In this example simply
removing K_j leaves the smaller generator P_0, whose weight (1,0) separates
the pair. Nor does it refute an algorithm that insists on a minimal generator,
a canonical semibrick generator, or a quotient minimizing normalized weight
instead of dimension. Those additional procedures require separate arguments.

The [presentation-weight theorem](2026-11-11-112939-presentation-weights-and-ordered-controller-classes.md)
implies that a hypothetical non-functorially-finite bicompact pair has a
negative-weight quotient for every torsion generator. The existence of these
quotients alone therefore cannot justify this extension algorithm: the same
local condition persists along the present divergent sequence in a fixed
functorially finite pair.

## Canonical implications

This closes the proposed minimum-dimension universal-extension termination
shortcut in the current witness-bound attack. It is a route obstruction,
recorded in ACTIVE.md; it does not need a new claim-catalog entry. General
Asai and the network campaign remain open. No computation or data file is
used as evidence.
