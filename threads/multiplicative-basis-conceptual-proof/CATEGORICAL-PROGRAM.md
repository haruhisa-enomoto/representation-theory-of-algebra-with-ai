# Program: categorical recognition of normed multiplicative bases

Status: intrinsic characterization obtained at proved/agent on 2026-12-31
Started: 2026-11-01
Owning thread: multiplicative-basis-conceptual-proof
Current results: [intrinsic recognition by ranks](notes/2026-12-31-193741-intrinsic-ranks-radical-extensions-and-cubic-ext.md) in every characteristic, including radical extensions with varying quotient generators and the one-brick cubic test. No independent audit or owner check.

## Owner direction

Owner direction (2026-11-01; correction of the first stopping goal):

> Good. And your previous goal is too small: it stopped after your small finding. I want a complete characterization, not just one turn small probe. So set goal by yourself and continue

Interpretation (agent): pursue the full characterization under the linked
campaign contract. The small milestone below is historical progress, not the
current completion condition or a reason to stop.

Owner direction (2026-11-01; following discussion of basis-free properties of
the module category):

> Okay begin theory developing program for it: set goal by yourself and begin work

Context: the owner's preceding clarification was:

> Maybe I mean "categorical" or "homological", e.g. a kind of "A has normed multiplicative basis if and only if mod A has this property as category" etc.

Interpretation (agent): develop structural characterizations of normed
multiplicative-basis existence through the abelian category mod A, its
homological structure, and categorical invariants. Choose concrete goals
autonomously. Work within this existing thread; this does not authorize a new
manuscript or changes to the live multiplicative-bases paper. The assignment
is not restricted to representation-finite algebras. The general question is
not being declared a literature-certified open problem or a novelty target.

## Territory and first milestone

Use finite-dimensional algebras over an algebraically closed field as the main
scope, retaining more general split-field statements when the proofs allow.
Use right modules. Equivalences of module categories are k-linear. The target
is Morita invariant. A restatement asking for compatible bases of projective
Hom spaces, or merely for a pointed-category presentation, is not the intended
structural characterization.

The agent-selected first milestone was to prove a substantive categorical
criterion in a test class, establish general necessary conditions, and test
whether the property survives derived equivalence. This milestone is complete
at proved/agent, with no independent audit or novelty claim:

- [Projective traces and categorical criteria](notes/2026-11-01-001011-projective-traces-and-categorical-basis-criteria.md)
  proves the trace-lattice obstruction, the exact three-layer criterion, its
  one-source lattice formulation and its Ext¹/Ext² formulation.
- The same note gives an explicit tilting counterexample to derived invariance
  and a twisted incidence pair invisible to projective subobject lattices and
  their trace/radical operations.

The subsequent full-scope result is the
[exact symmetric product criterion](notes/2026-11-01-085125-tensor-recognition-of-normed-multiplicative-bases.md),
[Claim 17](CLAIMS.md#17-first-extension-and-homological-tensor-criteria-for-normed-bases). For arbitrary finite-dimensional algebras over an algebraically
closed field, normed bases are equivalent to a biexact symmetric semigroupal
product on mod A with strong projective evaluations, semisimple products
when one factor is semisimple, and reduced projective-to-injective
convolution algebras. Both directions, all radical powers, and Morita
transport are proved. No Hom bases or decomposition into lines are assumed;
they are recovered in the converse. Reducedness cannot be replaced merely
by injectivity of coefficient diagonals, as an explicit example shows.

The [literature comparison](notes/2026-11-01-092647-diagonal-coalgebras-and-reconstruction-assessment.md)
corrects the earlier completion assessment. This is an existence theorem for
additional categorical structure whose reduced coefficient algebras encode
the basis decomposition dually. It is a tensor-reconstruction reformulation;
the stronger characterization follows separately from [Claim 28](CLAIMS.md#28-intrinsic-rank-criteria-layer-lifting-and-cubic-rigidity).

## Answers in arbitrary representation type

**Radical composition.** The [rank criterion](notes/2026-12-31-193741-intrinsic-ranks-radical-extensions-and-cubic-ext.md) tests a cyclic subspace of a tensor power of the radical composition data. A rank cutoff distinguishes orbits from proper degenerations. A larger tensor power combines the alternatives into a fixed linear membership test. This recognizes basis existence and hence also existence of the product of Claim 17, using only the given k-linear abelian category. The dimensions can be large.

**The attaching brick.** For [the one-brick reduction](notes/2026-11-01-184848-one-brick-reduction-and-extension-invisibility.md) the quadratic and cubic operations on first extensions determine a quotient of the input tensor. Nilpotence makes this quotient sufficient even under the full higher coordinate ambiguity through arity three. A test on the reduction is consistent with the [bounded-data obstruction](notes/2026-11-01-093446-bounded-homological-data-do-not-detect-multiplicative-bases.md) on the original algebra.

**Lifts through a radical layer.** The fixed quotient-basis criterion of [Claim 19](CLAIMS.md) tests a map from second Tor. With a marked radical kernel the new rank test in §4 describes the locus of maps for which some quotient basis lifts, including arbitrary changes mixing generator directions.

The one-point extensions of incidence algebras give a further class with exact tests. When the images of noninvertible maps are contained in the span of the transported incoming lines, bounded row normalization and extension-kernel tests decide existence over algebraically closed fields in every characteristic. An attachment to a general hereditary algebra need not satisfy these image or poset hypotheses. [Generated-image criterion](notes/2026-11-01-180121-bounded-row-normalization-and-all-characteristic-recognition.md)

The scope includes arbitrary hereditary attachments through the general test on their projective categories.

## Evidence and scope

The characterization and both applications have status proved/agent. The constructing subagent is coxeter. Independent audit remains deferred. No priority, efficiency or manuscript claim accompanies these results.
