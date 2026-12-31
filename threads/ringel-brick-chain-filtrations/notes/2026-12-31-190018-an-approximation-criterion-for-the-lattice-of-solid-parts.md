# An approximation criterion for the lattice of solid parts of a fixed module

Date: 2026-12-31T19:00:18+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent. No independent audit, owner check or novelty claim.

Let A be a finite-dimensional algebra over any field and M a finite right module. Work with finite right modules throughout. We characterize intrinsic latticehood by the existence of approximations of M from certain unions of torsion classes. The test uses arbitrary pairs of quotient modules of M. It requires no list of solid parts or their order. A bounded version below uses only submodules of M, quotient modules of M and ordinary maps.

## The criterion

For a module Y write F(Y) for the least torsion-free class containing Y, closed under submodules, finite sums and extensions. Given Y₁,Y₂, form the union C of all torsion classes T such that

    X → M → Z   has zero composite
    for all X ∈ T and all Z ∈ F(Y₁) ∪ F(Y₂).                (1)

Thus (1) requires vanishing of maps factoring through add(M). C is a class of objects closed under quotients. Taking its additive closure would change the test.

**Theorem.** The following are equivalent.

1. Sol(M), ordered by actual inclusion, is a lattice.
2. For every two quotients Y₁,Y₂ of M, the class C in (1) admits a right approximation of M. This means a map H→M with H∈C through which every map X→M with X∈C factors.
3. For every two such quotients, the trace

       U = ∑_{X ∈ C, f:X→M} im f

   belongs to C.

One may equally allow arbitrary modules Y₁,Y₂, or arbitrary families of torsion-free classes in (1). For solid V₁,V₂ take Yᵢ=M/Vᵢ. Then U is their intrinsic meet whenever the criterion holds. Duality gives the join by taking the common kernel of the corresponding maps out of M.

## Proof

Write Qᵢ=t_{{}^⊥Yᵢ}(M), where the left perpendicular is for Hom. This is the intersection of kernels of maps from M to objects of F(Yᵢ). Indeed every map to F(Yᵢ) kills Qᵢ, and M/Qᵢ itself belongs to F(Yᵢ) by the torsion decomposition. Put K=Q₁∩Q₂. Condition (1) on a torsion class T says that the images of all maps X→M with X∈T lie in K. Equivalently

    t_T(M) ≤ K,                                              (2)

since T is quotient closed and contains t_T(M).

It follows that U is the sum of the parts t_T(M) for all T satisfying (1). This is exactly the sum of all solids contained in K. Indeed a solid V occurs as the part for tors(V), the least torsion class containing V, by Hom(V,M/V)=0. The trace belongs to C precisely when some T satisfying (1) contains U. In that case U≤t_T(M)≤U, so U is itself solid. Conversely if U is solid then tors(U) satisfies (1), proving that U belongs to C.

An approximation has image exactly U, so quotient closure proves 2 implies 3. If U∈C, its inclusion in M is already a right approximation, proving 3 implies 2. A greatest solid inside K exists precisely when their sum U is solid. Since each Qᵢ is solid and every solid V equals t_{{}^⊥(M/V)}(M), the test is equivalent to all binary meets. A finite poset with a top and binary meets is a lattice. Here finiteness is the fixed-module theorem of [Enomoto, arXiv:2609.10217v2, Theorem 2.5](https://arxiv.org/abs/2609.10217v2). The same argument with arbitrary intersections proves the variant for families. This proves the theorem.

## A bounded test by maps inside M

The quantifiers over ambient torsion theories can be eliminated. For any quotient Y of M start with R=M and repeat

    R ← ⋂_{g:R→Y} ker g

until stable. The result is Q=t_{{}^⊥Y}(M). Indeed Q survives each step and the stable submodule has no maps to Y. Apply this separately to Y₁ and Y₂ to form K. For a submodule X of M start with P=0 and repeat

    P ← inverse image in M of ∑_{f:X→M/P} im f

until stable. The result P(X) equals t_{tors(X)}(M). Each extension added belongs to tors(X) and the terminal quotient receives no maps from X. Each iteration has at most length(M) strict changes. Only a basis of each Hom space is needed.

An object X lies in C exactly when P(X)≤K by (2), applied to the least torsion class containing X. Compute

    D(K) = ∑ { X ≤ M indecomposable : P(X) ≤ K }.

This equals U. Indeed any image of an object in C belongs to C, and its indecomposable summands belong to C as quotients. Conversely each displayed X contributes its own inclusion. There is a subsum of at most length(M) terms equal to D(K), by adding terms that increase the sum strictly. Thus the exact criterion is

    P(D(K)) ≤ K   for every pair of quotient modules Y₁,Y₂.  (3)

This gives a test using ordinary maps on bounded modules even for algebras of infinite representation type. Over an infinite field it can involve families of submodules. No finite enumeration of their isomorphism types is asserted.

The failure in (3) has a precise source. Each indecomposable submodule contributing to D(K) can individually generate a torsion class whose images in M stay inside K. Generating from their total trace forces an image outside K. A single map from an allowed object covering all these images is then impossible. The dual version exchanges images and kernels.

## How the shadow mechanism works

Suppose every solid submodule belongs to add(M), as in [Claim 34](2026-10-03-092309-when-solid-parts-form-a-lattice-prior-art-and-criteria.md). For T satisfying (1), let W=t_T(M). We have W≤Qᵢ. The comparison on M holds on every summand of every finite power of M, since both torsion radicals respect direct sums. Apply it to W∈add(M) to obtain

    W=t_T(W) ≤ t_{{}^⊥Yᵢ}(W).

Thus every W in the sum defining U has zero Hom to each Yᵢ, so U also has zero Hom to each Yᵢ. The torsion class tors(U) is contained in both left perpendiculars and satisfies (1). This gives the approximation directly. The dual argument treats the hypothesis on solid quotients.

The test allows incompatible nested solid parts. In the [existing uniserial example](2026-10-03-090955-fixed-module-solid-posets-and-standard-generators.md), A=k(1→2→1)/(ba) with a:1→2 and b:2→1 and M=e₁A has composition sequence 1,2,1. The socle and radical are solid and Hom(soc M,M/rad M) is nonzero. Yet for any pair of tests the submodules contributing to the trace are linearly ordered. A nonempty sum is its largest term, which is in C, and zero belongs to C as well.

## The regular-module obstruction

Use the [existing bound-algebra example of Claim 33](2026-10-03-090955-fixed-module-solid-posets-and-standard-generators.md) with A=k(1 −a→ 2 −b→ 3)/(ab), right modules and M=A. Let Pᵢ=eᵢA. Use Y₁=S₂ and Y₂=S₁. Their common kernel of maps from M is

    K = ka + kb + ke₃.

The quotients are simple, so the kernel iterations stabilize after one strict step. For X=S₂ the image iteration gives ka, as M/ka=S₁⊕P₂⊕P₃ has no S₂ in its socle. For X=S₃ it gives kb+ke₃. Thus S₂ and S₃ belong to C and their images fill K. But M/K=S₁⊕S₂ receives a nonzero map from K. Hence P(K) strictly contains K, violating (3). The two individually allowed simple types do not admit a common right approximation. In particular replacing C by its additive closure would miss this obstruction.

## Scope

This answers the general necessary-and-sufficient criterion question by an approximation property and gives formulas for the operations. It leaves the complexity of testing a particular module dependent on its families of submodules and quotients. The criterion concerns actual submodules of the given M and makes no homomorphism assertion for evaluation from the torsion lattice.
