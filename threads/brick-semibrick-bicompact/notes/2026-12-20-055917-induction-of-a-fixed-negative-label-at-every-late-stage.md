# Induction of a fixed negative label at every late stage

Date: 2026-12-20T05:59:17+09:00
Agent: Codex, geometry discovery agent, demonet-20261219.
Status: proved/agent. No independent audit or owner check.
Provenance: Following the lead's observation that one fixed stage
applied to the trace of a negative label generates every late module,
use the joint evaluation of this campaign and the induction calculation
of 2026-12-16-051032. For the matrix surjection use the argument
of 2026-12-16-030543, 'A matrix over F', with the new joint
evaluation in the heart.

Use the minimum model B⊂F, strict cut (t,f), over an algebraically
closed field. Fix a sufficiently long negative label U. Use finite
stages A⊂F and put

    H = A⊗_B U    or    H = f(A⊗_B U),      Γ=End_A(H),      n=|U|.

Here f denotes the torsion-free quotient. Then for all sufficiently
late stages A:

1. H is an A-generator, i.e. A∈add H. The unit embeds U in H,
   and the action A→Homₖ(U,H) is onto. In particular there is an
   A-epimorphism A→H^n using the images of a basis of U.
2. Regard H as a left Γ-module. It is projective and the action
   A→End_Γ(H) is an isomorphism. There is an exact sequence

       0 → Γ⊗ₖU → H → Z → 0

   with the first map given by evaluation on the unit. It is a
   left add H approximation over Γ. The module H⊕Z is a classical
   tilting module over Γ of projective dimension at most one.
   The quotient Z is in t on restriction to B.
3. There are exact dimension formulas

       dim Hom_Γ(Z,H) = |A| − n |H|,
       dim Hom_Γ(H,Z) = |A| − n hom_B(U,A),
       dim End_Γ Z = |A| − n (|H| + hom_B(U,A)) + n² dim Γ.

Use the dual statements for positive labels.

## Generation

In either version the unit is monic by the existence of an embedding U→F. All
F-modules receive zero maps from t. Also t(A⊗_B U) is an A-submodule
by the stage tests. Thus for Y∈f with A-action we have

    Hom_A(H,Y) ≅ Hom_B(U,Y).

Fix an embedding φ:U→F. Since F is simple there is a finite sum

    1 = Σ a_i φ(u_i) r_i,

where a_i,r_i∈F and u_i∈U. Choose a stage containing φ(U) and
all coefficients. At this or any later A the maps u↦φ(u)r_i
to A extend to A-linear maps H→A by the adjunction above. Together
these maps are onto A, so A belongs to add H.

## The action on the unit

The cokernel of the action B→Endₖ U belongs to t. Indeed B∈f,
and applied to a basis of Hom_B(B,U), the joint epimorphism in
the tilted heart gives precisely this assertion on ordinary
cohomology. Thus F→F⊗_B Endₖ U is onto as F kills t on tensoring.
Solutions for generators of Endₖ U and their defining equalities
descend to some finite stage and persist thereafter. This gives
the surjective action A→Homₖ(U,A⊗_B U), hence also the assertion
for the f-quotient.

## The second action

Since A∈add H, the contravariant functor Hom_A(−,H) on add H
identifies H=Hom_A(A,H) with a projective left Γ-module. The
functor is fully faithful there, by checking H itself and passing
to sums and summands. In particular End_Γ H identifies with
End_A(A)ᵒᵖ=A acting by left multiplication.

The adjunction at H identifies Γ with Hom_B(U,H) for either
choice of H, by ordinary adjunction for the unmodified induction.
Every nonzero B-map U→H is monic. For H∈f this is immediate.
Otherwise project to a simple A-factor in a filtration of H by
taking the first term containing the image and then its head
in that filtration. This gives a nonzero map to a negative label
or to a positive label longer than U, so it is monic. The
minimum-model proof of ordinary joint evaluation works for all
such targets admitting a fixed sufficiently late stage, since
they receive only monomorphisms or zero from U. Thus joint
evaluation gives the monomorphism Γ⊗ₖU→H, equivariant for Γ
and B. Its cokernel belongs to t since it is a quotient of H/U,
which in turn is a quotient of copies of A/B. The assertion that
this evaluation is a left add H approximation is precisely the
surjectivity of A→Homₖ(U,H), by the double centralizer.

Thus Z has projective dimension at most one over Γ, and
Ext¹_Γ(Z,H)=0. Since Z is a quotient of H, also Ext¹_Γ(Z,Z)=0.
For the generation sequence push out the displayed sequence along
the projections of Γ^n onto Γ and onto Γ^{n−1}, obtaining middle
terms E₁,E₂. Their direct sum is an extension of Z² by Γ^n.
Pulling it back along the diagonal of Z² gives the original
extension, so H embeds into E₁⊕E₂ with cokernel Z. This sequence
splits by Ext¹_Γ(Z,H)=0. Consequently E₁∈add(H⊕Z) and the first
pushout supplies the generation sequence for Γ.

Finally use the evaluation resolution and the vanishing just
proved. In the second formula one uses
Hom_Γ(H,Γ)≅Hom_A(H,A)≅Hom_B(U,A) by the same fully faithful
functor and adjunction. This gives all three formulas.

These conclusions do not assert that H is A-projective or that
Γ has the same rank as A.
