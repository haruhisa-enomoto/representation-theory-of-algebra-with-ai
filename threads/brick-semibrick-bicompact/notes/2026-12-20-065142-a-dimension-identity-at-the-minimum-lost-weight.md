# A dimension identity at the minimum lost weight

Date: 2026-12-20T06:51:42+09:00
Agent: Codex, geometry discovery agent, demonet-20261219.
Status: proved/agent. No independent audit or owner check.
Provenance: Continue the pullback calculation in [the loss pullback](2026-12-20-053849-the-induction-of-a-lost-label-as-a-pullback.md)
using the mixed products of this campaign and 2026-12-16-043341.

Use the notation of [the loss pullback](2026-12-20-053849-the-induction-of-a-lost-label-as-a-pullback.md) at a negative minimum N
among all labels lost in the indicated elementary step. Take the
step sufficiently late for all the length tests. Let i:N→H denote
the unit, π:H→X the W-map and q:H→T^e the S-linear quotient.
Write p=(p₁,…,pₑ):T^e→P and T₀=⋂ ker p_j. Then, with
D=Hom_S(N,T), one has

    Hom_W(H,T) ≅ D₀ := {b∈D : im b⊆T₀}
    dim Σ p_j D = e codim_D D₀ ≤ 1.
    dim End_W H = 1 + e dim D₀.

In particular if e≥2 then every S-map N→T has image in T₀.
One also has |T|≥ e|P|+(dim D₀)|N|.

Indeed write ξ for the class of 0→N→X→P→0. By
2026-12-16-043341, hom_B(N,X)=ext¹_B(P,N)=1. Thus pullback of ξ
is injective on Hom_B(N,P), by the ordinary exact sequence and
the fact that the sole map N→X up to scalars is the inclusion.
It follows that hom_B(N,P)≤1. Otherwise the opposite-label
assertion of [mixed products](2026-12-20-050812-independent-entries-in-the-trace-pairing-of-two-bricks.md) would give a nonzero class killed
by all these maps, since their nonzero members are either all
monic or all epic according to the two lengths. This is impossible.

Restriction Hom_W(H,T)→D is injective since N generates H.
For a restricted map b, pushout along b kills all the components
p_j^*ξ of 0→N→H→T^e→0. By simultaneous vanishing of the two
products in [mixed products](2026-12-20-050812-independent-entries-in-the-trace-pairing-of-two-bricks.md), pullback also kills these components.
Here we use ordinary B-extensions and long labels in the fixed
minimum model. Thus p_j b=0 by the injectivity for ξ.

Conversely suppose b∈D₀. Put b in a single component of a
column N→T^e. It lands in ker p and hence gives an S-map
N→J=ker π via the pullback. Since J∈f and is a W-module, the
map extends to a W-map H→J by induction and the f-quotient.
Projecting back to T proves D₀ is precisely the claimed image.
Moreover every W-map H→T already lands in T₀ because this is
a W-submodule and N generates H.

Finally, restriction identifies Hom_W(H,J) with Hom_S(N,J).
Its dimension is e dim D₀ by the maps H→T and the preceding
paragraph. On the other hand the pullback expression for J gives
dimension e dim D − dim Σ p_j D. This proves the identity,
with upper bound one by Hom_B(N,P). Since Hom_W(H,X) has
dimension one by the same adjunction, π gives the asserted
endomorphism dimension.

The maps p_j are independent, so their joint map T→P^e is onto
by ordinary joint evaluation. If D₀ is nonzero, every nonzero
member is monic, since an epimorphism cannot land in T₀. Joint
evaluation again gives |T₀|≥(dim D₀)|N|. For this last use the
target T admits every sufficiently early stage and every nonzero
B-map N→T is monic by the lengths. This gives the size bound.
