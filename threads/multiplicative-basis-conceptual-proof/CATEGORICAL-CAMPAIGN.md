# Full-resolution target: categorical recognition of normed bases

Status: unresolved; tensor-reconstruction equivalence proved/agent,
but its earlier assessment as completion is retracted
Date: 2026-11-01

## Owner direction

Owner direction (2026-11-01; correction after the first small milestone):

> Good. And your previous goal is too small: it stopped after your small finding. I want a complete characterization, not just one turn small probe. So set goal by yourself and continue

Interpretation (agent): the current target is a complete categorical or
homological characterization, not another bounded special-case result. Continue
autonomously through partial findings and failed routes. The earlier milestone
remains evidence and is not completion of this target.

## Exact target and conventions

For every finite-dimensional algebra A over an algebraically closed field k,
give structural conditions on the k-linear abelian category mod A equivalent
to the existence of a normed multiplicative k-basis of A, and prove both
directions. Use finite-dimensional right modules. The statement must cover
arbitrary representation type, arbitrary radical length, local algebras, and
all characteristics.

The intended conditions must not merely ask for compatible bases of Hom spaces
between indecomposable projectives or a presentation by a pointed category.
An auxiliary structure on the whole module category can be a legitimate route,
but its structural axioms, independence of choices, and exact relation to the
basis property must be explained. Merely replacing basis vectors by named
one-dimensional lines is not a resolution.

## Scope and evidence

This is an owner-selected target inside the already authorized program, not a
new conjecture-selection campaign or a new durable thread. Literature research
and normal mathematical development are authorized. No manuscript edit is
authorized. Preserve the existing three-layer and derived-equivalence results
at their established scope. Independent audits remain deferred under
standing research conventions; completed constructing-agent proofs are proved/agent, not
owner-checked, and must carry their actual provenance.

## Completion and continuation

Completion requires a full-scope categorical characterization with a complete
argument, rather than a small example, necessary condition, bounded test,
special class, or a reformulation that still asks for the original bases.
In particular the earlier three-layer theorem is not completion.

Continue after ordinary checkpoints without asking the owner whether to
proceed. Keep the active tool goal aligned with this target. Do not mark the
goal complete merely because a turn has produced a publishable-looking lemma.
If a handoff becomes necessary, state the strongest result and precise missing
step and leave the general target unresolved. No time or token limit was set
by the owner.

## Initial attack

Test a categorical reconstruction route using exact symmetric associative
products on mod A, compatibility with projective evaluation functors, and
semisimplicity of the resulting coefficient structures. A multiplicative basis
produces a product by tensoring its actions. The main issues are reconstruction
in the reverse direction, radical compatibility, and whether the proposed
criterion has structural content beyond a renamed basis condition.

## Reconstruction result and corrected assessment

The [general recognition theorem](notes/2026-11-01-085125-tensor-recognition-of-normed-multiplicative-bases.md)
proves the required equivalence for every finite-dimensional algebra over an
algebraically closed field. It asks for a biexact symmetric semigroupal
product on mod A with strong projective evaluations, semisimple products
when one factor is semisimple, and reduced convolution algebras between
indecomposable projectives and injectives. The statement chooses no Hom
bases or composition lines. Its converse reconstructs them from the spectra
of those convolution algebras and proves compatibility with all radical
powers. Morita transport, all characteristics, and the absence of a unit
requirement are addressed explicitly.

The same note constructs a 16-dimensional counterexample to the criterion
with reducedness omitted, even when the coefficient diagonals are injective.
Thus the additional axiom has substantive content beyond the existence of
an exact symmetric product.

The [literature comparison and reassessment](notes/2026-11-01-092647-diagonal-coalgebras-and-reconstruction-assessment.md)
retracts the earlier claim that this completed the intended target. The
diagonal construction is classical, and reduced coefficient algebras encode
the basis decomposition in dual form. [Claim 17](CLAIMS.md#17-first-extension-and-homological-tensor-criteria-for-normed-bases) is a useful general
tensor-reconstruction reformulation, not a demonstrated substantially
independent intrinsic recognition principle. Its mathematical statement and
proved/agent status remain; no exact prior source for the whole package is
claimed. The stronger target in familiar categorical or homological data
remains unresolved. The reconstruction and its counterexamples were not independently audited, and no
manuscript revision or novelty claim is authorized by this checkpoint.

The subsequent [bounded-data obstruction](notes/2026-11-01-093446-bounded-homological-data-do-not-detect-multiplicative-bases.md)
rules out recognition from uniformly bounded module lengths and higher-Ext
arities, even together with the full ordinary Yoneda algebra of the simples.
This is a proved/agent limitation on possible routes, not completion or a
claim that the general categorical target is impossible. The next positive
route must admit algebra-dependent depth or genuinely global categorical data.

The [internal-action theorem](notes/2026-11-01-130029-internal-actions-and-injective-reflection.md)
now supplies a full-scope homological formulation of the auxiliary-product
criterion in every characteristic: the forgetful functors from nonunital
modules over canonical injective algebra objects reflect injectivity,
equivalently preserve injective envelopes or essential monomorphisms.
Testing actions on indecomposable injectives suffices, and the dual
projective-comodule condition is equivalent. These are ordinary categorical
and homological properties, and separability would be too strong. The
criterion removes the explicit reducedness axiom from the statement but
detects the same coefficient obstruction in its proof. Its assessment
therefore does not automatically upgrade the stronger target beyond
reconstruction to complete; existence of the auxiliary product has not
received an independent intrinsic recognition test.
