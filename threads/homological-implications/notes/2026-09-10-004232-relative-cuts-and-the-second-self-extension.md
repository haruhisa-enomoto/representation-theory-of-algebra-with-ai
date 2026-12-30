# Relative cuts and the second self-extension

Date: 2026-09-10T01:04:12+09:00
Agent: /root
Status: proved/agent
Provenance: /root/fresh_arc_route proved the preservation criteria and Ext quotient. /root/fresh_gsc_route and /root independently audited the actual core cancellation, both long exact sequence calculations and the bimodule-top consequence.

## 1. Actual hypotheses retained

Let T be a finite left Wakamatsu tilting module over a finite-dimensional
algebra A over any field, with pd_A T finite. Let X be the non-add(T)
part of a late regular cokernel in the c=1 case of HI104. Thus X has
finite projective dimension, belongs to both positive T-perpendiculars,
has an actual Hom_A(-,T)-exact add(T)-coresolution, and

    Ext_A^q(X,X)=0 for q>=2.

Take L,V in add(X), a monomorphism f:L->V, and Y=coker f. Impose the
additional, explicit relative-exactness condition

    Hom_A(V,T) -> Hom_A(L,T) is onto.                 (1)

This is not asserted to follow from f being a monomorphism or a trace
evaluation. Under (1), Y retains finite projective dimension, both
positive T-perpendiculars and an actual Hom_A(-,T)-exact add(T)-core.
The finite-pd bound is

    pd_A Y <= max(pd_A V, pd_A L+1).

Also thick(L direct_sum Y)=thick(L direct_sum V). If X is generated
by L,V, this preserves relative generation while retaining L; it does
not prove that Y alone generates the original relative category.

An actual trace operation fits this setup only if a finite right
add(U)-approximation f:L->V, L in add(U), is monic and satisfies (1).
Its image is then the trace of U in V. Neither condition is automatic.

In the canonical GSC specialization T=DA (with the appropriate left
base), T is injective, so (1) is automatic for every monomorphism.
Thus a monomorphism between add(C_n) objects does preserve the required
core and both perpendicularities in that case. Its remaining
second-extension obstruction below is not explained away by a lost
coresolution. This does not make the trace evaluation itself monic.

## 2. Why the actual T-core survives

Write the original cores as L->T_L^0->T_L^1->... and
V->T_V^0->T_V^1->..., with all terms in add(T). Extend f to a map
of these cores using the left Ext-perpendicularity of all their
cokernels. The cone has first term T_L^0 in degree -1, next term
T_V^0 direct_sum T_L^1 in degree zero, and cohomology Y only in
degree zero.

The map out of T_L^0 is split monic. To prove this, take any map
g:T_L^0->T with T in add(T). Restrict g to L. Condition (1) extends
the restriction to V, and Ext_A^1(V_1,T)=0 extends it further to
T_V^0. Subtract its composition with the lifted map T_L^0->T_V^0.
The remainder vanishes on L, so factors through L_1. Since
Ext_A^1(L_2,T)=0, this remainder extends to T_L^1. Therefore every
g factors through the first cone map. Apply this with T=T_L^0 and
g the identity to obtain a retraction.

Cancel this split first term. The remaining degree-zero term is a
direct summand of T_V^0 direct_sum T_L^1, hence is in add(T). The
result is an actual add(T)-coresolution of Y. Applying Hom_A(-,T)
to the cone is exact in the required degrees: the endpoint cores
are Hom(-,T)-exact and (1) supplies the remaining initial surjection.
The cancellation therefore preserves Hom(-,T)-exactness. Equivalently
the cokernels are in the left Ext-perpendicular of T by the same
long exact sequences. Finally Ext_A^{>0}(T,Y)=0 follows from the
short exact sequence and the two endpoint perpendicularities.

This is a finite-term cancellation in an explicit core. It does not
infer quotient closure merely from membership in a perpendicular
category, or apply an arbitrary injective-summand cut from HI95.

## 3. The exact new highest self-extension

Use f_* for pushout in the second variable and f^* for pullback in
the first. Two long exact sequences give

    Ext_A^2(Y,Y)
      = Ext_A^1(L,V) /
          ( f_* Ext_A^1(L,L) + f^* Ext_A^1(V,V) ).    (2)

Moreover Ext_A^q(Y,Y)=0 for all q>=3. Neither statement requires
(1), nor self-orthogonality of L or V in degree one; the monomorphism
and the original higher-Ext vanishing suffice.

Indeed applying Hom(L,-) gives

    Ext_A^1(L,Y)=Ext_A^1(L,V)/f_*Ext_A^1(L,L),

because Ext_A^2(L,L)=0. Applying Hom(V,-) makes
Ext_A^1(V,V)->Ext_A^1(V,Y) onto, and gives Ext_A^q(V,Y)=0 for q>=2.
Finally applying Hom(-,Y) identifies Ext_A^2(Y,Y) with the cokernel
of Ext_A^1(V,Y)->Ext_A^1(L,Y). These are exactly the two terms in (2).
For q>=3, the adjacent groups Ext_A^(q-1)(L,Y) and Ext_A^q(V,Y)
both vanish.

Thus retaining the degree-one range under such a quotient requires
the concrete surjectivity in (2). In particular if both L and V are
fully self-orthogonal but Ext_A^1(L,V)!=0, then

    Ext_A^2(Y,Y)=Ext_A^1(L,V)!=0.                     (3)

This is a statement about the whole module Y. It does not assert that
Y is indecomposable or that the new group is a loop on one summand.

## 4. A top-Ext edge cannot be removed by a radical trace cut

Write Q=End_A(X)/[add(T)] and H=Ext_A^1(X,X), with both ordinary
Yoneda actions. The ideal of add(T)-factorizations annihilates H
because X belongs to both T-perpendiculars, so these are actual
Q-bimodule actions. Let J_Q=rad Q and

    H_top=H/(J_Q H+H J_Q).

Suppose L,V use disjoint indecomposable types of X. Every matrix
entry of f lies in the corresponding radical block of End_A(X),
and hence of Q. Consequently the two images in (2) vanish in the
corresponding matrix block of H_top. There is a surjection

    Ext_A^2(Y,Y) -> (H_top)_(target V, source L).      (4)

Here repeated summands are handled by the usual finite matrices;
use the additive extension of the GLOBAL quotient map H->H_top to
add(X). This does not replace the global radical quotient by the
possibly different top for a smaller selected corner. Equation (4) is a
quotient statement, not a replacement of Ext by only its radical top.

Any nonzero top-Ext edge crossed by the trace cut therefore forces
a nonzero degree-two extension after the cut. No choice of f's
radical coefficients can remove that obstruction. This conclusion
does not require division endomorphism rings or vanishing degree-zero
maps between distinct types.

If Q/rad Q is split semisimple, the canonical identity HH_0(Q,H)=0
has a useful interpretation here. It surjects onto
HH_0(Q/rad Q,H_top), so the diagonal simple-block components of H_top
vanish. Since H!=0, bimodule Nakayama gives H_top!=0. Thus there is
a nonzero cross-type top edge. A trace cut directed across such an
edge either fails a required preservation hypothesis or necessarily
leaves the c=1 range by (4). Over an unsplit field, the assertion
that all diagonal components vanish is not made.

Once (1) holds, taking further relative cosyzygies cannot remove the
new degree-two group. If Y_j is the j-th cokernel in the constructed
T-core, two dimension shifts using both T-perpendicularities give

    Ext_A^q(Y_j,Y_j)=Ext_A^q(Y,Y), q>0.

Thus the obstruction persists along that entire actual core.

## 5. The epimorphism-kernel alternative

There is also an actual submodule operation. Suppose f:L->V is instead
an epimorphism in add(X), and put K=ker f. Then

    pd_A K <= max(pd_A L,pd_A V-1).

The module K belongs to the left positive T-perpendicular and has an
actual T-core without any further assumption. Indeed embed L into
its first core term T_L^0. The quotient T_L^0/K fits into

    0 -> V -> T_L^0/K -> L_1 -> 0.

Its endpoints have T-cores, so the extension horseshoe gives a T-core
of this quotient. Splicing K->T_L^0 gives the required core of K,
and the first short exact sequence is Hom(-,T)-exact because that
quotient belongs to the left T-perpendicular.

The additional necessary and sufficient condition for K to belong
also to T's right positive perpendicular is

    Hom_A(T,L) -> Hom_A(T,V) is onto.                 (5)

Higher target Ext vanishing follows automatically from the endpoints;
the cokernel in (5) is precisely Ext_A^1(T,K).

The same second-extension formula holds:

    Ext_A^2(K,K)
      = Ext_A^1(L,V) /
          ( f_* Ext_A^1(L,L) + f^* Ext_A^1(V,V) ),
    Ext_A^q(K,K)=0 for q>=3.                          (6)

For a direct verification, target dimension shifting identifies
Ext_A^2(L,K) with Ext_A^1(L,V)/f_*Ext_A^1(L,L), and
Ext_A^2(V,K) with Ext_A^1(V,V)/f_*Ext_A^1(V,L).
Source dimension shifting then expresses Ext_A^2(K,K) as the cokernel
of Ext_A^2(V,K)->Ext_A^2(L,K), since Ext_A^3(V,K)=0.
This gives (6); the same sequences give all higher vanishings.

Thus the top-edge obstruction from Section 4 also applies to these
kernels. Once (5) holds, it persists under all their subsequent
relative cosyzygies. This kernel operation never increases the
uniform original projective-dimension bound, but the displayed
inequality is not asserted to be a strict decrease.

For comparison, condition (1) for the monomorphism cut is also
necessary when requiring both perpendicularities: its cokernel is
Ext_A^1(Y,T). Therefore Sections 1--2 and this section give exact
preservation criteria for these two kinds of cuts, rather than
assuming the required perpendicular membership.

## 6. A narrower possible operation remains

The calculation does not forbid a cut opposite to a top-Ext edge,
or one for which the block in (4) is zero. Such a cut would still
need to satisfy the exact equality of images in (2), retain relative
generation in the required form, and reduce the FULL positive-Ext
support after decomposing the new module. None of these assertions
has been derived from the regular Wakamatsu hypotheses.

The kernel alternative can also avoid increasing projective dimension,
but needs an actual epimorphism and (5). Existence of a suitable
epimorphism opposite to the top-Ext support is not established.

For illustration of the first-degree bookkeeping, if L is in add(U)
with U fully self-orthogonal, a right add(U)-approximation makes
Hom_A(U,Y)=0 but leaves Ext_A^1(U,Y)=Ext_A^1(U,V). Also
Ext_A^1(Y,U) surjects onto Ext_A^1(V,U). Killing the degree-zero
trace therefore does not itself kill either of those positive
directions. If Y decomposes, these two surviving groups need not
belong to the same new indecomposable summand, so no extra graph
cycle is asserted from them alone.

This gives an actual quotient-preservation theorem and a new precise
obstruction to the natural trace operation. It does not provide a
universal quotient that reduces the cyclic component, or resolve
WTC, GSC or ARC. The hypotheses on X come from the [regular-tail identities](2026-09-09-220658-regular-tail-self-extensions-and-the-auslander-reiten-branch.md); the trace identity used in section 4 is proved in the [Wakamatsu localization note](2026-09-09-224608-wakamatsu-localization-and-highest-self-extension-traces.md). The core and long-exact-sequence calculations above are agent proofs, without a new literature claim or computational dependency.

## Canonical implications

Claim 110 records exact preservation conditions for these monomorphism and epimorphism cuts and their second-self-extension quotient. A cut across a nonzero top-Ext edge creates a persistent degree-two obstruction, even when it retains the actual core. Cuts in other directions remain possible; neither their existence nor a general rigidity-producing sequence of cuts is established.
