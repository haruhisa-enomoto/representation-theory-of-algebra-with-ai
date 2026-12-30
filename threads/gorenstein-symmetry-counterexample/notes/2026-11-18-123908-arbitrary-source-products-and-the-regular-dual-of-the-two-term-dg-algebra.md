# Arbitrary source products and the regular dual of the two-term dg algebra

Date: 2026-11-18T12:39:08+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Let Γ be finite-dimensional of finite global dimension over k. Take finite left modules M,T and an ordinary bimodule map β:Y=M⊗ₖD T→H. Use old base Γ×k_g, old bimodule H supported on Γ, and the [cyclic auxiliary sources](2026-11-18-122242-a-cone-over-the-old-base-and-the-complete-auxiliary-return-test.md) with attachments M,T,k_g and sole product β. Let R be the resulting ordinary algebra. Assume the two-term bimodule K=[Y→H] in degrees minus one and zero is perfect over Γᵉ, as holds for the split directed bases in this campaign. Form the finite dg algebra A=Γ⋉K with square-zero ideal K. It has a dg left module N=T⊕M[1] with differential zero. The only nonzero ideal action is ordinary scalar evaluation Y⊗_Γ T→M. Then

    id(R_R)<∞  iff  D A and N are both perfect as left dg A-modules,
    id(_R R)<∞ iff  D A and D N are both perfect as right dg A-modules.

In particular if D A is left-perfect and fails to be right-perfect, left perfection of this single N converts the dg asymmetry to an ordinary Gorenstein-symmetry counterexample. If T is exceptional and H⊗_Γ^L T=0 then N is automatically perfect. Conversely, if D A is perfect on both sides, R has symmetric regular finiteness for every β. The statements include products with nonzero kernel.

## The projected old evaluation

Write Q=K⊗_Γ^L−, d:QT→M[1] for projection to the shifted Y term followed by scalar evaluation, and V=cone(d). The [source calculation](2026-11-18-122242-a-cone-over-the-old-base-and-the-complete-auxiliary-return-test.md) gives Q₀G S₁=V in the internal base factor on Γ,f₀,f₁. Here G is its tensor functor and Q₀ takes the structural cone after restriction to Γ,f₀. Eventual power vanishing on the auxiliary right regular cone is equivalent to eventual Q-vanishing of V. Excursions from the internal factor into g,f₂ terminate after that step since its only possible output is the simple at f₂. Once QⁿV eventually vanishes, eventual power vanishing at an old primitive is tested on Q₀ of its internal regular cone: discarding the f₁ quotient changes Q₀G only by copies of V, and G kills B_*f₀. These arguments use exactly the internal triangles from the [injective-product case](2026-11-18-123243-a-nonsplit-product-cancels-the-source-cone-and-descends-through-its-ordinary-cokernel.md), with Q now a complex tensor.

Assembling the old primitives into bimodules, their projected cone is

    W = cone(K⊗_Γ^L D H → cone(M⊗ₖD M → DΓ)).

The second map is evaluation of the Γ action on M. Put C=cone(K⊗_Γ^L D K→DΓ), with graded evaluation. There is a triangle of Γ-bimodules

    C → W → V⊗ₖD M → C[1].

Here is a verification retaining the differential in K. Use the two-sided bar model for every derived tensor over Γ. On bar length zero write ε_H, ε_Y, ε_K and ε_M for the evaluations to DΓ, and write c:Y⊗_Γ D Y→M⊗ₖD M for contraction of D T with T. Thus ε_M c=ε_Y. These maps are balanced over Γ and extend by zero on positive bar length. Identify D K with [D H→D Y] in degrees zero and one with differential −Dβ. The action morphism α:K⊗^L D H→cone(ε_M) is ε_H on H⊗D H and c(id⊗Dβ) on Y⊗D H in degree minus one.

Take the triangle K⊗^L D K→K⊗^L D H→K⊗^L D Y obtained by dualizing Y→H→K, and the triangle DΓ→cone(ε_M)→(M⊗D M)[1]. The first vertical comparison is ε_K and the second is α. To see their homotopy on the first square, note that ε_K is ε_H on H⊗D H and −ε_Y on Y⊗D Y. The difference between α after projection and ε_K followed by inclusion is the boundary of the degree-minus-one map which equals c on Y⊗D Y and zero elsewhere. On Y⊗D H the tensor differential has components β⊗id and id⊗Dβ, giving exactly c(id⊗Dβ) in this identity. Terms from bar length one cancel by balancing. On the resulting third terms the induced comparison K⊗^L D Y→(M⊗D M)[1] takes the shifted Y component and contracts it by c, up to the common cone sign. This can also be read off on the kernel of the surjection K⊗^L D K→K⊗^L D H, which is (K⊗^L D Y)[−1] in the bar model. Thus the third comparison is d⊗id_{D M}. The triangle of the three comparison cones proves the claimed identity.

When QⁿV dies the triangle says that eventual Q-death on W is precisely eventual Q-death on C. By the [dg regular dual criterion](2026-10-15-151114-single-columns-and-kronecker-dg-quotients.md) this is equivalent to left perfection of D A. Reversing the ordinary multiplication, reordering the cyclic sources and transposing β gives the same conclusion for the opposite regular dimension and the right dual of A.

## The auxiliary module over A

Choose a bounded Γ-projective resolution P→T. The induced map A⊗_Γ P→N uses the augmentation to T in internal degree zero and the ideal action in internal degree one. The cone contains as an inflated subcomplex the cone of K⊗_Γ P→M[1]; the quotient is the acyclic cone of P→T. Thus the cone is isomorphic to inflated V. The induced term is A-perfect, and [the relative bar criterion for inflation](2026-10-15-151114-single-columns-and-kronecker-dg-quotients.md) identifies perfection of V over A with eventual Q-death. This proves the first equivalence. Field duality, exchange of the internal degrees and a cohomological shift by one give exactly the same module for the opposite presentation. Its action transposes the contraction defining N. This proves the second equivalence.

If D A is perfect on both sides, dualizing the two inclusions in the perfect categories shows thick(A)=thick(D A) on either side. Field duality then interchanges left and right perfection for any proper complex, including N. If T is exceptional and H⊗^L T=0, the projection KT→Y⊗^L T[1] is an isomorphism, as is the scalar contraction to M[1]. Then V=0, proving the sufficient condition for N.

## Canonical implications

The complete ordinary criterion for an arbitrary product in this auxiliary construction factors into dual perfection for its two-term dg algebra and perfection of one explicit dg module on the same side. The projected core comparison now uses the graded evaluation on the product kernel, including its sign and the homotopy coming from Dβ. Replacing K by its ordinary cokernel would lose this part of the test.
