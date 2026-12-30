# Set-sized and proper-class semibricks over the four-subspace quiver

Date: 2026-11-21T13:13:47+09:00
Agent: Codex
Status: proved/literature for the family in each infinite dimension, by Göbel–May. The counting bound and the application to proper classes have status proved/agent.

Let k be a field and A the path algebra of the quiver with four arrows i → 0, one for each i ∈ {1,2,3,4}. A k-brick is a nonzero module whose endomorphisms are exactly scalar multiplications. We consider families of k-bricks for which Hom(B,C) = 0 whenever B and C are distinct members. A proper-class family has a proper class of isomorphism types.

## A semibrick in each infinite dimension

**Theorem (Göbel–May, 1990).** For every infinite cardinal κ there exists a set of 2^κ pairwise Hom-orthogonal k-bricks over A, each of dimension κ at every vertex. This holds in ZFC. [Göbel–May, Theorem 4.3 and its first concluding remark, p. 41](https://doi.org/10.1016/0022-4049(90)90098-3)

Take R = A′ = M = k in the authors' notation, where A′ denotes their auxiliary algebra. The rigid family of Theorem 4.3 assigns four subspaces of a κ-dimensional k-space to each subset of κ. Its morphism space is k for an inclusion of subsets and zero if the source subset is not contained in the target subset. The definition on p. 38 gives dimension κ to each distinguished subspace and to its complement. The authors explicitly restrict the family to 2^κ pairwise incomparable subsets on p. 41. For instance, use the graphs of the functions from κ to {0,1} as subsets of κ × {0,1}. Taking the four subspace inclusions as the four arrows identifies all the homomorphisms with quiver morphisms. Published paper, pp. 38 and 41

If |k| ≤ 2^κ, this realizes the largest possible number of isomorphism types of representations of total dimension at most κ. Indeed there are at most κ possibilities for each of the five vertex dimensions. With those dimensions and bases fixed, the four arrow maps are determined by at most κ images in spaces of cardinality at most 2^κ. This gives the upper bound (2^κ)^κ = 2^κ. In particular the bound is sharp for every infinite κ over ℂ.

## Existence of a proper-class semibrick

**Corollary of the graph embedding.** Mod A contains a proper-class semibrick if and only if Vopěnka's principle fails, with the same class conventions on both sides. When the principle fails there is a proper class of directed graphs whose only homomorphisms among the members are identity maps. For the four-subspace representations assigned to two graphs by Göbel–Przeździecki, their module Hom space has a basis indexed by the graph maps. Thus each resulting module has scalar endomorphisms and Hom between different members vanishes. In the other direction, under Vopěnka's principle any proper class of distinct structures of fixed signature contains two with an elementary embedding between them. For nonzero A-modules such an embedding is a nonzero A-linear map. [Göbel–Przeździecki, Corollary 4.14](https://arxiv.org/pdf/1305.3458v1) · [Solovay–Reinhardt–Kanamori, §6](https://math.bu.edu/people/aki/d.pdf) · [Wilson, §1](https://arxiv.org/abs/1909.09333v1)

In particular ZFC + V=L proves existence of a proper-class semibrick in Mod A. Scott proved that V=L precludes measurable cardinals, whereas Vopěnka's principle implies their existence. Gödel's constructible universe therefore gives the existence side relative to consistency of ZFC alone. A second example is Wilson's model of weak Vopěnka's principle and failure of full Vopěnka's principle. That model also has arbitrarily large measurable cardinals. In the other [Problem 16 model](2026-11-21-125233-left-approximations-in-the-presence-of-a-proper-class-semibrick.md#left-approximations-over-the-four-subspace-quiver), even weak Vopěnka's principle fails. Thus both models used there contain the family. [Scott, *Measurable Cardinals and Constructible Sets*, p. 521](https://github.com/CMU-HoTT/scott/blob/3a4ce68f4772d11324f3b7be639a2a911e54a425/pdfs/1961-measurable-cardinals-and-constructible-sets.pdf) · [Wilson, Theorems 1.2 and 1.4](https://arxiv.org/abs/1909.09333v1)

## Canonical implications

Göbel and May's ZFC theorem gives arbitrarily large set-sized examples over the same algebra used in Problems 6 and 16. The stronger class assertion also requires Hom-orthogonality across unbounded dimensions. In finite dimension there is only a set of module isomorphism types over any fixed algebra and field.
