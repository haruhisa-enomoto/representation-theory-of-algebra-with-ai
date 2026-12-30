# Pairing through an extension and its rank at the cut

Date: 2026-12-13T00:58:01+09:00
Agent: OpenAI Codex
Status: proved/agent, pending independent audit and owner check.

Use the [strict cut and simple target](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
B⊆F at (t,f), with separator θ. Use the notation of
[the finite-stage comparison](2026-12-13-005445-the-common-limiting-weight-on-the-two-sides-of-the-simple-target.md)
for U_g^A, M_g^A and N_g^A over a finite stage A, omitting A over
B. We take g integral sufficiently close to θ in direction, with
scalings s>0 such that g/s→θ. Use the finite tilted heart h of B at
(t,f), with p(X)=θ[H⁰X]−θ[H⁻¹X]. Let D denote k-duality.

## A finite pairing

Given T∈t and V∈f and a finite extension

    0 → V → E → T → 0,

write ξ:T→V[1] for its class. The following forms have a rank
given exactly by an image in h. Pair

    Hom_B(M_g,T) × Hom_B(V,N_g) → k

by composing the two maps with ξ to obtain an element of
Ext¹_B(M_g,N_g), and evaluating on the identity of M_g under
Nakayama duality. For all sufficiently close g its rank is

    g[T] − g[t E].                                                 (1)

Thus the rescaled rank tends to p(im_h ξ). In fact the pairing
is perfect between Ext¹_B(M_g,V) and Hom_B(V,N_g), by the two
resolutions. The map from the first argument to Ext¹_B(M_g,V)
is the connecting homomorphism. For any fixed finite Y, the
numerical tests near θ give

    dim Hom_B(M_g,Y)=g[t Y],      dim Hom_B(Y,N_g)=−g[f Y],

using t Y and f Y for the torsion radical and torsion-free
quotient. Now use the sequence and Hom_B(M_g,V)=0. For the
image calculation in h the kernel of ξ is t E by the tilted
cohomology sequence.

## Restricting both arguments

As before, take g sufficiently near θ for any fixed finite data,
including A. There are canonical quotient and submodule maps

    M_g ↠ M_g^A,            N_g^A ↪ N_g.

Indeed M_g^A=A⊗_B M_g and D N_g^A=D N_g⊗_B A by the resolutions.
The unit maps are surjective since D(A/B)∈f on the right dual
and A/B∈t on the left. Thus consider the restrictions of (1) to

    Hom_B(M_g^A,T) × Hom_B(V,N_g^A).                              (2)

No action on T or V by A is required. Put

    T_A=t D(D T⊗_B A),        V_A=f(A⊗_B V).

There are natural maps T_A→T and V→V_A, giving the new extension
class ξ_A:T_A→V_A[1] by composition. The rank of (2), divided by
s, tends to p(im_h ξ_A). Indeed by adjunction the two restrictions
are given by testing the original pairing through

    Hom_B(M_g,T_A),             Hom_B(V_A,N_g),

respectively. We can discard the fixed torsion-free quotient of
D(D T⊗_B A) and the fixed torsion radical of A⊗_B V in these Hom
spaces near θ. Naturality of Nakayama duality gives the assertion
by (1).

For a derivation d:B→(F⊗_B V)⊗ₖ(D T⊗_B F) obtained from the
cocycle of ξ by the two units, we have

    lim_A lim_{g/s→θ} rk(2)/s = m(d),                             (3)

with m the [length of the extension](2026-12-12-235028-subobjects-quotients-and-two-lengths-in-the-tilted-heart.md#the-length-of-an-extension).
Here the outer limit is decreasing. Also the limits of the two
dimensions of the spaces in (2), divided by s and taken in the
same order, are respectively b_r(D T⊗_B F) and b_l(F⊗_B V).

To see this, the V_A[1] form a system of epimorphic images of V[1]
in h. In fact the cokernels of the ordinary transition maps before
taking f are in t by the signs of the stage increments, and this
remains true after taking f. The same holds starting from B.
Their colimit in the large tilted heart is (F⊗_B V)[1] by finite
type and the restriction tests. The D T_A[1] have the opposite
description with starting term D T[1] over the opposite ring.

For clarity, each of these systems may be interleaved for taking
infima with the epimorphisms through finite generating submodules
of the same limiting module, as follows. Work first on the left.
Take V_i to be the ordinary images of A⊗_B V in F⊗_B V.
The maps V[1]→V_i[1] are epic since V_i modulo the image of
V is a quotient of (A/B)⊗_B V and hence in t. The V_i are
finite generating submodules by the same test over all stages.
In either of the two systems the kernels
out of V[1] exhaust the same kernel in the large heart. Each such
finite-stage kernel is finitely generated, being in h, so is contained
in a kernel at some index of the other system. The dual argument
works on the right. Thus either choice gives the same infimum of
the lengths of the two arguments, and of the image lengths after
composing through ξ. For the generating submodules these are the
two regular length calculations for the indicated modules and the
formula for m(d) in the cited note. This proves (3).

## Double derivations

In particular take any d:B→F⊗ₖF and a stage A₀ containing its
coefficients. Regard the initial extension as one of D A₀ by A₀
using a vector-space splitting. At any A⊇A₀ use the inclusion
A₀→A and dual projection D A→D A₀ to form the extension E_A.
Its class over B is the cocycle d with these enlarged coefficients.
By [Claim 97](2026-12-12-222204-double-derivations-zero-cyclic-contractions-and-extension-of-actions.md)
it has an A-linear realization. There is a natural linear map

    Z_{g,A}: N_g^A → M_g^A

obtained from this extension over A. In detail let Γ=End_A(M_g^A)
acting on N_g^A via the Nakayama complex. Apply Hom(U_g^A,−) to
the extension class D A→A[1], obtaining a map

    Hom_A(M_g^A,D A) → Ext¹_A(M_g^A,A).

Its dual is Z_{g,A}, by evaluation and Nakayama duality, and it
is Γ-linear. The rank formula over A gives

    lim_A lim_{g/s→θ} rk Z_{g,A}/s
      = inf_A ( θ[D A] − θ[t E_A] ) = m(d).                       (4)

Indeed D A∈t, A∈f, and the old and new torsion radicals agree.
The middle infimum follows also directly from the generating
submodules A⊆F in the two length calculations. In (3) with
V=A₀ and T=D A₀, the coefficient modules identify with F by
multiplication. The terms in (2) identify with D M_g^A and
N_g^A by adjunction because A⊗_B M_g=M_g^A and
D N_g⊗_B A=D N_g^A, and the evaluation on 1 is bijective also
for A₀ acting on these modules. Thus the description through
B gives the same limiting ranks.

By Claim 101 the limiting dimensions of source and target in
(4), rescaled in that same order, both equal the sum of the
coordinates of b_F. Yet for each A the normalized dimension
dim Γ/s² tends to θᵀ L_A θ by the Euler calculation on a
presilting resolution, and these quadratic values tend to zero.

## Canonical implications

Claim 96 admits a finite rank calculation of the limiting
extension length. Formula (4) concerns double derivations in the
free coefficient modules. The existence result of Claim 96
uses more general finitely presented coefficients. We have
not inferred a positive rank for a double derivation.
