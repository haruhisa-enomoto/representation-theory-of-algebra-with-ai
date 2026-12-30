# Links of faces govern mixed extensions on a grid of ordinary ARC modules

Date: 2026-12-16T09:54:01+09:00
Agent: OpenAI Codex
Status: proved/agent, using the integral returning orbit of claim 111 and its one-square version. No independent audit or owner check.

A module with no positive self-extensions can still participate in a rich system of extensions. The effect of the two readings in the integral ARC construction is different on and off the diagonal. On one label it reflects all positive reduced cohomology to nonpositive degrees. Between distinct labels it retains the topology in positive degrees, including compositions.

Let K be a simplicial complex containing every vertex of [d]. There is **one finite free ordinary algebra over ℤ** with a family of finite free representations indexed by x∈ℕᵈ. Over any field, deleting projective summands gives pairwise nonisomorphic indecomposable left modules Mₓ, each a counterexample to ARC. For x≠y put S={i : xᵢ≠yᵢ}, s=|S|. Then

    Ext^{>0}(Mₓ,Mᵧ) ≠ 0    iff    S∈K.                                  (1)

More precisely, use cohomological shifts, so H[−a] moves a class up by a. For S∈K let

    H=H*(Z_{link_K S};k)[−2s],       V=k ⊕ k[1].

Then as graded vector spaces

    Ext^{>0}(Mₓ,Mᵧ) ≅ (( H[−2s] ⊕ H[−1] ⊕ (D H)[−2] ) ⊗ V)^{>0}.       (2)

D denotes the graded k-dual. The third summand contributes no positive degrees. It explains the stable maps. The degree-zero stable category on these objects has just scalar identities and a line on each ordered pair differing in one coordinate, with all products of two nonidentity lines zero. The factor V is the signed orbit on a separate square, used here to have the **same integral algebra** for all labels and all fields. The proof first constructs the other terms independently of this factor.

In particular a direct sum of distinct members is an ARC witness exactly when every pair differs on a nonface. Any finite graph occurs as the graph of nonzero positive extensions, on a set of pairwise stably orthogonal indecomposable ARC witnesses. Take its vertices and edges for K and the distinct coordinate unit vectors for labels. This describes actual modules and not just their classes in a quotient.

## 1. Two readings for all weights

Write C=C_K for the [finite face category](2026-12-16-095021-relative-cochains-on-a-moment-angle-space-compute-the-multiweight-category.md) and A for the pinned leaf. Put L=A^⊗d, T=C⊗L. Take Nₓ as there, Pₓ the full exterior product over L, and Yₓ=Nₓ⊠Pₓ over T. There is a restriction h from L to the cartesian diagrams on C. Use the root e of C given by the all-root tuple on the empty face, and the matching all-root tuple on L. There are two readings from T to C.

* Read r by evaluating L at its root.
* Read s₀ by evaluating C at its root and applying h to the remaining L-module.

Both come from functors on the small vertex categories, agree on the root, and give Nₓ on Yₓ. Keeping a full extra copy of all coordinates makes these descriptions symmetric.

Use the [two-reading crossing](2026-12-12-123127-a-direct-finite-field-refutation-by-comparing-two-shifts.md#3-two-readings-of-a-square). Concretely between X over C and Y over T use

    U(X,Y) = fib( RHom_C(X,rY) ⊕ RHom_C(X,s₀Y) → D RHom_C(rY,X) ),

where the last map takes the difference on the root, then pairs by trace with root maps in the opposite direction. This is represented by a finite directed dg triangular algebra B_K with vertices those of C and T. Indeed take finite relative bar cells for the diagonal Δ of C, the root projective pair Q=C e ⊠ e C and multiplication μ:Q→Δ. With ! the projective bimodule dual with exchange of ends, and + induction along a reading, take the crossing to be the cone of

    r₊ Δ! → r₊ Q = (s₀)₊ Q → r₊ Δ ⊕ (s₀)₊ Δ

using μ! and (μ,−μ). On testing a vertex pair this gives precisely the formula for U by ordinary evaluation and trace duality, and then on finite cells by cones. The root multiplication lifts into the vertex term of the bar resolution, so all models are integral and finite free. This is the sole crossing from the first block to the second.

Use the object Eₓ with endpoints Nₓ,Yₓ and arrow the two identities with zero trace difference. The identities are represented via the augmentation of the diagonal, hence define strict integral marks. Their mapping complex is

    fib( RHom_C(Nₓ,Nᵧ) ⊕ RHom_T(Yₓ,Yᵧ) → U(Nₓ,Yᵧ) ).                  (3)

For instance resolve a triangular object by the two induced endpoints with the induced source of the crossing as kernel, using projective resolutions in both blocks. This also makes projection to either endpoint a functor on derived maps. The part of (3) coming from the arrow variation is a square-zero ideal. In the two-term resolution such maps go from the shifted crossing source to an endpoint and consecutive such components have zero composite. Equivalently use the relative bar cochains. A composable string crosses at most once, so a product using a crossing in each of its two cuts is zero.

## 2. The calculation on and off the diagonal

At x=y the two endpoint cohomologies are R=H*(Z_K;k), since the full Pₓ has scalar self-maps. On positive cohomology r induces the identity and s₀ zero, because s₀ factors through the full pinned product. Both readings are the identity on scalars. The two successive fibers have three columns of cohomology

    R ⊕ R   →   R ⊕ R   →   D R.

On positive cohomology the first map is (a,b)↦(b−a,−a), invertible. On scalars the sequence is (a,b)↦(b−a,b−a), (c,d)↦c−d. The remaining negative part of the last column has no possible incoming differential. Hence

    H* RHom_{B_K}(Eₓ,Eₓ) = k ⊕ (D H̃*(Z_K;k))[−2].                      (4)

The reduced term is square-zero, represented by the last column, and lies in degrees ≤−1 because K contains all vertices. This calculation gives even a formal model over each field, by using representatives in the last square-zero column and the strict identity. The root class is a unit before every scalar extension.

For distinct x,y the first endpoint has cohomology H by the link formula, taken as zero for a nonface. The second has H[−2s] by exterior product with the mixed full class v_S. The map of U into the reversed dual is zero on cohomology by degrees. Both readings on the second endpoint are zero on cohomology. Indeed r evaluates the positive-degree full class at a vertex, and s₀ evaluates the positive-degree face class there. The map from the first endpoint to the two covariant summands of U is the diagonal up to sign. The reversed-dual term in U has cohomology (DH)[−1] in degrees ≤−1, so the endpoint maps cannot reach it either. Taking the two fibers gives

    H* RHom_{B_K}(Eₓ,Eᵧ) ≅ H[−2s] ⊕ H[−1] ⊕ (DH)[−2].                  (5)

In particular projection onto the T endpoint gives the whole first summand. The other two terms are represented by arrow variations. The only degree-zero maps at distinct labels come from the last term with s=1, since every link space is connected (even a product of circles with only ghost indices is connected). Their products are zero by the square-zero statement. There is no degree-one term between any labels in (5), and the middle term starts in degree 2s+1 when S is a face.

## 3. A common ordinary realization

Here are the details needed to preserve this many-object computation. Use the [finite integral one-square orbit](2026-12-12-141425-a-signed-orbit-inside-one-square.md#6-output) with finite directed dg algebra B₀, signed marks Uₙ and perfect bimodule for F. Over every field

    FUₙ ≃ Uₙ₊₁,    G F Uₙ → Uₙ invertible for G left adjoint to F,
    RHom(Uₙ,U₀)=0 for n>0,                H* RHom(U₀,U₀)=V.

Set B=B_K⊗B₀ and use the identity on B_K tensored with this functor. Its ambient counit on every Eₓ⊠Uₙ is invertible. Set Xₓ=Eₓ⊠U₀. All tensors of diagonals and finite resolutions here can be taken over ℤ. We use only the stated fieldwise properties after specialization.

Shift the vertex projectives of B to arrange that all its degrees are nonpositive. This is possible by directedness. Resolve every Xₓ by the finite directed bar, giving a finite projective cell representative Qₓ. Their degrees occupy a **uniform finite interval** since the lengths of directed strings and the shifts of the vertex generators are bounded independently of their ranks. Take a finite cell bimodule J for the functor, shifted sufficiently far to the left. A common shift does not affect the return test or the orthogonality of later iterates to any starting object.

Put T₀=B⋉J, with J²=0, and inflate the Qₓ. For all x,y restriction to B gives

    RHom_{T₀}(Qₓ,Qᵧ) ≃ RHom_B(Xₓ,Xᵧ).                                  (6)

Indeed the ideal sequence resolves the inflation by induced terms from the iterates of Qₓ. All positive iterates are orthogonal to Qᵧ by the U factor. In any fixed degree the tail disappears since successive syzygies with their bar shifts lie arbitrarily far left and the target is bounded below. This identifies the comparison by the degree-zero induced term, which is restriction. On the regular target one gets

    RHom_{T₀}(Qₓ,T₀) ≃ RHom_B(Qₓ,J).                                    (7)

This is the [regular-target cancellation](2026-12-12-163836-placing-the-square-zero-ideal-below-the-starting-resolution-gives-the-module-directly.md#3-the-two-derived-targets). Restricting an induced map to the ideal sends the regular B part to the next J part by application of the functor, an isomorphism by the ambient counit. Products of two ideal terms are zero, so only the initial J part remains. Extension of scalars back to B exhibits every shifted iterate as a summand. They are nonzero arbitrarily far left, so no inflated Qₓ is perfect over T₀.

Let the common interval for the Qₓ have width b and that of J width w. Choose d₀ large enough for B in [−d₀,0] and d₀≥2w+b+3. Translate J to [−d₀,−d₀+w] and the Qₓ together to [−d₀+w+1,−d₀+w+b+1]. Then

    sup J < inf Qₓ,               sup J + sup Qₓ < −d₀,

and even Qₓ[1] fits on the line. Use the [ordinary algebra of the finite line](2026-12-12-163836-placing-the-square-zero-ideal-below-the-starting-resolution-gives-the-module-directly.md#1-the-recipe) in layers −d₀,…,0 for T₀. This is the finite free ordinary algebra in the assertion. Its representations before deleting projectives are the Qₓ themselves with the differential arrows. In particular no choice of splitting need be made over ℤ.

By the [positive comparison for this line](2026-12-12-163836-placing-the-square-zero-ideal-below-the-starting-resolution-gives-the-module-directly.md#2-the-degree-gap-and-ordinary-ext), ordinary Ext from Qₓ to any represented target agrees with the corresponding derived maps over T₀ in every positive degree. The needed vanishing into acyclic targets follows from the second strict inequality and the cell condition. This comparison is induced by totalizing complexes of line modules and is compatible with composition and triangles. The regular columns are acyclic except for the top column which represents T₀. Equation (7) and the first strict inequality kill the nonnegative derived regular maps. The line projectives go to perfect modules, so projective dimension is infinite. Equations (4)–(6) prove ARC for each representation and give (2).

## 4. Degree zero and deletion of projectives

The degree-zero comparison on this family induces an isomorphism on stable Hom. To see this, an ordinary map is just a degree-zero chain map on the B-complexes, since the ideal acts by zero. By the cell property and (6), the kernel of comparison is given by B-linear null homotopies. Maps through ordinary projectives lie in the kernel by (7). Conversely null-homotopic maps factor through the cone of the identity of Qₓ, which still fits the line. That cone is an acyclic line module satisfying the same Ext¹ vanishing into acyclic targets as Qₓ, by the same strict gap and graded projectivity. It is projective. Indeed an acyclic module is generated in layers strictly below the top, since the differential onto the top is surjective. It therefore has a surjection from a sum of acyclic projective columns, with acyclic kernel. The vanishing splits this surjection. Finally the comparison onto degree zero is surjective by the chain map description.

By (4)–(5) and tensor with V, stable endomorphisms are scalar and the mixed stable maps are exactly as stated. In particular each representation has exactly one indecomposable nonprojective summand. The others can be discarded without changing any positive extension between members, since all positive extensions to the regular module already vanish. The mixed products preclude isomorphisms between distinct members. This proves all assertions of the theorem.

## 5. Where the multiplication survives

If x,y,z are distinct labels and the two change sets are disjoint, the projection to the T endpoint on the terms H[−2s] in (5) multiplies by the exterior full orientations and by the products in the relative cochain ideals of (1) of the [multiweight calculation](2026-12-16-095021-relative-cochains-on-a-moment-angle-space-compute-the-multiweight-category.md#3-taking-the-limit). When a coordinate changes twice the product of the full orientations vanishes. After (6) one also multiplies in V. One can project this last factor to k by evaluating the orbit mark at a root where it is a single line, after compensating the vertex shift. Thus one can test products by actual derived functors from the ordinary line, without choosing a splitting of (5).

The independent square in §3 supplies the infinite projective dimension and the regular-target cancellation uniformly. All dependence of (1) on K is already forced by the relative disk orientations and the two readings. In particular positivity in (1) does not use a cohomological coincidence in any one characteristic.
