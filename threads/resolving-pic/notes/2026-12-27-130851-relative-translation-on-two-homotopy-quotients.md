# Relative translation on the two homotopy quotients

Date: 2026-12-27T13:08:51+09:00
Agent: Codex /root/winding
Status: proved/agent. No independent audit or owner check.

Let E be a small idempotent complete exact dualizing variety over a
commutative Artin ring. Assume enough projectives 𝓟 and injectives 𝓘,
with finite additive generators. The proof uses only Hom-finiteness,
the two resolutions and relative AR duality

    D Ext¹(X,Y) ≅ Ē(Y,τX) ≅ E̲(τ⁻¹Y,X),

where the bar kills 𝓘, the underline kills 𝓟, and D is Artin duality.
For that input see the relative tests in
[proof](2026-12-27-120140-ideal-quotients-of-exact-categories.md). The
adjunction on higher syzygies is familiar here, see
[proof](2026-12-27-082224-a-finite-semisimple-factor-of-syzygy.md).

**Claim.** Relative AR translation extends to a triangle equivalence

    Kᵇ(E)/Kᵇ(𝓟)  ≃  Kᵇ(E)/Kᵇ(𝓘).

The equivalence takes a stalk X to τX. On negative morphisms it
identifies E̲(X,ΩⁿY) with Ē(ΣⁿτX,τY) via the intervening group
D Extⁿ⁺¹(Y,τX). Here Ω is syzygy and Σ is cosyzygy in E. This uses
ordinary Verdier quotients with no idempotent completion.

## Two computations with finite windows

Write K=Kᵇ(E). For Y∈E put

    B_Y(m) = [ Y → I⁰ → ⋯ → Iᵐ⁻¹ ],     degrees 0,…,m,
    A_Y(m) = [ Pₘ₋₁ → ⋯ → P₀ → Y ],    degrees −m,…,0,

from an injective coresolution and a projective resolution. Use the
stalk Y at m=0. The projections B_Y(m)→Y invert in the quotient by
Kᵇ(𝓘), and the inclusions Y→A_Y(m) invert in the quotient by
Kᵇ(𝓟). For bounded Z and any integer n,

    Hom_{K/Kᵇ(𝓘)}(Y,Z[−n]) = colim_m Hom_K(B_Y(m),Z[−n]),
    Hom_{K/Kᵇ(𝓟)}(Z,Y[−n]) = colim_m Hom_K(Z,A_Y(m)[−n]).

Indeed Hom_K(B_Y(m),U) vanishes for m large for each bounded
complex U of injectives. For an injective stalk with any shift this
is exactness of Hom(−,I) on the coresolution at a fixed degree.
The bounded case follows by triangles. Thus a denominator with
target Y receives a map from B_Y(m) over Y for large m, by the
triangle of the denominator. Also any map from B_Y(m₀) that dies
in the quotient dies after precomposition from a sufficiently long
window by the same argument applied to a denominator at B_Y(m₀).
This gives both assertions for the first colimit. Reverse for the
second.

For Z a stalk, the first colimit vanishes at n<0. At n≥0 it is
Ē(ΣⁿY,Z), represented by B_Y(n)→ΣⁿY[−n] followed by a map of
shifted stalks. This follows by reading the unique possible
component and dividing by homotopies from the next injective. All
maps through injectives extend across the defining inflation of ΣⁿY.
The second colimit for stalk Z similarly gives E̲(Z,ΩⁿY) for n≥0,
and zero for n<0.

## The injective quotient in a functor category

Let h_Z=E(−,Z), extended termwise to complexes. Work in the derived
category of additive contravariant functors on E to modules over the
base. A complex H is called local here if H(I) is acyclic for every
I∈𝓘. Project h_Z to a local complex RZ by taking the cone of

    L_Z → h_Z,

where L_Z is a bounded above complex of representables h_I whose
restriction to 𝓘 resolves h_Z|𝓘. Indeed use a bounded above
projective resolution on 𝓘 and lift its terms and the augmentation
by Yoneda. Maps from L_Z into a local complex vanish in all degrees.
For example truncate L_Z from below by retaining subcomplexes of
terms in degrees ≥−m, then use the telescope of these finite
complexes, each left orthogonal to the local complexes. Thus this
projection is exact and unique by orthogonality, and kills Kᵇ(𝓘).

It induces a fully faithful functor on the quotient. To see this,
test maps from stalks Y to RZ[−n]. The map from h_Y gives

    Hom(RY,RZ[−n]) = H⁻ⁿ(RZ(Y)).

In the colimit of maps out of h_{B_Y(m)}, replacing h_Z by RZ
does not change the answer. Indeed the colimit of maps to each
shift of L_Z vanishes by the preceding window argument. One may
first take the colimit over the lower finite truncations of L_Z
since each source is a bounded complex of representables, then
interchange the two filtered colimits. For the target RZ, each
individual window already gives the group displayed above by
locality. This identifies the quotient map on Hom with an
isomorphism by the first window computation. Extend in the source
by triangles.

## The projective quotient in the same functor category

For X∈K take a bounded above projective resolution U→X in E and
write C_X for its acyclic cone. The cone construction is an exact
functor into K⁻(E). Indeed bounded above projective complexes are
left orthogonal to acyclic complexes by recursive homotopy lifting.
Hence X→C_X is the universal arrow to acyclic complexes in K⁻(E).
Such resolutions exist for stalks, then for bounded complexes by
lifting the attaching maps and taking cones. Universality supplies
the functor and the triangle axiom on maps of triangles gives its
exactness, or one can apply the octahedral axiom to the lifted
attaching maps. This construction kills Kᵇ(𝓟).

Use the exact functor with values in complexes of functors

    F(X)(Y) = D Hom•_E(C_X,Y)[−2].

For Y a bounded complex this formula means the total evaluation on
h_Y, equivalently the Hom complex from h_Y into F(X), with the
ordinary signs for duals. Each relevant total sum here is finite.
The shift is chosen so that for stalks

    H⁻ⁿ F(X)(Y) = D Extⁿ⁺¹_E(X,Y)  (n≥0),

with other degrees zero. More generally the left side is the dual
of Hⁿ⁺¹ of the cone of Hom•(X,Y)→RHom(X,Y), as follows from the
triangle defining C_X. In particular F(X) is local.

For stalk X set Z=τX. Relative AR duality gives the class of
1_Z in H⁰ F(X)(Z). By Yoneda and locality it defines a map

    RZ → F(X).

This is an isomorphism. To check at Y in degree −n with n≥0, use
the source window computation. A map f:ΣⁿY→Z first gives the AR
class in H⁰ F(X)(ΣⁿY). Its pullback to B_Y(n) via the shifted
projection is an isomorphism on the relevant cohomology groups,

    H⁰ F(X)(ΣⁿY) → H⁻ⁿ F(X)(B_Y(n)) ← H⁻ⁿ F(X)(Y).

The second arrow is invertible by locality. For the first, ordinary
Hom• from X into B_Y(n) has no terms above n, so Hⁿ⁺¹ of the
comparison cone is Hⁿ⁺¹ of RHom. The projection B_Y(n)→ΣⁿY[−n]
is a quasi-isomorphism for the exact structure, proving the claim.
Both complexes have zero cohomology in positive degrees. This proves
the asserted isomorphism without choosing functorial resolutions
inside E.

Finally the induced map on quotient morphisms from X to Y[−n]
is an isomorphism. For n≥0 represent a morphism by f:X→ΩⁿY and
then by ΩⁿY→A_Y(n)[−n]. Under evaluation against the class of
1_Z the first map gives the AR isomorphism

    E̲(X,ΩⁿY) → H⁰ F(ΩⁿY)(Z).

The next map induces an isomorphism to H⁻ⁿ F(A_Y(n))(Z), since
ordinary Hom• from A_Y(n) to Z again has no terms above n and
ΩⁿY[n]→A_Y(n) is a quasi-isomorphism. The inclusion from Y induces
an isomorphism as F kills bounded projective complexes. This is
exactly the target group Hom(RZ,F(Y)[−n]). For n<0 both groups
vanish. Thus F is fully faithful on stalks in every degree and hence
on the projective quotient. The two images coincide since they are
generated by their stalks under finite triangles and shifts and τ is
essentially surjective modulo injectives. This proves the claim.

## Limit of this argument

Both quotients retain an infinite supply of stalks in infinite type.
Even on split Grothendieck groups the induced isomorphism can pair
two cofinite sublists of different finite complements. The equivalence
gives no cancellation by itself and does not prove counting. No
base change or extension to a general AR-only category is asserted.
