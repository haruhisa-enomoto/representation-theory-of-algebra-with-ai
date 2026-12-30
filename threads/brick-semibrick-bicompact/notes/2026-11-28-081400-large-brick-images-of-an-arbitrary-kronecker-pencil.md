# Large brick images of an arbitrary Kronecker pencil

Date: 2026-11-28T08:14:00+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Let b,c:Y→Z be two maps of finite A-modules over k. Take the normal rank r to be the rank of b+tc over k(t), and assume r>0. For a finite two-arrow representation X=(V,W;α,β) write

    J(X) = im(b⊗α+c⊗β : Y⊗V→Z⊗W).

For a projective parameter p=[s:t] write C_p=im(sb+tc), and let h be the dimension of Hom(C_p,C_z) at two independent general geometric parameters. A geometric parameter has residue field in an algebraic closure of k.

**Theorem.** Over algebraically closed k, if any J(X) is a brick of dimension greater than r³, then h=0. In particular two general scalar members of this very pencil have nonzero images of the same dimension vector and zero Hom in both directions. Over this field, A is E-infinite if and only if some pencil has such a brick output. Equivalently one may test whether J(Pₙ) is a brick at the single index n=max(2,r²), allowing the choice of pencil.

Over every k, a pencil with h=0 implies that A is E-infinite. If h>0, the endolength of every brick J(X) is at most r³. Here endolength is dimension over the brick's division endomorphism ring.

## The two bundles of a pencil

The map O(−1)⊗Y→O⊗Z on P¹ has a sheaf image E and a saturation F inside the target. Both have rank r and inherit the A-action. Their underlying splitting degrees lie in [−1,0]. Indeed E is generated after twisting by 1 and is a subsheaf of a trivial bundle. F is again a subsheaf of a trivial bundle, and F(1) is generated over a nonempty open by the sections coming from E(1). A negative-degree quotient line would contradict even this generic generation. The [bundle description of exact Kronecker functors](2026-11-28-080954-exact-functors-on-kronecker-subcategories-and-bundles-on-the-line.md) supplies exact finite functors G_E and G_F on the whole source and a natural transformation between them from E→F.

For every n≥r there are natural identifications, on the respective full additive tails,

    J(Pₙ) = G_E(Pₙ),                J(Iₙ) = G_F(Iₙ).

On every regular module J is the image of G_E→G_F. Thus the two exact functors agree on all tubes away from the rank-drop locus. Over a bad point the local elementary divisors of E⊂F describe how much of each jet is lost.

To prove the first identification, use Pₙ=(R_(n−1),R_n;s,t), with R the binary polynomial ring. Its image is the image of global sections of the original bundle map twisted by n, inside H⁰(E(n)). Write E≅O(−1)ᵈ⊕O^(r−d) after forgetting A. The kernel of O(−1)⊗Y→E splits as a sum of O(−1−a_i) with a_i≥0, since it embeds in a sum of O(−1). Its rank and degree give Σa_i=r−d. For n≥r its twist by n has zero first cohomology. Thus the sections surject onto H⁰(E(n)), and both identifications of maps are multiplication by the binary forms. In every degree n≥0, including before stabilization, dim J(Pₙ)≤r(n+1). For the transpose pencil the analogous sheaf image is Fᵛ(−1). Indeed the surjection onto E is locally split on vector bundles, F is a subbundle of the target and E→F is generically an isomorphism. Dualizing the factorization identifies the image as stated. Exchange the vertices and take vector-space duals to obtain the formula and dimension estimate on Iₙ. The universal cutoff r cannot be lowered: for the underlying pencil I_r, the map O(−1)^(r+1)→O^r has kernel O(−r−1), so surjectivity on sections fails at r−1.

On the subscheme of length e at a regular parameter, the original surjection to E remains onto and the subbundle inclusion from F stays injective. In a local trivialization the scalar variable acts by its Jordan block, so the image is the indicated image on the jet. At a closed point with uniformizer π and residue field k′ the local inclusion is diagonal on vector lattices with entries π^(a_j), j=1,…,r. On the length-e jet the resulting summands have lengths max(0,e−a_j) over the local principal ring. If the resulting A-module is a brick, the commuting nilpotent π acts as zero. It is then a vector space of dimension at most r over k′, whose scalar action belongs to its endomorphism division ring. In particular its endolength is at most r. Over algebraically closed k this also bounds its ordinary dimension.

## The cubic bound and the test at one input

Over algebraically closed k let h>0. The independent-fibre Hom dimension of both bundles is h, as E and F agree away from finitely many points. By the bound for exact functors with splitting degrees in [−1,0], each brick on a stabilized tail has dimension at most r³/h. For n<r each image has dimension at most r(n+1)≤r², and the regular estimate applies to all other indecomposables. Additivity proves the size bound for every brick output. Transposition interchanges the variables in the independent-fibre Hom test and leaves its generic value the same.

For the test at n=max(2,r²) the section argument is slightly more precise than a size comparison. Write E≅O(−1)ᵈ⊕O^(r−d) as above. For general p the bundle of A-maps from C_p to E has rank h and degree at least −rd. Consequently there is a nonzero map C_p→H⁰(E(n)) for n≥⌊rd/h⌋. Evaluation back to C_p is onto for n≥1 and its source has dimension r(n+1)−d>r for n≥2. Their composite in the larger module excludes a brick at the indicated index. Conversely if A is E-infinite, the [two maps from a full preprojective copy](2026-11-28-073732-kronecker-functors-as-images-of-two-ordinary-maps.md) give one fixed pencil which is fully faithful on every positive preprojective. Its brick dimensions grow without bound, by the two-extension construction or the section formula. If h=0 two suitable scalar images themselves give the [equal-class criterion](2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md).

## The ground field and endolength

Suppose first that k is infinite. Nonempty opens in the affine plane over k have dense k-points. Generic rank conditions defining the scalar images and their Hom dimensions are defined over k by ordinary module-map equations. The common composition class can be fixed using the ranks of the primitive projective evaluations on the images. Thus h=0 immediately gives a nonzero equal-class zero-Hom pair over k. For a finite field of size Q choose a nonzero polynomial g(s,t) on the affine plane whose nonvanishing implies all these good geometric conditions. For every sufficiently large d there are α,β∈𝔽_(Q^d) such that g(α^(Q^i),β^(Q^j))≠0 for every 0≤i,j<d. Indeed there are at most d²(deg g)Q^d excluded ordered pairs, by the polynomial zero bound and bijectivity of each Frobenius power. Restrict the two scalar image modules from this field to k. They have the same composition class by projective evaluations and dimension under restriction. After scalar extension to an algebraic closure they split into the indicated conjugate summands, all the cross Hom spaces being zero. Hence h=0 forces E-infinitude over finite fields as well.

For completeness, when h>0 the endolength bound on a transjective brick over k does not assume it stays a brick after extension. The linear spaces of endomorphisms do commute with extension. For n≥r² use the section formula over the algebraic closure and evaluate at n distinct general points x_i. Evaluation H⁰(E(n))→⊕ C_(x_i) is epic since all its splitting degrees are at least n−1. For each i, maps back into the section module have dimension at least h(n+1)−rd, by the degree inequality above and the Euler characteristic on the line. Their direct sum injects into End(J(Pₙ)) by precomposition. In particular its dimension over k is at least n for n≥r². The same holds on the other tail by transposition. If r≥2, division by this endomorphism dimension bounds a brick's endolength by r(n+1)/n≤2r≤r³. For smaller n the ordinary dimension is already at most r³. If r=1 the two bundles are line bundles; their A-action is a character since the global endomorphisms of a line bundle are k. A nonzero transjective brick on a stabilized tail must then have dimension one, and the early terms have dimension at most one. The closed-point calculation treated the regulars.

## Canonical implications

The same bound applies to two finite-rank maps between arbitrary modules, by dividing out their common kernel and restricting to the sum of their images. In particular, a brick whose length over k exceeds the cube of their normal rank forces a finite equal-class zero-Hom pair over algebraically closed k, even if the image functor is not exact. The unsettled part of Démonet is to force such a pencil or another finite witness from the existence of infinitely many finite bricks.
