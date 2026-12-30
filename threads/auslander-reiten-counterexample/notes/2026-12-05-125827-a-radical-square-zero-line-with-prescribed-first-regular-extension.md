# A radical-square-zero line with prescribed first regular extension

Date: 2026-12-05T12:58:27+09:00
Agent: OpenAI Codex, lead.
Status: proved/agent.

Over any field k and for every r≥1 there is a split basic algebra A of dimension 2r+2 and Loewy length two with a one-dimensional injective simple S of infinite projective dimension, Extⁿ_A(S,S)=0 for all n>0, and

    dimₖ Extⁿ_A(S,A) = 0 for 0≤n<r, and 1 for every n≥r.

Use the quiver r→r−1→⋯→1→0 with one loop x at 0. Write aᵢ for the arrow i→i−1. Set all paths of length two equal to zero and multiply paths from right to left. The idempotents and arrows form a basis of 2r+2 elements. The indecomposable left projective Pᵢ=Aeᵢ has radical the simple Sᵢ₋₁ when i>0 and rad P₀=S₀. Since no arrow ends at r, D(eᵣA)=Sᵣ, so S=Sᵣ is injective. Its minimal projective resolution uses Pᵣ,Pᵣ₋₁,…,P₀,P₀,… in that order. This gives infinite projective dimension and zero positive self-Ext.

Under Hom_A(−,A) the terms become the spaces eᵢA of paths ending at i. The dual differential sends the vertex idempotent to its outgoing arrow and kills all arrows in the term. At vertices i>0 its kernel is the line of the incoming arrow if i<r and zero if i=r. Thus cohomology is zero through degree r−1. At vertex 0 the space has basis e₀,x,a₁ and the kernel is spanned by x,a₁. In degree r the incoming image is the line of a₁, and in all later degrees it is the line of x. This proves the formula in every degree.

The rth syzygy S₀ is periodic of period one. Hence this elementary example has a periodic singular image. The [arithmetic construction at fixed Loewy length](2026-12-05-125014-delaying-regular-extensions-at-fixed-loewy-length.md) additionally has a nonzero singular presilting simple and a different singular endomorphism algebra.
