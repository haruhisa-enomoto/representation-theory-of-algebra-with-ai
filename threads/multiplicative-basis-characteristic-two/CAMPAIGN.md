# Campaign mandate: prove the characteristic-two multiplicative-basis theorem

Date: 2026-08-29T16:27:12+09:00
Last revised: 2026-08-30T07:54:03+09:00
Owner approval: approved 2026-08-29
Execution status: completed at `proved/agent`
Durable thread: `multiplicative-basis-characteristic-two`

## Purpose

Construct a substantially shorter, human-readable, and formalization-ready
proof that every representation-finite algebra in characteristic two has a
normed multiplicative basis.  The proof should also identify the exact
characteristic-two obstruction to ray standardness for the given algebra.
The completed characteristic-not-two paper is an available starting point,
not a prescribed architecture.  The campaign should avoid needless
duplication, but it may rebuild, reorganize, or bypass parts of that argument
when doing so leads to a genuinely simpler characteristic-two proof.

The completed `normalization-form-refactor` thread establishes that the target
is true at `proved/agent` level.  It is a route map and regression source, not
an automatic proof dependency.  The purpose of this campaign is to simplify
and independently reconstruct its characteristic-two closure against the
newer self-contained paper proof.

## Required conclusions

Let `k` be an algebraically closed field of characteristic two, let `A` be a
basic connected finite-dimensional representation-finite `k`-algebra, and put
`P=ray(A)`.  Obtain a complete present-facing proof of the following
conclusions.  Their formulation, order, and intermediate language may change
if another formulation gives a shorter or more conceptual proof, but the
resulting theorem must recover all of this content:

1. `A` has a normed multiplicative basis containing the primitive identities,
   and its intersection with every radical power is a basis of that power;
2. there is an intrinsic finite set `R(P)` of critical completed order-two
   folds and a unique subset `Y⊆R(P)`, relative to the fixed identification of
   the ray category, such that `A≅kP_Y`;
3. at a fold in `Y` the normalized exceptional product is precisely the marked
   seam `δβ=δrβ≠0`, while outside these seams the multiplication agrees with
   the ray multiplication;
4. `Y` is intrinsic relative to the fixed ray identification, and `Y=∅` if
   and only if `A≅kP`; thus the marked penny-farthings give the complete
   obstruction to ordinary ray standardness of the given algebra; and
5. decorated rectangular matrix units transport the basis and radical-layer
   statement to arbitrary algebras in the same split Morita scope.

The existence of the normed multiplicative basis for the given algebra is the
primary theorem.  The marked normal form is required because it explains the
characteristic-two phenomenon rather than merely asserting existence.

## Deferred conclusions

The following are not completion requirements for this campaign:

- representation-finiteness of every abstract marked algebra `kP_Z`;
- the classification of all abstract forms with ray category `P`, including
  `Aut(P)`-orbit classification of arbitrary supports;
- comparison of the Auslander--Reiten quivers or indecomposable modules of
  standard and marked forms;
- ordinary mesh nonstandardness for every nonempty abstract marking; and
- a deformed-mesh-category description of the marked module category.

An elementary construction of all associative marked multiplications, or a
short formal consequence concerning mesh standardness, may be retained if it
materially clarifies the required theorem.  It is not to delay completion of
the given-algebra basis theorem.  In particular, the common-socle `Ext¹`
comparison and all-support finite-type transport are parked.

## Available starting backbone

The following proved/agent material from
`multiplicative-basis-away-from-two` is available after an exact scope check:

- Claim 1: primitive corners, endpoint chains, intrinsic rays, and radical
  layer bases;
- Claim 2: explicit representation-infinite sources and Hom retractions;
- Claim 3: characteristic-free zero-path detection and deep-contour
  scalarity;
- Claims 4--5: ray-ideal induction, mildness, and exclusion of extendable
  crowns and infinite zigzags;
- the characteristic-free carrier-classification part of Claim 6: completed
  order-two folds, directed bridges, and clean diamonds, together with their
  exhaustedness and compatibility data;
- Claim 7: contour exactness for arbitrary abelian coefficients;
- Claim 10: matrix-unit transport; and
- the radical-layer, finite layered-mesh, and realization mechanisms proved
  for Claim 11.

The campaign need not organize its proof around these claims.  It may reprove,
replace, combine, or bypass any of them when that materially simplifies the
characteristic-two argument.  The characteristic-not-two square-root step and
the resulting isomorphism `A≅kP` cannot simply be imported into characteristic
two.  If the new work exposes an error in any backbone result actually used,
the campaign must correct that error rather than work around it silently.

## Mathematical problems which must be resolved

The campaign is free to choose its concepts, order, and proof method.  It may
use standard Auslander--Reiten theory, the agreed Iyama machinery, local
ray-category arguments, homological or deformation theory, exact computation,
or a genuinely new argument.  Global covering-theoretic methods are excluded
below.  No admissible route currently recorded in the repository is
privileged.  The proof nevertheless has to resolve the following mathematical
issues.

### Locate the characteristic-two obstruction

Determine intrinsically what prevents the characteristic-not-two
normalization, prove that no other obstruction survives, and identify the
resulting binary data.  The existing critical-fold language and the correction
formula

```text
(b,z) ↦ (b+d−2c, z+εd)
```

are one possible description, not a required starting point.  A different
invariant or normal form is welcome if it makes the phenomenon clearer and
still recovers the exceptional set `R(P)` and the subset `Y` belonging to the
given algebra.

### Prove compatibility of the exceptional positions of the given algebra

Prove that the exceptional positions which occur in the given algebra can be
normalized simultaneously, that their local changes do not interfere, and
that the resulting normal form has no residual scalar twist.  A uniform
all-subset associativity lemma is welcome when it is the shortest way to prove
this, but arbitrary-subset realization is not itself a target.

Possible tools include rewriting and confluence, an isolation theorem,
Hochschild cocycles, module-theoretic obstructions, or an exact finite
exhaustion after a human reduction.  The earlier proposal

```text
first external contact with a completed fold
  ⇒ one of finitely many protected thin source types
  ⇒ a Hom-retraction obstruction
  ⇒ external isolation
```

is only an initial possibility.  If a finite list is used, its completeness
must be proved mathematically; the bounded checks may then be delegated to an
exact certificate.

### Complete the invariant, standardness criterion, and Morita transport

Recover the subset `Y` of the given algebra intrinsically, prove that it is
empty exactly when the algebra is the ray linearization, and transport the
normed basis and radical layers through matrix-unit amplification.  These
conclusions may instead emerge from a single stronger structure theorem.

## Simplification success criteria

The campaign is not complete merely because the older proof can be rewritten.
The final proof must:

- reuse the characteristic-free paper where this shortens the proof, while
  remaining free to replace its organization;
- minimize the number of independent mechanisms and technical
  classifications;
- explain conceptually why characteristic two creates precisely the stated
  exceptional forms;
- give a complete and checkable normal-form or equivalent basis argument for
  the given algebra;
- prove simultaneous normalization of the exceptional positions of the given
  algebra by a uniform argument, or delegate genuinely finite residue cases
  to exact certificates after a human completeness reduction;
- prefer one exact finite exhaustion to a long handwritten classification
  whenever the human reduction and the certificate together give a shorter
  and more readable proof;
- keep the normalization of the given algebra separate from the deferred
  representation-finiteness of abstract exceptional forms; and
- be readable as a later paper addition and precise enough for formalization
  without redesigning its mathematics.

No fixed page count is imposed.  A shorter proof means fewer independent
mechanisms, fewer duplicated reductions, and a smaller dependency surface,
not compressed prose which hides the same case analysis.

## Evidence boundary

The completed `normalization-form-refactor` Claims 29--31, their notes, and
their certificates may be read as an audited regression source.  They do not
become load-bearing merely by citation.  A retained argument must be freshly
matched to the current paper's definitions and either reproved in the new
thread or admitted by an explicit exact import audit.

The exploratory `normalization-form-theory` thread and the parked
`bgrs-standardness` thread are idea sources only.

BGRS, later Bongartz papers, and other literature may supply concepts,
terminology, comparisons, and proof ideas.  The campaign may reproduce and
simplify their arguments.  It may not import as a black box any theorem which
already gives critical-fold classification or isolation, multiplicative-basis
existence, or the characteristic-two marked normal form of the given algebra.

Existing Lean declarations may guide audits but are not human proof evidence.
New Lean formalization and manuscript editing are outside this campaign.

## External foundations

The following may be used as already accepted in the present paper after
checking the exact hypotheses: standard textbook Auslander--Reiten theory,
the agreed parts of Iyama's tau-category theory, including the radical-layer
and finite realization results, and elementary Morita theory.

These, together with elementary finite-dimensional algebra, linear algebra,
category theory, and finite combinatorics, are the external foundation ceiling.
In particular, Gabriel's theorem that finite representation type is open is
not an allowed input.  Nor may another specialized technical theorem be
substituted merely because it implies the needed step.  Such mathematics may
inspire the proof, but every nonstandard load-bearing statement outside the
agreed Iyama theory must be proved within the campaign at the exact strength
used.

## Computer-assisted proof policy

Computer assistance is a preferred simplification method in this campaign,
not merely a last resort.  Whenever the remaining difficulty is a finite
classification, overlap check, compatibility check, or obstruction census,
the campaign must actively compare a complete exact exhaustion with the hand
argument.  It should choose the certificate route when the verifier and its
human interpretation are substantially shorter and clearer.  The paper-level
proof should state the reduction, the finite specification, and the verified
conclusion rather than reproduce a long case list.

Exact computation may replace bounded combinatorial or algebraic analysis only
when:

1. a human reduction proves that the certified finite search space is
   exhaustive for the mathematical problem;
2. objects, paths, relations, occurrence identities, factorization tests, and
   symmetries are encoded exactly;
3. enumeration is complete and has no heuristic cutoff;
4. representation-infinite sources are certified by field-independent
   combinatorics, integral dimension inequalities, integral Hom retractions,
   or explicit integral one-parameter families;
5. the verifier is public, deterministic, and substantially smaller than the
   case analysis it replaces; and
6. the paper-level mathematical interpretation is stated independently of
   program identifiers.

QPA or finite-field calculations may be exploratory cross-checks but are not
all-field proof evidence.  The preferred public certificate uses finite words,
graphs, and integer arithmetic, with no coefficient-field linear algebra.

## Exclusions

This campaign does not authorize:

- rewriting or extending the LaTeX manuscript;
- Lean formalization;
- rebuilding the characteristic-not-two proof;
- universal covers, Galois coverings, covering functors, orbit-category
  descent, equivariant-cohomological reconstruction, or the
  Bretscher--Gabriel covering method as load-bearing proof machinery;
- Gabriel's openness of finite representation type, or a comparable
  geometric deformation or semicontinuity theorem used to transfer finite
  representation type between fibres;
- an unrelated classification program whose relevance to the exact target has
  not been established;
- resuming the parked all-support finite-type or common-socle comparison
  without renewed owner direction; or
- replacing simultaneous normalization of the given exceptional positions by
  finite testing of selected examples.

## Records and checkpoint discipline

After approval, create the proposed clean thread with a compact `LEDGER.md`,
this mandate as `CAMPAIGN.md`, and `CLAIMS.md` only when reusable proved
packages exist.  Use scratch work until a coherent proof, correction,
certified computation, or obstruction is ready for a durable note.

At each durable checkpoint, update the note and canonical state together and
make a scoped commit.  Failed routes remain in notes only when they materially
change the present map or prevent repeated work.

## Completion and return conditions

Completion requires all required conclusions, a present-facing proof with its
full dependency closure, and complete public certificates for every bounded
exhaustion.  The route may differ completely from the initial possibilities
recorded above.  The final evidence status is at most
`proved/agent` until the owner checks it.

The following are progress, not completion:

- basis existence without identifying the characteristic-two marked normal
  form of the given algebra;
- a finite census without a human completeness bridge;
- an equivalent-strength reformulation of a main technical obstruction;
- recovery of the older proof with no simplification; or
- a proof conditional on any technical external theorem beyond the permitted
  foundation ceiling.

Continue while an in-scope route has worthwhile expected value.  Return to
the owner only on completion, a precise obstruction which remains after
reasonable pivots, discovery of a flaw in a load-bearing backbone result, or
clearly diminishing expected value.  Encountering a tempting but excluded
technical theorem is a reason to seek another proof, not to import it
silently.

## Completion record

Claims 1--4 satisfy the required conclusions.  The final refactored
proof is [the three-lemma closure](notes/2026-08-30-074120-three-lemma-refactored-closure.md),
and its dependency, compatibility, computation, and exclusion check is
[the regression audit](notes/2026-08-30-075105-refactor-regression-audit.md).
The result remains `proved/agent` until owner checking.  All deferred
conclusions and excluded later phases remain outside this completion.
