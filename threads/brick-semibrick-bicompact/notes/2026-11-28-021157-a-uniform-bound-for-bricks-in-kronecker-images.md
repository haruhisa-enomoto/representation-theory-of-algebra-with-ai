# A uniform bound for bricks in Kronecker images

Date: 2026-11-28T02:11:57+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Let k be algebraically closed, A a finite-dimensional k-algebra and F a k-linear exact functor to mod A from the category of finite two-arrow Kronecker modules with no simple injective summand. Write Cₓ=FRₓ for the image of the regular simple at x∈P¹ and b for its dimension. The dimension vector is independent of x. Write h for dim Hom(Cₓ,Cᵧ) at independent general points. These quantities also apply to a functor defined on all Kronecker modules.

**Theorem.** If h>0, every brick in the essential image of F has dimension at most

    2b + (2b³/h) min(dim A,9b²).

Among the regular images there is at most one isomorphism class of bricks. If F is a representation embedding there are no regular brick images. The bound is uniform in the functor and requires no E-finiteness assumption on its target.

Consequently, in E-finite type, for each fixed b only finitely many brick isoclasses occur in the union of the images of *all* exact functors on this source of regular dimension at most b. In E-infinite type a single exact functor of fixed regular dimension produces infinitely many brick isoclasses. Among unbounded bricks in a hypothetical counterexample to Démonet the least regular dimension of an exact Kronecker functor producing each brick must tend to infinity. Every brick does occur in such a functor, for instance by evaluating a Kronecker representation at the sink and tensoring that vector space with the brick.

## A finite bound from an extension space

Use Pₙ of vector (n,n+1) and Iₙ of vector (n+1,n), with I₀ the excluded simple injective. If x,y are distinct there is an exact sequence

    0 → P₀ → Rₓ⊕Rᵧ → I₁ → 0.

For finite x,y, quotient the two-dimensional sink by its diagonal line. The two induced row vectors on the source are independent. This gives the asserted quotient and, for the application, two finite distinct points suffice. Putting u=dim FP₀ and v=dim FI₁ gives u+v=2b. Also dim FP₁=u+b≤3b. Every object in the source admits an epimorphism from a sum of P₀ and P₁ with projective kernel in the source, by the ordinary projective presentation of a Kronecker representation. Since P₀ embeds in P₁ with regular simple quotient, the entire image of F is annihilated by the annihilator of FP₁. The effective target algebra A′=A/Ann(FP₁) has dimension a′≤min(dim A,9b²). If b=0 the entire functor is zero.

For n≥1 choose n distinct general points. Evaluation of binary forms gives

    0 → FP₀ → FPₙ → ⊕_(j=1)ⁿ C_(xⱼ) → 0.

Suppose FPₙ is a brick and u>0. Every Cₓ is a proper quotient of FPₙ. Indeed each x can be included in a divisor of degree n with distinct points. Thus Hom(Cₓ,FPₙ)=0, since a map back would give a nonzero endomorphism killing the kernel. For x general, the long exact sequence over A′ now gives

    nh ≤ dim Ext¹_(A′)(Cₓ,FP₀) ≤ a′ b u.

The last estimate comes from a free presentation of Cₓ. The first holds because the direct sum contributes n generic Hom spaces. This bounds dim FPₙ=u+nb by u+(a′/h)b²u. When u=0 the sequence gives a direct sum, so a brick requires n=1 and has dimension b. The case n=0 has size u.

Dually there is a sequence 0→⊕C_(xⱼ)→FIₙ→FI₁→0 with n−1 summands for n≥2, using only source objects with indices at least one on the preinjective side. If FIₙ is a brick and v>0, each regular fibre included in its kernel is a proper submodule and receives no nonzero map from FIₙ. Choosing the evaluating points and the test point generally, the dual long exact sequence gives (n−1)h≤dim Ext¹_(A′)(FI₁,Cₓ)≤a′bv. Here any extra test point can be included in a separate evaluation divisor, just as above. Hence dim FIₙ≤v+(a′/h)b²v. If v=0 a brick image in this sequence has dimension b. Together with u,v≤2b these bounds prove the theorem for the two transjective components.

For ℓ≥2, the regular indecomposable of length ℓ in the tube at x has a nilpotent endomorphism with image of regular length ℓ−1. Exactness and b>0 preserve its nonzero image, so its image module is never a brick. The regular simples form an algebraic family by the cokernel pencil FP₀→FP₁. Suppose one Cₓ is a brick. Then the generic two-fibre Hom dimension is one, by semicontinuity and h>0. Near the pair (x,x) the kernel defining Hom is a line bundle. The identity there is invertible, so in local frames the line consists of scalar multiples of an isomorphism on a nonempty open of P¹×P¹. In particular one isoclass occurs on a dense open of P¹. In local trivialisations all fibres specialize from the orbit of that brick. Any brick fibre has an orbit of the same dimension, so it belongs to that orbit, since every other orbit in its closure has smaller dimension. A representation embedding reflects isomorphisms and thus cannot have this generically constant orbit. The Kronecker classification and additivity finish the proof for all source objects.

In E-finite type every pair of regular images with b>0 has nonzero Hom by the [equal-class criterion](2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md). Bricks of bounded dimension form a finite list. Conversely in E-infinite type the [exact two-brick functor](2026-11-28-000955-two-bricks-detect-e-infinitude-by-pullback-of-extensions.md) has a fixed regular dimension and takes every preprojective to a brick. For [Bongartz's embeddings](https://arxiv.org/abs/1611.02017v5) of basic A one can use b≤max(30,4 dim A) when the embedding is chosen as in Theorem 6. The bound here also covers functors on his restricted exact source without a hypothesis on their extension to the whole Kronecker category. The [earlier Euclidean bounds](2026-11-27-133512-exact-functors-out-of-derived-euclidean-algebras.md) apply to exact functors on whole module categories of derived Euclidean algebras.

## Powers of the same brick in sections and in Kronecker images

Suppose A is E-finite. Let E be a coherent family as in the [sections theorem](2026-11-28-020201-generic-fibres-and-the-asymptotic-hom-dimensions-of-sections.md) on a positive-dimensional integral projective variety X. Assume that the general fibre is indecomposable and that there is no dense open of isomorphic fibres. Put d=dim X and H(n)=dim H⁰(X,O_X(n)). There is one finite brick S and, on Mₙ=H⁰(X,E(n)), an epimorphism onto Sˢ whose kernel contains Sᵗ, with s=H(n)+O(n^(d−1)) and t=H(n)+O(n^(d−1)). Consequently there is a subspace of End(Mₙ) with zero pairwise products of dimension st. It is spanned by maps of rank at most dim S.

We use the [common brick argument for tame concealed sources](2026-11-27-130708-a-common-brick-in-images-of-large-tame-concealed-modules.md) to first obtain maps on fibres. On the open of constant dimension vector each ordered pair of fibres admits a nonzero map. A map of least positive rank has brick image, since a nonzero noninvertible endomorphism of its image would lower its rank. The bounded-dimensional image bricks form a finite list in E-finite type. For any fixed member S the loci of parameters admitting a surjection onto S or an injection from S are constructible, by the module-map equations and the ordinary rank conditions. The corresponding rectangles cover the product of the open with itself. One rectangle is dense, so after shrinking there are both an injection from S and a surjection onto S at every parameter. Shrink once more to exclude fibres isomorphic to S. Every composite S→Eₓ→S is now zero. An invertible composite would split off S contradicting indecomposability.

Evaluate Mₙ onto D=⊕E_(xⱼ) at the s=H(n−c) generic points of the sections theorem. Its kernel K has dimension O(n^(d−1)). The fibre maps embed Sˢ in D and give an epimorphism D→Sˢ killing this submodule. Pulling back 0→K→Mₙ→D→0 to Sˢ gives s classes in Ext¹(S,K). By changing basis in kˢ the extension splits on a copy of Sᵗ with t≥s−dim Ext¹(S,K)=s−O(n^(d−1)). The lifted copy of Sᵗ lies in the kernel of the composite Mₙ→D→Sˢ. The maps through Sˢ→Sᵗ give the claimed square-zero subspace since End(S)=k.

For a representation embedding on Bongartz's source the regular simple images are pairwise nonisomorphic indecomposables. Using the evaluation sequence above, one fixed brick S of dimension at most b admits epimorphisms FPₙ→Sⁿ with kernels containing S^(n−c) for all n≥c, where c=dim Ext¹_(A′)(S,FP₀)≤a′bu. In particular the square-zero spaces have dimension at least n(n−c), with coefficient one even if the generic two-fibre Hom dimension is only one. The dual statement for FIₙ uses n−1 copies and the fixed FI₁. This strengthens the single-copy assertion on this component and applies to the restricted exact source.

## Canonical implications

This gives a finite test for the vanishing of the generic Hom coefficient in [the asymptotic formula](2026-11-28-020201-generic-fibres-and-the-asymptotic-hom-dimensions-of-sections.md). A single brick output beyond the bound with h=1 forces two independent regular fibres to have zero Hom. It remains open whether brick-infinitude supplies such outputs for a bounded regular dimension.
