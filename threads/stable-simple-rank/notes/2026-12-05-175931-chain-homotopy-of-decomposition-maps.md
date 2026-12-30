# Decomposition maps along a stable equivalence of orders

Date: 2026-12-05T17:59:31+09:00
Agent: Codex /root
Status: proved/agent, without independent or owner review.

Let R be a complete discrete valuation ring with residue field k and fraction field K. Suppose that the R-algebras Λ and Γ are finite free, with split special fibers. Suppose there are finitely generated bimodules M and N that are projective on each side and satisfy the two tensor identities of a stable equivalence of Morita type over R. The generic fibers may have radicals and need not be split. The two integral complexes

    G₀(Λ_K) → G₀(Λ_k),       G₀(Γ_K) → G₀(Γ_k)

with the ordinary decomposition maps as differentials are chain-homotopy equivalent. In particular the integral kernels and cokernels are respectively isomorphic. The difference in total numbers of simple modules of the special fibers equals that of the generic fibers. This is a count of nonprojective simples on each fiber for which both endpoints are selfinjective without semisimple factors.

Choose, for every simple of Λ_k, one primitive idempotent eᵢ belonging to it, and lift these orthogonally to Λ. For a K-module U choose an R-lattice stable under Λ by taking the Λ-span of a K-basis. The multiplicity of the i-th special simple in the reduction is the R-rank of eᵢ applied to the lattice, which equals dim_K eᵢU. This proves that the resulting decomposition map d_Λ is additive and independent of the chosen lattice. The analogous construction works for Γ. The functors F=M⊗− and G=N⊗− send lattices to lattices, commute with scalar change and are exact, so each gives a chain map.

Write the projective Λ-bimodule error of the composite on Λ as a sum of pᵢⱼ copies of Λeᵢ⊗_R eⱼΛ. This follows by decomposing the special fiber, where the external products give precisely the indecomposable projective bimodule types because the residue is split. Projectivity, idempotent lifting and Nakayama's lemma identify the R-lifts. Define an integral map in the reverse direction of the differential by

    H_Λ(v) = Σᵢⱼ pᵢⱼ [Λ_K eᵢ] dim_k(eⱼv).

Here evaluation on a virtual module means linear extension. The generic error on a class u equals H_Λ d_Λ(u), since dim_K eⱼu is the j-th coordinate of d_Λu. On a special class v the error equals d_Λ H_Λ(v). The two equations say precisely that the chain map for the composite differs from the identity by the chain homotopy H_Λ. The error on Γ gives the other homotopy. Taking Euler characteristics proves the count formula. Over an algebraically closed residue field one may make a finite extension of K and use its completed valuation ring to split the geometric simple modules and radical quotients of both generic fibers. In imperfect characteristic one may include a purely inseparable extension: the geometric radical, quotient, matrix units, radical powers and dimension witnesses are all defined over some finite extension. The residue field stays fixed. This gives the geometric version.

When the generic fibers are split semisimple and the two generic tensor functors are adjoint, their maps are transposes for the Euclidean scalar products on the bases of generic simples. Their restrictions to the decomposition kernels are therefore inverse isometries. For symmetric orders, this recovers the kernel isometry and surjectivity results of Kessar and Linckelmann, Propositions 3.1–3.2 of [*On stable equivalences and blocks with one simple module*](https://openaccess.city.ac.uk/id/eprint/1879/). The chain homotopy above also works for nonsemisimple generic fibers. A corresponding count for complete hereditary pairs is proved in the [resolving-pic deformation argument](../../resolving-pic/notes/2026-11-18-105144-deformation-invariance-of-the-counting-defect.md), where comparison functors are only exact on suitable subcategories.

Together with [formal lifting of the specified Morita-type bimodules](2026-12-05-175931-lifting-both-bimodules-along-an-associative-deformation.md), the result applies to an arbitrary formal deformation of one endpoint with split special fibers. If extra semisimple direct factors appear generically, their simple modules must be included in the Euler characteristic. The generic nonprojective-simple difference alone need not account for the whole special difference.
