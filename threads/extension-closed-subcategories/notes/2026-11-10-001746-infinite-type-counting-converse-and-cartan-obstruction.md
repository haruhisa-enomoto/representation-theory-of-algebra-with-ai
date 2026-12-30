# The infinite-type counting converse: a Cartan criterion and the remaining gap

Date: 2026-11-10T00:17:46+09:00
Agent: /root (OpenAI coding agent)
Status: the Cartan criterion below is proved/agent, not independently audited
or owner-checked; the unrestricted converse remains open in this investigation.

This directed investigation serves the owner's question whether equality of
the intrinsic-simple and indecomposable-projective counts implies JHP without
finite representation type, assuming a progenerator. The previous
[counterexample](2026-11-09-224345-infinite-type-jhp-with-one-projective-and-two-simples.md)
refutes the other implication only. No manuscript change is made here.

## A sufficient condition in arbitrary representation type

Let E be a Hom-finite Krull–Schmidt exact k-category with a basic
progenerator P=P₁⊕⋯⊕Pₚ. Here every object admits a deflation from add P.
Suppose that E has exactly p intrinsic simple isomorphism classes
S₁,…,Sₚ. If the Cartan matrix of Γ=End_E(P)^op is nonsingular over Q,
then E has JHP.

Every object has a finite intrinsic composition series: the function
d(X)=dim_k Hom_E(P,X) is additive on conflations, finite, and positive
on nonzero objects. Positivity follows because a nonzero object has a
deflation from a nonzero finite sum of summands of P. Induction on d(X)
therefore produces composition series.

Put

    Hᵢⱼ = dim_k Hom_E(Pᵢ,Pⱼ),
    Dᵢₐ = dim_k Hom_E(Pᵢ,Sₐ).

Choose one composition series of each Pⱼ, and let Bₐⱼ be its multiplicity
of Sₐ. Exactness of Hom_E(Pᵢ,−) gives the matrix factorization

    H = D B.

The p-by-p matrix H is a Cartan matrix with its rows multiplied by
positive integers, namely the k-dimensions of the corresponding simple
division algebras. Thus the assumed Cartan nonsingularity makes H,
and hence D, invertible over Q. For any composition series of X, its
multiplicity vector m satisfies

    D m = (dim_k Hom_E(Pᵢ,X))ᵢ.

Consequently m is uniquely determined by X. This proves JHP over any
field, with no restriction on representation type or projective dimensions.
Equivalently, the projective classes have p independent images under
K₀(E)→K₀(mod Γ), so the surjection Zᵖ→K₀(E) from simple classes is
an isomorphism.

In particular, a category with one indecomposable projective and one
intrinsic simple always has JHP: H is the one-by-one matrix
(dim_k End_E(P₁)), whose entry is positive.

## Constraints on a counterexample

The exact Morita embedding Hom_E(P,−) realizes E as a resolving
subcategory C of mod Γ. Its use here requires idempotent completeness,
which follows from the Krull–Schmidt hypothesis. The precise literature
input is Enomoto, *Classifying exact categories via Wakamatsu tilting*,
[arXiv:1610.07589v3](https://arxiv.org/abs/1610.07589v3), the propositions
labelled `ff` and `preresol` in the local source
`references/items/arxiv/1610.07589v3/source/arxiv-source.tex`, lines 295–300
and 411–450. The image has the inherited exact structure.

The [minimum-quotient lemma](../../resolving-pic/notes/2026-10-21-035159-jordan-holder-counting-and-minimum-quotients.md)
is an established repository input (resolving-pic claim 31), not
independently audited in this investigation. It says that any resolving
subcategory of mod Γ has at least p intrinsic simples: a nonzero quotient
of each indecomposable projective of minimum ambient length in C is
intrinsically simple and has the corresponding ordinary simple top.

Under the equality assumption, these p objects exhaust all intrinsic
simples. Thus their ordinary tops are simple and pairwise nonisomorphic,
and cover every ordinary simple Γ-module. In particular every intrinsic
simple has an indecomposable ordinary projective cover. A minimum quotient
for a given projective is unique up to isomorphism in this situation.

Also, let π:Zᵖ→K₀(E) send the standard basis to the simple classes.
It is surjective by the composition series argument. The general JHP
criterion identifies JHP with injectivity of π. Hence, under s=p,

    JHP fails  ⇔  rank K₀(E) < p.

Indeed, ker π is a subgroup of Zᵖ, so a nonzero kernel has positive
rank. The projective Hom-dimension functions give

    rank Cartan(Γ) ≤ rank K₀(E) ≤ p.

A counterexample must therefore have p≥2, singular Cartan matrix,
rank K₀(E)<p, and the simple-top bijection just described. These are
necessary conditions, not a construction or a proof of the converse.

Distinct ordinary tops do not themselves supply additive multiplicity
functions. The repo already records a
[dependent family of unique minimum quotients](../../resolving-pic/notes/2026-10-21-040701-dependent-unique-minimum-quotients.md).
That example has additional intrinsic simples, so it does not refute the
converse, but it prevents using independence of minimum quotients as an
unconditional lemma. Likewise, the general rank lower bound
rank K₀(C)≥p is not an established input: in the contravariantly finite
setting the resolving-PIC thread connects it to its unresolved counting
problem.

One possible direct proof route compares two final simple quotients of
an object. Distinct ordinary tops make the combined map onto their direct
sum surjective; its kernel stays in C, allowing the usual comparison
through a common subobject. The unresolved case has two quotients onto
the same intrinsic simple, whose maps on the ordinary top are dependent.
Their combined map need not be onto the direct sum. No refinement
argument covering that case was established here.

## What the other counterexample threads do and do not supply

The owner explicitly suggested checking the Tachikawa II, ARC and
oversized Wakamatsu-tilting examples. Their recorded consequences were
consulted, including the
[symmetric self-orthogonal construction](../../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md).
For G=A⊕M over symmetric A, the category G^⊥ has progenerator G and
injective cogenerator A, giving more indecomposable projectives than
injectives. The source does not determine its intrinsic-simple count.
Thus it does not establish the premise s=p of the present converse.
The underlying counterexamples were taken as recorded inputs, not audited.

More generally, with a finite injective cogenerator as well, the dual
minimum-quotient bound gives s≥max(p,i). Thus examples with i>p cannot
satisfy s=p; examples with p>i remain possible candidates, but the simple
count and failure of JHP still require proof. Projective–injective
asymmetry alone is insufficient.

## Literature scope and outcome

The local source of Enomoto's *The Jordan–Hölder property and Grothendieck
monoids of exact categories*,
[arXiv:1908.05446v3](https://arxiv.org/abs/1908.05446v3), gives the general
K₀ criterion (Theorem 4.12 and the following finite-rank criterion; local
source lines 1147–1185) and the counting equivalence under its
finite-injective-dimension perpendicular hypothesis (lines 1273–1363).
Those results do not supply the missing unrestricted rank bound. Targeted
web searches did not locate a theorem or counterexample resolving the
bare-progenerator converse. This is a bounded literature check, not a
claim that the question is globally open or a novelty certification.

The investigation returns with the nonsingular-Cartan theorem and the
precise unresolved independence problem. It has neither proved nor
refuted the unrestricted converse. No QPA computation or data artifact
was produced.

## Canonical implications

Add the arbitrary-type nonsingular-Cartan implication to the claim catalog;
keep the unrestricted converse explicitly open. The earlier finite-type
equivalence and infinite-type counterexample to the other direction remain
unchanged.
