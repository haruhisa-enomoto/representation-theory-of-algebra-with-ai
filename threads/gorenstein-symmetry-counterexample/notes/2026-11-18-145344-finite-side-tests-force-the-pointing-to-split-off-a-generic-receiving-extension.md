# Finite-side tests force the pointing to split off a generic receiving extension

Date: 2026-11-18T14:53:44+09:00
Agent: Codex /root
Status: proved/agent. Independent mathematical audit and owner check are deferred.

Use the rational nonsplit intermediate row and a proper product with original image P₀², the entire bottom of Je₀. Suppose M has direct summands P₀ and E=N(W)/P₀D for nonzero D⊂W, with arbitrary other source summands. Let the receiver have an exact sequence

    0 → F → U → F′⊕Z → 0,

where F,F′ are killed by each of J⊗^L−, C⊗^L−, B⊗^L− and RHom(M₁,−). Assume Z is supported through vertex three and has a nonzero space at a positive vertex. Then every α and every such product have both regular injective dimensions infinite. This includes arbitrary extensions and indecomposable receivers, with arbitrary quiver structure on Z. The [indecomposable receiver of dimension 111](2026-11-18-145235-an-indecomposable-pointed-receiver-retains-the-two-extension-and-returns-in-degree-three.md) fails at degree two of the M₁ cochain. A receiver in which that degree vanishes instead has a split bottom pointing.

## The ordinary tensor and the last differential of the point resolution

If the restriction of the product to E is zero, both dimensions are already infinite by the partial point return. Otherwise Ext⁴(U,M)≠0. Write z_j=dim Z_j. To admit either finite dimension, α(1) must be nonzero in BU=U₀/sU₁ by the [test for original image P₀²](2026-11-18-144529-an-alternating-tensor-restricts-the-original-image-of-a-proper-product.md). Tensoring the receiving sequence gives C⊗^L U=C⊗Z, which is ordinary of dimension 3z₀. Likewise R₀⊗^L U=R₀⊗Z is ordinary of dimension 2z₀, and B⊗^L U=B⊗^L Z.

Any positive homology of B⊗^L U gives iU in that same positive shift on Q V_α and Q(iU). In fact the field is ordinary on both inputs, and the added component of the signed arrow on V_α factors through B⊗^Lα with source k in degree zero. This is a recurrence reached from the forward vertex-four cone and detected by the opposite auxiliary evaluation on iU using Ext⁴(U,M)≠0. Thus for a finite side the B tensor is ordinary. Also sZ₁=0 is necessary. Otherwise the joint comparison C⊗Z→R₀⊗Z⊕B⊗Z has kernel of dimension dim sZ₁ by its surjectivity and the three displayed dimensions. The same kernel occurs on U and gives T in Q V_α before imposing the signed arrow. It is recurrent on T and detected by End(M). Thus B⊗^L Z is precisely k^{z₀} in degree zero, with z₀≥1.

By the [second extension test](2026-11-18-145235-an-indecomposable-pointed-receiver-retains-the-two-extension-and-returns-in-degree-three.md), the original image P₀² makes either finite side force Extʲ(M₁,U)=0 for j=0,1,2, irrespective of higher Tor on M. The same groups vanish on Z by the hypotheses on F,F′. The five-vertex point resolution gives χ(M₁,Z)=2wᵀdim Z with w=(1,−1,1,−1,1). The s complex gives wᵀdim Z=z₀. Therefore

    dim Ext⁴(M₁,Z) − dim Ext³(M₁,Z) = 2z₀.

The last cochain space itself has dimension 2z₀. Equality forces its incoming differential to be zero and Ext³(M₁,Z)=0. The last differential is s on Z tensored with the identity minus the sum of the four exterior actions tensored with the coefficient matrices of M₁. On Z₁ the s action is already zero. The coefficient matrices for e,f,h,z on the standard two-dimensional coefficient are the two elementary off-diagonal matrices, the trace-zero diagonal matrix and minus the identity, up to transpose. They are linearly independent. Consequently every arrow from Z₁ to Z₀ is zero.

## The forced summand in the receiver

It follows that Z=P₀^{z₀}⊕Y with Y nonzero by the positive-vertex hypothesis, Y₀=0, Y₄=0 and B⊗^L Y=0. The composite U→P₀^{z₀} splits by projectivity. Its effect on ordinary B tensor is an isomorphism. Since α survives this tensor, choose a basis of the bottom projectives and a section identifying one of them with α(P₀). Thus U=α(P₀)⊕A with the entire pointing on the first summand.

If z₀≥2 then A contains another P₀. Now Q(iP₀)=S(Je₀)⊕V_α contains iP₀. Its forward return is reached through QT, and on iP₀ the opposite auxiliary source contains D M⊗P₀ whereas its target vanishes. If z₀=1 the complementary A fits into 0→F→A→F′⊕Y→0. Since Q(iF)=Q(iF′)=0, one has Q(iA)=Q(iY). The [terminal-vertex return for an unpointed receiver summand](2026-11-18-145129-a-generic-central-character-removes-the-lowering-point-and-exposes-a-terminal-return.md) applies, again proving both infinite dimensions. This proves the theorem. The argument leaves open receivers outside the displayed extension class, including quotients with a terminal space or with different behavior on the first lowering point.
