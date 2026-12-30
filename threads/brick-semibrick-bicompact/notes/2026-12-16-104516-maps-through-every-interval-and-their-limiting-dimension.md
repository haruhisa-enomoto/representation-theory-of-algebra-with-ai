# Maps through every interval and their limiting dimension

Date: 2026-12-16T10:45:16+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Continue with the [core 𝒳 and trace calculation](2026-12-16-104326-recovering-the-interval-limit-from-all-modules-at-the-cut.md)
in the minimum model over algebraically closed k. Use the strict
sector weights of
[Claim 102](2026-12-13-015418-images-of-tilting-modules-in-projectives-and-an-embedding-into-a-kronecker-category.md).
Thus g,l are nonzero integral sufficiently near θ in direction,
g strictly positive on nonzero objects of t and l strictly negative
on nonzero objects of f. Allow faces. Let U_g be the two-term
presilting of class g, M_g=H⁰U_g and N_g=H⁻¹νU_g, and likewise
for l. Use the original interval limit R and write b=b_R for
its common vector of limiting weights as in Claim 89. Write F
for the simple target and b_F for the corresponding vector.

Define, in ordinary module categories,

    I(l,g) = [𝒳](M_g,N_l) ⊆ Hom_B(M_g,N_l),    d_𝒳(l,g)=dim I(l,g).

Thus I is precisely the intersection of the spaces of maps
through the finite-module intervals H_i. Set

    C_g = f(R⊗_B fM_g),        Y_g = im(M_g → C_g).

These letters here refer to the core calculation. There is no
assumption about escape of the interval simples.

## Statement

The following formulas hold, with the index i on either side
taken sufficiently late at fixed l,g.

    I(l,g) = [fM_{u_i}](M_g,N_l) = [tN_{l_i}](M_g,N_l)
           = im(Hom_B(C_g,N_l) → Hom_B(M_g,N_l)).                (1)

The two factorizations in (1) can be used separately. In addition
I(l,g) is spanned by composites

    M_g → M_{u_i} → N_{l_j} → N_l                                 (2)

for all sufficiently late i,j independently. We have

    d_𝒳(l,g) = min { −l[V] : Y_g ⊆ V ⊆ C_g,  dim V < ∞ },          (3)
    g·b      = inf { −θ[V] : Y_g ⊆ V ⊆ C_g,  dim V < ∞ }.          (4)

There are opposite formulas obtained by duality. In particular the
dimension function is separately concave after homogeneous extension.
For lower l tending to θ along a segment with g fixed, its limit
is g·b. For upper g tending to θ with l fixed the limit is −l·b.
In the escape case C_g=R⊗_B M_g by the core identification, so
d_𝒳 is the rank of inserting R between D N_l and M_g in the
tensor formula of Claim 102.

For comparison the corresponding space of maps through **any one**
sufficiently long relative simple is independent of the choice of
that label, by the arrow independence in the proof of Claim 102.
It is the space through F-modules and has dimension d(l,g) there.
Thus

    d(l,g) ≤ d_𝒳(l,g) ≤ E(l,g),

where E(l,g)=hom_B(M_g,N_l). In particular for l=sθ+e, integral
with e≤0 and ‖e‖/s→0, the dimension gained by allowing the full
interval instead of a single long label, divided by s, tends to
g·(b−b_F). At a small weight cutoff the full interval is filtered
by long labels by [Claim 117](2026-12-16-095556-ordinary-filtrations-of-the-entire-tail-at-a-weight-cutoff.md).

## Finite tests

Each fM_{u_i} lies in H_i. The spaces [H_i](M_g,N_l) decrease
and stabilize by finite dimension, so the first factorization
space in (1) is eventually contained in I. To get the other
inclusion fix i late enough for Ext¹(M_g,V_i)=0. For an object
W in a sufficiently small interval we have W∈V_i and
Hom(tM_{u_i},W)=0. Lift any M_g→W to the right add M_{u_i}
approximation of W using its kernel in V_i. The approximation
factors through copies of fM_{u_i} as required. The opposite
argument with lower chambers proves the tN_{l_i} assertion.
For (2) use both approximation arguments on a common W in a
sufficiently small interval. Conversely the image of the middle
map in (2) belongs to V_i∩L_j^⊥. These classes are eventually
contained in any fixed H_k when both indices are late.

From (6) and (7) of the trace calculation we have an embedding
C_g→Z with Z and its quotient Z' in 𝒳, and any M_g→W with W∈𝒳
factors via C_g. Every map C_g→N_l extends to Z, since

    Ext¹_B(Z',N_l) ≅ D Hom_B(M_l,Z') = 0

by the two-term resolutions and M_l∈t. Here and below this
duality on arbitrary first arguments uses the finite terms of
the injective coresolution. This proves (1). When 𝒳=R-Mod
the first f in the definition of C_g is redundant and tensoring
kills tM_g, proving the special assertion. For the comparison
with F use the same tensor adjunction over F. In detail the
annihilator of the composites through an object W in
D N_l⊗_B M_g consists exactly of arrows acting by zero on W,
using the vector spaces Hom_B(M_g,W) and D Hom_B(W,N_l).
The arrow calculation of Claim 102 identifies this annihilator
for each sufficiently long W with the kernel of inserting F.

## The minimum

Every finite V⊆C_g lies in f, so hom(V,N_l)=−l[V] by the
presentation pairing since M_l∈t. This proves the upper bounds
in (3). Let V be the preimage in C_g of the trace of M_l
in C_g/Y_g. It is finite. Indeed any finite sum of the images
lies in Fac M_l, where θ is bounded below by a positive multiple
of dimension. Filter by quotients of M_l and use their finitely
many possible classes. Its preimage lies in f, bounding that sum
in dimension. The quotient C_g/V receives no maps from M_l by
Ext¹(M_l,Fac M_l)=0. Hence maps V→N_l extend over C_g by the
same duality as above, and are determined by their restrictions
to Y_g since Hom(M_l,N_l)=0. This proves equality in (3).
The opposite construction uses the algebra Bᵒᵖ and weights −l,−g.
Indeed (2) dualizes at the finite level, with the opposite
tilting and cotilting modules given by the dual coresolutions.
This gives the asserted concavity by taking infima of linear
forms separately.

## The limiting weight

Put X=(fM_g)[1], take l=sθ+e as above, and let Q(X) be the
trace of 𝒫 into X. The annihilator of I(l,g) in Hom_h(M_l,X)
under the pairing with Hom_B(fM_g,N_l) is the subspace of maps
with image in Q(X). Indeed this follows by testing composites
through Z∈𝒳, duality on Z and (4) of the trace calculation.
We identify I with its factorization through fM_g, using
Hom(tM_g,Z)=0.

Apply the [dimension limit for subfunctors](2026-12-16-041548-dimension-limits-for-images-and-powers-of-the-lifting-ideal.md)
to that subfunctor of Hom_h(−,X). The supremum of p on its
finite row images is exactly λ₁(X), the supremum for the ideal
𝒫 itself. Here p denotes the additive θ-length on h. Indeed the
trace is the directed union of the latter images in H, and maps
from h into it factor through a finite row image. Consequently

    lim d_𝒳(l,g)/s = p(X)−λ₁(X)
                   = lim hom_B(fM_g,tN_l)/s
                   = g·b.

For the middle equality use formula (3) of the dimension limit.
In the last equality every map M_g→tN_l kills tM_g eventually,
and its space has dimension g[tN_l] by Ext¹(M_g,t)=0. Now
[tN_l]/s tends to b by that same calculation.

Formula (3) gives (4) by approaching θ with e≤0. The infimum
at l/s is then at least the one at θ, and each fixed finite
V gives the matching upper limit after taking the infimum.
Along any segment to θ from the indicated sector the same
equality of limits holds by concavity and the upper estimate
for each fixed V. Use duality for the other variable. For the
difference with the F calculation use the corresponding minimum
of Claim 102 and the same coordinatewise argument.

## Canonical implications

The first-order test with the entire interval uses b_R even
in the stationary case. It leaves open whether the two spaces
of maps agree at all sufficiently close pairs of endpoints.
