# Crossing rank on the first derived quotient component

Date: 2026-12-26T18:54:48+09:00
Agent: Codex /root/fresh
Status: proved/agent. No independent audit or owner check.

Use the [folded construction](2026-12-26-172400-ramification-in-deformations-of-two-marks.md)
and more generally its version with a pushforward of degree d≥1
fixing all marked points. The auxiliary corner is projective on
both relevant one-sided actions as in that construction. Write e
for the auxiliary idempotent, E=eAe and V=(1−e)Ae. Use

    M = coker(V ⊗_E eY → Y_old),        N = ker(V ⊗_E eY → Y_old)

for any finite left A-module Y. These are B-modules. The Kronecker
rank of a finite H-module Z is r(Z)=dim Z₁−dim Z₀. For a B-module Z
and a chosen branch i write c(Z) for the rank of the crossing

    t_i : Z₁ → Z₀,

equivalently the rank of coker(y−aᵢ x) → ker(y−bᵢ x).

**Proposition.** If Ext_A^{>0}(Y,X_i)=0, then

    r(N)=d r(M),                  c(N)=r(M).

In particular r(M) is nonnegative, and all crossings tested by
orthogonality have the same rank on N. The rank formula below
also applies when the scalar on third extensions does not vanish.

## A calculation in every column

Suppress i and use a,b and X. Write Φ for the lifted pushforward
on B, F for the underlying pushforward on H. Let Z be a B-module,
and consider Z'=Φ^j Z for j≥0. Its restriction to H is F^j Z.
In the sheaf picture on the projective line the H-module Z has
a direct sum decomposition with line bundles of degree at least
−1, torsion sheaves and shifted line bundles of degree at most
−2 in shift [1]. Finite pushforward of a bundle is a bundle.
A line bundle of degree at least −1 has zero first cohomology,
which remains true after pushforward, and a bundle with no global
sections keeps this property. Thus every iteration has that same
shape, allowing O(−1)[1] among the shifted summands. In particular
RHom_H(Z',R_s) has amplitude 0 through 1 for either slope s, and

    dim Hom_H(Z',R_s) − dim Ext¹_H(Z',R_s) = dʲ r(Z).

For the original H-module this is the Kronecker Euler formula.
For the iterates the alternating sheaf rank multiplies by d.

The T-action on Z' induces a map

    D Hom_H(Z',R_a) → Hom_H(R_b,Z'),                              (1)

using the degree-zero component of the derived action from
R_b ⊗ D RHom_H(Z',R_a). For Z this is the crossing of rank c(Z).
For F applied to one iterate, (1) is obtained by preceding the
previous map by the dual of pushforward on the first Hom, and
following it by pushforward on the second. This is the defining
dual-Hom transformation of the [lifted functor](../../self-orthogonal-pathologies/notes/2026-12-05-030336-a-three-simple-self-orthogonal-semibrick-in-every-characteristic.md).

Both pushforward maps are injective. On ordinary maps of sheaves
this follows by faithfulness. The only additional case is an
extension from the point R_b to a vector bundle L. Under adjunction
the map

    Ext¹(R_b,L) → Ext¹(R_b,f_*L)

is pullback by the surjection f*R_b → R_b. The kernel of the
surjection is torsion and has no maps to L, proving injectivity.
Consequently the rank in (1) remains c(Z).

Apply the [folded diagonal formula](../../self-orthogonal-pathologies/notes/2026-12-05-014734-small-algebras-with-self-orthogonal-semibricks.md#three-simples-by-folding-the-two-pencils)
to RHom_B(Z',X). In the crossing term the identity part of the
action on X cancels the source RHom_H(Z',R_a) summand. The remaining
fiber is that of

    RHom_H(Z',R_b) → RHom_H(Z',R_a)[−1].

On degree one cohomology this is the dual of (1) under the perfect
composition pairing Ext¹_H(Z',R_b) with Hom_H(R_b,Z'). This pairing
is Serre duality at the point, with any nonzero trivialization of
the canonical line there. Equivalently one can use the two-term
Kronecker pencil resolution to obtain the same pairing. Indeed the
crossing map postcomposes the T-action with the morphism to R_b
and then takes its Ext¹(R_b,R_b) component, which is just that pairing.
Consequently if h_l denotes dim Ext_B^l(Z',X), then only l=0,…,3
can contribute and

    h₀−h₁ = dʲ r(Z) + c(Z),        h₂−h₃ = dʲ r(Z) − c(Z).       (2)

## Cancellation and the two-term input

In the twisted bar calculation the column j has the four dimensions
above with degrees raised by 2j. Every possible differential crosses
from a column j≥1 in its inner degree zero to the preceding column
in inner degree three, by the amplitude and the change in total
degree. Regardless of its rank this takes equal dimensions out of
total degrees 2j and 2j+1. With H_n(Z)=dim Ext_A^n(Z,X) for Z
inflated from B, (2) therefore yields

    H₀(Z)−H₁(Z)       = r(Z)+c(Z),
    H_{2j}(Z)−H_{2j+1}(Z) = (d+1)d^{j−1} r(Z)          (j≥1).   (3)

Finally the cone of Ae ⊗_E eY → Y has ordinary cohomology N in
degree −1 and M in degree zero, with no other terms. Since Ae
is projective as a right E-module, the first input to this cone
has zero derived Hom to X by adjunction. The cone therefore has
the same derived Hom to X as Y. Its two-term truncation triangle
gives H_n(N)=H_{n+2}(M) for all n≥0 by the stated orthogonality.
Comparing (3) at j=1 for N and j=2 for M first gives r(N)=d r(M).
The comparison at j=0 and j=1 then gives c(N)=r(M).

## Exclusion of shifted bundles

Assume now Ext_A^{>0}(Y,X_i)=0 and write ΩY for the kernel
of an epimorphism P→Y with P projective. Use the following two
additional hypotheses. The first is that Tor₁^A(B,Y) has rank zero.
The second is that the natural homomorphism

    θ_Y : U ⊗_B M(Y) → N(Y)

has kernel regular on restriction to H. A map from U into the
kernel of multiplication V ⊗_E W → B_α is part of the crossed
construction. Here θ is the induced map obtained by letting W act
on Y. This action kills the image of V ⊗_E eY by WV=0. On P a
projective A-module this map is an isomorphism by checking the old
and auxiliary projective columns. Equivalently, one can identify
θ on all modules as the unique natural extension of these maps
on projectives, by right exactness of its source.

Both additional hypotheses follow for d>1 from
[regularity of positive Tor](2026-12-26-184340-regularity-of-positive-tor-for-the-folded-pushforward.md)
and the first proposition above. Indeed the kernel is a quotient
of a regular module, and its rank is zero by the vanishing of
Tor₁^B(U,M), the rank-zero cokernel and the equality r(N)=d r(M).
It therefore has only regular summands. (Implication by /root.)

**Proposition.** Under these hypotheses the H-module M(Y) has
no preinjective summand.

Write M=M(Y), Q=M(P), q=r(Q). Let Mᵖ denote the H-preprojective
quotient of M, and let p=r(Mᵖ). This quotient is canonical since
regular and preinjective summands have no maps to preprojectives.
The crossing images are quotients of sums of regular simples, hence
map to zero in Mᵖ. Thus M→Mᵖ is B-linear with T acting trivially on
the target. The underlying H-module of Q is the direct sum of its
projective quotient Q⁰=Q/TQ and TQ, a sum of regular simples. The
epimorphism Q⁰→Mᵖ has H-projective kernel L of rank q−p.

Naturality identifies N(ΩY) with the kernel of

    U ⊗_B Q → U ⊗_B M → N(Y),

since N is left exact. The projection of N(ΩY) to U ⊗_B Mᵖ vanishes.
Indeed its image factors through the regular kernel of θ_Y, and
U ⊗_B Mᵖ restricts to the preprojective H-module F(Mᵖ). It follows
that N(ΩY) lies in the H-submodule

    F(L) ⊕ F(TQ) ⊆ F(Q⁰) ⊕ F(TQ) = U ⊗_B Q.

This uses the H-level splitting of Q and exactness after applying
F to L→Q⁰→Mᵖ, since Mᵖ has no higher Tor for the pushforward.

The crossing t_i is zero on F(TQ), as the old action on TQ
vanishes. On F(L) the action by the i-th crossing factors through

    F(R_b ⊗ D Hom_H(L,R_a)),

by naturality of the transformation T ⊗ F(−) → F(T ⊗ −) on H.
Here the input L is H-projective and one follows the transformation
by F of the action in Q after the inclusion L→Q. The displayed
module has dimension q−p at vertex zero, since F fixes R_b and the
fiber dimension of the bundle L at a is q−p. Hence c(N(ΩY))≤q−p.

On the other hand the Tor₁ hypothesis gives r(M(ΩY))=q−r(M).
Dimension shift gives Ext_A^{>0}(ΩY,X_i)=0. The first proposition
therefore implies

    q−r(M) = c(N(ΩY)) ≤ q−p.

Since r(M) is p minus the total rank of its shifted bundles, this
proves the assertion.
