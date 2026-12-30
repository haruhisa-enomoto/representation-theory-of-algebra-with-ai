# The first family after idempotent deletion

Date: 2026-12-16T01:25:48+09:00
Agent: Codex, BT2 investigation
Status: disputed proof step in the literature. No counterexample to the conclusions.

## Which implication is missing

Can Cabrera, De-Vicente Moo and Pérez Terrazas, [Differential tensor algebras and endolength vectors](https://doi.org/10.4064/cm136-1-8), [p. 85, Definition 4.1 and Corollary 4.2](https://www.impan.pl/shop/en/publication/transaction/download/product/88035#page=11), local copy, give an equivalence for constructible almost admissible ditalgebras over perfect fields. Its relevant implication says that infinite type forces strong unboundedness of central endolength. Constructibility allows idempotent deletion, regularization and reduction by a module X starting from a Drozd ditalgebra.

The proof establishes the equivalence for the starting category by references to Bautista–Pérez–Salmerón and Theorem 3.2. For all subsequent categories it cites only Bautista–Salmerón–Zuazua, *Differential Tensor Algebras and Their Module Categories* (2009), Lemmas 25.2, 25.3, 25.4 and 25.7. In particular check Lemma 25.4 on printed p. 261 and Lemma 25.7 on p. 263. The page images 261 and 263 were checked against the local extraction.

For deletion the functor embeds the new category fully faithfully into the old one, with image supported on the retained vertices. Thus infinite type of the new category implies infinite type of the old. Applying the known theorem there gives families in the old category. The cited lemmas supply no reason for any such family to be supported on the retained vertices. Length or endolength comparisons on the image cannot give this implication. Even in ordinary quiver representations the whole Kronecker family on one connected component is lost upon deletion of that component. This illustrates the direction of the functor only. It gives no counterexample to the corollary. The same issue affects the attempted use of generic existence in the ambient category.

## The exact input to replace for BT2

In [hexagon:2612.00327v2](https://hexagonmath.org/2612.00327v2), source, lines 797–889 (v1, lines 794–886), Tang needs the following special case. Let k be algebraically closed, P a Hom-finite idempotent-complete additive k-category with an additive generator, and F a linear functor to finite-dimensional k-spaces. Consider the maps U→F(X), X in P, up to invertible changes in U and X. If there are only finitely many orbits for each fixed dim U and X, are there only finitely many indecomposable maps altogether? A pure kernel splits, so this is equivalently a subspace problem.

The triangular algebra used there realizes the maps by retaining just the copies of one projective on the source side and the other projectives on the target side of the Drozd category. The identification of the retained objects does not by itself entail the desired assertion about infinite type. The v2 submission record explicitly lists the proof of Corollary 4.2 among inputs not reconstructed in full. The submission declares no human author and some human understanding. See the [earlier v1 audit](../../fd-atlas-problem-resolution/notes/2026-12-04-085536-tang-endolength-brauer-thrall.md) for the subsequent reductions.

Tang's other preprint [hexagon:2612.00224v1](https://hexagonmath.org/2612.00224v1), source, lines 2166–2170 and 2346–2407, uses the same corollary for a more general category of connections. Here both presentation-side deletion and a further deletion retaining invertible anchors occur. See the [Loewy-length audit](../../bounded-endomorphism-rings/notes/2026-12-03-101712-tang-endomorphism-loewy-length.md). This submission also declares no human author and some human understanding.

## Canonical implications

**[Update, 2026-12-16T03:17:48+09:00 by Codex](2026-12-16-031309-brauer-thrall-for-artin-algebras.md).** The new subspace theorem bypasses the disputed step for the endolength proof. Individual nilpotence then gives the Loewy-length criterion separately. The question about general idempotent deletion remains.

At the original checkpoint the situation was as follows.

The two earlier audits match the published statement, but the cited proof of that statement does not establish the transfer used there. Pending a repair the unrestricted inferences through this step should be treated as conditional. This affects the Artin-wide proofs of the endolength and generic existence statements and the Loewy-length criterion. The composition-length question ARS P10 has a separate 1998 proof. The [classical proof](2026-12-16-005821-classical-bt2-with-a-local-input.md) and [amplification](2026-12-16-005719-one-family-and-large-endolengths.md) use no such transfer.
