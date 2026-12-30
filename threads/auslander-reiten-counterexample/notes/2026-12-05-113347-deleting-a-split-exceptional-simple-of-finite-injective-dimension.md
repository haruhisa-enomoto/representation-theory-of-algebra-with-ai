# Deleting a split exceptional simple of finite injective dimension

Date: 2026-12-05T11:33:47+09:00
Agent: OpenAI Codex, ordinary-ascent assignment.
Status: proved/agent.

Let B be finite-dimensional and basic with a split simple left module U, of finite injective dimension, such that RHom_B(U,U)=k. Suppose U has infinite projective dimension. Write f for its primitive vertex, e=1−f, R=eBe, P=eBf on the left of R and N=fBe on the right. Then P has infinite projective dimension, N has finite projective dimension, and the induction `i(Y)=Be⊗_R^L Y` induces an equivalence

    D_sg(R) ≃ D_sg(B),       iP[1] ≃ U in D_sg(B).

In particular the arithmetic simple directly gives an ordinary module P with exactly its singular graded endomorphism algebra over a finite algebra with one fewer simple. Unlike the original U, P need not be an ordinary exceptional module.

The projective columns of B give the exact regular-target complexes

    RHom_B(U,Be) ≃ fib( N → RHom_R(P,R) ),
    RHom_B(U,Bf) ≃ fib( fBf → RHom_R(P,P) ).

Thus boundedness of RHom_B(U,B) is equivalent to simultaneous boundedness of RHom_R(P,R) and RHom_R(P,P). In particular the new corner has a nonprojective ordinary module with both eventual vanishing properties exactly when the chosen U has bounded regular Ext. It does not remove a known unbounded tail.

## Proof

The ideal BeB is the kernel of B→k at the marked vertex. Indeed, any remaining arrow from f to itself would give a self-extension of U. In more detail, the vanishing Ext¹(U,U) means `f rad B f ⊂ f(rad B)²f`. Modulo BeB every factorization through another vertex vanishes. The remaining radical at f therefore equals its own square and is zero, by nilpotence. Thus B/BeB=k, with underlying left module U and underlying right module DU.

There is a canonical triangle of B-bimodules

    Be ⊗_R^L eB → B → C.

Multiplication at e on either side makes the first arrow an isomorphism, so every cohomology module of C is supported only at f. It is a sum of copies of U on the left, because B/BeB=k. Also C is connective, with H⁰(C)=k. Since `Tor_i^B(DU,U)=D Ext^i_B(U,U)` vanishes for i>0, the hyper-Tor spectral sequence for `DU⊗_B^L C` has only its zero Tor row. It converges, for instance because DU is right-perfect by the finite injective dimension hypothesis. But tensoring the triangle by DU kills the induced term and gives `DU⊗_B^L C=DU` in degree zero. Thus H^j(C)=0 for j<0, and C is the quotient bimodule k. This proves the stratifying-ideal identity `Be⊗_R^L eB ≃ BeB`.

Right multiplication by f gives `iP → Bf → U`. Left multiplication by f gives the right-module triangle `N⊗_R^L eB → fB → DU`. Right and left induction at e are fully faithful and preserve coproducts. Such an induction reflects compactness of any induced object that is compact in the ambient category: test the object against coproducts inside the essential image. The second triangle makes its first term perfect, so N is right R-perfect. If P were left R-perfect, then iP and U would be perfect, which is impossible.

As a right R-module Be=R⊕N is perfect. Therefore i preserves finite total cohomology, and it has left adjoint

    l(Z)=RHom_(R^op)(Be,R) ⊗_B^L Z.

This adjoint sends B-perfects to R-perfects, and `li=id` by full faithfulness of i. To see that l sends bounded finite cohomology to bounded finite cohomology, tensor the stratifying-ideal triangle with any such B-complex Z. This expresses Z as an extension of i(eZ) and a finite sum of shifts of U, the latter because DU is right B-perfect. Applying l to `iP→Bf→U` identifies lU as the cone of a map P→RHom_(R^op)(N,R), and both terms are finite proper. This proves the assertion for general Z. Both functors descend to singularity categories and show that i is fully faithful there. Its image contains U by the same triangle, since Bf is now zero. The expression for general Z proves that i is essentially surjective.

Lastly apply Hom from the triangle `iP→Bf→U` to Be and Bf. Adjunction with the restriction e(−) gives the two displayed fibers. Both N and fBf are ordinary finite vector spaces. Hence only cohomology of the two right-hand targets matters in high degrees.
