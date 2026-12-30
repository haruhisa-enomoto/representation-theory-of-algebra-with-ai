# Campaign mandate: conceptual normalization and form theory

Date: 2026-08-25T08:56:04+09:00
Owner approval: contract approved in conversation
Execution status: mathematically complete at proved/agent on 2026-08-26;
owner checking and publication exposition remain separate

## Relationship to the research program

This is an integrated full-resolution campaign inside the broader development
of a conceptual structure theory for representation-finite algebras. The
normalization theorem, standardness outside characteristic two, and the
characteristic-two form theory are joint outcome obligations. They are not
prescribed as independent projects or as a fixed sequence of black-box
implications.

The owner approves the mathematical target, exclusions, and completion
standard, not a predetermined proof architecture. Contour theory, covering
theory, deformation theory, exact computation, and hybrids remain available.

The owner has separately started both the surrounding theory-development
program and this full-resolution campaign. The former
standardness-only argument is retained in the parked historical thread as an
unverified conditional proof candidate, not as a resolution or an inherited
dependency of this campaign.

## Primary scope and conventions

- `k` is an algebraically closed field of arbitrary characteristic.
- `A` is a basic connected finite-dimensional representation-finite
  `k`-algebra, viewed as a bounded locally based `k`-category.
- `P = ray(A)` denotes its ray category, and `kP` its linearization.
- `A` is standard when `A ≅ kP`.
- Results for arbitrary finite-dimensional representation-finite algebras are
  to be recovered from the basic connected case by the usual block, matrix,
  and Morita reductions, with those reductions stated explicitly.

The bounded algebra case is the required scope. A proof for arbitrary locally
representation-finite categories, or for the wider mild/no-infinite-chain
setting of BGRS, is a welcome strengthening but is not required for resolution
unless the owner later enlarges the target.

## Exact resolution package

The campaign resolves only when one common, independently proved structure
theory yields all of Aim I, Aim IIa, and Aim IIb at the primary scope.

### Aim I: normed presentation and multiplicative basis

Construct a normed presentation of `A`: a quiver presentation `kQ → A` whose
kernel has generators consisting of zero paths and differences `v - w` of
parallel paths. Equivalently, construct and justify a normed basis `B` with
the following properties:

1. every identity morphism belongs to `B`;
2. `B ∩ A(x,y)` is a `k`-basis of every morphism space;
3. the product of two composable elements of `B` is zero or an element of `B`;
4. the induced basis is compatible with all radical layers: for every `n`,
   `B ∩ radⁿ A(x,y)` is a basis of `radⁿ A(x,y)`.

The proof must also explain the passage from the categorical normed basis to a
normed multiplicative basis of the corresponding ordinary algebra. A
semi-normed basis, whose products are arbitrary nonzero scalar multiples of
basis elements, is an intermediate result rather than completion unless its
scalar defect is removed.

### Aim IIa: standardness outside characteristic two

Prove from the common structure theory that

`char(k) ≠ 2  ⇒  A ≅ kP`.

The proof must construct or identify the comparison with `kP`; it may not
assume that a multiplicative basis is cancellative or that normalization alone
formally implies standardness.

### Aim IIb: characteristic-two forms

When `char(k) = 2`, derive an intrinsic form theorem for the same class of ray
categories. In precise conventions fixed during the foundational audit, the
proof must:

1. define intrinsically the exceptional order-two penny-farthing, or
   Riedtmann-contour, sites `R(P)`;
2. construct the permitted deformation/base category `P_Y` for every
   compatible choice `Y ⊆ R(P)` and prove associativity and
   representation-finiteness;
3. prove that every representation-finite marked form with ray category `P`
   is equivalent to one of the `kP_Y`;
4. prove uniqueness of the marked choice and identify the empty choice with
   the standard form;
5. prove that every form has the normed multiplicative basis required by
   Aim I; and
6. explain how unmarked algebra isomorphism classes are obtained from marked
   choices, including the action of automorphisms of `P` when relevant.

Merely exhibiting a nonstandard penny-farthing example, or proving that any
nonstandard form contains some penny-farthing, does not complete Aim IIb.

## Common-theory obligation without a route mandate

Aim I and Aim II are outcome obligations, not a required logical order. In
particular, the campaign does not require a proof of the form

`normed multiplicative basis ⇒ standardness ⇒ characteristic-two theory`.

The proof may develop all three conclusions simultaneously. Its explanatory
core should make clear:

1. what obstructs arbitrary ray representatives from multiplying normally;
2. how minimal defects and competing factorizations are organized;
3. which connected defect configurations representation-finiteness permits;
4. why all permitted configurations can be normalized simultaneously;
5. why only an order-two folded obstruction can survive; and
6. why that obstruction disappears when `2` is invertible but survives in
   characteristic two.

These are explanatory obligations, not mandated terminology. A different
common theorem is acceptable if it demonstrably discharges the same burden.

## Permitted concepts and proof architectures

The proof may freely introduce, use, and reprove results about:

- ray and stem categories;
- paths, rays, contours, essential or nondeep contours, and singular or
  critical paths;
- dumb-bells, diamonds, bicycles, penny-farthings, and Riedtmann contours;
- cleaving functors and explicit representation-infinite test categories;
- coverings, factorization posets, crowns, and closed ray chains;
- multiplicative, semi-normed, and normed bases;
- scalar cohomology, filtered deformations, correction complexes, and gauge
  normalization; and
- mesh categories when they contribute an independent step.

It is permissible to discover and prove a classification or disjointness
theorem resembling one in BGRS. It is also permissible to follow a route
suggested by BGRS. The exclusion concerns imported conclusions, not the use of
the same natural mathematical concepts.

## Foundational inputs and prohibited black boxes

General independently established foundations may be cited after exact
hypotheses and provenance are audited. Likely examples include elementary
radical and category theory, distributivity consequences for
representation-finite categories, elementary ray-category structure, standard
covering machinery, and independently justified representation-infinite or
chain criteria.

The fact that an elementary or independently established result is also
mentioned in BGRS does not by itself prohibit its use. The relevant question
is whether the cited result already performs a load-bearing part of the target
and whether its independent proof and exact scope have been checked.

The following may not be invoked as black-box facts from BGRS or from a later
source that merely repackages an equivalent amount of the same work:

- the normed-presentation or multiplicative-basis theorem;
- semi-normalization sufficient to dispose of the nonscalar defects;
- the load-bearing structure theorem for singular paths;
- the classification of nondeep essential contours;
- the contour-disjointness or compatibility theorems;
- characteristic-not-two standardness;
- the characteristic-two form classification; and
- preservation of representation-finiteness by standard forms when that fact
  is being used to discharge Aim IIb.

BGRS and later expositions may be consulted for definitions, examples,
historical comparison, proposed ideas, and gap detection. If the proof needs
one of their load-bearing structural conclusions, that conclusion must be
proved within the campaign from audited foundations.

No scalar cohomology-vanishing statement is silently pre-authorized. The
exact version needed must have genuinely independent support, or its required
part must be reproved in the campaign.

The operational rule is:

> We may rebuild BGRS structure theory; we may not assume it.

## Computer-assisted proof is authorized

An exact computer-assisted classification or finite exhaustion may be a
load-bearing proof step and is preferable to a long fragile hand enumeration
when it yields a shorter conceptual argument. Such a step counts as proof
only when the full evidence chain contains:

1. a human proof that every obstruction under consideration has a witness in
   an explicitly bounded finite search space;
2. an exact mathematical encoding of the objects, axioms, equivalences, and
   rejection predicates;
3. complete enumeration, with every symmetry reduction and pruning rule
   justified;
4. exact combinatorial or algebraic decisions, rather than floating-point,
   statistical, randomized-confidence, or heuristic conclusions;
5. machine-readable output and a checkable certificate, preferably with a
   substantially smaller independent verifier for a load-bearing
   classification; and
6. a human proof interpreting the surviving machine classes as precisely the
   asserted mathematical alternatives.

Thus an acceptable proof may have the form

`arbitrary obstruction ⇒ bounded minimal witness ⇒ certified finite class ⇒ structural alternative`.

The first and last implications remain human mathematical obligations. A
search through examples of size at most `N` is not exhaustive until a proof
shows that every minimal obstruction has size at most `N`. Symbolic parameters
or arbitrary fields must be treated exactly or reduced mathematically to
finite data.

The computation must not hard-code the BGRS classification and then merely
verify its listed cases. Comparison of an independently generated output with
the BGRS list is allowed after the exhaustive result has been obtained.

Durable computations follow `docs/COMPUTATIONS.md`. They must preserve the
exact command, code, software and versions, field and presentation
conventions, exhaustive scope, output, certificate, verifier, and a concise
human-readable completeness argument. Combinatorial generation may use
Python or Rust; genuine algebra and module calculations use the project QPA
engine, with GAP/QPA as a reference oracle or fallback when useful.

## Human-readable resolution standard

The final proof may delegate routine exhaustive branches to a certified
calculation. Human readability means that a reader can understand:

- what each structural object measures;
- why the reduction or enumeration is complete;
- why its predicates match the mathematics;
- how local classifications and global compatibility are separated;
- where representation-finiteness is used; and
- how the structural theorem yields each part of the resolution package.

The proof should use a small number of reusable structural lemmas, motivate
each intrinsic case distinction, and include explicit diagrams or local models
where composition is difficult to visualize. It should not replace the BGRS
case analysis with an equally opaque list in new notation or with undocumented
code. A short conceptual proof with a certified computational appendix is
preferred to a much longer manual exhaustion.

## Results that are progress but not resolution

The following do not complete the campaign:

- standardness proved only after assuming the normed multiplicative-basis
  theorem;
- normalization proved without Aim II, or standardness proved without Aim I;
- a proof only for `char(k) ≠ 2`;
- construction of only a semi-normed basis;
- proofs restricted to acyclic, schurian, representation-directed, or another
  proper subclass;
- an equivalent-strength reformulation with an unresolved central lemma;
- a local classification without its global compatibility theorem;
- a bounded computational sample without a proof that it exhausts all minimal
  obstructions;
- an exact theorem found only in existing literature; or
- an argument with an unresolved associativity, scalar-normalization,
  marked-form, or overlap step.

These may still be recorded as durable progress when their evidence warrants
it.

## Final audit and evidence standard

Resolution requires a complete proof produced in the campaign, with every
load-bearing input labeled by provenance. The final audit must check:

1. the field, connectedness, basicness, boundedness, and
   representation-finiteness hypotheses;
2. the passage between algebras, locally based categories, and basic forms;
3. the construction and associativity of every characteristic-two form;
4. simultaneous normalization at overlapping configurations;
5. scalar normalization in every characteristic;
6. the distinction between an ordinary multiplicative basis and a
   cancellative/ray basis;
7. standard and nonstandard characteristic-two boundary examples;
8. marked versus unmarked form equivalence; and
9. the exact completeness and reproducibility claim of every load-bearing
   computation.

A successful result is initially recorded as `proved/agent`. Only explicit
owner checking upgrades it to `proved/owner-checked`. An independently
verified exact computation carries `verified-computationally` at its stated
finite scope; the human reduction and interpretation are what incorporate it
into a proof of the general theorem.

## Research freedom, checkpoints, and return conditions

Within this mandate, the campaign may pivot among contour analysis, covering
arguments, deformation complexes, computational classification, and hybrids
without further approval. It should continue while a credible in-scope next
step has worthwhile expected value; failure of the first route is not a return
condition.

Return to the owner before:

- dropping Aim I, Aim IIa, or Aim IIb;
- permanently restricting to a proper subclass;
- admitting a prohibited BGRS or equivalent theorem as a black box;
- materially changing the field or finiteness assumptions;
- replacing the exact target by a different theorem;
- extending the work to paper drafting or publication; or
- making another material scope or authority change.

An unresolved handoff must identify the strongest reliable result, the exact
remaining obstruction, all conditional dependencies, and the most plausible
next decision. It must not describe a conditional reduction or a finite
sample as campaign resolution.

Work proceeds in bounded strata under `docs/CAMPAIGN-CONTRACT.md`. Coherent
proofs, certified calculations, significant corrections, reusable
obstructions, and necessary handoffs receive durable notes and scoped commits.
Fluid ideas remain in scratch space.

## Initial nonbinding attack plan

The initial points of contact are:

1. freeze the exact definitions of normed presentation, marked form, and
   Riedtmann contour, and audit every proposed foundational input;
2. formulate the common obstruction or normal-form theorem precisely;
3. test candidate architectures against the smallest characteristic-two
   penny-farthing and against ordinary multiplicative-but-noncancellative
   bases;
4. seek a conceptual local structure theorem, using certified exhaustive
   computation when a human finite-reduction theorem makes this possible;
5. prove global compatibility and scalar normalization; and
6. derive Aim I, Aim IIa, and Aim IIb and perform the final boundary audit.

This list is not a route registry. It may be reorganized or replaced without
changing the exact resolution package.
