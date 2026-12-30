# The domain and image of Serre duality in the singularity category

Date: 2026-12-16T14:47:16+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Let U be a smooth connective dg k-algebra over a field, locally finite
in cohomology. Use left modules, cochains, derived functors and D for
k-duality. Assume that for an integer c there is a localization

    h = Θ_U[c] ⊗_U −  ⊣  v

where Θ_U is the inverse dualizing bimodule, h preserves compact
objects and v is fully faithful, t-exact and preserves finite-total
objects. Assume v[c] is right Serre on 𝒱=D_fd(U). Put

    𝒬 = per U / 𝒱

without adding summands. Examples include the [tensor algebra](2026-12-16-104618-a-tensor-algebra-for-a-fully-faithful-functor-and-the-conormal-of-a-flag.md)
with the large shift, the Poincaré products, and a smooth c-Calabi–Yau
algebra in this range of finiteness, with h=v=1 in the last case.
In the latter case the finite-object duality follows by dualizing the
perfect diagonal.

**Theorem.** For a perfect P, write [P] for its image in 𝒬.

1. A right Serre dual of [P] exists if and only if vP is perfect.
   When it exists it is

       𝕊[P] = [vP][c−1].

   The pairing holds against the whole category.
2. A left Serre dual of [Y] exists precisely when HʲY belongs
   to the image on the heart of v for all j sufficiently negative.
   More generally [Y] admits m successive left Serre duals exactly
   when the same statement holds for vᵐ. A right Serre dual can
   be iterated m times exactly when vᵐP is perfect.
3. In the five-level realization with one step F, [Y] has a left
   Serre dual exactly when

       Hom_𝒬(DR,Y[j]) = 0    for j sufficiently negative,

   using the ordinary left singularity description. All the induced
   objects I Z for nonzero perfect Z over the initial L have **no
   right Serre dual** in the parameter range of the
   [noncompactness calculation](2026-12-16-143525-where-the-two-adjoints-cease-to-be-finite.md).

In particular the generator T of the initial singularity category has
no right Serre dual. For a Calabi–Yau input the theorem instead gives
(c−1)-Calabi–Yau duality on 𝒬.

## 1. Pairings and truncations

For any perfect P put P_r=τ_{≤−r}P, P^r=τ_{>−r}P for r≥0.
The first is perfect as the other term P^r is finite-total by local
finiteness and hence perfect by smoothness. For perfect Q there is
a natural formula

    RHom_𝒬(P,Q) ≃ colim_r RHom_U(P_r,Q).                           (1)

Indeed maps out of P_r to any fixed finite-total object vanish in
each given degree for r large by the t-structure. Thus these arrows
are cofinal for left fractions. The formula holds on complexes by
the natural comparison and this computation in every degree.

Write H=Θ_U⊗_U−. For a finite-total Z and perfect P,

    D RHom_U(P,Z) ≃ RHom_U(H Z,P),
    D RHom_U(Z,P) ≃ RHom_U(H P,Z).                                 (2)

The first is diagonal duality. The second follows by adjunction and
finite Serre duality for finite P, then by truncating P from below.
The maps from Z into P stabilize degree by degree because Z is perfect.
The maps from P to vZ[c] stabilize by the t-structure.

The second formula, applied to P^r in the first variable of
RHom_U(P^r,Q), and (1) give

    D RHom_U(H Q,P) → RHom_U(P,Q) → RHom_𝒬(P,Q) → .                 (3)

Indeed maps from H Q into the truncations P^r stabilize degree by
degree by perfection, and the comparison is natural. All maps in 𝒬
are thus finite-dimensional in each degree. This is also the
[quotient triangle](2026-12-16-120921-one-ordinary-module-remembers-the-self-embedding.md#2-the-graded-maps-in-the-left-quotient).

## 2. Existence and necessity on the right

Suppose vP perfect. The vP_r are perfect too since vP^r is finite.
Taking the dual of (1) and using (2) gives

    D RHom_𝒬(P,Q)
        ≃ lim_r colim_l D RHom_U(P_r,Q^l)
        ≃ lim_r colim_l RHom_U(Q^l,vP_r[c]).

Here limits and colimits are derived. The inner colimit in the first
line recovers D RHom_U(P_r,Q) by stabilization for each fixed r.
For the second line use the first formula of (2) and adjunction.
The terms of the last expression are the fibres of

    RHom_U(Q,vP_r[c]) → RHom_U(Q_l,vP_r[c]).

After the indicated colimit the target is RHom_𝒬(Q,vP_r[c]) by (1).
It identifies with RHom_𝒬(Q,vP[c]) compatibly for all r. The source
has zero inverse limit since Q is perfect and the upper bound of
vP_r tends to minus infinity. This proves the asserted pairing with
the shift c−1.

Conversely let [Y] represent D Hom_𝒬(P,−). On all perfect Q supported
in sufficiently negative cohomological degrees, (3) and adjunction
give natural isomorphisms

    Hom_𝒬(Q,Y) ≃ D Hom_𝒬(P,Q) ≃ Hom_U(Q,vP[c−1]).                   (4)

Indeed Hom_U(P,Q) and Hom_U(P,Q[1]) vanish uniformly there by the
finite construction of P. No boundedness assertion about the widths
of Q is needed. Take Q=Y_r for one sufficiently large r. The arrow
Y_r→Y gives via (4) an actual map Y_r→vP[c−1]. This map induces
isomorphisms on all sufficiently low cohomology groups. To see it
take Q=U[i] with i large. Maps from Q into Y_r are then the maps to
Y before localization by truncation, and the maps to Y in 𝒬 by (3),
since H Y is perfect and U is bounded above. Apply naturality of (4)
to each such map Q→Y_r. Thus the indicated cone is finite-total,
by boundedness above and local finiteness of vP. The latter follows
by adjunction tested at U, since hU is perfect. Smoothness now makes
vP perfect. This proof works for ordinary representability on the
triangulated category.

## 3. Successive predecessors

The image of v is detected on all cohomology objects for the bounded
above locally finite objects in question. Indeed v preserves products
as a right adjoint and its image is closed under limits, triangles and
retracts. Use the Postnikov filtration for finite truncations and the
inverse limit of truncations from below for a bounded-above object.
Its cohomology stabilizes degreewise. The same applies to vᵐ.

Isomorphisms in 𝒬 identify all sufficiently negative cohomology
groups, by roofs with finite cones (𝒱 is thick). Thus a left Serre
dual requires eventual membership in the heart image by §2. Conversely
Y_r then lies in im v for r large, and Y_r≃v hY_r with hY_r perfect.
The right Serre formula gives the desired left dual [hY_r][1−c].
For higher powers use Y_r≃vᵐ hᵐY_r. All intermediate objects are
perfect by applying h, and the reverse implication follows by iterating
§2. The same cancellation proves the assertion on iterating to the
right.

## 4. An ordinary test in the examples

In the [ordinary description](2026-12-16-124341-poincare-duality-a-product-formula-and-a-test-for-gorenstein-projectivity.md#3-the-fibre-test),
the thick closure of the images of the compact kernel of h is the
subcategory generated by DR. Necessity of the vanishing in part 3
of the theorem follows by pairing with a left Serre dual, since DR
has eventual positive vanishing as target.

For sufficiency let K be in that compact kernel. The hypothesis gives
Hom_𝒬(K,Y[j])=0 for j sufficiently negative. By (3) these are the
ordinary maps in per U for j sufficiently negative. In particular
take the inductions of the finite tests on L from
[Part 4 of the construction](2026-12-12-gorenstein-symmetry-simplified-proof.md#completion-to-three-terms).
These tests lie in the kernel by the localization and h I=I g. Each
test, on mapping to the underlying L-module, has three columns. Its
middle cohomology after the first differential survives to the last
page. Thus boundedness below of these Hom groups enforces all the
matrix-diagram conditions on HʲY for j sufficiently negative. There
are only finitely many tests. The matrix-diagram recognition gives
membership in im F in those degrees. This proves sufficiency. The
last assertion of the theorem now follows from §2 and the calculation
of the tensor lengths in the noncompactness proof.

In fact for m successive predecessors the corresponding tests are
Hom_𝒬(K,Y[j])=0 for all K in ker hᵐ on perfects and j sufficiently
negative depending on K. For necessity replace Y by a deep truncation
in im vᵐ. For sufficiency first obtain Y_r in im v by the one-step
tests. Every compact K′ in ker h^{m−1} is hK for some compact K,
since h on perfects is a Verdier quotient without further completion
by the unimodular row formula, as in the cited fibre test. Then
hᵐK=0. The maps from K to Y_r coincide by adjunction with those from
K′ to hY_r. All comparisons here are in per U, using (3) in negative
degrees and the finite cone of Y_r→Y. Apply induction to hY_r.
This also applies with m steps at a time if the initial embedding
used in the tensor algebra is already a power, using the corresponding
kernel on L for the underlying cohomology tests: the same induction
for g on per L detects successive F-images, since the tests for one
step belong to every higher kernel.
