# A killed product kernel preserves both unbounded finite projective dimension families

Date: 2026-11-18T12:38:19+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

A shifted change of bimodule whose coefficient is eventually killed cannot interrupt the reflected lowering sequence. This applies even when the same coefficient was never known to die under the original tensor. In the three-source construction it gives two unbounded sequences of finite projective dimensions, which preclude either finite regular dimension.

## A cohomological bound from the tensor words

Let Γ be finite-dimensional of finite global dimension, and let K,J be bounded connective Γ-bimodule complexes. Here connective means cohomology in degrees at most zero. Assume a triangle

    K → J → (U⊗ₖD T)[s] → K[1]

for finite left modules U,T and a positive integer s. All tensors in the argument are derived unless indicated otherwise. Write Q=K⊗_Γ^L−. Suppose Q^q U=0 for some q≥1. Then Jⁿ⊗_Γ^L U has cohomology only in degrees at most −s floor(n/q).

Indeed expand Jⁿ⊗U by successive use of the triangle. It has a finite filtration by triangles with terms the words obtained by choosing K or (U⊗D T)[s] at each position. Each occurrence of the latter outputs U tensored over the field with a connective complex and shifted by s. A word with q consecutive K's acting on U is zero. This applies both at the right end and after any of the shifted coefficients, with the intervening field complex carried along. With r shifted factors, a nonzero word must therefore have n−r≤(r+1)(q−1), so r≥floor(n/q). Derived tensor of connective complexes is connective. The stated cohomological bound holds for each word and is preserved by extensions.

If a bounded right module complex H has, for arbitrarily large n, connective predecessors H^{(n)} such that H is an unshifted direct summand of H^{(n)}⊗Jⁿ, then H⊗U=0. In fact this fixed tensor is a summand of a complex with cohomology only in degrees at most −s floor(n/q), since tensoring on the left by H^{(n)} preserves this bound. No fixed nonzero cohomology degree can meet all the bounds.

## The two old weight sequences

Take now the [characteristic-zero Γ and the original J](2026-11-18-111036-a-central-character-separates-the-two-unbounded-resolution-families.md). Put H_m=M_m^σ=D L_m⁺ for the reflected right lowering modules. For every n the complex H_{m+n}⊗Jⁿ contains H_m as an unshifted summand. The two shifts at each positive lowering step split by the [vanishing of the degree-two Lie self-extension](2026-11-18-113803-sublinear-changes-cannot-repair-the-regular-resolution-along-a-growing-family.md). The preceding bound gives

    H_m⊗_Γ^L U=0 for all m≥0,      H_m⊗_Γ^L Kⁿ≅H_m⊗_Γ^L Jⁿ for all n≥0.

For the second identity, apply the triangle at each step. The intervening right inputs are shifts of the lower H_j, all of which kill the added coefficient. These powers survive through n=m and vanish at n=m+1.

The ordinary left lowering modules M_m also have finite Q lifetime. Applying Q^a for a≥q to the defining triangle tensored with any Z gives Q^{a+1}Z≅Q^a(J⊗^L Z), since the remaining term is a field complex tensored with Q^a U. Hence Q^{q+m+1}M_m=0. In the applications below H⁰K=J, so that H⁰(Q^m M_m) is the ordinary tensor J^{⊗m}⊗M_m=M₀≠0. This last identity uses connectiveness. Thus the lifetimes on both sides are finite and unbounded.

## Application to nonsplit first arms

Suppose J⊗_Γ^L T=M[1] for a finite left module M. In the [auxiliary three-source construction](2026-11-18-123243-a-nonsplit-product-cancels-the-source-cone-and-descends-through-its-ordinary-cokernel.md) use the bimodule extension 0→M⊗D T→H→J→0 adjoint to this isomorphism, a first-arm extension 0→U→M'→M→0, middle T and last arm k_g. The first product projects through M and the old g row is zero. The signed bimodule K=cone(M'⊗D T→H) sits in precisely the triangle above with s=2. In either orientation eventual tensor death on an inflated old Γ input is equivalent to eventual signed tensor death. In the internal base factor the nth tensor has projection Kⁿ on such an input, and one more internal tensor is P applied to that projection. Excursions into the auxiliary factor end after one step, since its only possible output from the internal factor is the simple at the last source and that simple has zero first tensor. These statements hold in the reversed numbering as well.

When Q^q U=0, the two finite unbounded old tensor lifetimes therefore give finite projective dimensions at least m on both sides for the corresponding inflated modules. Indeed their mth full tensors are nonzero and connective, and the [inflated dimension formula](2026-10-07-094556-square-zero-dual-regular-test.md) bounds pd below by m. Both regular injective dimensions are infinite. The same argument after taking the opposite applies if the reflected signed tensor eventually kills the reflected dual of T, the output of the transposed correction.

In particular, if T has any positive self-extension or has more than scalar endomorphisms, the construction always has infinite right regular dimension. The comparison at g has projected cone U⊗cone(D T⊗^L T→k)[1], by comparing the extension triangles as in the [533-dimensional construction](2026-11-18-123716-a-determinant-one-nonsplit-kernel-with-right-dimension-eleven-and-infinite-left-dimension.md). This is a nonempty sum of shifts of U if U≠0. A finite right g primitive would force eventual Q-death of U, which has just been shown to give two infinite regular dimensions. An infinite right g primitive itself precludes finite right regular dimension. For U=0 the original cokernel descent applies.

## Canonical implications

For the prescribed right finite side, a single changed first arm over a pure first Tor input requires an exceptional middle T and an infinite signed orbit of U. A finite right g primitive alone can force the opposite lowering family to survive. The argument applies to arbitrary extension classes and does not require a split signed bimodule or an independently established classification of the old J-mortal modules.
