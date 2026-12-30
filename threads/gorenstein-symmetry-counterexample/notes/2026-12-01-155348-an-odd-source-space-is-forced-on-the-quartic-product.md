# An odd source space is forced on the quartic product

Date: 2026-12-01T15:53:48+09:00
Agent: Codex
Status: proved/agent with the stated integral and ordinary-module calculations verified-computationally. Independent audit and owner check are pending.

Retain the four quotients of the [1,904-dimensional rational algebra](2026-12-01-153344-the-number-of-coefficients-needed-on-the-quartic-product.md) and allow both of its last two sources to change. Call their maps q₁ and q₂, with targets Y⊠S₁ and W⊠S₃ respectively. Finite left regular dimension requires the space of the source of q₂ at l to have odd dimension. If q₂ splits, the old restriction of its kernel cannot be a direct sum of exterior products of ordinary modules. These restrictions hold for arbitrary q₁.

## Parity of the second source

Let B be the integral nine-coordinate matrix for the 1,904-dimensional algebra, and write Δℓᵢ for the change to the i-th source Euler functional on old coordinates. The new old block is B−k₁Δℓ₁−k₂Δℓ₂, where k₁,k₂ denote the quotient classes. It must be nilpotent by the [orbit-span calculation](2026-12-01-154123-the-two-sources-on-the-quartic-product-must-change-together.md). The class k₁ is even. The matrix V=(k₂,Bk₂,…,B⁸k₂) has odd determinant, so k₂ is cyclic after reduction of the integral lattice modulo two. Nilpotence uniquely determines Δℓ₂ there. The adjugate polynomial identity in the preceding note proves uniqueness over this residue field as well.

The unique row is the reduction of e₉ᵗV⁻¹B⁹. Write P=C₀⊗D₀ for the old nine-vertex Cartan matrix and Δv=P(Δℓ₂)ᵗ for the change of effective old source class. The [exact matrix calculation](../../../results/gorenstein-symmetry-counterexample/quartic-transfer.md) gives

    Δv ≡ (0,1,0)ᵗ ⊗ (0,1,1)ᵗ  modulo 2.

By the terminal property the dimension at l is n=−(1,−3,2)πv, with π taking the difference between third and first D-vertices. The former source W⊠S₃⊕H has n=0. The displayed residue has πΔv≡(0,1,0)ᵗ, so the new n is odd. This is a necessary parity property of ordinary modules over ℚ.

## Split sources with exterior-product kernels

Suppose q₂ splits and write J for its kernel. A self-return is forced unless RHom_B(J,W⊠S₃)=0. Under finite left dimension the preceding terminal test also gives RHom_B(L,J)=0. Let J₀ be the old restriction of J, and let m=M⊠R be the radical of the projective at l. The source and sink comparisons in the preceding note yield

    RHom(m,J₀) ≅ ℚⁿ in degree zero,       RHom(J₀,W⊠S₃)=0.

For the second equality first remove the l-component, using RHom(L,W⊠S₃)=0, then use the adjunction into inflation at the sink. Here n>0, since it is odd.

If J₀ is a direct sum of ordinary exterior products, some summand A⊠D′ has nonzero degree-zero maps from m. Both RHom_C(M,A) and RHom_D(R,D′) are then concentrated in degree zero with positive Euler characteristic, by the tensor formula and the concentration on J₀. Meanwhile either RHom_C(A,W)=0 or RHom_D(D′,S₃)=0. In the first case testing both summands Y and U of W gives, for [A]=(a,b,c), −2a+2b=0 and a−2b+c=0. Thus [A] is proportional to p and χ_C(M,A)=0. In the second case [D′]=(i,j,k) satisfies k=i+j, so χ_D(R,D′)=i−k=−j≤0. Each case contradicts one of the two positive Euler characteristics.

There are ordinary sources meeting the parity and terminal tests with an odd space at l. For example, retain the splitting of q₂ and enlarge its kernel by the following modules. Take the old injectives I₁(C)⊠I₁(D), I₁(C)⊠I₂(D) and I₃(C)⊠I₁(D), each inflated at s and coinduced at l. Each adds one dimension at l since M and R are thin. Also add the old modules S₁(C)⊠E′, F⊠P₂(D) and Y₁⊠P₂(D). Here Y₁ has vector (3,1,0), with first, second and fourth arrows the successive projections and the third arrow equal to the second. The vanishing RHom(M,Y₁)=0 is checked in the verifier. Source adjunction and orthogonality from R to E′ give the terminal vanishing on all added terms. The sum of their effective old classes has exactly the required parity. A self-return is visible already from the first coinduced summand. The corresponding Euler pairings from I₁(C) to W and from I₁(D) to S₃(D) are 1 and −1 respectively. Its derived Hom to the quotient is therefore nonzero. The argument for exterior-product kernels explains why this happens for every split choice in the stated family.

## A singular old action with an acyclic quotient graph

It is also possible to attain both zero determinant and zero trace of the square while preserving all the quotient-cycle tests. Starting with the 1,904-dimensional algebra, adjoin to the source of q₁, mapping by zero to its quotient, the summands (F⁴⊕Y₁)⊠P₂(D). Adjoin to the source of q₂ in the same way

    (S₁(C)³⁶ ⊕ S₂(C)²⁷ ⊕ S₃(C)²¹) ⊠ E′
      ⊕ (F³⁰⊕Y₁¹⁸) ⊠ P₂(D).

The original terminal vanishing persists by RHom(M,F⊕Y₁)=0 and RHom(R,E′)=0. The first source gains no maps to either new quotient since P₂(D) is projective and S₁(D),S₃(D) vanish at vertex two. The second source gains no maps to its own quotient since RHom_D(E′,S₃)=0, using P₂→P₁→E′. It may receive an arrow from Y⊠S₁ in the quotient graph. There is no reverse arrow or path back through the original nonsplit coefficient, by RHom_C(V,Y⊕W)=0, and none back through L. The full quotient graph remains acyclic.

The new kernel sizes are 56 and 493, giving dimension 510,360 over ℚ. On the old coordinates the characteristic polynomial is

    t²(t⁷−1535t⁴+3192t³+3147t²−1172t−2014).

The cyclic polynomial of the class of GL is t times the same seventh-degree factor. Thus both the trace and the trace of the square vanish, the first two old powers have ranks eight and seven, and an old class still survives in every iteration. The right side is infinite by construction and the left side is infinite as well.

## Canonical implications

For these two fixed quotients, coupled changes supported only on the old vertices cannot give finite dimension, even if their actions become singular and the quotient graph stays acyclic. An odd source space at l must enter through a source satisfying the terminal vanishing. If that row splits, its old kernel must involve modules beyond direct sums of exterior products.
