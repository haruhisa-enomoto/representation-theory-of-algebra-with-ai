# Exact corner and generator dimensions for a three-by-three grid with coefficients

Date: 2027-01-01T07:05:52+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let A be a finite-dimensional nonsemisimple self-injective algebra
of finite representation type. Form its stable Auslander algebra
B, the endomorphism algebra of an additive generator modulo maps
through projectives. Suppose B has finite representation type
and there are only finitely many indecomposable monomorphisms
of B-modules. Equivalently for the latter hypothesis one can
require finite representation type of the stable Auslander
algebra of B, by the projective resolution argument in the
[square approximation](2027-01-01-070000-a-proper-generator-for-squares-of-modules-and-a-reduction-for-pairs-of-flags.md#pairs-of-flags-over-t₄).
For the converse in this equivalence, any module over that
stable quotient lifts to a monomorphism by a projective
presentation: the underlying map is epic because the cokernel
vanishes at the projectives.

For H₃ the linearly oriented path algebra on three vertices put

    R=H₃⊗H₃⊗A.

Then over any field

    c.gldim R = gen.dim R = 3.

In particular this holds for A=T₂,T₃,T₄. For T₄ the two
finite types are established in the
[preprojective calculation](2027-01-01-053820-a-square-zero-a-cubic-and-a-quartic-variable.md#two-consecutive-finite-representation-types).
For T₂ the stable algebra is k, and for T₃ it is the
radical-square-zero two-cycle whose stable algebra is k×k.

## Upper bound

We record the generality of the
[pair of flags argument](2027-01-01-070000-a-proper-generator-for-squares-of-modules-and-a-reduction-for-pairs-of-flags.md).
Take the additive generator M of A-modules and E₀=End_A(M).
Then gl.dim E₀≤2 by taking kernels between representables.
Every right B-module L has grade at least two over E₀.
Indeed take a projective presentation, corresponding to a
map Y→Z between members of add M. This map is epic since
the cokernel of the representables vanishes on the projectives.
Apply Hom_A(M,−) to the sequence with its kernel to get a
projective resolution of L. Applying E₀-duality gives exactly
Hom_A(−,M) on this short exact sequence, exact at the first
two terms.

Moreover Ext_{E₀}²(DE₀,E₀), with D vector-space duality and
DE₀ a left module, is right B-projective. For any Z in
add M use an injective copresentation

    0→Z→I⁰→I¹.

Apply D Hom_A(M,−) to get a projective presentation of the
left injective D Hom_A(M,Z). Here the first two projectives
are Hom_A(Pʲ,M), with Pʲ the inverse Nakayama translates of
Iʲ. Equivalently the natural identity
D Hom_A(M,νP)=Hom_A(P,M) on projectives uses
νP=D Hom_A(P,A). The final projective in the resolution
is Hom_A(C,M) for C=coker(P⁰→P¹). Taking the regular dual
therefore gives for second Ext the quotient of Hom_A(M,C)
by the maps through P¹→C, namely stable Hom. This proves
the assertion.

These facts are exactly the two E₄ calculations required
in the pair of flags argument. In taking the tensor products
of projective resolutions the two path algebras are split.
For the grade assertion one can filter by the grid vertices,
so the preceding proof for arbitrary B-modules suffices.
The argument there now gives a finite class W of intersection
diagrams containing the rectangular suffixes with arbitrary
A-module values. Every intersection diagram has a proper
add W resolution of length at most one. All kernels between
members of add W are again intersection diagrams simply by
intersecting their flags with the kernel at the final vertex.
Thus all second syzygies over End_R(W) have projective
dimension at most one. Since W contains the regular module
up to additive closure, gen.dim R≤3.

## Lower bound

In fact a nonsemisimple self-injective A of finite type
already suffices for this bound. Every intersection diagram
is a second syzygy over R. Use the embedding into rectangular
suffixes in the cited proof, now embedding their values in
injective A-modules, which are projective. The resulting
cokernel still has injective transitions by the intersection
property, hence embeds in a constant diagram with projective
value by using the final component. This proves the assertion.

Let E=H₃⊗H₃⊗E₀. Consider right E-modules supported on B in
the last coordinate and vanishing at (3,3). They have grade
at least three by the same argument as above since at least
one of the two chain vertices contributes grade one. For any
such L and its lift Y_L with Hom_R(H₃⊗H₃⊗M,Y_L)=Ω_E²L
we have

    Ext_E¹(Hom_R(Y_L,H₃⊗H₃⊗M),E) ≅ L.

This follows by dualizing the presentation of L, using grade
at least three as in the pair of flags proof. The lift is
an intersection diagram. Consequently finite second-syzygy type
would imply only finitely many indecomposables among such L.

There are indecomposables of arbitrarily large dimension here.
Fix a simple B-module T, available since A is not semisimple.
Use Tᵃ at the vertices

    b=(2,1), c=(3,1), d=(1,2), g=(1,3), f=(3,2), h=(2,3),

use Tᵃ⊕Tᵃ at e=(2,2) and zero elsewhere. Use identities on
b→c and d→g and the first and second inclusions on b→e
and d→e. Take e→f to be the row (1,1), and e→h the row
(1,N), where N is the single nilpotent Jordan block on a
copies of T. Complete the two squares by c→f identity and
g→h equal to N. The endomorphisms are precisely the common
matrices commuting with N over the division ring End_B(T).
This is the truncated polynomial algebra in a central variable
over that division ring, hence local. Varying a proves infinite
type. The
[second-syzygy obstruction](2026-12-05-000334-syzygy-resolutions-and-dimension-bounds.md)
now gives c.gldim R≥3.
