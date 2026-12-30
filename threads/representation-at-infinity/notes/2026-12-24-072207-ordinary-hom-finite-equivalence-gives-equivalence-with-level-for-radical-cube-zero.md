# Ordinary equivalence gives equivalence with level in a Hom-finite case

Date: 2026-12-24T07:22:07+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A and C be finite-dimensional algebras over k, with A/rad A
separable and (rad A)³=0. Assume that the ordinary singularity
category T_A of finite left modules is Hom-finite. There is
**no** radical bound on C.

**Corollary.** Every ordinary k-linear triangle equivalence
T_A→T_C has the same action on isomorphism classes as an enhanced
equivalence, given by tensor with a finite C-A-bimodule projective
on each side and a shift. If C/rad C is also separable, A and C
are singularly equivalent of Morita type with level. The bimodule
giving the indicated action up to shift can be used in the pair.
The opposite singularity categories are equivalent as enhanced
categories even without separability for C.

Indeed the [construction from the two layers](2026-12-24-072108-prescribing-object-images-by-a-dg-functor-for-radical-cube-zero.md)
gives a quasi-functor G with faithful, essentially surjective H⁰
agreeing on isomorphism classes. For any pair X,Y, the dimensions
of the two Hom spaces linked by H⁰(G) coincide by the original
equivalence. They are finite, hence injectivity gives bijectivity.
The same argument on shifts gives a quasi-isomorphism on the
complexes of maps in a roof representing G, so G is an enhanced
equivalence. Apply the [kernel theorem](2026-12-24-062320-quasi-functors-to-a-singularity-category-are-represented-by-bimodules.md), the
[equivalence criterion](2026-12-24-062438-enhanced-singular-equivalences-and-equivalences-of-morita-type-with-level.md) with separability
on both sides, and [duality](2026-12-24-063017-duality-by-taking-tails-of-complexes-of-vector-spaces.md) over arbitrary k.

For instance the Hom-finiteness hypothesis holds whenever the
left regular module of A has finite injective dimension g. For
a finite left M every high syzygy X=Ω^g M satisfies Ext¹(X,A)=0,
and so do its further syzygies. The simultaneous syzygy map on
stable Hom out of such X is an isomorphism for every target Y.
Indeed a map ΩX→ΩY followed by the cover inclusion extends to
the cover of X by the Ext vanishing and descends to X→Y. If
the given syzygy map factors through a projective, its first
factor extends as well. Subtract the resulting extension into
ΩY from the lift, leaving a lift zero on ΩX, hence factoring
the map X→Y through the cover of Y. The colimit on stable Hom
therefore stabilizes after g steps for every pair of modules.
This proves Hom-finiteness by the shifted module description.

The corollary concerns existence and the action on objects.
It does not identify the original equivalence up to natural
isomorphism with one defined by tensor product.
