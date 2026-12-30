# Free-choice campaign on the non-stable brick conjectures

Date: 2026-09-22T21:47:40+09:00
Agent: /root
Status: historical allocation; superseded by the November 10 mandate; no full target resolved

Linked claim references in this file use the current catalogs. Unlinked
claim numbers in the prose follow the catalogs before 2026-10-07. The
[curation note](notes/2026-10-07-075737-claim-catalog-curation.md) maps them;
the brick-BT network claims formerly here, and their proof work, are now in
[brick-semibrick-bicompact](../brick-semibrick-bicompact/LEDGER.md) and
[asai-bicompact](../asai-bicompact/LEDGER.md). The earlier
[curation note](../brick-semibrick-bicompact/notes/2026-10-07-075737-claim-catalog-curation.md)
maps its own former numbers.

## September 28 pivot to the brick-BT implication network

At 2026-09-28T21:22:06+09:00 the owner redirected the campaign away
from ordinary rigid-brick finiteness and clarified that the scope is
conjectures logically connected to brick Brauer--Thrall, rather than
only brick BT itself. Proofs and certified counterexamples are both
authorized. This supersedes the earlier positive-proof-only direction
and the initial rigid-brick allocation; it does not add new targets or
change the field scope or full-resolution completion requirement.

The owner then explicitly requested a goal and authorized the attack to
begin. An unbudgeted active goal now records the finite-size criterion
below, with a full-scope proof or certified counterexample required for
completion. The prior rigid-brick goal is not the current goal.

The lead's first allocation after this pivot is finite-size semibrick
uniqueness: if A has n simple-module classes and those simples form its
unique n-element semibrick, prove that A is brick-finite, or refute that
implication. Its logical connection is

    second brick BT => Enomoto's infinite-semibrick conjecture
                    => finite-size semibrick uniqueness criterion.

The source is Mousavand--Paquette, arXiv:2407.20877v2, introduction
lines 227--241. [brick-semibrick-bicompact:36](../brick-semibrick-bicompact/CLAIMS.md#36-extension-dimensions-at-a-submodule-of-a-brick)
supplies the existing quotient and corner reductions. The first proof
test uses the cardinality hypothesis itself to extend semibricks or
control their perpendicular categories. An argument must use more than
E-finiteness and openness of the brick orbits. No full resolution is
claimed by this reallocation. Other already recorded nodes in the
logical network remain available for a substantive pivot; ordinary
rigid-brick finiteness is set aside as the primary target.

The [first extension-fibre checkpoint](notes/2026-09-28-215823-canonical-extension-fibres-and-semibrick-uniqueness.md)
gives a numerical test requiring no ordinary rigidity: for a brick B and
a proper nonzero radical or socle layer N, a positive value of
dim Ext^1(B/N,N)-dim End(B/N)-dim End(N)+1 produces an infinite
semibrick containing B, with the same layer and quotient. Under the
finite-size hypothesis every such value is zero, as are the analogous
isotypic socle tests. The [arbitrary-cut strengthening](notes/2026-09-29-071927-arbitrary-extension-cuts-and-moving-submodules.md)
now identifies this excess with the dimension of the fixed-endpoint
submodule locus inside B. At every proper nonzero cut it is at most
dim Hom(N,B/N); exceeding that bound constructs an infinite semibrick.
For the reduced torsion class with no semibrick pair, fixed endpoints
allow at most one brick middle term up to isomorphism. Endpoint sizes
and successive extension lengths remain unbounded by these arguments.
These are proved/agent results without independent audit, not a full
resolution. General descent preserving the finite-size hypothesis
has not been established either.

The [quotient-size checkpoint](notes/2026-09-28-222528-brick-finite-quotients-bound-brick-dimensions-and-action-ranks.md)
adds Claim 54: a brick M has dim M<=c dim(IM) if A/I is brick-finite
and IM!=0. In a minimal counterexample, every vertex dimension and
every nonzero algebra-action rank of a faithful brick are at least a
fixed positive fraction of dim M. Infinitely many bricks with one
bounded vertex component would already give an infinite semibrick.
The uniform constant uses Claim 27 and is existential. All dimensions
may still grow proportionally, and small faithful quotients have not
been shown to remain bricks. This is proved/agent, not independently
audited; the unbudgeted goal remains active and unresolved.

The [corner comparison](notes/2026-09-29-032206-corner-endomorphisms-and-top-socle-boundaries.md)
in Claim 58 controls the additional endomorphisms after restriction by
the top and socle at the deleted vertices. A quadratic endomorphism
estimate for the corner then bounds brick dimensions in terms of those
multiplicities. Such an estimate is proved for representation-finite
corners, products of local algebras, and now
[brick-finite radical-square-zero algebras](notes/2026-09-29-073425-quadratic-endomorphism-bounds-for-radical-square-zero.md),
including representation-infinite ones. The
[central and socle reduction theorem](notes/2026-09-29-045150-central-and-socle-reductions-for-endomorphism-bounds.md)
preserves and reflects it under central nilpotent quotients and
projective-injective socle quotients, with explicit constants. It is
still not established for a general brick-finite corner.
Where it applies, an unbounded family must
have linearly growing deleted top/socle multiplicities. This sharpens
the remaining regime without excluding proportional growth or resolving
the goal. The [wide-generator consequence](notes/2026-09-29-040737-simple-top-and-socle-detect-wide-finite-generation.md)
also supplies finite intrinsic projective generators with dimension
bounds when the semibrick has zero deleted top and socle. The
argument is proved/agent, not independently audited.

The [bounded-rank transfer](notes/2026-09-28-230535-bounded-rank-maps-and-semibricks-modulo-a-finite-module.md)
adds Claim 55: an infinite family of ordinary bricks orthogonal modulo
maps through one fixed finite module already forces an infinite
ordinary semibrick. Finite quotient profiles give a cardinality bound
for such families under the finite-size hypothesis. The remaining
construction must provide ordinary bricks with this quotient
orthogonality; division endomorphism rings only in the stable category
are insufficient. This is proved/agent, not independently audited,
and does not resolve the goal.

The [all-wide proof pass](../brick-semibrick-bicompact/notes/2026-09-28-235628-e-finiteness-bounds-wide-projective-generators.md)
now proves finiteness of the wide subcategories whose intrinsic
projective generator has ambient projective dimension at most one,
and dually for injective cogenerators, under E-finiteness alone.
Four-target Claim 146 bounds those generators; Claim 91 now has one
finite exceptional set for all these reductions simultaneously.
The remaining proper wide categories lie beyond both homological
conditions. This is proved/agent, not independently audited, and
does not resolve any full target or complete the active goal.

The [bounded-witness extension](../brick-semibrick-bicompact/notes/2026-09-29-002322-bounded-stable-witnesses-from-intrinsic-wide-generators.md)
in Four-target Claim 147 now applies to every sufficiently large brick
under the all-wide hypothesis. It gives a stable submodule R and
quotient Q of dimension at most dim A with nonzero Ext^1(R,B) and
Ext^1(B,Q), using the ordinarily rigid intrinsic generators. One finite
witness set suffices. The remaining task is to exclude an infinite
family sharing fixed R,Q; its Hom-perpendicular intersection is not
automatically wide. This is proved/agent, not independently audited,
and the full goal remains active.

The [faithful two-witness obstruction](../brick-semibrick-bicompact/notes/2026-09-29-004603-two-sided-stable-witnesses-do-not-give-wide-descent.md)
now rules out repairing that closure step using faithfulness and the
two nonzero Ext groups alone. Both minimum stable witnesses occur
for the existing faithful brick over a brick-finite algebra, while
their intersection is not wide and its wide closure is mod A.
The required new input is the infinite family of unbounded dimension;
the finite example does not provide it. Four-target Claim 89 records
this proved/agent obstruction, with QPA checks over Q, F_2 and F_3.

The [bounded-generation checkpoint](notes/2026-09-29-011953-bounded-generation-and-growth-in-brick-chains.md)
adds Claim 56. Under the all-wide hypothesis, a monobrick chain with
bounded successive cokernels has bounded total growth; dually for
epibrick chains. Large bricks require large proper brick submodules
and quotients. Under finite-size uniqueness alone, an infinite
bounded-step chain yields a finite semibrick with a non-functorially-finite
generated torsion or torsionfree class. The remaining gap is to exclude
that class under uniqueness, or to obtain bounded-step ordinary
monobrick or epibrick chains under the all-wide hypothesis.
This is proved/agent, not independently audited, and the exact goal
remains active and unresolved.

The [open-locus checkpoint](notes/2026-09-29-013801-open-wide-loci-and-bounded-semibrick-extraction.md)
adds Claim 57: failure of open membership for a finite-semibrick
filtration category in dimension d yields an infinite semibrick with
new members of dimension at most d. Brick-discreteness is equivalent
to openness of all wide loci, and likewise of all torsion and
torsionfree loci. Under uniqueness, every finite-semibrick complete
model consequently has no infinite continuous PI quotient.
An arbitrary infinite non-PI model remains possible in the argument;
openness alone gives no finite generator or the required torsion
approximations. This is proved/agent without independent audit,
and the full goal remains active.

The [finite reflection checkpoint](../brick-semibrick-bicompact/notes/2026-09-29-022547-finite-wide-reflections-without-projective-dimension-bounds.md)
strengthens Four-target Claim 136: finite universal extensions and their
size bounds need no projective-dimension assumption. Wideness of the
perpendicular is equivalent to vanishing of an explicit Ext^2 defect;
when it holds, the finite model, rank drop and canonical torsion-pair
transport follow. Universal extensions by one fixed finite wide block
always terminate, so this construction cannot supply an infinite
monobrick chain under the all-wide hypothesis. The finite-generator
step under uniqueness and the general wide condition remain open.
This is proved/agent without independent audit, not a full resolution.

The [faithful perpendicular obstruction](../brick-semibrick-bicompact/notes/2026-09-29-030151-faithful-wide-generators-can-have-nonabelian-perpendiculars.md)
shows that faithfulness and the global all-wide hypothesis do not
make this perpendicular abelian, even up to a nonexact equivalence.
The finite reflector always supplies an exact projective generator,
but its exact Grothendieck group can retain every ambient rank.
The example is already brick-finite; it refutes this reduction
shortcut and supplies no infinite family. Its all-field proof is
proved/agent, with QPA checks over Q, F_2 and F_3 and no independent
audit. The full goal remains active and open.

The [maximal-semibrick completion](../brick-semibrick-bicompact/notes/2026-09-29-043006-maximal-semibricks-can-have-nonabelian-perpendiculars.md)
strengthens this obstruction in characteristics zero, two and three:
a maximal rigid semibrick with faithful sum still has a nonabelian
perpendicular. Its ambient exact Grothendieck-group image has rank
four, whereas a wide reduction would have rank three. An exact
tilting-completion and reject-filtration certificate establishes
maximality without enumerating bricks. Thus maximality alone cannot
close the wide-descent gap. This is proved/agent with QPA support,
not independently audited, and does not resolve the campaign target.

The [maximal-semibrick reduction](notes/2026-09-29-034627-maximal-semibrick-intervals-and-finite-generators.md)
in Claim 59 shows that, under uniqueness, finite generators for the
wide categories of finite maximal semibricks would give the all-wide
approximation condition. Maximality is equivalent to a precise nesting
of the two generated torsion pairs and yields a wide interval. The
canonical middle-factor functor has a dimension bound but can be
neither ambient adjoint, already for the quiver 1 -> 2. The remaining
step is to prove finite generation for these maximal semibricks.
The [simple-top/simple-socle test](notes/2026-09-29-040737-simple-top-and-socle-detect-wide-finite-generation.md)
reduces that step to bounding filtered modules with one-dimensional
total Hom in each direction. Failure supplies unbounded intrinsic
Loewy length and a linear endomorphism bound, with fixed intrinsic
top and socle types. These witnesses need not be ordinary bricks.
The all-wide implication to brick-finiteness would still remain.
This is a proved/agent reduction without independent audit, not a
resolution of either implication. The exact goal remains active.

The [stability certificate theorem](notes/2026-09-29-052403-stability-certificates-for-maximal-semibricks.md)
adds Claim 60. For a finite maximal semibrick, simultaneous stability,
left finiteness and right finiteness are equivalent, without assuming
E-finiteness. Its stability weights form one presilting cone. An
explicitly bounded integral weight witnesses success; a signed
dimension-vector relation using at most n-rho+1 proper brick
submodules witnesses failure, where rho is the rank of the
semibrick's dimension vectors. Under uniqueness, absence of all
these certificates is equivalent to the all-wide approximation
condition. The [rank-two argument](notes/2026-09-29-053153-rank-two-uniqueness-forces-stability-and-wide-approximation.md)
excludes failure in rank at most two: instability of a nonsimple
brick produces a forbidden semibrick of two nonsimple bricks.
Thus U(A) implies all-wide approximation in those ranks. The
[relative refinement](notes/2026-09-29-055805-relative-instability-and-large-semibricks.md)
now proves two-sided finiteness of an (n-1)-element semibrick
whenever an (n-2)-element subset is both left and right finite.
Weights from its two finite torsion endpoints can be interpolated
to vanish on the remaining brick. Instability would produce a
forbidden n-element semibrick while preserving the subset;
the ordinary-simple subset case uses the rank-two corner.
Thus every one-element deletion of a failing (n-1)-element
semibrick must itself fail left finiteness or right finiteness.
The unrestricted higher-rank implication and the separate
implication to brick-finiteness remain open. These are
proved/agent, not independently audited, and do not complete
the goal.

The [silting-heart reduction](notes/2026-09-29-062036-hom-perpendiculars-as-torsion-classes-in-smaller-algebras.md)
adds Claim 61. For an r-element left finite semibrick S, its
two-sided Hom-perpendicular is equivalent, with all Hom spaces
preserved, to ^perp(DN) over a finite algebra B with n-r simple
classes and a finite defining module DN. The construction gives
linear dimension comparisons and a finite socle test for maximality.
If S contains a nonsimple member and U(A) holds, the reduced
torsion class has no (n-r)-element semibrick. When r=n-2, this
is a two-simple torsion class with no semibrick pair. If S is
also right finite, the [finite-generator strengthening](notes/2026-09-29-064428-finite-generators-for-semibrick-perpendicular-models.md)
makes both its common perpendicular and the reduced torsion
class functorially finite. In the two-simple case every brick
is now [stable and left finite](notes/2026-09-29-065540-two-simple-torsion-classes-without-semibrick-pairs.md),
and the contained torsion classes form a chain with functorially
finite compact members. Finiteness of that chain remains unproved.
The reduced class is not the whole of mod B, and U(B) has not
been established. These are proved/agent
reductions of the extension problem, without independent audit;
they do not complete the campaign.

The September 28 forward-citation check of arXiv:2407.20877v2 completed
both Semantic Scholar and OpenAlex pagination, returning eleven distinct
works. The recent E-infinite theorem is already audited in this campaign;
the relevant other follow-ups have entries in the current source map.
The withdrawn semibrick proof remains excluded. Citation-graph completion
does not assert exhaustive coverage of the literature.

## September 28 owner resumption

The owner resumed a campaign to resolve brick-related conjectures and
explicitly delegated selection of the goal. The active goal is to resolve
one of the eight existing non-stable targets at the full scope below.
The initial allocation is ordinary rigid-brick finiteness: for every
finite-dimensional algebra A over an algebraically closed field of any
characteristic, finitely many bricks B with Ext^1_A(B,B) nonzero imply
brick finiteness. Pivots among the existing eight nodes remain allowed.
The prior positive-proof direction, field scope, stable-target exclusion,
and completion criterion persist. This resumption supersedes the
September 24 pause. No manuscript edits or new thread are authorized.

The audited E-infinite theorem forces any counterexample to be E-finite.
The first attack seeks global control of mutation walls beyond the
recorded rank-three case, using rigidity and integral completeness.
Earlier agent proofs remain inputs at their recorded status; independent
proof audits remain deferred under standing research conventions. Narrower results or
new reformulations do not complete the goal. Return conditions remain
resolution, an owner dependency, a precise obstruction or clearly
diminishing expected value.

The [first proof checkpoint](../brick-semibrick-bicompact/notes/2026-09-28-182124-bounded-stable-quotients-detect-failure-of-tau-rigidity.md)
strengthens Four-target Claim 126: the least-dimensional quotient
detecting failure of tau-rigidity is stable; for a rigid source it is
annihilated by the right socle of A and uniformly bounded in dimension.
Thus one finite set detects every rigid source under the campaign
hypothesis. The remaining step is to control the source bricks sharing
a fixed witness. No finite reduction containing those sources has been
obtained. This is proved/agent and has not been independently audited;
it does not resolve any full target.

The [extension test](../brick-semibrick-bicompact/notes/2026-09-28-191702-faithful-stable-bricks-do-not-repair-universal-extension.md)
now has a faithful stable-source obstruction. A rigid brick's universal
extension by its unique minimum stable witness need not remain rigid,
even when the extension has projective dimension one and zero Ext to
that witness. The proof is field-independent; QPA checks pass over
Q, F_2 and F_3. The example is E-infinite and has infinitely many
nonrigid stable bricks. Thus it does not refute the campaign conjecture
or the same extension step with the global campaign hypotheses added.

## September 28 literature update

The owner-requested [audit of arXiv:2609.31417v1](notes/2026-09-28-111235-mousavand-paquette-e-infinite-stable-brick-audit.md)
establishes the E-infinite stable-family theorem at proved/literature.
The generic-grain-to-fixed-dimension-family step now needs no E-tameness;
combining the source with Four-target Claim 137 also removes E-tameness
from its rank-three ordinary rigid-brick finiteness conclusion. These
combinations retain their existing agent-proof dependencies. The earlier
checkpoint descriptions below retain their dated scope; current Claims
137 and 139 and both ledgers incorporate the stronger consequences.
All eight unrestricted targets remained open at that audit; the owner subsequently resumed the campaign as recorded above.

## September 24 pause and handoff (historical)

At 2026-09-24T10:46:26+09:00 the owner explicitly paused the campaign
and requested cleanup after reviewing the low likelihood of a full
resolution with the approach then in use. That pause required new owner
direction before resumption; the September 28 instruction supplies it.
All eight full targets remained open at the pause. The goal service then
reported no current goal. A new active goal now records the resumption.

The latest mathematical checkpoint is `59365ed03`, which records
Claims 141 and 145: E-finiteness gives presilting generators for
all two-term thick subcategories and finite-dimensional universal
localizations determined by at most n original maps. The proofs remain
proved/agent, not owner-checked. Claims 139--144 preserve the preceding
large-module results and their limitations.

The main unresolved step is existence: brick infinitude has not been
shown to force a generic grain or a missing integral g-vector. General
large silting epimorphisms have not been reduced to universal localization;
finite height has not yielded finitely many incomparable categories.
No full proof is close to completion in the present record. If the
owner resumes the campaign, a suggested first step is an independent
audit of the strongest agent proofs followed by selection of one
specific missing implication, rather than further equivalent reformulations.

All brick research changes were committed before cleanup. No campaign
job remains running from this session, and this cleanup produces no
data files. Shared Keller formalization and magnitude manuscript work
is unrelated and must be preserved.

## Research position before the pause

The activity and goal-status statements below describe earlier
checkpoints; the September 28 resumption controls current authorization.

At 2026-09-23T20:10:18+09:00 the owner resumed the positive-proof campaign
and authorized the large-module and functor-category direction discussed
in the preceding review. The goal tool was reactivated at that time. The full target,
field scope, source exclusions and completion criteria are unchanged.
The first allocation is the all-wide question via finite-dimensional
detection in coproduct-closed wide subcategories of Mod A. Relative
coherent-functor quotients and generic extraction are competing mechanisms;
the previous single-algebra Asai construction remains set aside.

The immediate proof test is whether the all-wide approximation hypothesis
excludes the nonzero category beta(lim f) with zero finite-dimensional
part arising at a locally maximal torsion class. The existence and
properties of that category are literature inputs, not a resolution.
Sentieri's 2405.05635 join-irreducibility preprint is withdrawn for a gap
and is not a theorem input. His published 2011.09253 brick-Auslander
theorem, Angeleri Hugel--Sentieri 2304.00845v1, the cosilting correspondence
2403.00475v1 and Schlegel 2606.23297v1 are the starting sources.

The first large-module proof checkpoint is
[the generic-grain argument](../brick-semibrick-bicompact/notes/2026-09-23-203811-endofinite-cogen-rigidity-produces-an-integral-missing-weight.md):
every generic grain yields an integral missing g-vector and an infinite
semibrick via its endomorphism-ring Euler functional. This proved/agent
bridge works for noncommutative endomorphism division rings too. The live
gap is now endofinite extraction under the residual E-finite or all-wide
hypotheses. An arbitrary cosilting boundary is insufficient: Ringel's wild
hereditary preprojective boundary contains no generic module. This
checkpoint is partial progress and does not complete the campaign.

The [ordinary-rigidity audit](../brick-semibrick-bicompact/notes/2026-09-24-023802-ordinary-rigidity-and-generic-grain-detection.md)
tests a different target through this bridge. For a generic module N,
ordinary self-extension vanishing and id_(A/ann N) N<=1 suffice. The
dimension condition is substantive: a faithful generic brick over a
15-dimensional algebra, with endomorphism field k(x,y), has no
self-extensions but has a finite submodule X with Ext^1(X,N)!=0.
The example and proof work in every characteristic and explain the
failure of the truncated Euler functional without the stronger condition.
They refute only the proposed intermediate implication. No conjecture is
settled, and neither large-module existence nor the dimension bound has
been obtained from cofinite rigidity of the finite-dimensional bricks.

The subsequent [pp-subgroup refinement](../brick-semibrick-bicompact/notes/2026-09-23-205335-scattered-pp-subgroups-in-a-grain-force-generic-extraction.md)
shows that an infinite grain with no dense pp-subgroup chain already
produces a generic grain in its Ziegler closure. Consequently every
infinite grain in the residual E-finite case has dense pp chains; in
particular none is Sigma-pure-injective. Proving that the hypotheses
exclude this case remains the global extraction gap.

Under E-tameness, [Pfeifer's theorem upgrades the missing-weight conclusion](../brick-semibrick-bicompact/notes/2026-09-23-210846-e-tame-generic-grains-yield-bounded-dimension-brick-families.md)
to a fixed-dimension infinite brick family. This also bypasses
noncommutative specialization for that class. Tameness of the individual
Euler class is sufficient. The [free-division-ring construction](../brick-semibrick-bicompact/notes/2026-09-24-053738-free-division-rings-produce-generic-grains.md)
now yields a generic grain from any nonrigid integral class, without
E-tameness or generic indecomposability. Its endolength is at most
dim_k nu P_-, and its endomorphism socle supplies a generic brick.
Generic-grain existence is therefore equivalent to failure of E-finiteness
for every A in scope. Every integral F_gamma also has an explicit
endofinite cogen-rigid realization. This is proved/agent; it does not
produce a missing class from brick infinitude. All eight full targets
remain unresolved.

The [scalar-model refinement](../brick-semibrick-bicompact/notes/2026-09-24-064742-scalar-models-for-extracted-generic-bricks.md)
retains the original free division ring after extracting a generic brick:
an A,D-subquotient H of N is a sum of copies of that brick and has no
greater D-rank. H can be chosen a brick over A tensor_k D^op, giving
a rational-matrix model after allowing multiplicity. H has not been
shown cogen-rigid, and finite matrix specialization has not been shown
to preserve the brick structure.
This proved/agent construction supplies an input to that unresolved
test; it does not resolve a full target.

The [scalar-action criterion](../brick-semibrick-bicompact/notes/2026-09-24-060939-centrally-finite-scalar-actions-force-brick-families.md)
adds a bounded-family test without E-tameness. A cogen-rigid module of
rank d over a centrally finite scalar division ring of degree s either
descends to a finite module or yields infinitely many bricks in a
dimension at most d s. Its generic summands have centrally finite residue
division rings even when the scalar action does not preserve them.
Matrix specialization of the free construction has not been shown to
preserve cogen-rigidity, so this is a sufficient condition and a proved/agent
tool, not a resolution of brick BT2 or the full generic-brick conjecture.

The [cotilting consequence](../brick-semibrick-bicompact/notes/2026-09-23-221848-sigma-pure-injective-cosilting-and-noetherian-hearts.md)
is Four-target Claim 140. E-finiteness makes every Sigma-pure-injective
cosilting module equivalent to a finite-dimensional one, every locally
noetherian 1-cotilting heart a finite-dimensional module category, and
every left noetherian target of a minimal cotilting epimorphism finite-
dimensional. This is a proved/agent consequence with no compactness
assumption on the finite torsion class. It does not establish the
existence of a nonclassical module with this chain condition or show
that cotilting completion preserves Sigma-pure-injectivity. The
[countability test](../brick-semibrick-bicompact/notes/2026-09-24-040506-countable-pure-injectives-and-the-grain-extraction-test.md)
now shows that an infinite countably generated grain would suffice.
Under E-finiteness every infinite grain must instead have k-dimension
at least dim_k(k^N). This is a standard pure-injectivity dimension
argument applied to the established extraction theorem; constructing
such a grain remains open. The same note audits the rank-function
route, whose length-quotient hypothesis has not followed from finite
Serre-subcategory count. The
[Reiten--Ringel test](../brick-semibrick-bicompact/notes/2026-09-24-041754-locally-maximal-boundaries-fail-the-reiten-ringel-condition.md)
also proves that the full cosilting module at a proper locally maximal
boundary is never Sigma-pure-injective, independently of P(A). Thus the
countability test there must concern an individual grain. The further
[multiplicity bound](../brick-semibrick-bicompact/notes/2026-09-24-043536-large-simples-force-large-cosilting-covers.md)
excludes countability of C_0 as well, since dim_k C_0>=dim_k D(S) for
every large simple S. C_0 would need a direct chain-condition argument
which tolerates large multiplicities; a full cosilting construction
needs another torsion pair. The ordinary-rigidity test still lacks a
proof that its finite approximations yield a cogen-rigid pure-injective
limit. All eight full targets remain unresolved.

The [E-finite extension of the universal-localization theorem](../brick-semibrick-bicompact/notes/2026-09-24-074857-e-finiteness-controls-two-term-thick-subcategories-and-localizations.md)
strengthens Four-target Claim 141: E-finiteness alone makes every
universal localization finite-dimensional, with an E-finite Jasso
reduction as Morita model and at most n original maps determining it.
Four-target Claim 145 proves the underlying two-term thick-subcategory
theorem: presilting generators exist and strict inclusion increases rank.
This allocation tests Demonet directly. It does not turn finite height
into finiteness of the whole collection, or put general large silting
epimorphisms into universal-localization form. No such description of
beta(lim f) has been established. The positive-proof goal remains active
and all eight full targets remain unresolved.

The [simple-Artinian source audit](../brick-semibrick-bicompact/notes/2026-09-24-030655-generic-bricks-and-simple-artinian-epimorphisms.md)
tests the extension beyond universal localization. The standard
endofinite-brick correspondence, with the Ext condition checked directly,
identifies ordinarily rigid generic bricks with infinite-dimensional
simple Artinian Tor_1-vanishing epimorphism targets. Under P(A) these
would have to be outside universal localization. Neither the inspected
localization theorem nor the Sylvester-rank correspondence excludes
them. The global finite-detection allocation therefore reached a precise
remaining case, without a new positive theorem settling a target.
The previous single-algebra Asai construction remains set aside.

The [E-tame wall consequence](../brick-semibrick-bicompact/notes/2026-09-24-045613-e-tame-rank-three-rigidity-and-brick-families.md)
is a positive extension of Four-target Claim 137. With finitely many
nonconvex wall directions, brick infinitude now gives a generic grain
and a generic brick by Claim 139. E-tameness further supplies infinitely
many nonrigid bricks of one fixed dimension. In particular, cofinite
ordinary rigidity forces brick finiteness for E-tame algebras with at most
three simples. A remaining
three-simple example would have to fail E-tameness and have positive
generic self-E invariant at every missing integral class. This is a
restricted positive theorem, not a resolution of a full target. The
tilting-dual construction tested in this allocation did not provide
the chain condition required for general extraction.

The [cosilting-cover theorem](../brick-semibrick-bicompact/notes/2026-09-24-011703-infinite-large-simples-force-absorption-in-cosilting-covers.md)
is Four-target Claim 142. Direct finiteness of End_A(C_0), for the
minimal approximation C_0->DA, now suffices for finite detection under
P(A). It is equivalent there to finite-dimensionality, functorial
finiteness of the torsion pair, semilocality, and a finite actual
indecomposable decomposition. An infinite large simple S instead
forces C_0 isomorphic to C_0 direct-sum N_S; the full endomorphism
ring of D(S) over End(S) occurs as a direct factor modulo the radical.
This actual absorption occurs at the locally maximal boundary without
assuming P(A). Finitely many topological point types do not exclude it.
The new note also audits the finite presentation and projective
dimension assumptions in Lukas's Prüfer construction, which does not
supply the missing envelope here. The earlier
[noetherian argument and source audit](../brick-semibrick-bicompact/notes/2026-09-23-234457-noetherian-cosilting-covers-detect-finite-wide-objects.md)
retain the separate generic-grain consequence and the finite-versus-
countable projective distinction. No full target is resolved.

[The bicompact-heart consequence](../brick-semibrick-bicompact/notes/2026-09-24-014612-finite-decompositions-of-bicompact-heart-injectives.md)
extends Four-target Claim 9. The finite sum E of simple injective
envelopes cogenerates the large heart and has semilocal endomorphism
ring; small heart objects have injective hulls in add E. When the
heart is cotilting over A, E is also finendo. The
[double-centralizer extension](../brick-semibrick-bicompact/notes/2026-09-24-033450-double-centralizers-in-bicompact-cotilting-hearts.md)
proves that E is faithfully balanced and that finite torsion-free
modules are reflexive. Both Hom and Ext^1 into E are finitely generated
over End_A(E) on finite A-modules. The checked cotilting-duality theorem
requires E to be cotilting on the endomorphism side too, which remains
unproved. Thus this allocation adds a finite-approximation lemma but
does not establish finite presentation of E or semilocality of End(C_0).
The wider positive-proof campaign remains active and all eight full
targets remain open.

The [bicompact-boundary theorem](../brick-semibrick-bicompact/notes/2026-09-24-072327-bicompact-boundaries-have-no-generic-grains.md)
is Four-target Claim 144. Every rational weak separator of a bicompact
pair is rigid, by bounding the whole canonical numerical semibrick.
Its cosilting set therefore has no generic grain, without assuming
E-finiteness. After faithful reduction the relative injective spectrum
is constructible, defined by three coherent Hom/Ext conditions. A
non-functorially-finite pair would yield a nonzero constructible category
with neither finite-dimensional nor endofinite objects. The allocation
has reached this precise obstruction; constructibility does not give
the missing purity or chain condition. The result is proved/agent,
the goal remains active, and all full targets remain open.

The [cosilting-topology theorem](../brick-semibrick-bicompact/notes/2026-09-24-001529-all-wide-approximation-bounds-cosilting-topology.md)
is Four-target Claim 143. Under P(A), every closed compatible set has
at most n topological indistinguishability classes, and every small
HRS heart has at most 2^n Serre subcategories. Its proof combines
strict wide-rank descent with the 2026 closed-rigid/wide-interval
correspondence. Any infinite grain has a minimal closed class that
either contains distinct indistinguishable grains or is a singleton
with a superdecomposable product summand. Thus the all-wide implication
is proved under the additional T_0 and no-superdecomposable conditions.
The next unresolved extraction step is to exclude these phenomena
using P(A); the finite topology itself does not do so. The approximation
test additionally needs control of multiplicity, which the topology
does not record. A global argument or a different boundary selection
is required. The positive goal remains active, with all eight full
targets unresolved.

At 2026-09-23T19:31:27+09:00 the owner explicitly stopped the campaign to
discuss its direction and method. The goal tool returned `paused`, with
2,058,196 tokens and 12,947 seconds recorded for the positive-proof restart.
These are aggregate goal-tool figures, not per-target effort measurements.
No campaign computation is running. The latest mathematical checkpoint is
a81c43b0e, the two-sided approximation identity. Subsequent exploration of
the finite-size semibrick and generic-brick routes produced no new durable
claim before the stop. All eight full targets remain unresolved.

The restart concentrated on all-wide approximation, ordinary rigidity and
integral g-fan completeness. The single-algebra Asai construction remained
set aside. The repeated obstruction is global finiteness: finite local
categories, finite reduction intervals and exact approximation identities
have not bounded the total number of bricks. Reconsidering this allocation
and the value of further local refinements prompted the owner discussion
and the subsequent large-module direction above.

On September 23 the owner stopped the investigation to review effort and
the concentration on Asai. At the pause the goal tool reported
8,857,604 tokens and 61,290 seconds. The checkpoint history is heavily
concentrated on Asai, especially the last roughly nine hours; it is not a
per-target token accounting. The last completed mathematical checkpoint
before that pause was 45eccca50.

The owner then resumed the campaign with a changed objective: positively
prove one of the conjectures, allowing a certified counterexample only if
unexpectedly found along the way. Deliberate counterexample hunting is no
longer the research direction. The active goal retains this mandate.
All eight nodes and the full-scope completion requirement remain unchanged.

## Owner mandate

On September 22 the owner explicitly requested an unbudgeted goal and a
campaign to settle completely one of the conjectures or questions discussed
in this conversation, including the generic-brick conjecture, with no fixed
target. The preceding instruction excludes the stable versions from target
selection. Questions are expressly eligible.

The selectable nodes are second brick Brauer–Thrall, Enomoto's infinite
semibrick conjecture, Demonet's integral-point conjecture, ordinary
rigid-brick finiteness, finite-size semibrick uniqueness, the Angeleri
Hügel–Sentieri all-wide approximation question, Asai's bicompactness
conjecture, and the full three-way generic-brick conjecture. Their exact
statements and sources are in [STATUS.md](STATUS.md) and [SOURCES.md](SOURCES.md).
The four overlapping targets are explicitly eligible for this campaign;
the older union campaign's separate-allocation restriction does not remove
them from this new owner-selected pool.

Work over finite-dimensional algebras over algebraically closed fields,
without a characteristic restriction, as in the preceding discussion.
A counterexample over one such field suffices. Modules are finite-dimensional
except for the explicitly infinite-dimensional endofinite generic bricks.
Preserve the original arbitrary-field versions as broader open statements
when a positive result only establishes this campaign's field scope.

Completion seeks a new full-scope positive proof produced in this campaign
for one listed node. An unexpectedly discovered certified counterexample
may also settle a node, but it is not the planned objective. Narrower classes, finite
computations, auxiliary counterexamples, equivalent reformulations, and
discovery of an existing literature resolution do not complete the goal.
Target and method pivots are authorized without further approval. No token
budget, computation cap, or manuscript-editing authority is supplied.

Use the existing brick threads for evidence; this mandate creates no new
durable thread. Preserve other sessions' work and their separately owned
campaigns. Continue while a credible in-scope next step has worthwhile
expected value; return on resolution, an owner dependency, a precise
obstruction, or clearly diminishing expected value. The active goal remains
unachieved until its exact completion criterion is met.

## Initial research position

For the September 23 positive-proof restart, the first candidate is
Angeleri Hügel–Sentieri, exploiting the hypothesis that every wide
subcategory is functorially finite. General finiteness mechanisms and the
generic-brick implications are competing proof directions. The recent
single-algebra Asai construction is set aside. These are agent allocations,
not an owner-designated priority or a permanent exclusion of Asai.
At each mathematical checkpoint, reassess whether the mechanism could
finish a full node; another tractable construction subcase is not by itself
a reason to continue allocating most effort there.
Audit inherited reductions before relying on them; in particular the
generic-brick and all-tame Asai assertions remain agent proofs.

The prior all-wide route reduces a minimal counterexample to a brick-infinite
algebra whose proper quotients and proper wide algebra models are
brick-finite. Finite height of the wide lattice does not rule out infinitely
many incomparable wide subcategories. The local quotient-extension tests
also do not bound the number of exceptional bricks. These are the first
obstructions to improve, not completion claims.

## First mathematical checkpoint

For the September 23 positive-proof restart, the
[wide-interval argument](../brick-semibrick-bicompact/notes/2026-09-23-155035-wide-intervals-and-generation-with-an-ordinary-simple.md)
strengthens Claims 91 and 129. Wide categories containing the Serre kernel
of a vertex restriction correspond exactly to wide categories of its corner.
In a minimal all-wide counterexample there are consequently only finitely
many wide categories containing an ordinary simple. All but finitely many
bricks B must satisfy wide(B,S)=mod A for every ordinary simple S.
Their restrictions to every vertex-deleted corner must wide-generate it;
in rank at least three these restrictions cannot be bricks. Controlling
the number of such lifts, using the global approximation hypothesis, remains
the missing step. This is a general proof reduction, not a full resolution.

The subsequent [perpendicular reconstruction](../brick-semibrick-bicompact/notes/2026-09-23-160520-wide-supercategories-are-determined-in-the-perpendicular.md)
proves that any wide V containing a finite wide W with projective generator
P of pd_A P<=1 is determined by V intersect P-perp. The finite perpendicular
model has smaller rank. In the minimal all-wide case this makes the whole
interval above W finite, with a dual assertion for injective cogenerators.
Almost every brick must generate mod A together with each fixed such W.
The exceptional sets depend on W; the proof supplies no finite collection
covering all the residual bricks. Further interval refinements alone do not
complete the induction, so the next route decision must address this global
covering or boundedness step rather than merely another special interval.

## Ordinary rigidity in rank two

[Quantitative rigidity bounds and the failure of local mutation finiteness](notes/2026-09-23-161823-cofinite-ordinary-rigidity-in-rank-two.md)
proves the ordinary rigid-brick conjecture for at most two simple classes,
with the sharp bound 2r+4 on all bricks when there are two simples and
r nonrigid bricks. The proof uses singleton positive labels at every
proper nonzero functorially finite torsion class, fixed-dimension
boundary pencils, and the exact simple-minded mutation sequence.
It does not need minimal brick-infinitude or faithful tau-rigid modules.
Status is proved/agent, not owner-checked; the full target is unresolved.

The next ordinary-rigidity step must address higher rank, where labels
do not determine vertices and rank-two local finiteness alone cannot
control the whole mutation graph. This is an alternative positive-proof
allocation alongside the all-wide global finiteness gap above. Further
rank-two examples would not advance the full completion criterion.

The [higher-rank mutation audit](notes/2026-09-23-165125-rigid-mutations-and-uniform-rank-two-links.md)
now makes every rank-two reduction uniformly finite: at most 2r+6
completions for any pair with n-2 fixed summands, where r is the
number of nonrigid bricks of A. Under brick-discreteness, mutation
at an ordinarily rigid label uses only zero-or-one coefficients.
A downward path through singleton-positive rigid vertices decreases
brick dimensions, but mutations can enlarge other positive labels;
the total-dimension proposal fails already for the hereditary
three-vertex fork. This closes that proposed global measure, while
retaining the local restrictions. No bound on all multi-label
vertices or all rank-two reductions has been obtained.

The [affine mutation example](notes/2026-09-23-174437-affine-mutation-graphs-with-rigid-labels-and-finite-links.md)
now closes the proposed converse: even a finite-dimensional algebra can
have an infinite full mutation graph, exactly six completions at every
rank-two link, and rigid canonical labels throughout. Its nonrigid bricks
are outside those labels. The next global rigidity argument must use the
hypothesis on all bricks, rather than only its mutation consequences.
This is a proof-route obstruction, not a counterexample to any target.

[Rigid semibrick pairs have finite extension categories under brick-discreteness](notes/2026-09-23-181704-rigid-semibrick-pairs-have-finite-extension-categories.md)
supplies the next positive step using all bricks: every pair of
Hom-orthogonal rigid bricks in a brick-discrete algebra generates a finite
Nakayama extension category with at most four bricks. Serial strongly
connected blocks of any finite semibrick also yield finite algebra models.
This removes the canonical-label restriction for these pairs. The remaining
global step must control branching blocks, exceptional nonrigid bricks,
or the number of finite categories; local finiteness is not completion.

[brick-semibrick-bicompact:5](../brick-semibrick-bicompact/CLAIMS.md#5-integral-completeness-is-finite-with-finitely-many-nonconvex-wall-directions)
adds a global finiteness argument when the nonconvex mutation walls span
only finitely many hyperplanes: coverage of every integral g-vector then
forces brick finiteness. This includes the pairwise g-convex case of at
most two middle summands. Both hypotheses pass to Jasso reduction.
Finite smaller reductions make the unit-ray height continuous, and
convexity along rays near a missing point gives the required linear
growth bound. This proves Demonet, Enomoto and all-wide finiteness in
that class. In rank three cofinite ordinary rigidity supplies the
finite-hyperplane condition, with integral completeness still assumed.
Status is proved/agent. The live gaps are infinitely many nonconvex
directions and the non-integrally-complete rigidity case. The unrestricted
goal remains unachieved; the subsequent owner-authorized allocation is
the large-module direction recorded above.

[Two-sided brick approximations recover the intrinsic local algebra](../brick-semibrick-bicompact/notes/2026-09-23-192212-two-sided-brick-approximations-and-the-intrinsic-algebra.md)
adds the exact identity Hom(M,N)=D Gamma for the two finite canonical
approximation modules of a brick, where Gamma models its extension
category. For a rigid brick this Hom space is k and both endomorphism
radicals act by zero, including in the existing faithful boundary example.
The two-sided approximation route therefore still lacks a bound on those
radicals or the approximation dimensions. All full nodes remain open.

The subsequent [all-wide route audit](../brick-semibrick-bicompact/notes/2026-09-23-172844-wide-perpendicular-converse-and-projectivity-audit.md)
checks two possible global bridges. All wide categories being
tau-perpendicular is equivalent to the all-wide hypothesis, but the
published-preprint sentence claiming its finiteness converse is not
supported by its cited theorem. An endomorphism-growth argument also
cannot assume that an indecomposable tau-rigid module becomes projective
in its own wide closure: the existing faithful brick-finite example
has an explicit nonzero Ext^1 there. This audit supplies no new full
resolution and leaves the subquadratic growth criterion open.

The following checkpoints precede the positive-proof restart.

[Algebraically closed scalar extension preserves all-wide approximation](../brick-semibrick-bicompact/notes/2026-09-22-215841-algebraically-closed-extension-and-wide-approximation.md)
proves invariance of the all-wide hypothesis and of infinite-semibrick
existence under algebraically closed extension, with an order isomorphism
on wide categories in the brick-discrete case. It permits field extension
or descent to an algebraically closed field of definition, but leaves the
unbounded-dimension and infinite-width obstructions intact. Status is
proved/agent. The full-resolution goal is active and unachieved.

The AHS allocation was checked against the internal settled-conjecture index,
Angeleri Huegel--Sentieri arXiv:2304.00845v1 (the question at source lines
1207--1222), and Asai arXiv:2606.15537v1. September 22 forward-citation
queries exhausted the OpenAlex records but Semantic Scholar returned HTTP
429; coverage remains incomplete. Search results repeating the withdrawn
Enomoto proof were rejected against its corrected v3. No existing full
resolution was identified in the checked material.

The first route audit retains two separate gaps. For AHS, simultaneous
quotient and wide minimality gives finite lower intervals below every
proper wide subcategory, but not a finite set of such subcategories.
For Asai, the obstruction is still simultaneous finite control of the
two canonical boundaries; the inherited complete-algebra arguments have
not been re-audited in full here. The 19-dimensional faithful rigid brick
in four-target Claim 89 rules out replacing that global control by
pointwise tau-rigidity. Neither obstruction is a target refutation.

Next work should test a mechanism that controls infinitely many exceptional
bricks over one fixed algebra, or pivot to an explicit compatible bicompact
pair. Further scalar-extension bookkeeping and repetition of the finite
local examples do not address the outstanding finiteness step.

## Corner reduction checkpoint

[asai-bicompact:14](../asai-bicompact/CLAIMS.md#14-idempotent-inverse-images-preserve-approximation-and-bicompactness)
proves exact transport of one-sided approximation properties through
idempotent corners. Inverse images of torsion classes also preserve and
reflect compactness, cocompactness and functorial finiteness, with explicit
finite generators. These are agent proofs over arbitrary fields.

Claim 91's minimal AHS counterexample can now be required to have all
proper vertex corners brick-finite, simultaneously with the quotient and
wide minimality already proved. All but finitely many bricks then have
top and socle supports partitioning the entire vertex set. An infinite
family with a fixed such partition is still not excluded. This is the
remaining obstruction after the new reduction, not a completed target.

The pointwise faithfulness route was checked against overview Claim 8:
a faithful nonrigid brick can have a finite homogeneous wide category.
That example has infinitely many brick quotients and violates the global
all-wide hypothesis. The campaign must use that global hypothesis to
control the surviving fixed-partition family; replacing it by a condition
on one brick remains insufficient. All eight targets and the goal remain
open and active.

## Finite Asai construction test

The September 23 [common-support reduction and Weyl search](../brick-semibrick-bicompact/notes/2026-09-23-000407-common-support-and-the-weyl-boundary-pool.md)
make Claim 82's quotient test more explicit: a bicompact pair is
functorially finite exactly when its restriction to the common-support
vertex quotient is. Every proper vertex quotient of the Weyl encoding
is hereditary, so a counterexample there needs two sincere finite
generators.

An exact QPA search excludes counterexamples with both canonical
boundaries in a specified pool of 20 standard modules and translates.
It checks all semibrick pairs in that pool. Finite witnesses discard
659 cross-compatible pairs; support reduction discards 38 further
pairs; a numerical separator excludes the last survivor. The proof
does not assert that those survivors are all torsion pairs. The
[computation manifest](../../results/brick-semibrick-bicompact/weyl-boundary-pool.md)
records the finite scope and replay commands.

This is a closed construction stratum, not a solution of Asai for the
Weyl encoding. Larger canonical labels and other algebras remain
available; all eight full targets and the goal remain open and active.

## Generic bricks over arbitrary division rings

[Vertex conditions on generic bricks force bounded families](notes/2026-09-23-003700-vertex-conditions-on-generic-bricks.md)
proves that a generic brick gives an infinite equal-dimensional semibrick
if every top component is entirely top and every socle component entirely
socle, with no bound on their dimensions over the endomorphism division
ring. The [affine-configuration argument](notes/2026-09-23-013040-affine-configurations-and-generic-boundary-corners.md)
gives a common family dimension at most 6 dim_k A for basic A. Boundary
components of dimension one retain the sharper bound dim_k A. Generation
or cogeneration by one such component also suffices, with the sharper
bound. All ordinary-simple Hom vanishings can be retained.
The finite-module version needs only infinitely many finite bricks with
the same radical and socle conditions. Fixing one support pair gives
a hereditary corner of an explicitly defined quotient. Hence a
brick-discrete algebra has only finitely many finite bricks of this form.

The top-socle corner in the faithful quotient is hereditary bipartite
under the first condition. An integral reflection argument rules out
Dynkin type for its generic brick; explicit affine families lift from
the corner. The same constructions strengthen Claim 7's ordinary-rigidity
restriction from forests of degree at most three to Dynkin diagrams in
every finite bipartite Ext cut. Infinite Ext-orthogonal rigid semibricks
are still not excluded.

Generic bricks violating the radical and socle condition and both
single-vertex alternatives remain untreated beyond the finite-centre
case. Splitting larger components by adding projections does not
preserve brickness on restriction to A. Nor can
ordinary-simple Hom tests be replaced by arbitrary finite tests: the
matched Weyl controllers have a thin generic common-orthogonal but no
nonzero finite one. Their cross-Hom is nonzero, so they do not refute
Asai. No full target is resolved, and the goal remains active.

The [finite Hom-witness argument](notes/2026-09-23-061609-finite-hom-witnesses-and-the-weyl-obstruction.md)
now isolates the endomorphism division ring by restricting maps between
two actual finite submodules of any generic brick. The resulting
one-dimensional image generates the generic module. Its finite
one-dimensional generating realizations would be bounded bricks, but
need not form a family: an explicit Weyl witness has just the source
simple as its finite realization, even though both witness submodules
are bricks. The all-dimensional obstruction has an independent proof;
the two finite modules and their inclusion are also checked over Q.
Changing the witness or using finite bricks outside this condition
remains possible. The latest tame generic-brick source,
arXiv:2408.16127v2, was checked; its ditalgebra reduction explicitly
requires tameness and does not fill the arbitrary-division-ring gap.

## Augmentation constructions are closed

[Open source-brick boundary models have finite graph coefficients](../brick-semibrick-bicompact/notes/2026-09-23-093831-open-section-orbits-force-finite-graph-algebras.md)
gives a finite graph-algebra obstruction. For an open Hom--Ext partner
of a brick generated by a one-dimensional loopless source, the natural
Hom graph sits in a constant finite-dimensional endomorphism representation.
Its entries span a finite-dimensional nilpotent algebra. If their linear
parts detect every self-extension direction, the entire complete local
model is finite-dimensional. The [proof](../brick-semibrick-bicompact/notes/2026-09-23-093831-open-section-orbits-force-finite-graph-algebras.md)
works in arbitrary characteristic without noetherian or global-dimension
assumptions. It is proved/agent, not owner-checked.

Every infinite homogeneous augmentation input satisfies the required
detection condition at a receiving upper label. Hence
[Canonical augmentation models are finite with matrix bounds](../brick-semibrick-bicompact/notes/2026-09-23-093831-open-section-orbits-force-finite-graph-algebras.md)
excludes its augmentation brick from either boundary of any bicompact
pair. This holds in every relation degree, includes nil and nonnoetherian
inputs, and passes to endpoint-retaining corners and their quotient-source
encodings. The explicit matrix bounds and graded dual identities remain
valid, but an additional asymptotic matrix-identity estimate is no longer
needed to close the construction.

The localized cubic encodings and the two singular elliptic encodings
of dimensions 37 and 36 are also excluded, on both boundaries and in
every dimension. The singular input in
[former Minimal enlargements of relative simples have unique extension classes](../brick-semibrick-bicompact/notes/2026-09-23-090422-singular-elliptic-inputs-and-primitive-tail-corners.md)
still supplies a noetherian complete domain with a square-zero matrix
of nonzero linear trace, and infinite open augmentation wide categories.
An arbitrary matrix action over that domain need not realize the graph
structure required by an open section orbit. Thus its previously open
tail strata are closed too.

[Projective source reflections preserve bicompact boundaries](../brick-semibrick-bicompact/notes/2026-09-23-101640-projective-source-reflections-preserve-boundary-exclusions.md)
adds reflection transport for projective one-point source extensions.
Coinduction to such a source, or induction to the dual sink, cannot
restore a bicompact completion of an excluded brick on either boundary.
Repeated free identity prefixes and suffixes are therefore closed too.
The graph theorem now permits arbitrary open modules as partners;
existence of an open filtered partner detecting every self-extension
direction remains the precise unresolved extension of this argument.

[Multiplicity-free uniserial canonical labels have trivial reduced models](../brick-semibrick-bicompact/notes/2026-09-23-105317-formal-path-ratios-and-uniserial-canonical-labels.md)
adds a contraction argument for every uniserial canonical label with
pairwise distinct simple factors. If its complete local model has no
nonzero nilpotents, that model must be k, so the label is rigid. The
[proof](../brick-semibrick-bicompact/notes/2026-09-23-105317-formal-path-ratios-and-uniserial-canonical-labels.md)
first strengthens Claim 130 from tangent coefficients to entire formal
path ratios. It then uses a faithful quotient and successive finite
arrow contractions, retaining the bicompact pair and label. The argument
works in arbitrary characteristic without an initial source condition.
It also closes an explicit 71-dimensional nonprojective attachment whose
augmentation brick has a rigid open Hom--Ext partner: its higher-order
ratio s^2 supplies the obstruction missed by first-order detection.
The [finite QPA checks](../../results/brick-semibrick-bicompact/nonprojective-elliptic-attachment.md)
have scope Q and only verify the displayed modules. Nonexistence of any
completion is proved separately over C. This is partial progress, not
a resolution of Asai; branching, repeated factors and scalar nilpotents
remain outside the new contraction theorem.

[Projective-injective prefixes preserve canonical boundary exclusions](../brick-semibrick-bicompact/notes/2026-09-23-113413-projective-injective-prefixes-and-a-branching-bypass.md)
adds a different all-field transport: a prefix whose entrance projective
is its exit injective cannot repair an excluded canonical label. It
includes all finite incidence prefixes with least and greatest elements,
without a reduced-model assumption. The
[proof](../brick-semibrick-bicompact/notes/2026-09-23-113413-projective-injective-prefixes-and-a-branching-bypass.md)
splits the category in which the entire path is invertible into two
finite module categories and verifies compatibility with the torsion pair.

An extra mixed relation gives an explicit 195-dimensional branching
bypass outside that automatic transport. Every compact class generated
by its brick B and a subset of the six eligible ordinary simples is
nevertheless not cocompact over C. The [proof](../brick-semibrick-bicompact/notes/2026-09-23-114948-infinite-upper-labels-for-the-branching-bypass.md)
covers all 64 choices using the conditional path test and infinite
upper-label families of dimensions 37 and 137. A separate family of
dimension 33 excludes T(B,S_z) over every infinite field. Claim 135's
finite-generator and simple-socle criterion certifies the labels. The finite
[QPA checks](../../results/brick-semibrick-bicompact/branching-bypass-input.md)
verify two fixtures of each family and the earlier rational compatibility
obstructions; the infinite-family assertions have separate proofs.
A bicompact completion retaining B as a lower label needs additional
labels that are not ordinary simples. The rigid tail injective J
absorbs all three families, but the [perpendicular transport argument](../brick-semibrick-bicompact/notes/2026-09-23-122910-exceptional-perpendicular-transport-and-the-tail-injective.md)
excludes every lower boundary containing both B and J. The finite
perpendicular model has 29 free bypass arrows, giving a 145-dimensional
family through the transported brick against an orbit of dimension 30.
Claim 136 records the general canonical-boundary transport. The
[uniform refinement](../brick-semibrick-bicompact/notes/2026-09-23-123823-lower-companions-must-cross-the-bypass-prefix.md)
excludes every tail-supported lower companion, in all dimensions, and
proves that arbitrary prefix-supported companions alone are insufficient.
Any remaining completion needs an additional lower label supported on
both parts; these crossing labels remain unclassified.
No full target resolution has been established.

The [crossing preprojective exclusion](../brick-semibrick-bicompact/notes/2026-09-23-133509-crossing-preprojective-companions-are-excluded.md)
now closes all lower companions supported on {z,x} whose x-dimension
is at least their z-dimension, regardless of other added labels.
Their old perpendicular is a Kronecker category whose arrows remain
free after reattaching the prefix, violating the open-orbit condition.
The reverse dimension
regime and larger crossing supports remain open.

The [sink-quotient refinement](../brick-semibrick-bicompact/notes/2026-09-23-134222-a-completion-needs-a-three-vertex-crossing-label.md)
also excludes every lower completion using only prefix-supported
labels and crossing labels on at most two vertices. After deleting y,
their semibrick retains the deformable quotient B/S_y as a lower
label, contradicting canonical openness. Thus a remaining completion
requires another lower label supported on at least three vertices
and meeting both prefix and tail. This does not exclude such labels.

The [explicit (1,6,36) supplement on {o,z,x}](../brick-semibrick-bicompact/notes/2026-09-23-135518-a-three-vertex-supplement-forces-another-terminal-label.md)
is now excluded as a sole crossing addition, and more generally when
all remaining lower labels have zero y-component. It generates the
old terminal injective quotient; a simple-socle test then forces
rad B to embed into an open upper label, contradicting the formal
path-ratio theorem. Retaining this supplement requires another lower
label meeting y and the prefix. The general completion remains open.

The [old-suffix injective J_C=I_y^C](../brick-semibrick-bicompact/notes/2026-09-23-143124-opposite-extensions-obstruct-old-injective-completions.md)
cannot complete B by itself either. Its socle quotient is a brick.
Any completion retaining B,J_C permits y-zero further labels only
on the four middle prefix vertices, so it needs another positive-y
label. This also prevents combining J_C with the (1,6,36) supplement.
The proof integrates nonzero extensions in opposite directions and
contradicts the open torsion condition of bicompactness. A
[positive-y refinement](../brick-semibrick-bicompact/notes/2026-09-23-152140-every-old-injective-completion-needs-a-nonsurjective-outgoing-map.md)
now requires a further positive-y label with nonsurjective combined
map X_x->(X_y)^6, without support, dimension or kernel bounds.
The prefix-colimit orbit estimate combines with an extension-orbit
estimate when the kernel is nonzero. A hereditary quotient then
generates the old part of an injective hyperplane witness, which
contradicts the path-ratio theorem. This includes the preceding
large-kernel supplement. Nonsurjective outgoing maps and the full
conjecture remain unresolved.

The [general perpendicular reduction](../brick-semibrick-bicompact/notes/2026-09-23-130504-removing-finite-canonical-wide-subcategories.md)
now removes any finite canonical wide subcategory with projective
generator P of ambient projective dimension at most one. Its model
has r fewer simples, where r is the number of removed labels, and
preserves and reflects both bicompactness and functorial finiteness.
The labels themselves may have infinite projective dimension. The
upper dual uses a finite injective cogenerator of ambient injective
dimension at most one. This strengthens Claim 136 in place. A
minimum-rank counterexample admits none of these nonempty subcategories;
the earlier individual-label exclusion is included. Existence of a
removable subcategory remains the missing step of this induction approach.

The hereditary Hom--Ext trace identity remains independently useful for
complete models with nilpotents: vanishing tail Ext excludes a receiving
open partner. The general Asai problem still requires a theorem for
labels outside the graph and uniserial contraction criteria, or a
construction outside them. All eight full targets remain unresolved,
and the campaign goal remains active and unachieved.
