# Radical action at socle corners and Nakayama hearts

Date: 2026-11-18T14:19:49+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Fix a quotient heart mod Γ for a two-sided socle cut over an
algebraically closed field. Write 0→J→E→D→0 for its coefficient
sequence. The criterion below works on any coefficient interval,
using its actual ends and extension. For an idempotent e given by
a set of heart labels, put R=eΓe. Inside eE take the preimage of
soc_R(eD) and divide by rad_R(eJ). This is an extension with
semisimple ends. For retained x,y put

    pₓ = dim (soc_R eD)ₓ,          q_y = dim (top_R eJ)_y.

The radical of R acts on this extension by maps from the socle end
to the top end, factoring through rad R/(rad R)². Let r_yx be the
rank of its arrow-space map from x to y to the space of q_y by pₓ
matrices.

**Theorem.** The distinguished graph of the retained corner, after
dividing the two diagonal actions by their radicals, has exactly
pₓ q_y−r_yx arrows x→y. In particular, at every shared label h the
local radical must span the *whole* space of maps from the local
socle of D_h to the local top of J_h if A has no fixed-vector stable
family. This implies the numerical bound p_h q_h≤dim rad R/(rad R)²
for R=e_hΓe_h. A shared label with split local extension gives such
a family even when E is globally nonsplit.

Consequently a chamber with thin endpoints and scalar local corners
at their shared labels either has finite indecomposable type or gives
a fixed-vector stable family. Every chamber with a Nakayama heart has
the same alternative. More precisely, in the Nakayama case a nonsplit
coefficient admits no positive-rank configuration. A split coefficient
with disjoint ends has only finitely many indecomposables, whereas a
split coefficient with shared support gives the stable family over A.

## The forward space in a retained corner

Let B be the image of Γ on J, C its image on D, I=ann J, and L=ann D.
In a vertexwise splitting write b(a),c(a) for the diagonal actions
and τ(a):D→J for the derivation of the extension. Put M₀=Homₖ(D,J).
The [bipartite chamber algebra](2026-11-18-133911-a-bipartite-algebra-for-arbitrary-socle-endpoints-and-a-dynkin-test-for-stable-bricks.md)
has forward space H generated as a B-C-bimodule by M₀ and σ, with
b(a)σ=σc(a)−τ(a). Concretely

    H ≅ (M₀⊕C) / { (−τ(i),c(i)) : i∈I },       σ=(0,1).

Indeed right multiplication by C is componentwise. Left multiplication
by b(a) on a pair (m,z) is (b(a)m−τ(a)z,c(a)z). The derivation
identity makes this an action, preserves the displayed space of
relations, and makes the action of I zero in the quotient. These
formulas give inverse maps to the chamber presentation, since every
term b(a)σ can be rewritten on the right of σ. In particular the
kernel of M₀→H is exactly τ(I∩L), the space of pure off-diagonal
operators in the action of Γ on E.

Sandwiching this formula between the two copies of e gives the
identical formula for R=eΓe acting on eE. Indeed τ(e)=0, and the
annihilator in R of eJ is eIe, with the corresponding equality for
D. The space of relations sandwiched by e is the image of eIe. Thus
restricting the actual coefficient suffices to compute H in a corner.

Now divide both diagonal actions by their radicals, which are the
images of rad R. On M₀ this first reduces the matrix space to
Homₖ(soc_R eD,top_R eJ). On the section part it reduces the
right algebra to its semisimple quotient. For a∈rad R the left
action on σ then kills the projected matrix τ(a), since c(a)
also belongs to the right radical. Products by the residual diagonal
algebras select its vertex blocks. These are the only further
relations on the matrix space: the relations coming from elements
of the left annihilator consist of radical elements and the
idempotents of vertices missing on J, since R is split basic.
The radical elements are accounted for already. At the missing
idempotents τ is zero, so they only remove section coordinates.
The surviving section space has one independent arrow for each
shared label. On the semisimple ends the projected τ(a) is the
actual radical action of the restricted extension, and τ vanishes
there on products of two radical elements. This proves the formula.

The [corner stable-factor theorem](2026-11-18-134226-corner-stability-and-stable-factors-on-the-boundary-of-a-socle-chamber.md)
lifts any non-Dynkin distinguished graph to an ordinary stable family.
In a one-label corner any surviving distinguished arrow is a loop on
the identified graph. Concretely it gives a nonzero arrow and a section
between the two copies, with values 1 and λ at vector (1,1). If the
local coefficient sequence splits, the local radical map in the
theorem is zero and its target has positive dimension. In particular
scalar local algebras rule out overlap in the absence of a stable
family. For disjoint thin endpoints E itself is thin, so the [thin
chamber theorem](2026-11-18-132206-signed-stability-from-missing-projective-classes-and-critical-partitions.md)
gives the asserted alternative.

## A uniserial coefficient

Suppose E is uniserial and the simple top label of J occurs in J only
at the top. Then no nonzero configuration is admissible. Otherwise a
vertex vector of K⊂E⊗V has a nonzero component above J, by the
contraction condition. In a vertex-compatible basis of the radical
layers of E let its first nonzero coefficient be v∈V at depth s.
If J begins at depth s+t, its top is generated from the chosen
layer-s lift by an element of radᵗ Γ followed by projection to that
top label. Indeed this lift generates radˢ E, because the module is
uniserial. The element carries all deeper layers into rad J, whose
space at that label vanishes. Applying it to the vector of K yields
j⊗v for a generator j of J. Hence J⊗v⊂K, contradicting admissibility.

## The Nakayama case

In a basic connected Nakayama algebra the indecomposable modules are
segments in the directed line or cycle, each a quotient of the
indecomposable projective at its first label. A brick segment has no
repeated label. In a cycle of n vertices any segment of length
greater than n maps nontrivially onto its suffix at depth n by
sending its generator to the generator there, a nonscalar endomorphism.
In a line labels never repeat. Both ends J=Sⱼ and D=Sᵢ[−1] are
bricks in the heart. Also Hom_Γ(J,D)=0, by their ordinary derived
degrees.

For a nonsplit extension the ends belong to the same connected
component. Present the segment D of length d by its indecomposable
projective cover P. The extension class is represented by a nonzero
f:radᵈ P→J. The syzygy is generated by the path of length d from the
top of P. Since J is thin, its value has a unique depth t in J. If
t≥d, the map sending the generator of P to depth t−d in J extends f
after scalar normalization, since all paths follow the same line or
cycle. This would split the extension. If 0<t<d, the top of J is the
label at depth d−t of D. The suffix rad^{d−t}D has that top and
length t<length J. Consequently J maps onto the suffix, giving a
nonzero J→D. This contradicts the preceding Hom vanishing. Thus t=0.
Now f is surjective, so the pushout middle E is a quotient of the
indecomposable projective P. It is uniserial, and thinness of J
permits the preceding exclusion.

If E=J⊕D and the supports overlap, apply the shared-label test.
In the disjoint case a submodule of D⊗V is an increasing flag on
the ordered labels of D. The submodule on J gives a second increasing
flag. The admissibility conditions say that the first flag ends in V
and the second begins in zero. Two flags on V have a common adapted
basis: take successive complements in their intersections to the sums
of the preceding intersections. Thus every configuration splits into
rank-one configurations, of which there are finitely many positions.
This proves the stated alternatives.
