# Program: categorical recognition of normed multiplicative bases

Status: active theory-development program
Started: 2026-11-01
Owning thread: multiplicative-basis-conceptual-proof
Current results: intrinsic composition-line, uniserial-corner and simultaneous-action
recognition in their stated classes, radical-extension obstructions, and limits of Ext and Hochschild data;
proved/agent. The full intrinsic-characterization target remains unresolved.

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
the stronger intrinsic-characterization target remains unresolved.
Evidence is proved/agent, not independently audited or owner-checked; no
novelty claim. The broader program is not owner-parked by this checkpoint.

## Current questions and discriminating examples

**Can one recognize the attaching brick intrinsically?** Every nonzero split-basic algebra reduces to a directed one-point extension of a hereditary algebra by a brick. The reduction preserves and reflects basis existence, has global dimension at most two and has Loewy length five. In its minimal higher Ext model the cubic multiplication recovers the original radical multiplication. An intrinsic test must account for changes of coordinates and automorphisms of the hereditary algebra. At fixed corner dimensions, the two outer categories of the derived recollement can agree for a normed and a non-normed algebra. The embedding and the module heart still carry information. [One-brick reduction](notes/2026-11-01-184848-one-brick-reduction-and-extension-invisibility.md) · [Recollement and gluing](notes/2026-11-01-192436-kernel-category-and-ordinary-gluing.md)

**Which extension classes allow a normed basis to lift?** For a square-zero kernel annihilated on both sides by the radical, the extension map from second Tor tests a *fixed* normed quotient basis. Eliminating the choice of quotient basis is the hard part. When local corners are uniserial and off-diagonal corners are cyclic at both ends, a central surjectivity test and a unit-group obstruction decide existence. For distributive algebras in characteristic zero or sufficiently large characteristic, scalar invariants allow comparison with a finite catalogue. General compositions at nonuniserial endpoints and changes mixing generator directions remain open. [Lifting criterion and uniserial cases](CLAIMS.md) · [Limit of canonical generator directions](notes/2026-11-01-120933-rank-three-local-recognition.md)

**When do categorical data force the required tensor product?** For algebras generated by the specified cyclic corners, an embedding of the basic projective generator into its tensor square suffices once a compatible biexact symmetric semigroupal product is given. In the unrestricted case the trace test on first extensions still depends on the choice of product. Even derived invariance fails. Any approach using module lengths or higher Ext arities needs to allow the required depth to depend on the algebra. [Faithful tensor squares](notes/2026-11-01-140221-faithful-tensor-squares-for-distributive-algebras.md) · [Bounded-data obstruction](notes/2026-11-01-093446-bounded-homological-data-do-not-detect-multiplicative-bases.md)

The one-point extensions of incidence algebras give a further class with exact tests. When the images of noninvertible maps are contained in the span of the transported incoming lines, bounded row normalization and extension-kernel tests decide existence over algebraically closed fields in every characteristic. An attachment to a general hereditary algebra need not satisfy these image or poset hypotheses. [Generated-image criterion](notes/2026-11-01-180121-bounded-row-normalization-and-all-characteristic-recognition.md)

These are agent-selected entrances, not owner priorities or an exhaustive
queue. There is no question-driven-mode list. A credible stronger direction
may replace them within the authorized territory.

## Evidence and continuation

Preserve complete arguments and canonical consequences at coherent checkpoints.
Independent audits remain deferred under standing research conventions. No manuscript edit is
part of this program unless separately requested. Return with a coherent
account on a central resolution, an owner dependency, or precise barriers or
clearly diminishing returns; completing the first milestone does not park the
program. The recorded tensor equivalence has both implications, but the
intrinsic target beyond reconstruction remains unresolved; no completion
should be inferred from the earlier tool-goal flag.
