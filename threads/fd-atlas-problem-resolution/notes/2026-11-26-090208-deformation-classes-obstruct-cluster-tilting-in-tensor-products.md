# Deformation classes obstruct cluster tilting in tensor products

Date: 2026-11-26T09:02:08+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner checking.

Let d≥2. Over an algebraically closed field of infinite transcendence degree over its prime field, the tensor product of d representation-infinite finite-dimensional algebras has no d-cluster tilting subcategory of finite modules. The conclusion also holds for a finite-dimensional algebra having this tensor product as an idempotent corner, or as an algebra retract. In particular the 256-dimensional tubular tensor square used for Auslander's question and its 512-dimensional symmetric trivial extension admit no 2-cluster tilting subcategory over ℂ.

Iyama asks whether every d-cluster tilting subcategory of finite modules, for d≥2, has an additive generator. Such a subcategory C is functorially finite and is equal to each of its two perpendiculars in degrees 1 through d−1. The question and its relation to Auslander–Smalø appear in [Iyama, *Auslander–Reiten theory revisited*, version 2](https://arxiv.org/abs/0803.2841v2), source lines 1154–1188. The separate [Atlas Problem 13.48](../QUESTIONS.md#fda23-050-infinite-maximal-ext-orthogonal-family) requires the two degree-one equalities without asking for approximations. The obstruction here uses right approximations.

## The extension attached to a derivation

Let K/F be fields, B a finite-dimensional F-algebra and ∂ an F-derivation of K. Work with finite left modules over B_K. A choice of basis of X gives matrices ρ(b) for b in B. The displayed matrices on B extend K-linearly to a B_K-action on X⊕X.

    J∂(ρ)(b) = [ρ(b)   ∂ρ(b)]
               [  0       ρ(b)].

The product rule makes this a representation. Inclusion in the first copy and projection from the second define j∂(X) in Ext¹(X,X). A module morphism f induces the same block matrix with diagonal f and upper entry ∂f. Differentiating its intertwining identity proves that this is a morphism. In particular changing bases preserves the extension class. The classes are natural for every module map, in the sense that j∂(Y) f = f[1] j∂(X) in the derived category. No derivative of an arbitrary scalar is imposed on the scalar action of the new module. Right modules give the same statement by opposition.

Suppose there is an exact sequence

    0 → U_{r−1} → ⋯ → U₁ → U₀ → M → 0

with r≥1 and each Uᵢ rigid, meaning Ext¹(Uᵢ,Uᵢ)=0. Then **every product of r classes j∂(M), for any ordered list of F-derivations, is zero**. For r=1 this is rigidity. In the induction step let L be the kernel of U₀→M and write b:M→L[1] for the boundary. By naturality the first class vanishes on precomposition with U₀→M. Exactness for the triangle factors this class as h[1] b for a module map h:L→M. Move the remaining r−1 classes past h by naturality. Their product vanishes on L by the shorter resolution. This proves the assertion. Mutual rigidity of the terms is unnecessary.

For a d-cluster tilting C, every module has such a resolution with r=d. Take successive right C-approximations, which are onto because C contains the projectives. After j successive kernels the first j Ext groups from C vanish for 1≤j≤d−1. In degree one this is the approximation property. In higher degrees it follows from the previous kernel by dimension shifting through the approximating term, using the internal vanishing up to d−1. Thus the (d−1)-st kernel itself belongs to C. For d=2 this gives 0→C₁→C₀→M→0.

## An explicit 36-dimensional obstruction

Use the tubular canonical algebra A on four two-arrow arms between a source and a sink. Write pᵢ for the four complete paths, with p₃=p₂−p₁ and p₄=p₂+p₁. Let N(z) have a one-dimensional space at each vertex, first arrow 1 on each arm, and second arrows 1,z,z−1,z+1 in order. Choose the path convention for covariant quiver representations. These matrices satisfy both relations.

Over any characteristic-zero field containing algebraically independent elements s,t over ℚ, take the partial derivatives at s,t, extending them to the field by completing a transcendence basis and then using separability. The self-extension of N(s) for ∂s is nonsplit. The path p₁ identifies the source and sink, and p₁⁻¹p₂ is a size-two Jordan block in the extension. In a split extension it would be the scalar s. The same argument applies at t.

Put M=N(s)⊗N(t). Its two deformation classes are the exterior products of these nonsplit extensions with the identity in the other factor. Their Yoneda product, up to sign, is the tensor of the two nonzero classes in the direct summand

    Ext¹_A(N(s),N(s)) ⊗ Ext¹_A(N(t),N(t)) ⊆ Ext²_{A⊗A}(M,M).

The Ext decomposition and compatibility with composition follow by tensoring projective resolutions over the field. Consequently this single M has no exact presentation with two rigid terms. It excludes every 2-cluster tilting subcategory on A⊗A. Inflation to its trivial extension has exact restriction along the algebra section as a left inverse, so the product also survives there. Both algebra maps are defined over ℚ. The [infinite rigid family with both approximations](../../auslander-questions/notes/2026-11-26-050423-infinite-functorially-finite-rigid-tubular-product-family.md) is compatible with this obstruction because the kernel of an approximation need not be rigid.

## A fixed dimension test over the algebraic numbers

Write F for the algebraic numbers. For either algebra, fix an integer b. On a nonempty Zariski open subset of the (s,t)-plane over F, the 36-dimensional modules M(s,t) admit neither an exact sequence 0→U₁→U₀→M(s,t)→0 nor an exact sequence 0→M(s,t)→U⁰→U¹→0 with both other terms rigid of dimension at most b. In particular one can take s and t to be rational ordinary points. This implies that any 2-cluster tilting subcategory over F would have arbitrarily large minimal right and left approximations even on these fixed-dimensional rational inputs.

Indeed for each dimension up to b there are only finitely many rigid modules over F up to isomorphism. Rigidity makes each such orbit open in an irreducible component of the affine module variety, which has only finitely many components. Fix two of these modules U₁,U₀. The locus of (s,t) admitting an exact sequence with these terms is constructible. Introduce matrices for the two module maps, impose the intertwining and zero-composite equations, require their ranks to give exactness, and project to the parameter plane. If its image were dense, it would contain a nonempty open subset. After base change to ℂ, the matrix conditions would then have a solution at any pair algebraically independent over F. This contradicts the nonzero deformation product at such a pair. For the sequence starting at M, use the dual module and the opposite algebra. Vector-space duality carries its two deformation classes to those of the dual module, by transposing the matrices and reversing the two blocks of the extension. It reverses their product, preserving nonvanishing. Thus each of the finitely many loci of either kind has proper closure. Their complement remains nonempty after removing the marked points in both factors, and ℚ² is Zariski dense there. In a 2-cluster tilting subcategory the kernel of a right approximation and the cokernel of a left approximation belong to the subcategory. In each sequence the approximating term is the larger of the two rigid terms, which gives the asserted dimension bound from below.

The same rational pair for each b works over **every characteristic-zero field** k. Otherwise extend its two rigid terms and its exact sequence to an algebraic closure of k containing F. Both terms have models over F by the open-orbit descent argument below. With these models and the prescribed rational M(s,t), existence of the two matrices satisfying the rank and intertwining equations over the larger field implies existence over the algebraically closed field F. This contradicts the choice of the pair.

Consequently neither the tubular square nor its trivial extension has a finite 2-cluster tilting object over **any** characteristic-zero field. Indeed if the subcategory were add T, evaluation from a direct sum of dim Hom(T,M) copies of T would be a right approximation. Its dimension is at most 36(dim T)² for every module in the displayed family, and its kernel would belong to add T. This contradicts the rational test for that bound. In particular, over the algebraic numbers the existence of *any* 2-cluster tilting subcategory on either algebra, whether or not it contains the constructed family, would give a counterexample to Iyama's question.

## Tensor products over large algebraically closed fields

Let k be algebraically closed of infinite transcendence degree, and let A₁,…,A_d have infinite representation type. Bongartz gives, for each Aᵢ, an exact representation embedding from finite k[T]-modules by a bimodule free of finite rank over k[T]. Thus Aᵢ acts by polynomial matrices Pᵢ(T). For every s in k the specialization at a size-two Jordan block with eigenvalue s is indecomposable. It is a nonsplit self-extension of the specialization Pᵢ(s). The off-diagonal entries are Pᵢ′(s), also in positive characteristic. [Bongartz, *Representation embeddings and the second Brauer–Thrall conjecture*, version 5, source lines 747–763](https://arxiv.org/abs/1611.02017v5)

Choose an algebraically closed subfield F of finite transcendence degree in k containing all the data for the algebras and the polynomial matrices. Choose s₁,…,s_d algebraically independent over F and put K=F(s₁,…,s_d). The module M over the tensor algebra over K is the external product of the specializations Pᵢ(sᵢ). Its d deformation classes for the partial derivatives on K have nonzero product by Künneth. Each factor extension is nonsplit even after extension to k by the preceding Jordan-block test. Using K for differentiation avoids requiring nonzero field derivations on a perfect field of positive characteristic.

It remains to show that a d-cluster tilting subcategory over k would give M a rigid-term resolution over K. Each rigid k-module for an algebra defined over F has an F-model. Its orbit is open on its irreducible component in the representation variety, by rigidity. Components are defined over the algebraically closed field F, whose points are dense after extension. Thus the orbit meets the F-points. See also the [field-of-definition proof](../../auslander-questions/notes/2026-11-26-022134-fields-of-definition-for-rigid-approximation-categories.md).

For the current tester Y over K, take a right approximation of Y_k with domain D_k coming from one such F-model D. Over K take the evaluation map from copies of D_K given by a basis of Hom(D_K,Y). Its scalar extension is still a right approximation, since the Hom space extends and the original approximation factors through the evaluation. It is epic after extension and hence before extension. Take its kernel over K and repeat for d−1 steps. All domains are rigid, and after extension the final kernel belongs to the subcategory by the dimension-shifting argument. It was therefore rigid over K by Ext base change. This constructs the prohibited resolution. The same proof applies when k has d independent elements over an algebraically closed field of definition for the specified data.

For a host B with corner eBe equal to the tensor algebra, include the host, idempotent and algebra isomorphism in the field of definition. Over K the finite tester Be⊗_{eBe}M restricts under e(−) to M. This exact corner restriction sends its deformation classes to those of M, as the block formulas show in bases adapted to e. A zero product over B would restrict to zero. The same reasoning for an algebra retract uses inflation and restriction. Descent of resolution terms is applied to the **host** algebra. It requires no rigidity of corner restrictions, and no flatness of Be over the corner.

The existence of a counterexample to Iyama's finiteness question remains open here. Over the algebraic numbers the fixed-dimension test excludes a uniform bound on the sizes of approximations. The existence of approximations of unbounded sizes is still possible there.
