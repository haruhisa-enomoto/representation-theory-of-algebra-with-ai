# Campaign: cover-free proof of the magnitude conjecture

> Claim numbers below refer to the catalog before 2026-10-07;
> [the curation note](notes/2026-10-07-075347-claim-catalog-curation.md) maps
> them to current entries. Most cited route claims are no longer catalog
> entries and are preserved verbatim there.

Status: paused by owner (2026-09-05)
Approved: 2026-08-29
Revised and owner-approved: 2026-08-31T07:33:52+09:00

The owner resumed fresh exploration on 2026-09-05, without prescribing the
historical leaf-routing strategy below, then explicitly paused the campaign
and requested cleanup. The latest state is the
[interrupted investigation handoff](notes/2026-09-05-094220-partial-splitting-paused-handoff.md).
The route map below is historical and does not authorize continued work.

## Exact target

Produce an agent-generated, cover-free proof of Børve--Horiatakis--Kalck
Conjecture A.  Let `Lambda=kQ/I` be a representation-finite bound path algebra
over an algebraically closed field, and let `n` be its rank.  Prove

```text
chi(Lambda-mod) >= n,
```

with equality if and only if `Lambda` is special biserial.  Magnitude and the
module-side conventions are those fixed in the source paper and this thread.

Existing cover-free lemmas may be reused after audit, but the complete
dependency chain for the general case and equality characterization must be
independent of covering theory.

## Scope and exclusions

The campaign remains inside this thread.  Permitted resources include finite
Auslander--Reiten and tau-category methods, direct homological algebra,
rejective subcategories, quotient and recollement methods, finite intrinsic
combinatorics, source-checked literature, and focused diagnostic
computations.

The following are excluded as load-bearing proof steps:

- universal, mesh, Galois, or degree coverings;
- finite quotients of an infinite cover, residual-finiteness separation, and
  covering averages;
- lifting or pushdown arguments;
- standard-form replacement when its justification or equality transfer
  depends on covering; and
- a reformulation that reproduces covering separation or averaging under
  different terminology.

The standing exclusion of finite-hammock theory and von Höhne's theorem as
load-bearing dependencies remains in force unless the owner relaxes it.  The
existing covering proof may guide discovery and consistency checks, but it
may not close a gap in the new argument.

Literature discovery and ordinary scratch work are authorized.  Computation
is diagnostic unless a proof extends it to full scope.  Manuscript editing and
Lean formalization are outside this campaign unless separately authorized.

Intrinsic finite path decompositions, factorization orders, Hall arguments,
and minimal-counterexample constructions in the original Auslander--Reiten
quiver are permitted.  They cease to be admissible if they require separating
repeated vertices in an unfolded category and then transferring the result by
lifting, pushdown, orbit averaging, or an equivalent covering operation.

## Campaign control

The campaign has no automatic elapsed-time, wall-clock, or compute-time hard
stop.  The owner may pause, park, resume, redirect, or end it through ordinary
conversation.  Agents must not infer a pause or park merely from the duration
of the investigation.

Continue while a concrete in-scope next step has worthwhile expected value.
When evidence suggests diminishing returns, return to the owner with the exact
state and a recommendation; do not park the campaign automatically.  A return
for owner judgment is a campaign checkpoint, not a change of status.

The active work is deliberately narrow.  The accumulated charge, Hall,
degree, path, and block constructions below are instruments for the strict
terminal leaf-routing theorem and the later equality transfer, not independent
branches to pursue indefinitely.  A new route is justified only if it has a
concrete mechanism capable of closing one of those bottlenecks.

## Current campaign focus

### 1. Terminal inequality

Claim 80 gives the preferred direct target.  After choosing an injective
escape forest, its paths ending at canonical one-mesh occurrences split into
`u` monic-anchor paths and `u` epic-anchor paths.  For a demand set `T`, let
`N_m(T),N_e(T)` be its neighborhoods in the two classes, using every
occurrence of each complete finite arrow orbit and all ports of each
three-mesh.  The joint strict leaf-routing theorem is

```text
|N_m(T)|+|N_e(T)| >= 2|T|+2     if T contains a three-mesh,       (SLR)
|N_m(T)|+|N_e(T)| >= 2|T|       otherwise.
```

Equivalently, two copies of every demand and two extra copies of a chosen
three-mesh match into the `2u` paths.  This gives `u>=f+t+1` and hence strict
terminal surplus directly.  The exact 748-state diagnostic has no failure.
The active proof target is the displayed joint cut inequality: it retains
Claim 77's two complementary escape defects and the two boundary ends of each
finite orbit together.  Complete finite-orbit support is load-bearing; the
endpoint-only replacement is false.

Claim 82's polarized condition `(PLR)` remains a sharper sufficient theorem:
match one copy of every demand plus one reserve mesh into either the `u`
monic or `u` epic paths.  It passes the exact corpus, but Claim 84 gives an
abstract three-demand system satisfying base Hall and `(SLR)` while failing
`(PLR)` on both sides.  Thus `(PLR)` requires an additional crossed-tight-
closure exclusion and is not the preferred route.

Claims 67 and 71 retain a stronger fallback.  For a union `U` of hook-cut
blocks, with `u,b,f,t` denoting met one-meshes, crossing mixed two-meshes,
finite arrow orbits, and met three-meshes,

```text
curvature(U)=u(U)+b(U)-f(U)-t(U).
```

The former pair `(BR)+(BL)` would prove strict Hall for all relevant orbit
subsets, but it is no longer a prerequisite for the full terminal total.  The
no-second-fork, degree-ranked exceptional-core, fixed-charge, Butler--Ringel,
opposed-port, and alternating-Hall mechanisms remain available only insofar
as they prove `(SLR)` or this stronger fallback.

Claim 72 is a local input for `(SLR)`: every monochromatic critical
port is the extremum opposite its canonical one-middle anchor in the complete
fixed-charge factor order, and no fixed charge supports two such ports.  The
next step is to combine this charge privacy with the complete finite-orbit
support in a minimal deficient leaf-routing set.  Do not replace this by the
false assertion that the critical port and anchor must be joined through
two-middle mesh smoothings or that literal orbit endpoints carry all support.

Claim 73 controls the intervening order covers: each is a genuine two-middle
smoothing unless its nearer occurrence is at a three-middle mesh or the AR
boundary.  The active task is therefore a global augmenting-path capacity
lemma on this recorded skeleton, not another local connectivity conjecture.

Claim 74 resolves the three-middle alternative locally: every nonlocal
continuation switches colour through the canonical mixed bridge, and a
monochromatic mesh admits no such escape.  The remaining proof target is to
exclude a deficient closed network assembled from these allowed switches.

The former preferred rank was the open depth-transfer lemma recorded after
Claim 74.  Claim 75 proves that every nonlocal three-mesh continuation has two
complementary mixed-bridge escapes and that their image subfunctors jointly
generate the radical of the occurrence waist.  The stronger single-bridge
waist-cut balance, individual escape bounds, and their sum are refuted by
exact Dynkin examples; do not use them.  Claim 78 now bypasses depth transfer
for the required acyclicity by retaining both branches in one defect-excess
rank.

Claim 76 gives the current intrinsic interface for that target.  A bridge cut
embeds its fixed-kernel occurrences exactly as cyclic waists of the bridge
defect.  At the three-mesh, Iyama's first essential ladder step keeps the two
complementary components together, and its radical modulo their intersection
is the direct sum of the two escape defects.  This supplies lower bounds from
escape depth but no upper bound from departing depth.  The older depth route
would still have to prove that two excessive clean escape ladders cannot
coexist; Claim 78's rank and Claim 80's path forests make that strengthening
unnecessary for the current Hall/min-cut target.

Claim 77 packages the two bridges as coordinate pushouts of one fork
extension, with defect-length jump equal to one simple top plus both escape
defects plus the intersection excess.  Claim 78 defines
`g=D-depth-1`; Auslander's defect formula makes `D` the same numeric length
on the covariant and contravariant sides.  The rank is constant on every
ordinary two-middle move and strictly decreases on every farther-to-escape
colour switch.  Thus the directed alternating occurrence graph is acyclic.
Claim 79 selects one distinct escape strip for every nonlocal cover and turns
the internal transition graph into a directed path forest.  Claim 80
two-colours the escape graph and obtains both complementary path forests.
Its strict leaf-routing graph gives two copies of every complete finite orbit
and every three-mesh, plus two reserve copies of one chosen three-mesh, and
routes them to the `2u` paths ending at canonical one-mesh occurrences.  A
saturating matching proves strict terminal surplus directly.  The exact
748-state diagnostic has no full-support, leaf-path, or reserve failure for
any reserve-mesh choice.

Claim 81 rules out the stronger pointwise-separation shortcut.  Even after
all component flips of the proper escape two-colouring, 22 exact-corpus
states have a finite orbit with repeated complementary path pairs; fourteen
have no nonlocal cover and hence no colour choice.  Both forests nevertheless
pass `(SLR)`.  Do not spend further work making the pair label injective or
refining it by the defect rank.  The admissible next object is a minimal
deficient demand--leaf closure or alternating augmentation in which repeated
visits are counted collectively.

Claim 82 partitions the `2u` leaf paths of one forest by the polarity of
their canonical anchor.  Each part has size `u`.  Matching one copy of every
finite-orbit and three-mesh demand plus one extra mesh into either part is
already sufficient.  The full exact corpus has base Hall on both sides and
no mesh whose extra copy fails on both sides, but eleven one-sided failures
show that one cannot choose a universal successful polarity.  A failed extra
matching produces a tight alternating closure through that mesh.  The
preferred proof task is to establish base Hall and show that monic and epic
tight closures cannot coexist through one mesh; Claim 78 should contradict
the resulting paired switch network once the finite-orbit hook resets are
controlled.

Claim 83 gives the exact min-cut normal form.  A minimal base failure is
cyclic or a demand tree with degree-two resource vertices.  A minimal tight
closure through the reserve mesh is cyclic or a rooted tree with one
mesh-private resource leaf.  Work should now target these two forms: cancel
complete finite-orbit rank resets around a cyclic closure, and prove
opposite-polarity boundary slack for a rooted closure.  In the exact corpus
all non-singleton one-sided tight closures are cyclic, while the only rooted
closures are singleton meshes.

Claim 84 shows that crossed polarized tight closures are not excluded by
abstract matching theory, even assuming `(SLR)`.  Moreover, the actual cyclic
closures balance their strict pathwise `g`-drop by a reset at a finite-orbit
or mesh jump.  Do not try to close the theorem by bare one-colour cycle
descent.  For the same tight set the opposite polarity has slack two or
three, supporting the joint cut.  The next step is to express the sum of the
two neighborhood slacks as boundary flux and cancel complete-orbit resets
between the complementary forests.

The preferred open terminal theorem is therefore joint strict leaf routing
`(SLR)`.  It bypasses `(BR)` for the full terminal total; `(PLR)` is an
optional stronger distribution route and `(BR)+(BL)` a stronger subset
fallback.  The remaining obstruction is the global min-cut created by
complete finite arrow orbits.  Claim 78 controls switch direction, while the
joint proof must show that hook resets cancel across the two escape branches.

Another equivalent curvature, matching, charge, or compensation formula is
not by itself progress.  Further computation must test a stated universal
lemma or search for its counterexample; enlarging the existing exact corpus
without a discriminating theorem is not an active target.

### 2. Equality through rejection

Strict terminal balance would make terminal equality imply that there is no
three-middle mesh.  The remaining equality problem is to transport the
resulting two-sided `beta<=2` bound backward through the
Drozd--Kirichenko rejection chain without coverings.

Prioritize the terminal inequality.  Substantial independent equality work
is justified only after `(BR)` and `(BL)` close, or when an exact rejection
lemma arises directly from the inequality mechanism.  The admissible
recognition chain remains the cover-free Auslander--Reiten
uniserial-functor implication, followed by the direct
representation-finite distributive-biserial argument and elementary
special-biserial/string theory.

## Supporting route map

The following detailed map records the mechanisms and obstructions leading to
the present focus.  It is supporting state, not a queue and not a license to
reopen a refuted or demoted route without new leverage.

### Terminal route details

Iterated Drozd--Kirichenko rejection preserves magnitude and rank and reaches
a terminal algebra with no nonsimple projective--injective indecomposables.
Krause's theorem then leaves only one-, two-, and three-middle meshes.  At a
three-middle mesh `X`, let `p_X` and `q_X` be the upper- and lower-side monic
arm counts used in the active-state notes.  The exact terminal surplus is

```text
chi(Lambda-mod)-rank(Lambda)
  =sum_X(q_X-p_X-1).
```

The opposed-port path decomposition gives `q_X-p_X` unmatched ends at every
nonmonochromatic three-mesh and none at a monochromatic type `00` or `33`
mesh.  The primary theorem target is therefore the finite intrinsic
distinct-exit statement

```text
number of monochromatic three-meshes
  <=sum_(X nonmonochromatic)(q_X-p_X-1).
```

Equivalently, inject every monochromatic three-mesh into the extra unmatched
path ends beyond the first end at each nonmonochromatic mesh.  Claim 59 gives
a sharper sufficient Hall target for the alternating-component graph:

```text
each open component meets at most one distinct 33 and one distinct 00;
the unique neighbor of every degree-one demand is private.
```

The opposed colour paths lift sectionally in the original finite AR quiver,
and their local matchings can be coordinated so that ordinary unmatched
three-mesh switches are sectional as well.  The remaining proof must control
the same-index hook turns at one-mesh sources and along finite arrow-orbit
boundaries.  These two separation statements exclude the exact deficient
demand--resource tree.

The first separation statement has a sharper candidate form.  Route the
three monic trajectories created at every type `33` mesh so that each is
absorbed at its first later three-mesh or reaches the projective boundary;
dually route the type `00` trajectories to the injective boundary.  In the
exact 749-state diagnostic, a marked `33` path has no other matched
three-mesh and ends only at the projective boundary or type `(0,2)`; the
dual endpoints are the injective boundary and type `(1,3)`.  Proving this
token-absorption statement would settle same-colour uniqueness on individual
colour paths.  It does not settle same-colour uniqueness after the paths are
stitched through one-middle and boundary hooks.
Cycle exclusion, an uncoloured crown, or componentwise positivity is not by
itself sufficient.

Claim 60 localizes the individual-path statement further.  At type `33`,
every incoming cokernel charge is nonsimple and therefore has a canonical
one-mesh anchor; dually at type `00`.  It is enough to prove that each marked
occurrence and its anchor lie in the same fixed-charge component of
two-middle smoothings.  This **anchor-incidence lemma** holds for all
`519+546` marked occurrences in the exact diagnostic and would exclude two
same-colour marks on one colour path.  Do not strengthen it to global
fixed-charge connectedness: exact charge labels split into as many as three
two-mesh components.  After anchor incidence, same-index source/boundary hook
stitching and degree-one privacy remain separate obligations.

Claim 61 gives the matching-independent outgoing-side target.  A non-anchor
fixed-cokernel monic component is a strip of bicartesian two-middle meshes
from an upper three-mesh port to a lower three-mesh port or the projective
boundary.  Prove that every finite endpoint has `p=0`; dually, prove that a
finite non-anchor fixed-kernel epic endpoint has `q=3`.  This
**no-second-fork lemma** also proves individual-path same-colour uniqueness.
It holds in the exact 749-state census, including the critical endpoint
profiles `513` boundary plus `6` type `(0,2)` after `33`, and `540` boundary
plus `6` type `(1,3)` after `00`.  Brenner's intrinsic fork propagation is
admissible along the strip, but ABPRS condition `(A)` is not: monicity of a
translated endpoint arrow must be proved rather than assumed.  The live
local task is to turn two endpoint forks into an actual sectional bypass or
finite-degree contradiction in the original AR quiver.

The direct translation-polarity shortcut is closed.  Brenner's local switch
theorem applies after a translated irreducible changes polarity, but neither
polarity preservation nor polarity reversal is universal.  In the exact
749-state diagnostic the critical type-`33` and type-`00` source components
are internally phase-homogeneous, yet both possible phases occur at their
finite endpoints and charge simplicity does not distinguish them.  Do not
introduce a translated component phase as a replacement target.  A further
no-second-fork attack must control the projective/injective correction and
produce an endpoint factorization, sectional bypass, or finite-degree
contradiction; otherwise pivot to orienting the minimal alternating Hall core
directly.

Claims 62--63 give the matching-aware replacement.  Exactness forbids an
upper monomorphism and a lower epimorphism at distinct summand indices, so
the aligned type `(1,2)` exception in the abstract matching problem is not
realizable.  Every specified monic or epic trajectory can therefore
terminate at its actual port of any nonmonochromatic three-mesh.  At positive
reserve `q-p>=2`, one prescribed endpoint of each colour can simultaneously
be kept extra while a further distinct-index pair supplies the ordinary
mono--epi stitch.

The primary local-to-global target is now to exclude a minimal deficient
alternating Hall tree coupled through reserve-zero ordinary stitches and the
same-index source and finite-orbit boundary hooks.  Every ordinary stitch has
a canonical nonsplit mixed bridge

```text
0 -> upper epic kernel -> third middle summand -> lower monic cokernel -> 0.
```

Its maps factor through the almost-split endpoints and are not irreducible,
so this bridge must be used homologically rather than replaced by an
unjustified AR-quiver shortcut.  Several same-colour requests for one local
capacity and global hook stitching remain open; one-port and one-per-colour
absorption alone do not settle Hall.

Claim 64 packages all local data into an exact network.  The matchings can be
coordinated so that the three middle summands at each three-mesh partition
into same-colour passage tokens, the ordinary bridge token, and exactly
`q-p-1` reserve tokens.  Summing the local short exact sequences gives the
global `K_0` state sum recorded there.  The unweighted inequality does not
follow merely by applying length, because constant weight one on
indecomposables is not additive.

Claim 66 also fixes the scope of the Auslander-regular alternative.  For the
classical Auslander algebra and the sum `S` of its simples, the target is
exactly `dim Ext^1(S,S)<=2 dim Ext^2(S,S)`.  A right diagonal
Auslander-regular commutative-diamond example has dimensions `(4,1)`, so this
bound cannot be deduced from Auslander-regularity, diagonality, the grade
permutation, endpoint multiplicity one, or Coxeter--Bruhat triangularity.
Any renewed Auslander-algebra attack must use the extra classical condition
`domdim>=2` to control the first Ext layer; merely translating the Hall
problem into the Koszul dual is not progress.

Claim 67 is now the primary boundary-permutation-aware formulation.  For an
arrow-translation orbit `O`, let `M(O)` be the meshes it traverses.  Give
every mesh two slots and let every arrow in `O` use both slots of every mesh
in `M(O)`.  Hall is exactly the family of inequalities

```text
sum_(O in T)|O| <= 2 |union_(O in T)M(O)|.
```

Its slack is the local subset-curvature sum

```text
sum_(X met by T)(2-r_X(T)-p_X(T)+q_X(T)).
```

Every term is nonnegative except the `-1` from a fully selected type `00` or
`33` mesh.  The live terminal target is to exclude a connected negative
orbit family.  In a minimal such family, positive-curvature partial meshes
are already exits; the proof should classify the zero-curvature partial
boundary patterns and turn their propagation into a pre-sectional/no-hook
contradiction.  The exact 748-state corpus has no orbit-expanded Hall
failure, while the purely local adjacent-mesh graph fails in 339 states.
The preferred stronger theorem is that every orbit family fully occupying a
three-arm mesh has positive curvature.  This holds at all 4,323 three-meshes
in the exact corpus and would simultaneously prove Hall and strict terminal
surplus when `E_3>0`.

The exact optimizer gives a sharper candidate boundary form.  Its 182 proper
worst closures have 719 partial boundary meshes, all of them mixed two-arm
meshes cut along the unique same-index upper-monic/lower-epic arm; none has a
partial three-arm boundary.  Try to prove that a minimal nonpositive closure
can be chosen with only this boundary type, then use Liu--Brenner degree
propagation through the hook-cut subsystem.  This observed reduction is
finite evidence and is not yet a permitted universal premise.

Claim 68 packages the hook-cut subsystem.  Collapse arrow orbits through
every three-mesh and every nonmixed two-mesh.  For a union `U` of the
resulting branching blocks,

```text
curvature(U)=sum_(C in U)w(C)+2e_in(U).
```

Here `w(C)` is the sum of `q-p-1` over the three-meshes in `C`, and `e_in`
counts inward mixed-hook cuts with mesh multiplicity.  Therefore the live
terminal theorem is the pair:

```text
(BR) reduce a minimal nonpositive orbit family to a block union;
(BP) prove every block containing a three-mesh has positive weight.
```

All 622 exact-corpus blocks are positive.  Their aggregate length and weight
profiles and their actual mesh partitions equal Claim 45's tau-block data in
all 748 states.  Universal identification still requires the no-second-fork
lemma excluding a nonmixed two-mesh strip between separated three-mesh runs;
do not import it from the census.

Claim 69 weakens the remaining local obligation in a useful way.  Liu's
finite degrees strictly rank every distinct-index continuation of a monic or
epic fixed-charge strip.  The only unranked same-index continuations are the
aligned types `(1,3)` and `(0,2)`, and each contributes the positive unit
`q-p-1=1`.  A finite increasing degree chain can still cross several forks,
so this is not the no-second-fork lemma.  The next admissible target is the
weaker **degree-ranked exceptional-core inequality**: after contracting the
ranked continuations in one branching block, charge every type `33` or `00`
defect injectively to an aligned positive unit or a genuine AR-boundary exit.
The bare graph-Euler version is unavailable: in the exact corpus every block
incidence multigraph has first Betti number at least two.  If the charge
argument stalls, apply the cover-free sectional reflection/Coxeter recurrence
to the same ranked core, without its later covering-dependent replication
step.

Do not strengthen this to acyclicity of the raw directed mixed-hook quotient:
Claim 70 gives two exact counterexamples, each a cycle between a positive
branching block and a branching-empty `00`/`22` carrier.  The sharper
admissible target is **mixed-hook carrier isolation**: after suppressing
branching-empty internal blocks, no directed carrier path joins two distinct
blocks containing three-meshes, and every self-return forces an aligned
`(0,2)` or `(1,3)` reserve unit.  This holds in the exact 748-state corpus,
where the reduced graph has no edge between distinct branching blocks and
only the two positive self-returns.  It remains finite evidence.  Proving it
would remove mixed-hook boundary permutation from the interior block problem,
but serial monochromatic defects in one block would still require the
degree-ranked exceptional-core inequality.

The refined empty-carrier census makes this a secondary route.  Empty
carriers incident with hooks need not be paths: they can have four arrow
orbits, six retained nonmixed two-meshes, incidence first Betti number three,
and several parallel entrances and exits.  Only four exact carrier
occurrences have both an entrance and an exit, and none joins distinct
branching blocks, but proving that observation through Brenner's switch
theorem would require full polarity histories because the direct translate
appears after two arrow-translation steps.  Unless the block-internal proof
specifically needs boundary separation, prioritize the degree-ranked
exceptional-core inequality over carrier classification.

Claim 71 gives the preferred numerical form of that block-internal target.
For a union `U` of hook-cut blocks, let `u,b,f,t` count met one-meshes,
crossing mixed two-meshes, finite arrow orbits, and met three-meshes.  Then

```text
curvature(U)=u+b-f-t.
```

For one block, with oriented hook counts,

```text
w=u+h_out-f-t-h_in.
```

All internal two-mesh topology cancels.  Prioritize the resulting
**boundary-leaf inequality**

```text
u(U)+b(U)>=f(U)+t(U)+1
```

for nonempty block unions arising from a minimal obstruction.  The stronger
one-block route is the oriented version.  The injection must retain the
finite-orbit boundary permutation: endpoint-only and residual
Butler--Ringel matchings have exact counterexamples.  Claim 36's finite
orbits, the Butler--Ringel boundary blocks, and Claims 31--33/60's one-mesh
charge anchors are the available intrinsic inputs.

This next argument must retain the finite-orbit boundary permutation.
Ordinary bridges induce nonzero stable maps from the normalized epic label to
the monic label, and source labels agree after normalization, but Claim 65
shows that paired boundary labels can have zero Hom in both directions; a
hereditary `D5` example makes a paired pair orthogonal in every Ext degree.  A
boundary hook also cannot be paired off sourcewise: exact examples have both
paths from one source ending at boundaries and both ending at ordinary
switches.  Thus the live target is a boundary-permutation-aware
exact-network theorem using the actual arrow-orbit intervals to extract an
impossible pre-sectional/no-hook configuration from a deficient Hall tree.

### Equality route details

Strict terminal balance would make terminal equality imply that no
three-middle mesh remains, hence `alpha<=2`.  The admissible recognition route
is Auslander--Reiten's cover-free uniserial-functor implication from this bound
to two-sided biserial projective radicals, followed by the direct
representation-finite distributive-biserial implication to a special-biserial
presentation and the elementary terminal projective--injective reduction to a
string presentation.  Each direction must be source-audited separately; do
not cite a covering-dependent full equivalence as one black box.

For one inverse rejection, write

```text
B=A/soc(U),       P=U/soc(U),
X=rad(U)/soc(U)=rad_B(P).
```

For a surviving left almost-split sequence `epsilon`, let `b(epsilon)` count
its nonprojective `B`-middle occurrences and let `m_P(epsilon)` be the
multiplicity of `P`.  The exact comparison to be used is

```text
beta_L(A)=max(
  number of nonprojective A-summands of X,
  max_epsilon(b(epsilon)+m_P(epsilon))
),
```

together with its right-module dual.  When `B` is biserial, the removed mesh
is harmless; the only possible new obstruction is a surviving mesh containing
the newly projective `P` which has more than two nonprojective middle
occurrences when regarded over `A`.  The secondary theorem target is to prove
that every such left or right obstruction either is impossible from the
projective--injective bridge

```text
rad_B(P)=R/soc_B(R),       R=rad(U) injective over B,
```

or persists or produces another obstruction through the remaining rejection
chain and hence reaches a terminal three-middle mesh.  Terminal strictness
would then exclude it in the equality case.

Track the left and right beta bounds directly.  Do not make Gabriel's
privately attributed comparison of `beta_L` and `beta_R` load-bearing.

## Cover-free classical inputs for equality

The full Skowroński--Waschbüsch representation-finite equivalence is not
to be cited as an undifferentiated black box, because its 1983 short proof of
the difficult converse uses coverings.  The following directions have
cover-free proofs and are admissible after exact source audit:

- Auslander--Reiten's uniserial-functor theorem: two-sided `beta<=2` implies
  biseriality in finite representation type;
- the elementary implication from a representation-finite biserial algebra
  to a special-biserial presentation, using distributivity and the direct
  distributive-biserial lemma; and
- the Gelfand--Ponomarev/string combinatorics of Wald--Waschbüsch and
  Butler--Ringel for the special-biserial and string directions.

Thus the equality campaign need not reprove the classical recognition of
biseriality from `beta<=2`; it must prove the two-sided beta bound through the
rejection chain without importing a covering-dependent converse.

## Resolution standard

The campaign succeeds only with a complete proof at the stated scope whose
load-bearing dependencies have been audited as genuinely cover-free.  It must
prove both the inequality for every algebra in scope and both directions of
the equality characterization.

A directed-only proof, a proof for a subclass, a bounded computation, an
equivalent-strength reformulation, or a reduction to an unresolved
finite-category statement is progress, not completion.  Before completion,
the proof must receive a proof-focused audit of its hypotheses, conventions,
general-case passage, equality case, difficult cyclic and branching examples,
and independence from excluded covering machinery.  A successful proof is
`proved/agent` until owner-checked.

A certified substantive counterexample terminates the mathematical target and
requires immediate correction of the existing `proved/agent` resolution.  It
must include an explicit algebra, verification of representation-finiteness,
exact magnitude data, and a machine-checkable certificate with independent
verification.  It is a refutation, not success at producing the requested
alternative proof.  Finding an existing cover-free proof in the literature is
a target-status correction, not campaign success.

## Working rhythm

Work in bounded mathematical strata, without an overall time limit.  A stratum
should have one explicit target contributing directly to `(BR)`, `(BL)`, or an
exact equality-lifting lemma.  It ends with a proved reusable lemma, a precise
refutation, a discriminating finite test with exact scope, a sharpened
obstruction, or a reasoned checkpoint for the owner.

Use scratch while arguments remain fluid and record only coherent durable
progress.  Do not expand the census, introduce another local scalar phase, or
reopen the generic Auslander-regular route unless a stated lemma would close a
current bottleneck.  Computation tests a universal statement or searches for
its counterexample; it does not substitute for the missing global mechanism.

Repeated equivalent reformulations, repeated finite confirmation, or a route
whose essential step again requires unfolded separation are evidence of
diminishing expected value.  They trigger an owner-facing checkpoint with a
recommendation, not an automatic pause, park, or stop.

## Return conditions

Return to the owner when:

- a complete audited cover-free proof or certified counterexample is obtained;
- an existing exact literature solution is found;
- progress would require relaxing a standing exclusion or changing the field
  or theorem hypotheses;
- manuscript, formalization, new-thread, or broader-program authority becomes
  materially necessary; or
- after sustained investigation, the credible cover-free routes face precise
  obstructions and further work has clearly diminishing expected value.

The last condition is met in particular if every attempted orientation of a
minimal deficient core requires separating its repeated vertices in an
unfolded category and transferring the result back, with no intrinsic
finite-quiver substitute of comparable strength.  In that event, report that
the missing global ancestry is precisely the work performed by covering
theory rather than rebuilding a disguised cover.

An unresolved return states the strongest established result, the exact gap,
the failed approaches that constrain it, and the most plausible next decision.
It does not change the campaign status.  Only the owner decides whether to
continue, redirect, pause, park, or end the campaign; there is no automatic
time-based return or hard stop.
