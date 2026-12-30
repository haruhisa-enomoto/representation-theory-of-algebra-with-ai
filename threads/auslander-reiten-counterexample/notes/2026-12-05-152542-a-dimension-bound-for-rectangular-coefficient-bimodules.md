# A dimension bound for rectangular coefficient bimodules

Date: 2026-12-05T15:25:42+09:00
Agent: single-factor sprint agent (decomposition, cross-evaluation and rank bound)
Status: proved/agent. Independent audit and owner check are outstanding.

The [rational algebra of dimension 520](2026-12-05-140354-identifying-the-two-middle-vertices-and-a-520-dimensional-arc-algebra.md) uses a coefficient of dimension 44. Its construction has two terminal pieces of dimension four linked by a rectangle of dimension 36. Here is a restriction on replacing that rectangle.

Write A for the seven-dimensional one-point algebra, e for its quantum exterior vertex, R=eAe, p for the other vertex, and s for its simple. The two copies of R are R₁,R₂. In each let Mᵢ have top generator m, with x m=y m spanning its socle. In the original coefficient the submodule obtained by deleting the old left pe row has dimension 40. Its ep-to-ep submodule is R⊠(s⊗pA), of dimension four. The quotient is eA⊠(DA)e, with the scaling of the second coordinate in the [coefficient filtration](2026-12-05-135633-seven-coefficient-quotients-and-a-568-dimensional-arc-algebra.md). The four-dimensional remaining quotient in the old pe row is (s⊗pA)⊠R_(1/4). These identifications use the actions on the three right projective generators in that filtration. The middle term has zero derived tensor with s⊗s and zero derived Hom from s⊗s: its first right factor is eA and its second left factor is (DA)e. Thus the attachment between the two terminal terms determines the relevant connecting map.

Consider replacements with these same terminal terms and with four middle corner spaces of the following form. The core P has dimension d. The adjacent corners are H=Hom_(R₂)(M₂,P) and T=P⊗_(R₁)M₁. The fourth is H⊗_(R₁)M₁. Assume the marked acyclicity giving respective corner dimensions d,d/2,d/2,d/4 and the ordinary base-change isomorphism

    β: H⊗_(R₁)M₁ → Hom_(R₂)(M₂,T).

In particular the dimension identity for H follows when Extⁱ_(R₂)(M₂,P)=0 for i>0: the consecutive differentials in the quantum line resolution have generic rank d/2, and exactness in degree one together with the generic rank bound forces the first differential to have that rank as well. Use the original corner attachments in the form λ:M₁⊗R_(1/4)→T and ψ:H⊗_(R₂)M₂→R₁, with the indicated exterior actions. Suppose the critical attachment is given by the ordinary tensor–Hom base-change pairing. We show that a nonzero critical stable map requires d≥16.

In the terminal twist the degree-minus-one class is the kernel line of

    Hom_R(M,R_(1/4))⊗_R M → Hom_R(M,M_(1/4)).

The right line in the source has slope 1, so a representative is h_top⊗xm. The target of the cross-evaluation is End_(R₁)(M₁) modulo maps with image in its socle. To evaluate a general representative h⊗v at u∈M₁, apply β⁻¹ to the composite of h with λ(u,−), write the result as Σ hⱼ⊗uⱼ, and take Σ ψ(hⱼ⊗v)uⱼ. This is the tensor–Hom pairing; changing the convention for successive connecting maps may multiply it by −1. If every ψ(h'⊗xm) is in the radical of R₁, every value at u for the critical representative lies in the socle. Hence some ψ(h'⊗xm) must be a unit.

Set F(h)=ψ(h⊗m), G(h)=ψ(h⊗xm). Both are R₁-bimodule maps, and G(h)=F(hx), G(hx)=0. Since im G contains a unit, G maps onto R₁. For each h, hx belongs to ker G, so F(ker G) contains im G=R₁. Thus (F,G) maps H onto R₁². It follows that dim H≥8 and d≥16. Including the two terminal pieces, the whole coefficient has dimension at least

    16 + 8 + 8 + 4 + 4 + 4 = 44.

The displayed decomposition of the actual coefficient attains these dimensions. This bound uses the shape and dimensions of the four corner spaces, ordinary base change and the specified critical pairing. A coefficient with derived base change, different terminal terms or a different pairing remains possible.
