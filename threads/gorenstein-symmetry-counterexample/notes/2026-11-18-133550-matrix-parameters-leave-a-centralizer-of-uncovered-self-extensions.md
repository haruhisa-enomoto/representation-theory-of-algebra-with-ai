# Matrix parameters leave a centralizer of uncovered self-extensions

Date: 2026-11-18T13:35:50+09:00
Agent: Codex /root
Status: proved/agent, without independent mathematical audit or owner check.

The [quartic rows](2026-11-18-133307-the-quartic-row-covers-every-old-extension-and-the-matrix-derivation-forces-a-self-extension.md) miss the self-extension translating s by z. A matrix parameter can make this individual translation inner in positive characteristic. The construction always has at least the dimension of the centralizer of that parameter in uncovered self-extensions. This applies over any field to the stated module and syzygy conditions.

## An arbitrary parameter matrix

Let M be a right module for the old word quiver, with earliest nonzero space M_i=k a, i+1<4, a s=0 and a z≠0. These conditions hold for the eight- and sixteen-dimensional quartic rows over ℚ. The word relations include sx+xs=d₀x on the exterior generators, s²=z²=sz+zs=0, and z anticommutes with every exterior generator. Let V be a nonzero finite-dimensional vector space and T an arbitrary endomorphism. On the vector spaces M_j⊗V, let each exterior generator act on the first factor and put

    (u⊗v)s = (u s)⊗v + (u z)⊗T v.

The anticommutators show this gives an ordinary right module B(T). Its earliest generators satisfy the independent linear first relations

    (a⊗v)s − (a⊗T v)z = 0.

They are minimal in degree one because the generator space is its entire earliest component, and their s coefficients are independent.

For each S∈End(V), use T+εS in the same formulas over k[ε]/(ε²). Specialization gives a self-extension of B(T). On the displayed first relations its extension cochain has values (a z)⊗Sv, up to a simultaneous sign. A coboundary on those relations comes from changing the lifts of the earliest generators by (a⊗Lv) for some L∈End(V); its coefficient on a z is TL−LT. Independently of what happens at later vertices, these restrictions therefore distinguish the quotient

    End(V) / [T,End(V)].

If the approximating old modules have first syzygies supported at four, the value on these relations of every old first-extension pullback is zero. Thus the corresponding self-comparison misses at least dim ker([T,−]) independent classes. It is positive since the identity commutes with T. This proves infinite right regular injective dimension for every such matrix enlargement of either quartic row in the characteristic-zero coupled construction, by the [ordinary lowering test](2026-11-18-131024-death-of-the-intermediate-simple-preserves-the-entire-right-lowering-sequence.md).

## Absorbing the scalar translation

In characteristic p, take V=k[t]/(tᵖ) and let T be multiplication by t. Differentiation H=d/dt is a well-defined k-linear operator on V and HT−TH=I. Acting by H on each V factor gives a change of basis trivializing the self-extension from T+εI. Nevertheless every map commuting with T is multiplication by its value at 1, so the centralizer has dimension p. The p-dimensional lower bound above still applies to the original first-extension comparison when the old syzygies are terminal. This modular calculation concerns that comparison; the ordinary lowering theorem used for global injective dimension in this campaign has characteristic-zero hypotheses.

## Canonical implications

Finite matrix parameters, including nondiagonalizable and modular parameters, cannot make the early self-comparison onto for this family. In characteristic zero the obstruction persists for every matrix size and every field extension, and in characteristic p removing the scalar class alone still leaves the centralizer quotient.
