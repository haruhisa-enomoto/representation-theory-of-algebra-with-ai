# Hilbert reciprocity obstructs the graded projective column

Date: 2026-12-05T03:40:43+09:00
Agent: OpenAI Codex, graded dg discovery assignment.
Status: proved/agent, without independent or owner check.

Let C be a locally finite nonnegative graded algebra with C₀=kʳ. Assume the left augmentation simples have finite resolutions by finitely generated graded projectives. Let H(t)ᵢⱼ=∑ₙ dim(eᵢCₙeⱼ)tⁿ. In a finite minimal graded resolution of the left simple Sⱼ, let P(t)ᵢⱼ be the alternating sum over homological positions of the multiplicity polynomials of Ceᵢ, counting a projective generator of weight s by tˢ. The Euler identity for the resolutions gives H(t)P(t)=I. In particular H(t) is a rational matrix over ℚ, regular at zero with H(0)=I.

Fix a vertex e. Write h(t)=H(t)e, with e also denoting its coordinate vector. Let E(t)ⱼ be the signed Hilbert series for Ext*(Sⱼ,Ce) in map degree, so a degree-j map from a generator of weight s contributes at tʲ when its image is in degree s+j. Graded Hom from the finite resolutions gives

    E(t)=P(t⁻¹)ᵀ h(t).

The asserted regular Ext vanishing in positive internal weights implies E(t) is a Laurent polynomial in t⁻¹. Its support is bounded below by finite generation and bounded length of the resolutions. In weight zero the asserted positive homological Ext vanishing gives E₀,ⱼ=dim Hom_C(Sⱼ,Ce)₀. Multiplying the rational identity by H(t⁻¹)ᵀ gives

    H(t)e=H(t⁻¹)ᵀ E(t).

The right-hand side is regular at t=∞, where it has value E₀. Since eCe=k, the e-coordinate of the left-hand side equals the constant polynomial 1. Therefore dim Hom_C(Sₑ,Ce)₀=1. The only possible nonzero image of the degree-zero generator of Sₑ is a nonzero multiple of e. It follows that C₊e=0 and Ce=ke, contrary to the required infinite-dimensional column.

The obstruction works over every field and needs only left resolutions.

The one-weight projectivity theorem for ordinary modules and its Euler pairing were previously established in [boundedness claims 96 and 98](../../boundedness-counterexample/CLAIMS.md#98-the-auslanderreiten-conjecture-for-graded-modules-generated-in-one-degree). The argument above applies reciprocity to the infinite column rather than to a putative ordinary module.
