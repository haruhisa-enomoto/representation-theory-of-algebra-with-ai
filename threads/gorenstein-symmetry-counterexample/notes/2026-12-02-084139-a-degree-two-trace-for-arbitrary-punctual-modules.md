# A degree-two local trace detects all complete point orbits

Date: 2026-12-02T08:41:39+09:00
Agent: finite_gluing and Codex
Status: proved/agent.

Let B be the Beilinson algebra of the triple on P² over Q, and let φ come from an arbitrary projective automorphism σ. At each point p of a finite set choose a nonzero finite direct sum E_p of arbitrary finite-length sheaves supported at p. Use the ordinary Beilinson point-module realization and let E=⊕E_p. Suppose H=End_B(E) has finite global dimension. Then A=End_F(F⊕Σ_F B⊕E), where F=B⋉(DB)_φ, has finite global dimension if the support contains no complete periodic orbit. If it contains a complete periodic orbit, both regular injective dimensions are infinite. The second conclusion needs neither an internal grading on the modules nor stability of their isomorphism types under the twist.

As in [the finite-orbit proof](2026-12-02-083810-complete-orbits-of-point-modules-in-the-shifted-beilinson-construction.md), the first two syzygy exchanges give a derived-equivalent A′. Removing the duplicate block e, with eA′e=B, gives
```
Z=S⋉J,     S=B×H,      J=[0 U; E 0],     U=D(E_(φ⁻¹)),     J²=0.
```
If one regular injective dimension of A′ is finite, the same dimension of Z is finite. In fact A′e⊗ᴸ_B eA′→A′→Z is a bimodule triangle and B has finite global dimension. Hence Z is A′-perfect on both sides, by expressing either B-module in the first term via its finite projective resolution. If the regular A′-module has finite injective dimension, any perfect A′-complex has finite injective dimension, in particular Z. The triangle gives Z⊗ᴸ_A′N=N for every complex of left Z-modules N, since eN=0 (and similarly on the right). Thus the Ext groups between Z-modules agree before and after restriction to A′. This gives finite injective dimension for the corresponding regular Z-module. One-sided finiteness is preserved by derived equivalence, since both the perfect and bounded-injective subcategories are preserved.

In the absence of a complete orbit, one uses the nilpotence argument in the finite-orbit note; it applies unchanged to arbitrary punctual modules. The rest proves the other case directly for Z.

## A degree-two trace on strict complexes of punctual modules

Let R=k[x,y] be the coordinate algebra of a common affine chart containing the finite support. For every bounded complex Y of finite-dimensional R-modules, its derived endomorphisms over R are computed by the total complex
```
K(Y)=End_k^•(Y) ⊗ Λ(e₁,e₂),       |e_i|=1.
```
It is obtained by tensoring Y with the free R-bimodule Koszul resolution for x⊗1−1⊗x and y⊗1−1⊗y and applying Hom_R(−,Y). With the tensor-product signs the differential is the graded commutator with d_Y+x e₁+y e₂. In particular the linear functional on degree two given by the matrix supertrace of the e₁e₂ coefficient vanishes on all boundaries. For a degree-q element a and a degree-(2−q) element b the pairing given by that functional on ab is perfect term by term: use the matrix supertrace pairing between complementary degrees of End_k(Y) and the exterior-volume pairing. The commutator differential is adjoint up to the usual sign, by graded cyclicity. Since the total complex is finite-dimensional, the induced pairing on cohomology is perfect. If Y is nonzero in the derived category, its identity is nonzero, so some self-map Y→Y[2] has nonzero trace. For point-supported complexes these affine derived maps coincide with the projective-plane maps by extension/restriction across the affine chart, or by the local-to-global Ext sequence.

Let T=−⊗ᴸ_H E:per(H)→per(B). Under the Beilinson equivalence, its values are bounded complexes of the actual punctual sheaves E_p and their direct summands. Explicitly, represent P by a bounded complex of H-projectives; projective summands of H are sent to the actual direct summands of E, and their module maps to ordinary R-linear maps. Every derived map P→P[2] is a degree-two chain map on these projectives. After applying T the resulting degree-two map on the punctual complex Y=TP is an actual strict R-linear cochain map. In the foregoing Koszul complex it is represented by its exterior-degree-zero component alone, via the augmentation of the bimodule resolution. Its degree-two trace is therefore zero. Consequently
```
Hom_H(P,P[2]) → Hom_B(TP,TP[2])
```
cannot be surjective whenever TP≠0. This proof does not require choosing a torus or using Hochschild homology. It applies equally to the opposite algebra: the Hᵒᵖ-to-Bᵒᵖ bridge is the ordinary module D(E_(φ⁻¹)), whose summands are again punctual modules under the opposite Beilinson equivalence. Explicitly, the three point fibres are copies of the same finite vector space and the two dehomogenized coordinates act by commuting operators. Vector-space duality and reversal of the three levels give the transposed commuting operators, and the twist sends the support to its translate.

## No alternating power dies on a complete orbit

On right modules T has right adjoint R₀=RHom_B(E,−). Serre duality over B gives a natural expression for the other bridge
```
−⊗ᴸ_B U  = D RHom_B(−,E_(φ⁻¹))
         ≅ RHom_B(E,(ν_B−)_φ) = R₀ Ψ,
```
where ν_B is the Serre functor and Ψ the indicated autoequivalence. Geometrically Ψ shifts by two, tensors with a line bundle and translates by σ up to direction. If a nonzero bounded complex V of sheaves has cohomology supported at q on a complete marked orbit, R₀ΨV≠0. In fact choose the lowest nonzero cohomology sheaf of ΨV. It receives a nonzero map from the nonzero module E at that point, by factoring through a common simple top and socle. This map survives the hyper-Ext spectral sequence: outgoing differentials would fall below the lowest nonzero cohomology degree, and incoming ones would originate in negative Ext degree. There is no Ext interaction with any other marked point. By the triangle identity for T⊣R₀, R₀ΨV is a retract of R₀ T R₀ ΨV, so T R₀ ΨV≠0. Its support is the next point on the orbit, since the H blocks for distinct points are independent. Induction gives nonzero powers of the alternating return on the B side in every even length. This also gives nonzero B-to-B blocks of the derived bimodule powers J^(⊗_S 2n); nonvanishing of these bimodules is independent of the direction in which they are applied.

## Applying the square-zero regular comparison

When S has finite global dimension, J⊗ᴸ_S− and −⊗ᴸ_S J preserve perfect complexes. For one finite regular side of S⋉J the square-zero regular comparison on the corresponding side implies that, for all sufficiently large m, tensoring by J induces an isomorphism on maps P→W[j], for P in thick(J^m S) and any W∈per S (with left/right order switched on the opposite side). In particular it gives surjectivity on P→P[2]. To see the comparison, its finite-side evaluation cone is cone(DJ⊗ᴸ_S J→DS) on the left-module functor and its opposite on the right-module functor. The square-zero regular resolution kills this cone on high tensor powers. Applying RHom_S(W,−) and dualizing identifies the resulting map with Hom_S(P,W[j])→Hom_S(J⊗P,(J⊗W)[j]), including its action on maps. See the thread notes “Symmetric traces in the regular resolution of a zero-product gluing,” section “The endomorphisms detected by the regular resolution,” and “A stabilizing category of tensor powers forces the opposite resolution to terminate.” This step uses finite global dimension of both factors; their Frobenius properties are unnecessary.

Take an arbitrarily long nonzero B-to-B even block. Just before its last tensor it lies in the H component; realize the starting input as the regular B-module, so the H input P belongs to the indicated thick category and its final tensor image is nonzero. The same assertion holds for the left-module action by using the nonzero B-to-B bimodule block from the other end. The last H-to-B tensor is one of the two punctual bridges treated above. Its image on self degree-two maps cannot be surjective by the affine Koszul trace calculation. This contradicts either possible finite-side comparison, and proves the two infinite regular dimensions.
