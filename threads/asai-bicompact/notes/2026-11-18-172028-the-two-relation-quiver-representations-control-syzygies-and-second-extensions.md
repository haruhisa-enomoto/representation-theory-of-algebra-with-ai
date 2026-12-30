# Two hereditary representations control syzygies and second extensions on three layers

Date: 2026-11-18T17:20:28+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Let A be a split three-layer algebra with vertices S, M, T in successive rows, ordinary arrows a:s→m and b:m→t, and independent quadratic relations ρ:s→t. Write ρ=Σ λ_(ρ,b,a) b a, using left modules and setting a coefficient to zero for incompatible arrows. This class suffices for the [unrestricted Asai test](../CLAIMS.md#44-the-every-field-conjecture-reduces-to-three-layer-algebras-and-to-symmetric-algebras-of-radical-fourth-power-zero). Use the hereditary quiver H on T and S with an arrow ρ:t→s for each relation. This is the opposite orientation to the [relation quiver used for specialization](2026-11-18-113109-specializing-three-layer-algebras-by-their-quadratic-relations.md).

There are two functors from left A-modules to H-representations. For an A-module X define Y(X) by

    Y(X)ₛ=Xₛ,
    Y(X)ₜ=ker[⊕_(ρ:s→t) Xₛ → ⊕_(b:m→t) Xₘ],
             (v_ρ) ↦ (Σ_(ρ,a) λ_(ρ,b,a) X_a v_ρ)_b.

The H-arrows are the coordinate projections restricted to these kernels. Define Z(X) by

    Z(X)ₜ=Xₜ,
    Z(X)ₛ=coker[⊕_(a:s→m) Xₘ → ⊕_(ρ:s→t) Xₜ],
               (v_a) ↦ (Σ_(b,a) λ_(ρ,b,a) X_b v_a)_ρ.

Its arrows are the coordinate inclusions followed by the quotient. Both definitions apply in arbitrary dimension.

**Theorem.** There is an explicit left adjoint L to Y. For every A-module X and projective epimorphism P→X the sum of this map with the counit L(Y(X))→X is an epimorphism with projective kernel. Thus ΩX and ΩL(Y(X)) have the same nonprojective indecomposable summands for finite X. The dual statement controls first cosyzygies using Z(X). For all finite X,X′ there is a natural identification

    Dₖ Ext²_A(X,X′) ≅ Hom_H(Z(X′),Y(X)).                                   (1)

For fixed finite tests M₀,N₀ a witness means W≠0 with Hom(M₀,W)=Hom(W,N₀)=0. A bound b on the indecomposable dimensions in Y(W) for one finite geometric witness gives an explicit bound on the least witness dimension in terms of b and the three input dimensions. For each fixed b, in a sequence violating uniform detection, both Y(W) and Z(W) on every witness have a positive proportion of dim W on summands larger than b. There is a further finite torsion-class criterion below using projective presentations over H.

## Construction of the adjoint

For an H-representation V set L(V)ₛ=Vₛ. At each m define L(V)ₘ as the cokernel of

    ⊕_(b:m→t) Vₜ → ⊕_(a:s→m) Vₛ,       (u_b) ↦ (Σ_(b,ρ) λ_(ρ,b,a)V_ρ u_b)_a.

The first A-arrows are the coordinate inclusions followed by quotient. At each t take the direct sum of the L(V)ₘ over all b:m→t, divided by the image of the map from ⊕_(ρ:s→t) Vₛ given in component b by Σ_(ρ,a) λ_(ρ,b,a)L(V)_a v_ρ. The last arrows are the coordinate inclusions followed by this quotient. This imposes all A-relations. The construction is additive, preserves arbitrary sums, and is generated at the sources. Thus dim L(V)≤(dim A)dim V for finite V.

A map L(V)→X is determined by its components fₛ:Vₛ→Xₛ. At m these must kill the displayed relations after applying the X_a. This says precisely that for each t the tuple (fₛ V_ρ)_ρ maps Vₜ into Y(X)ₜ. The last-arrow equations now follow from the relations in X. Equivalently the fₛ extend uniquely to an H-map V→Y(X), proving the adjunction. In particular the counit is the identity at every source.

## Projective kernel and stable syzygies

For a simple right module at t its minimal projective resolution has the relation term on the sources, the arrow term on the middle vertices, and then the projective at t. At m its resolution has just the incoming arrows as first syzygy generators, and the right simples at sources are projective. These facts follow by splitting the free path spaces by their last arrow, with only the independent quadratic relations as dependencies. In particular Tor₂ at t is Y(X)ₜ. [The three-layer projective resolution](2026-11-18-112819-low-dimensional-labels-and-the-quadratic-relation-matrices.md#projective-dimension-on-a-three-layer-algebra)

Under the counit L(Y(X))→X, Tor₂ at t is an isomorphism. One inclusion follows since the source components are the identity. For the other, each actual tuple u∈Y(X)ₜ maps to zero in every middle summand of L(Y(X)): use u in its single b-slot in the defining middle cokernel and zero elsewhere. Thus Y applied to the counit is an isomorphism. At m, the first Tor of L(Y(X)) is the subspace of the sum over first arrows killed by the middle quotient. It maps injectively into the first Tor of X because the source components are the identity. At t the first Tor of L(Y(X)) is zero because the last quotient imposes exactly the image of the relation term. At s the first Tor is zero for every X.

Now put K=ker[P⊕L(Y(X))→X]. The long exact Tor sequence gives Tor₁^A(A/rad A,K)=0, by the surjectivity in degree two and injectivity in degree one just proved. Hence K is projective, including in arbitrary dimension. A projective cover of K is obtained by lifting its semisimple top, since the radical is nilpotent. The top of its kernel is measured by this first Tor and vanishes. For finite X take a projective cover of P⊕L(Y(X)) and compose it with the epimorphism to X. Its kernel is an extension of K by ΩL(Y(X)), split by projectivity of K. Removing redundant projective summands gives the stable syzygy assertion. Apply the same construction to the opposite algebra and dualize to obtain the cosyzygy statement over k.

## The map between the two hereditary representations

The last cochain differential computing Ext²_A(X,X′) takes variations h_a:Xₛ→X′ₘ and h_b:Xₘ→X′ₜ to the tuple

    (Σ_(a,b) λ_(ρ,b,a) [X′_b h_a + h_b X_a])_ρ.

It follows by applying Hom(−,X′) to the vertex, arrow and relation resolution of X. In the dual trace pairing its cokernel dual consists of tuples g_ρ:X′ₜ→Xₛ satisfying both sets of equations

    Σ_(ρ,a) λ_(ρ,b,a) X_a g_ρ=0 for each b,
    Σ_(ρ,b) λ_(ρ,b,a) g_ρ X′_b=0 for each a.

The first equations factor each column of g through Y(X)ₜ. The second factor each row through Z(X′)ₛ. The resulting maps are precisely the vertex maps Z(X′)→Y(X) commuting with the relation arrows. Both factorizations are unique, giving (1) and its naturality. In the [reduced finite-field test](2026-11-18-113505-faithful-bricks-in-the-finite-field-test-for-asai.md), every nonzero witness W therefore has a nonzero hereditary map Z(W)→Y(W).

## A finite test using the adjoint

Put D=L(kH). Functoriality for right multiplications supplies a right kH-action, commuting with the left A-action. Since L is a left adjoint preserving sums, its projective presentations give L(V)=D⊗_H V for all V. For every ordinary vertex v, take a minimal projective presentation of the finite right H-module e_v D. Let E_v be its left transpose, the cokernel of the dual projective map. Heredity and this length-one resolution give

    Tor₁^H(e_vD,V)=Hom_H(E_v,V).

Indeed both sides are the kernel of the first projective differential tensored with V, identified with Hom from its dual. A projective summand makes no contribution.

If W is a matrix rank witness and Tor₁^H(D,Y(W))=0, choose a projective presentation 0→H₁→H₀→Y(W)→0 with arbitrary direct sums of finite projectives. Applying L gives a short exact sequence. Compose P⊕L(H₀)→P⊕L(Y(W))→W. Its kernel is an extension of the projective K above by L(H₁), so it splits and belongs to Add G for G=A⊕D. The middle term also lies in Add G. Every map from L(kH) to W corresponds to an H-map from kH into Y(W); lift it along H₀→Y(W) and apply the adjunction. Maps from A lift because the composite is surjective. The resulting sequence is exact under Hom_A(G,−). Hence pd_End(G) Hom_A(G,W)≤1. The [finite realization theorem](2026-11-18-171450-asai-in-native-representation-dimension-three-without-separability.md#proper-presentations-over-the-original-field) gives a finite witness over the original field.

In a bicompact pair this proves functorial finiteness whenever L(E_v) belongs to its torsion half for every vertex v: adjunction gives Hom_H(E_v,Y(W))=0 on every arbitrary common orthogonal. There is a dual membership test in its torsion-free half. There is also finite detection whenever the H-module of some matrix rank witness belongs to Add H₀ for a finite H-module H₀. In this case use P⊕L(Y(W)) immediately. Maps from L(H₀) lift through the counit by adjunction and the isomorphism Y(L(Y(W)))→Y(W). This time take the generator A⊕L(H₀).

## Dimensions in the finite-field test

Let d=dim A and b≥1. Set h=max(d,d²b). If every indecomposable in Y(W) has dimension at most b, then every indecomposable in ΩW has dimension at most h. Indeed for each such summand V we have dim ΩL(V)≤d dim L(V)≤d² dim V, and the extra projective summands have dimension at most d. The [first syzygy bound and lower proportion](2026-11-18-171309-bounded-first-syzygy-summands-give-uniform-witnesses-over-every-characteristic.md#a-positive-fraction-above-every-cutoff) at h give the claimed least witness bound. More precisely, if the dimension bound there fails, the large summands of ΩW have total dimension at least ε dim W. They must all occur in ΩL(V) for the summands V of Y(W) larger than b. Counting multiplicities gives total dimension at least (ε/d²)dim W on these V. Dualize for Z(W). These bounds are geometric in every characteristic, and have the stated native versions from the syzygy theorem when the decompositions are taken over k. The full Asai uniform bound would give bounded Y(W) immediately, since its dimensions are bounded linearly by dim W and the number of relations, which is bounded in terms of d on these split basic algebras. Thus bounding just the largest indecomposable of some Y(W) is an equivalent target on the reduced three-layer test.

Finally, for equal-class X₀ and X₁ with Hom(X₀,N₀)=Hom(M₀,X₁)=0, isomorphism of their Y representations suffices for a finite witness. Their ordinary first syzygies then have isomorphic nonprojective parts. Take a common projective mapping onto X₀,X₁. Its two kernels have the same ordinary class. Subtracting the common nonprojective part leaves projectives of the same class, isomorphic because the Cartan map is injective in finite global dimension. The injective maps from that single kernel into the common projective form a geometrically irreducible open subset of an affine Hom space. The cokernel dimension vector is constant there, and each Hom-vanishing condition gives a nonempty open by the two endpoints. They meet over every infinite k and over a finite extension in the remaining case, where restriction gives a finite witness over k. This argument also applies when the two stable syzygies agree directly.

## The first two rows of one cubic relation

On the universal four-row single-relation algebra write r=Σ_c c f_c with f_c=Σ_b b g_cb as in the [two successive cuts](2026-11-18-171659-second-betti-numbers-for-the-two-successive-cuts-of-one-cubic-relation.md). For W take U=⋂_c ker W(f_c)⊆Wₛ. On the hereditary quiver of the first arrows form V with Vₛ=U and V_l=Σ_(a:s→l) W_a(U)⊆W_l, with the restricted arrows. From this V reconstruct an A-module L₀(V) which equals V on these two rows. At each j of the third row use the sum of the V_l over b:l→j divided by the span of (Σ g_cb u)_b over all c:j→z and u∈Vₛ, evaluating the g_cb by the first arrows. At z use the free sum over the last arrows. This imposes every f_c=0 and hence r=0 on the reconstructed module.

Evaluation into W is injective on the first two rows. On Tor₂ it gives the identity of U. On Tor₁ at l and at j it is injective because the incoming vertex spaces embed in those of W and there is no relation ending at either interior row. At z its source Tor₁ is zero since the last aggregate is an isomorphism. The same projective-kernel proof shows ΩW and ΩL₀(V) have identical nonprojective summands. The dimension and lower-proportion conclusions therefore apply on the actual first-arrow subrepresentation generated by the common kernel U in this cubic test, and on the actual last-arrow quotient by duality.

## Canonical implications

In the full three-layer test, the two hereditary representations of an actual witness carry large indecomposable summands on both sides of any unbounded family, and there is a nonzero map from the cokernel representation to the kernel representation. The degree-two membership tests and the bounded-summand criteria above exclude specified pairs. The simultaneous large hereditary representations in general remain open.
