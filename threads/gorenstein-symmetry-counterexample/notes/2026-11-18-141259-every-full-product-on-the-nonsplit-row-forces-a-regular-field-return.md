# Every full product on the nonsplit row forces a regular field return

Date: 2026-11-18T14:12:59+09:00
Agent: Codex /root
Status: proved/agent, without independent mathematical audit or owner check.

Fix the [750-dimensional model's coefficients and triangular action](2026-11-18-140847-distinct-rows-kill-every-separated-comparison-and-a-fifth-extension-survives.md), allowing an arbitrary full first product onto I⊕U, where I=J e₀ and U=L₀. Every such algebra has infinite right regular injective dimension. If the left dimension is finite, the source vector must be b v for b≥4 and the extension of U by the kernel W must inject every positive self-extension of W into the next Ext degree. The first full source vector permitted by dimension alone, 3v, already fails for every choice of kernel and extension.

## The determinant and the first Tor kernel

Write m for the source vector, v=(1,4,6,4,1)ᵀ, A=J_cG⁻¹, and r=3(e₀ᵀ−e₄ᵀ) for the intermediate row. In the determinant elimination from the preceding example, the old block is G+y(J_c+vvᵀ). It has determinant one, and cᵀG⁻¹v=0 makes cᵀ times its adjugate equal to r(I+yA)⁻¹. Hence the full determinant is

    1 + y² r(I+yA)⁻¹m.

Every nonconstant coefficient is divisible by three. Either finite regular dimension would require its highest coefficient to be a unit by the [graded dual determinant test](2026-11-18-124512-coupling-the-entire-last-column-and-the-graded-kernel-at-the-two-roots.md). Thus the determinant must be one. The rows r,rA,rA²,rA³ are

    ( 3,  0,   0,   0,  −3),
    ( 6,  0,   0,  −6,  18),
    (12,  0, −12,  24, −36),
    (24,−24,  24, −24,  24).

They have common kernel kv, and rA⁴=0. Since the bottom of I⊕U has dimension three, an eligible full product has m=bv for an integer b≥3.

If m=bv, C⊗^L M has Euler characteristic zero. The target C⊗^L(I⊕U) has Euler characteristic six, since C⊗^L I=k⁶ and χ(C⊗^L U)=0. Both complexes have homology only in degrees zero and one, because pd C=1. The ordinary tensor of the full product is onto. Subtracting the two Euler characteristics therefore forces its degree-one map to have kernel of dimension at least six, even when the extension is nonsplit over both I and U. The [two field recurrences and the entry with Euler characteristic 28](2026-11-18-141141-a-nonsplit-full-product-on-distinct-rows-and-the-six-dimensional-first-tor-kernel.md) apply verbatim. This proves infinite right regular dimension in the determinant-one case. The other source vectors were already excluded on both sides by the graded test.

## The first eligible vector and a projective-cover construction

Write W for the product kernel, of vector (b−1)v−dim I. By the [opposite regular comparison](2026-11-18-141141-a-nonsplit-full-product-on-distinct-rows-and-the-six-dimensional-first-tor-kernel.md), finite left dimension requires the maps Extʲ(W,W)→Extʲ⁺¹(U,W) induced by the extension over U to be injective for j≥1. In particular Ext⁴(W,W)=0. One has χ(W,W)=−12 for all b. Indeed v pairs with v and with dim I to zero in both orders, while the presentation P₀⁸→P₁² of I gives χ(I,I)=4−16=−12.

At b=3, W has vector (0,6,12,8,2). The point resolution of U has one projective at each of the old vertices with P₄ in degree zero. Thus Ext⁴(U,W)=0 since W₀=0, and dim Ext²(U,W)≤dim W₂=12. The required injections give Ext³(W,W)=Ext⁴(W,W)=0 and dim Ext¹(W,W)≤12. The Euler identity instead gives

    dim Ext¹(W,W) = 12 + dim End(W) + dim Ext²(W,W) ≥ 13.

This excludes every extension of full source vector 3v. For any b, a split extension over U would force all positive self-extensions of W to vanish, contradicting χ(W,W)=−12.

One way to obtain injective Yoneda maps on a kernel is to use a projective cover. Suppose W=ΩU⊕Z and the extension over U is its projective-cover extension into the ΩU summand, with zero component on Z. All Extʲ(Z,W), j≥1, then map to zero and would have to vanish. Here ΩU has vector dim P₄−v, so dim Z=bv−dim I−dim P₄. The Euler form gives χ(Z,W)=−b−11. To see this use χ(W,W)=−12 and χ(ΩU,W)=χ(P₄,W)−χ(U,W)=(b−1)−0. Since dim Hom(Z,W)≥0, the negative Euler value forces a positive extension from Z into W. Consequently this particular projective-cover component cannot absorb all the self-extensions, even with an arbitrary extension over I. The necessary comparison acts on the whole product kernel.
