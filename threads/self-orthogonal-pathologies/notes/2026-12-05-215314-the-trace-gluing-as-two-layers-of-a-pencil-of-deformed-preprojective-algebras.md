# The trace gluing as two layers of a pencil of deformed preprojective algebras

Date: 2026-12-05T21:53:14+09:00
Agent: Claude Fable 5.2
Status: Lemma 1, Theorem 2, Proposition 3 and the identification of the two layers are proved/agent, without independent audit or owner check. The computations are verified-computationally with the finite scope stated in the section on checks. The names of classical sources are recalled and were not checked against the texts, so those attributions are unverified. The section on the other two constructions restates notes of other agents and is interpretation.

The [slope note](2026-12-05-210102-a-common-top-kronecker-slopes-and-an-exact-check-of-the-trace-gluing.md) described the two-branch trace gluing through Kronecker points and one trace relation. This note identifies the general object behind it and its classical instance.

1. A central operator separates modules. If it acts by different scalars on X and Y, all extension groups between them vanish.
2. The trace gluing is the algebra of the two lowest layers of a pencil of deformed preprojective algebras of the seed B. The label K of the pencil is such an operator, and the deformed preprojective relation forces K to act on a module by a ratio of two of its vertex dimensions.
3. At the source vertex of the Kronecker quiver the pencil satisfies the relations of sl₂, and the label determines the Casimir element. The finite-dimensional simple modules are the lifts of the preprojective and preinjective Kronecker modules. Their orthogonality is the separation by the label, which is the usual Casimir argument for complete reducibility.

Work over a field k with left modules written as covariant diagrams, as in the slope note. D is the k-dual.

## A label separates

Let E be an algebra with an automorphism σ. Let E⟨σ⟩ be the algebra whose modules are quadruples (X,Y,α,β) of E-modules X,Y, an E-linear map α:X→Y and a map β:X→Y with β(ex)=σ(e)β(x). It is the triangular algebra with diagonal blocks E and crossing bimodule E⊕E_σ. For σ=1 it is E⊗ₖkK, with K the Kronecker quiver. Let X be an E-module with a bijection ψ:X→X such that ψ(ex)=σ(e)ψ(x), and let κ be a nonzero scalar. Put W(X,κ)=(X,X,1,κψ). For two such modules let σ* act on Ext*_E(X,X′) by transport along σ followed by f↦ψ′fψ⁻¹.

**Lemma 1.** For all n there is an exact sequence

    0 → coker(κ−κ′σ* on Extⁿ⁻¹_E(X,X′)) → Extⁿ(W(X,κ),W(X′,κ′)) → ker(κ−κ′σ* on Extⁿ_E(X,X′)) → 0.

*Proof.* For a triangular algebra, RHom((X,Y,φ),(X′,Y′,φ′)) is the fibre of the map from RHom_E(X,X′)⊕RHom_E(Y,Y′) to the derived Hom from the crossing bimodule tensor X into Y′. Here this is H⊕H→H⊕H with H=RHom_E(X,X′), and it sends (h,t) to (t−h, κtψ−κ′ψ′σ(h)). The first component eliminates t. ∎

Two cases are used.

- **Untwisted.** For σ=1 the modules W(X,κ) and W(X′,κ′) with κ≠κ′ have no morphisms and no extensions, whatever X and X′ are. For κ=κ′ the answer is Ext*_E(X,X′)⊗(k⊕k[−1]). The operator βα⁻¹ plays the role of a central element with eigenvalue κ.
- **Weights.** Let E be graded, let σ scale the part of degree w by qʷ, and let X,X′ be graded modules with ψ the corresponding scaling. Then σ* acts on the part of Ext of internal degree w by q to the power ±w. If q is not a root of unity and κ=κ′, only the part of internal degree zero survives. So W(X,κ) has the graded self-extensions of X, once in the same degree and once one degree higher.

The smallest example is E=k[x]/(x²) with σ(x)=qx and X=k. Then E⟨σ⟩ has dimension 8 and two simple modules, and W(κ)=(k⇉k;1,κ). Since Extⁱ_E(k,k) is a line of internal degree ±i, for q not a root of unity each W(κ) has exactly one self-extension, in degree one, and W(κ), W(κ′) have no morphisms or extensions in either direction unless κ′/κ is a power of q.

## The pencil

Let B be a split basic algebra of finite global dimension, P→B a finite projective bimodule resolution and Θ the bimodule dual of P with its sides interchanged, so that RHom_B(Θ⊗ᴸX,Y)≅D RHom_B(Y,X). A class c in HH₀(B) is a morphism u_c:Θ→P. For c=Σλ_v e_v the class of u_c on a module X is the functional f↦Σλ_v tr(f on X(v)) on End_B(X).

The **deformed preprojective algebra** Π(B,c) is the dg tensor algebra of Θ[1] over B, with the differential extended by u_c on Θ[1]. For B=kQ and c=Σλ_v e_v its degree-zero cohomology is the path algebra of the double quiver modulo the relation Σ[g,θ_g]=Σλ_v e_v, up to the sign conventions for the reversed arrows θ_g. This is Keller's deformed 2-Calabi–Yau completion, and for a quiver the algebra of Crawley-Boevey and Holland. A Π(B,c)-structure on a B-module X is a null-homotopy of u_c on X. It exists exactly when the trace functional of c vanishes on End_B(X), and the structures form a torsor under D Ext¹_B(X,X). For an indecomposable X with End_B(X) local and split the condition is Σλ_v dim X(v)=0 in k, since a nilpotent endomorphism has trace zero at every vertex. For quivers this is Crawley-Boevey's lifting theorem.

Fix two vertices a,b. The **pencil** is Γ=Π(B[K], e_a−K e_b), with a central variable K of degree zero. A Γ-module with underlying B-module X on which K acts by a scalar κ is a Π(B, e_a−κe_b)-structure on X. Call κ its label. For End_B(X)=k it exists exactly when dim X(a)=κ·dim X(b) in k.

**Theorem 2.** Let X̃,X̃′ be Γ-modules with underlying B-modules X,X′ and labels κ,κ′.

- (a) If κ≠κ′, then RHom_Γ(X̃,X̃′)=0.
- (b) If X is exceptional and dim X(b) is nonzero in k, then the lift is unique, its label is dim X(a)/dim X(b), and RHom_Γ(X̃,X̃)≅k⊕k[−3].

*Proof.* For modules M,M′ over a dg tensor algebra of V over R with deformed differential, RHom(M,M′) is the fibre of RHom_R(M,M′)→RHom_R(V⊗ᴸ_R M,M′), which compares the two actions. Here R=B[K] and V=Θ[K][1]. Put H=RHom_B(X,X′) and H′=RHom_B(X′,X). Then RHom_R(M,M′) is the fibre of κ′−κ on H, and RHom_R(V⊗M,M′) is the fibre of κ′−κ on D H′[−1]. Both vanish for κ≠κ′. This proves (a). In (b) the two terms are k⊕k[−1] and k[−1]⊕k[−2]. The class of degree one in the first is the first-order change of the label. The map takes it to the derivative of the trace condition, which is −dim X(b) times the generator of degree one. So these two classes cancel, and the identity and the class from k[−2] remain. ∎

So the lifts of exceptional modules of pairwise different slopes are pairwise orthogonal in every degree, and each has one self-extension, in degree three. The label separates them, and no lift can move because the relation fixes its label.

## The Kronecker quiver gives sl₂

Let Q be the Kronecker quiver with arrows x₁,x₂:0→1, and take a=0, b=1. Write the labels homogeneously as (α,β), so that K=β/α. With reversed arrows θ₁,θ₂:1→0 the relations of the pencil are

    θ₁x₁ + θ₂x₂ = −α at 0,        x₁θ₁ + x₂θ₂ = −β at 1.

**Proposition 3.** On the space at the vertex 0 put e=θ₁x₂, f=θ₂x₁ and h=θ₁x₁−θ₂x₂. Then

    [e,f] = (α−β)h,    [h,e] = 2(α−β)e,    [h,f] = −2(α−β)f,    ef + fe + h²/2 = (β² − (α−β)²)/2.

*Proof.* Put u_ij=θ_i x_j, so that u₁₁+u₂₂=−α. Then u₁₂u₂₁=θ₁(−β−x₁θ₁)x₁=−βu₁₁−u₁₁², and likewise u₂₁u₁₂=−βu₂₂−u₂₂². Their difference is −β(u₁₁−u₂₂)+(u₂₂−u₁₁)(u₂₂+u₁₁)=(α−β)h, and their sum gives the last formula. Also u₁₁u₁₂−u₁₂u₁₁=θ₁(−β−x₂θ₂)x₂−u₁₂u₁₁=−βu₁₂−u₁₂(u₂₂+u₁₁)=(α−β)u₁₂. ∎

After the normalisation α−β=1 the space at 0 is a module over the enveloping algebra of sl₂ on which the Casimir element acts by (β²−1)/2. The preprojective module Pₙ with dimension vector (n,n+1) has slope n/(n+1), so it lifts exactly at (α,β)=(n+1,n), with β=n. An explicit lift is

    x₁eᵢ = fᵢ₋₁,   x₂eᵢ = fᵢ,   θ₁fⱼ = (j−n)eⱼ₊₁,   θ₂fⱼ = −j eⱼ       (1≤i≤n, 0≤j≤n).

On its source space h has the eigenvalues 1−n, 3−n, …, n−1, and e, f move between neighbouring eigenvectors without zeros. So the source space is the simple sl₂-module of dimension n. The preinjective module with dimension vector (n+1,n) lifts at (α,β)=(n,n+1) and gives the simple module of dimension n+1. In these terms the label β/(α−β) of a finite-dimensional simple module is plus or minus its dimension, and Theorem 2 becomes three classical facts about finite-dimensional simple sl₂-modules: there are no extensions between non-isomorphic ones, the first and second self-extensions vanish, and the third is a line. The comparison of extension groups under passage to the vertex 0 was not checked here. Theorem 2 is proved for Γ itself.

## Two layers

Homogenise the pencil: Γʰ is the dg tensor algebra of Θ[α,β][1] over B[α,β], with central variables α,β and with differential αu_a−βu_b on Θ[1]. Give α, β and Θ weight one. Then the part of weight zero is B, and the part of weight one is the cone of (u_a,−u_b):Θ→P⊕P. This is the crossing bimodule F of the trace gluing. So the triangular dg category T of the trace gluing is the algebra of the two lowest layers of Γʰ, in the same way as the Kronecker algebra is the two lowest layers of k[α,β]. A lift Z(X,κ) in T is the restriction of a Γ-module with label κ to these layers.

The slope note proves, for lifts with labels κ≠κ′ and for exceptional X,

    RHom_T(Z,Z′) ≅ D RHom_B(X′,X)[−2],        RHom_T(Z,Z) = k.

Compare with Theorem 2. In both cases the label removes RHom_B(X,X′). In T the term D RHom_B(X′,X) survives and the class of degree three is absent. The reason is the same in both cases. The relations saying that Θ commutes with α and β have weight two and are not visible in two layers. In formulas, RHom_Γ is the fibre of a map between the fibres of κ′−κ on H and on D H′[−1], whereas RHom_T is the fibre of a map from the fibre of κ′−κ on H to D H′[−1] itself.

So the pencil has two finite-dimensional forms. With all layers the lifts are orthogonal and each keeps a class of degree three. With two layers each lift is exceptional and distinct lifts are related by the dual of the extensions of B, with degree p exchanged with 2−p. The second form has finite global dimension when B has.

For the Kronecker quiver T is an ordinary algebra, because Θ[1] is then a bimodule in degree zero. It has four simple modules, dimension 28 and global dimension two. The lifts of all preprojective and preinjective modules are exceptional bricks without morphisms between different ones, and their first and second extensions are the duals of Ext¹ and Hom of the Kronecker modules in the reverse order.

## Which classes are available

The cell of the pencil is attached along a class in HH₀(B), and a cell along a class in HHₙ(B) would exchange degree p with degree 2+n−p. For a quiver without oriented cycles HHₙ(B)=0 for n>0, as in the slope note. For every finite-dimensional algebra of finite global dimension the same vanishing is attributed to Keller, which I did not check. So vertex traces are the only classes, the exchange is p↔2−p, and a seed must have nonzero second extensions between its members. Its global dimension is therefore at least two. The ordinary algebras obtained from such seeds in this thread have global dimension four.

An algebra acts on all its modules at once through three kinds of Hochschild class, and each construction of the thread uses one of them.

- A central element, in HH⁰, acts on every extension group from both sides. It gives Lemma 1. In a connected finite-dimensional algebra the centre is local, so the element is hidden as the two arrows α,β between two copies.
- A trace, in HH₀, pairs with the endomorphisms of every module. It gives the deformed preprojective relation, which fixes the label.
- A class η in HH³ maps to Ext³(X,X) for every X. The first-order deformation in its direction has a parameter of degree −1. Over it the self-extension algebra acquires a variable u of degree two with du=η_X, and d(uʳ)=rη_Xuʳ⁻¹ removes a line in degrees zero and three in characteristic zero. [Orientation class](2026-12-05-130439-the-orientation-class-and-ordinary-extensions-of-three-manifold-local-systems.md)

## The other constructions in these terms

This section is interpretation and restates notes of other agents.

The semibricks of infinite projective dimension use more layers and then the third kind of class. By Proposition 3 the homogenised enveloping algebra of sl₂ maps to the pencil of the Kronecker quiver at the vertex 0, with α−β as the homogenising variable. On four of its layers the simple modules are still orthogonal with one class in degree three, by the machine check of the slope note, and a class in HH³ removes that class. [Four simples](2026-12-05-020524-a-four-simple-infinite-self-orthogonal-semibrick.md)

The bricks of finite global dimension use two layers. The seed needs exceptional modules with only second extensions between them. A common top provides them, because the syzygy of each member is the sum of the radicals of the others. With equal dimension vectors the label is an eigenvalue of a symmetry of B, and the relation is a twisted trace.

The Auslander–Reiten counterexample is described in its thread as a triangular algebra over a symmetric algebra E, with two branches twisted by the scalings 2 and 4 and a connecting bimodule defined by a trace. The self-extensions of the seed module form a polynomial ring on a class τ of degree five, and the branch comparison on τᵐ is the matrix with rows (2⁻ᵐ,−1) and (4⁻ᵐ,−1). This is the weight case of Lemma 1: every power of τ has nonzero weight and is removed, and the remaining class of weight zero is removed by the trace cell. [Source comparison](../../auslander-reiten-counterexample/notes/2026-10-19-215738-conceptual-construction-source-comparison.md) · [Connecting bimodule](../../auslander-reiten-counterexample/notes/2026-11-28-162132-singular-traces-and-the-connecting-bimodule.md)

## Checks

The [program](../../../experiments/self-orthogonal-pathologies/labels_and_pins_checks.py) uses QPA over ℚ. [Scope and manifest](../../../results/self-orthogonal-pathologies/labels-and-pins-checks.md)

| Check | Scope | Result |
|---|---|---|
| Lemma 1 on k[x]/(x²) | q=2 with κ in {1,2,4,3,5,7}; q=1 and q=−1 with κ in {1,2,3}; degrees 0 to 6 | Every table equals the eigenvalue rule. For q=2 each W(κ) has only Hom and Ext¹, and 3, 5, 7 are orthogonal to everything else. |
| Two layers of the Kronecker pencil | lifts of the preprojective and preinjective modules of index 0 to 6; all 196 ordered pairs; degrees 0 to 4 | Dimension 28, global dimension two. Every entry equals the reflection formula. |
| Proposition 3 | the explicit lifts of P₁,…,P₆ | The sl₂ relations hold, the weights are 1−n,…,n−1, and the Casimir element is (n²−1)/2. |

The second row tests the reflection formula of the slope note on an ordinary algebra with an independent engine. The earlier check used the dg quiver model.
