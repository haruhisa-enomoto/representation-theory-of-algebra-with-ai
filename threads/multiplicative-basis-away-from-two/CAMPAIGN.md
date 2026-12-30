# Campaign mandate: the self-contained characteristic-not-two proof

Date: 2026-08-26T23:42:41+09:00
Revised: 2026-08-27T10:36:50+09:00
Owner approval: revised mandate approved in conversation on 2026-08-27
Execution status: active full-resolution campaign

## Exact target

Let `k` be an algebraically closed field with `char(k)≠2`, let `A` be a basic
connected finite-dimensional representation-finite `k`-algebra, and put
`P=ray(A)`.  Produce one complete, human-readable proof that:

1. the identities and one representative of every nonzero ray can be chosen
   to form a normed multiplicative basis `B` of `A`;
2. for every `n≥0`, `B∩rad(A)^n` is a basis of `rad(A)^n`; and
3. the resulting ray-basis map `kP→A` is an algebra isomorphism.

The existence and construction of the normed multiplicative basis is the
primary theorem.  Standardness is its short consequence, not a substitute
target.

After the basic theorem, give the elementary matrix-unit amplification which
transports the basis and its radical-layer compatibility to arbitrary
algebras in the same split Morita scope.  No nonbasic analogue of `A≅kP` is
asserted without specifying the appropriate decorated category.

This is a **proof-refactoring and dependency-replacement campaign**.  It is
not a campaign to discover a second global proof.  Its fixed starting
architecture is the successful characteristic-not-two proof in
`normalization-form-refactor`: zero detection, normalization of the three
nondeep contour shapes, contour-scalar exactness, and the final basis and
standardness assembly.  The particular private-pair implementation of its
selector is successful evidence, not a mandatory final decomposition; it may
be replaced by a strictly simpler simultaneous-correction theorem proved at
the same strength.

## Required outcome

The final active thread must contain one present-facing proof chain which is:

- self-contained relative to the textbook baseline below;
- independent of BGRS, Bongartz--Gabriel, Jans, and existing Lean declarations
  as load-bearing black boxes;
- readable without reconstructing proofs from old threads or formal code;
- explicit about all finite exhaustions and simultaneous-correction
  compatibility;
- organized into paper-scale claims with precise dependencies; and
- formalization-ready, without requiring formalization during this campaign.

Earlier proofs may be migrated, compressed, corrected, or rewritten.  They do
not have to be rediscovered.  A migrated proof becomes part of the final chain
only after its hypotheses, conventions, dependencies, and compatibility with
the surrounding argument have been checked.

## Allowed foundational baseline

The proof may use without reproving:

- elementary finite-dimensional linear algebra and finite combinatorics;
- elementary category, quiver, path-algebra, ideal, and quotient
  constructions;
- standard foundational facts about finite-dimensional algebras and modules,
  including nilpotence of the radical, Nakayama's lemma, Jordan--Hölder, and
  Krull--Schmidt;
- standard textbook Auslander--Reiten theory at the level of
  Auslander--Reiten--Smalø or Assem--Simson--Skowroński, including categorical
  radicals and irreducible morphisms, minimal almost split morphisms, almost
  split sequences, Auslander--Reiten translation, the Auslander--Reiten
  quiver, and the ordinary mesh attached to an almost split sequence; and
- routine polynomial identities and exact row reduction over `ℤ` or `k`.

This allowance does not include specialized reconstruction from an
Auslander--Reiten quiver, standardness of a mesh category, covering or ray
category structure theorems, determination of all radical layers from the
Auslander--Reiten quiver, or classifications particular to
representation-finite algebras.  Any such result must be proved at the exact
strength used.

When a nominally standard fact is used in a specialized or nonroutine form,
the campaign must state and prove that form rather than silently enlarging the
baseline.

## Baseline proof and evidence boundary

The completed `normalization-form-refactor` thread supplies the proof
architecture and established proof material to be migrated.  It may be used
to avoid repeating discovery.  Its claims are not to remain hidden citations
in the final proof: every load-bearing nonstandard argument must either be
incorporated into the active proof chain or replaced there.

The earlier `normalization-form-theory` and `bgrs-standardness` threads are
historical route maps and regression oracles.  They are not competing active
theories.  Their useful arguments may be migrated only after the same audit.

BGRS and other literature may be used for concepts, terminology, proof ideas,
historical comparison, and locating the intended local configurations.  The
campaign may reuse and reprove a BGRS argument; it need not avoid contours,
cleaving diagrams, folds, ray categories, or any other concept merely because
BGRS used it.  What is excluded is leaving a nonstandard load-bearing theorem
to a citation or importing the BGRS final theorem itself.

Existing Lean developments may be read as exact proofs, architectural guides,
regression oracles, and sources of finite interfaces.  They do not constitute
the human proof required here.  If a previous proof imported a Lean
declaration, the active chain must provide a human proof or an authorized
transparent computer-assisted proof of the needed mathematical statement.

## Known replacement audit

Before further theory development, reconstruct the successful prior proof as
an ordered dependency spine and mark every nonbaseline input.  The initial
audit must include at least:

- the endpoint-chain input previously associated with Jans;
- the folded two-object input previously associated with
  Bongartz--Gabriel;
- simultaneous zero detection and deep-contour scalarity previously imported
  from Lean;
- the nondeep endpoint reduction previously imported from Lean;
- closed alternating-chain exclusion and contour-function exactness wherever
  formal evidence was previously load-bearing;
- Bongartz's later decisive-quotient and weak-zigzag reorganization, compared
  fairly with the existing reconstruction and reproved wherever retained;
- the finite fold, bridge, and diamond exhaustedness and compatibility
  certificates; and
- the final passage from semi-normalization to a normed basis, radical layers,
  and `kP≅A`.

Current claims in this thread are candidate replacements, not automatically
the final exposition.  Each must be matched to the exact old dependency it is
supposed to replace and audited at that scope.  Granular discovery claims
should be consolidated when a smaller paper-scale package contains their
actual mathematical content.

## Fixed global architecture

Unless the owner approves a new global pivot, the proof proceeds through the
successful prior architecture:

1. construct the ray category and its local endpoint structure;
2. choose a zero-detecting arrow presentation;
3. make deep contours scalar;
4. reduce nondeep essential contours to the finite completed fold, directed
   bridge, and clean diamond packages;
5. perform a literal zero-preserving selector by corrections on bitransit
   carriers and base loops; use either disjoint correction arrows or the
   already proved private-pair compatibility, according to which admits the
   shorter complete proof;
6. prove contour-scalar exactness and remove the remaining scalar defect;
7. construct the normed multiplicative basis and identify every radical
   layer; and
8. deduce `kP≅A` and perform matrix-unit amplification.

Local arguments may be shortened or replaced.  In particular, a weaker lemma
which suffices for the assembly is preferred to an unnecessary classification.
The middle shape and compatibility proof may be reorganized along Bongartz's
decisive-quotient argument if each retained step is reproved and is genuinely
shorter than the existing reconstruction.  A bounded alternative attack is
allowed when it has a concrete simplification target, but it must not displace
the fixed three-step architecture merely because it is new.

The endpoint-unit normalization route developed around contour exactness is
not part of this architecture.  Its former Claim 71 and Claims 76--78, and
their associated current-target language, were parked during canonical
cleanup.  The former Claims 72--75 are instead the candidate human
contour-exactness package and remain in the audit as Claims 71--74.

## Readability and self-containedness

The final proof must define all nonstandard vocabulary before use and expose
the reason `char(k)=2` is exceptional.  Statements such as “it is easy,” “by
the known list,” or “the remaining cases” do not discharge a load-bearing
argument.

Self-containedness applies to the whole ordered claim chain, not by repeating
all prerequisites inside each lemma.  Every claim must have explicit
hypotheses, conventions, dependencies, and a proof readable from the stated
baseline and preceding claims.

Formalization-ready means that orientations, composition order, data types,
induction measures, quotients, and finite certificate interfaces are precise
enough for later formalization without redesigning the mathematics.  It does
not require Lean code in this campaign.

## Computer-assisted proof

Exact computer assistance is permitted when it replaces finite technical case
analysis rather than concealing an unbounded mathematical reduction.  A
load-bearing exhaustion requires:

1. a human theorem reducing every arbitrary obstruction to a stated finite
   search space;
2. an exact encoding of objects, multiplication data, axioms, equivalences,
   and pruning rules;
3. complete enumeration with no heuristic coverage cap;
4. checkable certificates, such as sparse integral Hom retractions,
   normal-form tables, nonpositive dimension vectors, or explicit
   one-parameter module families;
5. a small independent certificate checker when practical; and
6. a human interpretation substantially shorter than the case analysis being
   replaced.

A computation may rediscover a BGRS or Bongartz--Gabriel configuration, but
must not hard-code their classification or use agreement with it as proof.
Its conclusion has only the scope established by the human completeness
bridge and the checked certificates.

A proof-producing computation satisfying these conditions is different from
importing an opaque Lean terminal theorem.  Lean may optionally check generated
certificates only under separate authorization; it is not the default backend
of this campaign.

## Canonical records and roadmap

The sole present-facing mathematical thread for this work is
`multiplicative-basis-away-from-two`.

- `ROADMAP.md` records the ordered mathematical spine, the intended paper
  order, the later formalization dependency order, the replacement matrix, and
  completion criteria.
- `CLAIMS.md` is only the compact catalog of strongest necessary claims with
  exact statements, evidence, and dependencies.  It is not a route diary or
  paper outline.
- `LEDGER.md` records current status, the exact active obligation, and the
  strongest reliable handoff.
- `notes/` contains proofs, computations, audits, corrections, and historical
  details.

Canonical cleanup should remove superseded claims and obsolete route language
from the active catalogs.  Historical notes, formal code, and Git history are
retained as provenance and regression material unless the owner specifically
requests their physical deletion.  Older normalization threads should be
parked as historical route maps rather than presented as parallel active
theories.

Manuscript drafting and new Lean formalization require separate owner
authorization.  The roadmap may prepare both without beginning either.

## Scope boundary

Characteristic two, penny-farthing form classification, marked deformations,
Iyama realization, Gabriel openness, and classification of all forms are
outside this campaign.  Common lemmas may be stated coefficient-generally
when this costs no additional nonstandard input, but the campaign must not
expand into the characteristic-two theorem without new owner direction.

The campaign is not required to preserve BGRS terminology or historical claim
numbering.  It is required to preserve or improve the successful
characteristic-not-two logical route and to justify every replacement.

## Evidence and audit

Each principal theorem package must have a durable proof note with an exact
statement and explicit dependency list.  A computation used in a proof must
satisfy the repository's durable-computation contract.  Before completion, an
independent whole-closure audit must check:

- that every migrated argument has the hypotheses and strength required at
  its point of use;
- that no proof silently imports an excluded literature or Lean black box;
- that every use of representation-finiteness has an explicit mechanism;
- that orientation, composition, radical-layer, and characteristic
  conventions agree throughout;
- that every finite census has a valid human completeness bridge and checked
  certificates;
- that representative changes preserve all zero products required later;
- that fold, bridge, and diamond corrections do not disturb one another;
- that contour-scalar exactness applies to the constructed selector; and
- that basis multiplication, radical layers, standardness, and matrix
  amplification follow from the proved normalization statements.

The final evidence status is at most `proved/agent` until the owner checks the
proof.

## Completion and return conditions

The campaign completes only when the exact target has one complete proof in
the active thread, every nonbaseline dependency is proved or transparently
certified there, the roadmap and compact claim catalog agree with that proof,
the nonbasic transport is explicit, and the independent whole-closure audit
passes.

A proof conditional on Bongartz--Gabriel, Jans, a BGRS theorem, an opaque Lean
declaration, an unproved infinite-type obstruction, or an incomplete finite
census is progress rather than completion.  Standardness without the normed
basis, a bounded-family theorem, a second unintegrated global route, or a
formal proof without a human proof is also nonterminal.

After approval, continue while a credible in-scope step has worthwhile
expected value.  Return to the owner on exact completion, a precise
owner-dependent choice, a durable obstruction after reasonable conceptual and
certified-computational pivots, or clearly diminishing expected value.
