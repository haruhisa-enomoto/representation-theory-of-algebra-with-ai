# Reverse source pairings are modules over a tensor-square-zero dual ideal

Date: 2026-11-18T12:02:12+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

For the characteristic-zero five-vertex Γ and its old ideal J one has

    (D J)⊗_Γ(D J) = 0,           Tor₁^Γ(D J,D J) = 0.

Thus choosing the reverse product in the [paired-source construction](2026-11-18-115859-a-346-dimensional-source-projective-with-prescribed-regular-dual.md) is equivalent to giving its left attachment M a module structure over Γ⋉D J extending its old Γ-action. This holds for every pairing, including those onto J. It gives a way to choose nonsplit attachments from ordinary extension data.

## The first four Ext degrees from injectives to projectives

We first prove Extʳ_Γ(DΓ,Γ)=0 for 0≤r<4. Scale the differential in the relations sx+xs=d₀x by a parameter t, keeping the exterior relations and s²=0. The normal forms in the [five-vertex presentation](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md) give constant bases and polynomial multiplication in t. The algebra at t=0 is the five-vertex slice of the ordinary exterior algebra Λ on five generators. All nonzero parameters give the old algebra after rescaling s.

Grade the left modules on this slice by assigning degree zero to vertex four and degree four to vertex zero. The indecomposable injective I_i at vertex i is the graded module Λ_{≥i+1}, shifted so its generators have degree zero. Indeed at degree 4−a its space identifies with the dual of Λ_{a−i} by the top exterior pairing, giving Λ_{5+i−a}. The indecomposable projective P_j is free exterior on a generator in degree 4−j, truncated after degree four.

The shifted module defining I_i has a linear graded projective resolution over the full exterior algebra. To see this, the simple in degree zero has its linear Koszul resolution, obtained by tensoring the resolutions for the one-generator exterior factors with the graded signs. Start with Λ_{≥0}=Λ. In the sequence Λ_{≥b+1}→Λ_{≥b}→Λ_b, the Tor groups of the last term in homological degree r are concentrated in internal degree b+r. The long exact sequence and induction bound the internal degrees of Tor_r(k,Λ_{≥b+1}) above by b+1+r. Minimality gives the reverse bound since its generators have degrees at least b+1. This proves linearity at each step.

Truncating the resulting resolution of I_i to degrees zero through four is exact and gives a projective resolution over the slice. In Hom degree r<4, including the next cochain term, all generators used are in internal degrees at most four. Hence the Hom calculation into P_j agrees in these degrees with graded Hom into the full free exterior module on a generator in degree 4−j. This target is graded injective. Degree-zero Hom into it also vanishes. A nonzero image would meet the target socle in degree 9−j≥5, above every degree of I_i. This proves the stated vanishing at t=0.

The ordinary bar cochains for Ext(DΓ_t,Γ_t) in each degree have constant dimensions and polynomial differentials in t, including the two module actions from multiplication and its transpose. Semicontinuity of matrix ranks bounds the generic cohomology dimensions above by those at t=0. All nonzero fibers are isomorphic, so the vanishing holds for Γ over the given field.

By the two finite resolutions and their long exact Ext sequences, for any left Y of injective dimension p and any left Z of projective dimension q one obtains

    Extʳ_Γ(Y,Z)=0         when r+p+q<4.

The original right-projective presentation of J has length one. The [reflection](2026-11-18-103149-regular-dimensions-of-the-336-dimensional-algebra-and-its-corners.md) gives the same bound on its left. Thus id_Γ D(e_jJ)≤1 and pd_Γ J e_i≤1 for all vertices. Dualizing each (i,j) component of Tor_r^Γ(D J,D J) identifies it with Extʳ_Γ(D(e_jJ),J e_i). This gives the two vanishing degrees.

## Constructing pairings from extensions

For a finite left Γ-module M, a Γ-bimodule map β:M⊗ₖD M→J is equivalent to a Γ-bimodule map ρ:D J→Endₖ(M). The identification is given by

    ξ(β(m⊗ψ)) = ψ(ρ(ξ)m).

Composition of two such operators factors through the balanced product (D J)⊗_Γ(D J), which has just been shown to vanish. Hence ρ makes M a left module over Γ⋉D J. Conversely every such module supplies β. Surjectivity of β is equivalent to injectivity of ρ on D J.

Put N=(D J)M. Then D J kills N, and the action induces an epimorphism h:(D J)⊗_Γ(M/N)→N. Conversely one may take any old short exact sequence 0→N→M→P→0 and any epimorphism h:(D J)⊗_Γ P→N. The operator on M first projects to P, then applies h and includes N. Its images span precisely N and its square is zero. The two descriptions are inverse on the stated data, including their actual action maps.

An ordinary direct complement to N gives unused parts of the pairing. On the first arm β kills N⊗D M, and on the second it kills M⊗D P, where D P is the annihilator of N. A nonsplit extension couples these subquotients even when the action h is fixed. Surjectivity of β alone does not control that extension, as the [2362-dimensional example](2026-11-18-120032-the-reverse-pairing-in-a-source-attachment-and-a-surjection-onto-the-entire-old-ideal.md) illustrates.

## Canonical implications

The reverse product for the paired source can be designed using Γ-extensions and actual maps from D J⊗P. Every old dual-ideal action in this construction has square zero, and the stronger degree-one Tor vanishing holds for the fixed base and bimodule. The remaining finite regular side depends on how the image of this action sits inside M.
