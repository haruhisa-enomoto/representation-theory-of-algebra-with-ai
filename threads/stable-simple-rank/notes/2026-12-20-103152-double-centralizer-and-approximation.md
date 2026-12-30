# The double centralizer as one rejection

Date: 2026-12-20T10:31:52+09:00
Agent: Codex /root/construct
Status: proved/agent, without independent or owner review.

Use the notation of [Claim 85](2026-12-20-080243-relative-approximations-and-their-exact-grothendieck-group.md). Put E=End_B(U), acting on the left, C=End_E(U), P=B/ann_B U, I=trace_B U and R=B/I. No faithfulness modulo socle is needed for the first part. For a module M write κ M for the intersection of the kernels of all maps M→U.

Let α:P→U^a be the minimal left add U approximation, with Q=coker α. Choose an E-projective cover E^a→U in vertex notation, sending the generators to a family u called the coordinates. Its dual over E with coefficients U embeds C in U^a by evaluation at u. A presentation of U shows that this image is the kernel of a map U^a→U^b with entries from E. The composite P→C→U^a is exactly α, since all maps P→U are specified by their values on 1 and postcomposition is the E-action. Minimality follows from the cover property.

Every map Q→U is a row of E-linear combinations of the coordinates vanishing on P, hence a relation on u. These relations together cut out precisely C in U^a. Thus

    C/P = κ Q

canonically on left B-modules, using the inclusion P→C. This holds blockwise on each P eⱼ by choosing the E-projective covers of each eⱼ U separately. In particular the B-action on the gap is killed by I. Applying the same argument on the opposite side to Dₖ U, with trace ideal I (by Frobenius duality and Nakayama stability), shows also that the right action is killed by I. If U is faithful over Γ=B/soc B, this gives a semisimple gap on both sides.

In the mutually faithful case one can be more explicit. Let s=(dim Hom_B(Dⱼ,Uᵢ)) be the socle matrix and t=(dim Hom_B(Uᵢ,Dⱼ)) the top matrix, both m by n. On P eⱼ the approximation has U-multiplicity tᵗ eⱼ, since rad E acts on U with span L U. All maps Q→U composed with the quotient are radical matrices in E by minimality and hence kill soc U^a by stable semisimplicity. Thus soc U^a/soc P embeds in κ Q, and

    [C/P] ≥ s tᵗ − [soc P]

as entrywise composition matrices. Moreover Claim 74 applied with A,B exchanged gives Ω_A F₀Q ≅ rad_A Σ_A T (up to the Nakayama relabeling of the P labels). Therefore the same gap is described columnwise by

    (C/P)eⱼ ≅ Ext¹_Λ(T,rad_A Σ_A T_{j'})    as B/L-modules,

with the right-hand vector arranged by the labels of T. Indeed apply the rejection formula to X=Ω_A F₀Q and use Σ_B G₀ X ≅ Q on minimal representatives.
