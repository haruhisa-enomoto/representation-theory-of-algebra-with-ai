# Computing the iterated graph transfers over the old corner

Date: 2026-12-08T17:50:25+09:00
Agent: Codex
Status: proved/agent, without independent or owner check.

Use ungraded ordinary algebras and derived tensor products throughout. Let Γ be a finite-dimensional split algebra of finite global dimension, C a finite algebra, U a left C, right Γ bimodule, and
```
E = [ Γ  0 ]
    [ U  C ] .
```
Write e for the first diagonal idempotent and f for the second. Let N be an E-bimodule whose left action factors through the projection E→Γ, and write W for its underlying Γ,E-bimodule. Put Wₒ=We and W_b=Wf. For any right E-complex Y write Yₒ=Ye and Y_b=Yf. Define
```
F(Y)=cone(Y_b⊗ᴸ_C U → Yₒ),       K=cone(W_b⊗ᴸ_C U → Wₒ).
```
The maps are the right-module incidence maps. These cones can be unbounded. Then for j≥0,
```
Y⊗ᴸ_E N^(⊗ᴸ_E(j+1)) ≃ F(Y) ⊗ᴸ_Γ K^(⊗ᴸ_Γ j) ⊗ᴸ_Γ W.
```
In particular the tail vanishes eventually exactly when F(Y)⊗ᴸ_Γ K^(⊗ᴸ_Γ j) does.

Inflate Γ to a left E-module via the old block projection. Then F(Y)=Y⊗ᴸ_E Γ. Indeed (Ef)⊗ᴸ_C U→Ee→Γ is a triangle of left E, right Γ bimodules: Ef as a right C-module is just the new regular projective. Tensoring gives the displayed cone. Thus F(W)=K. Since N is the inflation of W in its left action, one application of the tensor factors through F, and induction gives the formula. Vanishing of its right hand side implies vanishing of the preceding Γ-complex after one more tensor by K by applying F; the converse implication for eventual vanishing is immediate.

A right E-complex Y is perfect exactly when Yₒ has bounded finite total cohomology and Y_b is C-perfect. For necessity, restriction to e takes both sorts of E-projectives to bounded Γ-perfect modules, and restriction to f takes them to projectives or zero. Conversely an old-supported Γ-perfect complex is E-perfect by induction along eE. On the new label, inflating the regular C gives a module with a presentation by fE and old-supported U. Thus new-supported C-perfect complexes are E-perfect, and the triangle of the old-supported subcomplex and new-supported quotient gives the converse. This criterion applies to the displayed tail on replacing Yₒ and Y_b by the corresponding tensor products with Wₒ and W_b.

For A=E⋉N set T=cone(DN⊗ᴸ_E N→DE). The right E-module DN is inflated from Γ and has bounded finite cohomology, hence is perfect. The split-extension test for finite left regular injective dimension of A consists of the following exact requirements: T must be right E-perfect, the preceding row tests must hold for T⊗ᴸ_E N^(⊗ᴸ_E(j+1)) at every j≥0, and F(T)⊗ᴸ_Γ K^(⊗ᴸ_Γ j) must eventually be zero. All iterations now take place over the smooth algebra Γ, with the single return kernel K. For each old or new primitive i, the row iT is cone(D(Wi)⊗ᴸ_Γ W→D(Ei)). Therefore
```
F(iT)=cone(D(Wi)⊗ᴸ_Γ K → F(D(Ei))).
```
For the entire old row, F(D(Ee))=cone(DU⊗ᴸ_C U→DΓ). For the entire new row, F(D(Ef))=(DC⊗ᴸ_C U)[1]. The maps are those induced by the ordinary evaluation.

In the total ordinary cohomology algebra of [the strict category](2026-12-08-173137-a-proper-dg-algebra-with-one-perfect-dual-over-every-field-and-its-ordinary-cohomology.md) on the old identity marks L and boundary source marks sP, deleting the second arrow leaves this triangular E: Γ is the ordinary smooth old block, C is the total cohomology of the boundary endomorphisms, and U is the total cohomology of Hom(old,P). Every graph term with target sP is zero because its target endpoint vanishes. Consequently the graph bimodule really is left-inflated from Γ, and the formula applies without any assumption that mixed endpoint cohomology commutes with tensor products. For the uncompensated graph on a Serre-stable primary kernel, Wₒ is the scalar dual of the total old graph module H*(hΓ), and W_b is the dual of H*(hP) evaluated on the old projectives, with the common graph shift forgotten in total cohomology. Thus DK is the fibre of the concrete map H*(hΓ)→RHom_(left C)(U,H*(hP)). These data provide a second exact test for the finite ordinary side. No nilpotence bound on K acting on F(T) has been established. [The separate period-two construction](2026-12-08-173137-the-dual-of-the-first-graph-coefficient-is-perfect-in-both-period-two-residues.md) with projective-endpoint marks has a different corner, Γ⊗D₂.
