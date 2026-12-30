# Low-dimensional labels and the quadratic relation matrices

Date: 2026-11-18T11:28:19+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Let (T,F) be a bicompact torsion pair over a finite-dimensional algebra B over any field k. Its lower canonical labels Dᵢ generate T, and the upper labels generate F as a torsion-free class. In the heart H=F[1]*T these modules and the shifted upper labels respectively give the simple objects.

**Theorem.** If every lower label has ordinary projective dimension at most one, the pair is functorially finite. Dually, injective dimension at most one for every upper label suffices. More generally a nonempty set of lower labels of projective dimension at most one that is closed under successors in the lower Ext¹-quiver gives a nonzero τ-rigid module P with Fac P⊆T⊆{}^⊥τP. Thus every lower label in a minimum-rank counterexample reaches a lower label of projective dimension at least two, with the path of length zero allowed. There is a dual assertion on the upper side.

## Universal extensions on one boundary

Write D₁,…,Dᵤ for the indicated successor-closed collection. Between its members all ambient degree-two Hom groups vanish by the projective-dimension bound. By the [simple-cycle theorem](2026-11-18-111332-deformations-detected-on-a-simple-socle.md#returning-to-the-initial-field) their Ext¹-quiver is acyclic. Order them so that Ext¹(Dᵢ,Dⱼ)≠0 implies i<j. Fix i and start with Z=Dᵢ. At stage j take the extension of Z by Dⱼʰ given by a basis of Ext¹(Z,Dⱼ) over End(Dⱼ), acting by postcomposition. Write Z′ for its middle term. The connecting map Hom(Dⱼʰ,Dⱼ)→Ext¹(Z,Dⱼ) is onto. Since Ext¹(Dⱼ,Dⱼ)=0, this kills Ext¹(Z′,Dⱼ). Vanishing for preceding labels is preserved since Ext¹(Dⱼ,Dₗ)=0 for l<j. For a label D outside the chosen set, successor closure gives Ext¹(Dⱼ,D)=0 at every stage, so Ext¹(Z,D)=0 throughout.

The final module Pᵢ maps onto Dᵢ. All Pᵢ belong to T, have projective dimension at most one by their filtrations, and have vanishing first extensions to every lower label. Put P=⊕Pᵢ. Every object of T is filtered by quotients of sums of lower labels. The projective-dimension bound passes Ext¹(P,−)=0 to all those quotients and hence to T. The transpose formula in projective dimension one gives the asserted τ-rigid interval. For the entire lower boundary, Fac P contains every label and is extension-closed: an epimorphism from a power of P onto the quotient term of an extension in Fac P lifts since Ext¹(P,Fac P)=0. Thus T=Fac P is functorially finite. For the minimum-rank statement, the labels that cannot reach a vertex of projective dimension at least two constitute a successor-closed set of projective dimension at most one. A nonempty such set contradicts the [τ-tilting rank reduction](../CLAIMS.md#8-tau-tilting-reduction-preserves-bicompact-counterexamples). Duality gives the assertions for upper labels.

## Projective dimension on a three-layer algebra

Now take a split basic three-layer algebra with source vertices s, middle vertices m, sink vertices t, and no arrows skipping the middle. Write Vₛₘ and Wₘₜ for the k-spaces spanned by the two sets of arrows. The relations are a family of subspaces

    Rₛₜ ⊆ ⊕ₘ Vₛₘ⊗Wₘₜ .

For each (m,t) form the k-linear contraction

    αₘₜ : ⊕ₛ Vₛₘ*⊗Rₛₜ → Wₘₜ.                                     (1)

It applies the functional to the first factor of the m-component of the relation. Dually define βₛₘ:⊕ₜ Rₛₜ⊗Wₘₜ*→Vₛₘ using the second factor.

For a right module X, its projective dimension is at most one precisely when each of the maps

    ρₜ(X): ⊕ₛ Xₛ⊗Rₛₜ → ⊕ₘ Xₘ⊗Wₘₜ,     x⊗Σv⊗w ↦ Σ(xv)⊗w          (2)

is injective. One can see this directly in its projective resolution. Write Pᵥ for the vertex projective. The terms in degrees zero, one and two are respectively the sums of Xᵥ⊗Pᵥ, of Xᵥ⊗Eᵥ𝓌⊗P𝓌 over the two kinds of arrow spaces E, and of Xₛ⊗Rₛₜ⊗Pₜ. The first differential sends x⊗a⊗b to x⊗ab−xa⊗b. For a relation Σa⊗b the second differential sends x⊗(Σa⊗b)⊗c to the sum of x⊗a⊗bc and xa⊗b⊗c. Exactness is componentwise. At a source the augmentation is an isomorphism. At a middle vertex the kernel is the graph of the negative incoming action on the incoming-arrow summands. At a sink, an element of the first-differential kernel is determined by its two-arrow component: its projection onto the source-to-sink path space must vanish, so that component belongs to ⊕Xₛ⊗Rₛₜ; its one-arrow component is then forced to be (2). This gives exactly the injective second differential, and the cokernel of the first is X by evaluation. Tensoring this resolution with the simple left module at t gives (2) in degree two. The other vertices have zero degree-two term. Over this finite-dimensional algebra, vanishing of degree-two Tor with all simples detects projective dimension at most one by a minimal resolution.

**Criterion.** All the αₘₜ are injective if and only if the only indecomposables that can have projective dimension two are the ordinary source simples. It is equivalent already to the absence of nonsimple bricks of projective dimension two. There is a dual criterion using β and injective dimension.

Indeed, expand an element of the domain of (2) in bases of Rₛₜ and Vₛₘ. If αₘₜ is injective, the contracted coefficients in Wₘₜ for all basis pairs and all s are linearly independent. Vanishing in (2), successively at every m, therefore means that each source vector coefficient is killed by every outgoing arrow from its source. It spans a source-simple submodule if nonzero. That submodule splits since a source simple is injective.

Conversely, take a nonzero element of ker αₘₜ and expand it as Σₛ,ₗ fₛₗ⊗rₛₗ in relation bases rₛₗ. Make a module X with Xₘ=k, all other middle and sink spaces zero, and Xₛ the span of the fₛₗ in Vₛₘ*. Its incoming arrows act by evaluation. It is a nonsimple brick: the scalar on k determines each source endomorphism by the injective joint evaluations. The same sum, now in ⊕Xₛ⊗Rₛₜ, is nonzero and lies in the kernel of (2). Thus X has projective dimension two. It is a submodule of the ordinary injective at m.

**Application to Asai.** If all αₘₜ are injective, every bicompact pair over B is functorially finite. If all its lower labels have projective dimension at most one, the first theorem applies. Otherwise a lower label is a source simple by the criterion, hence an ordinary injective. Delete its vertex using the [simultaneous deletion theorem](2026-11-18-111910-simultaneous-vertex-deletion-and-acyclic-quiver-height.md). This deletes just the relations from that source and restricts the domains of the remaining αₘₜ, preserving injectivity. Induction on the original source vertices proves the assertion. The same argument with β proves the dual. For example, with one nonzero relation from s to t, it suffices that at each middle vertex its first-factor coefficient span fills Vₛₘ, or dually that all its second-factor coefficient spans fill Wₘₜ. Arbitrary arrows may occur elsewhere subject to the stated condition.

## Witnesses on the hereditary two-layer quotients

In a split three-layer counterexample of minimum dimension within this class, some lower label D has projective dimension two and some upper label U has injective dimension two. Neither can be an ordinary source simple or sink simple on the corresponding side, by the vertex quotient theorem. A nonsimple indecomposable has no source-simple submodule and no sink-simple quotient since those simple modules are injective and projective, respectively.

A nonzero kernel element for ρₜ(D) has a source coefficient x on which some incoming-to-middle arrow v acts nontrivially. Choose a functional λ on that middle space Dₘ with λ(xv)≠0. Project D onto the module Z whose only nonzero possible rows are k at m and, at each source s, the image of Dₛ→Vₛₘ*, y↦(a↦λ(ya)). The component at m is λ and the source maps are the indicated surjections; all other components are sent to zero. This is a module epimorphism by evaluation. The kernel element remains nonzero under (2) for Z because of λ(xv)≠0. Thus Z is a nonsimple brick of projective dimension two in T, supported on the first two layers, with simple socle at m. Dually F contains a nonsimple brick of injective dimension two that embeds in U, is supported on the last two layers and has simple top at a middle vertex. Both dimension assertions are over the full algebra. These are necessary conditions on a minimum-dimensional split witness to the [three-layer test](2026-11-18-112415-heredity-chains-reduce-the-full-asai-conjecture-to-three-layers.md). The two middle vertices can differ.
