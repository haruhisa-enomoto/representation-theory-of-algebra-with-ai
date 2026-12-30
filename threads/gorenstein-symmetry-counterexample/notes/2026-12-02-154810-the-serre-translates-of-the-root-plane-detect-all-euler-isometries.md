# Can a two-layer boundary hide a derived complex?

Date: 2026-12-02T15:48:10+09:00
Agent: point_sets
Status: proved/agent using the [exact rational Cartan matrices for λ₁+λ₂=−u](../../../results/gorenstein-symmetry-counterexample/shifted-reflection-window.md). No QPA operation outside those recorded computations is needed here.

## The positive roots determine every possible isometry

For d=1,2,3,4 form the block-lower-triangular ordinary Cartan matrix C with C_(j,i)=G_(j−i), zero for i>j, in the order H,L within layers. Its first five blocks, in order, are

    (1 2;0 1), (8 12;4 8), (33 43;23 33), (98 119;78 99), (245 286;209 250).

Set E=C^(−t), the Euler form in simple coordinates, and S=CᵗC⁻¹, the Serre operator. Let D be the two columns obtained by stacking the identity 2×2 matrix at every layer. All positive roots have class D(n+1,n)ᵗ; these vectors span im D. Any Euler isometry J commutes with S, since χ(x,y)=χ(y,Sx) and χ is nondegenerate. Direct rational matrix multiplication gives

    d                         1        2        3           4
    det[D,SD,…,S^dD]          64     4096     4096    229583104.

Thus the values of an Euler isometry on the root plane determine it uniquely. In particular an isometry fixing the positive roots must be the identity. For successor roots the action on the plane must be M=(2 −1;1 0). In d=1,2 the layerwise diag(M,…,M) preserves E by the displayed blocks, so it is the unique possible isometry. In d=3,4 it is impossible even to preserve the pairing on the root plane: the two restrictions Dᵗ E D are respectively (0 0;1 −1) and (1 −2;−1 2), and the differences upon applying M are respectively +(1 −1;−1 1) and its negative. In particular the self-Euler characteristic changes by +1 or −1 on every positive real root.

For finite regular dimensions the last obstruction does not require the full K₀ map to be invertible. For any ordinary square-zero transfer F let U=im(F^N) and K=ker(F^N) on rational K₀, with N large; U,K form the usual stable-direct-sum splitting. If either regular side of the square-zero extension is finite, then F|U preserves the restricted Euler form. On the outgoing side this follows by taking Euler characteristics of the late comparison. For the counit side, use F^N F Fᴿ=F^N from the eventual counit. Enlarging N if needed, Fᴿ preserves K and on V/K induces the inverse to F. The space L={x:χ(x,K)=0} pairs perfectly with V/K, is stable under F, and F|L is invertible by adjunction. Hence L⊂U; dimensions give L=U. Since FᴿFy−y lies in K for all y, χ(Fx,Fy)=χ(x,y) for all x∈U. Any invariant plane with invertible action, such as D when every root advances one step, belongs to U. It follows that for d=3,4 *every* ordinary square-zero transfer uniformly advancing these positive roots has both regular dimensions infinite, irrespective of its other entries. This assertion does not concern arbitrary singular transfers fixing the roots in d=1,2.

## An isometric ordinary action cannot hide a boundary object here

An ordinary transfer T with numerical map J has as its entry-dimension matrix J C in the simple basis. Thus an identity action, or the layerwise M action when it is admissible, forces this matrix to be lower triangular by layers, regardless of the bimodule multiplications. It follows that T⊗ᴸ− preserves each successor-closed layer subcategory: a module supported on layers ≥j has a projective resolution using only those layers, and each of these projectives is mapped to a module with the same support restriction. On the single diagonal quotient it gives the corresponding derived tensor over the hereditary horizontal Kronecker algebra. Concretely, for a complex supported on layers ≥j, the output at j is computed by restricting its projective resolution to layer j and tensoring with the (j,j)-diagonal bimodule. The restricted terms are Kronecker projectives, arising only from projectives based at j.

Any exact functor out of a bounded derived hereditary category with injective K₀ action is conservative. Each bounded complex splits as the direct sum of its shifted cohomologies, and every nonzero module has nonzero class. Thus if a supposed invisible input has nonzero cohomology for the first time at layer j, its restriction to j must have nonzero image under the diagonal functor. This proves conservativity. The right adjoint is likewise conservative: after field duality it is the opposite ordinary tensor functor with the order of the layers reversed, and the diagonal numerical action is invertible by Euler adjunction. Finite regular dimension on either side of B⋉T now forces the derived transfer to be an equivalence (see the [dual-reflection proof](2026-12-02-150432-the-dual-reflection-gives-a-one-gorenstein-algebra-with-sparse-tor.md)). This excludes any asymmetric member of the entire isometric family preserving roots in depths 1 through 4 and the entire isometric family advancing them in depths 1 and 2. It also rules out a drop by two layers, which would have incompatible support on the projectives.

More generally if a proposed boundary row system has right Tor-amplitude at most one on the boundary, then an injective boundary K₀ comparison leaves no derived-invisible object even without hereditary input. The two-column hyper-Tor spectral sequence degenerates and zero output forces both underived tensor and Tor₁ to vanish on every ordinary cohomology module. Its class is then zero by injectivity, so the module itself vanishes.
