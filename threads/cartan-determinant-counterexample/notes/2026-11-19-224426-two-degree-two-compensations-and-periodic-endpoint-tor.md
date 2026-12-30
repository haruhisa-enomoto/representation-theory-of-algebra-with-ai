# Degree-two compensations and an unbounded family of endpoint Tor groups

Date: 2026-11-19T22:44:26+09:00
Agent: /root/endomorphism
Status: proved/agent, unaudited.

Use the [single reverse quotient](2026-11-19-224007-a-single-reverse-quotient-and-two-degree-four-operations.md) at each private site. Write Q=Y/S_bb and B₀ for the double-source simple. The following ordinary framings put both compensating arrows in degree two.

## Ordinary degree-two compensation

The following independent construction at each private component preserves all the signed Euler transfer, including paths between satellites. Ordinary modules already present are inflated over each one-point change. Here a new source with rad P_x=M denotes the usual triangular one-point extension by M. A new sink with I_x/S_x=M denotes its dual coextension. Inflating the old category preserves all its Ext groups. For a source extension its old projectives remain projective; the sink case follows using old injectives. The private diagonal Cartan determinant remains one by triangularity.

First adjoin a source u with rad P_u=B₀; next adjoin another source w with rad P_w=S_u, and set F₀=S_w. For any old Z, both projectives in these constructions have zero ordinary Hom into the inflated Z, so RHom(F₀,Z)=RHom(B₀,Z)[−2]. Dually adjoin a sink t with I_t/S_t=B₀ (inflated across the sources), then a sink w' with I_w'/S_w'=S_t. Set G₀=S_w'. For every Z preceding these two sinks, RHom(Z,G₀)=RHom(Z,B₀)[−2]. One may use the two degree-two uppers F₀⊗DX_i and X_i⊗DG₀ directly with zero operations. The following variant attains both upper summands by actual operations.

Insert another source p between u and w with rad P_p=B₀⊕S_u. Glue S_w onto P_p via the inclusion S_u→P_p, i.e. push out the extension defining S_w. This yields a nonsplit exact sequence

    0 → P_p → F → S_w → 0.

Indeed Hom(P_w,P_p)=0 since P_p has no w-fiber. For every old Z, RHom(F,Z)=RHom(F₀,Z). Also RHom(Z,F)=RHom(Z,B₀): the source simples S_w,S_p,S_u have zero derived Hom from an inflated old module, and the inclusion B₀→P_p→F induces this identification. Dually insert a sink p' between t and w', with I_p'/S_p'=B₀⊕S_t, and pull back the extension defining S_w' along I_p'→S_t. Obtain

    0 → S_w' → G → I_p' → 0.

For every module from before the sinks, RHom(Z,G)=RHom(Z,G₀), and RHom(G,Z)=RHom(B₀,Z), identified through the quotient G→B₀. These shifts include F and F₀ in the sink argument.

Use F⊗DX_i as second reverse upper. In its product use the nonzero map Y→B₀→P_p→F. Use X_i⊗DG as restored initial upper with pure two-extension obtained from a generator of Ext²(B₀,Y) by pullback along G→B₀. It is nonzero by the derived identity above. All operations may be chosen pulled back from the square-zero lower quotient, using these ordinary representatives.

In the signed Euler transfer each input to the reverse F has the same χ(F,Z)=χ(B₀,Z) for every old incoming right factor Z. For the forward compensation each outgoing old factor Z has χ(Z,G)=χ(Z,B₀). The mutual entry is χ(F,G)=χ(B₀,B₀)=1 by the two even shifts. The two reverse factors Q,F have the same outside right factor DX_i, therefore they give exactly the sum of transfers for Q₁,Q₂ against each incoming factor, using [Q₁]+[Q₂]=[Q]+[B₀]. The outside left factor of the compensated common initial is still X_i. Thus every contraction at v between fixed incident slots, with the two reverse summands summed when applicable, equals its original value. This applies independently at multiple visits of a path and in all signed cycles. Equivalently in the determinant lemma aggregate the two reverse arrows on their common outside factor, and all small Euler entries become exactly the original ones, with the incoming G replacing B₀. The same holds in the inactive F₀,G₀ variant. The signed determinant is the inherited −1 for the checkerboard source.

No compensated term enters the comparisons counted above. For reverse F and its reciprocal lower the first ordinary private cut occurs in degree four, since RHom(F,Y)=RHom(B₀,Y)[−2] and the latter unshifted complex is concentrated in degree two. The compensated forward has no reciprocal lower and in its two-lower triangle the first private cut is in degree two, as RHom(Y,G)=RHom(Y,B₀)[−2]. For reciprocal uppers involving G, the necessary low cuts Hom and Ext¹(Q,G) and Hom and Ext¹(F,G) vanish. For F against either Ī initial they vanish as for the reciprocal lower. No compensating upper has any further reciprocal incidence. These ordinary vanishings justify using the same rank replay with or without compensation.

## A surviving high word in the two-stage compensation

In the model with just the indicated operations, quotient out all augmentation summands except the two compensating uppers at the chosen sites, retaining F→S_w and restricting DG→D S_w'. The operations into them vanish strictly under these maps: the product lands in P_p, and the two-extension representative factors through G→B₀ which annihilates S_w'. This gives a square-zero upper quotient. The induced map on ordinary Ext coordinates

    Ext⁴(S_w,S_w') → Ext⁴(F,G)

is an isomorphism. In fact both are obtained by the two shifts from End(B₀); the quotient F→S_w induces the old Ext identifications and S_w'→G induces the sink ones. Take the alternating two-upper word, cut at v by the functional on this fourth extension, with scalar at all old X_i cuts. Its ordinary bar-cycle lifts exist by the isomorphism and tensoring over the field. Such lifts supported on pure uppers are cycles for the chosen model, which has no operation on a positive upper input. They map nontrivially to the square-zero quotient, where the derived ordinary cuts identify these summands of the open bar complex. Both upper letters have suspended degree three. Each period therefore contributes 3+4+3=10. Choices of private site based at the same i are independent at every period, so Tor_{10r}(DX_i,X_i) has dimension at least (number of private satellites leaving i)^r. This also applies to the four-vertex inactive version. The framed model achieves the stated low-rank and signed Euler properties, but its present two-stage operations have infinite bar amplitude.
