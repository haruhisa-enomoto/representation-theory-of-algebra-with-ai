# Deleting two relation directions from a representation-finite action

Date: 2026-11-18T15:34:06+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Let T be a finite-dimensional algebra, E a finite left T-module, and C⊆T a linear subspace. On a three-vertex chain with dim E arrows on both cuts use as quadratic relations the action image of C in End(E). The individual arrow matrices of a representation give aggregate maps a:S→E⊗V and b:E⊗V→Z. They satisfy b c a=0 for each c∈C, with c acting on the E factor.

**Theorem.** If T is geometrically representation-finite and codim_T C≤2, every ordinary representation dimension of this chain is universally open on one arithmetic model, and Asai holds over every field. Direct source-to-sink arrows are allowed. For codimension one the same conclusion holds for a geometric string or Dynkin or Euclidean hereditary algebra T, without a finite-type assumption. These results apply to all cyclic derivative and separated cubic placements of the relation tensor. The subspace C is arbitrary and T need not be Frobenius. The codimension is measured in T, which may have very large codimension in End(E).

## The annihilator in the coinduced module

Work over the geometric field. Put G=T*, a left T-module with (tμ)(s)=μ(st), and W=Cᵒ⊆G of dimension q. For an ordinary module in a geometric fibre take U=im a and K=T U⊆E⊗V. Inside K* take a basis f₁,…,f_h of the annihilator of C U. The natural isomorphism Hom_T(K,G)≅K* sends the functional f to the map k↦[t↦f(tk)]. Use it to form the T-linear map F:K→G⊗k^h. Its image on U is a subspace P⊆W⊗k^h. Write J=T P; then F(K)=J by generation. At a fixed such fibre choose a basis of P, of size l. For a basis μ₁,…,μ_q of W the inclusion of P is described by a jointly injective tuple A_i:k^l→k^h.

Let B_i:T→G, t↦tμ_i. The linear map

    B(A)=Σ_i B_i⊗A_i : T⊗k^l → G⊗k^h

is T-linear and its image is exactly J. For any fixed finite T-module M put V_M=Hom_k(M,T) and H_M=Hom_k(M,G)/Hom_T(M,G). Let B_i(M):V_M→H_M take z to B_i z modulo the T-linear maps. Then

    dim Hom_T(M,J)
          = dim ker(Σ_i B_i(M)⊗A_i) − (dim M) dim ker B(A).

Indeed elements of the first kernel are precisely the ordinary linear maps from M to T⊗k^l whose composites with B(A) are T-linear. Their composites exhaust Hom_T(M,J), since every map into the image has an ordinary vector-space lift. The maps with zero composite form Hom_k(M,ker B(A)). This proves the formula without any projectivity assumption on M.

## Keeping the ranks in all multiplicities

For representation-finite T spread a complete geometric list of indecomposables M and their finite matrices, their Hom ranks to E and G, and the coefficients B_i(M). This uses one arithmetic open for the whole list. [Spreading the finite additive category](2026-11-18-113315-asai-in-representation-dimension-three-and-for-two-finite-quotients.md) Parametrize K by sums of these types with arbitrary nonnegative multiplicities, embedded into E⊗V by a vertexwise injective map in a Hom bundle. The abstract K on each chart has the prescribed direct-sum form. This covers all geometric submodules, independently of dim V.

Treat A=(A_i) as a free representation of the q-arrow Kronecker quiver and require its joint injectivity openly. When q≤2 all the ranks in the two displayed matrices, for every fixed M on this finite list, can be kept on arithmetic families through every geometric tuple, in all dimensions l,h on one localization. Each matrix is the result of applying Hom(−,A) to a fixed map of sums of vertex projectives. Its nullity is Hom from the fixed cokernel to A. For q≤2 one can use the Dynkin or ordinary Kronecker indecomposable parametrizations of A, preserving the simultaneous Hom dimensions with the bounded list of fixed cokernels by the Kronecker block formulas. The orbit parameters of the fixed cokernels are spread once. [Kronecker ranks through arbitrary multiplicities](2026-11-18-113109-specializing-three-layer-algebras-by-their-quadratic-relations.md#dynkin-components-and-pairs-of-parallel-relations) If q=0 the full action span follows directly by the invariant-submodule construction. More generally any q for which these finitely many exact-rank loci have universally open covering families with bundle kernels suffices.

On the resulting A-charts both P and J are bundles. Hom_T(M,J) is a bundle with its expected fibres by the same exact vector-space calculation: take the kernel of the displayed evaluation, map it by B(A) to Hom_k(M,J), and divide out the subbundle Hom_k(M,ker B(A)). Thus on its product with the K-chart one may choose a T-linear surjection F:K→J freely in the corresponding Hom bundle on the surjective open. Composing with J→G⊗k^h and evaluating at 1 gives h functionals on K. Require these independent openly, as at the starting point. Choose U⊆F⁻¹(P) with its given dimension by a relative Grassmannian, imposing TU=K and dim C U≥dim K−h openly. The evaluation at 1 of F_i(cu) is F_i(u)(c)=0 for all c∈C and u∈U, so the h independent functionals force equality. This argument includes h=0. One may now choose the source aggregate onto U and the sink aggregate freely from (E⊗V)/C U in local frames. No assumptions are needed on the last rank. All constructions include the starting representation; their opens project openly after every base change. [Specialization on every field](2026-11-18-113109-specializing-three-layer-algebras-by-their-quadratic-relations.md#a-specialization-criterion) and [cyclic transfer](2026-11-18-143029-cyclic-cuts-of-a-cubic-tensor-and-seven-terms-with-two-repeated-arrows.md#the-same-matrix-on-neighboring-cuts) give the assertions.

## A single missing relation

When q=1, write W=kμ. Then P=kμ⊗k^h, since any proper multiplicity support would give a nonzero row killing F(U), hence F(K), and hence a linear relation on the f_i. Consequently J=(Tμ)^h with Tμ a single fixed module. The entire construction now only needs covers of arbitrary abstract K with simultaneous Hom bundles to the two fixed modules E and Tμ. Choose its embedding into E⊗V and the surjection onto (Tμ)^h in these bundles and proceed as above. This works for geometric string algebras by the [string and band Hom formulas](2026-11-18-132154-string-module-diagrams-and-triangular-bimodules-of-dimension-three.md#hom-spaces-in-families-of-strings-and-bands), and for Dynkin or Euclidean hereditary algebras by the [simultaneous hereditary module and Hom charts](2026-11-18-120500-diagrams-of-tame-hereditary-modules-and-tensor-products.md). The proof uses no pairing on T. In the special case of a Frobenius functional μ one has Tμ=G, and the Hom bundles into that target follow from coinduction for arbitrary K. [The more general Frobenius-pairing criterion](2026-11-18-153310-frobenius-pairings-prove-asai-for-all-square-zero-relation-pencils.md)
