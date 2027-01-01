# Thread: Ringel's combinatorial representation theory survey

Status: active; Problem 12 campaign, with Problem 8 already refuted
Active mode: full-resolution campaign
Last updated: 2027-01-01T10:15:13+09:00 by Codex
Claim catalog: [CLAIMS.md](CLAIMS.md)
Active state: none
Question catalog: [QUESTIONS.md](QUESTIONS.md) (ordinary source-based catalog)
Research question list: none

## Owner direction

2026-11-06, fetching Ringel's survey and establishing this thread:

> Could you fetch Combinatorial Representation Theory
> History and Future of Ringel into literature and make a thread about open problems or questions raised by that survey paper?

Interpretation (agent): acquire and catalog this specific source, and establish
a thread containing its questions. This authorizes the requested source and
thread despite the earlier general restriction on expanding the target pool.
It does not start a resolution campaign or change general steering.

2026-11-06, follow-up literature check:

> OKay good. Then next check literatures etc whether these problems are solved or not in literatures

Interpretation (agent): check later literature for resolutions and partial
answers to the catalogued questions, and update their evidence and status.

2026-11-06, resolution goal for this survey:

> settle one of (non-open-eneded) probles/questions/conjectures in this survey paper

Interpretation (agent): select and settle a precise problem, question, or
conjecture already catalogued from this survey. This explicitly broadens the
default campaign selection rule beyond formally labelled conjectures.
It authorizes a proof or counterexample, not manuscript publication.

2026-11-06, follow-up resolution goal after Problem 8:

> Good. Next, settle one of (non-open-eneded) remaining probles/questions/conjectures in this survey paper

Interpretation (agent): pursue another precise question from this survey;
Problem 8 cannot satisfy this new goal. Selection and in-scope pivots remain
authorized, and an existing literature resolution alone does not complete
the campaign.

## Current campaign mandate

The selected target is Problem 12: for every connected tame algebra over an
algebraically closed field and every homogeneous tube, determine whether
the whole tube is in the essential image of a controlled exact embedding
from Ringel's Kronecker subcategory L. Use the survey's control convention,
which does not require finite control or global preservation of
indecomposability. Linearity-dependent deductions are labelled separately.

A universal proof or a theoretical or certified computational counterexample
at this scope counts as resolution. Necessary conditions, special cases,
bounded searches, and discovery of an existing solution do not. Selection
and pivots stay within the remaining precise survey questions and
standing research conventions. No resource budget was imposed; independent audits remain
deferred. Continue while there is a worthwhile in-scope step. Resolution,
a genuine owner dependency, or a precise obstruction with no worthwhile
available continuation permits a handoff.

The campaign is unresolved. [Claim 4](CLAIMS.md) forces the source tube,
preserves quasi-length, and bounds image dimensions. Claim 5 now
characterizes exactness and faithfulness of candidate linear functors by a
single matrix test. The [new proof note](notes/2026-11-06-113226-problem-12-exactness-test.md)
also gives a first-extension test and shows these tests are necessary for
additive controlled embeddings. Containment of the whole tube and control
remain to be established for a candidate.

## Settled target exclusion

[Claim 3](CLAIMS.md) refutes both readings of Problem 8 over every algebraically closed field. The earlier campaign used a transcendental parameter over ℂ. The degree-seven construction and a separate Kronecker example for a single exceptional position are now `proved/literature`. [Proof audit](../fd-atlas-problem-resolution/notes/2026-12-06-105454-four-hexagon-preprints.md#00517-ii-ringels-simultaneous-matrix-basis)

## Conventions

The source is the 2002 survey based on Ringel's ICRA 9 lectures (2000).
Locators use pages 1–22 of the author-hosted manuscript. Mathematical
conventions and the definitions needed to read the questions are in
[QUESTIONS.md](QUESTIONS.md).

## Current theory map

[STATUS.md](STATUS.md) reviews all sixteen numbered questions and the six
unnumbered directions, and now records the refutation of Problem 8. Seven have
explicit open-problem attestations in the 2023 Atlas; the stronger customary
controlled-wildness formulation remains conjectural there. Weist supplies a
verified partial answer to Problem 9, and perfect-field parametrizations
partially address Problem 14. Other entries retain explicit search gaps.

Schiffmann's generic Hall realization supplies a precise positive-part answer
to the elliptic-quantization outlook. The
[literature note](notes/2026-11-06-101943-literature-status.md) records scope matches and search limits.
The survey's forward-citation lookup failed; Weist's succeeded.

[Problem 10](QUESTIONS.md#problem-10--controlled-wildness) has a positive
answer over every algebraically closed field at constructing-agent status.
[Claims 24–25](CLAIMS.md#24-finite-control-for-every-wild-algebra)
give one finite control module, allow arbitrary prescribed finite lists
and give undecidable relative projective dimension over every wild
algebra. The [proof](notes/2027-01-01-093905-every-wild-algebra-over-an-algebraically-closed-field-is-finitely-controlled-wild.md) is due to the
wildness subagent and awaits independent audit and owner checking.
The [wild block version](notes/2027-01-01-094027-wild-block-families-of-full-vertex-with-simultaneous-constant-restrictions.md) has full vertex and constant
restriction at every subgroup avoiding the defect group up to conjugacy.

[Claims 27–28](CLAIMS.md#27-one-five-dimensional-symmetric-test-for-wildness)
give the converse in the endomorphism quotient question with split
maps and exclude even nonsplit realizations in special biserial type.
The converse for arbitrary quotients in general remains open.

[Problem 16](../fd-atlas-problem-resolution/status/FDA23-070.md) now has a finite path rank characterization. The proof belongs to the Atlas catalog, Claims 92–93. It distinguishes orbit closure from varying relations in a fixed finite algebra.

[Problem 1](../fd-atlas-problem-resolution/status/FDA23-021.md) has an irredundant recursive classification by adding a single radical symbol to a smaller table. Atlas Claim 94 gives the list and its scope.

[Problem 2](../fd-atlas-problem-resolution/status/FDA23-023.md) has the ten-simple bound for all monomial algebras and for triangular algebras monomial modulo the ninth radical power over an algebraically closed field. Atlas Claims 95–96 leave the general algebraically closed case open.

[Problem 3](../fd-atlas-problem-resolution/status/FDA23-024.md) has a structural classification by faithful self-extensions and, over algebraically closed fields, geometric parameter sets without repetitions. The tests of Atlas Claims 99–100 are unbounded. Claims 97–98 give a finite list for split radical-square-zero algebras.

[Problem 4](notes/2026-12-23-164733-representation-type-from-the-radical-multiplication-tensor.md) has numerical criteria for both parts. Claim 22 counts the minimal families in tame type by components of projective varieties. Claim 23 gives the tensor calculation when J³=0 and the additional strata for agreement with the cube quotient. These calculations range over unbounded sizes.

## Durable claims

[CLAIMS.md](CLAIMS.md) records Weist's theorem for Schur and isotropic roots.
It also records the rational-specialization obstruction and the full
counterexample to Problem 8, with proof in the
[counterexample note](notes/2026-11-06-102804-problem-8-counterexample.md).
Claims 4–5 record tube restrictions and a complete linear exactness test.
Claim 6 classifies the controlled embeddings with Kronecker target and a
whole homogeneous tube in their image. Claim 7 transports embeddings through
syzygy under exact natural projective-cover hypotheses; its
[application](notes/2026-11-06-121703-problem-12-syzygy-transport.md)
constructs specified quaternion-algebra tubes with mouth dimensions two
and six. These do not resolve Problem 12.
Claim 8 gives explicit embeddings controlled by three fixed modules for
the local deformed-loop tube families, including both tubes exchanged by
syzygy. Its [proof](notes/2026-11-06-122754-problem-12-deformed-loops.md)
does not require syzygy transport.
Claim 9 constructs a full exact embedding from the whole Kronecker module
category for ordinary tubes meeting the module heart under a tilting
complex on a weighted projective line. Its
[extension proof](notes/2026-11-06-175016-problem-12-tilting-complexes.md)
allows shifted torsion summands and detects the common annihilator already
at quasi-length two. Tilting sheaves are included; arbitrary tame targets
and arbitrary module-category tubes are not covered.
Claim 10 gives full exact Kronecker embeddings for the ordinary canonical
tubes after tilting a generalized canonical algebra, under injectivity of
its distinguished branch maps. The concealed generalized canonical case
satisfies this criterion; its second tube modules are already faithful.
The [proof](notes/2026-11-06-142542-problem-12-generalized-canonical.md)
uses exact coinduction and a self-extension lifting lemma.
Claim 11 gives a finitely controlled embedding for every primitive cyclic
winding over a monomial algebra. Its [proof](notes/2026-11-06-143921-problem-12-band-control.md)
covers every homogeneous tube of every string algebra and detects its annihilator
at quasi-length two. The control modules are shorter interval strings.
The [common-quotient extension](notes/2026-11-06-145452-problem-12-special-biserial.md)
now proves both assertions for every homogeneous stable tube of every
special biserial algebra, including those with binomial relations.
Claim 12 constructs an exact Kronecker functor realizing first syzygies
of cyclic-winding band families. Its
[construction](notes/2026-11-06-153056-problem-12-band-syzygy-functor.md)
is faithful for selfinjective targets under the stated nonisomorphism
hypothesis and has a dual version for cosyzygies. The claim also gives
annihilator stabilization at the second module. Its
[sink construction](notes/2026-11-06-163405-problem-12-controlled-band-syzygies.md)
now supplies finitely controlled syzygy and cosyzygy embeddings for every
primitive winding through a socle-killing monomial quotient of a
selfinjective algebra. This covers all windings of the largest string
quotient of weighted surface algebras under the cited source's hypotheses,
in arbitrary characteristic. Claim 13 retains the general ideal-detection
lemma: directness of a proposed control ideal on L can be checked at
the single pair P₁,I₁.
Claim 14 transports control through vertex identifications that preserve
the radical, under its semisimple factorization hypothesis. Its
[separated-quiver application](notes/2026-11-06-170733-problem-12-radical-embeddings.md)
covers every homogeneous tube of every radical-square-zero algebra,
with semisimple control and annihilator detection at quasi-length two.
Claim 15 gives a [formal realization](notes/2026-11-06-172806-problem-12-formal-tube-realization.md)
of every homogeneous stable tube over any finite-dimensional algebra:
one free k[[t]]-module has the tube modules as its successive quotients.
Its generic fiber is absolutely indecomposable and cannot be constant;
there are infinitely many indecomposable orbits at the mouth's dimension
vector. The [local-control extension](notes/2026-11-06-190540-problem-12-local-finite-control.md)
controls this functor by the images of a basis of radical endomorphisms
of the mouth; the infinite radical on the whole tube is nilpotent.
This does not extend the functor to L or supply global control there.
Claim 16 gives full exact Kronecker embeddings for every cycle-finite
homogeneous tube, using a more general
[criterion in the faithful quotient](notes/2026-11-06-180529-problem-12-cycle-finite-tubes.md).
It also detects annihilators at quasi-length two. In particular, every
homogeneous tube of every cycle-finite algebra is now covered.
Claim 17 gives a [covering transfer criterion](notes/2026-11-06-182359-problem-12-covering-control.md):
a full exact Kronecker embedding upstairs descends to a controlled embedding
on L when its finite support has trivial stabilizer. This adapts Han's
covering argument and includes torsion-free covering groups.
Claim 18 identifies the annihilator ideals of homogeneous stable tubes
with those of generic modules in tame type, matching mouth dimension
with generic endolength. Its
[proof](notes/2026-11-06-184726-problem-7-generic-annihilators.md)
also gives the generic-fiber strengthening of claim 15. The
[endomorphism-lifting argument](notes/2026-11-06-192507-problem-12-endomorphism-lifting.md)
proves the dimension equality and shows that all homogeneous mouths
have the same dimension in 1-domestic type.
Claim 19 proves a [uniform annihilator theorem](notes/2026-11-06-193941-problem-12-uniform-annihilator.md):
the second module of every homogeneous stable tube detects its common
annihilator. It also gives linear growth of tops and socles and a square-zero
annihilator for the mouth in the faithful quotient. This needs no tameness
or embedding assumption and closes the delayed-annihilator search.
Claim 20 gives a [faithful exact functor from the whole Kronecker category](notes/2026-11-06-200024-problem-12-brick-mouth-realization.md)
containing every prescribed homogeneous tube with a brick mouth. The
construction uses a pencil of extensions with two fixed rigid factors.
Claim 21 supplies a [finite sufficient condition for control](notes/2026-11-06-201517-problem-12-extension-control.md)
in the Ext bimodule. The [duality extension](notes/2026-11-06-203633-problem-12-socle-extension.md)
now proves that a transverse class killed by both endomorphism-ring radicals
always exists. It yields controlled realizations whenever the two factors
are indecomposable, and a full realization if either is a brick. A simple
composition factor of multiplicity one in the brick mouth guarantees a
cut with brick factors. Existence of an indecomposable orthogonal cut
remains unproved in general.

## Current opportunities

For Problem 12, the local formal functor and its finite control are now
available for every homogeneous stable tube. The unresolved step is extension
to the preprojective and preinjective objects and all regular parameters of L,
with one global control ideal. The
[Kronecker classification and quadratic example](notes/2026-11-06-115741-problem-12-global-control.md)
show that correct behavior on a whole tube does not itself imply control.
The passage from an additive controlled functor to a linear faithful exact
functor in section 7 of the exactness note does not transfer control either.

Claim 19 closes the delayed-annihilator search completely: every homogeneous
stable tube already detects its common annihilator at its second module,
without tameness or an embedding hypothesis. The earlier quasi-length-four
condition therefore cannot refute Problem 12. Claims 4 and 19 still identify
the common annihilator of any controlled embedding's image with that of the
tube. Passing to the faithful quotient remains a valid reduction of the
universal existence problem, and the mouth's annihilator there is square zero.

For brick mouths, claim 20 now supplies a faithful exact functor on the
whole Kronecker category, with a two-step constant-factor filtration. For
these mouths the first almost split self-extension also forces every higher
tube module. The next issue is to choose the extension pencil so that it is
controlled on L; the explicit affine-D₄ example in the construction note
shows that faithful exact functors on the whole category can identify
nonisomorphic source regular modules and fail control.
Claim 21 makes directness automatic for the control candidate add(U⊕V),
but its new four-subspace example shows that this class can miss extra
morphisms even without identifying ordinary parameters. The transverse
radical-annihilated lift is now automatic, so it no longer needs an
existence test. Seek an orthogonal cut with indecomposable factors;
that suffices for control, and a cut with one brick factor suffices for
fullness. Brick mouths with a multiplicity-one simple composition factor
are now covered, so an uncovered brick mouth must have every nonzero
composition multiplicity at least two. Alternatively, extend control to
decomposable factors, whose semisimple endomorphism quotients need not be k. A larger
control class or another pencil may be needed there. The failure of the
two-factor criterion is not a counterexample to Problem 12.

The [graded polynomial reformulation](notes/2026-11-06-124532-problem-12-graded-obstruction.md)
can therefore obstruct realization only for non-brick mouths. There it
still requires a four-step filtration with the specified degree constraints.
Test bounded module pairs using claim 5 and the almost split extension
condition, then test global control on the relative projectives and
exceptional source fibers. Claim 13 detects directness of a proposed
control ideal at one pair. No tame tube violating the filtered-realization
condition has been identified.

The positive embedding classes in claims 8–12, 14 and 16 remain established.
In particular, every special biserial tube, every radical-square-zero tube,
and every cycle-finite tube is covered. Claims 14–15 also cover tubes whose
mouth has composition length two. A counterexample must have mouth length
at least three and an external short cycle in its faithful quotient. If the
tube is generalized standard, that quotient must lie outside the derived
canonical class. External short cycles alone do not obstruct an embedding:
they occur in positive radical-square-zero examples.

A reduction to the positive classes remains possible but unproved. The
[faithful-tube source check](notes/2026-11-06-165030-problem-12-faithful-tube-classification.md)
records the missing converse in the generalized canonical classification
route and a faithful nonstandard tube. The latter prevents an unrestricted
reduction to standard tubes. Claim 17 transfers a full Kronecker embedding
through a Galois covering with trivial finite-support stabilizer, but does
not provide such a lift for every prescribed tube. Claim 14 likewise needs
its semisimple factorization hypothesis for a proposed vertex separation.

For selfinjective targets, claim 12 gives controlled syzygy and cosyzygy
embeddings for primitive windings through socle-killing monomial quotients.
The weighted-surface sources checked do not show that every homogeneous tube
arises this way. Tubes outside these winding constructions, general biserial
algebras, and non-monomial families outside the recorded positive classes
remain possible places to test the filtered-realization and control conditions.
The earlier [semidihedral check](notes/2026-11-06-132401-problem-12-semid-exceptions.md)
places the scalar symmetric-band candidates in rank-two tubes; those cannot
serve as homogeneous counterexamples.

Claim 18 matches every prescribed tame tube with a generic module of the
same annihilator and endolength equal to its mouth dimension. Its formal
generic fiber has Jordan multiplicity one in that generic family. This does
not identify its formal lattice with a completion at an ordinary parameter.
Bounded bocs coverage of the mouth and its self-extension as objects also
does not establish the required lifting of exact sequences; the
[endomorphism-lifting note](notes/2026-11-06-192507-problem-12-endomorphism-lifting.md)
records this limitation. For Problem 7, the remaining issue is whether a
domestic algebra with a faithful generic module can have a second generic
module. The finite generic count theorem alone does not exclude this.

The remaining literature gaps include Problems 4, 7, and 11–14; preserve
the exact control conventions and field hypotheses. Dated openness and a
failure to find a solution do not certify present-day campaign eligibility.
The [source note](notes/2026-11-06-101149-source-and-question-inventory.md)
remains the bibliographic record for Ringel's survey.
