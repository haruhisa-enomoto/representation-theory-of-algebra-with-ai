# Mayer–Vietoris for cartesian modules and the overlap in a join

Date: 2026-12-14T21:41:44+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check.

The question from the ARC textbook discussion
is whether a single gluing theorem yields all three triangles for a join.
**Use the cartesian presentation twice.** In the first variable it produces
a fibre. In the second it computes the overlap as a pushout. For the
algebraic circles of the book even the ordinary vertex formula for the
overlap works in all three rows. For arbitrary joins the singular overlap
is the tensor of the singular factors, which can differ from the singular
maps of the tensor product module.

The ingredients are Antigravity’s [direct cartesian presentation](2026-12-12-210148-direct-cartesian-mayer-vietoris-proof-for-both-arc-gluing-steps.md)
(with sides reversed here), the [target-column comparison](2026-12-13-230542-the-cone-of-the-structure-map-tests-bounded-duals-in-a-triangular-algebra.md)
and the [calculation of maps between induced rows](2026-12-14-034606-finite-support-on-faces-and-an-exact-test-for-singular-comparison.md).
We isolate the criterion for each pair of arguments, including its
necessity for the canonical comparison, and give the join calculation
directly in the diagram of three Hom complexes.

## The gluing theorem

Work over a field k with finite-dimensional algebras and finite right
modules. Unsubscripted tensors are over k, with sums in total complexes.
Take

    T = [ A₁   0  W₁ ]       iᵣ U = U ⊗_{Aᵣ} eᵣT,     A₀ = B,
        [  0  A₂  W₂ ]       Wᵢ an (Aᵢ,B)-bimodule.
        [  0   0   B ]

Let Z have source modules Uᵢ and overlap M, with isomorphisms
αᵢ : Uᵢ ⊗_{Aᵢ} Wᵢ → M. Assume `Torₙ^{Aᵢ}(Uᵢ,Wᵢ)` = 0 for n > 0 and both i.
For example, left projectivity of the Wᵢ suffices. Let Y be any target,
with Yᵣ = Yeᵣ. No right perfection is imposed.

Use bounded-above resolutions by finite projectives. The ordinary
complex E consists of all graded maps with the Hom differential, I of
those supported in finitely many source degrees, and S = E/I. These
compute derived Hom, finite-support Hom and singular Hom. We use F for
any row of the diagram I → E → S and write F(V) for self-maps.

**Theorem.** There are compatible distinguished triangles

    F_T(Z,Y) → F_{A₁}(U₁,Y₁) ⊕ F_{A₂}(U₂,Y₂) → O_F(M,Y) → F_T(Z,Y)[1].    (1)

The middle arrow is the difference of the two maps to the overlap.
The following descriptions specify the overlap and all its comparisons.

1. O_F(M,Y) = F_T(i₀ M,Y). In particular O_E ≃ E_B(M,Y₀). For resolutions
   R → M over B and Q → Y over T, compute the three terms by all maps,
   finite-support maps and their quotient from R to Qe₀. The complex
   Qe₀ resolves Y₀ but its terms need not be projective over B.
2. Put D = ⊕ᵢ Yᵢ ⊗ᴸ_{Aᵢ} S_B(M,Wᵢ). There are natural triangles

       I_B(M,Y₀) → O_I → D → I_B(M,Y₀)[1],
       D → S_B(M,Y₀) → O_S → D[1].                                      (2)

   Thus the standard comparisons from the three vertex terms are all
   invertible for this pair exactly when D is acyclic.
3. If Y is also cartesian with Tor vanishing as for Z, compute O_F as
   the homotopy pushout

       F_T(i₀ M,i₁ Y₁) ← F_B(M,Y₀) → F_T(i₀ M,i₂ Y₂).                     (3)

   The outside I-terms are Yᵢ ⊗ᴸ_{Aᵢ} RHom_B(M,Wᵢ). All three E-terms
   identify with E_B(M,Y₀) via the structure isomorphisms. Form the
   S-terms by taking cones of I → E. A map from the i-th piece of (1)
   enters the pushout through the i-th outside term.

**Proof.** At the two sources the cartesian presentation is the identity
and on the overlap it is the difference inclusion and the sum map.
We have

    0 → i₀ M → i₁ U₁ ⊕ i₂ U₂ → Z → 0.                                    (4)

Resolve the three induced terms by induction of projective resolutions.
The Tor condition ensures these are resolutions. Lift the two unsigned
maps to chain maps i₀ R → iᵢ Pᵢ and take the cone of their signed pair.
This resolves Z. Mapping the cone into Q gives the fibre of the difference
on both totalizations, since the cone uses only a finite sum. The quotient
has the same fibre description. Source adjunction identifies the pieces
with the two vertex complexes because Qeᵢ is termwise projective there.
Indeed Teᵢ is just Aᵢ in its own row. At the overlap the same adjunction
gives maps from R to Qe₀. This proves (1), including the maps, which are
precomposition by the two lifts after adjunction. Chain homotopies of lifts
preserve finite support. The E calculation uses only that R is bounded
above and projective termwise.

For (2) write Mᵛ = RHom_B(M,B) and take the evaluation morphism of left
T-complexes

    Te₀ ⊗ᴸ_B Mᵛ → RHom_B(M,Te₀).

Its cone is acyclic on row zero. On row i it is S_B(M,Wᵢ), by the identity
I_B(M,Wᵢ) ≃ Wᵢ ⊗ᴸ_B Mᵛ and the description of I → E by evaluation.
The two source rows form a subcomplex of left T-modules, so their sum
embeds in the cone by a quasi-isomorphism. Applying Y ⊗ᴸ_T − now gives
the first triangle since RHom_B(M,Te₀) is the T-dual of i₀ M. The composite
from I_B(M,Y₀) to O_E is ordinary evaluation, by tensor–Hom adjunction.
Concretely, replace Te₀ by its right B-bar resolution with the commuting
left T-action. Tensoring with Q gives a bounded-above projective
B-resolution of Y₀. Either way around the evaluation square the map on
tensors is induced by y ⊗ t ⊗ λ ↦ [x ↦ y t λ(x)], using the augmentation
to Te₀ on t. These tensor formulas use direct-sum totalization and the
bounded-above projective resolutions are K-flat.
Taking the cones of the two evaluations into the same E gives the second
triangle. This is the column comparison of the note cited above.

Finally apply F_T(i₀ M,−) to (4) for Y. The cone of the signed pair of
maps out of F_B(M,Y₀) is precisely (3). The maps from the two pieces
factor as stated by inducing a map into iᵢ Yᵢ, precomposing with the
corresponding lift for Z, then using iᵢ Yᵢ → Y. For the outside I-term,
tensor the T-dual of i₀ M with iᵢ Yᵢ using an induced resolution of Yᵢ.
This picks out row i of RHom_B(M,Te₀). The ordinary identifications follow
by adjunction. All constructions use the same cones in all three rows. □

## The test at a join, even with arbitrary target

For modules Vᵢ over Rᵢ take Aᵢ = Rᵢ, B = R₁ ⊗ R₂, W₁ = R₁ ⊗ V₂ and
W₂ = V₁ ⊗ R₂. Let X be the join with Uᵢ = Vᵢ and M = V₁ ⊗ V₂. Both
Wᵢ are free on the left. Set Eᵢ = E_{Rᵢ}(Vᵢ), and likewise Iᵢ and Sᵢ.
For any target Y the obstruction of (2) is

    D ≃ (I_{R₁}(V₁,Y₁) ⊗ S₂) ⊕ (S₁ ⊗ I_{R₂}(V₂,Y₂)).                       (5)

Indeed, compatibly with the left R₁-action,

    S_B(M,R₁ ⊗ V₂) ≃ RHom_{R₁}(V₁,R₁) ⊗ S₂.

Use the external product of resolutions with R₁ placed in degree zero
on the target side. The map is a quasi-isomorphism on E by augmenting
the second target resolution, and an isomorphism on I since a fixed-degree
map to R₁ already has finite support. Hence it gives a quasi-isomorphism
on S. Tensoring over R₁ with a projective resolution of Y₁ gives the first
summand of (5). Interchange the factors for the second. No exchange of an
infinite product with tensor is needed.

For Y = X the canonical vertex comparisons for I and S are therefore
isomorphisms exactly when

    I₁ ⊗ S₂ ≃ 0    and    S₁ ⊗ I₂ ≃ 0.                                      (6)

For nonzero inputs this means **both Vᵢ perfect or both Iᵢ acyclic**.
Over a field a tensor of two complexes is acyclic only if a factor is
acyclic. A perfect nonzero Vᵢ has Sᵢ acyclic and Iᵢ ≃ Eᵢ with a nonzero
identity. A nonperfect Vᵢ has a nonzero singular identity. This proves
the equivalence. In particular two algebraic spheres pass (6), including
the graded circles in the book. The conclusion concerns this pair of
arguments. It does not give a restriction functor on the entire singularity
category.

## The three triangles for every join

For Y = X the result of (3) has an elementary form. Write

    C = E₁ ⊗ E₂,     K = I₁ ⊗ I₂,     L₁ = I₁ ⊗ E₂,     L₂ = E₁ ⊗ I₂.

These are actual subcomplexes in the resolution model. The span in (3),
with the two arrows pointing out of its centre, becomes

    I         L₁     ←     K     →     L₂
    E          C     ←     C     →      C
    S        C/L₁    ←    C/K    →    C/L₂ .

The horizontal arrows are the inclusions, identities and projections.
To see this, let Pᵢ → Vᵢ be resolutions and take R = P₁ ⊗ P₂. The two
maps in the target presentation at the overlap augment one factor each,

    P₁ ⊗ V₂  ←  P₁ ⊗ P₂  →  V₁ ⊗ P₂.

Map R into this span. The external product gives the centre by augmenting both
target resolutions to the corresponding modules. This computes E since
the source complexes are bounded above and projective. After augmentation
the external product is a degreewise isomorphism by finite projectivity.
For the left term the second coordinate of the target lies in just one
degree. Thus finite support is required
only on the first endomorphism factor. More explicitly, the finite maps
are I₁ ⊗ Hom(P₂,V₂), and E₂ → Hom(P₂,V₂) by augmentation is a
quasi-isomorphism. For the centre finite support is required in both
coordinates, since there are finitely many bidegrees in each total degree
of R. These identifications commute with the displayed augmentations and
with the two maps out of the source pieces, by acting on the retained
coordinate and augmenting the other. This is the binary case of the
induced-row calculation cited above.

Since L₁ ∩ L₂ = K, the homotopy pushout for I is L₁ + L₂. For E it is C.
Taking the quotient gives C/(L₁ + L₂) = S₁ ⊗ S₂. Hence (1) reads

    I_T(X)  →  I₁ ⊕ I₂  →  I₁ ⊗ E₂ + E₁ ⊗ I₂
       ↓          ↓                ↓
    E_T(X)  →  E₁ ⊕ E₂  →          E₁ ⊗ E₂
       ↓          ↓                ↓
    S_T(X)  →  S₁ ⊕ S₂  →          S₁ ⊗ S₂ .

Rows and columns extend to distinguished triangles. All middle-to-right
maps send (a,b) to a ⊗ 1 − 1 ⊗ b, with the units of E for the I row.
This also displays (6) directly. The ordinary overlap module M has
I_B(M) ≃ K and S_B(M) ≃ C/K. In (3) the canonical map from the centre to the pushout
factors through either side. Thus the vertex comparisons are the inclusion
K → L₁ + L₂ and the projection C/K → C/(L₁ + L₂). The discrepancy is

    (L₁ + L₂)/K ≅ (I₁ ⊗ S₂) ⊕ (S₁ ⊗ I₂).

In particular two acyclic Iᵢ give acyclic I_T(X) immediately. If both
inputs are circles with these vanishings, the degree-one classes on the
two sides give their external product in degree two and its boundary in
degree three. Indeed the difference map on ordinary cohomology is
surjective in degree zero with diagonal kernel k, an isomorphism in
degree one, and has a one-dimensional cokernel in degree two. Hence
the join has ordinary self-extensions k in degrees zero and three only.
For algebraic circles of height one the source rows of the regular dual
are the individual duals shifted by [−2] and the overlap row is their
tensor shifted by [−1], by the ordinary row formula of §5.5. Thus the
height is three. Since I_T(X) is acyclic, the top tensor test vanishes
by §2.5. This gives the requisite sphere and tensor test for the graded
family. The Hochschild lift is a separate question. The three triangles
themselves need neither bounded duals nor division by integers.

The reduced join formula is a direct corollary. For F = E,S put
F̄ = cone(k → F). The total complex of the square obtained by tensoring
the two unit arrows is F̄₁ ⊗ F̄₂. Taking the fibre of the difference map
first and then the cone of the diagonal unit gives that same total
complex shifted by [−1]. Thus

    Ē_X → S̄_X   ≃   (Ē₁ ⊗ Ē₂ → S̄₁ ⊗ S̄₂)[−1]

as an arrow of complexes. Statements about products or formality require
the further [multiplicative argument](2026-12-13-230745-one-diagram-computes-the-ordinary-and-singular-endomorphism-algebras-of-a-join.md).

## Why the correction matters already for circles

Take V₁ an algebraic circle and V₂ the Kronecker representation with two
identity arrows on one-dimensional spaces. The latter has a projective
resolution of length one, with differential given by the difference of
the arrows. Applying Hom into V₂ gives k → k with zero differential.
Thus S₂ ≃ 0 and I₂ ≃ E₂. The singular triangle gives S_T(X) ≃ S₁,
concentrated in cohomological degrees zero and one. But S_B(M) ≃ E₁ ⊗ E₂
has a nonzero group in degree two. Substituting that term for the singular
overlap would force a nonzero group in degree three on X, whatever maps
one tried. Thus the vertex formula really can fail for two ordinary circles.

## Canonical implications

Claim 156 records the pairwise test and its specialization to joins.
This extends the reach of the cartesian calculation in claims 75 and 118.
It gives the additive comparison in claim 30 by the same gluing theorem
that computes the ordinary groups. The hypotheses for descent of arbitrary
modules in claim 118 are unchanged.
