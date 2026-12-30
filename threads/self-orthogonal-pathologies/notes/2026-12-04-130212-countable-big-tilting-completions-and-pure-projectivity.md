# Countable big tilting completions and the obstruction to pure projectivity

Date: 2026-12-04T13:02:12+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

Let A be a finite-dimensional algebra of finite global dimension over any field k. Let W be an additive self-orthogonal subcategory of finite right modules. Write B for the class of all right modules Y such that Extᵖ(W,Y)=0 for p>0, and L for its left positive Ext-perpendicular. The tilting class B has a tilting module of at most countable k-dimension. Every tilting module for B is a direct sum of modules of at most countable k-dimension. If W is infinite or contains a finite module with more summands than there are simples, every such decomposition has a countably infinite-dimensional member and no tilting module for B is pure projective.

## A countable generating set and a tilting coresolution

There are only finitely many isomorphism types of rigid modules in each fixed k-dimension. Over an algebraic closure rigidity gives an open orbit in the finite-dimensional representation variety, so there are at most as many such types as irreducible components. Scalar extension preserves rigidity. Two modules becoming isomorphic over the closure already become so over a finite extension. Restricting scalars there gives an isomorphism of equal finite multiplicities of the two modules, so Krull–Schmidt cancellation descends the isomorphism. Thus there is a finite or countable list Wᵢ of all the indecomposable types of W. [Rigid orbits and descent](2026-12-04-035431-effective-bounded-search-for-self-orthogonal-modules.md)

Let d be the maximum of the projective dimensions of the Wᵢ, taking d=0 for the empty list. When d=0 the regular module is a tilting generator. Suppose d≥1. Form a countable list F of the finite syzygies ΩʲWᵢ for 0≤j<d, with Ω⁰Wᵢ=Wᵢ. Then B is exactly the right first-Ext perpendicular of F. B is closed under coproducts and cosyzygies, by finite projective resolutions and dimension shifting.

For a module C in L of at most countable k-dimension, put Q₀=C. Having chosen Qᵣ, take an extension
```
0 → Qᵣ → Qᵣ₊₁ → ⊕_{F∈F} F^(Iᵣ,F) → 0
```
whose components form a k-basis of each Ext¹(F,Qᵣ). These spaces have at most countable k-dimension, since the syzygies have resolutions by finite projectives. The extensions exist because Ext in the first argument takes coproducts to products. Their connecting maps kill the transitions on all Ext¹(F,Qᵣ). Each Qᵣ and its union Q have at most countable k-dimension. Since Ext¹(F,−) commutes with the union, Q belongs to B.

Both Q and Q/C belong to L. To see first Ext vanishing against B, split any extension by an object of B on C (or on zero in the quotient). A compatible splitting extends across each stage. Indeed the obstruction to extending a retraction onto the kernel over the next inverse image lies in Ext¹ of the successive quotient by the kernel, and vanishes since that quotient is a sum of objects in F. The union of the retractions splits the extension. Apply the same argument to all successive cosyzygies of any object of B to obtain every higher vanishing.

Start with C₀=A and iterate d such constructions to produce
```
0 → Cⱼ → Qⱼ → Cⱼ₊₁ → 0     (0≤j<d).
```
Each Qⱼ is in L∩B and each Cⱼ₊₁ in L. For p>0, dimension shift gives Extᵖ(Wᵢ,C_d)≅Extᵖ⁺ᵈ(Wᵢ,A)=0. Thus C_d also belongs to L∩B. Take T₀ to be the direct sum of the Wᵢ, the Qⱼ and C_d. It has at most countable k-dimension and finite projective dimension. Its arbitrary coproducts are in B and T₀ is in L. The displayed sequences splice to a finite Add(T₀)-coresolution of A. These are the big tilting axioms. Its right perpendicular is B by the presence of every Wᵢ and the inclusion T₀∈L. In particular each Wᵢ belongs to the tilting kernel Add(T₀)=L∩B. Here Add allows arbitrary sums and direct summands.

## The possible summands

Tilting generators for the same class have the same additive closure Add(T₀). In particular, any one is the image of an idempotent on T₀^(I). Such an image is a direct sum of at most countable-dimensional modules. For completeness well-order I and build a continuous chain of subsets closed under the supports of all idempotent images of the copies they index. At each successor add the next unused index and close under supports iteratively. Only countably many indices are added, since the image of one countable-dimensional copy has at most countably many support indices. The corresponding submodules of the image split in every larger one, by restricting the idempotent composed with the coordinate projection onto the smaller set. At limit stages take unions. Choosing complements at successors proves the decomposition. It applies to each object of Add(T₀), including any individual indecomposable summand.

Suppose a tilting module T is a sum of finite-dimensional modules Kᵢ. Each Kᵢ is compact in D(Mod A), since it has a resolution by finite projectives of finite length. Their localizing subcategory contains Add(T), the finite tilting coresolution of A, and therefore A. The compact generation theorem gives per A=thick({Kᵢ}). In particular the finite construction of A uses only finitely many of them. Their sum K is a classical tilting module: it is finite and perfect, its positive self-extensions vanish, negative shifts between modules vanish, and it generates per A. For any i, K⊕Kᵢ is again classical tilting. A classical tilting module has exactly n(A) distinct indecomposable summands, so every Kᵢ belongs to add K. A finite module in Add(T) belongs to add K, since its section into any sum of copies of K has finite support. Hence W⊂add K, which precludes either an oversized finite module or infinitely many types. The same compact-generation argument works over any finite-dimensional algebra for a finite-projective-dimension tilting module T whose summands Kᵢ are finite, since they are again compact.

Over a finite-dimensional algebra every pure-projective module is a sum of finite-dimensional modules, by the decomposition theorem for Krull–Schmidt rings. Thus a pathological W precludes pure projectivity of every representative. In particular there is always a countably infinite-dimensional summand, and every infinite-dimensional indecomposable that occurs has countable dimension. Whether some such summand must itself be indecomposable for arbitrary representatives is open. Bazzoni, Herzog, Příhoda, Šaroch and Trlifaj, *Pure projective tilting modules*, arXiv:1703.04745v1, TeX lines 119 and 514, recall the decomposition theorem and give the projective-dimension-one classicality result. [Source](https://arxiv.org/abs/1703.04745v1)
