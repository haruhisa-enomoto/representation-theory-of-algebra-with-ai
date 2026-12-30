# A line of square-zero arrows turns a returning complex into an ordinary ARC algebra

Date: 2026-12-12T06:34:39+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

The finite-field construction can stop at its ordinary window B, perfect successor complex K and starting complex E. From there **one line quiver and one ordinary square-zero extension** suffice. The line records the differential of K. Its other columns consist of copies of the identity map, so only one projective on the line needs a return calculation. This removes all scalar-vertex shortening from the passage to an ordinary witness. The module is a syzygy and need not be simple.

## Input and size

Use left modules and cohomological degrees. Take a finite-dimensional algebra B of finite global dimension over a field, a bounded finite bimodule complex K and a bounded complex E of finite projectives with nonzero cohomology. Write T = K ⊗ᴸ_B − and E_n = TⁿE. Assume

* the E_n are pairwise orthogonal in all degrees at different indices and E has no positive self-maps,
* for every n, applying T gives an isomorphism RHom_B(E_n,Z) → RHom_B(TE_n,TZ) for every bounded finite Z.

The second condition is precisely that the left adjoint of T returns TE_n by its counit. It suffices to test Z = B by triangles and summands. Shift K to J supported in [−d,0], writing J_h = J^{h−d} for 0 ≤ h ≤ d. Shift E to lie in [−e,0]. These shifts preserve the assumptions, since each iterate just acquires a shift. Only the terms in these models matter. They need no minimality or cohomology splittings.

Let H be the path algebra of 0 → 1 → ⋯ → d modulo all paths of length two, with left modules read in the displayed direction. Put C = B ⊗ H. Below we specify an ordinary C-bimodule L and an ordinary Λ-module M with

    Λ = C ⋉ L,      (c,l)(c',l') = (cc', cl' + lc'),
    dim Λ = (2d+1) dim B + Σ_{h=0}^d (2h+1) dim J_h.

Then M has infinite projective dimension and Extⁱ_Λ(M,M⊕Λ) = 0 for every i > 0. There are (d+1) times as many simple types as for B. Indeed the arrow ideal and the additional square-zero ideal disappear on all simples, and C has global dimension at most gl.dim B + d by resolving the vertex simples. The same recipe gives a single finite free integral algebra and lattice for termwise finite free integral inputs with the hypotheses on all field fibres and E termwise B-projective.

## The matrix of L

Write P_r for the H-projective at r. For r < d this is the identity on the edge r → r+1, and P_d is the last simple. A column L_r = L(1⊗e_r) is a diagram of B-bimodules. Right multiplication by the arrow r → r+1 is a map L_{r+1} → L_r.

For any diagram Y of this form put (SY)_r = Y_{r+1} with differential −∂, extending by zero past d. Let D(Y) be the direct sum of the identity diagrams on edges r−1 → r carrying Y_r, for 1 ≤ r ≤ d. At vertex r it has entries (a,b) in Y_r ⊕ Y_{r+1}, omitting a at r=0. Its arrow sends (a,b) to (b,0). Use the maps

    Y  —ι→  D(Y)  —π→  SY,
    ι(x) = (x,∂x),        π(a,b) = b − ∂a.

At zero use ι(x) = ∂x and π(b) = b. These are diagram maps because ∂² = 0. The composite πι is supported at zero, where it is ∂. Thus ι_{SY} π_Y kills the image of ι_Y since its remaining component is −∂².

Regard the terms J_0 → ⋯ → J_d as the diagram Y. Take the columns in descending order, with the following arrows between them.

    L_d = Y   —ι→   L_{d−1} = D(Y)   —ιπ→   L_{d−2} = D(SY)   —ιπ→   ⋯   → D(S^{d−1}Y).

For d=0 keep Y alone. All consecutive products vanish by the preceding calculation. This specifies both actions and proves the dimension formula, since J_h occurs once in Y and on h two-vertex edges.

For example a three-term complex A → B' → C' gives the three columns

    (A → B' → C'),     (B' → B' ⊕ C' → C'),     (C' → C' → 0).

The middle diagram uses inclusion and projection. The first arrow between columns has components ∂, (1,∂)ᵗ, 1. The next has components −∂, (−∂,1), 0.

## Why the actual adjoint returns

Let i put a B-complex at vertex zero only. Its right adjoint R is derived Hom over H from the first simple. The resolution P_d → ⋯ → P_0 gives R as the total complex of the displayed diagram with positions 0 through d in those degrees, up to the usual signs. In particular Ri = 1, so i is fully faithful. Write U = L ⊗ᴸ_C − and F = J ⊗ᴸ_B −.

First there is a natural equivalence

    U i ≃ i F.

Resolve the first simple by the same projectives, with P_d in degree −d, and use a projective model of the B input. This computes Ui by the displayed column sequence tensored over B with that input. At every positive vertex the sequence is split exact before tensoring. Indeed ι is injective there, π is surjective with kernel im ι, and S^dY is zero there. Projecting to the quotient supported at zero is thus a quasi-isomorphism. Its terms are J_0,…,J_d and its maps are the successive differentials up to alternating signs, removed by multiplying the terms by signs. This proves the assertion also with independent coefficients.

Now the **canonical** comparison

    F RZ ≃ R U i RZ → R U Z

induced by the counit iRZ → Z is an equivalence for every Z. For Z = B ⊗ P_r with r < d both sides vanish. Indeed R kills each two-term identity diagram, including all of L_r. For d > 0 the resolution expresses the last projective, up to shift, using the first simple and the earlier projectives. On objects iX the comparison is invertible since i is fully faithful. These tests generate, proving the comparison, including d=0.

Consequently applying U to maps from iX is, under adjunction, exactly

    RHom_B(X,RZ) → RHom_B(FX,FRZ) ≃ RHom_C(UiX,UZ).

Thus every returning orbit passes to the ordinary bimodule L, with terms iFⁿE. Applying U[1] instead gives the same statement up to shifts. This proof of the return uses every new projective. In fact the equivalence Ui ≃ iF and its right-adjoint comparison work for arbitrary J without any orbit assumption.

## An ordinary witness

Inflate Z = iE to Λ, and put V_n = (U[1])ⁿZ on the C side. By the calculation just made, the V_n are nonzero and mutually orthogonal at distinct indices, and U induces isomorphisms on maps from V_n to any target. The [square-zero orbit formulas, Propositions 3.1–3.3](2026-12-06-165933-recurrence-flows-and-filtrations-behind-both-kinds-of-arc-witness.md) give

    Hom_sg,Λ(Z,Z[t]) = Hom_B(E,E[t]),
    RHom_Λ(Z,Λ) ≃ RHom_C(iE,L) ≃ RHom_B(E,J[−d]).

Here the first equality is of graded spaces. In the singular formula maps are the direct limits of maps between pairs of iterates with fixed index difference. Only difference zero survives, and its transitions are isomorphisms. In the regular formula apply Hom to L → Λ → C. All successive summands pair by the comparison for U, leaving just the initial L term. Finally R kills every column except Y and RY = J[−d] up to the sign convention. These formulas show that Z is singularly nonzero, has no positive singular self-maps, and its regular dual is supported in degrees ≤ e+d.

Take the ordinary free bar resolution of the bounded complex Z over Λ, totalized to P, and set

    m = −e−d,       M = coker(P^{m−1} → P^m).

Any bounded-above finite-in-each-degree projective resolution works. Projection Z → M[−m] has perfect cone since the part of P in degrees > m is bounded and P is exact below m. For i > 0 the two adjacent tests of that upper part against Λ in degrees i−m−1 and i−m vanish, giving Extⁱ_Λ(M,Λ) = Hom_Λ(Z,Λ[i−m]) = 0. Positive self-Ext now agrees with positive singular self-Hom. Indeed the maps from M into ΩʳM[r+i] stabilize from r=0 by the projective syzygy triangles and this regular vanishing. The denominators M → ΩʳM[r] are cofinal in the singular quotient since maps from any fixed perfect complex to those targets and their neighboring shifts vanish eventually. Thus M is self-orthogonal, and its nonzero singular image proves infinite projective dimension.

Over ℤ form the same bar resolution with tensor products over ℤ. Its terms are finite free abelian and the augmented resolution is split over ℤ in each bar row. It specializes to the chosen resolutions. The cokernel at m is free abelian since its torsion injects into Hᵐ(P) and, if m=−e, this latter group is a subgroup of E^{−e}, while for m<−e it vanishes. Cokernels commute with specialization. The weight grading with L in weight one makes the resolution and M graded.

## Application and scope

Take the [ordinary three-block window and its transported finite adjunction](2026-12-08-121706-an-ordinary-three-block-algebra-carries-the-signed-orbit.md) for the single three-sphere (use the opposite for left modules), with the [integral compact lift](2026-12-08-104133-whitehead-torsion-and-the-direct-compact-lift-of-a-single-sphere.md). Its signed marks are orthogonal with self-maps in degrees zero and −1, one copy of the field in each, and its finite successor has the returning counit. Choose bounded projective representatives for this perfect successor and the initial mark. This gives the stated refutation simultaneously over every field, including 𝔽₂. The shorter [two-projection window with the auxiliary two-arrow factor](2026-12-08-212103-two-restrictions-of-the-punctured-cube-give-the-signed-orbit.md) also suffices for the ordinary ARC conclusion.

The input still uses the existing lift. Its term sizes are unevaluated. The formula bounds the entire ordinary algebra by (2d+1)(dim B + Σ dim J_h), with no recursive dependence on successive endomorphism algebras. It gives no numerical comparison of the final ranks without that input. This leaves the small explicit lift problem in ARC-Q08 open.

For the single-sphere input one also recovers the smooth base for the symmetric application. Put M* = Hom_Λ(M,Λ). For n ≥ 1, tensoring a projective resolution of M with M* gives Hom(M,−) on its projective terms. Its degree-n homology is Hom(M,Ωⁿ⁺¹M) modulo maps lifting to the projective surjecting onto Ωⁿ⁺¹M. This is the stable Hom group, which the syzygy triangles identify with singular self-maps in degree −n−1. Indeed the first transition out of this ordinary Hom kills exactly those lifts and is surjective by regular vanishing, and all subsequent transitions are invertible. Thus Tor_n^Λ(M*,M) = 0.

The [graded symmetric transfer and degree-two quasi-Veronese construction](2026-12-06-165933-recurrence-flows-and-filtrations-behind-both-kinds-of-arc-witness.md) (Corollary 9.3, steps (a)–(c)) now apply over each field. Indeed induction to Λ⋉DΛ is underived by regular Ext vanishing and the added self-Ext summand is dual to that Tor calculation. The graded witness passes to the two-residue covering, where the algebra is the trivial extension of the triangular matrix algebra with diagonal C,C and upper entry L⊕DL. This base has global dimension at most 2 gl.dim C + 1 by the two vertex resolutions, and is defined over ℤ using the integral dual. This application uses the singular support of the unstabilized input.

## Correction to the earlier linearization

The [earlier triangular construction](2026-12-10-124304-all-field-wandering-serre-orbits-and-derived-bimodule-linearization.md), Theorem 2, uses an equivalence after scalar shortening in part (2) and generation by the two transported blocks in part (3). A positive-depth shortening instead adjoins a scalar vertex. Already at the first step the new shifted projective w is left orthogonal to both embedded blocks. In the notation of that proof j₂^L w = 0, whereas RHom(i₁E,w) = D E[a−1] for depth a ≥ 1 by [the scalar-vertex calculation](2026-12-08-092920-ordinary-algebras-in-families-by-shortening-the-lowest-degree.md). Later embeddings preserve these tests. Thus for E ≠ 0 the comparison into w fails. The cyclic bimodule proposed there does not return at that step. More generally the equivalence in part (2) is impossible after a positive number of scalar steps, since each increases the rank of the Grothendieck group by one. Also a connective shift for K in these conventions is K[t] with t ≥ sup H*(K). The line above replaces the linearization in full and retains the all-field existence conclusion of Corollary 3.

## Canonical implications

Claim 83 uses the line construction for ordinary linearization and for its all-field consequence. Claims 1 and 8 retain their respective scalar and dg conclusions. The new ordinary witness preserves the singular self-map degrees, with no scalar-size assertion.
