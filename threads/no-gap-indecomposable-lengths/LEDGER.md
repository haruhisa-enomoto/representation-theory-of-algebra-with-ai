# Thread: no gaps in the lengths of indecomposables

Status: active independent-proof campaign for algebraically closed no-gap in both representation types. Earlier perfect-field generalization remains unresolved.
Active mode: conceptual proof in every characteristic without BGRS or other heavy combinatorial structure theory
Last updated: 2026-12-16T00:27:47+09:00 by Codex (degree-count repair)
Claim catalog: [CLAIMS.md](CLAIMS.md)
Current mandate: [independent algebraically closed proof](INDEPENDENT-PROOF-CAMPAIGN.md)
Earlier mandate retained: [perfect-field generalization](PERFECT-FIELD-CAMPAIGN.md)
Historical broader campaign: [CAMPAIGN.md](CAMPAIGN.md)
Current independent proof: [full corners and integer gradings](notes/2026-12-16-000019-corners-integer-gradings-and-schurian-accessibility.md) and [extensions beyond Schurian algebras](notes/2026-12-16-002416-extending-gradings-beyond-schurian-algebras.md), Claims 38–40. In both representation types we obtain accessible modules at every occurring length if all off-diagonal primitive corners have dimension ≤1. We also allow arbitrary corners incident to a scalar diagonal if all diagonals have dimension ≤3 and corners between distinct nonscalar diagonals have dimension ≤1. An extremal failure has only vertex gradings and finite type on every proper corner and quotient. The main remaining issues are multidimensional maps between nonscalar diagonals and compatibility of products returning to a longer diagonal. Finite-type numerical shortening alone cannot exclude a finite-type failure of accessibility. Proved/agent without independent audit or owner check.
Correction to Claim 40. [Single-source degree count](../brauer-thrall-ii-simpler-proof/notes/2026-12-16-002747-counting-degree-equations.md) replaces the false extension of arbitrary full-corner gradings. Use the basis on the entire extremal algebra and extend only across sources or sinks.
Independent-route progress: [preprojective components and monomial algebras](notes/2026-11-12-013338-independent-preprojective-and-monomial-no-gap.md), Claim 37 and alternative evidence for Claim 19, now have no-gap proofs within the campaign's dependency boundary. This includes all wild concealed algebras over algebraically closed fields, at every length. The monomial route constructs an explicit tree cover and uses classical separation and tilting arguments; it does not require general ray standardness or good-cover existence. Proved/agent, not independently audited. General nonmonomial extraction remains open.
Nonmonomial test case: the [affine E₇ bridge construction](notes/2026-11-11-230104-independent-affine-e7-bridge-no-gap.md) gives every positive length for A(4,4,2), and its quotient ancestors, by explicit kernel replacement, reflection functors and exact weighted root progressions. Proved/agent, not independently audited; it does not supply universal extraction.
Current general mechanism: [socle-ideal subspace realization](notes/2026-11-11-230925-socle-ideal-subspace-realization.md), Claim 33, describes all modules by subspaces over A/I, with simple-socle quotients corresponding to one-dimensional subspace enlargements. The functor comes from a B-module map with simple kernel and simple cokernel, where B=A/I. [Coupled quotient dimension inequalities](notes/2026-11-12-015923-coupled-quotient-dimension-criterion.md), Claim 34, retain the full effective action and all maps between selected quotient types, and give a sufficient explicit threshold for every large length. An actual socle-ideal example passes the coupled criterion while every single quotient type fails the earlier strict criterion. Universal extraction, the critical cases, and the finite initial range remain open. Proved/agent, not independently audited.
One-sided descent fails: [four-armed-star modules](notes/2026-11-11-233200-simple-quotient-descent-obstruction.md) are arbitrarily large faithful bricks over a distributive minimal-infinite algebra whose every quotient by a simple submodule decomposes. Thus the subspace attack must allow replacement of the quotient data or other constructions; it cannot universally enlarge the current subspace while retaining indecomposability. Proved/agent, not independently audited.
Critical extraction tests: [socle-ideal choice and extension pencils](notes/2026-11-11-235310-socle-choice-and-critical-pencils.md) exhibit a non-Hom-separated simple-socle pencil in A(4,4,2), and show on a minimal-infinite affine D₅ algebra that one socle ideal admits no infinite family with an indecomposable quotient while another does. The successful fixed pencils still miss length residues. The next general issue is compatible change of quotient types, not just pencil existence. Proved/agent, not independently audited.
Exact matrix reduction: [radical-translation elimination](notes/2026-11-12-001203-radical-translation-elimination.md), Claim 35, preserves locality and actual codimension length under a full-translation hypothesis. For the length-15 quotient Q of A(4,4,2), the whole subcategory M/IM∈add Q reduces to Kronecker matrices and has exactly the indecomposable lengths 16n−1,16n,16n+1 (n≥1). Thus arbitrary powers and all Ext coordinates for that Q still cannot fill the gaps. Proved/agent in all characteristics, not independently audited.
Active state: none
Current extraction mechanism: [graded extension quivers](notes/2026-11-12-005655-graded-extension-quivers.md), Claim 36, couple selected quotient types and lift admissible hereditary-quiver configurations with nilpotent endomorphism kernel and actual length weights. For the full quotient category, the extension functor has at most two generators, at Bf and the endpoint of the almost split sequence starting at S. The alternating square shows two limits: its ordinary radical filtration loses representation infinity, and even all selected lists and compatible filtrations together miss every length >11 congruent to 1 or 2 modulo 4. Shifted filtrations restore its pencil but not those lengths. The mechanism therefore requires additional operations or separate arguments; the universal campaign remains unresolved. Proved/agent, not independently audited.
Auxiliary finite-quotient model: the [split census and transfer proof](notes/2026-11-12-003028-split-census-and-bridge-minimality.md) establish 48 indecomposables for A(3,4,2) over every algebraically closed field of characteristic five, and hence minimal infinite type of A(4,4,2) there. The finite F₅ computation is certified; scalar extension and minimality are proved/agent, not independently audited. Other characteristics and the universal extraction step remain unresolved.
Latest finite-type result: [Artin companion and composition-vector transfer](../multiplicative-basis-conceptual-proof/notes/2026-10-23-075402-artin-companions-and-composition-vector-transfer.md), primary claims 13–14 in the conceptual-proof thread. All representation-finite Artin algebras, including mixed characteristic, have composition-vector shortening. Constructing-agent deduction, not independently audited; the representation-infinite campaign is unchanged.

## Owner direction

2026-12-15, after reviewing both representation types (owner direction):

> Good. Don't have to stick to our previous attempts: Just find a simple conceptual proof of no-gap including both rep-fin and rep-inf case which are BGRS-free and other heavy combinatorics structure theory free. Good luck!

Interpretation (agent): the present target includes both representation types over algebraically closed fields. The choice of method is open.

2026-11-11: “Okay set goal by yourself and begin the full resolution campaign of "independent another proof route of no-gap for rep-inf case over alg-closed field".”
Interpretation (agent): pursue the known theorem by an independent route under
the current mandate. The older split proof retains excluded covering inputs and
does not resolve this new proof task; accessibility is optional.


On 2026-10-31, after the audit of arXiv:2610.38813v1 and discussion of its
methods, the owner said: "OK good, start attacking no-gap".
After that checkpoint, the owner continued: "Attack further".
Interpretation (agent): pursue the existing no-gap target using the paper's
replacement mechanism and related constructions; the resulting Artin-scope
deductions do not resolve the remaining perfect-field campaign.

On 2026-10-12 the owner explicitly approved the goal of proving no-gap for
all finite-dimensional algebras over perfect fields and instructed the agent
to start. The [full-resolution mandate](PERFECT-FIELD-CAMPAIGN.md) preserves
all characteristics and nonsplit coefficients. A special case or conditional
reduction does not complete this goal. No manuscript editing or independent
audit was requested; constructing-agent evidence remains labelled as such.

After the finite-type result on 2026-10-12, the owner requested an attack on
the representation-infinite case, explicitly asking for new theory where
needed rather than restricting the investigation to existing general results.
The current scope is no-gap over perfect fields without splitness, with stronger
field scope allowed when the same argument supplies it. That assignment was a directed
investigation, subsequently broadened to the proof campaign above; it supplied
neither manuscript authority nor an independent-audit request.
The owner subsequently explicitly approved attacking Bongartz's ray-standardness
and covering route, while allowing any useful alternative route.

On 2026-10-12 the owner requested an attack on no-gap over perfect fields for
representation-finite algebras, following the modulated-standardness work.
This directed investigation now proves the requested assertion, including
characteristic two and F₂; the same argument also covers imperfect fields.
No manuscript edits or independent audit formed part of that assignment.
The finite-type proof is constructing-agent work, not
independently audited or owner-checked, and no novelty claim is made.

The thread was opened on 2026-09-02 for discussion of Bongartz's no-gap theorem
beyond splitting fields, including artin algebras and abelian length categories.
On that date the owner authorized the broader counterexample-oriented campaign
in CAMPAIGN.md. That historical target is not declared solved or parked by the
present narrower assignment.

## Representation-infinite progress and remaining obstruction

[Artin transfer and coefficient replacement](notes/2026-10-31-075623-artin-no-gap-and-nilpotent-quotient-replacement.md),
Claims 25 and 32: numerical no-gap holds for every radical-square-zero
Artin algebra, including mixed characteristic and imperfect residue fields.
Any Artin algebra with representation-infinite A/(rad A)² has every positive
indecomposable length. This uses the classical ARS separated-algebra functor
and the existing arbitrary-field hereditary-species theorem. Separately,
the paper's local Nakayama replacement extends to a nilpotent ideal with
semisimple coefficient action, including diagonal ideal components; it
preserves composition vectors and gives no-gap when the residue division
rings are central over the residue field. These are constructing-agent
deductions, not independently audited, with no novelty claim. A replacement
retaining two radical layers can retain the characteristic, and ordinary
associated grading can destroy indecomposability; the note gives explicit
obstructions. The remaining higher-radical-product cases are unresolved.

[Nonsplit socle gluing](notes/2026-10-12-135607-nonsplit-socle-gluing-and-the-minimal-infinite-boundary.md),
Claims 8–10: two independent two-sided socle ideals at the same primitive pair
give indecomposables of every positive composition length, over any field.
Over perfect fields this applies whenever any corner eAf is not uniserial as
an endpoint bimodule. It includes all nondistributive algebras and some with
distributive ideal lattices. The proof replaces scalar-eigenvalue comparisons
by a triangular-idempotent argument, and fills complete length intervals.
Constructing-agent proof, not independently audited; no novelty claim.

[Valued species and local algebras](notes/2026-10-12-143834-valued-species-local-algebras-and-weighted-lengths.md),
Claims 11–13: a direct dimension estimate realizes negative fundamental-region
vectors over arbitrary infinite fields; Deng–Xiao supplies the finite-field
case. Reflection functors and a brick self-extension tower then give full
rank-two root realization and composition-vector shortening over every field.
Representation-infinite two-vertex species have every positive length,
including the earlier quaternionic example. The local-algebra dichotomy now
extends to every local Artin algebra by the all-Artin separated construction;
[the extension](notes/2026-10-31-083238-loop-arrow-products-and-two-simple-no-gap.md),
Section 1, strengthens Claim 13. A nonloop arrow bimodule with
valuation product at least four also gives every positive length by a quotient.
These are constructing-agent proofs, not independently audited; no novelty claim.

[Hereditary species and radical-square-zero no-gap](notes/2026-10-12-210444-hereditary-species-and-radical-square-zero-no-gap.md),
Claims 11 and 25: every finite acyclic tensor species over every field has
numerical no-gap; affine species have composition-vector shortening. Every
hereditary or radical-square-zero algebra over a perfect field is therefore
covered; the radical-square-zero conclusion now extends to all Artin algebras
by the transfer above. A strict-polar dimension estimate gives bricks over
infinite fields,
including primitive affine null vectors; the arbitrary-rank graph reduction
uses an exact eight-case integer certificate only for two three-vertex
indefinite path types (76 prefix vectors, 2,339 split inequalities, and proved
unbounded tails). This is constructing-agent work, not independently audited.

[Nonsplit tame-concealed shortening and loop-finite no-gap](notes/2026-10-12-213414-nonsplit-tame-concealed-shortening-and-loop-finite-no-gap.md),
Claims 26–28: preprojective tilts of affine species have composition-vector
shortening in their own simple basis over every field. This settles nonsplit
tame-concealed algebras over perfect fields in all characteristics. Combined
with Skowroński's Artin-scope quotient theorem, it proves no-gap for every
perfect-field **loop-finite** algebra: rad^∞(X,X)=0 for every indecomposable X
in the whole module category. This is not an ordinary-quiver loop condition.
Forms whose geometric blocks are finite type or tame concealed, and torsion-free
covers with loop-finite module category upstairs, are also covered. Wild
concealed species tilts have every sufficiently large composition length.
These are constructing-agent proofs, not independently audited or owner-checked.

[Three-simple triangular algebras](notes/2026-10-12-221029-three-simple-triangular-algebras-and-cubic-relations.md),
Claim 29: no-gap holds for every triangular perfect-field algebra with at most
three simples, including all wild concealed algebras in that rank. A partial
small-valued three-vertex relation either forces finite type or gives a geometric
affine-E₆ tame-concealed form. Thus only rank at least four remains in the
wild-concealed finite-initial-range problem. Constructing-agent proof, not
independently audited. The note also gives a three-simple minimal wild hereditary
algebra over every finite field: the split Happel–Unger primitive-vertex deletion
theorem therefore cannot be extended verbatim to perfect-field species. This is
an obstruction to that auxiliary reduction, not to no-gap.

[Cubic-layer covers and loopless two-simple algebras](notes/2026-10-12-223347-cubic-layer-covers-and-loopless-two-simple-algebras.md),
Claims 30–31: every perfect-field algebra with at most two simples and no
ordinary-quiver loops has no-gap, including oriented two-cycles. A genuine
integer cover of A/(rad A)³ provides a reusable three-object infinite-type
witness criterion. Small return layers in the two-cycle instead force radical
cube zero and finite type. These are constructing-agent results, not
independently audited; the original algebra need not be graded.

[Loop-arrow products and two-simple no-gap](notes/2026-10-31-083238-loop-arrow-products-and-two-simple-no-gap.md)
strengthens Claim 30. With at most one looped vertex, one-way nonloop arrows
give no-gap without a Loewy-length bound, and radical-cube-zero algebras give
no-gap even with arrows in both directions. Radical-cube-zero algebras with
invertible nonloop arrows are also covered when both vertices have loops.
The new mechanisms are a four-object hereditary affine quotient of the actual
cubic cover, a Dynkin flag comparison for zero loop-arrow products, and free
walk groups for the remaining invertible cubic relations. These are
constructing-agent proofs, not independently audited; no novelty claim.

A possible counterexample over a perfect field now reduces to a basic connected
minimal representation-infinite algebra with at least two simples, uniserial
corner bimodules, nonzero radical square, Dynkin separated species, and failure
of loop-finiteness. It has no indecomposable projective-injective. If triangular,
it has at least four simples. With two simples it either has loops at both
vertices and one-way nonloop arrows, or exactly one looped vertex, invertible
arrows in both directions, and nonzero radical cube. A two-simple cubic
counterexample must have loops at both vertices and a one-way double-valued
arrow; the coupled loop-action and two-sided flag cases remain unresolved.
Each loop block has rank at most one, and the general reduction allows only
nonloop valuation pairs
(1,1), (1,2), (2,1), (1,3), (3,1). At least one vertex division ring must have
center strictly larger than k; the restriction remains after enlarging k to a
central coefficient field lifting Z(A)/rad Z(A). It has only finitely many
nonfaithful indecomposables, all shorter than the missing length. This is a
necessary form, not a resolution of the remaining configurations and relations.

Every remaining minimal counterexample is therefore covered by the finite
Hom-separated torsion-half description of its whole module category;
primary claim [multiplicative-basis-conceptual-proof:15](../multiplicative-basis-conceptual-proof/CLAIMS.md#15-finite-ideals-and-hom-separated-finite-torsion-gluing).
Claim 10 realizes semisimple extension-matrix layers with the ACTUAL endpoint
lengths. Claim 14 shows that any connected indefinite species layer, in arbitrary
rank, gives every sufficiently large multiple of its endpoint-length gcd. Coprime
weights give all sufficiently large lengths; no single large-valued arrow is
required. Affine subproblems can still have persistent weighted residue gaps.
Existence of a sufficient subproblem, interactions across radical layers, and
all smaller lengths remain unresolved. Earlier one-pair Ext-top detection
failures still apply.

## Ray and covering route: central coefficients and rank-one center twists

[Nonsplit covering and coefficient structure](notes/2026-10-12-152207-nonsplit-covering-transport-and-coefficient-ray-structure.md),
Claims 15–18, proved/agent and not independently audited:

- Torsion-free Galois pushdown preserves composition length, indecomposability,
  residue endomorphism division rings and almost split sequences over every
  field. If the connected orbit algebra is representation-infinite, lengths
  upstairs are unbounded; density of pushdown is not needed.
- Bongartz's branch in which all finite convex pieces upstairs are
  representation-finite now works over arbitrary fields, once the indicated
  cover and finite-convex exhaustion exist.
- With invertible arrow bimodules and uniserial endpoint corners over a perfect
  field, local corners are truncated skew-polynomial rings, other corners are
  one-sided cyclic, and splitting preserves distributivity after basic reduction.
  Multiplicity-free coefficient types give a twisted modulated ray form;
  repeated types and cocycle normalization remain outside that argument.
- If A/rad A≅D^n for one central division k-algebra D, then A=D⊗B with B split.
  For distributive minimal-infinite A, classical standardness of B gives
  A≅D⊗kP and an interval-finite free cover. The residual small-valuation reduction
  forces this uniform situation whenever all vertex division rings have center k.
[Absolute models and central-division no-gap](notes/2026-10-12-163622-absolute-models-and-central-division-no-gap.md),
Claims 20–23, now closes the central-coefficient infinite-convex-piece branch:

- Primitive Galois-invariant geometric indecomposables descend over perfect
  fields with endomorphism residue k; this includes all geometric directed
  modules. Split geometrically tame-concealed algebras realize every geometric
  indecomposable composition vector absolutely over k, including imaginary
  vectors built in exceptional tubes rather than requiring rational homogeneous
  tubes.
- Over every field, split representation-infinite algebras have modules of every
  positive length with End/rad=k. The proof retains Bongartz's cover and uses
  prime-field models, Schurian quotient descent, and the new terminal theorem.
- Over every field, no-gap holds when all simple endomorphism division rings
  are central over k, without assuming that they are equal. Representation-
  infinite algebras in this class have every positive length. Constant division
  extensions D⊗B of split algebras likewise satisfy no-gap, even with a larger
  or inseparable center for D.

[Unwinding center holonomy](notes/2026-10-12-171433-unwinding-center-holonomy-and-monomial-species.md),
strengthened Claim 19 and new Claim 24:

- A torsion-free cover with one compatible central coefficient field upstairs
  gives no-gap, without interval-finiteness or convex-exhaustion assumptions.
- For invertible-arrow species, center-homogeneous relations can be chosen.
  If the action on centers along closed walks factors through a torsion-free
  quotient of that presentation's walk group, no-gap follows over every field.
  This covers all monomial species with invertible arrows, without requiring
  unbounded admissible walks, and nonmonomial twisted incidence examples.

All these are constructing-agent results, not independently audited; no novelty
claim. Repeated types need not be normalized when the covering criterion applies.
The remaining rank-one step is existence of a suitable torsion-free factor of
center holonomy, or a replacement argument when it is unavailable. Genuine
valuations (1,2)/(1,3) still require a suitable general covering or quotient
construction, but the nonsplit tame-concealed terminal theorem is now available
in Claim 26. Arbitrary scalar-extension preservation of minimality is not
asserted. A finite center-unwinding cover is not a replacement for the
module-stabilizer condition: a semilinear order-two action on the bipartite
square has a stabilized brick whose pushdown is two copies of a length-two
module. [The exact obstruction](notes/2026-10-12-210444-hereditary-species-and-radical-square-zero-no-gap.md),
Section 8, holds already over R; it is not a no-gap counterexample.

## Finite-type answer

[Finite-type no-gap for Artin algebras](../multiplicative-basis-conceptual-proof/notes/2026-10-23-075402-artin-companions-and-composition-vector-transfer.md):
for every representation-finite Artin algebra A,
and every nonsimple indecomposable X, there are an indecomposable Y and a simple
S with [X]=[Y]+[S] in K₀(mod A). In particular l(Y)=l(X)−1. This is a
composition-vector assertion, not an assertion that Y is a submodule or
quotient of X.

The primary existing catalog entries are
[multiplicative-basis-conceptual-proof:13–14](../multiplicative-basis-conceptual-proof/CLAIMS.md#13-artin-graded-companions-and-finite-representation-directed-grading-intervals):
Iyama's graded companion is defined over R/rad R and preserves composition
multiplicities by an R-length calculation. Its field factors are covered by
the [arbitrary-field theorem](notes/2026-10-12-132848-finite-type-no-gap-over-arbitrary-fields.md):
a finite integer-cover interval is representation-directed; Dräxler shortens
modules there when |k|>2, and coprime finite-field extension handles F₂.
The proof requires neither standardness of A nor perfectness nor BGRS.

With actual modulated standardness and |k|>2, pushdown instead gives an
indecomposable submodule or quotient of X of length one less. Hence every
indecomposable is accessible. By the earlier standardness result this applies
to all representation-finite algebras over perfect fields of characteristic
not two; primary catalog entry multiplicative-basis-conceptual-proof:12.

## Conventions and remaining scope

- Modules are finitely generated left modules; over a field they are finite-dimensional.
- Length always means composition length, not k-dimension.
- Split means every simple has endomorphism ring k.
- Accessible means simple, or recursively having an accessible submodule or
  quotient of composition length one less.
- Universal no-gap for arbitrary Artin algebras remains unresolved here.
  The finite-type case is settled at proved/agent over all Artinian coefficient
  rings, as is the radical-square-zero case in either representation type.
  The remaining general question is representation-infinite with nonzero
  radical square and a representation-finite first radical quotient.

## Other current theory

- Bongartz proves split-field no-gap, including the corresponding abelian
  k-linear length-category statement with End(S)=k; catalog claim 1.
- The Hom-finite length-category formulation reduces to artin algebras;
  claim 3, inherited proved/agent.
- The finite-field Galois-orbit length formula remains useful for nonsplit
  representation-infinite work; claim 4.
- Deng–Xiao's valued-root theorem is now source-checked. Composition-vector
  shortening holds for hereditary and radical-square-zero algebras over finite
  fields, including representation-infinite type; claim 5.
- Dräxler's source theorem is stronger than numerical no-gap and has no
  splitness hypothesis; claim 7, primary source checked again in this run.

## Historical computations and durable obstructions

The older F₂ descent search found no gap in its closed bounded strata. These
are no longer a finite-type counterexample frontier: the new proof covers that
whole class. Preserve the [results record](../../results/no-gap-indecomposable-lengths/descent-stratum-monomial-n-le-4.md)
and programs `experiments/no-gap-indecomposable-lengths/descent_candidates.py`
and `descent_gap_search.py`; no new computation was run in this investigation.

The [AR-adjacency probe](notes/2026-09-02-214846-proof-status-for-representation-finite-artin-algebras.md)
refutes the specific H1 and Hw adjacency-shortening hypotheses in its recorded
finite scope. It does not refute every possible argument using AR theory;
the new proof in fact uses the full categorical radical and graded realization.

Ringel's F₂ three-subspace example refutes the submodule/quotient strengthening,
not numerical no-gap. The new finite-field descent transports composition
vectors, not selected injections or surjections, so it respects this boundary.
The Moore–Schmidmeier Swiss-cheese example concerns holes in dimension types
inside an exact category, not a length gap in an abelian category.

## Current opportunities

- The [finite syzygy presentation model](notes/2026-11-12-025117-finite-syzygy-presentations-and-effective-orbits.md)
  describes modules as cokernels of embeddings L→rad P, with L over the
  finite socle quotient and P projective. Length is l(P)−l(L) on each
  open embedding space. Its sufficient orbit-dimension criterion removes
  ineffective target transformations and nilpotent stabilizers. However,
  [A(4,4,2) has seven possible indecomposable syzygy types and a positive-definite effective form](notes/2026-11-12-025921-positive-definite-syzygy-form-at-infinite-type.md)
  in every characteristic. Representation infinity therefore does not force
  a nonpositive vector of this form. Exact replacement of L, or further
  control of object-dependent stabilizers, remains necessary; injectivity
  and locality cannot be inferred from length additivity.
  The [radical/top subspace model](notes/2026-11-12-031103-radical-top-subspaces-and-length-intervals.md)
  removes the full square-zero ideal of maps from the top into the radical
  and gives an exact length interval for each indecomposable radical.
  Over a finite socle quotient those intervals cover only bounded lengths;
  arbitrarily large modules require local stabilizers for mixed radicals
  with arbitrarily many summands. General length interpolation remains open.
  [Mixed-radical normalization in A(4,4,2)](notes/2026-11-12-033639-mixed-radical-normalization-and-dynkin-reduction.md)
  now retains the coupled radical action through explicit matrix elimination:
  isotypic radicals give only lengths at most nine, while the entire selection
  add(X₁⊕Y₂⊕Y₃⊕Z₃₂) reduces to a subproblem of Dynkin E₆ and is finite.
  Further extraction must change the selected types; repeating these blocks
  cannot produce the required infinite family.
- A Gabriel–Roiter approach must use more than the existence of indecomposable
  extensions between accessible end modules. The [Kronecker extension calculation](notes/2026-11-12-022440-indecomposable-extensions-at-special-parameters.md)
  gives fixed accessible ends of lengths 2n−1 and 1 whose indecomposable
  middle terms occupy a dimension-two locus in an (n+1)-dimensional Ext space.
  Generic extensions decompose. These inclusions are not Gabriel–Roiter;
  interpolation using that stronger condition remains open. Recursive
  Gabriel–Roiter decomposition alone supplies no length-one shortening.
- The [ordinary triangular-algebra realization](notes/2026-11-12-021011-triangular-realization-and-corner-obstruction.md)
  retains the full socle-extension problem as a subcategory with projective
  Γ-part and marked surjectivity. Original length is a zero/one corner weight.
  Any use of ordinary AR or root theory there must preserve those restrictions:
  taking the length corner itself can turn a length-2n indecomposable into
  n length-two summands, already for the Kronecker algebra.
- For a route through one-parameter families, allow modifications that lose
  the parameter action and control their ordinary A-endomorphism rings.
  [All parameter-stable lattice subquotients of the Kronecker generic pencil](notes/2026-11-12-015033-parameter-stable-lattice-obstruction.md)
  miss every odd indecomposable length above one, even with arbitrary lattice
  rank. Ordinary A-submodules recover those lengths. This rules out a universal
  interpolation step confined to parameter-stable lattice flags.
- Extend the replacement method to interactions involving successive radical
  layers while preserving indecomposability and composition length. The
  recorded two-layer boundary-category comparison fails in mixed characteristic,
  and ordinary associated grading can decompose an indecomposable. Neither is
  a substitute for a full comparison with nilpotent kernel.
- Attack higher products and relations in the remaining nonlocal, non-loop-finite
  minimal-infinite uniserial-corner class with Dynkin separated species. A
  representation-infinite first radical layer or a tame-concealed quotient is
  now sufficient for all lengths.
- Use the actual cubic quotient and its integer cover to seek infinite finite-
  support pieces. Three-object witnesses suffice but are not necessary; the
  four-object loop-arrow affine witness is now available. The unresolved
  two-simple cubic case has a double-valued arrow and loops at both ends:
  a commuting-square relation can invalidate the proposed hereditary quotient,
  while two-sided zero-action flags need not be Dynkin and change length weights.
- Use the finite extension-matrix description beyond single-pair detection:
  the indefinite-species weighted-length theorem is available, but does not supply the needed
  subproblem, handle every affine weight pattern, or fill all small lengths.
- Seek actual length-preserving quotients or realizations reaching the hereditary
  or newly settled tame-concealed classes. Arbitrary tilted algebras and
  extension embeddings with nonconstant endpoint-length weights remain outside
  these assertions.
- For the remaining rank-one minimal-infinite algebras, seek a center-homogeneous
  presentation whose center holonomy factors through a torsion-free quotient,
  or handle nontrivial center action carried by torsion in the presentation group.
  Do not substitute Galois-stable minimality for ordinary minimality.
- For nonsplit wild concealed algebras with at least four simples, address the
  finite initial range left by eventual no-gap. The algebraically closed case
  is now covered independently by Claim 37. Seek a quotient reduction allowing
  small valued hereditary terminals; the unqualified split vertex-deletion
  theorem is false over perfect fields. The affine root-basis proof does not
  shorten arbitrary indefinite imaginary roots in a tilted simple basis.
- Develop a replacement for center transport along invertible arrows in genuine
  small-valued species. Finite-support quotients remove the convex-piece issue
  once a torsion-free cover with a common central coefficient field exists.
- Investigate the stronger generated/cogenerated shortening question separately;
  neither numerical no-gap nor the F₂ descent proves it.
