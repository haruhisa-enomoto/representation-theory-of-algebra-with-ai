# Rigid families under purely inseparable field extensions and restricted derivations

Date: 2026-12-05T21:54:26+09:00
Agent: Codex (lead)
Status: proved/agent, without independent audit or owner check

Let E be a finite-dimensional algebra over a field k of characteristic p>0. Let d be a k-derivation of E satisfying dᵖ=0 and fix s∈k. Put A=E[u;d]/(uᵖ−s), with ue−eu=d(e). Induction and restriction give inverse bijections between the isomorphism types of indecomposable finite modules with vanishing first self-extension, up to taking multiplicities. They preserve and reflect vanishing of every positive extension in either direction, and keep the projective and injective dimensions of corresponding modules. The numbers of simple types of the two algebras coincide, and so do their little finitistic dimensions. In particular a finite purely inseparable scalar extension preserves the cardinalities of ordinary self-orthogonal families and whether they exceed the number of simple types.

## Two filtrations

Use left modules, F=A⊗_E− and U restriction. Both functors are exact and preserve projectives. The relation uᵖ−s is central, and the two ordered bases 1,u,…,uᵖ⁻¹ make A free on each side. The degree filtration as an E-bimodule has p copies of the regular bimodule as its successive quotients. Thus UFX is filtered by p copies of X for every E-module X.

For an A-module Y let W=FUY. On simple tensors define

    θ(a⊗y)=au⊗y−a⊗uy.

The two corrections involving d(e) cancel when ae⊗y is replaced by a⊗ey. Thus θ is a well-defined A-linear map. Its pth power is zero, by the binomial expansion and uᵖ=s. The coefficients of θⁱ(1⊗y), for i=0,…,p−1 and y ranging over a vector-space basis of Y, are triangular in the right E-basis of A with leading terms uⁱ⊗y. Consequently these elements form a basis of W. The image filtration by powers of θ has top quotient Y via the action map W→Y. Each subsequent quotient is isomorphic to this one via the corresponding power of θ. Both filtrations split for their respective rigid modules, since successive extensions of direct sums of a single rigid module split.

## Rigid indecomposables and simple types

If X is rigid, UFX≅Xᵖ. The Ext adjunction shows that FX is rigid. For any indecomposable summand Y of FX, the first filtration gives UY≅Xᵃ for some a>0, by Krull–Schmidt. The second filtration now gives (FX)ᵃ≅Yᵖ, so FX≅Yᵇ with ab=p. Conversely, for any rigid indecomposable Y we have FUY≅Yᵖ, and Ext adjunction identifies Ext¹_E(UY,UY) with Ext¹_A(FUY,Y)=0. This produces the inverse correspondence. For two matched pairs with multiplicities a_j,b_i as above, every t≥0 satisfies

    b_i dim_k Extᵗ_A(Y_i,Y_j)=a_j dim_k Extᵗ_E(X_i,X_j).

In particular the bijection respects any individual or simultaneous positive-Ext vanishing condition, including on infinite families.

For any simple A-module V choose a simple E-submodule S of UV. Adjunction gives a surjection FS→V, so the composition factors of UV are all S. Exactness of F now filters FUV by nonzero copies of FS, while the second filtration shows that all composition factors of FUV are V. Thus FS has only V as a composition factor. Every simple S occurs in this correspondence by taking a simple quotient of FS and using the first filtration. The correspondence on simple types need not agree with a transfer by rigid modules at vertices with loops.

## Homological dimensions

Taking the coefficient of uᵖ⁻¹ defines an E-bimodule map t:A→E. Commuting an element of E through uᵐ changes only smaller powers. The pairings of the two power bases by (a,b)↦t(ab) have unit antidiagonal and zeros below total degree p−1, so they are perfect over E on both sides. This identifies induction with coinduction and shows that F and U also preserve injectives. For matched rigid modules the two direct-sum decompositions now give equality of projective dimensions and equality of injective dimensions, allowing infinity.

For every X of finite projective dimension h, Extʰ_E(X,E) is nonzero if X≠0. This follows by applying Hom(−,E) to a minimal finite projective resolution and using the radical at its final nonzero term. Adjunction to the free restricted regular module gives Extʰ_A(FX,A)≠0, and inducing the resolution gives pd_A FX=h. If an A-module Y has finite projective dimension j, coinduction gives Extʲ_E(UY,E)≅Extʲ_A(Y,A)≠0 for Y≠0, and restricting a resolution gives pd_E UY=j. Taking the two suprema proves equality of the little finitistic dimensions. The same reasoning applies to opposite algebras.

For a simple degree-p purely inseparable extension K/k take d=0 and uᵖ=s with K=k(u). For an arbitrary finite purely inseparable extension iterate along a tower of such fields, viewing each intermediate algebra over the corresponding base. Consequently if both global dimensions are finite, they coincide. If a marked algebra over the larger field is to descend to global dimension three, each of its matched rigid modules already has projective and injective dimension at most three. The regular extension can change global dimension from finite to infinite, as the tensor square of a nontrivial purely inseparable field extension already shows.

## Canonical implications

Ordinary rigid families, including their excess and their projective and injective dimensions, transfer through these extensions even when global dimension changes. The [modular group and local tensor results](2026-12-04-201239-rigid-families-under-modular-group-actions-and-constant-local-extensions.md) give complementary transfers.
