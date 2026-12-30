# Ledger and active-state history before the 2026-10-07 compaction

Date: 2026-10-07T07:57:37+09:00
Agent: claude (refactor helper)
Type: historical handoff; no new mathematical evidence

This note preserves the former `LEDGER.md` (2,536 lines) and the former
`ACTIVE.md` (1,260 lines) of this thread, removed when the ledger was
compacted at the owner's request. The text below is verbatim except that
headings are demoted two levels and relative links are rewritten for this
directory. It is not current authorization or current state. Read
[LEDGER.md](../LEDGER.md) and [CLAIMS.md](../CLAIMS.md) for the present.

Claim numbers below are the catalog numbers before 2026-10-07. The
[catalog curation note](2026-10-07-075737-claim-catalog-curation.md) maps
them to current numbers, including claims moved from
[brick-conjectures](../../brick-conjectures/CLAIMS.md).

## Former LEDGER.md (verbatim)

### Thread: brick finiteness, g-vectors, and approximation conjectures

Status: active; resumed by the owner September 28
Active mode: full-resolution proof-or-counterexample campaign
Last updated: 2026-10-01T23:03:15+09:00 by /root (paper attribution only)
Claim catalog: [`CLAIMS.md`](../CLAIMS.md)
Related overview: [conjectures around bricks](../../brick-conjectures/LEDGER.md)
Active state: [current campaign](../ACTIVE.md)

#### Paper attribution — 1 October 2026

The version check confirms the existing correction: 2511.12198v3 states the semibrick conjecture as open. The E-infinite brick-BT theorem is restricted and does not close the general targets.

Statement and version comparisons: [bricks](../../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#bricks). Proofs were not audited in this update.

#### Current owner direction

The owner resumed the campaign on September 28 and then redirected it to
conjectures logically connected to brick Brauer--Thrall, with proofs and
certified counterexamples both authorized. The rigid-brick route is set
aside as the primary target. The [current mandate](../../brick-conjectures/NONSTABLE-CAMPAIGN.md#september-28-pivot-to-the-brick-bt-implication-network)
retains the existing target pool and arbitrary-characteristic scope.
The lead's first allocation after this pivot is finite-size semibrick
uniqueness: if the n ordinary simples form the unique n-element
semibrick, must A be brick-finite? Second brick BT implies Enomoto's
infinite-semibrick conjecture, which implies this criterion.
The current tests control brick sizes, extension fibres and bounded-rank
maps. No general Hom-perpendicular descent preserving the hypothesis
has been proved.
Existing quotient and corner reductions are in
[brick-conjectures:17](../../brick-conjectures/CLAIMS.md#17-finite-size-semibrick-uniqueness-descends-to-quotients-and-corners). All full targets remain open.
Independent audits of older agent inputs remain deferred.

#### Finite-size campaign checkpoint

The [quotient-size bound](../../brick-conjectures/notes/2026-09-28-222528-brick-finite-quotients-bound-brick-dimensions-and-action-ranks.md)
in [Claim 54](../../brick-conjectures/CLAIMS.md#54-brick-finite-quotients-control-brick-dimensions-and-action-ranks)
shows that a brick M satisfies dim M<=c dim(IM) whenever A/I is
brick-finite and IM is nonzero. In a minimal counterexample, every vertex
dimension and every nonzero algebra-action rank of a faithful brick are
at least a fixed positive fraction of dim M. Infinitely many bricks with
one bounded vertex would give an infinite fixed-dimensional semibrick.
The uniform constant uses [brick-conjectures:27](../../brick-conjectures/CLAIMS.md#27-brick-finiteness-in-families-and-uniform-bounds)
and is not numerically explicit.

The [extension-fibre proof](../../brick-conjectures/notes/2026-09-28-215823-canonical-extension-fibres-and-semibrick-uniqueness.md)
forces `dim Ext^1(B/N,N)=dim End(B/N)+dim End(N)-1` at every proper
nonzero radical or socle cut under the finite-size hypothesis. Isotypic
cuts give divisibility tests. The unresolved case has all relevant sizes
growing together; neither the size bounds nor these identities bound
the bricks.

The [bounded-rank transfer](../../brick-conjectures/notes/2026-09-28-230535-bounded-rank-maps-and-semibricks-modulo-a-finite-module.md)
in [Claim 55](../../brick-conjectures/CLAIMS.md#55-bounded-rank-maps-give-semibricks-modulo-a-finite-module)
shows that infinitely many ordinary bricks orthogonal modulo maps
through a fixed finite module force an infinite ordinary semibrick.
Under uniqueness, finite quotient profiles bound the cardinality of
such a family. Constructing the required ordinary bricks remains open;
division stable endomorphism rings alone do not suffice. The unbudgeted
goal remains active. These proof checkpoints are proved/agent and have
not been independently audited.

The authorized all-wide proof attempt now has a finite-family reduction:
[Claim 146](../CLAIMS.md#146-e-finiteness-bounds-wide-projective-generators-and-makes-their-collection-finite)
bounds the basic projective generators of wide categories with ambient
projective dimension at most one, and gives the dual injective result.
In a smallest all-wide counterexample, one finite exceptional set now
works for all these reductions simultaneously. The remaining proper
wide categories lie beyond both dimension-one conditions. The
[proof](2026-09-28-235628-e-finiteness-bounds-wide-projective-generators.md)
does not establish their finiteness.

[Claim 147](../CLAIMS.md#147-all-wide-approximation-gives-bounded-stable-witnesses-for-every-large-brick)
now extracts a stable submodule R and quotient Q of dimension at most
dim A from every sufficiently large brick under the all-wide hypothesis,
with Ext^1(R,B) and Ext^1(B,Q) nonzero. This uses rigidity of the
intrinsic generators and does not assume rigidity of B. The witness
set is finite; an infinite source family would share one pair R,Q.
The resulting Hom-perpendicular intersection need not be wide, so
descent or a source bound still requires proof. The
[argument](2026-09-29-002322-bounded-stable-witnesses-from-intrinsic-wide-generators.md)
is proved/agent, not independently audited. No full target is resolved.

The [faithful two-witness test](2026-09-29-004603-two-sided-stable-witnesses-do-not-give-wide-descent.md)
strengthens Claim 89: even with both minimum stable witnesses, both
nonzero Ext groups and the global all-wide property, the intersection
can fail to be wide and can wide-generate mod A. The existing faithful
brick realizes this over a brick-finite algebra. A successful reduction
must therefore use the unbounded infinite family, which that example
does not supply. The new argument is proved/agent, with exact QPA
checks over Q, F_2 and F_3 and no independent proof audit.

The [bounded-generation argument](../../brick-conjectures/notes/2026-09-29-011953-bounded-generation-and-growth-in-brick-chains.md)
in [brick-conjectures:56](../../brick-conjectures/CLAIMS.md#56-bounded-generation-controls-brick-chains-and-proper-brick-quotients)
now controls monobrick chains: under the all-wide hypothesis, bounded
successive cokernels force bounded total growth relative to the first
member. The dual holds for epibrick chains. Large bricks also require
large proper brick quotients and submodules. Under finite-size
uniqueness alone, an infinite bounded-step chain instead produces a
finite semibrick with a non-functorially-finite torsion or torsionfree
class. Excluding that semibrick, or producing the required bounded-step
ordinary brick chains under the all-wide hypothesis, remains open.
The proof is proved/agent and has not been independently audited.

The [open-locus theorem](../../brick-conjectures/notes/2026-09-29-013801-open-wide-loci-and-bounded-semibrick-extraction.md)
in [brick-conjectures:57](../../brick-conjectures/CLAIMS.md#57-open-wide-loci-characterize-brick-discreteness-and-failure-produces-bounded-semibricks)
now shows that failure of open membership for Filt(S) in dimension d
produces an infinite semibrick of bricks of dimension at most d,
preserving any prescribed finite semibrick containing S.
Brick-discreteness is equivalent to open membership in every dimension
for all wide subcategories, and likewise for all torsion or torsionfree
classes. Thus uniqueness forces all these loci to be open. The
complete model of any finite-semibrick category then has no infinite
continuous PI quotient. An arbitrary model can still be infinite and
non-PI, and open membership does not give the missing approximations.
This is proved/agent without independent audit; the full goal is open.

The [finite reflection theorem](2026-09-29-022547-finite-wide-reflections-without-projective-dimension-bounds.md)
strengthens [Claim 136](../CLAIMS.md#136-projective-generators-of-canonical-wide-subcategories-reduce-rank).
A finite intrinsic wide generator gives a finite Hom--Ext reflector,
with a linear dimension bound, without a projective-dimension bound.
Its failure of exactness is measured by the image of the connecting
map from Ext^1 into Ext^2. If the perpendicular is wide, rank drops
by the number of removed simples and canonical torsion-pair transport
applies, even for an infinite-projective-dimension generator.
The [faithful obstruction](2026-09-29-030151-faithful-wide-generators-can-have-nonabelian-perpendiculars.md)
shows that the perpendicular can fail to be abelian even for a faithful
rigid generator over a brick-finite algebra. Its inherited exact
Grothendieck group can still map onto the whole ambient group, so a
finite exact projective generator does not give the required rank drop.
The all-field proof has QPA checks over Q, F_2 and F_3.
A [maximal-semibrick completion](2026-09-29-043006-maximal-semibricks-can-have-nonabelian-perpendiculars.md)
now rules out repairing that reduction by maximality: in characteristics
zero, two and three a maximal rigid three-element semibrick still has
a nonabelian perpendicular, with ambient Grothendieck-group image of
rank four instead of the wide-reduction rank three. Maximality has
an exact finite certificate; no census of bricks is assumed.
Universal extensions of one orthogonal
brick by a fixed finite wide block always terminate, so they do not
provide the missing infinite monobrick chain under the all-wide
hypothesis. This is proved/agent without independent audit. The
general finite-generator and wide-descent steps remain open.

#### Preserved rigid-brick checkpoint

[Claim 126](../CLAIMS.md#126-brick-quotients-of-one-copy-detect-tau-rigidity)
now gives stable minimum quotients detecting failure of tau-rigidity.
For ordinarily rigid modules these witnesses are annihilated by the
right socle of A and have dimension bounded independently of the source.
Under cofinite rigidity one finite set therefore detects every failure.
The [proof](2026-09-28-182124-bounded-stable-quotients-detect-failure-of-tau-rigidity.md)
is proved/agent, not independently audited. The outstanding step is to
bound source bricks with one fixed witness or place them in a smaller
reduction. Finiteness of the witnesses does not establish either assertion.

[Claim 127](../CLAIMS.md#127-universal-quotient-extensions-give-exact-covering-module-tests-and-size-bounds)
now rules out repairing the universal-extension step using only faithfulness
and stability: a faithful stable rigid brick has a stable minimum witness
whose universal extension is not rigid, even though it has projective
dimension one and its Ext to the selected witness vanishes. The
[example and all-field proof](2026-09-28-191702-faithful-stable-bricks-do-not-repair-universal-extension.md)
are proved/agent, with QPA checks over Q, F_2 and F_3. Its algebra is
E-infinite; the test under the campaign's global hypotheses remains open.

#### Audited September 28 literature update

[Mousavand--Paquette, arXiv:2609.31417v1](../../brick-conjectures/notes/2026-09-28-111235-mousavand-paquette-e-infinite-stable-brick-audit.md)
proves that E-infinitude is equivalent to an infinite stable brick family
of one dimension vector, with no tameness assumption. The primary
literature claim is [brick-conjectures:53](../../brick-conjectures/CLAIMS.md#53-e-infinitude-is-equivalent-to-a-fixed-dimension-infinite-stable-brick-family).
Consequently Claim 139's generic grains yield such a family without
E-tameness, and Claim 137's rank-three ordinary rigid-brick finiteness
result now needs no E-tameness either. Those combinations remain
proved/agent because their older inputs have not been independently
reaudited. Claim 87 also records the paper's corroborating Omega_3 example.
With MP-GEOMETRY's remarks, that example [already refutes](../../brick-conjectures/notes/2026-10-04-161608-linear-endomorphism-bound-follows-from-the-literature.md)
the linear endomorphism bound; Claim 88 supplies an explicit faithful family.
The unrestricted targets remain open; the subsequent owner resumption is recorded above.

#### Earlier campaign checkpoints

On September 24 the owner paused the positive-proof campaign and
requested cleanup. All eight full targets remain open; the September 28
resumption above now controls authorization. The last pre-pause proof checkpoint was
`59365ed03` (Claims 141 and 145), at proved/agent status; independent
checking remains outstanding. The
[shared campaign handoff](../../brick-conjectures/NONSTABLE-CAMPAIGN.md#september-24-pause-and-handoff-historical)
records the stopping point, unresolved implications and suggested audit
on a future owner-authorized resumption. Earlier activity statements
below describe the work preceding this pause.

[Claim 139](../CLAIMS.md#139-generic-grains-characterize-failure-of-e-finiteness)
now gives a direct positive bridge: a generic cogen-rigid pure-injective
module yields an integral missing g-vector and an infinite semibrick.
The [proof](2026-09-23-203811-endofinite-cogen-rigidity-produces-an-integral-missing-weight.md)
uses endomorphism-ring lengths in an Euler functional and allows
noncommutative residue division rings. Thus generic extraction, if
established under the residual hypotheses, suffices for these conclusions
without geometric specialization. Extraction remains open. In particular,
the cosilting boundary of the wild hereditary preprojective class contains
no generic point, by Ringel's theorem; an arbitrary boundary cannot be used.
This is proved/agent and resolves none of the eight full targets.

[The ordinary-rigidity test](2026-09-24-023802-ordinary-rigidity-and-generic-grain-detection.md)
now makes the extra hypothesis explicit: a generic module with vanishing
self-Ext and injective dimension at most one over its faithful quotient
is a grain, so Claim 139 applies. Ordinary rigidity alone does not suffice,
even for a faithful generic brick with commutative endomorphism field.
A 15-dimensional example in every characteristic has injective dimension
two and a finite submodule witnessing failure of cogen-rigidity. This
rules out that shortcut; obtaining the required large module and dimension
bound from cofinite rigidity of the finite bricks remains open.

The [pp-subgroup extension](2026-09-23-205335-scattered-pp-subgroups-in-a-grain-force-generic-extraction.md)
uses Krause's generic-extraction theorem and closure of cogen-rigidity:
an infinite grain with no dense pp-subgroup chain already suffices.
Hence an E-finite algebra has only finite Sigma-pure-injective grains;
every infinite grain in the residual case must have dense pp chains.
Forcing a grain outside that dense-chain case remains open.

The audited E-infinite theorem upgrades the conclusion to infinitely
many stable Hom-orthogonal bricks of one fixed dimension without tameness.
The older [Pfeifer consequence](2026-09-23-210846-e-tame-generic-grains-yield-bounded-dimension-brick-families.md)
retains its quantitative bound when the individual Euler class is tame.
The [free-division-ring construction](2026-09-24-053738-free-division-rings-produce-generic-grains.md)
now produces a generic grain from every nonrigid integral class, with
endolength at most dim_k nu P_- for its reduced negative projective term.
It removes the earlier E-tameness assumption from this converse.
Generic-grain existence is therefore exactly failure of E-finiteness
for every A in scope. The endomorphism socle also supplies a generic
brick. Every integral strict numerical torsionfree class has an explicit
endofinite cogen-rigid realization. Proving that brick infinitude forces
a missing integral class remains open; the equivalence and construction
are proved/agent, and no full campaign target is resolved.

[Claim 144](../CLAIMS.md#144-bicompact-cosilting-boundaries-are-constructible-and-contain-no-generic-grains)
now excludes generic grains from every bicompact cosilting boundary,
without a global E-finiteness hypothesis. The proof strengthens Claim 74:
every rational weak separator of a bicompact pair is rigid, so a
minimum-rank Asai counterexample has no nonzero real weak separator.
The same [note](2026-09-24-072327-bicompact-boundaries-have-no-generic-grains.md)
defines the boundary by three coherent Hom/Ext conditions after faithful
reduction. A non-functorially-finite pair would yield a nonzero
constructible category with neither finite-dimensional nor endofinite
objects. Constructibility alone does not exclude that category; its
extra cogen-rigidity must still be used. This is proved/agent and
resolves none of the full targets.

The [scalar-model construction](2026-09-24-064742-scalar-models-for-extracted-generic-bricks.md)
also realizes the extracted generic brick, after allowing multiplicity,
as an A,D-subquotient of that realization, with no increase in D-rank.
This supplies rational matrices over the original free division ring
without assuming that the generic summand preserves its scalars; the
subquotient can be chosen to be a brick over A tensor_k D^op.
Cogen-rigidity of the subquotient and brick-preserving finite matrix
specialization remain unproved.

The [scalar-action criterion](2026-09-24-060939-centrally-finite-scalar-actions-force-brick-families.md)
now gives bounded brick families without E-tameness when a cogen-rigid
module has rank d over a centrally finite division ring of degree s
and is not in Add of a finite module. The family has dimension at most
d s, or d for a commutative scalar field. Producing such a realization
from brick infinitude remains open; the free division ring construction
does not automatically meet this extra condition.

[Claim 140](../CLAIMS.md#140-e-finiteness-makes-sigma-pure-injective-cosilting-modules-finite-up-to-equivalence)
extends the chain-condition consequence to arbitrary modules: under
E-finiteness every Sigma-pure-injective cogen-rigid module has finitely
many finite-dimensional summand types. Hence all Sigma-pure-injective
cosilting modules have finite-dimensional equivalents, and every locally
noetherian 1-cotilting heart is a module category over a finite-dimensional
algebra. A left noetherian target of a minimal cotilting ring epimorphism
is likewise finite-dimensional. The
[countability test](2026-09-24-040506-countable-pure-injectives-and-the-grain-extraction-test.md)
shows that countably generated pure-injective inputs already meet the
chain condition. Every infinite grain under E-finiteness must instead
have uncountable k-dimension, at least dim_k(k^N). Existence of a
nonclassical cosilting module meeting the test remains open; taking
a pure-injective envelope has not been shown to preserve countable
dimension. The [Reiten--Ringel test](2026-09-24-041754-locally-maximal-boundaries-fail-the-reiten-ringel-condition.md)
excludes a countably generated full cosilting module at a proper locally
maximal boundary, independently of P(A). The
[multiplicity dimension bound](2026-09-24-043536-large-simples-force-large-cosilting-covers.md)
also makes C_0 too large for the countability test: an infinite simple S
forces dim_k C_0>=dim_k D(S)>=dim_k(k^N). A countable construction there
must target an individual grain. A direct chain-condition argument for
C_0 remains possible, while a full cosilting module with the chain
condition requires another torsion pair. These results are proved/agent
and resolve no full target.

[Claim 141](../CLAIMS.md#141-e-finiteness-makes-every-universal-localization-finite-and-finitely-determined)
now establishes finite-dimensional detection for every universal
localization under E-finiteness alone. Its target is Morita equivalent
to an E-finite Jasso reduction, and at most n maps from the original
localization set suffice. Its finite image is tau-perpendicular. The
all-wide hypothesis still gives the stronger classification by every
small wide subcategory. This follows from
[Claim 145](../CLAIMS.md#145-e-finiteness-gives-presilting-generators-and-finite-height-for-two-term-thick-subcategories):
every two-term thick subcategory has a presilting generator, and their
inclusion chains have at most n strict steps. The
[proof](2026-09-24-074857-e-finiteness-controls-two-term-thick-subcategories-and-localizations.md)
adapts Garcia's degeneration and reduction argument. Finite height does
not give finitely many such categories. Whether beta(lim f) admits a
universal-localization description remains open; maps of infinitely
generated projectives and general Tor_1-vanishing epimorphisms are not
covered. Demonet and the other full targets remain unresolved.

The [simple-Artinian specialization](2026-09-24-030655-generic-bricks-and-simple-artinian-epimorphisms.md)
identifies generic bricks with infinite-dimensional simple Artinian
epimorphism targets; ordinary self-Ext vanishing is exactly Tor_1
vanishing. Under P(A), such an epimorphism would have to be outside
universal localization. Neither its existence nor its exclusion has
been proved under P(A). The rank-function and localization sources
checked in this allocation do not close that gap. This is an audited
reformulation, not a new conjecture resolution.

[Claim 142](../CLAIMS.md#142-critical-multiplicities-and-finiteness-of-cosilting-covers)
now gives finite detection under direct finiteness of the approximation
ring. Its [absorption theorem](2026-09-24-011703-infinite-large-simples-force-absorption-in-cosilting-covers.md)
shows that an infinite large simple S forces C_0 to be isomorphic
to C_0 direct-sum N_S, with N_S its nonzero critical envelope.
The full endomorphism ring of D(S) over End(S) occurs as a direct
factor of End(C_0)/rad End(C_0). Under P(A), excluding a proper
summand isomorphic to C_0 already implies finite-dimensionality
and functorial finiteness. At the locally maximal boundary this
absorption necessarily occurs, independently of P(A). Deriving
its exclusion from P(A) remains open. A finite number of summand
types does not control these multiplicities.
The earlier [source audit](2026-09-23-234457-noetherian-cosilting-covers-detect-finite-wide-objects.md)
also retains the finite-versus-countable projective distinction in
the silting-localization route. All full targets remain open.

[Claim 9's envelope extension](2026-09-24-014612-finite-decompositions-of-bicompact-heart-injectives.md)
shows that a bicompact large heart already has a finite sum of simple
injective envelopes as a cogenerator, with a semilocal endomorphism
ring. Every small heart object has its injective hull in add E. In
the cotilting case E is also finendo. The
[double-centralizer extension](2026-09-24-033450-double-centralizers-in-bicompact-cotilting-hearts.md)
proves A=End_R(E), where R=End_A(E), and reflexivity of the finite
torsion-free modules. Hom and Ext^1 into E are finitely generated over
R for every finite A-module. Cotilting duality would force E finite
if it were cotilting over R as well; that second cotilting condition
remains unproved. Semilocality of E cannot substitute for the condition
on the canonical cover C_0. Asai remains open.

[Claim 143](../CLAIMS.md#143-all-wide-approximation-gives-finite-cosilting-topology-and-a-decomposition-obstruction)
uses the closed-rigid/wide-interval correspondence to show that P(A)
bounds every compatible closed set to at most n topological
indistinguishability classes. Every associated small HRS heart has
at most 2^n Serre subcategories. An infinite grain must leave either
a minimal closed class of distinct indistinguishable grains or a
closed singleton with a superdecomposable product summand. This proves
the all-wide implication when the relevant spectra are T_0 and the
relevant product classes have no superdecomposable objects. Neither
condition follows from P(A) in the current proof. This topological
restriction is stronger than the earlier unrestricted compactness test,
but it does not resolve any full target.

On September 23 the owner paused the September 22 free-choice campaign
to review excessive concentration on Asai, then resumed it with an explicit
positive-proof objective. Prove one eligible node completely; a certified
counterexample unexpectedly found along the way remains admissible, but
deliberate counterexample hunting is no longer the direction. The renewed
active allocation begins with a general proof attempt for the all-wide
approximation question. No target is resolved. The earlier thread mandates
below retain their provenance.

The overview's
[Claim 50](../../brick-conjectures/CLAIMS.md#50-cofinite-ordinary-rigidity-forces-brick-finiteness-in-rank-two)
uses this thread's boundary pencils to prove ordinary rigid-brick
finiteness for at most two simple classes, with the bound 2r+4 in
rank two. This proved/agent result does not settle any full node.
The higher-rank counting step remains open alongside the all-wide
global finiteness gap.

Its [higher-rank consequence](../../brick-conjectures/notes/2026-09-23-165125-rigid-mutations-and-uniform-rank-two-links.md)
bounds every rank-two reduction by 2r+6 support tau-tilting objects
when A has r nonrigid bricks. Mutation at rigid labels has coefficients
zero or one in the brick-discrete case. Growth of other positive
labels prevents a global dimension-decrease argument; local bounds
have not supplied global finiteness.
The [explicit affine obstruction](../../brick-conjectures/notes/2026-09-23-174437-affine-mutation-graphs-with-rigid-labels-and-finite-links.md)
further shows that rigid canonical labels and hexagonal rank-two links
can coexist with an infinite mutation graph of a finite-dimensional
algebra. Its nonrigid bricks occur outside the canonical labels, so it
does not satisfy the conjecture's cofinite-rigidity hypothesis.

The overview's [Claim 51](../../brick-conjectures/CLAIMS.md#51-rigid-semibrick-pairs-have-finite-extension-categories-under-brick-discreteness)
extends finite-extension control to arbitrary pairs of Hom-orthogonal
rigid bricks under brick-discreteness. Their extension category is finite
Nakayama with at most four bricks. Serial strongly connected Ext blocks
of any finite semibrick give a finite algebra model too. This uses the
one-direction open-orbit theorem without canonical-label assumptions;
branching blocks and the global finiteness step remain open.

[Claim 137](../CLAIMS.md#137-integral-completeness-is-finite-with-finitely-many-nonconvex-wall-directions)
gives a different global mechanism. If mutation walls with at least three
middle summands span only finitely many hyperplanes, coverage of all
integral g-vectors forces brick finiteness. It includes pairwise g-convex
algebras and tolerates infinitely many exceptional walls in those fixed
directions. Hence Demonet, Enomoto and the all-wide implication hold in
this class. Claim 139 now supplies a generic grain and a generic brick
in the brick-infinite case without E-tameness. The audited stable-family
theorem now also gives infinitely many stable nonrigid bricks of one
dimension without E-tameness. Thus cofinite ordinary rigidity forces
brick finiteness for all algebras with at most three simples: in that
rank it supplies the finite-hyperplane hypothesis, while the new
Corollary E supplies E-finiteness. Infinitely
many nonconvex directions remain a separate higher-rank gap. These are
agent proofs in arbitrary characteristic; no full node is solved.

[Claim 138](../CLAIMS.md#138-two-sided-brick-approximations-recover-the-intrinsic-local-algebra)
identifies the Hom space between both canonical approximation modules
of a brick with the dual of the local algebra of Filt(B). For rigid B
this Hom space is one-dimensional and both endomorphism radicals act
by zero. The existing faithful example shows that faithfulness of the
modules does not remove this annihilator. This gives an exact two-sided
identity under the all-wide hypothesis, but no uniform size bound.

On September 22 the owner authorized a fresh free-choice campaign over the
eight non-stable brick nodes, expressly including all four targets below and
the full generic-brick conjecture. Its [mandate](../../brick-conjectures/NONSTABLE-CAMPAIGN.md)
owns the new goal and target selection. This thread retains ownership of its
four targets and their evidence. No new resolution is claimed.

On 2026-09-08 the owner resumed this thread as a full-resolution campaign
on four conjectures for finite-dimensional algebras over algebraically
closed fields, with freedom to select and pivot among them:

1. **Enomoto:** brick-infinitude implies an infinite semibrick.
2. **Demonet:** brick-infinitude implies an integral point outside the
   support of the tau-tilting g-fan.
3. **Asai:** every bicompact torsion class is functorially finite.
4. **Angeleri Hügel–Sentieri:** if every wide subcategory of `mod A` is
   functorially finite, then `A` is tau-tilting finite.

This supersedes the earlier pause and Enomoto-primary/Asai-secondary
allocation. The owner explicitly selected all four, including the
Angeleri Hügel–Sentieri question. The goal is a full-scope proof or a
certified counterexample to at least one of them. A narrower positive
class, finite search, equivalent-strength reformulation, or discovery of
an existing literature solution is not campaign completion. Literature
settlements remove a target from selection while the other targets remain
available.

The working scope is algebraically closed fields without a characteristic
restriction. A counterexample over one such field suffices; a positive
proof with a characteristic restriction must be reported at that narrower
scope and is not silently treated as the full target. Modules are finite-
dimensional; bricks have division endomorphism rings. Proofs, normal
scratch work, literature research, and certified computations are authorized.
Manuscript editing and research targets outside these four are not.
There is no owner-imposed computation cap or fixed route priority.

Audit load-bearing inherited results before use. Existing special cases
and failed routes are evidence, not an agenda. Continue while a credible
in-scope step has worthwhile expected value. Return on exact resolution,
an owner dependency, a precise obstruction across credible routes, or
clearly diminishing expected value, under `docs/CAMPAIGN-CONTRACT.md`.

#### Conventions and exact targets

Let `A` be a finite-dimensional algebra over a field and `mod A` its category
of finitely generated modules.  A brick has division endomorphism ring, and a
semibrick is a set of isomorphism classes of pairwise Hom-orthogonal bricks.

Enomoto's conjecture is Conjecture 5.12 of *Monobrick, a uniform approach to
torsion-free classes and wide subcategories*, arXiv:2005.01626v1, source lines
1213--1217.  Its contrapositive form is:

> If every semibrick in `mod A` is finite, then `A` is brick-finite
> (equivalently, tau-tilting finite).

For a module `M`, write `T(M)` for the smallest torsion class containing `M`
and `F(M)` for the smallest torsion-free class containing `M`.  A torsion
class `T` is compact if `T=T(M)` for some `M`, cocompact if
`T^perp=F(N)` for some `N`, and bicompact if both hold.  Asai's conjecture is
the conjecture at arXiv:2604.04505v1, source lines 242--272.

#### Current theory map

The positive-proof allocation begins with Claim 91's all-wide reduction.
The [wide-interval correspondence](2026-09-23-155035-wide-intervals-and-generation-with-an-ordinary-simple.md)
in Claim 129 now identifies wide categories containing an ordinary simple
with wide categories of the corner deleting its vertex. In a minimum-rank
all-wide counterexample, only finitely many wide categories contain any
ordinary simple. All but finitely many bricks must therefore wide-generate
mod A together with each ordinary simple, or equivalently wide-generate
each vertex-deleted corner after restriction. With at least three vertices
none of these restrictions is a brick. This is an agent-proved induction
restriction, not a finiteness theorem for the remaining lifts. The recent
single-algebra Asai construction below is retained as evidence, not the
current allocation.

The [perpendicular reconstruction](2026-09-23-160520-wide-supercategories-are-determined-in-the-perpendicular.md)
extends this finite-interval argument: for a nonzero finite wide W with
projective generator P of pd_A P<=1, every wide supercategory V is
determined by V intersect P-perp. The perpendicular has a finite algebra
model of smaller rank. In the minimum-rank all-wide case it is brick-finite,
so only finitely many wide categories contain W, and almost every brick
generates mod A together with W. The dual holds for an injective
cogenerator of ambient injective dimension at most one. The exceptional
finite set depends on W; these intervals are not yet a finite cover of
all the remaining bricks. The argument uses the derived projection of an
arbitrary module, rather than restriction of a selected torsion pair.

The [source and projectivity audit](2026-09-23-172844-wide-perpendicular-converse-and-projectivity-audit.md)
identifies all-wide-ff with all-wide-tau-perpendicular, but the latter's
purported finiteness converse in 2302.12217v2 is unsupported by its cited
corollary. No resolution follows from that sentence. Claim 89 also
rules out making a tau-rigid module projective in its own wide closure,
even with ambient projective dimension one and a faithful DIJ quotient.
This blocks that shortcut to a subquadratic endomorphism bound.

[Claim 130](../CLAIMS.md#130-open-source-brick-boundary-models-have-finite-graph-coefficients)
now gives a finite graph-coefficient theorem for open Hom--Ext partners
of a brick generated by a one-dimensional loopless source. The entries
of its natural Hom graph span a finite-dimensional nilpotent algebra.
If the graph detects every self-extension direction, its complete local
model is finite-dimensional. In particular, an infinite model and a
nonzero proper radical exclude a canonical label whenever every nonzero
map from the projective-cover kernel to that radical is epic.
The [proof](2026-09-23-093831-open-section-orbits-force-finite-graph-algebras.md)
works in arbitrary characteristic without noetherian, domain, polynomial
identity, or global-dimension assumptions. For a model without scalar
nilpotents, even one such epimorphism suffices.

The [formal-ratio extension](2026-09-23-105317-formal-path-ratios-and-uniserial-canonical-labels.md)
also puts every path ratio visible to a receiving map at a one-dimensional
vertex into that finite graph algebra. It detects nonnilpotent terms
of higher order, even when their linear self-extension coefficients vanish.

[Claim 133](../CLAIMS.md#133-multiplicity-free-uniserial-canonical-labels-have-trivial-reduced-models)
proves that a uniserial canonical label with no repeated simple factor
has trivial complete model whenever that model has no nonzero nilpotents.
It is therefore rigid. The proof uses the annihilator quotient of its
filtered category and successive finite arrow contractions preserving
bicompactness and the label. It needs no initial source hypothesis and
works in arbitrary characteristic. This closes a 71-dimensional
nonprojective elliptic attachment that has a genuine rigid open receiving
partner despite vanishing first-order detection. The [finite input check](../../../results/brick-semibrick-bicompact/nonprojective-elliptic-attachment.md)
confirms those module calculations over Q; exclusion of every completion
is the separate proof over C.

[Claim 115](../CLAIMS.md#115-canonical-augmentation-models-are-finite-with-matrix-bounds)
therefore closes the entire infinite homogeneous augmentation construction,
in every relation degree. This includes any hypothetical finitely presented
nil input. Endpoint-retaining corners and their quotient-source encodings
are excluded as well. The earlier quantitative matrix bounds remain valid;
their prospective matrix-identity lower bound is no longer needed to close
this construction. These results do not classify other canonical labels
or prove Asai for arbitrary finite-dimensional algebras.

The two localized singular elliptic encodings of
[Claim 131](../CLAIMS.md#131-singular-elliptic-domains-supply-augmentation-inputs-with-nonzero-nilpotent-traces),
of dimensions 37 and 36, are also closed on both canonical boundaries,
as are the preceding localized cubic encodings. Their infinite open
augmentation wide categories remain valid. The singular complete domain
still has a square-zero matrix with nonzero linear trace; such a matrix
does not supply the invariant graph required by an open section orbit.
There is no remaining tail-dimension stratum for these augmentation labels.
The [hereditary Hom--Ext trace identity](2026-09-23-092114-hereditary-tail-euler-traces.md)
retains an independent consequence when the complete model has nilpotents:
vanishing tail Ext rules out any receiving open partner.

[Claim 132](../CLAIMS.md#132-projective-source-reflections-preserve-bicompact-boundaries)
transports bicompact pairs through reflection of a projective source
extension, preserving functorial finiteness and the explicit canonical
boundaries. Its [proof](2026-09-23-101640-projective-source-reflections-preserve-boundary-exclusions.md)
shows that coinducing an excluded brick to a free source, or inducing
it to the dual sink, cannot restore a bicompact completion on either
side. This closes repeated identity prefixes and suffixes of all the
excluded augmentation bricks, even though they can lose the original
epimorphism hypothesis. General one-point extensions remain outside this
reflection theorem; Claim 133 handles the stated uniserial reduced-model cases.

[Claim 134](../CLAIMS.md#134-projective-injective-prefixes-preserve-canonical-boundary-exclusions)
also removes any prefix whose entrance projective is the exit injective.
This includes incidence prefixes of arbitrary finite posets with a least
and greatest element. Inverting the full entrance-to-exit path gives a
finite product category; the canonical-label quotient condition makes
the torsion decomposition restrict to it. This closes such branching
prefixes without a reduced-model hypothesis.
An [explicit mixed bypass](2026-09-23-113413-projective-injective-prefixes-and-a-branching-bypass.md)
escapes that hypothesis. Its 195-dimensional algebra retains the infinite
elliptic model. Every lower class generated by B and a subset of
the six Hom-orthogonal ordinary simples is now excluded over C,
for every upper dimension. The [proof](2026-09-23-114948-infinite-upper-labels-for-the-branching-bypass.md)
combines the conditional path test with infinite upper-label families
of dimensions 37 and 137. A separate family of dimension 33 excludes
T(B,S_z) over every infinite field.
[Claim 135](../CLAIMS.md#135-a-finite-generator-test-certifies-upper-canonical-labels)
provides the general test used here: Hom--Ext vanishing from finite
torsion generators and the proper-quotient condition suffice for an
upper canonical label. A simple socle reduces that condition to one
quotient. The [QPA record](../../../results/brick-semibrick-bicompact/branching-bypass-input.md)
checks two members of each family over Q. A bicompact completion
retaining B as a lower label would need an additional lower label
that is not an ordinary simple. Such completions remain open.
The class T(B,S_z,J), with J the injective at y of the six-arrow
x-to-y tail, absorbs all three displayed families but is excluded by
a [different proof](2026-09-23-122910-exceptional-perpendicular-transport-and-the-tail-injective.md).
[Claim 136](../CLAIMS.md#136-projective-generators-of-canonical-wide-subcategories-reduce-rank)
now removes any nonempty subset of the lower labels whose filtered
category has a finite projective generator P with pd_A P<=1.
The [wide-subcategory reduction](2026-09-23-130504-removing-finite-canonical-wide-subcategories.md)
has a finite perpendicular model with r fewer simples, where r is
the number of removed labels. It preserves and reflects bicompactness
and functorial finiteness. The remaining lower labels are universally
extended by objects of the removed category; upper labels are retained.
The removed labels need not themselves be rigid or have finite
projective dimensions. A minimum-rank counterexample has no such lower
subcategory, nor an upper one with a finite injective cogenerator of
ambient injective dimension at most one. This includes the earlier
individual-label exclusions. Existence of a removable subcategory in
every non-functorially-finite bicompact pair remains unproved.
In the bypass example the transported B has
a 30-dimensional orbit and a 145-dimensional free-arrow family
through it. A [uniform refinement](2026-09-23-123823-lower-companions-must-cross-the-bypass-prefix.md)
excludes every tail-supported lower companion, in all dimensions:
its open orbit makes it a rigid Kronecker brick, and its perpendicular
again has too many free bypass parameters. Prefix-supported companions
alone are also insufficient, by the existing upper family. Thus any
remaining completion of B needs an additional lower label with support
in both the prefix and the tail. Among these, the
[entire preprojective family on z->x](2026-09-23-133509-crossing-preprojective-companions-are-excluded.md)
is now excluded, even with other unspecified labels. A surviving
companion supported on {z,x} must have z-dimension larger than
x-dimension. The [sink-quotient test](2026-09-23-134222-a-completion-needs-a-three-vertex-crossing-label.md)
also excludes completing B with only these and other two-vertex
crossing labels, even alongside arbitrary prefix-supported labels.
Any surviving completion needs another lower label supported on at
least three vertices and meeting both prefix and tail. Those larger
crossing labels remain unclassified. The [first three-vertex supplement](2026-09-23-135518-a-three-vertex-supplement-forces-another-terminal-label.md),
of dimensions (1,6,36) on {o,z,x}, cannot complete B with only
other y-zero labels. It generates I_y^C/S_y in the old suffix;
the injective-kernel test would then force rad B into an open upper
label, contrary to the formal path-ratio theorem. Retaining this
supplement requires a further lower label meeting y and the prefix.
The [old-suffix injective test](2026-09-23-143124-opposite-extensions-obstruct-old-injective-completions.md)
also excludes T(B,I_y^C), where C is the full old suffix on z,x,y.
Its socle quotient is a brick. In any completion retaining B,I_y^C,
every other y-zero lower label is confined to the four middle prefix
vertices, and a further positive-y label is required. Thus the two
explicit supplements cannot be combined. The proof integrates opposite
extensions into a family receiving no maps from either label, which
contradicts bicompactness. The [outgoing-map exclusion](2026-09-23-152140-every-old-injective-completion-needs-a-nonsurjective-outgoing-map.md)
now requires a further positive-y label whose combined map
X_x->(X_y)^6 is nonsurjective, without any support, dimension or
kernel bound. Prefix and extension orbit estimates force a suitable
quotient on z->x; its hereditary Euler form puts the old part of
an injective hyperplane witness in the torsion class. That witness
then contradicts the path-ratio theorem. Nonsurjective outgoing maps
remain the completion test when B,I_y^C are retained.

Claim 130 also allows arbitrary open modules as partners. In particular
an open object of the upper canonical wide category may detect more
self-extension directions than its individual simple labels. Existence
of one such object detecting all directions remains unproved; separate
open detectors need not have an open direct sum.

All eight full campaign nodes remain unresolved. General branching
with mixed relations, repeated simple factors and models with nonzero
nilpotents remain outside the current contraction and graph criteria.
The campaign permits a pivot to any of the other seven eligible nodes.

Claim 82 now preserves and reflects functorial finiteness on the vertex
quotient supported by the intersection of the two finite generators'
supports. In an Asai counterexample whose proper vertex quotients satisfy
the conjecture, both generators must therefore be sincere. The
[proof and Weyl application](2026-09-23-000407-common-support-and-the-weyl-boundary-pool.md)
close a specified 20-brick canonical-boundary pool for the Weyl encoding.
The finite search and numerical separator exclude counterexamples only
inside that pool; larger labels and Asai's full assertion remain open.

[Claim 129](../CLAIMS.md#129-idempotent-inverse-images-preserve-approximation-and-bicompactness)
transports approximation properties through idempotent corners, over
arbitrary fields. Inverse images preserve and reflect functorial
finiteness of wide categories and preserve and reflect bicompactness
of torsion classes. The all-wide hypothesis and validity of Asai's
assertion therefore pass from an algebra to every corner. The explicit
torsion controllers also lift any corner counterexample to the ambient
algebra. No exactness of intermediate extension is assumed.

[Claim 128](../CLAIMS.md#128-algebraically-closed-scalar-extension-preserves-all-wide-approximation)
proves that the all-wide approximation hypothesis and existence of an
infinite semibrick are invariant under algebraically closed scalar
extension. In the brick-discrete case, the entire wide-subcategory poset
is preserved, together with functorial finiteness. This permits changing
the algebraically closed field around a fixed algebra; it does not imply
finiteness of the poset or settle either target. The proof uses finite
projective-generator descent, independently of the all-tame Asai claim.

For an AHS proof, the Mousavand–Paquette cofinite tau-rigidity theorem
provides a global criterion: bound the bricks B with
Ext^1(B,Fac(B)) nonzero. Claim 89's existing finite example has a
faithful rigid B and a proper brick quotient I with Ext^1(B,I)=k,
so the all-wide hypothesis does not eliminate individual exceptions.
Rigidity alone would leave the separate rigid-brick conjecture; see
[the exact distinction and quotient witness](2026-09-09-131608-quotient-extensions-and-the-all-wide-hypothesis.md).
Claim 126 reduces the test to brick quotients of a single copy of B.
A quotient of smallest dimension detecting Ext is automatically a brick.
For rigid B it is proper and has no maps back to B. If Hom(B,I) has
at least two dimensions, absence of an infinite semibrick forces the
reverse Ext^1(I,B) to be nonzero too; see
[the witness reduction](2026-09-09-132301-brick-quotients-detect-tau-rigidity.md).
This does not identify the witness with a minimum-rank endomorphism
image or bound how many source bricks can have such witnesses.
For Claim 89's faithful example the witness is minimal and
wide(B,I) is a proper four-simple category, equivalent to the earlier
12-dimensional D4 quotient. Its algebra model makes B unfaithful,
with annihilator dimension five; see [the exact wide model](2026-09-09-133440-the-proper-wide-model-of-a-faithful-witness.md).
I is now proved to be its unique brick quotient detecting Ext. Restoring
faithfulness by quotienting the smaller model kills that extension and
makes B tau-rigid over a seven-dimensional hereditary algebra. The lost
class is measured by the annihilator's action on its middle term; see
[the exact quotient test](2026-09-09-134446-the-unique-witness-is-lost-under-faithful-reduction.md).
Thus neither faithfulness through the wide equivalence nor preservation
of the Ext witness through a faithful quotient is available automatically.
General proper-wide containment of minimal witnesses remains unproved.
Claim 126 now makes quotient-minimal witnesses a finite monobrick
in the absence of an infinite semibrick. Its minimal members form a
semibrick. Claim 127 uses their universal extension to connect the
quotient test with quadratic endomorphism growth: if the resulting
middle terms are tau-rigid, both the brick and extension kernel must
occupy a fixed positive fraction of each sufficiently large middle term.
The exact remaining tests involve pushout onto Ext^1 and injectivity
into Ext^2 for all brick quotients; see
[the construction and size bound](2026-09-09-135351-minimal-witness-monobricks-and-universal-extensions.md).
Neither test is automatic even in a tau-tilting-finite algebra with
only three bricks. A rigid B with a unique detecting proper quotient I
can fail second-extension injectivity and require an arbitrarily long
sequence of universal I-extensions as the algebra varies. Its eventual
cover has a uniserial I-filtered kernel; see
[the exact obstruction examples](2026-09-09-141035-both-universal-extension-tests-are-essential.md).
These examples have unfaithful B. Whether faithfulness and minimal
brick infinitude force stronger control remains open.

Claim 71 proves Asai's conjecture for every tame algebra over an
algebraically closed field, in arbitrary characteristic. The ordinary
wide category W_L generated by the two canonical semibricks has finitely
many simples. Every finite radical quotient of its complete model is
tame. Claim 120 forces an infinite such model to have an infinite PI
quotient, and Claim 118 excludes that quotient using the two canonical
Hom tests. The resulting finite wide category is all of mod A by the
reflection lemma. See [the proof and Ringel source audit](2026-09-09-032455-asai-for-all-tame-algebras.md).
This extends the earlier defined-Krull--Gabriel result to all tame
representation types. The evidence is proved/agent, not owner-checked.
The wild case and all four campaign targets at full scope remain open.

For an Asai counterexample, W_L must therefore have an infinite complete
model with no infinite continuous PI quotient. Claim 120 now gives an
infinite prime quotient in which every surviving primitive corner has
one of Ringel's wild local quotients of dimension four or five, all with
radical cube zero; see [the refinement](2026-09-09-042803-small-wild-quotients-in-every-prime-corner.md).
This strengthens the existence of an unspecified wild finite quotient.
The model contains both canonical boundaries, although its ordinary
simples need not be canonical labels. A corner quotient need not embed
exactly into mod A, and these local algebras themselves have only one
brick. The small quotient is a model constraint, not an infinite-semibrick
construction.

Claim 91 gives simultaneous quotient, corner and wide minimality for an
Angeleri Hügel–Sentieri counterexample. Under all-wide-ff, every strict
wide inclusion increases the number of simple objects. A counterexample
of minimum rank and then minimum dimension therefore has every proper
quotient, proper vertex corner and proper wide algebra model brick-finite.
Rank supplies descent even when a wide model has larger algebra dimension.
The [corner refinement](2026-09-22-223901-idempotent-corners-and-wide-approximation.md)
also forces all but finitely many bricks to have top and socle supports
partitioning the full vertex set. Infinitely many bricks with one fixed
partition remain possible under the proved constraints. Neither the
finite height of the wide poset nor this support restriction bounds them.

Claims 41–42 apply to an individual monic canonical approximation in
any rank. A nilpotent endomorphism whose square has nonzero nonsimple
image in Filt(D) already gives an infinite semibrick. A map from the
relative top to the socle supplies the pencil parameter, including
when the nilpotent cube is zero. In the absence of an infinite semibrick,
the target is uniserial, each nilpotent square has image zero or D,
and its commutative endomorphism ring has square-zero radical or is
k[t]/(t^3). Its endomorphism dimension is at most logarithmic in its
filtration length; see [the arbitrary-rank proof](2026-09-09-050655-top-socle-pencils-in-arbitrary-rank.md).
In the cubic case that length is odd and the square has simple socle
image, which was already implicit in the rank-two ring dichotomy.
The tests now apply to every uniserial quotient of the target, using
universality for objects of bounded relative Loewy length. Claim 121
now gives a 37-dimensional tau-tilting-finite algebra with a length-five
target and cubic endomorphism ring. All its quotients pass the tests,
so they do not bound the filtration length by four; see
[the alternating example](2026-09-09-063831-an-alternating-length-five-finite-boundary.md).
The length-four, dual-number example remains a separate realization
of a small endomorphism ring.
Image compression proves the dimension bound. It cannot shorten the same
cover: every proper quotient target has a brick cone Z_i with
Ext^1(Z_i,D) nonzero, supplied by its next uniserial layer. Its map
from U also fails the full approximation property; see
[the obstruction](2026-09-08-132910-proper-target-quotients-do-not-shorten-the-cover.md).
This does not bound the original filtration lengths or settle the
existence of the chain.

Claim 122 makes the evaluation map `U tensor Hom(U,X) -> X` monic
for every X in Filt(D) on such a boundary. The associated one-point
extension Gamma[E] therefore embeds all its bricks except its source
simple into mod A, preserving Hom spaces. Any infinite semibrick in
that model transfers to A. Its brick problem depends only on the
faithful action of Gamma on E; see [the transfer and reduction](2026-09-09-064040-monic-evaluation-and-one-point-brick-transfer.md).
This permits constructions beyond End(E)-pencils. The image need not
be closed under ambient extensions, so no all-wide-ff transfer follows.
Claim 124 gives an exact limit of this local test: actual canonical
targets of every length a>=2 have faithful local models Gamma_a[E_a]
with exactly a+2 bricks, while their ambient algebras have an infinite
semibrick for a>=4. All quotient endomorphism rings still pass the earlier
tests; see [the classification and realization](2026-09-09-072024-unbounded-brick-finite-auxiliary-models.md).
The additional information is the target's relation space. Claim 123
proves that, when U is rigid, two minimal relations in E over Gamma
already give an infinite semibrick of dimension vector dimvec D.
Thus absence of an infinite semibrick forces a cyclic or zero first
syzygy of E and at most two loops in Gamma on a nonsimple such edge;
see [the first-quotient argument](2026-09-09-071910-approximation-relations-and-rigid-upper-labels.md).
The test needs an extra injectivity condition when U is nonrigid.
Claim 40 now bounds its kernel by one: at any canonical boundary,
either self-extension kernel having dimension at least two gives an
infinite semibrick, for both monic and epic maps. When both kernels
are nonzero, Claim 125 supplies a secondary class in Ext^1(U,D).
If that class vanishes, compatible lifts yield an infinite semibrick
of dimension vector 2 dimvec D-2 dimvec U on a monic boundary.
An eleven-dimensional tau-tilting-finite example has both kernels
one-dimensional and a nonzero secondary class; see
[the proof and contrasting examples](2026-09-09-075328-both-boundary-kernels-and-the-mixed-lift-obstruction.md).
Thus the one-dimensional failure is a real case. Its transport now
forces every long universal left approximation g:U -> E in a surviving
chain to inject Ext^1(U,U) into Ext^1(U,E). For its cokernel W,
Hom(U,W) is naturally End(E)/(k 1_E); the dual right approximation
also injects the self-extensions of W. See
[the transport proof](2026-09-09-124853-long-approximations-preserve-self-extensions.md).
These injections land in different spaces at successive edges. In the
same finite example, the next label is rigid and the following label
has two self-extension directions; the exact exchange coefficients are
2,1,3. Thus self-extension dimensions are not monotone, and a nonzero
mixed obstruction need not yield a self-extension of the next label;
see [the explicit mutations](2026-09-09-125543-mixed-obstruction-through-a-rigid-mutation.md).
The injection test in fact needs only a nonsimple D-filtered target
with simple top and a map from U inducing f on that top. Thus it holds
on every nonsimple quotient target; their cones satisfy the same
Hom-space formula by bounded universality. See
[the two-layer criterion](2026-09-09-130154-two-layer-detection-of-extension-loss.md).
No argument yet forces termination of the required infinite chain.

Claim 103 excludes every finite strengthening of the standard Weyl
injectivity condition that retains its fraction-division-ring module,
in characteristic zero. The affine-line semibrick of dimension (1,2,2,3)
survives any such finite left controller at all but finitely many
parameters, while any finite right controller with injective e-arrows
receives maps from only finitely many members. Thus a construction
retaining that generic module must allow a noninjective e-arrow in its
finite right controller; merely enlarging the original left controller
cannot work. See [the strengthening theorem](2026-09-09-023312-finite-strengthenings-of-weyl-injectivity.md).
The original fixed-left exclusion remains valid in every characteristic.
The same note shows that openness and rigidity of the right controller
cannot replace injectivity in the bound for this fixed family.

Claim 99 proves that every lower and upper canonical brick of a
bicompact torsion pair has an open orbit in its representation variety.
It now proves more: the extension category of any subset of either
canonical semibrick has open membership loci in every dimension.
Finite canonical Hom detection and a projective incidence space of
nonzero maps give an induction on ambient dimension; see
[the canonical-wide theorem](2026-09-08-230439-canonical-wide-loci-are-open-and-the-cubic-completion-is-excluded.md).
Independently, any functorially finite wide subcategory has
open membership loci in fixed-dimension varieties, and each of its
simple objects has an open orbit. Thus a non-open brick already has
non-functorially-finite extension closure; see
[the finite-epimorphism proof](2026-09-08-134838-finite-wide-categories-have-open-membership-loci.md).
Thus an Asai counterexample's canonical labels must be selected from the
finitely many open brick orbits in each dimension vector, without an
Enomoto hypothesis. The proof combines finite-generator Hom detection
with the open perpendicular description on the opposite side; see
[the argument](2026-09-08-110730-bicompact-labels-have-open-orbits.md).
Claim 100 shows that even an open brick can have a non-functorially-finite
homogeneous wide category: an explicit 14-dimensional acyclic algebra
has such a brick with two self-extension directions; see
[the construction](2026-09-08-112049-open-brick-with-infinite-extension-category.md).
Claim 115 now excludes all of its bicompact completions on either
canonical boundary: x+y is nonnilpotent in k<x,y>/(x^2,y^2), so the
general theorem applies. This subsumes the three earlier explicit
failed repairs. Open-orbit information alone still does not supply
the finite wide category needed by the reflection argument.
The same algebra also separates open membership from functorial
finiteness: its invertible-e wide category has open loci and infinitely
many simple objects. Inside it, Filt(B) has a single open simple but
fails openness already in dimension (2,2,2), witnessed by an explicit
one-parameter family; see [the test](2026-09-08-135845-open-wide-loci-and-the-first-doubled-dimension-obstruction.md).
Claim 107 refutes the remaining conjunction: a 21-dimensional algebra
over C has a one-simple wide category with open membership in every
dimension but neither approximation property. It encodes finite-dimensional
modules of an infinite-order three-dimensional Sklyanin algebra; see
[the construction](2026-09-08-141219-a-one-simple-open-wide-category-without-approximations.md).
Its unique brick B occurs as a canonical lower label of a compact class
and of a cocompact class. Those are different one-sided examples.

Claim 115 now excludes every bicompact completion retaining B on either
canonical boundary. The proof forces the four-dimensional module K of
dimension vector (0,3,1), with e=0 and xyz the coordinate projections,
into both halves of any proposed pair. For an open upper label, the
canonical graded presentation and open-orbit gradability give nilpotence
on its entire e-lift space. This kills its Hom space from K. Every lower
label other than B has an open Kronecker quotient with surjective xyz-row;
that quotient is preinjective and has no map to K. Canonical generation
then gives the contradiction; see
[the complete exclusion](2026-09-08-214859-a-nonnilpotent-linear-form-excludes-bicompact-augmentation-labels.md).
The theorem holds for any connected quadratic algebra with a nonnilpotent
element in degree one, over any algebraically closed field. It requires
no domain, noetherian, or AS regular hypothesis. Thus adding larger or
more complicated labels to this construction cannot produce an Asai
counterexample. Asai's assertion for every bicompact class of this A
has not been proved, and none of the four campaign targets is resolved.

Claim 116 supplies a different 38-dimensional encoding. Its graded
algebra has cubic relations: every linear form cubes to zero, although
(xy)^n remains nonzero. The augmentation brick is open and has two
self-extension directions; its homogeneous wide category has neither
approximation property; see [the construction](2026-09-08-222411-a-cubic-augmentation-example-and-its-first-completion.md).
Every bicompact completion retaining B is now excluded on either
canonical boundary. Scaling the explicit three-dimensional S-module
gives a family through B^3 whose other members have no maps to or
from B. Thus Filt(B) is not open at B^3, contradicting Claim 99;
see [the full exclusion](2026-09-08-230439-canonical-wide-loci-are-open-and-the-cubic-completion-is-excluded.md).
This subsumes the two earlier controller tests as completion exclusions.
Claim 117 retains their independent coefficient-map calculation: the
Hom--Ext perpendicular of two specified rigid modules forces
Ext^2(B,U)=0 and an exact dimension ratio on the last three vertices.

Claim 115 now excludes every infinite homogeneous augmentation input,
including those with only the augmentation finite-dimensional simple.
Claim 118 gives a positive condition on the complete algebra model.
If a canonical wide category is exactly equivalent to finite-length
modules over an algebra finite over a commutative complete Noetherian
local central ring with residue field k, that algebra is finite-dimensional
and the wide category is functorially finite. More generally, an arbitrary
complete model of a canonical wide category has no infinite quotient
finite over such a central ring. A central parameter produces a formal
family through a direct sum of canonical simples, with both generic
Hom directions to the simples zero; this contradicts open membership.
An [exact complete basic model always exists](2026-09-09-005250-canonical-length-parts-have-complete-algebra-models.md):
Gabriel's realization, as stated by Simson, and finite Ext^1 give the
radical-adic topology and finite radical quotients. The category determines
its basic topological isomorphism class. This does not identify a separately
chosen versal deformation hull with that model; see the
[central theorem](2026-09-08-234848-central-finiteness-forces-finite-canonical-wide-categories.md).
The [heart extension](2026-09-09-000718-central-finiteness-controls-the-whole-bicompact-heart.md)
now gives the same quotient obstruction for a complete model of the
entire finite-length part of the HRS heart. If that model itself is
finite over such a central ring, the heart is length and the torsion
class is functorially finite. This handles mixed extensions under the
additional model hypothesis. A coherent derived limit has finite
power-series cohomology and a nonzero generic fiber, contradicting
finite simple detection in the heart. A further corollary covers complete
models with finite monomial path presentations: an infinite such model
has a periodic admissible path, hence an infinite quotient finite over
k[[t]], which is excluded. This is a condition on the heart model;
a monomial presentation of A is not asserted to imply it.
Claim 119 now gives topological finite presentation of every finite
semibrick model in a heart of D^b(mod A). The number of minimal formal
relations from X to Y is its intrinsic Ext^2 dimension, bounded by
ambient Hom(X,Y[2]). Hence a monomial canonical model automatically
has finitely many minimal forbidden paths and is finite-dimensional;
the model's extra finite-list assumption is removed. Arbitrary monomial
quotients still require the finite-list hypothesis, because their module
images need not be extension-closed. See
[the relation bound](2026-09-09-011233-ambient-second-extensions-bound-complete-model-relations.md).
The [PI extension](2026-09-09-004110-polynomial-identities-force-finite-canonical-models.md)
excludes every infinite continuous PI quotient of a complete canonical
model, without a Noetherian assumption. Every infinite PI complete algebra
with finite radical quotients has an infinite prime quotient finite over
k[[t]]. Thus a PI model of the whole finite-length heart part makes the
heart length. More generally, any infinite canonical model must admit an
infinite continuous prime quotient with center k, no polynomial identity,
and every nonzero closed ideal of finite codimension. No PI assertion for
an arbitrary canonical model, or general central-finite quotient, is proved.
Functorial finiteness of arbitrary canonical wide categories remains
unproved; the two finite boundary categories alone also leave
Claim 93's mixed extension-cycle issue. All four campaign targets
remain unresolved.

The independently reusable calculations remain in Claims 108--114.
Linear e-fibres give an open-brick-orbit or infinite-semibrick dichotomy;
every point-filtered brick lift belongs to a fixed-dimension infinite
semibrick; and simple-top open bricks have an explicit finite list.
The graded tails M_n of Claim 112 satisfy
Hom(M_n,M_m)=0 for n>m and Ext^1(M_n,M_m)=0 for all n,m.
They are open bricks in B^(perp_0,perp_1), with both homological
dimensions two for n>=1. In particular, the exclusion of B from
bicompact boundaries does not exclude all open modules in that
perpendicular. Claim 114 identifies their general Hom test with the
homogeneous pieces of a canonical graded module and proves a uniform
nilpotence identity on its degree-one endomorphism space.

Claim 101 supplies a positive boundary: an open brick B with
dim Ext^1(B,B)<=1 has only finitely many indecomposables in Filt(B).
The nilpotence exponent of the local representation scheme's nilradical
bounds their B-filtration lengths. Thus a canonical label of a bicompact
class with an infinite homogeneous extension category needs at least
two self-extension directions. Covers with labels having at most one
self-extension direction preserve bicompactness by Claim 92; see
[the proof](2026-09-08-114446-one-self-extension-direction-and-open-orbits.md).
Mixed extensions between distinct labels remain outside this conclusion.

Claim 102 handles every uniserial block of canonical heart simples,
including blocks crossing the two groups. If a subset's Ext^1 matrix
has every row and column sum at most one, its extension category has
finitely many indecomposables. Rigid cover moves contract an unbounded
cycle to fewer simples until Claim 101 gives a contradiction; see
[the proof](2026-09-08-115804-uniserial-canonical-heart-blocks-are-finite.md).
If the condition holds separately in every strongly connected component,
Claim 93 glues their finite projective generators and the bicompact
class is functorially finite. Thus an Asai counterexample needs internal
incoming or outgoing Ext^1 multiplicity at least two in a strongly
connected component. This cyclic branching case remains unresolved.
Claim 104 blocks a direct contraction induction there: an explicit
two-simple nilpotent length category has no finite generator, although
the removed rigid simple and the remaining universal-extension simple
both generate semisimple categories. This is an abstract obstruction,
not a finite-algebra counterexample; see
[the proof](2026-09-08-123140-rigid-contraction-does-not-preserve-generator-failure.md).
The ambient finite-dimensional algebra, or the interaction with the
crossed simple, must supply the missing step.
Claim 105 makes that ambient gap explicit: a semisimple bicompact
heart over the m-arrow Kronecker algebra has zero intrinsic Ext^2 but
an m-dimensional ambient degree-two space, which becomes Ext^1 after
one cover. Intrinsic second extensions inject into the ambient space;
surjectivity can fail arbitrarily badly. Thus a model of the finite-
length category alone does not determine further mutations; see
[the comparison and example](2026-09-08-124503-ambient-second-extensions-survive-a-semisimple-heart.md).
Claim 106 gives an ambient numerical test for two-simple bicompact
hearts. Crossing the smaller label changes total dimension s+l to
s+|l-a s|. Coefficients at most two force strict descent, unless the
move already reaches an extreme heart. In particular, rigid chosen
labels with cross-Hom dimension at most two cannot persist along an
unresolved greedy path. At a minimum-dimension non-ff state with both
labels rigid, the cross-Hom dimension must be at least three; see
[the proof](2026-09-08-125118-two-simple-bicompact-dimension-descent.md).
The unresolved issue is preservation of the required bounds, and the
argument does not assume that the number of heart simples equals the
number of ordinary algebra simples.
At such a minimum, if both homogeneous categories are functorially
finite, the two labels are sincere. The coefficient itself cannot be
bounded universally: loop-and-arrow algebras realize every positive
coefficient with cross-Hom dimension one in functorially finite pairs,
and those moves still descend to 0. Thus the dimension-weighted ratio
is the remaining issue; see [the refinement](2026-09-08-125758-sincere-minima-and-large-exchange-coefficients.md).

Claim 98 gives a finite-detection theorem for fixed algebra and bounded
generator dimensions. Uniform finite witness bounds exist for failure
of bicompactness and, on the bicompact locus, failure of functorial
finiteness. Only finitely many bicompact torsion classes occur for these
dimensions. Their parameter loci also show that the truth of Asai's
assertion for a fixed algebra is invariant under arbitrary algebraically
closed field extensions. See [the proof](2026-09-08-105138-bounded-generators-and-finite-bicompact-detection.md).
The bounds are existential: no uncertified dimension cutoff becomes a
complete search. Obtaining a usable bound or an algebra-specific
certificate is the outstanding computational step.

Claim 96 proves that all wide subcategories are functorially finite if
and only if every semibrick is left finite, equivalently every semibrick
is right finite. Under this hypothesis, a torsion pair is functorially
finite whenever either half is generated by a semibrick. In particular,
Asai's bicompact conjecture holds for these algebras. The reflection-cone
argument excludes the proper finite wide category left by Claim 95,
using only Hom and Ext^1 followed by an idempotent-kernel argument; see
[the proof](2026-09-08-095704-reflection-cone-and-left-finite-semibricks.md).
The further implication to brick finiteness remains open: it is exactly
the all-semibricks-left-finite conjecture explicitly stated in Asai's
arXiv:2606.15537v1, source lines 2014–2028. This is an equivalent-strength
reformulation of Angeleri Hügel–Sentieri, not campaign completion.

Claim 97 supplies an abstract obstruction to completing this by lattice
properties alone: compact and cocompact elements can coincide in an
infinite algebraic, dually algebraic, completely semidistributive lattice,
even when canonical representations have size at most two and the cover
graph on compact elements is connected and 2-regular. Its single
noncompact element is a limit with no covers. This is not an algebra
counterexample; see [the construction](2026-09-08-101930-compact-cocompact-infinite-polygon.md).

Claim 94 shows that the all-wide-ff property is not preserved by a single
HRS tilt, even at a semisimple functorially finite torsion class of a
representation-finite algebra. Its tilted heart is now explicitly the module
category of a 14-dimensional algebra obtained by a faithful classical
cotilting equivalence, and contains a three-arrow Kronecker Serre
subcategory. Thus even a faithful classical tilting equivalence after
duality does not preserve the all-wide-ff hypothesis; see
[the cotilting construction](2026-09-08-103557-classical-cotilting-does-not-preserve-all-wide-ff.md).

Claim 93 shows that if the two canonical wide categories are functorially
finite, a bicompact non-functorially-finite class must have a directed
Ext^1 cycle crossing between the two groups of heart simples D[-1] and U.
In particular it needs nonzero Hom_A(U,D) and Ext^2_A(D,U). The proof
glues projective generators along the acyclic order of Serre blocks and
uses a finite trace to exhaust the heart. See
[the proof](2026-09-08-090516-finite-serre-block-gluing.md).

Claim 92 proves that a cover of a bicompact torsion class is bicompact
whenever the crossing brick has a functorially finite extension category.
The HRS-heart proof constructs the new simples by universal extensions
and preserves two-sided simple occurrence. Under the global all-wide-ff
hypothesis this resolves preservation of canonical generation at each
cover; finite reachability and termination remain open. See
[the proof](2026-09-08-084624-bicompact-cover-transfer.md).

Claim 91 shows that the all-wide-functorially-finite property passes to
arbitrary quotient algebras, idempotent corners and finite module
categories realized as wide subcategories. Thus an Angeleri Hügel–Sentieri
counterexample may be assumed minimal brick-infinite without losing its approximation
hypothesis. The reduction does not treat mod(A/I) as ambient wide.

Claim 90 proves a new local step for the four-target campaign: minimal
approximations of upper canonical labels into Serre subcategories of
alpha(T) are automatically monic or epic whenever they exist, and their
cones are bricks up to shift. Under the all-wide-functorially-finite
hypothesis these module approximations exist. This removes the local
approximation alternative from the obstruction in Claim 4. Claim 92 now
handles canonical generation across covers under the global hypothesis;
termination remains unresolved.
See [the proof](2026-09-08-082053-canonical-wide-approximations.md).

##### Enomoto side

Claims 34 and 38 now give an elementary test using morphism pencils,
with no rigidity assumption on either endpoint. For bricks `X,Y` with
`Hom(Y,X)=0`, one monomorphism `g:X->Y` whose pushout on
`Ext^1(Y,X)` is injective gives an infinite semibrick of cokernels
when `dim Hom(X,Y)>=2`; the epimorphism version uses pullback and
kernels. In particular `Ext^1(Y,X)=0` suffices. At canonical lower
and upper labels of any torsion class, that cross-Ext vanishing is
automatic. Thus a counterexample must have `dim Hom(U,D)<=1` at
every torsion class, not just the functorially finite ones. For a strict
minimum-rank contraction `B->>I` with multiple quotient directions,
every pullback `Ext^1(I,B)->Ext^1(B,B)` must fail injectivity.
The self-extension-only escape clause has been removed; see
[`2026-09-05-115621-morphism-pencils-and-yoneda-injectivity.md`](2026-09-05-115621-morphism-pencils-and-yoneda-injectivity.md).

Claim 89 rules out forcing a replacement pencil from that local
singularity, even with faithfulness of both modules. A 19-dimensional
brick-finite quotient of the Dynkin `E_6` preprojective algebra has a
faithful indecomposable tau-rigid module of projective dimension one
whose faithful DIJ quotient is rigid and has infinite projective
dimension. Its strict minimum-rank contraction has a two-dimensional
quotient Hom space and zero pullbacks from one-dimensional backward Ext.
Every nonzero map in the pencil is epic. The unbounded sequence and
quadratic centralizers of Claim 32 remain distinctions to investigate;
local faithfulness alone does not provide the repair. See
[`2026-09-05-125216-faithful-brick-finite-singular-contraction.md`](2026-09-05-125216-faithful-brick-finite-singular-contraction.md).

Claim 84 gives a passage from faithful noninjective bricks to
indecomposable modules of projective dimension one with division stable
endomorphism rings. The radicals of their ordinary endomorphism rings
consist exactly of maps through projectives and have nilpotence length
bounded by the Loewy length of the algebra. An explicit all-field example
shows why this does not yet close the remaining open-orbit regime: a
faithful geometrically open brick can have self-extensions, its inverse
Auslander--Reiten translate can be a nonbrick, and killing the images of
the translate's radical endomorphisms can produce a decomposable quotient.
The bound controls nilpotence length, not endomorphism dimension; see
[`2026-09-05-102752-faithful-open-bricks-and-ar-translation.md`](2026-09-05-102752-faithful-open-bricks-and-ar-translation.md).

Claims 85--86 turn the Euler route into a finite numerical test over any
algebraically closed field. Quotient dimension vectors of `DA` define a
rational polyhedral cone of weights admitting injective projective
presentations after positive scaling. Normalizing by module dimension
gives a compact rational polytope. The Cartan quadratic form has a rational
minimum `mu_A` there, attained by an actual module of projective dimension
at most one. If `mu_A<=0`, an infinite semibrick exists. If `A` is
`E`-finite, then `mu_A>0` and it bounds every normalized Euler value
below; minimality is no longer needed. For `X=tau^(-1)B`, the Euler
value remains `1+dim P(X,X)-dim Hom(X,B)`, with `P(X,X)` the maps
through projectives. Thus asymptotic cancellation would force a single
nonpositive witness; see
[`2026-09-05-110833-injective-presentation-cone-and-euler-minimum.md`](2026-09-05-110833-injective-presentation-cone-and-euler-minimum.md).

Claims 87--88 show that this sufficient criterion cannot be forced from
minimal brick-infinitude alone. Wang's minimal brick-infinite `Omega_3`
has `mu_A=1/28>0`, and every nonzero proper quotient has positive
minimum too. It also has faithful indecomposable tau-rigid modules of
dimension `5r-1` with endomorphism dimension `r^2-r+1`, whose DIJ
brick quotients are faithful, rigid, and geometrically open. The inverse
translates of these bricks have square-zero endomorphism radical of
quadratic dimension and normalized Euler values tending to `1/16`.
Thus neither minimality nor faithfulness and openness along the chosen
sequence supplies the desired asymptotic estimate. This algebra already
has an affine-line semibrick of unfaithful bricks with non-open orbits.
Its minimum-rank contractions realize the new pullback obstruction:
`Ext^1(B_r,B_r)=0`, whereas `dim Ext^1(I,B_r)=r+2`. A different
monomorphism pencil `P_1->B_2` recovers the infinite semibrick.
A numerical argument for the residual counterexample must use the global
absence of such brick families, not merely properties of its selected
faithful open bricks; see
[`2026-09-05-113455-positive-euler-minimum-and-quadratic-translates.md`](2026-09-05-113455-positive-euler-minimum-and-quadratic-translates.md).

Claim 83 extends the non-open-brick argument to finite fields and their
algebraic extensions: a finite semibrick extends to an infinite one if a
geometric constituent of one of its bricks has a non-open orbit. The
proof chooses full Frobenius orbits with pairwise zero Hom before
restricting scalars. Consequently a finite-field counterexample must have
open geometric constituents of unbounded dimension; unbounded division
endomorphism fields at bounded geometric dimension cannot supply the
escape. This is a partial result, not a full field reduction. A
six-dimensional local algebra over `F_q` whose algebraic closure has a
Kronecker quotient explicitly rules out unrestricted descent; see
[`2026-09-05-094019-frobenius-avoidance-and-infinite-semibricks.md`](2026-09-05-094019-frobenius-avoidance-and-infinite-semibricks.md).

The renewed route check includes Mousavand--Paquette's 19 August v2
addition: rank-three algebras can have arbitrarily large finite semibricks
of pairwise Ext-one-orthogonal rigid bricks. Rigidity alone therefore gives
no bound by the number of simple modules. These examples already have
Kronecker quotients, so they satisfy Enomoto and do not model its residual
case. Their natural compact torsion classes fail cocompactness over every
field; see [`2026-09-05-092619-rigid-semibrick-candidate-and-quotient-obstruction.md`](2026-09-05-092619-rigid-semibrick-candidate-and-quotient-obstruction.md).

The current version of Nasr-Isfahani, *Semibricks and Brick-finite algebras*,
arXiv:2511.12198v3, treats the conjecture as open (lines 149--153).  It proves
the following useful equivalences.

- An infinite semibrick exists if and only if there is an infinite strictly
  increasing chain of wide subcategories (lines 440--443).
- An infinite semibrick exists if and only if some torsion class has
  infinitely many ordinary upper covers in `tors A` (lines 532--536).
- Consequently, absence of infinite semibricks is equivalent both to the
  ascending-chain condition on wide subcategories and to ordinary
  upper-cover finiteness throughout `tors A` (lines 539--547).
- Brick-finiteness is equivalent to finiteness of the upper covers of `0` in
  the kappa order on widely generated torsion classes (lines 569--583).

Thus a central missing transfer is from ordinary cover finiteness in the full
torsion lattice to the required finiteness in the kappa/wide-subcategory
order.  The withdrawn v1 proof asserted such a transfer without supplying a
valid argument; see claim 1.

Equivalently, using the finite-semibrick/compact-torsion correspondence,
Enomoto's conjecture asks whether

```text
every widely generated torsion class is compact
    ==> every torsion class is compact.
```

This is the most direct bridge toward Asai's compactness language.

The literature proves a stronger fixed-dimension implication: infinitely
many bricks of one dimension yield an infinite semibrick of that dimension.
Consequently Enomoto's conjecture holds for biserial algebras over an
algebraically closed field, since the second brick-Brauer--Thrall conjecture
is known for this class (claim 6).  It also holds for every strongly simply
connected algebra: such an algebra has a preprojective Auslander--Reiten
component, and Mousavand--Paquette's generalized-standard-component theorem
applies.

Schlegel's infinite tau-tilting theory adds another broad literature class
(claim 70).  If the Krull--Gabriel dimension is defined, brick-infinitude is
equivalent to an infinite fixed-dimension brick family, so Claim 6 proves
Enomoto.  Thus an Enomoto counterexample must also have undefined
Krull--Gabriel dimension.

Combining Mousavand--Paquette's reduction results with Asai's
non-rigid-g-vector theorem reduces any minimal counterexample over an
algebraically closed field to the sharply constrained regime (claim 7)

```text
minimal brick-infinite,
not strictly wild,
brick-discrete and E-finite,
only finitely many tau-rigid bricks,
only finitely many unfaithful bricks,
only finitely many bricks of projective or injective dimension at most one,
no generalized standard Auslander--Reiten component,
two-way Hom-nonvanishing inside every irreducible module-variety component.
```

Results requiring infinitely many tau-rigid bricks therefore do not apply
directly to the remaining case. Its unexplored objects are faithful
higher-homological non-tau-rigid bricks, appearing as isolated dense brick
orbits in unbounded dimensions, and irrational accumulation directions of
a rationally complete tau-tilting fan. Claims 85--86 provide an alternative
input through arbitrary modules of projective dimension at most one and
the finite cone controlling their Euler values.

There is nevertheless a sharp quantitative constraint on the infinitely many
indecomposable tau-rigid modules which every brick-infinite algebra has
(claim 32).  In a minimal counterexample their projective-dimension-one tail
cannot be tau-convergent, so its endomorphism algebras have dimension bounded
below by a fixed positive multiple of `(dim T)^2`.  The corresponding
Demonet--Iyama--Jasso brick quotients are faithful, pairwise distinct, and
have no presently established lower dimension bound relative to `T`.  Thus
the tau-fan route has been reduced to a large-local-centralizer problem: any
subquadratic endomorphism bound along an infinite tail, or an infinite
semibrick extracted from the minimal-rank endomorphism images, closes the
conjecture.
For each fixed `T`, those minimum-rank images already form a semibrick.
Determinantal geometry and square-zero give the sharper dimension bound
`min(floor(dim T/2),(1-sqrt(c))dim T+1)` (claim 35).  The remaining escape is
that finitely many such image types recur for each `T` while the quadratic
centralizer dimension is carried by many maps with those recurring image
types or by higher-rank strata.

The radical-layer escape has an additional exact c-vector constraint
(claim 33).  For `R_T=(rad End(T))T` and `B_T=T/R_T`, the quotient map is a
minimal right `add(T)`-approximation,
`Hom(T,B_T)=k`, `Ext^1(T,B_T)=0`, and therefore
`g_T dot dimvec(B_T)=1`.  A minimum-rank map can be chosen in the two-sided
socle of `End(T)`: its brick image is a quotient of `B_T` lying inside
`R_T`.  Either `B_T` itself recurs in that radical layer, or the contracted
brick generates a torsion class inside the unique lower cover of
`T(B_T)`.  On normalized accumulation vectors, the brick part is orthogonal
to the limiting g-vector but may vanish; the positive Cartan value is carried
entirely by the radical part.  Thus the remaining escape is not an arbitrary
quadratic centralizer; it must realize this precise top/radical cancellation
at every large ray.

There is now a direct pencil exit from the strict contraction branch
(claim 34).  Minimum rank makes every nonzero map from the DIJ brick `B_T`
to its proper contracted brick `I_T` epic.  Two independent such maps have
pairwise Hom-orthogonal brick kernels whenever `Ext^1(I_T,B_T)=0`.
More generally, a single quotient map inducing an injective pullback
`Ext^1(I_T,B_T)->Ext^1(B_T,B_T)` suffices. Thus a surviving
counterexample must force one-dimensional Hom or failure of injectivity
for every such pullback. Self-extensions of `I_T` alone are no longer
an escape. The projective minimum-rank locus also has dimension at
least `dim End(T)-(dim T-s)^2-1`, providing a quantitative target for forcing
multiple quotient directions away from that boundary.

The DIJ brick is also the exact primitive c-vector normal to the complementary
facet of the canonical tilting completion (claim 36).  In rank two this turns
the residual regime into an infinite descending chain of unique lower covers:
consecutive tau-rigid modules form the canonical tilting completion, and the
dimension of each cover brick is exactly the `l1`-norm of the next g-vector
down the chain.  Thus the possible normalized disappearance in claim 33 is
not an unstructured loss of mass; it is an extreme norm drop between adjacent
primitive rays of one unimodular fan path.  A double-centralizer shortcut does
not bound this drop because the matching socle multiplicity may vanish.

There is a second parameter-family exit (claim 37).  If two Hom-orthogonal
bricks have a two-dimensional Ext-one space in either direction, the middle
terms of a projective line of extensions form an infinite semibrick.  Hence
every finite semibrick in a surviving counterexample has a
multiplicity-free Ext-quiver.  Together with claim 34, the residual local
geometry must avoid both multiple extension arrows between orthogonal bricks
and unobstructed morphism pencils between the contracted boundary bricks.

In rank two, simple-minded mutation categorifies the adjacent-ray recurrence
(claim 38).  Consecutive cover labels satisfy
`0 -> B_(i+1) -> E_i -> B_(i-1) -> 0` with `E_i` filtered by `B_i`.
A derived Kronecker-pencil argument now removes the former endpoint-rigidity
hypotheses: two independent reverse maps between the consecutive labels
would become a projective line of Kronecker regular simples in the tilted
heart, whose images are actual cokernel modules or shifted kernel
modules and hence an infinite semibrick.  Thus every reverse-Hom space on the
chain is exactly one-dimensional.  A self-extension-free middle label then
has exchange coefficient one, and two adjacent rigid labels give
contradictory positive dimension recurrences.  This proves Enomoto's
conjecture for two-simple minimal brick-infinite algebras of finite global
dimension and forces a self-extending nonperfect boundary brick at least
once every two steps in the residual rank-two chain.

The finite-global-dimension restriction has now been removed on a substantial
non-biserial rank-two class (claim 57).  Wang's classification says that every
brick-infinite connected two-point monomial algebra with radical cube zero has
a quotient isomorphic to the Kronecker algebra, `Omega_3`, or its opposite.
The formerly unresolved minimal quotient `Omega_3` has an explicit affine-line
semibrick of dimension vector `(1,2)`: the connecting arrow chooses the top of
a size-two nilpotent block and the two loops act as `E` and `tE`.  Thus
quotient inflation proves Enomoto's conjecture throughout this class, including
infinite-global-dimension examples.

Wang's larger `Q_1/Q_2` quotient classifications are now covered as well
(claim 58).  The sole non-gentle minimal quotient there is
`Omega_1=k(1->2 with a loop beta)/(beta^4)`.  On a single size-four
nilpotent block, the two-planes
`span(e_1,e_2+t e_4)` give an affine-line semibrick of dimension vector
`(2,4)`.  Therefore Enomoto's conjecture holds for every admissible algebra
on Wang's `Q_1` and every monomial algebra on his `Q_2`, without a
global-dimension or radical-cube bound.

The same program now closes Wang's radical-fifth-power two-loop/two-cycle
class (claim 59).  Its only new minimal quotient is `Omega_5`.  A fixed
framing on dimension vector `(2,3)`, with
`beta_t(e_1)=t e_2` and `beta_t(e_2)=e_3`, gives an affine-line semibrick;
the `mu`, `nu`, and `beta` morphism equations leave only scalars on the
diagonal and zero off it.  Thus every minimal tau-tilting-infinite quotient
in Wang's main two-point monomial classifications now carries an explicit
infinite semibrick.

The older two-point classification results add two more broad exclusions
(claim 60).  Every brick-infinite connected loopless two-point algebra has a
Kronecker quotient.  In Han's complete minimal-wild list, Wang's four
tau-tilting-infinite entries likewise all have Kronecker quotients, while the
remaining entries are brick-finite.  The same verification covers each
Han--Wang Table-T tame model: its infinite entries have a Kronecker or
representation-infinite gentle quotient.  This does not claim that the
conclusion transfers along degeneration to all tame two-point algebras.

The one Wang-II minimal example not used in those quotient classifications is
now closed directly (claim 61).  For `Omega_4`, a size-three `beta_1` Jordan
block framed at its cyclic vector and the parameter
`beta_2(e_2)=t e_3` give an affine-line semibrick of dimension `(1,3)`.
Consequently every minimal tau-tilting-infinite algebra `Omega_1,...,Omega_5`
constructed in Wang's paper now has an explicit module-level infinite
semibrick.

The `Omega_3/Omega_4` families are now subsumed by a general source-projective
mechanism (claim 62).  In a two-point algebra, a non-uniserial source
projective has a radical layer `S_2^m` with `m>=2`.  A projective line of
equal-dimensional submodules in that layer gives cyclic quotients; their
one-dimensional source component forces every inter-quotient morphism to be
scalar, while distinct kernels force that scalar to vanish.  This both
removes Wang's monomial hypothesis for the non-uniserial-source-projective
family and shows that any residual two-simple counterexample with a source
must have a uniserial source projective (dually at a sink injective).

The mechanism is actually independent of rank and source vertices (claim
62).  If `P` is any projective brick, projectivity makes
`Hom(P,P/N)` a one-dimensional quotient of `End(P)=k`.  Hence an infinite
equal-dimension family of submodules `{N_lambda}` gives an infinite semibrick
of quotients `{P/N_lambda}`.  A repeated simple in any radical layer supplies
such a projective-line family.  Thus a residual counterexample cannot have a
projective brick with a repeated radical-layer simple; the dual restriction
holds for injective bricks.

Enomoto's conjecture is now proved for every radical-square-zero algebra
(claim 63), in arbitrary rank.  Aoki's criterion turns tau-tilting
infinitude into a non-Dynkin single subquiver of the separated quiver.  Its
representation-infinite hereditary path algebra embeds fully faithfully in
`mod A` on that fixed sign pattern, so its infinite semibrick lifts with all
Hom spaces unchanged.  Hence a residual counterexample must have Loewy
length at least three.  This complements the Asai result for the same class
in claim 14.

For every self-injective algebra there is a stronger socle reduction (claim
65).  Every indecomposable nonprojective module is annihilated by the
two-sided socle: otherwise an indecomposable projective-injective summand of
its projective cover embeds and splits off.  Thus brick-infinitude and the
existence of an infinite semibrick are each equivalent for `A` and
`A/soc A`.  In radical-cube-zero Loewy length, that quotient has radical
square zero and claim 63 applies.  Weak symmetry and the classification of
radical-cube-zero self-injective algebras are unnecessary.  Any
self-injective Enomoto counterexample therefore has Loewy length at least
four.

The two-point radical-cube-zero class is now closed without any monomial or
quiver-sparsity hypothesis (claim 66).  A nonsimple brick has disjoint top and
socle supports.  With two simples its top is concentrated at one vertex and
its socle at the other; every reverse cross arrow sends the radical at its
source into the forbidden radical-square socle component and therefore acts
as zero.  Infinitely many bricks have the same top vertex and hence factor
through one fixed one-way quotient.  That quotient is covered by diagonal
central reduction, Claim 62 when two loop-composition directions survive,
and the special-biserial theorem in the rank-one residue.  Parallel cross
arrows give a Kronecker quotient.  Thus a two-simple counterexample must have
Loewy length at least four.

The top--socle mechanism extends to arbitrary rank as a finite sign reduction
(claim 67).  For a nonsimple brick let `T` and `S` be the disjoint supports of
its top and socle.  In radical-cube-zero Loewy length, every arrow `i->j`
with `i` outside `T` and `j` outside `S` sends the source radical into the
absent target component of the socle and acts as zero.  Brick-infinitude
therefore concentrates, by pigeonhole, in one fixed quotient obtained by
removing all such arrows.  Vertices in neither support have no arrows between
them and serve only as middle-layer vertices.  The higher-rank radical-cube
problem is now reduced to these top/middle/socle sign quotients; claim 66 is
the complete rank-two instance.

The sign reduction has a radical-square refinement (claim 68).  A selected
brick kills every primitive component of the radical square unless it runs
from `T` to `S`.  Thus a minimal radical-cube-zero counterexample would itself
be a three-block triangular algebra: its `T`- and `S`-corner algebras have
radical square zero, its neutral corner is semisimple, and every nonzero
product of two radical arrows lies in the single off-diagonal `T`-to-`S`
bimodule.  The remaining higher-rank problem is therefore an off-diagonal
gluing problem, rather than a general radical-cube-zero matrix problem.

The projective Grassmannian mechanism also extends to cyclic frames (claim
69).  A module generated at a one-dimensional primitive-vertex component
has one-dimensional Hom to each of its proper quotients, so any
equal-dimensional family of submodules gives a semibrick even when the
framed module is neither projective nor known to be a brick.  Applied to the
three-block normal form, every top-side off-diagonal module after quotienting
the internal `T`-radical action, and dually every socle-side one, must have
multiplicity-free simple radical layers.  This removes repeated endpoint
multiplicity even when relations identify neutral paths with internal paths.

The complementary fundamental-cycle exit is now quantitative (claim 73).
On a connected thin support with all selected arrow scalars nonzero, every
representation is a brick and every vertex-gauge orbit has dimension
`|V|-1`.  A relation locus of larger dimension therefore supplies infinitely
many fixed-dimension bricks.  In particular, undirected cycle rank larger
than the number of surviving relation equations closes Enomoto.  Hence the
Claim 68 survivor is relation-saturated as well as multiplicity-free: every
usable thin cycle is either broken by a monomial-zero path or consumed by
enough independent `T`-to-`S` relations.

Cartan-determinant invariance adds a second quantitative mechanism
(claim 39).  The quadratic diagonal endomorphism spaces of two consecutive
tilting summands force both cross-Hom spaces to occupy a fixed positive
fraction of the full rectangular matrix space.  Minimum-rank maps in an
arbitrary Hom space again have brick images forming a semibrick, so every
large edge now supplies contractions in both directions to bricks of
uniformly smaller dimension.  The self-extensions in claim 38 are precisely
irreducible loop endomorphisms modulo radical squares and maps factoring
through the other summand.  A residual rank-two counterexample must therefore
combine dense cross-Hom spaces, quadratic local corners, frequent genuine
loops, and only finitely many minimum-image types on each individual edge.

The loop escape is now controlled by an exact Yoneda kernel (claim 40).
The filtered mutation target has a unique relative top and socle, and its
exchange coefficient exceeds one precisely when the unique boundary map
kills a nonzero self-extension of the middle brick under pullback.  Two
independent killed directions produce a projective line of length-three
iterated extensions; when the boundary map is monic their cokernels are an
infinite semibrick, with a dual kernel statement for epic maps.  Thus every
monic long edge in a surviving counterexample has exactly one killed-loop
direction.  The residual local model is a single iterated loop direction,
not an arbitrarily branched self-extension space.

The stationary iterated-loop escape also has a sharp length threshold
(claim 41).  If a monic boundary approximation carries a
truncated-polynomial radical shift and has relative length at least four, it
gives explicit
monomorphisms
`(g,(r+lambda*r^(a-1))g):B_(i+1)^2 -> E_i`; their cokernels form an
affine-line semibrick.  Hence a cyclic-uniserial monic coefficient is at
most three in a counterexample.  A larger monic coefficient still has a
simple first radical layer.  The subobject lattice now removes the branching
alternative completely on a monic edge (claim 42): any non-uniserial target
contains a semisimple two-dimensional interval, whose projective line of
stable heart quotients becomes an infinite semibrick of ordinary modules.
Dually the same holds when the right boundary is epic.  Thus every monic-edge
target is uniserial, and non-uniserial behavior is confined to the strict
local-minimum orientation `B_(i+1) ->> B_i >--> B_(i-1)`.  A monic target of
length at least four must instead change its successive self-extension
directions so that no global radical shift survives.

The stationary-shift calculation also survives at that exceptional local
minimum, but in a different form (claim 43).  Canceling the mutation
monomorphism turns the heart family into an affine pencil of maps between the
two outer bricks; its cones are pairwise Hom-orthogonal derived bricks.  A
full generic row or column rank would make the generic cones ordinary
cokernel modules or shifted kernel modules, hence an infinite semibrick.
Thus the stationary local-minimum residue is forced into a two-sided singular
matrix pencil `U -> Z`, with nonzero generic kernel and cokernel,
`Hom(Z,U)=0`, and the point at infinity of the projective pencil factoring
epimorphically and then monomorphically through the middle brick.
The constant-rank case is now excluded as well (claim 44).  If the generic
image had the same dimension as the middle brick, upper semicontinuity at
the factor-through-middle point would make the nearby images bricks of one
fixed dimension vector; orbit-dimension rigidity and the one-dimensional
boundary Hom spaces force infinitely many isomorphism types.  Hence the
surviving pencil rank is strictly larger than `dim B_i` but strictly smaller
than both outer dimensions.
Simple-minded orthogonality now makes the first rank-jump layer categorical
rather than merely linear (claim 45).  The kernel of the epic outer-to-middle
map and the cokernel of the monic middle-to-outer map are themselves bricks,
with zero Hom in the reverse direction.  The induced map between them cannot
have full row or column rank.  If it vanishes, the jump is delayed through a
nonzero one-way brick zigzag `K -> B_i -> L`.  Thus the residual cannot hide
inside nonbrick kernel and cokernel modules; it recursively produces smaller
bricks and one-way maps.

##### Asai side

The renewed campaign tested the standard Weyl universal localization as a
source of a finite-point-free common Hom-zero class. Its matched finite
controllers have nonzero cross-Hom, and the natural torsion correction
collapses the right controller. In general, controllers from one two-term
projective presentation cannot produce an Asai counterexample: cross-Hom
vanishing makes the torsion generator tau-rigid. The
[closed localization test](2026-09-08-083522-weyl-localization-controller-obstruction.md)
preserves the exact obstruction; different-controller encodings remain
unsettled.

Functorially finite torsion classes are bicompact by Smalo symmetry.  The open
direction is `bicompact => functorially finite`.  Asai proves it for
hereditary algebras over an algebraically closed field and for semistable
torsion classes; more generally, a bicompact numerically disjoint torsion
class is functorially finite (arXiv:2604.04505v1, source lines 260--365 and
1080--1145).

Writing a bicompact torsion pair as

```text
(T,F) = (T(M), F(N)) = (^perp N, M^perp),
```

the remaining difficulty is to promote finite generation and finite
cogeneration of the torsion pair to a finite approximation generator.  Asai's
geometric proof succeeds when irreducibility of each fixed-dimension
representation variety rules out equal dimension vectors on both sides; for
general bound quivers, distinct irreducible components are the first genuine
obstruction.

The numerical obstruction now has a canonical minimal form (claim 10).
Minimizing the total length of an equal-class pair `X in T`, `Y in F` forces
not only `Hom(X,Y)=0` but also `Hom(Y,X)=0`.  Over an algebraically closed
field, bicompactness then places the pair on distinct irreducible components,
and the two components are generically Hom-orthogonal in both directions.
Thus the unresolved geometric configuration is an orthogonal pair of
components, not an accidental pair of points.

A corrected QPA cone-intersection screen exposed an important finite-field
caution.  For `GF(2)Q/(ab,ad+cb)` an apparent four-label boundary stabilizes
through total length six, but its upper labels are actually indexed by all
closed points of the affine line: an irreducible polynomial `p` of degree `m`
gives a minimal extending brick of dimension `(m,2m,m)`.  Hence the boundary
is infinite.  Finite-field searches must close rational parameter families
under closed points of unbounded degree before treating a boundary as finite.

There is now an exact HRS-heart formulation (claim 2). For the intermediate
heart `H=F*T[-1]`, bicompactness is equivalent to all three of:

- `H` has only finitely many simple objects;
- every nonzero object of `H` has a simple subobject; and
- every nonzero object of `H` has a simple quotient.

Functorial finiteness is equivalent to `H` being a length heart. Thus the
remaining categorical issue is whether a finite two-sided simple boundary
can support an infinite composition process. Any failure must carry a
positive `K_0` relation across `(T,F)`, matching Asai's numerical-disjointness
obstruction.

There is also an exact canonical-label formulation (claim 4).  If `D(T)` and
`U(T)` are the lower and upper brick labels of a bicompact torsion class,
then `D(T) disjoint-union U(T)[1]` is a finite maximal semibrick pair and its
two halves generate the complementary torsion classes.  Asai's conjecture is
equivalent to saying that every such canonical pair thickly generates the
derived category.  The pair is automatically a two-sided spanning class: it
detects every nonzero derived object by maps both from and to its shifts.
Thus a counterexample would have to generate a proper thick subcategory with
zero two-sided orthogonal which is admissible on neither side.  Every nonzero
boundary map `U -> D` is automatically monic or epic; the unresolved mutation
issue concerns approximations by finite extension closures rather than
individual maps.

Sentieri's 2026 exchange theorem also gives a precise local transfer (claim
3): every lower neighbor of a bicompact torsion class remains cocompact, and
it is bicompact whenever it is widely generated.  Dually, every upper
neighbor remains compact and is bicompact under wide cogeneration. The
obstruction to propagating bicompactness along covers is therefore exactly
the wide-generation defect already visible on the Enomoto side, together
with the possibility of an infinite cover path if no decreasing invariant is
available.

Asai's conjecture is now proved for every finite-dimensional gentle algebra
over every field (claim 5). Chan--Demonet's complete torsion-class
classification has a power-set coordinate for each periodic string;
compactness and cocompactness force this coordinate to be both finite and
cofinite, which is impossible. The remaining aperiodic case is removed by a
finite-state argument. The canonical finite brick generator makes the
underlying confined-string torsion set regular, and the positive-crossing
exclusion defining its maximal noncrossing boundary is regular as well. An
unbounded boundary string therefore forces a periodic boundary cycle, already
excluded by the parameter argument. Only bounded long strings remain, which
are precisely the support-tau-tilting, hence functorially finite, stratum.

There is also now an exact large-heart and module-theoretic obstruction
(claim 8).  Quotienting by the torsion radical of the regular module preserves
compactness, cocompactness, and functorial finiteness and makes the torsion
pair faithful.  For a faithful compact torsion class, functorial finiteness is
equivalent to the Reiten--Ringel condition.  Hence a bicompact counterexample
must have both an infinite monomorphism ray in its torsion-free class with
uniformly bounded torsion cokernels and, dually, an infinite epimorphism coray
in its torsion class with uniformly bounded torsion-free kernels.  Equivalently,
the associated large cotilting heart is locally coherent but not locally
noetherian, and its cotilting module is not Sigma-pure-injective.

The atom-spectrum refinement in claim 9 makes this defect concrete.
Bicompactness forces every simple object of the large HRS heart to be one of
its finitely many small canonical simples, and the second socle of each
simple injective hull is already finite.  A counterexample is therefore
equivalent to a nonzero finitely generated but non-finitely-presented object
with zero socle; dually there is a finitely cogenerated pro-object with zero
top.  The obstruction is a phantom boundary object, not an omitted family of
large simples.

Claim 71 now closes Asai's conjecture throughout tame representation
type, without a Krull--Gabriel-dimension hypothesis. Its complete-algebra
argument uses Ringel's local classification and the ordinary wide category
generated by the canonical boundaries; it does not assume that the HRS
heart's complete model is tame. An Asai counterexample must be wild.
Claim 70 retains the independent Enomoto result for algebras whose
Krull--Gabriel dimension is defined.

The remaining model-theoretic obstruction has a two-functor normal form
(claim 72).  For a bicompact presentation, the simultaneous Hom-zero class

```text
D(M,N)={X | Hom(M,X)=0=Hom(X,N)}
```

is definable but has no nonzero finite-dimensional objects.  Every common
point of the two Schlegel support subsets lies in this finite-point-free core.
The unresolved use of this obstruction is now in wild representation type;
the earlier possible tame boundary is excluded by Claim 71.

Claim 11 gives a finite-dimensional dichotomy inside this phantom regime.
Every relative `T`-simple is a quotient of a finite lower label and every
relative `F`-simple embeds into a finite upper label, so both sorts of bricks
have uniformly bounded length.  If either relative-simple collection is
infinite, equal-dimension pigeonholing immediately produces an infinite
semibrick.  Otherwise both `T` and `F` are extension closures of finite
monobricks.  For Asai's conjecture the infinite case is not itself excluded,
so its dependency behavior must also be retained.

In the non-strictly-wild case, the infinite branch is more rigid than the
bare dichotomy suggests (claim 47).  After thinning, infinitely many
relative simples of one fixed dimension all embed into one upper label (or
are quotients of one lower label), are pairwise Hom--`Ext^1`-orthogonal off
the diagonal, and each has a self-extension.  Their framing points have a
positive-dimensional irreducible closure, while every complementary
quotient or kernel lies in the opposite torsion half.  Thus the induced
`Ext^1`-quiver has only loops.  This is not itself a contradiction to
functorial finiteness: the missing input is the finite opposite boundary and
its control of those complementary modules.

Claim 12 now gives the exact global dependency criterion, without assuming
that either relative-simple collection is finite.  Embed every relative
`F`-simple in an upper label, map a lower label onto every relative
`T`-simple, and record the factors of the resulting torsion cokernels and
torsion-free kernels.  The locally finite-outdegree graph presents a length
HRS heart exactly when it has neither a directed cycle nor a one-sided
infinite directed ray.  If one relative-simple side is finite, a ray must
repeat and contain a cycle.  Hence every counterexample not already carrying
a finite cycle has both relative-simple collections infinite and a genuinely
two-sided-infinite alternating ray.  Finite segments whose endpoint bricks
have the same dimension vector already yield structured positive `K_0`
equalities across `(T,F)`.

Over an algebraically closed field, claim 13 eliminates every unbranched
cycle.  In that case the sums of the upper and lower labels are extensions
of the same fixed module by the same fixed module, so they lie in one
irreducible linear extension family; this contradicts the component
separation forced by bicompactness.  A counterexample must therefore have a
genuinely branched compulsory cycle.  If all relative simples on either
side are already boundary labels, the dependency graph has no cycle or ray
and the torsion class is functorially finite.

The entire dependency residue now has an exact deformation-theoretic
location (claim 46).  On a cycle, the `F`-side and `T`-side modules degenerate
to the same split relative-simple graded, which component separation forces
onto at least two irreducible components.  The second extension can moreover
be oriented: some torsion relative simple `C` and torsion-free relative
simple `B` on the cycle support satisfy `Ext^2_A(C,B)!=0`.  If all such
groups vanished, both cross-extension presentations would deform over the
same pair of endpoint components and their middle terms would lie in one
component, contradicting separation.  The oriented class has a further
finite localization: it either survives in `Ext^2_A(D,U)` between a
canonical lower and upper label, or the two label exact sequences force a
nonzero same-side `Ext^1` between relative-simple factors in an attached
kernel or quotient.  Thus the branching escape is now confined to degree
one inside one torsion half.  On a cycle-free infinite ray,
bounded dimensions and finitely many components give a finite segment whose
endpoint bricks lie in one component.  The two side gradeds differ only by
those endpoints, so direct sum with their component bridges the gradeds;
at least one again lies on two components.  In either case a finite support
has nonzero self-`Ext^2`, hence contains relative simples `P,Q` with
`Ext^2(P,Q)!=0`, including projective-dimension-at-least-two and
injective-dimension-at-least-two factors.  Thus every bicompact
counterexample has a finite second-order witness even when its primary
combinatorial obstruction is an infinite ray.

The first genuine branching-to-family conversion is now available
(claim 48).  If the oriented second-extension class dies on an aligned
nonsplit relative-length-two branch, the branch class itself and the lifted
cycle class are linearly independent.  A rigid repeated endpoint therefore
forces a two-dimensional same-side `Ext^1`; when the two relative-simple
factors are Hom-orthogonal, their extension pencil is an infinite
semibrick.  The smallest QPA survivor has exactly this form.  The residual
cycle configurations must instead use canonical `Ext^2`, a self-extending
or Hom-comparable repeated endpoint, or a longer/misaligned filtration.

The longer/misaligned residue now has an exact corner model (claim 49).  For
the canonical presentations `0->K->D->C->0` and
`0->B->U->Q->0`, the double-kernel part of `Ext^2(C,B)` is the quotient of
`Hom(K,Q)` by maps extending through `D` or lifting through `U`.  Thus an
oriented class with both partial boundary images zero is represented by an
honest stable map `K->Q`; if a partial image survives while the final
canonical image dies, claim 46 detects the class by a one-sided same-side
`Ext^1`.  These mechanisms can overlap: a double-kernel class may also have
same-side lifts.  The Verdier quotient identifies `C` with `K[1]` and `Q`
with `B[1]`, but no nonvanishing in that quotient follows merely from the
exact sequence.  When
`Ext^2(D,B)=Ext^2(C,U)=0`, the remaining obstruction is therefore a finite
linear-algebra test on ordinary Hom spaces.  If the globally minimum-rank
locus in `Hom(K,Q)` is not swallowed by the factorization denominator,
claim 39 gives brick-image representatives; otherwise the stable corner has
a genuine higher-rank floor.

The minimum-rank-survival branch is now itself first-order (claim 50).  If a
surviving map `K->Q` has global minimum rank and brick image `M`, pushing the
lower label extension to `M` and pulling the upper label extension back to
`M` give two nonzero first-extension classes whose Yoneda product is the
corner class.  If `M` lies in one torsion half, devissage returns to a
same-side `Ext^1` between relative simples; if it is mixed, its nonsplit
torsion decomposition is a strictly smaller cross-boundary brick.  A fixed
mediator has an exact tensor description through the two relative Hom
quotients.  Thus the genuinely new corner residue is only the strict
rank-floor case where every globally minimum-rank map is swallowed by the
factorization denominator.

That strict floor now has a precise local form (claim 51).  A least-rank map
outside the denominator has indecomposable image `M`, and every nonunit of
`End(M)` becomes a denominator map after sandwiching between `K->>M` and
`M>->Q`.  Hence `M` is a brick, returning to claim 50, or every nonzero
radical endomorphism gives an isotrivial rank-jump pencil from a lower-rank
denominator map to the scalar line of the corner class.  The radical kills
the corresponding nonzero Yoneda product `beta alpha`; if it acts nontrivially
on either factor, that factor already has two independent first-extension
directions.  The irreducible residue is therefore simultaneous radical
annihilation on both boundary extension classes, not a general matrix-pencil
pathology.

The simultaneous-annihilation residue has radical Loewy length two
(claim 52).  Vanishing of `h alpha` extends `hp:K->M` across the lower label,
and vanishing of `beta g` lifts `jg:M->Q` through the upper label.  Their
composite is a map from a lower label to an upper label and hence zero, which
forces `gh=0` for arbitrary radical directions.  Thus every nonbrick corner
mediator either exposes two independent first-extension directions or has a
local radical-square-zero endomorphism algebra carrying the nonzero Yoneda
product.  The remaining local split is now a single dual-number direction
versus a projective family of square-zero radical maps.

The square-zero mediator itself now descends to smaller modules (claim 53).
For `R=rad End(M)`, its endomorphism socle `E=RM` lies in the common radical
kernel `Z=ann_M(R)`, and `R` is exactly `Hom(M/Z,E)`.  If `dim R>=2`, the
residue is therefore a smaller Hom pencil whose minimum-rank images are
bricks.  If `dim R=1`, then `M/Z` is isomorphic to the brick `E`; the
mediator has `E` at both ends and only `Z/E` can intervene.  The equality
`Z=E` is a nonsplit self-extension, while `Z/E!=0` is the precise stationary
longer-branch obstruction.

The torsion decomposition of that mediator removes the remaining abstract
local-algebra ambiguity (claim 55).  If `0->T_M->M->F_M->0`, simultaneous
boundary annihilation gives
`rad End(M)=Hom(F_M,T_M)`: every radical endomorphism is exactly an
off-diagonal map from the torsion-free quotient to the torsion submodule.
The two boundary classes either expose a same-side `Ext^1`, or project to
nonzero cross-extensions killed by every member of this reverse-Hom space.
Together with the torsion-decomposition class they define a threefold
Massey/Toda bracket whose chosen representative is the nonzero stable-corner
product.  Its full indeterminacy may be larger than the canonical stable
denominator, so the residue is now a killed reverse-Hom/Massey configuration,
not yet a contradiction.

There is now a separate hereditary-transfer theorem covering every
radical-square-zero algebra over an algebraically closed field (claim 14).
Aoki identifies each sign interval of its torsion lattice with the upper
interval of faithful torsion classes of a hereditary radical-square-zero
algebra, compatibly with functorial finiteness.  Relative bicompactness in
that upper interval is global: its lower endpoint is compact and the ambient
torsion lattice is bi-algebraic.  Asai's hereditary theorem therefore applies
on every sign interval.  This includes wild and cyclic radical-square-zero
algebras and is independent of the string-boundary arguments for gentle and
Brauer graph algebras.

Both campaign targets are invariant under central-radical reduction (claim
64).  A central radical element acts nilpotently on a brick and hence acts
as zero, so quotienting by an ideal generated by such elements leaves all
bricks and their Hom spaces unchanged.  The DIRRT reduction is simultaneously
an isomorphism of complete torsion lattices and of the functorially finite
strata, so it preserves bicompactness and functorial finiteness as well.
Aoki observes that the socle of a weakly symmetric radical-cube-zero algebra
satisfies this hypothesis and that the quotient has radical square zero.
Claim 14 therefore proves Asai's conjecture for every such algebra over an
algebraically closed field.  Claim 65 gives the stronger Enomoto statement
without weak symmetry.

Weak symmetry can also be removed on the Asai side, by a different transfer
(claim 65).  If every indecomposable module outside a quotient `A/I` is
projective-injective, intersecting a bicompact torsion class with `mod A/I`
preserves both finite generation and finite cogeneration.  Once the quotient
class is functorially finite, the finitely many projective-injective modules
belonging to the original class can be added to its generator.  For a
self-injective algebra, the quotient by its socle has exactly this property
because every nonprojective indecomposable descends.  In radical-cube-zero
Loewy length the quotient has radical square zero and claim 14 applies.  Thus
both campaign conjectures hold for every self-injective radical-cube-zero
algebra over an algebraically closed field, and a self-injective
counterexample to either must have Loewy length at least four.

The same conjecture also holds for every geometrically irreducible algebra
over an algebraically closed field (claim 15).  In that class every
fixed-dimension representation variety is irreducible, so Asai's component
separation forces numerical disjointness and his numerical theorem gives
functorial finiteness.  This includes all truncated polynomial algebras
`k[x]/(x^m)` and known nonlocal two-vertex families.  It is independent of
claim 14: the new class contains Loewy-length-at-least-three algebras, whereas
arbitrary radical-square-zero algebras may have reducible representation
varieties.

Tau-tilting reduction now gives an inductive structure theorem for the
remaining problem (claim 16).  Inside a Bongartz interval
`[Fac U,^perp(tau U)]`, Jasso's reduction preserves and reflects both
bicompact counterexamples and functorial finiteness.  The reflection of
bicompactness uses the two-ended interval lemma: the lower endpoint is compact,
the upper endpoint cocompact, and the torsion lattice is bi-algebraic.  Hence a
minimum-rank counterexample has no nonzero compatible tau-rigid direction.  In
particular, its torsion class contains no projective module and its torsion-free
class contains no injective module.

Claim 17 shows that even finite global dimension, full `K_0` rank, and
two-sided spanning are not enough to replace the canonical two-boundary
condition.  A hereditary tilting heart turns any finite weak nonclassical
semibrick lying in its generated half into a proper compact torsion class
with no upper neighbor.  In particular, the canonical algebra of weight type
`(2,6,6)` has a 13-element semibrick of modules, equal in cardinality to
`rank K_0`, which spans on both sides but is not classical; its compact
torsion class is a one-sided dead end and is not cocompact.  Any geometric
counterexample construction must therefore create both finite boundaries
simultaneously rather than import a weak generator through one tilting half.

The bounded-heart classification now proves Asai's conjecture throughout
domestic and tubular weighted-projective-line type (claim 18).  Chao Sun's
classification implies the stronger statement that every non-length bounded
heart in `D^b(coh X)` has infinitely many simple objects: its non-length core
is either a support-split HRS heart, an irrational slope-cut heart, or a
recollement containing one of these, and the ordinary points supply infinitely
many simples.  A bicompact HRS heart has only finitely many simples, so it is
length.  This covers every canonical algebra of domestic or tubular type and
every finite-dimensional algebra derived equivalent to one, including the
representation-infinite tubular cases.

The conjecture is also closed under passage from a hereditary algebra to its
entire derived-equivalence class (claim 19). Every bounded heart in the
derived category of a finite-dimensional hereditary algebra is an iterated
recollement of HRS hearts attached to the hereditary factors of its refined
`t`-sequence. A finite two-sided simple boundary descends to every factor;
Asai's hereditary theorem makes each factor a length heart, and length then
ascends through the recollement. Thus Asai's conjecture holds for every
piecewise-hereditary algebra of quiver type over an algebraically closed
field, including wild acyclic, tilted, and iterated tilted type.

Elagin's classification of thick subcategories gives a sharp description of
the first unresolved geometric core (claim 20).  For any hypothetical
counterexample derived equivalent to a weighted projective line, the thick
closure of the finite canonical semibrick pair is quiver-like,
`D^b_0(kQ)`, for a finite quiver `Q`; at least one component of `Q` has an
oriented cycle.  Indeed the alternative big subcategory is admissible, while
an acyclic finite `Q` is generated by an exceptional collection and is again
admissible, contradicting claim 4.  Its intersection with `coh X` is a
finite-simple hereditary length category of nilpotent quiver representations.
This geometric cycle is not yet identified with claim 12's alternating
substitution cycle, so the next issue is to connect the two cycle mechanisms
using the canonical two-boundary condition.

At the hereditary weighted-line level, Crawley--Boevey's irreducible
presentation varieties recover the decisive geometric part of Asai's
hereditary proof (claim 21).  Every torsion pair in `coh X` generated and
cogenerated by finite objects is numerically disjoint: an equal-class pair
would give two nonempty Hom-vanishing opens in one irreducible presentation
variety.  A rational linear form strictly positive on the torsion half and
strictly negative on the torsion-free half would then give an integer-valued
decreasing length function on the HRS heart.

Claim 22 now supplies that strict separator for every torsion pair occurring
directly in `coh X`, including wild type.  In Crawley--Boevey's numerical
coordinates the compact cone is rational polyhedral.  The closure of the
cocompact cone is also rational polyhedral: its nonclosedness comes only from
negative ordinary-torsion elementary modifications such as
`O(-np) subset O`.  The compact side necessarily contains the positive
ordinary-torsion class `delta`; numerical disjointness therefore prevents
the added boundary from meeting it.  Strict rational separation gives an
integral length function on the HRS heart.  Hence the remaining wild
weighted-line obstruction is no longer a direct slope-cut heart: it must be
a higher-width heart supported by the nonadmissible cyclic quiver-like core
of claim 20.

Sun's arbitrary-type adjacent-width decomposition pushes this further
(claim 23).  If a bounded heart with the finite two-sided boundary contains
shifted vector bundles in at most two consecutive degrees, it is a
recollement of a direct HRS heart over a smaller weighted projective line and
a finite Dynkin heart.  The boundary descends; a formal one-way HRS lemma
turns it into finite generation and cogeneration on the weighted-line
factor, so claim 22 makes that factor length.  Hence a surviving wild
weighted-line counterexample contains vector bundles in at least three
distinct shifts.  This isolates higher cohomological width, rather than an
ordinary slope cut, as the remaining geometric obstruction.

There is also now a minimal-rank reduction through Ext-projectives (claim
24).  Every indecomposable Ext-projective in an aisle over a hereditary
category is exceptional, so its admissible recollement removes a `D^b(k)`
factor and passes the finite two-sided boundary to a smaller-rank
piecewise-hereditary category.  A minimal counterexample therefore has no
Ext-projectives and, dually, no Ext-injectives.  Sun conjectures in arbitrary
weighted-line type that an aisle with no Ext-projectives is a shifted direct
HRS aisle.  Claim 22 closes that outcome, so the residual wild case would
simultaneously be a counterexample to this direction of Sun's conjecture.

The standard-homology filtration gives nonadmissible quiver-like
obstructions at every proper level (claim 25).  Any admissible proper core
would give a compatible recollement and contradict minimum-rank descent.
In particular, the lowest and highest of the at least three vector-bundle
strata each produce a proper nonzero quiver-like core with a nonzero
torsion-free factor.  Claim 54 supplies the nonformal tilting-torsion
argument which makes these two extreme cores finitely generated; hence they
are finite cyclic quiver-like categories and their oriented cycles lie
entirely among vertex-like vector bundles.  No analogous finite-generation
assertion for every intermediate homology core is needed.

The finite boundary still supplies a useful exact normal form (claim 26).
After splitting finite preaisle and copreaisle generators into shifted
sheaves, each standard homology stratum is the intersection of two finite
Hom/Ext perpendicular conditions, and a heart stratum is the intersection
of four.  Thus the residual homology core is not arbitrary: it is the wide
closure of a finite-perpendicular narrow subcategory of `coh X`.  Classifying
when such a vector-containing class has finitely generated or admissible
wide closure is now the local weighted-line problem.

Twist invariance excludes torsion-only control at either extreme (claim 27).
In the finite-perpendicular normal form, the copreaisle generator controlling
the lowest vector-bundle stratum must have a positive-rank summand in the
relevant upper degrees; dually, the preaisle generator controlling the
highest stratum must have a positive-rank summand in the relevant lower
degrees.  Otherwise the extreme narrow class is invariant under a
weighted-line twist, and its vector-containing wide closure is big and
admissible, contradicting claim 25.  Thus the residual obstruction is
genuinely coupled by vector bundles on both sides, not by torsion tubes.

The finite controller itself now carries two explicit cyclic obstructions
(claim 28).  The maximum-degree sheaves in a finite copreaisle generator have
an oriented Ext-cycle, and the minimum-degree sheaves in a finite preaisle
generator have one as well.  This follows directly from the Serre criterion:
an outer vertex without the required Ext-arrow would produce an
Ext-projective in the aisle.  A cycle cannot mix torsion and vector bundles.
It is therefore either a finite vector-bundle cycle or lies in one tube, in
which case its thick closure contains a sphere-like torsion sheaf.  This
finite dichotomy bypasses the still-open finite-generation question for the
homology-wide cores.

Sun's tube and width lemmas eliminate the torsion-cycle alternative entirely
(claim 29).  Every outer controller summand lies in the heart at its displayed
shift.  A torsion Ext-cycle would therefore generate a nonexceptional
indecomposable torsion sheaf in the heart, forcing all heart vector bundles
into two consecutive shifts and contradicting claim 23.  The maximum-degree
copreaisle slice is consequently all vector bundles and cyclic.  The
minimum-degree preaisle slice has a vector-bundle cycle, while its torsion
subgraph is acyclic.  The residual obstruction is now finite and
vector-bundle-theoretic on both controller sides.

The cycles lie inside the two extreme homology cores (claim 30).  The
minimum preaisle-generator degree is simultaneously the full lower heart
endpoint and the lowest vector-bundle shift; the maximum copreaisle degree
is simultaneously the corresponding upper endpoint.  Hence the bottom and
top controller cycles belong to `H_a(U)` and `H_b(V)`, respectively.  Both
proper nonadmissible extreme cores therefore contain explicit finite
vector-bundle Ext-cycles.  Claim 54 subsequently proves that the whole
extreme cores are finite and uses their intrinsic cycles directly.

Each finite cycle closure has an exact admissibility dichotomy (claim
31).  It is a proper finite nonbig quiver-like category.  If its intrinsic
quiver is cyclic, the closure is nonadmissible.  If the quiver is acyclic,
the closure is admissible and exceptional-generated, but the t-structure
cannot be compatible with it.  BBD's criterion then produces a finite
certificate: the recollement projection of some finite aisle-controller
summand lies outside the aisle, and claim 26 detects that failure by a
nonzero Hom or Ext-one group against the finite coaisle controller.
Claim 54 bypasses the projection iteration by proving finite generation of
the whole extreme core and applying the Euler-rank contradiction there.

The weighted-projective-line obstruction is now closed (claim 54).  At the
lowest heart degree, the aisle homology stratum `N` is a coreflective tilting
torsion class in its wide closure `W`.  The finite aisle controller proves
`N=T_W(M)` for one finite object, so tilting forces `W` itself to have only
finitely many intrinsic simples.  Coreflecting an ordinary skyscraper sheaf
away from the finite torsion support gives an Ext-injective `I in N` whose
Euler pairing represents rank on all of `K_0(W)`.  For intrinsic simples
`T_i`, the equations are
`d_i-sum_j dim Ext^1(T_i,T_j)d_j=rank(T_i)`.  Claim 25 forces an oriented
cycle in the torsion-free factor, where every rank is positive, and these
equations give the impossible chain `d_1>d_2>...>d_m>d_1`.  Thus no wild
weighted-line survivor exists.  Combining this with Asai's hereditary
theorem and the classification of hereditary categories with tilting
objects proves Asai's conjecture for every piecewise-hereditary algebra over
an algebraically closed field.

The length-six QPA screen over `GF(2)` also exposed a second closed-point
trap.  For `kQ/(ab,cb)` on `1 ⇉ 2 ⇉ 3`, six apparent overlap candidates had
two or four rational upper labels.  Algebraically these labels are framed
cyclic `2 x 2` matrices and are parametrized by monic quadratic
characteristic polynomials.  The finite-field counts are just the rational
quadratics; over an infinite field there are infinitely many upper labels,
even after the extra lower labels impose finitely many forbidden-root
conditions.  The candidates are therefore not cocompact.

A two-vertex dual-number screen gives the same warning in its sharpest form
(claim 56).  For `kQ/(x^2,ax)` with `a,c:1->2` and a loop at `2`, the
apparent `GF(2)` boundary `{U_0,U_1}` is the rational part of an affine-line
semibrick `{U_lambda}`.  The endpoint generated by the independent-arrow
brick `D` is compact but not cocompact: `D^perp` has all `U_lambda` as
relative simples, while one finite module contains only finitely many of
them.  Conversely each spectral cut `^perp U_mu` is cocompact but not
compact, because all other `U_lambda` are relative torsion simples and one
finite module maps to only finitely many parameters.  Thus none of the three
length-five candidates is bicompact; compactness and cocompactness fail on
opposite sides of the same affine boundary.

Algebraic scalar extension now removes the field-specific branch of the
Asai hunt (claim 81). A bicompact presentation `(T(M),F(N))` extends to
`(T(M_L),F(N_L))` over every algebraic extension `L/k`, and functorial
finiteness is preserved and reflected. The proof uses finite-stage torsion
radicals, induction/coinduction, and evaluation maps; it does not assume
separability or that the number of simple modules stays fixed. Thus the
universal conjecture reduces to algebraically closed fields.

In particular claim 15 now covers every form whose algebraic-closure
extension is geometrically irreducible. This closes
`A_n=k(1 -> 2, loop a)/(a^n)` for every depth `n` over every field, including
`Omega_1=A_4` and the former `A_5` test bed over `Q` and finite fields.
Claims 76--80 retain useful explicit stability calculations, but their
isolated-stable ladder is no longer an Asai proof obligation. The entangled
compact torsion pairs constructed there cannot be bicompact. The remaining
Asai investigation concerns geometrically reducible algebras over
algebraically closed fields, with inherited deeper reductions audited before
use.

Quotient detection supplies another independent restriction (claim 82).
Restricting a bicompact pair to `mod(A/I)` preserves bicompactness and
functorial finiteness. In a counterexample of minimum algebra dimension,
every equal-dimension pair `X in T`, `Y in F` must therefore be jointly
faithful: `ann(X) intersection ann(Y)=0`. The new large-rigid-semibrick
examples fail this test already on the hereditary quotient supported at
vertices 1 and 2; their explicit opposite parameter family prevents a
finite cogenerator. This does not exclude jointly faithful overlap.

This transfer does not descend infinite semibricks. A local real algebra
can be brick-finite while its complexification has a Kronecker quotient
and an infinite semibrick (the scalar-extension note gives the exact
Børve--Kaipel--Hanson source). Enomoto's conjecture therefore remains a
separate active target at its stated field scope.

The wall theory now has a perturbation criterion (claim 75).  For a
bicompact pair `(T(M),F(N))` with a weak separator `theta`, strict
separation of just the finite wall data — the factor classes of `M_W`
against the submodule classes of `N_W` — already forces functorial
finiteness, by perturbing `theta` into the open locus
`{eta : M in T_eta, N in F_eta}`, which collapses to a single
TF-equivalence class with interior, i.e. a silting cone.  The `M_W=0`
and `N_W=0` cases recover Asai's semistable endpoint theorem, so claim
75 subsumes it.  Contrapositive: a counterexample carries a semistable
numerical overlap `[X]=[Y] != 0` with `X in T`, `Y in F` both
`theta`-semistable, on every weakly separating wall simultaneously.
Together with Asai's own polyhedral numerical-disjointness theorem
(functorial finiteness of a bicompact pair is exactly disjointness of
the factor cone of `M` and the submodule cone of `N`), the conjecture is
now a two-branch problem: either some weak separator exists and the
finite-simple split wall of claims 74--75 must absorb the overlap, or no
nonzero weak separator exists and the cones are fully entangled.

There is now a general finiteness theorem for stability walls (claim 74),
in a one-sided form: if `theta >= 0` on the dimension classes of `T`
alone, then every `theta`-stable module already lies in `T` or `F`,
every `T`-module with class on the hyperplane `theta^perp` is
semistable, and compactness of `T` makes the stables in `T` exactly the
wall-simple factors of the single object `M_W`.  The dual holds for
`F`-compatible weights.  So a bicompact pair has finitely many stables
on every weakly separating ray, over any field, with no rigidity
assumption, and even an entangled pair retains full control of the
owning side along every face of either dimension cone.  This subsumes the ad-hoc claim 56 computations and the
`GF(2)` closed-point traps conceptually: those candidates sat in
intervals over rays carrying affine-line stable families.  Combined with
Asai's semistable endpoint theorem and claim 16, a minimal counterexample
is, for every nonzero weak separator, strictly interior to a non-rigid
wall whose wall category is nonzero and finite-simple with stables
genuinely split between the two halves, and the induced pair there is
generated and cogenerated by the single objects `M_W`, `N_W`.  The only
alternative is that no nonzero weak separator exists at all, forcing
fully entangled dimension cones, the claims 12/47 cycle regime.  In rank
2 the non-rigid rays are exactly the missing g-fan half-lines, so the
AHIKM hunt reduces to missing rays with finite nonzero stable families
or to entangled cones.

An audited literature briefing on pathological torsion lattices adds three
facts (see the 2026-08-13 audit note).  Proper locally maximal and nonzero
locally minimal torsion classes (Sentieri, Angeleri Hügel--Sentieri) are
never bicompact: claim 4 forces a bicompact class to have covers on both
sides, so that pathology is disjoint from the Asai target.  Cover relations
in `tors A` preserve functorial finiteness (Mousavand--Paquette), so a
bicompact non-functorially-finite class lives in an all-non-functorially-
finite Hasse component while keeping finitely many covers on both sides.
Angeleri Hügel--Laking--Sentieri (arXiv:2602.15798) identify `tors A` with
maximal rigid sets of pure-injective 2-term complexes in the Ziegler
spectrum of `D(A)`, with Hasse arrows the exactly-two-completion almost
maximal closed rigid sets and mutable points exactly the finitely presented
heart simples of claim 9; this gives the claims 70--72 frontier an
intrinsic topological formulation.  AHIKM's rank-2 algebras `Lambda_N`
(arXiv:2301.01498), built from Wang's `Omega_1` of claim 58, have `N`
missing g-fan half-lines, each carrying a one-parameter brick family; they
are the first rank-2 setting where distinct missing-ray families could
serve as lower and upper boundaries of one candidate class.

#### Current opportunities

These are inherited mathematical opportunities, not assignments. The current
four-target mandate and the discriminators in `ACTIVE.md` govern selection.

- Use Claim 34 on the minimum-rank contractions: when the quotient Hom
  space has dimension at least two, the remaining obstacle is a linear
  space of pullback maps `Ext^1(I,B)->Ext^1(B,B)` all lacking full
  column rank. The Omega_3 example realizes this obstruction with a rigid
  source brick and produces its semibrick through a different pair.
  Claim 89 shows that local failure alone does not force another pair,
  even for faithful tau-rigid modules of projective dimension one with
  faithful, rigid DIJ quotients of infinite projective dimension.
  A replacement argument needs further information, such as the global
  unbounded family and quadratic centralizers in Claim 32. Claim 38
  also allows the search at canonical boundaries of arbitrary torsion
  classes. No implication from those remaining inputs is established.

- Claims 85--86 allow arbitrary modules of projective dimension at most
  one as inputs and reduce their normalized Euler infimum to an attained
  rational minimum on a finite cone. Claims 87--88 refute forcing a
  nonpositive value from minimal brick-infinitude, even after choosing a
  further quotient, and refute the corresponding growth estimates for
  selected faithful open bricks. A continuation needs to exploit the
  residual assumptions that every brick orbit is open and only finitely
  many bricks are unfaithful. The concrete distinction to explain is why
  the quadratic radicals realized by `Omega_3` would force a brick family
  in that regime. Stable Hom transport alone supplies no new ordinary
  orthogonality.

- The non-open route now works over finite fields whenever its seed is a
  geometric constituent of a brick over the base field (claim 83).
  The residual finite-field problem, like the algebraically closed one,
  requires unbounded dimensions of open geometric brick orbits. A further
  scalar-extension argument must address constituents that do not form
  Hom-orthogonal Galois orbits.

- Use claim 82 before investing in a candidate: quotient-supported numerical
  overlap inside a quotient known to satisfy Asai already excludes
  bicompactness. The remaining universal overlap problem is jointly faithful
  in a minimum counterexample, over an algebraically closed field by claim 81.
  The combined finite boundary must also be faithful: quotienting its
  common annihilator preserves both numerical cones and reflects
  functorial finiteness. This removes the two-sided-socle blocks from an
  `F` vertex to a `T` vertex; arbitrary backward arrows are not removed.

- Use claims 67--68 on higher-rank radical-cube-zero algebras.  The residual
  algebra has radical-square-zero `T` and `S` corners, a semisimple neutral
  corner, and only a `T`-to-`S` radical square. Claim 69 eliminates repeated
  simple layers in both framed margins of the off-diagonal multiplication
  tensor, while claim 73 eliminates excess thin cycle rank.  Strip
  monomial-zero paths from connected supports and compare the remaining
  fundamental-cycle rank with the off-diagonal relation rank.  Analyze only
  the relation-saturated multiplicity-free tensors in higher dimensions.
  Claim 6 removes the strongly simply connected triangular case, so any
  triangular survivor must exhibit a nontrivial convex
  fundamental-group/Hochschild-one obstruction not visible on a usable thin
  torus.
- Compare Wang's two-point-algebras-I classification tables with claims
  57--60 and 66.  All radical-cube-zero two-point algebras, the minimal-wild
  entries, and the Table-T models are now closed; isolate the first genuinely
  new looped, nonmonomial, non-biserial minimal tau-tilting-infinite
  two-point algebra of Loewy length at least four outside those lists.
- Abstract the framed-Jordan calculations in claims 57--59 and 61 into a
  quotient criterion. Claim 62 now handles the non-uniserial cyclic-projective
  branch; analyze the remaining triangular branch where the source projective
  is uniserial, generalizing the `Omega_1` moving-plane construction.
- On the Enomoto side, analyze the faithful irrational-accumulation regime of
  claim 7. Seek a common stability weight or a proper brick-infinite quotient
  forced by the simultaneous occurrence of faithful higher-homological brick
  orbits and two-way Hom-nonvanishing in every irreducible component.
- Extend claim 63 from radical square zero to quadratic monomial algebras via
  their relation/separated quivers or singular-equivalence reductions, but
  only where the embedding preserves ordinary module Hom rather than merely
  stable or singular morphisms.
- Use claim 34 on the two-sided-socle contractions of claims 32--33.  Force
  `dim Hom(B_T,I_T)>=2` from the quadratic centralizer and then eliminate the
  two extension obstructions, or show that their systematic persistence
  produces a new infinite family of bricks.
- Claim 38 makes every reverse-Hom space between consecutive rank-two cover
  labels one-dimensional.  Analyze the kernel/cokernel tower of these unique
  monic-or-epic maps and the long minimal approximation
  `B_(i+1) -> E_i in Filt(B_i)`; claim 42 confines non-uniserial internal
  multiplicity to strict local minima of the neighboring brick dimensions.
- Claim 40 reduces a monic long approximation to a unique killed
  self-extension direction.  Analyze its higher Yoneda powers: two surviving
  continuations should give the next iterated-extension pencil, while an
  indefinitely unique continuation should force an eventually one-loop
  Nakayama-like wide model and a rational fan limit.
- Claims 41--42 leave only a nonstationary uniserial word on a monic edge of
  length at least four.  Analyze its first change of extension direction;
  repetition or two competing continuations should produce a framed
  affine-line family by the same polynomial-row calculation.
- Analyze the strict-local-minimum residue of claim 42, where the left
  boundary is epic and the right boundary monic.  Claim 43 reduces the
  stationary case to a two-sided singular outer pencil, and claim 44 forces
  a genuine rank jump above the middle-brick image.  Analyze the new image
  layer using claim 45: the first transfer already runs between smaller
  bricks with zero reverse Hom, or is delayed through a three-brick one-way
  zigzag.  Iterate this transfer and force either a full/constant-rank exit
  or a descending brick-size contradiction.
- On epic edges, relate the nonzero pullback kernel controlling `a_i>1` to
  the at-most-one-dimensional dual pushout kernel.  A mismatch is the most
  direct remaining source of a proper brick-infinite quotient.
- Use claim 39's two dense cross-Hom spaces: bound the dimension of the locus
  of maps having one fixed brick image type, or show that simultaneous dense
  contractions in opposite directions force the morphism pencil of
  claim 34.

- Analyze the failed kappa-cover to ordinary-cover transfer locally: identify
  extra representation-theoretic structure on `wide A` or on canonical
  join representations that can force an ordinary infinite fan.
- Use the compact reformulation of Enomoto's conjecture to study directed
  unions of compact/widely generated torsion classes; the precise issue is
  when such a union remains widely generated or compact.
- For Asai's conjecture, reduce a bicompact pair `(T(M),F(N))` to the wide
  category controlling its non-functoriality and test whether a hypothetical
  failure produces an infinite semibrick.
- For the infinite complete model of W_L in a hypothetical wild Asai
  counterexample, test the four- and five-dimensional local quotients
  required by Claim 120 against the two canonical Hom tests. They occur
  in every primitive corner of a suitable infinite prime quotient.
  Corner induction need not be exact, and these wild local algebras
  themselves have only one brick.
- Reformulate bicompactness inside the Angeleri Hügel--Laking--Sentieri
  Ziegler picture (arXiv:2602.15798): the mutable points of the maximal
  rigid set `N_T` are the finitely presented heart simples, so
  bicompactness bounds them and makes them generate on both sides.
  Determine whether the Ziegler topology forces such an `N_T` to be the
  summand set of a 2-term cosilting complex, i.e. functorially finite.
- Use the algebraic-closure reduction in claim 81 to focus Asai's conjecture
  on geometrically reducible algebras over algebraically closed fields.
  The one-loop-with-source family `A_n` is closed in all fields; higher
  isolated-stable rungs there are not needed for this target.
- Determine whether AHIKM's `Lambda_N`, `N >= 2`, are geometrically
  irreducible; if yes, claim 15 closes them over algebraically closed
  fields and the family stops being a counterexample hunting ground
  altogether; if no, run the claim 76 transversality method on their
  missing rays.
- Attack the claims 74--75 interior normal form: `T` strictly inside a
  non-rigid wall with finite-simple split `W_theta`,
  `T intersect W_theta` generated by `M_W`, its perp cogenerated by
  `N_W`, and a forced semistable overlap `[X]=[Y]` inside the wall.
  Either derive functorial finiteness (wide-interval recursion on the
  number of wall simples, or a second perturbation inside the wall when
  `W_theta` is a module category), or engineer a counterexample
  realizing the overlap with all generation conditions satisfied.
- Decide whether a bicompact pair can have no nonzero weak separator at
  all, i.e. `cone(T) - cone(F) = K_0(mod A)_R`.  In rank 2 this means
  the factor cone of `M` and submodule cone of `N` genuinely cross.
  Excluding it would reduce the whole conjecture to the wall branch.
- Use claim 72's finite-point-free definable core.  Determine whether the
  simultaneous kernel of the two coherent functors can meet both maximal
  support-rigid subsets in the remaining wild case without producing a
  finite-dimensional point.
- Use claim 47's common-frame exact sequences.  For an infinite family
  `0 -> B_i -> U -> Q_i -> 0`, every off-diagonal composite
  `B_j -> U -> Q_i` is nonzero and
  `Ext^1(Q_i,B_j)=Ext^1(U,B_j)` for `i!=j`.  Filter the bounded `Q_i` by the
  opposite-side relative simples and use the finite lower labels to force a
  singular cycle or to couple the two fixed-label families along the
  infinite ray of claim 12.  Apply the dual argument to quotients of one
  lower label.
- In claim 12's remaining cycle-free counterexample branch, both relative-
  simple collections are infinite.  Along an infinite alternating ray,
  bounded dimension vectors force repeated endpoint vectors, and each
  intervening finite segment gives a structured numerical equality.  Use
  recurrence of the finitely many upper/lower labels and filtration
  multiplicity patterns to place equal-vector endpoint bricks in one
  deformation family; that would close the segment geometrically and bring
  claim 46's component-intersection contradiction back into play.
- Starting from the generically two-way Hom-orthogonal component pair in
  claim 10, prove a boundary-production theorem: a numerical-overlap pair
  should force infinitely many simple objects in `alpha(T)` or `beta(F)`.
  The companion and framed-cyclic closed-point families are the model local
  mechanisms; the missing step is to extract such a one-parameter or generic
  family from arbitrary orthogonal components.
- For a directed cycle supplied by claim 12, its positive `K_0`
  cancellation must either produce new boundary bricks or realize the
  phantom of claim 9.  This now covers every counterexample with at least
  one finite relative-simple side.
- Use the exact criterion in claim 12 to break a compulsory alternating
  cycle.  The canonical conditions `Hom(D,U)=Ext^1(D,U)=0` and the fact that
  every nonzero `U -> D` is monic or epic must either make one choice of
  substitutions acyclic or turn the structured cycle relation into an
  infinite relative-simple or boundary-label family.
- Starting from claim 13, prove a branching-to-family theorem.  The unused
  filtration factor at a compulsory cycle is the only remaining reason that
  the torsion and torsion-free sums need not belong to the same irreducible
  extension family; control its higher-extension obstruction or iterate it
  into a closed-point family of relative simples or labels.
- Analyze the two bounded Reiten--Ringel towers of claim 8 simultaneously.
  A proof may show that the finite lower and upper boundary bricks prevent the
  monomorphism ray and epimorphism coray from coexisting; a counterexample may
  be sought among non-Sigma-pure cotilting pairs, but it must have finite
  semibrick generation on both finite-dimensional sides.
- Eliminate or construct the phantom socle of claim 9. A proof must show
  that a finitely generated quotient of a small HRS-heart object cannot lose
  every canonical simple subobject; a counterexample must realize exactly
  such a quotient together with its dual top-free pro-object.
- Prove or refute the finite-simple HRS-heart principle in claim 2. A proof
  must rule out an infinite composition process supported by a positive
  `K_0` relation; a counterexample must realize such a relation while
  retaining finite semibrick generation on both sides.
- At a cover of a bicompact torsion class, analyze the failure of wide
  generation singled out by claim 3. Showing that bicompactness forbids this
  failure would permit neighbor exchange to propagate compactness.
- For the canonical pair in claim 4, determine when the pairwise monic/epic
  boundary property upgrades to minimal `Filt(D)`- or `Filt(U)`-approximation
  compatibility.  A proof needs to control targets involving several labels
  and self-extensions; an arbitrary maximal semibrick pair is insufficient.
- Use the spanning refinement of claim 4 to prove one-sided admissibility of
  the canonical thick subcategory.  Conversely, a counterexample search must
  target finite two-term nonclassical spanning classes whose two module halves
  still generate complementary torsion classes; ordinary maximal
  noncompletable semibrick pairs do not meet this test.
- Claim 17 rules out the direct hereditary weak-generator construction: it
  kills the opposite boundary.  The next geometric route must analyze
  canonical pairs whose images under a hereditary equivalence occupy both
  halves of the tilting heart.  Prove that this two-sided occupancy forces a
  classical generator, or construct a genuinely coupled pair rather than a
  one-sided spanning dead end.
- Generalize the interval-transfer mechanism of claim 14.  Seek silting,
  reduction, or sign decompositions whose pieces are order-isomorphic to
  compactly based upper intervals in hereditary torsion lattices and whose
  maps preserve functorial finiteness; radical-square-zero algebras are the
  first nonhereditary instance.
- Claim 54 closes all piecewise-hereditary algebras over an algebraically
  closed field.  Reuse its coreflection/Euler-rank argument only where a
  higher-dimensional or nonhereditary reduction produces a coreflective
  narrow category with a finite intrinsic simple set; the weighted-line
  controller and projection branches are no longer active targets.
- Exploit the tau-coreless minimal regime of claim 16.  Prove that one of the
  finitely many canonical lower labels has a tau-rigid summand `U` with
  `T subset ^perp(tau U)`, or dually on the upper side; either event reduces
  rank and excludes a counterexample.  A surviving candidate must obstruct
  every such label by an explicit nonzero map from `T` to its tau-translate.
- Use claim 46's finite second-order witness.  Identify the forced nonzero
  `Ext^2(P,Q)` from the label exact sequences and show that canonical
  `Hom(D,U)=Ext^1(D,U)=0` kills it, or prove that every minimal relation
  supporting it forces another relative simple or a parameter family.  A
  weaker but already useful target is to classify algebras or dependency
  systems for which every cycle and equal-component ray-segment graded is
  regular.
- Use claims 49--50's stable corner.  Under the partial vanishings, compute
  `Hom(K,Q)/(Hom(D,Q)i+q Hom(K,U))`; determine whether the globally
  minimum-rank locus survives this quotient.  If it does, use claim 50's
  brick-mediated first-extension path and descend a mixed mediator through
  its proper torsion decomposition.  If it does not, use claim 51's
  minimum-outside-rank mediator: a brick returns to claim 50, while a
  nonbrick mediator has a local radical whose nonzero action gives two
  first-extension directions.  Claim 52 reduces simultaneous annihilation
  to `rad^2 End(M)=0`, and claim 55 identifies that radical exactly with
  `Hom(F_M,T_M)` across the mediator's torsion decomposition.  Analyze the
  resulting maps which simultaneously kill the two projected cross-extension
  classes.  In dimension at least two, seek a morphism-pencil or
  minimum-image exit; in dimension one, analyze the dual-number direction
  and the indeterminacy of `<delta,xi,gamma>`.  Claim 53 still identifies
  the repeated brick image and intervening layer.  In
  the partial-image branch, iterate the same quotient description after the
  same-side extension until claim 48 aligns or a genuine stable corner
  appears.

#### Evidence

- [`2026-09-05-092619-rigid-semibrick-candidate-and-quotient-obstruction.md`](2026-09-05-092619-rigid-semibrick-candidate-and-quotient-obstruction.md)

- [`2026-09-05-090643-algebraic-scalar-extension-asai.md`](2026-09-05-090643-algebraic-scalar-extension-asai.md)

- [`2026-08-10-103543-withdrawn-proof-and-transfer-gap.md`](2026-08-10-103543-withdrawn-proof-and-transfer-gap.md)
- [`2026-08-10-111013-hrs-heart-and-neighbor-transfer.md`](2026-08-10-111013-hrs-heart-and-neighbor-transfer.md)
- [`2026-08-10-114556-canonical-semibrick-pair.md`](2026-08-10-114556-canonical-semibrick-pair.md)
- [`2026-08-10-120216-asai-domestic-gentle.md`](2026-08-10-120216-asai-domestic-gentle.md)
- [`2026-08-10-123425-enomoto-biserial-and-minimal-reduction.md`](2026-08-10-123425-enomoto-biserial-and-minimal-reduction.md)
- [`2026-08-10-132425-asai-all-gentle.md`](2026-08-10-132425-asai-all-gentle.md)
- [`2026-08-10-133430-asai-brauer-graph.md`](2026-08-10-133430-asai-brauer-graph.md)
- [`2026-08-10-135815-canonical-spanning-and-nonadmissibility.md`](2026-08-10-135815-canonical-spanning-and-nonadmissibility.md)
- [`2026-08-10-145050-faithful-reduction-and-reiten-ringel-towers.md`](2026-08-10-145050-faithful-reduction-and-reiten-ringel-towers.md)
- [`2026-08-10-175237-phantom-socle-obstruction.md`](2026-08-10-175237-phantom-socle-obstruction.md)
- [`2026-08-10-191353-minimal-overlap-and-closed-points.md`](2026-08-10-191353-minimal-overlap-and-closed-points.md)
- [`2026-08-10-195008-relative-simple-dichotomy-and-cyclic-frames.md`](2026-08-10-195008-relative-simple-dichotomy-and-cyclic-frames.md)
- [`2026-08-10-200542-alternating-cycle-criterion.md`](2026-08-10-200542-alternating-cycle-criterion.md)
- [`2026-08-10-202348-unbranched-cycle-exclusion.md`](2026-08-10-202348-unbranched-cycle-exclusion.md)
- [`2026-08-10-205428-asai-radical-square-zero.md`](2026-08-10-205428-asai-radical-square-zero.md)
- [`2026-08-10-210416-asai-geometrically-irreducible.md`](2026-08-10-210416-asai-geometrically-irreducible.md)
- [`2026-08-10-210857-tau-tilting-reduction-of-counterexamples.md`](2026-08-10-210857-tau-tilting-reduction-of-counterexamples.md)
- [`2026-08-10-215045-canonical-algebra-spanning-dead-end.md`](2026-08-10-215045-canonical-algebra-spanning-dead-end.md)
- [`2026-08-10-220609-asai-domestic-tubular-derived.md`](2026-08-10-220609-asai-domestic-tubular-derived.md)
- [`2026-08-10-222644-asai-piecewise-hereditary-quiver-type.md`](2026-08-10-222644-asai-piecewise-hereditary-quiver-type.md)
- [`2026-08-10-225603-cyclic-quiverlike-core.md`](2026-08-10-225603-cyclic-quiverlike-core.md)
- [`2026-08-10-231618-bicompact-weighted-line-numerical-disjointness.md`](2026-08-10-231618-bicompact-weighted-line-numerical-disjointness.md)
- [`2026-08-10-234128-weighted-line-strict-separation.md`](2026-08-10-234128-weighted-line-strict-separation.md)
- [`2026-08-10-235316-three-shift-obstruction.md`](2026-08-10-235316-three-shift-obstruction.md)
- [`2026-08-10-235825-ext-projective-free-reduction.md`](2026-08-10-235825-ext-projective-free-reduction.md)
- [`2026-08-11-002756-extreme-homology-cores.md`](2026-08-11-002756-extreme-homology-cores.md)
- [`2026-08-11-003437-extreme-positive-rank-coupling.md`](2026-08-11-003437-extreme-positive-rank-coupling.md)
- [`2026-08-11-004413-outer-controller-ext-cycles.md`](2026-08-11-004413-outer-controller-ext-cycles.md)
- [`2026-08-11-005101-outer-cycle-type-localization.md`](2026-08-11-005101-outer-cycle-type-localization.md)
- [`2026-08-11-005736-torsion-controllers-equal-heart-endpoints.md`](2026-08-11-005736-torsion-controllers-equal-heart-endpoints.md)
- [`2026-08-11-010456-outer-controller-cycles-are-vector-bundle.md`](2026-08-11-010456-outer-controller-cycles-are-vector-bundle.md)
- [`2026-08-11-010821-controller-cycles-enter-extreme-cores.md`](2026-08-11-010821-controller-cycles-enter-extreme-cores.md)
- [`2026-08-11-011244-cycle-closure-projection-dichotomy.md`](2026-08-11-011244-cycle-closure-projection-dichotomy.md)
- [`2026-08-11-013612-quadratic-centralizer-residual-regime.md`](2026-08-11-013612-quadratic-centralizer-residual-regime.md)
- [`2026-08-11-021519-dij-projective-cover-and-cvector-constraint.md`](2026-08-11-021519-dij-projective-cover-and-cvector-constraint.md)
- [`2026-08-11-022651-correction-dij-size-bound.md`](2026-08-11-022651-correction-dij-size-bound.md)
- [`2026-08-11-023345-rigid-morphism-pencils.md`](2026-08-11-023345-rigid-morphism-pencils.md)
- [`2026-08-11-024604-determinantal-minimum-rank-contraction.md`](2026-08-11-024604-determinantal-minimum-rank-contraction.md)
- [`2026-08-11-060502-cycle-graded-component-intersections.md`](2026-08-11-060502-cycle-graded-component-intersections.md)
- [`2026-08-11-063549-fixed-label-self-extending-families.md`](2026-08-11-063549-fixed-label-self-extending-families.md)
- [`2026-08-11-064558-global-dependency-ray-criterion.md`](2026-08-11-064558-global-dependency-ray-criterion.md)
- [`2026-08-11-065112-ray-segments-force-component-intersections.md`](2026-08-11-065112-ray-segments-force-component-intersections.md)
- [`2026-08-11-102148-asai-piecewise-hereditary.md`](2026-08-11-102148-asai-piecewise-hereditary.md)
- [`2026-08-11-110425-off-diagonal-mediator-and-massey-residue.md`](2026-08-11-110425-off-diagonal-mediator-and-massey-residue.md)
- [`2026-08-11-111818-dual-number-affine-boundary.md`](2026-08-11-111818-dual-number-affine-boundary.md)
- [`2026-08-11-112608-enomoto-two-point-monomial-radical-cube-zero.md`](2026-08-11-112608-enomoto-two-point-monomial-radical-cube-zero.md)
- [`2026-08-11-113820-enomoto-wang-q1-q2.md`](2026-08-11-113820-enomoto-wang-q1-q2.md)
- [`2026-08-11-114400-enomoto-wang-radical-fifth-power.md`](2026-08-11-114400-enomoto-wang-radical-fifth-power.md)
- [`2026-08-11-114827-enomoto-minimal-wild-and-loopless-two-point.md`](2026-08-11-114827-enomoto-minimal-wild-and-loopless-two-point.md)
- [`2026-08-11-115354-omega4-affine-semibrick.md`](2026-08-11-115354-omega4-affine-semibrick.md)
- [`2026-08-11-115908-source-projective-projective-line-semibrick.md`](2026-08-11-115908-source-projective-projective-line-semibrick.md)
- [`2026-08-11-120620-brick-projective-quotient-grassmannian.md`](2026-08-11-120620-brick-projective-quotient-grassmannian.md)
- [`2026-08-11-121435-enomoto-radical-square-zero.md`](2026-08-11-121435-enomoto-radical-square-zero.md)
- [`2026-08-11-122406-enomoto-selfinjective-radical-cube-zero.md`](2026-08-11-122406-enomoto-selfinjective-radical-cube-zero.md)
- [`2026-08-11-123330-central-radical-reduction.md`](2026-08-11-123330-central-radical-reduction.md)
- [`2026-08-11-124135-projective-injective-thickening.md`](2026-08-11-124135-projective-injective-thickening.md)
- [`2026-08-11-124445-selfinjective-socle-reduction.md`](2026-08-11-124445-selfinjective-socle-reduction.md)
- [`2026-08-11-125109-sparse-two-point-radical-cube-zero.md`](2026-08-11-125109-sparse-two-point-radical-cube-zero.md)
- [`2026-08-11-125612-one-way-two-point-radical-cube-zero.md`](2026-08-11-125612-one-way-two-point-radical-cube-zero.md)
- [`2026-08-11-130553-all-two-point-radical-cube-zero.md`](2026-08-11-130553-all-two-point-radical-cube-zero.md)
- [`2026-08-11-131005-top-socle-sign-reduction.md`](2026-08-11-131005-top-socle-sign-reduction.md)
- [`2026-08-13-083801-pathological-tors-literature-audit.md`](2026-08-13-083801-pathological-tors-literature-audit.md)
- [`2026-08-13-090837-weak-separation-finite-stable-walls.md`](2026-08-13-090837-weak-separation-finite-stable-walls.md)
- [`2026-08-13-091622-wall-perturbation-criterion.md`](2026-08-13-091622-wall-perturbation-criterion.md)
- [`2026-08-13-092726-omega1-missing-ray-wall-is-infinite.md`](2026-08-13-092726-omega1-missing-ray-wall-is-infinite.md)
- [`2026-08-13-093205-one-sided-wall-control.md`](2026-08-13-093205-one-sided-wall-control.md)
- [`2026-08-13-093717-omega1-marked-jordan-model.md`](2026-08-13-093717-omega1-marked-jordan-model.md)
- [`2026-08-13-094020-omega1-slope-separation-resolves-asai.md`](2026-08-13-094020-omega1-slope-separation-resolves-asai.md)
- [`2026-08-13-095318-a5-entangled-pair-exists-but-not-bicompact.md`](2026-08-13-095318-a5-entangled-pair-exists-but-not-bicompact.md)
- [`2026-08-13-100244-edge-isolation-criterion-and-slope-32-wall.md`](2026-08-13-100244-edge-isolation-criterion-and-slope-32-wall.md)
- [`2026-08-13-101250-46-stables-classified-slope-32-wall-infinite.md`](2026-08-13-101250-46-stables-classified-slope-32-wall-infinite.md)
- [`2026-08-13-103211-no-69-isolated-stable-and-the-odd-ladder.md`](2026-08-13-103211-no-69-isolated-stable-and-the-odd-ladder.md)


## Former ACTIVE.md (verbatim)

### Active brick-conjecture campaign

The owner redirected the resumed campaign on September 28 to conjectures
logically connected to brick Brauer--Thrall. Proofs and certified
counterexamples are both authorized. Ordinary rigid-brick finiteness is
set aside as the primary target. The
[current mandate](../../brick-conjectures/NONSTABLE-CAMPAIGN.md#september-28-pivot-to-the-brick-bt-implication-network)
retains the existing target pool and algebraically closed fields of
arbitrary characteristic.

The first allocation after the pivot is finite-size semibrick uniqueness:
if A has n simple-module classes and the ordinary simples are its unique
n-element semibrick, must A be brick-finite? The logical chain is second
brick BT => Enomoto => this finite-size criterion. The existing
[reduction](../../brick-conjectures/CLAIMS.md#17-finite-size-semibrick-uniqueness-descends-to-quotients-and-corners)
gives a minimal counterexample with brick-finite proper quotients and
corners, and with almost all bricks faithful and having a full top--socle
partition. The owner explicitly activated an unbudgeted goal for this
criterion. General Hom-perpendicular descent preserving the hypothesis
has not been proved.

The same inheritance gap remains for arbitrary proper wide categories:
the rank-descent proof under the all-wide hypothesis cannot be applied
using finite-size uniqueness alone. A further local shortcut to ordinary
rigidity is excluded by
[brick-conjectures:8](../../brick-conjectures/CLAIMS.md#8-a-faithful-open-brick-can-have-obstructed-self-extensions-and-a-faithful-tau-rigid-cover):
its faithful nonrigid brick has both generated classes functorially
finite, with one module T serving as its tau-rigid cover and
tau-inverse-rigid cocover, and pd T=id T=1. The
[injective-resolution proof](../../brick-conjectures/notes/2026-09-28-233656-both-brick-approximations-can-exist-without-rigidity.md)
supplies the dual half of that example. The algebra itself has an
infinite semibrick; this is a local method obstruction, not a
counterexample to the global criterion.

The [canonical-extension test](../../brick-conjectures/notes/2026-09-28-215823-canonical-extension-fibres-and-semibrick-uniqueness.md)
now produces an infinite semibrick through B if a proper nonzero radical
or socle layer N has
`dim Ext^1(B/N,N)-dim End(B/N)-dim End(N)+1 > 0`.
Under the finite-size hypothesis all these defects vanish. Full isotypic
socle and top cuts also impose divisibility on the endomorphism dimensions
of the complementary quotient and kernel. The next mathematical task is
to control the endpoint modules across bricks of unbounded dimensions;
equality in each individual extension fibre does not do this. This is
proved/agent, without an independent audit, and the full criterion is open.

The [quotient-size theorem](../../brick-conjectures/notes/2026-09-28-222528-brick-finite-quotients-bound-brick-dimensions-and-action-ranks.md)
now gives dim M<=c dim(IM) whenever A/I is brick-finite and IM!=0.
In the minimal residual algebra it forces every vertex dimension and
every nonzero algebra-action rank on a faithful brick to grow at least
linearly with dim M. One bounded vertex component would therefore
already yield brick continuity. The bound uniform in the algebra
dimension uses brick-conjectures:27 and is not numerically explicit.
This excludes attempts to retain one bounded component while the rest
of a brick grows. All components and the extension endpoints may still
grow together. Small deletions preserve faithfulness in this case;
preservation of the brick property has not been established. The
infinite-monobrick-chain route also lacks the Yoneda injectivity needed
by Claim 34's morphism-pencil criterion. No full target is resolved.

The [bounded-rank transfer](../../brick-conjectures/notes/2026-09-28-230535-bounded-rank-maps-and-semibricks-modulo-a-finite-module.md)
gives a different extraction test: infinitely many ordinary bricks
orthogonal modulo maps through a fixed finite C force an infinite
ordinary semibrick. Under the finite-size hypothesis, a family with
that quotient orthogonality has at most s+(n-1)2^s members, where s
counts all bricks of dimension at most dim C together with the ordinary
simples. This is brick-conjectures:55, proved/agent without independent
audit. The missing step is to construct such ordinary bricks.
The inverse-translate route in Claim 84 supplies division stable
endomorphism rings but can lose ordinary brick structure; it does not
provide the required input. Unbounded minimum cross-morphism ranks
remain compatible with the present argument.

The current proof pass tests the authorized all-wide node: every wide
subcategory functorially finite implies brick-finiteness. Its stronger
inheritance hypothesis supplies proper wide categories that are already
brick-finite in a smallest counterexample.
[Claim 146](../CLAIMS.md#146-e-finiteness-bounds-wide-projective-generators-and-makes-their-collection-finite)
now bounds the basic projective generators of wide categories with
ambient projective dimension at most one under E-finiteness alone, and
gives the dual injective bound. There are finitely many categories of
either kind. Consequently Claim 91 now uses one finite exceptional set
simultaneously for all these reductions. Every remaining brick generates
mod A together with any nonzero category of either kind.

For such a remaining faithful brick B, its tau-rigid cover and
tau-inverse-rigid cocover both leave Filt(B). Their intrinsic reflection
and coreflection kill asymptotically all of the respective endomorphism
algebras as dim B grows; the kernel and cokernel dimensions are bounded
below by fixed positive fractions of the approximation dimensions.
The [proof and inequalities](2026-09-28-235628-e-finiteness-bounds-wide-projective-generators.md)
use Claims 85 and 138 at their inherited evidence level. The unresolved
case consists of proper wide categories beyond both dimension-one
conditions.

[Claim 147](../CLAIMS.md#147-all-wide-approximation-gives-bounded-stable-witnesses-for-every-large-brick)
now uses their ordinarily rigid intrinsic projective and injective
generators to produce bounded stable witnesses for every sufficiently
large brick B, without assuming B rigid. There are a stable submodule
R and stable quotient Q of dimensions at most dim A with
Ext^1(R,B)!=0 and Ext^1(B,Q)!=0. All nonzero R->B are monic and
all nonzero B->Q are epic. The threshold is uniform in bounded algebra
dimension and arbitrary characteristic, using the strengthened Euler
gap in Claim 85. For fixed A the witness set is finite.

Any hypothetical infinite family therefore has a subfamily sharing one
pair R,Q and lying in Q^perp intersect {}^perp R. Its torsion interval
[T(Q),{}^perp R] has functorially finite endpoints. The new
[faithful test](2026-09-29-004603-two-sided-stable-witnesses-do-not-give-wide-descent.md)
in Claim 89 shows that even both minimum stable witnesses, both nonzero
Ext groups and the global all-wide property do not make this
intersection wide. In the 19-dimensional brick-finite example its
wide closure, and wide(B,Q,R), are all of mod A. Thus a local
descent argument using those conditions alone is excluded.

The remaining argument must use the infinite family of unbounded
dimension sharing R,Q. The finite example has no such family and does
not test the large-dimension threshold in Claim 147. A uniform source
bound or a common proper wide category for an infinite subfamily is
still unproved. The full all-wide implication and the original
finite-size criterion remain open; the active goal is not complete.

A different [chain argument](../../brick-conjectures/notes/2026-09-29-011953-bounded-generation-and-growth-in-brick-chains.md)
now bounds total growth in a monobrick chain whose successive
cokernels have bounded dimension under the all-wide hypothesis;
the dual epibrick result also holds. Brick-conjectures:56 reduces all
bounded-dimensional generators to finitely many semibricks and then
uses their finite torsion generators. Every sufficiently large brick
must also have large proper brick quotients and submodules.

The remaining extraction problem is precise: the selected quotient
and submodule chains need not be epibricks or monobricks, and their
successive kernels or cokernels need not have bounded dimensions.
The Reiten--Ringel chains in Claim 8 have bounded factors but consist
of modules, not necessarily ordinary bricks. None supplies the input
of the new theorem. Under finite-size uniqueness alone, a bounded-step
monobrick chain produces a semibrick of at most n-1 bounded-dimensional
members with a non-functorially-finite torsion class; it does not yet
give a contradiction. U(A)=>P(A) remains unproved. This checkpoint is
proved/agent without independent audit and does not complete the goal.

The [open-locus theorem](../../brick-conjectures/notes/2026-09-29-013801-open-wide-loci-and-bounded-semibrick-extraction.md)
in brick-conjectures:57 sharpens the geometric test. If the filtration
category of a finite semibrick fails openness at a d-dimensional
object, it produces infinitely many Hom-orthogonal bricks of dimension
at most d, preserving any finite semibrick completion. Therefore
brick-discreteness is equivalent to open membership for every wide
subcategory in every dimension; the same holds for all torsion classes
and all torsionfree classes.

Under uniqueness, the semibrick left by the chain argument must
therefore have an open filtration category. The central and PI
obstruction of Claim 118 now applies to every finite-semibrick model:
an infinite model must have a non-PI prime quotient with center k.
No condition forcing such a model to be finite has been obtained.
Moreover a finite wide model alone does not establish left finiteness
of its semibrick under U(A). The open one-simple example in Claim 107
already excludes inferring a finite generator from openness alone,
though its ambient algebra fails brick-discreteness.
This is proved/agent, not independently audited; neither U(A)=>P(A)
nor either full conjecture is resolved.

The [finite reflection construction](2026-09-29-022547-finite-wide-reflections-without-projective-dimension-bounds.md)
now separates existence from wideness. For any finite intrinsic
projective generator P of W, the Hom--Ext perpendicular has a finite
reflector with a linear size bound. Its exactness defect on the Hom
perpendicular is Phi(im[Ext^1(P,Z)->Ext^2(P,X)]). Vanishing of these
defects is equivalent to wideness; when it holds, Claim 136 gives the
finite model, rank drop and canonical torsion-pair transport without
assuming pd P<=1. A two-cycle example has pd P infinite.
The reconstruction of arbitrary wide supercategories still uses
pd P<=1.

The [faithful nonabelian example](2026-09-29-030151-faithful-wide-generators-can-have-nonabelian-perpendiculars.md)
rules out replacing wideness by an abstract module-category equivalence.
Even for a faithful rigid brick over the brick-finite 19-dimensional
algebra, the perpendicular is nonabelian and its exact Grothendieck
group surjects onto K_0(mod A). In general the finite reflector gives
a finite exact projective generator and a resolving realization, but
these do not ensure an abelian model or smaller rank. The obstruction
holds over every field, with QPA checks over Q, F_2 and F_3; it is
proved/agent without independent audit. Any successful descent needs
an additional condition or information from an unbounded brick family.

The finite reflection theorem also closes one proposed way to construct
the missing infinite chain: universal extensions of a fixed orthogonal brick by the simples
of a fixed finite wide category always terminate. Their multiplicities
may grow, but their total dimension has a uniform bound. Under U(A),
existence of the finite wide generator remains unproved. Finite maximal
semibricks detect every nonzero finite module in one Hom direction;
this pass did not derive a uniform size bound from those Hom dimensions.
The full goal remains open.

The earlier rigid-brick checkpoint remains in Claims 126--127: stable
bounded quotient witnesses exist, but their universal extensions can lose
rigidity even for a faithful stable source. Those results are preserved
as evidence; they are not the current allocation.

The remaining discussion preserves earlier routes and their known boundaries.

The last allocation tested Demonet through E-finite two-term
presentations and large localization images, culminating in `59365ed03`
(Claims 141 and 145). The
[handoff](../../brick-conjectures/NONSTABLE-CAMPAIGN.md#september-24-pause-and-handoff-historical)
records the pause and the outstanding audit and existence questions.
The withdrawn Sentieri 2405.05635 preprint remains excluded as a theorem
input. All agent proofs retain their recorded evidence levels.

The [September 28 source audit](../../brick-conjectures/notes/2026-09-28-111235-mousavand-paquette-e-infinite-stable-brick-audit.md)
adds the literature equivalence E-infinite iff there is an infinite
stable brick family of one dimension vector. Generic grains therefore
give such families without tameness, and the existing wall theorem now
settles ordinary rigid-brick finiteness in rank at most three without
E-tameness. These combinations retain their agent-proof dependencies.
This source update leaves all unrestricted targets open and does not
resume the campaign; the subsequent owner instruction above does.

The [Euler-functional bridge](2026-09-23-203811-endofinite-cogen-rigidity-produces-an-integral-missing-weight.md)
in Claim 139 now converts any generic grain into an integral missing
g-vector and an infinite semibrick. The weight comes from endomorphism-ring
lengths of Hom and Ext after faithful quotient reduction. Noncommutative
endomorphisms do not obstruct this step. Thus the current endofinite route
needs to force a generic grain under E-finiteness or the stronger all-wide
hypothesis; geometric specialization is not a further requirement for
Demonet or Enomoto, and the new stable-family theorem removes that
additional issue for brick BT2 whenever a generic grain has been obtained.

The [ordinary-rigidity test](2026-09-24-023802-ordinary-rigidity-and-generic-grain-detection.md)
shows how this route could use ordinary self-extension vanishing: for a
generic N it suffices in addition that id_(A/ann N) N<=1. The large-module
conditions still need to be derived from hypotheses on finite bricks.
Self-rigidity, endofiniteness, pure-injectivity and even a commutative
endomorphism field do not by themselves give cogen-rigidity; the explicit
Beilinson example in the note has a finite submodule with nonzero Ext^1
into N. The truncated Euler expression then fails additivity.
The ordinary-rigidity allocation reached this boundary without a full
resolution. The cotilting-duality test below still supplies no transfer
from finendo of the basic heart cogenerator to finiteness of C_0.

The new literature theorem gives a fixed-dimension infinite stable brick
family from this weight without tameness or division-ring specialization.
The older [Pfeifer theorem](2026-09-23-210846-e-tame-generic-grains-yield-bounded-dimension-brick-families.md)
retains a quantitative bound when the Euler class is tame.
The [free-division-ring construction](2026-09-24-053738-free-division-rings-produce-generic-grains.md)
produces a generic grain from every nonrigid integral class, without
E-tameness, and bounds its endolength by dim_k nu P_-. Thus generic-grain
existence is equivalent to failure of E-finiteness for every A in scope.
The endomorphism socle gives a generic brick as well. The construction
also realizes every integral F_gamma as cogen N for an endofinite
cogen-rigid N. It does not produce a missing class from brick infinitude
or specialize an arbitrary noncommutative generic brick to a finite family.

The [scalar-model construction](2026-09-24-064742-scalar-models-for-extracted-generic-bricks.md)
now gives an A,D-subquotient H of N, of no greater D-rank, whose underlying
A-module is a sum of copies of the extracted generic brick S. H can be
chosen a brick over A tensor_k D^op. Its matrices have entries in the
original free division ring. This removes scalar stability of the summand
as a prerequisite for a rational-matrix attack.
It does not show that H is cogen-rigid or that finite matrix evaluations
yield bricks. Embedding D in a larger division ring preserves the
underlying copies of S; a matrix evaluation is a different operation.

The [finite scalar-action criterion](2026-09-24-060939-centrally-finite-scalar-actions-force-brick-families.md)
proves a second bounded-family implication without E-tameness. A cogen-rigid
N of rank d over a centrally finite scalar division ring of degree s
either descends to a finite A-module or yields infinitely many bricks
in a dimension at most d s. It is enough to act on N; its individual
generic summand need not preserve those scalars. Matrix specialization
of the free construction still has to preserve cogen-rigidity, which
rank preservation alone does not establish. The countability test likewise
still lacks a construction of an infinite pure-injective grain.

The [pp-subgroup extension](2026-09-23-205335-scattered-pp-subgroups-in-a-grain-force-generic-extraction.md)
reduces generic extraction to finding an infinite grain with no dense
pp-subgroup chain, for example a Sigma-pure-injective grain. Closure
preserves cogen-rigidity, so Krause's extracted generic point retains the
needed Ext vanishing. Under E-finiteness every infinite grain must instead
have dense pp chains. Excluding those chains under the residual hypotheses
is an unproved next step, not a consequence of compactness.

[Claim 140](../CLAIMS.md#140-e-finiteness-makes-sigma-pure-injective-cosilting-modules-finite-up-to-equivalence)
now translates this obstruction into large cotilting theory. E-finiteness
forces every Sigma-pure-injective cosilting module to have a finite-
dimensional equivalent, every locally noetherian 1-cotilting heart to be
Mod Gamma for finite-dimensional Gamma, and every left noetherian target
of a minimal cotilting epimorphism to be finite-dimensional. A proof by
this route must construct a nonclassical object satisfying the relevant
chain condition. The
[countability test](2026-09-24-040506-countable-pure-injectives-and-the-grain-extraction-test.md)
now makes an infinite countably generated grain sufficient. Countable
direct limits have the dimension bound, but pure-injectivity and its
preservation at that dimension remain to be proved. Neither ordinary
completion of a partial cotilting module nor local coherence of its
heart supplies the condition. The rank-function source audit in the
same note still requires a length functor quotient; Claim 143's finite
Serre lattice has not supplied one. The
[Reiten--Ringel obstruction](2026-09-24-041754-locally-maximal-boundaries-fail-the-reiten-ringel-condition.md)
now excludes a countably generated full cosilting module at every
proper locally maximal boundary, without assuming P(A). At the selected
boundary, a [multiplicity argument](2026-09-24-043536-large-simples-force-large-cosilting-covers.md)
also rules out a countably generated C_0: its dimension is at least
that of the k-dual of each large simple. Countable-generation attempts
must target an individual critical grain. A direct proof of the chain
condition for C_0 could still work despite its large multiplicities.
Constructing a full nonclassical Sigma-pure-injective cosilting module
would require a different torsion pair. The ordinary-rigidity test has
not supplied cogen-rigidity of the required countable limit; faithfulness
alone does not supply the missing homological condition.

[Claim 141](../CLAIMS.md#141-e-finiteness-makes-every-universal-localization-finite-and-finitely-determined)
now proves finite detection under E-finiteness alone: every universal
localization is finite-dimensional, has an E-finite Jasso algebra as
a Morita model, and is determined by at most n original maps.
[Claim 145](../CLAIMS.md#145-e-finiteness-gives-presilting-generators-and-finite-height-for-two-term-thick-subcategories)
supplies presilting generators for all two-term thick subcategories and
bounds their chain length by n. The proof uses degeneration followed
by reduction; it does not require finitely many presilting classes.
An infinite-dimensional universal localization would therefore suffice
for Demonet's missing-vector conclusion, but brick infinitude has not
produced one. The remaining large-wide problem is to put beta(lim f)
into this class or obtain finite detection by another argument.
General silting epimorphisms can involve infinitely generated projectives;
the new theorem does not replace those presentations by finite ones.
Finite height does not bound the number of incomparable categories.

The [simple-Artinian test](2026-09-24-030655-generic-bricks-and-simple-artinian-epimorphisms.md)
now makes one residual case exact: an ordinarily rigid generic brick
corresponds to an infinite-dimensional simple Artinian Tor_1-vanishing
epimorphism target. Under P(A) it could not be a universal localization.
The correspondence is standard; the note checks the extension condition
and the application to Claim 141. Marks--Vitoria's theorem assumes the
target already finitely presented, and the Sylvester-rank correspondence
does not supply universal localization. This global allocation produced
an audited reformulation, not finite detection for the remaining case.
The coherent-functor test also still needs a finite-dimensional object
in the relevant quotient; finite Serre-subcategory count alone has not
supplied one.

[Claim 142](2026-09-24-011703-infinite-large-simples-force-absorption-in-cosilting-covers.md)
now proves finite detection under direct finiteness of End(C_0), where
p:C_0->DA is the minimal approximation. An infinite large simple S
forces C_0 isomorphic to C_0 direct-sum N_S, and the full endomorphism
ring of D(S) over End(S) is a direct factor modulo the radical.
Under P(A), excluding such proper summands is equivalent to C_0
being finite-dimensional and the torsion pair being functorially
finite. The earlier semilocal and finite-decomposition criteria remain
equivalent. At the locally maximal boundary the absorption occurs
without assuming P(A). Finitely many point types do not exclude it:
even the single generic critical type for the Kronecker example has
infinite multiplicity. Claim 143's finite topology does not yet provide
direct finiteness. The Prüfer construction audit in the new note also
requires finite presentation and projective dimension at most one;
it does not construct Sigma-pure-injective envelopes for these large
simples.
The earlier [source audit](2026-09-23-234457-noetherian-cosilting-covers-detect-finite-wide-objects.md)
retains the finite-versus-countable projective distinction for general
silting epimorphisms. Replacing those countable presentations by finite
ones would still need a new argument.

[The bicompact-heart test](2026-09-24-014612-finite-decompositions-of-bicompact-heart-injectives.md)
extends Claim 9: the finite sum E of simple injective envelopes is
already a cogenerator with semilocal endomorphism ring, and every
finitely presented heart object has its injective hull in add E.
For a cotilting heart E is finendo. The
[finite-approximation argument](2026-09-24-033450-double-centralizers-in-bicompact-cotilting-hearts.md)
also proves faithful balance A=End_R(E), for R=End_A(E), and reflexivity
of finite torsion-free modules. Hom and Ext^1 into E are finitely
generated over R on all finite A-modules. The checked cotilting-duality
theorem would make E finite if it were cotilting over R; this has not
been proved. Finite approximations cannot be iterated in add E without
controlling their large cokernels. Neither finendo nor faithful balance
establishes that control or transfers semilocality to End_A(C_0).
This is a general proof test; the previous single-algebra construction
remains set aside, and no full target is resolved.

[Claim 144](2026-09-24-072327-bicompact-boundaries-have-no-generic-grains.md)
now proves that every rational weak separator of a bicompact pair is
rigid and that its cosilting set has no generic point. A minimum-rank
counterexample therefore has no nonzero real weak separator. Its
relative Ext-injective spectrum is constructible: after faithful
reduction it is given by Hom(M,X)=Ext^1(N,X)=Ext^2(S_B,X)=0.
Removing its finite points would give a nonzero constructible category
without finite-dimensional or endofinite objects. The missing step is
to exclude this category using cogen-rigidity; finite axiomatization
does not itself make its modules pure-injective. This closes the
generic-extraction test on bicompact boundaries and supplies a more
precise obstruction. It does not resolve Asai, and further work should
compare this residual case with the other campaign targets.

[Claim 143](2026-09-24-001529-all-wide-approximation-bounds-cosilting-topology.md)
now uses P(A) directly in the large theory: the topology of every closed
cogen-rigid set has at most n distinguishable point classes, and every
small HRS heart has at most 2^n Serre subcategories. The remaining
extraction problem can be concentrated on a minimal nonempty closed
class in the closure of an infinite grain. It must either contain
distinct indistinguishable grains or be a singleton whose products
have a nonzero superdecomposable summand. The all-wide implication
therefore holds under the additional T_0 and no-superdecomposable
conditions. Finite topology alone does not establish either condition
or make the heart noetherian. The further approximation test above
requires control of multiplicity as well as support. A new global
argument must use P(A) to obtain that control, or find a different
torsion pair that produces an infinite finite-dimensional semibrick.

Compactness of the Ziegler spectrum alone does not give an endofinite
point. More decisively, Ringel's theorem shows that the entire cosilting
closed set for a wild hereditary preprojective class has infinite points
but no generic points. Closed cogen-rigidity alone therefore cannot
supply generic extraction without additional hypotheses.
Relative coherent-functor quotients must use those hypotheses. The
finite-module results below are retained as evidence, not as a route queue.

Owner authorization: 2026-09-08. Full-resolution campaign over algebraically
closed fields; exact mandate in `LEDGER.md`. All four targets remain open.

The owner resumed the free-choice campaign on September 23 with a
positive-proof objective, after reviewing excessive concentration on Asai.
The first renewed allocation is the all-wide approximation question.
The single-algebra Asai construction below is retained as evidence and is
set aside for this allocation. An unexpectedly found certified counterexample
remains admissible, but deliberate counterexample hunting is not the direction.

The overview campaign has also proved
[ordinary rigid-brick finiteness in rank two](../../brick-conjectures/CLAIMS.md#50-cofinite-ordinary-rigidity-forces-brick-finiteness-in-rank-two),
using Claim 38's fixed-dimension pencils and the mutation graph directly.
The bound is 2r+4 bricks for two simples and r nonrigid bricks. This is
proved/agent and supplies a base case, not a full resolution. Higher-rank
torsion classes can have several positive labels, so the vertex-counting
argument no longer applies. Rank-two local reductions alone do not
establish global finiteness.

The [higher-rank audit](../../brick-conjectures/notes/2026-09-23-165125-rigid-mutations-and-uniform-rank-two-links.md)
strengthens this to at most 2r+6 completions of every support tau-rigid
pair with n-2 fixed summands. Under brick-discreteness, mutation at a
rigid label has only zero-or-one coefficients. Consecutive downward
mutations with singleton positive labels decrease their dimensions,
but mutation can enlarge other positive labels. The hereditary
three-vertex fork rules out every fixed positive weighted sum of
positive-label dimensions as a decreasing measure. The
[affine obstruction](../../brick-conjectures/notes/2026-09-23-174437-affine-mutation-graphs-with-rigid-labels-and-finite-links.md)
now shows that an infinite mutation graph with rigid canonical labels
and only hexagonal rank-two links occurs for a 15-dimensional algebra.
Its nonrigid bricks are outside the canonical labels. Thus a global
rigidity proof must use the hypothesis on all bricks, beyond these
mutation consequences. The example does not refute a target conjecture.

The [arbitrary rigid-pair theorem](../../brick-conjectures/CLAIMS.md#51-rigid-semibrick-pairs-have-finite-extension-categories-under-brick-discreteness)
now gives finite extension categories beyond mutation reductions: two
Hom-orthogonal rigid bricks in a brick-discrete algebra generate a finite
Nakayama category with at most four bricks. Serial strongly connected
Ext blocks of a finite semibrick likewise have finite algebra models.
The new discriminator is branching inside such a block, or a global
bound on how the finite categories occur. Neither is established.

[Claim 137](../CLAIMS.md#137-integral-completeness-is-finite-with-finitely-many-nonconvex-wall-directions)
now supplies a global integral-completeness argument if nonconvex mutation
walls span finitely many hyperplanes, including the pairwise g-convex
case. It proves Demonet, Enomoto and the all-wide implication for that
class. Claim 139 now adds a generic grain and a generic brick in the
brick-infinite case without E-tameness. The new stable-family theorem
also adds a fixed-dimension infinite family of stable nonrigid bricks,
without E-tameness. In rank at most three, cofinite ordinary rigidity
implies the finite-hyperplane condition and E-finiteness, hence brick
finiteness. The higher-rank gap is still infinitely many
nonconvex directions. The height-continuity and Jasso-inheritance steps
are proved; these restricted conclusions do not complete the campaign.

The [two-sided approximation identity](2026-09-23-192212-two-sided-brick-approximations-and-the-intrinsic-algebra.md)
in Claim 138 identifies Hom(M,N) with the dual of the local algebra of
Filt(B), where M and N are the canonical tau-rigid and tau-inverse-rigid
modules of a brick with both finite closures. For rigid B it is k, and
both endomorphism radicals act by zero. Thus this Hom space cannot
detect the quadratic radical growth from Claim 85, even when all three
modules are faithful. A new global bound, rather than faithfulness of
these Hom actions, is needed to finish the all-wide route.

#### Initial selection

Start with the extra approximation hypothesis in Angeleri Hügel–Sentieri.
An infinite semibrick already defeats that hypothesis, so a direct positive
proof should exploit more than finiteness of every semibrick. In parallel
as mathematical alternatives (not separate agent assignments), retain
Asai's finite canonical boundary and Demonet's rational-completeness issue.

| Route | Discriminating step | Known obstruction |
|---|---|---|
| All wide subcategories functorially finite | Force brick finiteness from left finiteness of every semibrick, now equivalent by Claim 96 | The resulting conjecture is explicitly open in Asai 2606.15537v1 |
| Bicompact torsion pairs | Test whether approximation properties of the two canonical wide categories force the HRS heart to be length | Finite simples and two-sided simple occurrence alone are only an equivalent reformulation |
| Integral g-vectors | Control infinitely many nonconvex wall directions beyond Claim 137's finite-exception theorem | Finitely many directions are handled; unboundedly many may still accumulate at a missing irrational point |

#### Minimal-counterexample reduction

The September 23 [wide-interval refinement](2026-09-23-155035-wide-intervals-and-generation-with-an-ordinary-simple.md)
makes the list of wide categories containing any ordinary simple finite
in the minimal all-wide case. Apart from finitely many bricks, B together
with each ordinary simple generates mod A as a wide category. Equivalently
each vertex-deleted restriction wide-generates its corner. For rank at least
three these restrictions are not bricks. The next positive-proof question
is whether the global approximation hypothesis controls the number of such
lifts from the proper brick-finite corners. No such bound is established.

The [perpendicular reconstruction](2026-09-23-160520-wide-supercategories-are-determined-in-the-perpendicular.md)
also makes the interval above each fixed finite wide W finite when its
projective generator has ambient projective dimension at most one, or
dually its injective cogenerator has injective dimension at most one.
Almost every brick must generate mod A with each fixed such W. The
missing global step is a finite collection of qualifying W whose proper
supercategories account for almost all bricks, or a different bound on
the remaining simultaneous generators. The current reductions do not
supply this collection or justify assuming the homological bound on
every homogeneous wide category.

The [perpendicular and growth audit](2026-09-23-172844-wide-perpendicular-converse-and-projectivity-audit.md)
adds two guards. Claim 96 makes P(A) equivalent to all wide categories
being tau-perpendicular, but the converse-to-brick-finiteness sentence
in 2302.12217v2 is not proved by its cited Marks--Stovicek corollary.
Also Claim 89's existing faithful example has pd T=1 and
Ext^1(T,ker f)=k for each nonzero radical endomorphism f. Thus T
need not be projective in wide(T), even under P(A). This proposed
shortcut to the subquadratic growth bound in Claim 32 fails; the
growth bound itself remains open.

Claim 91 proves that the all-wide-ff property passes to arbitrary quotient
algebras, idempotent corners and finite module categories realized as wide
subcategories.
The [rank refinement](2026-09-08-133640-rank-descent-for-all-wide-ff.md)
now supplies simultaneous minimality: choose a counterexample of minimum
number of simple modules and then minimum algebra dimension. Every proper
quotient, proper vertex corner and proper wide algebra model is brick-finite.
Under the global hypothesis, strict wide inclusions strictly increase the number
of simple objects; this supplies descent even when the algebra dimension
of a wide model increases. The finite height does not exclude an infinite
set of incomparable wide subcategories, so it is not a finiteness proof.
The [corner refinement](2026-09-22-223901-idempotent-corners-and-wide-approximation.md)
forces all but finitely many bricks to have top and socle supports
partitioning all vertices. The remaining infinite set can be chosen with
one fixed partition. Claim 129 also transports bicompact torsion pairs
through corners, preserving and reflecting functorial finiteness, but it
does not produce a counterexample pair.

#### Quotient extensions as a global discriminator

Mousavand–Paquette, arXiv:2606.27063v2, prove brick finiteness when
all but finitely many bricks B have Ext^1(B,Fac(B))=0. Under all-wide-ff,
controlling those exceptions would settle AHS. Replacing this condition
by Ext^1(B,B)=0 leaves the separate rigid-brick conjecture.
The [source audit and explicit witness](2026-09-09-131608-quotient-extensions-and-the-all-wide-hypothesis.md)
show that a pointwise argument is impossible: Claim 89 already has
all-wide-ff, a faithful rigid brick B, and a proper brick quotient I
with Ext^1(B,I)=k, generated by 0 -> I -> T -> B -> 0.
The open task is a bound on exceptional bricks over a fixed algebra,
not exclusion of a single such quotient-extension. Faithful rigidity
of arbitrary bricks with functorially finite homogeneous categories
has not been established.

The existing singular-contraction examples have unfaithful target
quotients. Requiring a faithful target is a possible stronger test, but
no vanishing theorem or finiteness bound under that extra hypothesis
has been proved. Faithfulness of the source alone is already insufficient.

Claim 126 now restricts the witnesses to brick quotients of a single
copy of B: a quotient of smallest dimension with Ext^1(B,-)!=0 is a
brick. For rigid B, that quotient is proper and has Hom(I,B)=0;
if dim Hom(B,I)>=2, the absence of an infinite semibrick also forces
Ext^1(I,B)!=0. See [the proof](2026-09-09-132301-brick-quotients-detect-tau-rigidity.md).
Minimum-rank endomorphism images from the DIJ covering module are
brick quotients too, but they have not been shown to detect the required
Ext. Iterating smaller rigid quotient witnesses terminates for each B,
without a uniform depth bound or a bound on all source bricks.
The existing faithful example does admit a proper wide reduction:
wide(B,I) is equivalent to the 12-dimensional D4 quotient and has
four simples inside the six-simple ambient category. Here I is of
minimum possible witness dimension. Under that equivalence B acquires
a five-dimensional annihilator. See [the explicit equivalence](2026-09-09-133440-the-proper-wide-model-of-a-faithful-witness.md).
Thus this example does not rule out proper-wide containment of minimal
witnesses, but it does rule out carrying ambient faithfulness into the
smaller algebra model. A global argument still needs a uniform
containment or finiteness statement for all such pairs.
For this particular B the [unique-witness theorem](2026-09-09-134446-the-unique-witness-is-lost-under-faithful-reduction.md)
now shows that every brick quotient other than I has zero Ext^1 from B.
Thus its full witness set lies in the proper wide model. Quotienting
that model by ann(B) yields the seven-dimensional hereditary D4 star,
where B is faithful and tau-rigid and Ext^1(B,I)=0. The discarded
extension is exactly the nonzero action of the annihilator on its middle
term. A wide-model reduction can therefore use the inherited all-wide
hypothesis, but a subsequent faithful quotient need not preserve the
quotient-extension witness.
Claim 126 now makes all quotient-minimal witnesses a finite monobrick
when there is no infinite semibrick. Its minimal members under embeddings
form a semibrick Sigma; their Ext groups surject onto those of every
quotient-minimal witness. Claim 127 constructs the universal extension
of B by N=direct-sum I_j^(dim Ext^1(B,I_j)). Its endomorphism radical
is square-zero and has image N. The exact tests for its middle term E
to be tau-rigid are surjectivity Hom(N,Q) -> Ext^1(B,Q) and injectivity
Ext^1(N,Q) -> Ext^2(B,Q) for every brick quotient Q of B.
See [the universal-extension proof](2026-09-09-135351-minimal-witness-monobricks-and-universal-extensions.md).
If these tests hold on an infinite faithful family in a minimal
counterexample, the quadratic endomorphism bound forces both B and N
to occupy a uniform positive fraction of E. Small witness kernels cannot
suffice there. Surjectivity is established on quotient-minimal witnesses
for this Sigma, but not on arbitrary brick quotients. Both tests can
fail separately even when there are only three bricks in the algebra.
The [rigid unique-witness family](2026-09-09-141035-both-universal-extension-tests-are-essential.md)
has all first tests satisfied, yet fails second-extension injectivity.
Its successive universal I-extensions reach the projective cover only
after n-1 steps, for arbitrary n as the algebra varies; the kernel is
uniserial I-filtered. Thus semibrick kernels cannot be assumed to
suffice, nor can rank and brick count alone bound this iteration.
The family has ann(B) nonzero and central. The credible stronger
question retains faithful B in a minimal brick-infinite algebra;
control of its filtered kernel and of the exceptional source bricks
remains unresolved.

#### Current mathematical step

The homogeneous and localized augmentation constructions retaining B are
closed. [Claim 130](../CLAIMS.md#130-open-source-brick-boundary-models-have-finite-graph-coefficients)
uses the embedding of the varying Hom functor in a constant tail
endomorphism representation. Openness makes the section displacement map
surjective. The graph equation then expresses every product of graph
entries as a linear combination of those entries, giving a finite-dimensional
nilpotent algebra. Detection of all self-extension directions forces the
entire complete model to be finite-dimensional.

The [formal path-ratio extension](2026-09-23-105317-formal-path-ratios-and-uniserial-canonical-labels.md)
also detects higher-order coefficients: a ratio seen by a receiving map
at a one-dimensional vertex must belong to the same finite nilpotent
graph algebra after subtracting its residue.
[Claim 133](../CLAIMS.md#133-multiplicity-free-uniserial-canonical-labels-have-trivial-reduced-models)
uses this to prove rigidity of every multiplicity-free uniserial canonical
label whose complete model has no nonzero nilpotents. Its proof reduces
to the faithful filtered category and contracts constant arrows while
retaining bicompactness. The 71-dimensional nonprojective elliptic
attachment is excluded too, although it has a rigid open receiving
partner with zero first-order detection. Its b=s^2 formal ratio forces
the torsion condition needed for contraction.

For every homogeneous Beilinson augmentation brick, every nonzero map
from its projective-cover kernel to its proper radical is epic, so the
required tangent detection holds at any receiving open upper label.
[Claim 115](../CLAIMS.md#115-canonical-augmentation-models-are-finite-with-matrix-bounds)
excludes every infinite graded input, including nil and nonnoetherian
ones. Endpoint corners and quotient transports preserve the exclusion.
Searching such inputs or stronger matrix-identity estimates no longer
advances this construction.

The same theorem closes both localized singular elliptic encodings,
of dimensions 37 and 36, and both preceding localized cubic encodings,
on either canonical boundary and without a dimension bound. The singular
square-zero matrix with nonzero trace and the infinite open wide categories
remain valid independent examples. They do not yield receiving open
partners. No additional partner search for these augmentation labels is
needed. The [proof](2026-09-23-093831-open-section-orbits-force-finite-graph-algebras.md)
records the precise source, complete-model and tangent-detection hypotheses.

The graph argument now applies to every open module in the Hom--Ext
perpendicular, so open objects in Filt(U) can supplement the individual
upper labels. The unresolved step is existence of a single open object
which detects all self-extension directions of a lower source brick.
Maps to the simple labels need not separate a submodule, and taking
a direct sum of open detectors need not preserve openness.

[Claim 132](../CLAIMS.md#132-projective-source-reflections-preserve-bicompact-boundaries)
closes the attempted repair by adding free identity prefixes or suffixes.
Reflection of a projective source extension transports a hypothetical
bicompact pair to the reversed sink algebra; quotient restriction then
retains the old excluded brick. The same argument applies to arbitrary
projective source coinduction and, dually, injective sink induction.
Thus failure of the epimorphism hypothesis after such an attachment
does not reopen those constructions. Arbitrary triangular extensions
remain outside that reflection theorem; the new contraction argument
handles multiplicity-free uniserial labels with reduced complete models.
Its present obstruction is branching of the submodule lattice, repeated
simple factors, or scalar nilpotents in the model. In a branching constant
prefix, S_t in the torsion-free class forces the sum of the incoming
maps onto vertex t to be surjective, which does not make a particular
incoming arrow surjective. The single-arrow contraction proof then stops.

[Claim 134](../CLAIMS.md#134-projective-injective-prefixes-preserve-canonical-boundary-exclusions)
removes every projective-injective prefix, including all finite incidence
prefixes with least and greatest elements. Inverting the entire path
splits off the interior quotient as a finite product factor; a quotient
of the canonical label supplies the needed torsion condition. Thus a
commutative diamond or larger constant interval does not evade exclusion.

The [195-dimensional bypass](2026-09-23-113413-projective-injective-prefixes-and-a-branching-bypass.md)
adds d:o->x with d e_2=p s_1 s_2, where p is the path through the
branching prefix. Its infinite open filtered category is unchanged, but
the automatic prefix condition fails. The p-invertible category still
has finite basic model C' x H_0 of dimension 42+8. Consequently every
completion retaining B must have some torsion object on which p is
not onto and some torsion-free object on which p is not injective.
This excludes the entire class T(B,S_u1,S_u2), beyond the finite
six-brick compatibility check.

Every class generated by B and a subset of its six Hom-orthogonal
ordinary simples is now excluded over C. The
[infinite-family proof](2026-09-23-114948-infinite-upper-labels-for-the-branching-bypass.md)
uses Claim 135's finite-generator and simple-socle criterion for upper
labels. If S_x is absent, a family inside I_x has dimension 37 and
socle quotient E_0^6 in T(B). If S_x is present and S_z absent, the
conditional path test applies. If both are present, a family inside
I_y has dimension 137 and socle quotient in T(B,S_z,S_x). This
covers all 64 choices and excludes every finite upper completion.

A separate family of dimension 33 excludes T(B,S_z) over every
infinite field. Adjoining S_x absorbs that particular family, but the
I_y family then gives the obstruction. The six exact rational fixtures
check finite inputs, independently of the proofs of infinite families.
Any remaining completion with B on its lower boundary must use an
additional lower label that is not an ordinary simple. These labels,
or a materially different construction, are the remaining possibilities;
further upper searches for the 64 excluded classes cannot address them.
The enlargement T(B,S_z,J), where J is the tail injective of dimension
(6,1) at x,y, absorbs all three displayed families but is now excluded.
The [perpendicular transport proof](2026-09-23-122910-exceptional-perpendicular-transport-and-the-tail-injective.md)
removes J and replaces B by its universal extension B^+. The perpendicular
has a finite model retaining the prefix, with a new sink and 29 free
arrows from o to that sink. B^+ has dimensions (1,1,1,1,1,1,5), a
30-dimensional orbit and a 145-dimensional family obtained just by
varying those free arrows. It cannot be a canonical bicompact label.
This excludes every lower boundary containing both B and J, even with
other unspecified labels. The [uniform support refinement](2026-09-23-123823-lower-companions-must-cross-the-bypass-prefix.md)
now excludes every lower companion supported on the tail. If its tail
dimensions are (a,b), openness and Hom-orthogonality force a>b and
a^2+b^2-6ab=1. Its perpendicular brick has dimensions (6a-b,a);
the transported B has sink multiplicity a-b and 5a-b free bypass
arrows. Their parameter dimension exceeds its orbit dimension; the
S_x case is excluded by including the old arrows as well.
Arbitrary prefix-supported companions alone also fail: their source
components vanish, so all remain Hom--Ext orthogonal to the earlier
37-dimensional upper-label family. Therefore a surviving lower boundary
must contain a label supported on both the prefix and the tail. These
crossing labels are the remaining completion test for this algebra.
The [preprojective part on z->x](2026-09-23-133509-crossing-preprojective-companions-are-excluded.md)
is now excluded without a dimension bound. For a label of dimensions
(a,b) with b>=a, the old perpendicular is a (21b-6a)-arrow Kronecker
category. The full model retains these arrows freely; the transported
B has sink dimension 20b-5a, so its free-arrow family exceeds its
orbit dimension. The proof establishes ambient pd<=1 by an open
Ext-vanishing test, rather than assuming it from the two-vertex support.
Companions on {z,x} with a>b are not individually excluded. However,
the [sink-quotient test](2026-09-23-134222-a-completion-needs-a-three-vertex-crossing-label.md)
shows that they, the bypass brick on {o,x}, and arbitrary prefix-only
labels cannot by themselves complete B. All remain Hom-orthogonal to
the quotient B/S_y, whose orbit is nonopen after deleting y.
Consequently a surviving completion needs another lower label with
at least three support vertices and support meeting both prefix and
tail. These larger crossing labels remain unclassified.
The [explicit supplement D on {o,z,x}](2026-09-23-135518-a-three-vertex-supplement-forces-another-terminal-label.md),
with dimensions (1,6,36), is also closed as the sole crossing addition.
More generally it cannot occur when every lower label other than B
has zero y-component. It generates the old terminal injective quotient N;
then Y_0/S_y is torsion while Y_0 is torsion-free, so Y_0 must
embed into an upper label. This would embed rad B there, contradicting
the full path-ratio obstruction at x. A completion retaining D needs
a further lower label with nonzero y-component and prefix support.
The [old-suffix injective J_C=I_y^C](2026-09-23-143124-opposite-extensions-obstruct-old-injective-completions.md),
of dimensions (21,6,1) on z,x,y, also fails as the sole supplement.
Its quotient N=J_C/S_y is a brick. If B,J_C remain canonical,
every further y-zero label is supported on u1,u2,v1,v2; in particular
D and J_C cannot both occur. The proof combines open tail orbits
with simultaneous opposite extensions through E direct-sum J_C.
Their generic fibers receive no maps from either label, violating
the open torsion condition of a bicompact pair. Deleting y then
requires another positive-y label. The [full outgoing-map exclusion](2026-09-23-152140-every-old-injective-completion-needs-a-nonsurjective-outgoing-map.md)
requires one whose combined map G:X_x->(X_y)^6 is nonsurjective,
without support, dimension or kernel bounds. Opposite Ext directions
split the surjective labels into two possible vanishings. One has
no maps to B/S_y. For the other, the prefix colimit W of dimension h
and source O of dimension n give Y=W^21 direct-sum O^5.
The prefix orbit estimate and a second estimate for the extension by
ker G control even a nonzero kernel. A quotient Q on z->x has
dimensions (t,v) with 5t<v<=6t; its Euler form puts every old
module with surjective e_1, including the hyperplane witness part,
in T(Q). The quotient test and injective hyperplane then contradict
the path-ratio theorem. The earlier explicit kernel-601 supplement
is included in this general exclusion. The remaining case is a
further positive-y label with nonzero cokernel of G. The broader
completion of B without J_C also remains open.
Claim 136 now gives [rank reduction by finite canonical wide categories](2026-09-23-130504-removing-finite-canonical-wide-subcategories.md).
For W=Filt(D_0) with finite projective generator P and pd_A P<=1,
the P-perpendicular has a finite model with |D_0| fewer simples.
Every original torsion-free object embeds into its universal extension
by an object of W inside the restricted half. Exactness transports
finite cogenerators in both directions, preserving and reflecting
cocompactness and functorial finiteness. This allows removing labels
of infinite projective dimension when their joint projective generator
meets the bound. The upper version uses an injective cogenerator.
The derived inclusion of W is fully faithful under the hypothesis;
derived full faithfulness of the new perpendicular is not assumed.
A minimum-rank Asai counterexample has no such nonempty canonical
subcategory, in particular no lower label of pd<=1 or upper label
of id<=1. The remaining induction step is existence of a removable
subcategory in a hypothetical non-ff bicompact pair. Exact full
faithfulness of the reflector on the two-sided Hom perpendicular
to W remains part of the reduction.

No full node is resolved. The hereditary Hom--Ext trace identity retains
its independent Ext-vanishing consequence for complete models with nilpotents.

Claim 71 now proves Asai's conjecture for every tame algebra over every
algebraically closed field. The [proof](2026-09-09-032455-asai-for-all-tame-algebras.md)
is proved/agent and has not been owner-checked. It uses the ordinary wide
category W_L generated by the finite canonical semibricks D,U. This category
has finitely many ordinary simples, and every finite radical quotient of
its complete model embeds exactly and fully faithfully into mod A.
Tameness passes through these finite functors. Ringel's complete local
classification, after a prime-quotient and corner reduction, gives an
infinite PI quotient whenever the model is infinite and all its finite
radical quotients are tame. Bicompactness excludes that quotient by the
two canonical Hom tests. Reflection then gives W_L=mod A and a length
heart. No derived-tameness assumption enters this argument.

The next unresolved model case is wild: W_L is proper, its complete
model is infinite and has no infinite continuous PI quotient, and at
every surviving primitive corner of a suitable infinite prime quotient
there is one of Ringel's four- or five-dimensional wild local quotients.
The [explicit refinement](2026-09-09-042803-small-wild-quotients-in-every-prime-corner.md)
allows arbitrary characteristic and does not assume finite generation of
the corner. Its bound concerns the local quotient, not the radical depth
where it appears. The ordinary model simples need not be canonical labels,
so their openness does not follow from canonical brick openness. Corner
induction also need not be exact, and these local algebras have only one
brick. A further positive argument must exploit the inclusion of D and U
and their simultaneous finite Hom tests. The full campaign goal is
unchanged and none of its four targets is resolved at full scope.

Claims 41–42 now apply to monic canonical approximations in arbitrary
rank. A nilpotent square with nonzero nonsimple relative image gives an
infinite semibrick, even when the cube is zero. The [proof](2026-09-09-050655-top-socle-pencils-in-arbitrary-rank.md)
uses a map from the relative top to a simple socle killed by the
nilpotent endomorphism. Without an infinite semibrick, the target is
uniserial, every nilpotent square has image zero or D, and its
commutative endomorphism ring has square-zero radical or equals
k[t]/(t^3). The cubic case has odd filtration length and simple square
image; this was already implicit in the earlier rank-two dichotomy.
Image compression still gives an at most logarithmic endomorphism
dimension bound in arbitrary rank, in every characteristic. It does
not bound the target's filtration length. The tests also apply
to every uniserial quotient through bounded universality. Claim 121's
[alternating finite example](2026-09-09-063831-an-alternating-length-five-finite-boundary.md)
has target length five and a cubic endomorphism ring, with all quotient
tests satisfied. Its two-vertex family Lambda_L is tau-tilting finite
exactly for L<=5; every L>=6 has an infinite semibrick of dimension
(6,4). Thus it defeats a general bound of four, while its longer
members cannot test survival of the conjectured infinite chain.
The smaller images
cannot shorten the same cover: their cones have nonzero Ext^1 to
the crossed label D, and their maps from U are not full approximations;
see [the exact obstruction](2026-09-08-132910-proper-target-quotients-do-not-shorten-the-cover.md).
They instead give a finite epibrick chain with successive nonsplit
extensions by D. A use of compression must change the other boundary
data or exploit that chain differently. The remaining issue is
whether long targets with these small endomorphism radicals can occur
throughout the required canonical chain, or force a different ordinary
module semibrick construction.

Claim 122 supplies that construction with a larger model category.
On a monic boundary every evaluation `U tensor Hom(U,X) -> X` is
monic. All bricks other than the source simple of the one-point
extension Gamma[E] embed into mod A, with Hom spaces preserved.
The brick problem can be reduced to Gamma/ann(E), the faithful local
action on the uniserial target. At target length a the reduced
one-point extension has dimension at most 2+a(a+1)/2; see
[the evaluation and transfer proof](2026-09-09-064040-monic-evaluation-and-one-point-brick-transfer.md).
A remaining discriminator is whether the required infinite chain
forces one of these models to have an infinite semibrick. Exact full
embedding alone does not give closure under ambient extensions, so
this does not transfer the all-wide-ff hypothesis.

Claim 124 now proves that target length alone cannot answer that
discriminator. For every a>=2, a faithful uniserial target of length a
has a one-point extension with exactly a+2 bricks, attaining the
dimension bound above. All quotient endomorphism rings are k or dual
numbers. The [canonical realization](2026-09-09-072024-unbounded-brick-finite-auxiliary-models.md)
nevertheless has an infinite semibrick for a>=4. Its growing relation
space is visible to the ambient category and missed by the auxiliary
brick test. These ambient algebras are brick-infinite; this supplies
no unbounded finite-ambient family.

Claim 123 gives a general use of that relation space. For rigid U,
two minimal relations of E over Gamma give an infinite semibrick whose
dimension vector is dimvec D. With no infinite semibrick, the first
syzygy of E must therefore be cyclic or zero, and Gamma has at most
two loops if E is nonsimple. More generally the test applies when
pushout `Ext^1_A(U,U) -> Ext^1_A(U,D)` is injective and
`dim Ext^1_Gamma(E,D)>=dim Ext^1_A(U,U)+2`; see
[the proof](2026-09-09-071910-approximation-relations-and-rigid-upper-labels.md).
Claim 40 now makes any surviving kernel of this pushout at most
one-dimensional. For Z=D/U every nonzero map U -> Z is monic or epic,
with injective pullback and pushout on Ext^1(Z,U)=k. Thus two independent
maps would give an infinite semibrick directly. By duality and the
earlier lift argument, both self-extension kernels have dimension at
most one at every canonical boundary, whether monic or epic.

If both kernels are nonzero, Claim 125 defines a secondary class
omega in Ext^1(U,D). Its vanishing is equivalent to a compatible map
between the two nonsplit self-extensions, and produces a semibrick
of dimension vector 2 dimvec D-2 dimvec U when the boundary is monic.
The [eleven-dimensional finite example](2026-09-09-075328-both-boundary-kernels-and-the-mixed-lift-obstruction.md)
realizes both kernels with dimension one and nonzero omega. Both its
canonical homogeneous categories are dual-number module categories.
Consequently neither two killed loops nor finite homogeneous blocks
eliminate this case. A next chain argument must control the secondary
classes or use additional interactions. Their nonvanishing alone is
not an infinite-semibrick criterion. In the rank-two chain, two adjacent
exchange coefficients greater than one force a nonzero secondary class,
so the forward Ext^1(U,D) cannot vanish on such an edge.
The [full-approximation transport](2026-09-09-124853-long-approximations-preserve-self-extensions.md)
now makes g_*:Ext^1(U,U) -> Ext^1(U,E) injective on every long
universal left approximation, even when the boundary map U -> D is epic.
If g is monic and W=coker g, all maps U -> W are q a g, uniquely
modulo scalar identity endomorphisms a of E. In the rank-two chain
this gives dim Hom(B_(i+1),B_(i-1))=dim End(E_i)-1 and, from the
right approximation, an injection Ext^1(W,W) -> Ext^1(E,W).
The missing propagation step is an identification or bound relating
these different extension spaces across successive edges; the individual
injections do not form a nested sequence in a fixed finite space.
The eleven-dimensional finite witness now rules out transferring the
nonzero self-extension directly to the other outer label: its canonical
mutation segment has self-extension dimensions 1,1,0,2,0 and exchange
coefficients 2,1,3. Universality and the characteristic-free sequence
are proved in [the finite transport test](2026-09-09-125543-mixed-obstruction-through-a-rigid-mutation.md).
Neither monotonicity direction for these dimensions can supply the
missing invariant; the rigid intermediate label does not contradict
the injection into Ext^1(U,E).
The [two-layer criterion](2026-09-09-130154-two-layer-detection-of-extension-loss.md)
removes universality from the injection itself: any nonsimple simple-top
D-filtered target through which f lifts suffices. All nonsimple quotient
targets preserve the same self-extensions, and their quotient cones have
Hom(U,C_i)=End(E_i)/(k 1) under bounded universality. Thus the local
extension-loss test requires only a length-two target; persistence
through longer quotients does not solve propagation to the next label.

Claim 99 restricts an Asai hunt to canonical bricks with open orbits.
Its [finite-wide extension](2026-09-08-134838-finite-wide-categories-have-open-membership-loci.md)
also proves open membership loci for every functorially finite wide
subcategory, and open orbits for its simple objects. Thus any non-open
brick directly violates all-wide-ff through its homogeneous category.
This supplies an additional necessary geometric condition; Claim 100
still prevents reversing it for bricks with several self-extension
directions.
Finite generation gives a nonzero map from a lower label to every
nonzero torsion object; cocompactness makes the torsion class open on
representation varieties. Near a label these force a one-dimensional
Hom bundle whose identity section remains invertible. The upper-label
argument is dual. Obstructed self-extensions remain possible, so this
does not establish rigidity or a projective generator for the heart.

The [doubled-dimension test](2026-09-08-135845-open-wide-loci-and-the-first-doubled-dimension-obstruction.md)
rules out reversing open membership without an additional finite-simple
hypothesis. The invertible-e wide category of Claim 100 is open in every
dimension but has infinitely many simples. Its one-simple Serre category
Filt(B) fails openness in dimension (2,2,2), although B itself is open.
Claim 107 refutes even the criterion combining finitely many simples
with open membership in every dimension: the Sklyanin encoding has a
one-simple open wide category without either approximation property.
Its brick B is canonical for a compact class and for a cocompact class.
Claim 115 now proves that it cannot be canonical for any bicompact class,
on either boundary. This closes the entire completion route, including
all formerly unclassified sincere labels and all dimensions; see
[the proof](2026-09-08-214859-a-nonnilpotent-linear-form-excludes-bicompact-augmentation-labels.md).

The obstruction is a single module K=(0,3,1), with e=0 and xyz the
coordinate projections. For every open U with Hom(B,U)=Ext^1(B,U)=0,
duality gives a canonical graded S^op-module Q_U, and openness forces
all its degree-one endomorphisms to be nilpotent. A nonnilpotent linear
form of S rules out free summands, so Q_U is generated in degree zero
and has no degree-zero map to S^op. Hence Hom(K,U)=0. For a lower
label D other than B, the open quotient D/G(D) on vertices 2,3 is
preinjective, using Hom(D,B)=0, and therefore Hom(D,K)=0. The same
vanishing holds for B. Canonical generation and cogeneration force
K into both halves of the pair.

The proof applies to every connected quadratic algebra with at least
one nonnilpotent degree-one element; the field is any algebraically
closed field. It does not depend on Sklyanin regularity or a classification
of C-modules. Earlier dimension and generation restrictions on a
hypothetical completion are subsumed and have left the claim catalog.
The independent open-module, graded-tail, and point-family statements
remain as Claims 108--114. In particular M_n gives actual open modules
in the Hom--Ext perpendicular; the contradiction uses both canonical
boundaries, rather than their nonexistence as individual modules.

The four global targets are still open. Claim 115 now closes the whole
infinite homogeneous construction retaining its augmentation brick.
Other labels and encodings outside the theorem's hypotheses remain
available. For a positive Asai argument, the remaining issue is whether
the open canonical
wide categories now supplied by Claim 99 must have finite generators.
Claim 107 shows that open membership by itself is insufficient. Asai's
assertion for all bicompact classes of the Sklyanin A also remains unproved.

The 14-dimensional quadratic example of Claim 100 is also fully closed
for bicompact completions retaining B. In k<x,y>/(x^2,y^2), the element
x+y is nonnilpotent, so Claim 115 applies without a further argument
about the additional labels. The earlier three repair tests are subsumed.

Claim 116's cubic replacement is
S=k<x,y>/(x^3,y^3,x^2 y+x y x+y x^2,x y^2+y x y+y^2 x).
Every linear form cubes to zero but (xy)^n is nonzero for every n.
The four-degree encoding of S[e] has dimension 38, and its augmentation
brick B=(1,1,1,1) is open with two self-extension directions and no
approximation property for Filt(B). Only augmentation-nilpotent
S-modules belong to Filt(B); not every finite-dimensional S-module does.
This example is now fully closed for bicompact completions retaining B,
on either canonical boundary. Scaling its displayed three-dimensional
S-representation gives a family M_t with M_0=B^3 and both Hom directions
between B and M_t zero for t!=0. Hence Filt(B) fails openness at B^3.
See [the full exclusion and general theorem](2026-09-08-230439-canonical-wide-loci-are-open-and-the-cubic-completion-is-excluded.md).

The new general result is that Filt(S) has open membership in every
dimension for every subset S of either canonical semibrick of a
bicompact pair. Near an S-filtered object, openness of T or F and
finite Hom detection provide a map involving one of the finitely many
simples. Proper projection of the nonmonic-map and bad-cokernel loci
then proves openness by induction on ambient dimension. This is
stronger than openness of the individual labels but still does not
prove finite generation of their extension categories.

The earlier two cubic controller tests are subsumed as completion
exclusions. Claim 117 retains the independent statement that
Hom(D direct-sum J,U)=Ext^1(D direct-sum J,U)=0 forces Ext^2(B,U)=0
and (dim U_2,dim U_3,dim U_4)=s(31,16,6), by exact coefficient maps
for sx+ty. Claim 115 excludes every infinite homogeneous augmentation
candidate. A positive argument still needs to turn these obstructions
into a theorem
about arbitrary canonical wide categories, or address the mixed
branching case after their functorial finiteness is established.

Claim 118 resolves the first issue for complete models finite over a
commutative complete Noetherian local central ring with residue k.
Such a model of a canonical wide category is finite-dimensional, so
the category is functorially finite. Every infinite quotient of this
kind is also excluded from an arbitrary complete model. The
[proof](2026-09-08-234848-central-finiteness-forces-finite-canonical-wide-categories.md)
constructs a finite free formal family through a direct sum of simples;
its generic member has no Hom in either direction with any simple.
The [exact basic model exists](2026-09-09-005250-canonical-length-parts-have-complete-algebra-models.md)
for every finite semibrick category and every finite-length canonical heart
part. Gabriel--Simson realization supplies a pseudocompact model; finite
Ext^1 makes its radical algebraically finitely generated and its topology
radical-adic, with finite radical quotients. Its basic topological algebra
is determined by the category. A separately selected versal deformation
hull still requires identification with this actual model.
The [derived extension](2026-09-09-000718-central-finiteness-controls-the-whole-bicompact-heart.md)
applies to the whole finite-length part L of the HRS heart. An exact
complete model of L finite over such a central ring is finite-dimensional;
then L has a finite generator, the entire heart is length, and the
bicompact class is functorially finite. Infinite quotients of the same
kind are also excluded. The derived limit has finite k[[t]]-cohomology;
its generic cohomology satisfies the two torsion-pair Hom tests, while
every Hom from a heart simple vanishes. Finite-data descent contradicts
canonical simple occurrence. The proof does not identify intrinsic
and ambient higher Ext groups.
Complete monomial models are also finite. Claim 119 gives finite
topological presentation of every finite semibrick model: minimal
relations are dual to intrinsic Ext^2, which injects into ambient
degree-two Hom. Thus a monomial model has only finitely many minimal
forbidden paths. A periodic admissible path in an infinite such model
would give an infinite matrix-order quotient over k[[t]], excluded by
the theorem. See the
[relation-space proof](2026-09-09-011233-ambient-second-extensions-bound-complete-model-relations.md).
This covers the whole heart under that model hypothesis, including
mixed extensions. It does not assert the same hypothesis from a
monomial presentation of the ambient algebra A.
For arbitrary monomial quotients the finite-list assumption remains:
inflation need not have an extension-closed image, so its Ext^2 is not
bounded by the same ambient comparison.
The [PI criterion](2026-09-09-004110-polynomial-identities-force-finite-canonical-models.md)
now excludes every infinite continuous PI quotient, without Noetherianity.
For an infinite complete algebra, a maximal closed ideal with infinite
quotient gives a prime quotient whose nonzero closed ideals have finite
codimension. A nonzero central radical element makes this quotient finite
over k[[t]]; Rowen supplies such an element in the PI case. Thus an infinite
canonical model must admit such a prime quotient with center k and no
polynomial identity. No PI property of arbitrary canonical models is proved.
The same exclusion now holds for the complete model of any finite-simple
ordinary wide category containing both D and U, without requiring its
simples to be canonical or its membership loci to be open. For W_L, Claim
120 excludes the case where all finite radical quotients are tame.
The remaining step is to exclude the resulting wild prime quotients, or
force an infinite quotient finite over a central ring by another argument.
Mixed branching
is controlled under
the whole-model hypothesis, while the two finite boundary categories
alone still leave Claim 93's mixed-cycle issue.

Claim 101 resolves this local step when dim Ext^1(B,B)<=1: openness
and the uniserial classification give finitely many indecomposables in
Filt(B), with lengths bounded by nilpotence in the local representation
scheme. Such labels allow bicompact cover transfer by Claim 92. Whether
bicompactness forces Filt(B) functorially finite when the label has at
least two self-extension directions remains unresolved.

Claim 102 controls all uniserial blocks of heart simples, including
mixed cycles: any subset whose Ext^1 matrix has every row and column
sum at most one has a finite extension category. One rigid cover move
contracts an unbounded cycle to a smaller uniserial semibrick in another
bicompact heart. Induction reaches Claim 101's one-simple obstruction.
When the condition holds separately in every strongly connected component,
Claim 93 glues their finite projective generators and forces T to be
functorially finite. A bicompact counterexample must therefore have
internal incoming or outgoing Ext^1 total multiplicity at least two
in a strongly connected component. The outstanding case is branching
or parallel directions within cycles; arrows between finite components
alone cannot supply the failure.

Claim 104 tests the direct extension to branching and closes it at the
abstract-category level. The nilpotent two-vertex preprojective category
has no finite generator, but removing a rigid simple by a universal-
extension tilt leaves a single rigid simple with finite extension
category. Thus finiteness of the removed and remaining blocks does not
support an induction by itself. A next positive argument must use the
ambient finite-dimensional algebra or retain the interaction with the
crossed simple; this example is not a finite-algebra Asai counterexample.
Claim 105 identifies an additional ambient requirement. Even a full
semisimple bicompact heart can have zero intrinsic Ext^2 and an
arbitrarily large ambient degree-two Hom space. Those directions become
Ext^1 after crossing a simple. The intrinsic comparison is injective,
but surjectivity cannot be presumed. A preprojective or other model of
the finite-length part therefore needs its ambient higher-Hom data
before it can predict subsequent cover moves.
Claim 106 supplies a concrete two-simple test: cross a smaller label
when its homogeneous category is functorially finite. If its approximation
has filtration length a and the two module dimensions are s<l, the
new total is s+|l-a s|. This decreases for 0<a s<2l; a=0 reaches an
extreme heart. Rigid labels with cross-Hom dimension at most two force
termination. A surviving non-ff state must encounter a non-finite
homogeneous category or a large coefficient; no invariance of the
small-coefficient regime is assumed. This distinguishes the ambient
two-simple problem from the abstract branching example without settling
the general case.
The [minimum-support refinement](2026-09-08-125758-sincere-minima-and-large-exchange-coefficients.md)
forces both labels sincere at a minimum when both homogeneous categories
are finite. The same note realizes arbitrarily large coefficients with
cross-Hom dimension one in functorially finite pairs that descend to 0.
An unweighted coefficient cutoff is therefore not a counterexample
test; the ratio a s/l and its preservation are the relevant quantities.

Claim 98 supplies a bounded-generator parameter space for a direct Asai
hunt. For fixed A,m,n, uniform finite bounds detect a nonzero common
orthogonal and an equal-dimension numerical overlap. The bicompact and
counterexample loci are locally closed; only finitely many bicompact
torsion classes occur. Fixed-algebra counterexamples specialize across
arbitrary algebraically closed extensions. The bounds are not effective,
so a computational hunt needs a proved cutoff or a structural emptiness
certificate rather than apparent stabilization of finite searches.

Claim 96 proves equivalence of the all-wide-ff condition with left
finiteness of every semibrick and with right finiteness of every semibrick.
It also proves Asai's bicompact assertion under this global hypothesis.
Claim 95 supplies the wide category W_L from the finite-length heart part;
a reflection cone now forces W_L=mod A whenever it is functorially finite
and every nonzero heart object has a simple quotient or simple subobject.
No higher-Ext comparison or universal-localization theorem is needed.

The remaining step is to derive brick finiteness from left finiteness of
every semibrick. This is stated as an open conjecture in Asai's
*Mutations of simple-minded collections revisited*, arXiv:2606.15537v1,
source lines 2014–2028. Neither the equivalence nor the conditional Asai
result resolves one of the four full targets.

Claim 97 excludes a lattice-only finish from these properties. An explicit
infinite complete semidistributive lattice has coinciding compact and
cocompact elements, canonical representation sizes at most two, and a
connected 2-regular cover graph on its compact elements. Its omitted
limit has no covers. The next step must use module structure to force
additional bricks or a non-functorially-finite wide category at such a
limit; connectivity and compact cover transfer alone are insufficient.

Claim 90 proves that every existing minimal approximation of an upper
canonical label into a Serre subcategory of alpha(T) is monic or epic,
with a brick cone up to shift. The all-wide-ff hypothesis supplies these
module approximations. The proof uses proper quotients of upper labels
and closure of alpha(T) under subobjects lying in T.

Claim 92 now proves preservation of bicompactness across a cover whenever
the crossing brick B has Filt(B) functorially finite. Universal extensions
construct the new heart simples and preserve both simple subobjects and
simple quotients. Under the global all-wide-ff hypothesis this applies to
every finite cover path. Finite reachability and termination remain open;
the published finite-lattice termination theorem cannot be imported because
its tau-tilting-finiteness hypothesis is the desired conclusion.

The heart proof also supplies largest subobjects and quotients in each
finite homogeneous Serre category. Turning this into a finite-length
argument still requires control of mixed extensions or a terminating
choice of crossings; finite simple lists alone are insufficient evidence.

Claim 93 narrows the mixed-extension issue. If both canonical wide
categories are functorially finite, absence of a directed cycle crossing
between D[-1] and U in the heart's Ext^1 graph forces the whole heart
to be length. Universal extensions construct projective generators for
successive Serre blocks, and a finite trace exhausts every heart object.
Thus a bicompact counterexample with these two canonical wide categories
functorially finite needs a mixed cycle on its boundary, involving both
Hom_A(U,D) and Ext^2_A(D,U). A mixed two-cycle already occurs in a
length heart for the Dynkin A_3 preprojective algebra, as checked in the
same note. The remaining discriminator is failure of a finite projective
generator for a mixed component, not the existence of a graph cycle alone.

Claim 94 rules out transporting the all-wide-ff hypothesis to a tilted
heart. An 11-dimensional representation-finite radical-square-zero algebra
has a single semisimple HRS tilt whose heart contains a three-arrow
Kronecker Serre subcategory. The heart is the explicit 14-dimensional algebra of the strengthened
Claim 94 and is derived equivalent to A by a faithful classical cotilting
module. Thus faithfulness and a classical tilting equivalence after
duality do not repair transport of the all-wide-ff hypothesis. Mixed
heart semibricks still need an ordinary-module realization argument. Claim 95 supplies an ordinary wide category for the full
finite-length part, but does not identify its ambient derived category
with the bounded derived category of its finite module model.

#### Evidence boundary

The implication Demonet => Enomoto is proved in Asai's source independently
of his bicompactness conjecture. Enomoto => Angeleri Hügel–Sentieri follows
because an infinite semibrick has a wide extension closure without a finite
generator. Claim 96 proves Asai's assertion under the all-wide-ff hypothesis; it
does not prove Asai's conjecture for arbitrary algebras.

Inherited agent claims require an audit proportional to their use. Source
versions and the withdrawn Nasr-Isfahani v1 claim must remain distinguished.

#### Closed localization test

The [common-support reduction](2026-09-23-000407-common-support-and-the-weyl-boundary-pool.md)
shows that any Asai counterexample for the Weyl encoding needs both finite
generators sincere, since every proper vertex quotient is hereditary.
The exact 20-brick pool in that note is closed as a counterexample search.
Every possible canonical pair in the pool has a finite common-orthogonal
witness, a proper common-support quotient, or a numerical separator.
This does not classify all bicompact classes of the algebra. A further
search must introduce canonical labels outside that pool and retain
sincerity of both total generators.

Claim 103 excludes every finite strengthening of the standard Weyl
injectivity condition that retains its fraction-division-ring module G,
in characteristic zero. For finite M with Hom(M,G)=0, all but finitely
many polynomial flags X_lambda remain in M^perp: induction to the Weyl
algebra gives a finitely generated torsion module, hence one of finite
length. Any finite N with injective e-arrows receives maps from only
finitely many flags. Thus T(M_0) contained in T(M), together with
Hom(M,G)=0, excludes cocompactness. See
[the theorem](2026-09-09-023312-finite-strengthenings-of-weyl-injectivity.md).
A candidate retaining G must allow a noninjective e-arrow in its finite
right controller. The original fixed-left exclusion works over every
infinite field, in every characteristic.
The fixed polynomial family cannot test arbitrary noninjective controllers:
the open, rigid Kronecker source projective supported on vertices 1,2
receives maps from every X_lambda, although Hom(G(V),N)=0 for every
Weyl module V. A broader exclusion needs different finite test modules;
openness alone does not repair this Hom bound.
Any continuation must change the left injectivity class, not merely
the chosen right controller.

The earlier [matched-presentation obstruction](2026-09-08-083522-weyl-localization-controller-obstruction.md)
also remains in force: controllers from a single two-term projective
presentation make M tau-rigid whenever Hom(M,N)=0. A different encoding
remains an option, with no certified candidate yet.

