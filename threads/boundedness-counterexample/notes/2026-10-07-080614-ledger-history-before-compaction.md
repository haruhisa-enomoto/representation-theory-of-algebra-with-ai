# Ledger history preserved during compaction

Date: 2026-10-07T08:06:14+09:00
Agent: claude (refactor helper)
Type: historical handoff; no new mathematical evidence

This note preserves, verbatim, the former 1,617-line ledger of this thread
and its former execution handoff `ACTIVE.md`, both as of commit
`f8b425910`. They were replaced on 2026-10-07 by a compact present-facing
ledger at the owner's request to refactor oversized thread records. The text
below is history, not current authorization. Read [LEDGER.md](../LEDGER.md)
for current owner direction and [CLAIMS.md](../CLAIMS.md) for current
claims. Claim numbers below are the former coordinates; the
[catalog curation note](2026-10-07-080521-claim-catalog-curation.md) maps
them to the current ones.

Main content moved here: the superseded campaign mandates of 2026-07-21,
2026-08-24, 2026-09-05, 2026-09-08 and the 2026-09-13 goal; the chronological
route summaries of the theory map; the per-claim pointer list; and the long
list of route-specific "do not repeat" opportunities. The execution handoff
records that no jobs were running at parking and that the cycle search was
interrupted before its length-ten decision.

## Former LEDGER.md, verbatim

````text
# Thread: counterexample to the boundedness conjecture

Status: parked
Active mode: none; owner pivoted to the universal Tachikawa I proof campaign
Last updated: 2026-09-13T18:56:25+09:00 by /root
Claim catalog: CLAIMS.md
Live execution: ACTIVE.md
Question-list overview (ENO-001): [Enomoto questions](../enomoto-questions/LEDGER.md)
Active state: Boundedness remains unresolved. The proposed matched
wild-framing realization is now excluded by naturality, not merely
unconstructed. Claim 115 gives a first-Ext lower bound of 30 on each
specified lift, for any connecting bimodule. More generally, a
hereditary framing algebra with at most two simples cannot produce
more than two mutually self-orthogonal lifts of equal-class,
Hom-orthogonal, individually self-orthogonal old modules over a
global-dimension-two algebra. The framing classes may differ. Equal
framing classes are excluded in any hereditary rank for two or more
such old modules. See the
[naturality audit](notes/2026-09-13-183406-natural-first-ext-gates-and-hereditary-framing-exclusion.md).
Claim 116's GF(7) Hom/Ext profiles and projective head maps remain
correct, but no choice of their missing coupling can make the lifts
self-orthogonal. Further framing constructions must pass the first-Ext
gate before their higher-Ext dimensions are matched.
Claim 114 independently excludes all indecomposable split
regular two-arrow Kronecker framing of Hom-orthogonal old restrictions
when the final modules have finite pd, with arbitrary regular lengths
and no flatness hypothesis on the bimodule.
The earlier attack
has a general projective-framing obstruction (claim 107): triangular lifts
of finite-pd, pairwise Hom-orthogonal restrictions cannot exceed the total
rank when their other restrictions are projective. Equal-class bricks
over a finite-global-dimension corner require at least one added simple
per lift. The six-module test is not a counterexample. Claim 108 now
proves, over every field for the specified signed presentation, that
each thin module is maximal self-orthogonal: no nonisomorphic module
of any dimension can be adjoined. All balanced self-orthogonal modules
without endpoint-simple summands are powers of these thin modules.
No shift of a module supplies a new presilting partner either. The total
one-sided orthogonals contain no nonzero pretilting objects or shifted
two-term presilting complexes; wider presilting complexes with negative
self-Hom remain unexcluded. Claim 109 gives a graded ordering criterion
for tensor words and closes the ten-complex square-zero source family
for all fields, all middle-arrow multiplicities, all tensor powers and
all relative shifts. That family does contain indecomposable presilting
complexes with arbitrarily negative Euler self-pairing, so negative
Euler form alone is not a presilting obstruction.
Claim 110 supplies a graded Euler criterion that retains internal
degree and makes the constant-term pairing triangular. It closes the
enlargement by both complete Kronecker families of middle-arrow
differentials over A_2, over every field, in every tensor power and with
arbitrary shifts. This works even
though constant rational bilinear forms on projective classes cannot
give the earlier ordering certificate for that enlargement. See the
[graded proof](notes/2026-09-13-160834-graded-euler-ordering-with-middle-arrow-complexes.md)
and [finite certificates](../../results/boundedness-counterexample/middle-arrow-tensor-pool.md).
A new [tree-quiver source](notes/2026-09-13-164911-hereditary-hom-cycles-and-inner-gradings.md)
has a six-step cycle of Hom-nonzero, Ext-zero maps between exceptional
modules. No arrow grading can remove the strict-ordering obstruction,
because every grading of a tree quiver is a vertex regrading.
Claim 111 bounds the thirty-module `d5` pool through tensor length three,
with arbitrary shifts, over GF(2). The two larger square searches were
interrupted after the short-power
proof covered their scopes; they did not finish with solver UNSAT.
The same [note](notes/2026-09-13-171252-short-tensor-bounds-and-a-cyclic-self-orthogonal-family.md)
constructs eight self-orthogonal sixfold tensor modules over every
field whose endomorphism algebra is the radical-square-zero eight-cycle.
Their Euler matrix is singular but their classes are primitive and
independent. Claim 112 excludes dependent classes for every directed
eight-cycle in this six-module source, in arbitrary tensor length.
Larger compatible families and longer cycles remain outside that
certificate. The auxiliary four-factor cycle search was interrupted
without a length-ten decision as work moved to wild framing; its
closed handle is recorded in `ACTIVE.md`.
Claim 113 now closes the fourteen-module `a31` source in every tensor
power and shift, over every field. It uses a strict potential for
internal Hom degrees only on the Hom-nonzero/Ext-zero source pairs.
The [graded Euler proof](notes/2026-09-13-173256-internal-hom-degree-bounds-all-hereditary-tensor-powers.md)
applies to finite-pd graded modules without a linear-resolution
hypothesis. The eight-cycle has determinant 1−z^12 before forgetting
internal degree. The tree-quiver source cannot use this grading
certificate directly; its longer-power frontier remains open.
Framings outside claim 115 and old restrictions with nonzero cross-Hom
remain possible directions; the matched six-module route is closed.

A five-dimensional symmetric
local algebra has a nonscalar finite Euler pairing; tensor products give
unbounded pairing rank and the exact NRS matrices. The prescribed tensor
modules cannot arise from the normalized common-map construction. Every
general realization needs infinite Ext tails in the E-image relation
module or the residual L_1 quotient, plus the actual transgression basis.
The simple-quotient configuration exists, but projective middles and
rad A plus a projective are excluded for arbitrary total-B cokernel.
Every colour composite into U_i must induce large stable Ext images.
Unshifted radical middles with a stable-thick-U remainder are excluded;
first shifted radicals supply the required residues. Every syzygy map to
U_l lands in its radical, with exact all-degree Ext dimensions.
Every finite middle made from positive odd syzygies of the original
radical modules is excluded, with arbitrary maps, multiplicities and
odd-U stabilization. The GSC comparison now extracts a
self-orthogonal direct summand of pd at most two under hereditary
stable endomorphisms, without surjectivity of the canonical action;
the conclusion also holds in global dimension two when the actual
evaluation cokernel has nonzero A-dual. Occurrence remains unproved.

Cross Ext has a fixed A-module splitting into its canonical image
and a semisimple complement, invariant under every own-colour extension
in every degree. Image ranks add exactly, including for tuples.
Over every field, all finite middles built from even syzygies of the
E_i are excluded when each own-colour map is a homogeneous polynomial
in the natural degree-two operators. Degrees, multiplicities, algebra
coefficients and projective stabilization are arbitrary.
The [tensor-probe theorem](notes/2026-09-09-135431-a-tensor-probe-forces-surviving-own-colour-actions.md)
now requires a surviving own canonical action in every colour (claim 103).
It applies over every field, m≥5, to arbitrary finite multiplicities and
mixed syzygy degrees, with all off-colour maps unrestricted. Socle additions
cannot repair own maps annihilating this target. This subsumes the earlier
scalar-quadratic and fixed balanced-construction exclusions.
An actual rank-two network passes every original U_l rank identity in
every degree but fails this new target. The [socle action calculus](notes/2026-09-09-135431-degree-two-socle-actions-and-own-copy-saturation.md)
also explains why extra own-colour socle copies escape the off-colour
rank ceiling (claim 102). The [coefficient-correction theorem](notes/2026-09-09-135855-own-factor-period-corrections-are-excluded.md)
also excludes every (ε+b)L+v correction with b in rad B_i. Arbitrary own
operator tuples remain unresolved. The [new common quotient](notes/2026-09-09-143742-exact-ext-images-for-the-radical-square-common-quotient.md)
Q=R/(rad R)², R=Y^⊗m, has all required infinite Ext tails and exact
augmentation-image formulas (claim 104). Its [odd-middle bound](notes/2026-09-09-143742-odd-syzygy-exclusion-and-colourwise-multiplicity.md)
requires at least eight summands of each colour at m=5, with all maps
arbitrary, even after adding any finite positive odd Q syzygies.
The [quotient-middle theorem](notes/2026-09-09-144909-quotient-syzygies-and-maps-through-the-common-quotient.md) excludes every middle
built only from positive odd Q and U_h syzygies, with arbitrary maps.
For any middle, each colour map must also avoid factoring through add(Q).
The [full epimorphism classification](notes/2026-09-09-144909-deformed-epimorphism-kernels-for-the-enlarged-quotient.md) gives genuine
kernel deformations and their exact resolutions (claim 105); their positive
Ext into every C_h remains zero. A viable construction needs other
extension classes, module types or quotients. The common-arrow maps and
transgression basis remain unconstructed.

## Owner direction

On 2026-09-13, following the naturality audit and status discussion, the
owner stopped counterexample allocation here and selected a proof
campaign on universal Tachikawa I in
[tachikawa-i-proof](../tachikawa-i-proof/LEDGER.md).
Boundedness remains open. Preserve the audit and restricted results;
do not continue its construction hunt under the new Tachikawa mandate.
The previous campaign mandate below is historical, not active authority.

On 2026-09-13 the owner selected universal Boundedness, explicitly asked
to set a goal, and authorized the attack. The active goal is a complete
proof for all finite-dimensional algebras in an explicitly stated field
scope, or a certified algebra A and basic finite module U with
Ext_A^{>0}(U,U)=0 and |U|>|A|. Existing field permissions remain available.
The first direction is an algebraic finite-projective-dimension or
oversized-presilting counterexample construction. This is a search route,
not a restriction of the target. Restricted positive results, finite Ext
tests without an all-degree certificate, and equivalent reformulations
do not complete the goal. Work alone, with no token budget. No manuscript,
new thread, or automatic pivot to another conjecture is authorized.
The dedicated missing-implication search is no longer the active task;
its map remains background. Separate assignments remain in force.
Continue under docs/CAMPAIGN-CONTRACT.md; return on resolution, a genuine
owner dependency, or a precise obstruction with diminishing expected value.
The earlier directions below are historical where they conflict with
this renewed mandate.

After the Periodicity resolution, the owner renewed the classical campaign
for another complete proof or counterexample. The subsequent target change
moved the lead to Tachikawa II, allocation 41, as recorded in the
[union's classical mandate](../homological-implications/CLASSICAL-CAMPAIGN.md).
Boundedness allocation 39 remains unresolved and available under the free
pivot permission. The equivariant and canonical Gorenstein-symmetry
comparisons contribute to that broader classical campaign.
The previous closed construction classes remain
evidence; none is a terminal resolution of Boundedness.

On 2026-09-08 the owner authorized the flexible
[classical resolution campaign](../homological-implications/CLASSICAL-CAMPAIGN.md)
and directed it to begin. The lead selected Boundedness as its first exact
working target, resuming work here under that mandate. Any substantive field
assumption is allowed; free pivots across the classical core remain authorized.
This resumption follows the owner's September 5 pause and cleanup request.
The target remains a full proof or certified counterexample at the classical
mandate's scope; the constructions in this thread currently pursue refutation.

The owner resumed this full-resolution campaign on 2026-08-24 and authorized
the Chang--Tang approach together with any other in-scope construction route.

On 2026-09-05 the owner directed a renewed attack starting with the
two-simple, projective-dimension-two module case, after pivoting from weak
Gorenstein symmetry. The Extension Conjecture remains assigned elsewhere
and is excluded from this session's work.

Find a counterexample to the boundedness conjecture for self-orthogonal
modules.  The intended witness is an Artin algebra `A` and a basic finitely
generated module `U` with more non-isomorphic indecomposable summands than the
rank of `A`.

This is a dedicated counterexample campaign.  It is distinct from the parked
Proj=Inj campaign: `U` need only be self-orthogonal, not Wakamatsu tilting.

### Campaign mandate

- **Exact target.**  Find and certify an Artin algebra `A` and a basic
  finitely generated right `A`-module `U` such that

  ```text
  Ext_A^i(U,U)=0 for every i>0,       |U|>|A|.
  ```

  Here `|U|` is the number of non-isomorphic indecomposable direct summands
  and `|A|` is the number of isomorphism classes of simple right modules.
- **Scope.**  Literature search, scratch theory, and targeted computational
  discovery are authorized.  Finite-dimensional algebras over fields are the
  preferred discovery setting, but the exact conjecture ranges over Artin
  algebras.  There are no owner exclusions inside this target.  The campaign
  does not authorize work on other conjectures or paper editing.
- **Resolution standard.**  Completion requires a mathematical proof or a
  canonical computational counterexample: a concise mathematical note, a
  machine-checkable certificate, and a small verifier.  A finite Ext check is
  discovery evidence only unless a separate argument proves vanishing in all
  positive degrees.
- **Resource and authority limits.**  Use the repository's established
  literature and computation workflows.  Do not create another durable thread
  or broaden the target without owner approval.
- **Coefficient fields.**  The QPA engine supports prime and finite-extension
  fields.  Prime fields remain the computational default.  A proper extension
  `GF(p^r)` may be used when the construction gives a concrete mathematical
  reason, such as a native Galois or exotic-residue mechanism, but not merely
  to repeat a prime-field search over another available coefficient field.
- **Return conditions.**  Return on certified refutation, a need for new owner
  authority or mathematical choice, a precise obstruction after credible
  routes have been pursued, or clearly diminishing expected value.

## Conventions

- Modules are finitely generated right modules, following Enomoto,
  arXiv:2301.13498v2.
- A module is self-orthogonal when all its positive self-Ext groups vanish.
  For `U=U_1 direct-sum ... direct-sum U_m`, this includes every cross group
  `Ext_A^i(U_r,U_s)` for `i>0`.
- Modules are replaced by basic representatives before counting summands.
- A witness to `BC_R(A)` is a fixed-algebra refutation; one witness refutes
  the universal boundedness conjecture `BC_all`.

## Current theory map

Claim 96 supplies an actual escape from the scalar-pairing obstruction.
Over k[x,y]/(xy,x²−y³), every positive cross-Ext of the displayed
source-target pairs vanishes, but the Hom matrix has rank two. Tensor
products give rank 2^r over one-simple symmetric algebras. The
[polarized construction](notes/2026-09-09-052130-even-periodic-pairings-and-nrs-realization-obstructions.md)
realizes the entire NRS second-Ext matrix and its elementary Tor
complement decomposition, over every field. For five colours the old
algebra has dimension 16807, the elementary kernels dimension 324,
the prescribed full second Tor candidates dimension 1296 and targets
dimension 112.
These modules have not been realized by one connecting bimodule.

Claim 97 excludes every common R→M realization of the polarized kernels
and cokernels at m≥5. Its [sharper general obstruction](notes/2026-09-09-055019-polarized-quotients-and-the-common-middle-obstruction.md)
requires, for each stated test module, infinite Ext in the full E-image
relation module P or the residual L_1 cokernel Q. The total-B cokernel F
cannot supply the tails alone. A fibre product realizes the quotient half
with P=0, Q=k and E_i=rad U_i, meeting this necessary condition.
The [common-column Ext bound](notes/2026-09-09-063852-ext-growth-excludes-projective-and-radical-middles.md) now excludes every
projective middle and rad A plus any projective, with arbitrary total
cokernel F. It identifies required coordinate-intersection growth that
cannot be supplied by appending acyclic diagram blocks. At five colours,
a middle built from shifted copies of k and projectives needs at least
55 such copies, and must still realize the required maps.
Claim 98 strengthens this to a condition on every individual colour:
its composite M→E_l→U_l must induce large Ext images and therefore
cannot factor through a projective. At most one M→E_l can split.
The [stable residue proof](notes/2026-09-09-073714-colour-map-ext-images-and-unshifted-middle-obstructions.md)
excludes middles consisting of unshifted E_h plus an object of the
stable thick subcategory generated by the U_i, when the transgression
basis is required. First syzygies of the E_h do have independent residues.
An [explicit frame over C](notes/2026-09-09-073714-shifted-radical-middles-and-the-unrepairable-frame.md)
realizes the omitted kernels and full chain-level Hom basis, but its
wrong cokernels give nonzero mutual Ext in every degree at least five.
Every repair using those coordinate maps is excluded by claim 98.
Claim 99 proves that every map from any minimal syzygy Ω^n E_h to U_l
lands in E_l, and gives exact all-degree Ext dimensions. Thus the
[augmentation kernel](notes/2026-09-09-075724-all-degree-augmentation-vanishing-for-polarized-radicals.md)
does not exclude noncoordinate maps. Actual corrections preserve the
kernel embeddings and full frame formulas. At m≥6, a
[second-order deformation](notes/2026-09-09-080610-exact-colour-ext-complexes-from-second-order-deformations.md)
proves that several extension directions give square-zero, exact Ext
complexes on every original target U_l.
Claim 100 now [excludes every finite positive odd-syzygy middle](notes/2026-09-09-143742-odd-syzygy-exclusion-and-colourwise-multiplicity.md)
of the original E_h, with arbitrary maps, multiplicities and odd-U
stabilization. Every odd own U_i-end annihilates the tensor probe,
so the shared canonical-input bound applies independently of the number
of sources. This also subsumes the earlier diagonal-multiplicity exclusion.
A [square-zero family](notes/2026-09-09-084921-square-zero-colour-maps-and-an-unrepairable-partial-frame.md) still passes every B/Y/Z
Ext-rank test at m≥6 and has the full actual partial frame. The new
target detects why no common repair with its middle exists. These
results subsume the earlier two scalar-family exclusions.
Claim 99 gives a [fixed splitting of cross Ext](notes/2026-09-09-113436-every-own-colour-extension-preserves-the-cross-ext-splitting.md)
preserved by every own-colour extension, in all degrees over every field.
Both diagonal actions determine the exact rank, also for tuples.
Maps between different colours need not have a compatible source-U
lift; every class in their lifting-obstruction space is realizable.
Claim 101 now excludes [all natural even-operator middles](notes/2026-09-09-110957-all-natural-even-operator-middles-are-excluded.md)
over every field. Each colour may use arbitrarily many even syzygies
of different orders, including order zero, with arbitrary algebra
coefficients on homogeneous polynomials in the natural operators.
The operator images, indexed by source degree, are generated in
degree zero. Their exact Hilbert identity violates this constraint
for m≥6; squarefree monomial ranks close m=5. This subsumes the
earlier linear and single-copy central exclusions. Stable cross-colour
maps, other extension classes and other middle types remain outside
the theorem. The simultaneous bimodule remains unconstructed.

The [tensor-probe criterion](notes/2026-09-09-135431-a-tensor-probe-forces-surviving-own-colour-actions.md)
now subsumes the scalar-quadratic and fixed balanced-network exclusions
(claim 103). It permits all off-colour maps, arbitrary finite multiplicities
and mixed degrees. A coefficient-radical/exterior own action cannot be
repaired by these additions, even with extra own socle copies.

The [cross-colour decomposition](notes/2026-09-09-120822-socle-maps-realize-every-cross-colour-lifting-obstruction.md)
strengthens claim 99: every extension has source-factor, socle-factor
and boundary parts. Source and socle parts act only at the matching
self target. All cross-target actions factor through the semisimple
source-LES quotient and kill the canonical image. Pure socle additions
are redundant alongside any nonzero natural own-colour column, which
extends claim 101 even to arbitrary extra sources with such components.
The [new rank-two network](notes/2026-09-09-135431-a-tensor-probe-forces-surviving-own-colour-actions.md)
passes every original U_l rank identity exactly, but the tensor probe
excludes its realization. Distinguished-factor period coefficients and
other middle types remain outside the annihilation criterion.

Claim 95 covers every split local old algebra with radical cube zero,
over every field: χ(K,Y)=dim K·dim Y/dim A for every Ext-finite pair.
The formula extends to arbitrary bounded old complexes, even when their
individual cohomology modules have infinite Ext tails that cancel.
For every triangular algebra Γ=[[H,L],[0,A]], an arbitrary self-orthogonal
semibrick whose H-restrictions have finite pd has size at most |H|+1.
There is no induction or head Hom hypothesis. With the NRS colour heads
its size is at most two; for induced colours, no system of size at least
two is self-orthogonal. The [complete proof](notes/2026-09-09-045218-short-local-euler-pairings-and-arbitrary-triangular-semibricks.md)
uses a syzygy recurrence and irreducible module families, requiring no
self-injectivity or module classification. This includes the quantum
exterior algebras and the six-dimensional Ringel–Zhang short algebra.
It does not establish full Boundedness for general self-orthogonal modules.

The [Jørgensen–Şega source analysis](notes/2026-09-09-045218-jorgensen-sega-euler-pairings-and-the-exponential-special-fibre.md)
closes the distinguished source with exponential Betti growth over the
14-dimensional Gorenstein algebra: every Ext-finite pairing is scalar.
Its generic kernel deformation has a rank-two resolution. Both specified
syzygy orbits there, and the standard sources over the 12-dimensional
Gorenstein algebra, therefore remain excluded from the induced NRS repair.
Arbitrary modules over these Loewy-length-four algebras remain outside the
result; eventual Ext-asymmetry alone supplies no varying finite pairing.

Claim 93 proves that finite Euler characteristics agree on every
irreducible family of module pairs wherever they are defined, with the
same generic vanishing bound as any Ext-finite special fibre.
Stable odd syzygy returns with odd component order therefore give rational projective-Hom formulas.
Tensor products of projective short returns have the same property against
arbitrary Ext-finite targets, including targets that are not tensor products.
Claim 94 bounds self-orthogonal semibricks induced from arbitrary finite-pd
heads in triangular algebras when their Tor modules have these formulas.
It permits arbitrary gluing bimodules. With several Tor degrees it requires
componentwise Ext-finiteness separately; the one-terminal-Tor case forces
the necessary vanishing. For the NRS head the latter case gives m≤|A|,
excluding every local old corner with at least two colours under those
hypotheses; for a local NRS old corner the first-Tor vanishing is automatic.
The [complete pairing and truncation proof](notes/2026-09-09-040945-connected-euler-pairings-and-triangular-homological-repairs.md)
is independently audited. It supplies no general rank theorem for all
homological ring epimorphisms and no classical resolution.

The single equivariant-lift criterion in claim 91 is exact: in the
nonmodular case its self-Ext is the invariant part of the original
self-Ext. A rigid lift requires the underlying module to have finite
geometric Nakayama orbit, even in modular characteristic. This excludes
the standard Schulz modules and all their tensor products. Claim 92
also excludes all nonmodular finite-group lifts of the stated symmetric
Liu–Schulz tensor modules over every field admitting the parameters,
including nonlinear automorphisms and factor permutations. The
[characteristic-two proof](notes/2026-09-09-192536-liu-schulz-equivariant-obstruction-in-every-characteristic.md) recovers the factor axes intrinsically;
the surviving first-Ext quotient is a permutation representation with
one invariant per factor orbit. The [modular obstruction](notes/2026-09-09-200507-modular-equivariant-obstructions-and-an-exact-a4-lift.md) now excludes every finite-group lift of the
single Liu–Schulz module, with no group-order restriction (claim 106).
It proves a finite Ext-detection bound whenever there is just one
invariant one-dimensional positive Ext group and an ordinary endomorphism
augmentation. Modular lifts of several tensor factors remain unresolved.
Eventual self-Ext vanishing also forces projectivity on restriction to
the group algebra, and scalar cocycles obstruct rigidity when the group
has a nontrivial characteristic-p abelian quotient. An actual
96-dimensional A4 skew algebra passes these group tests but its stated
four-dimensional module has nonzero self-Ext in every positive degree.
Its complete Hilbert series is proved in the same note.

The [cyclic eigenline calculation](notes/2026-09-09-032402-cyclic-eigenline-lifts-are-not-self-orthogonal.md)
gives two rigid three-dimensional modules over a symmetric
24-dimensional skew-group algebra, each with second self-Ext k.
The selected six-dimensional cross-extension is indecomposable but has
first self-Ext dimension two; every longer module in its specified
Jordan-block family is also nonrigid. These are exact symbolic
obstructions, independently audited, with no all-degree extrapolation.
A new equivariant witness must lie outside these families and remove
all positive invariants. No classical conjecture is resolved here.

The [free cyclic action test](notes/2026-09-09-014308-free-cyclic-actions-and-the-self-orthogonal-semibrick-condition.md)
reduces exactly to a character-symmetric self-orthogonal semibrick
over the smaller orbit algebra. A transitive free vertex action
cannot fix a brick. With several vertex orbits, invariant rigid
bricks exist even at infinite pd/id, but the explicit pilots retain
second self-Ext. The covering construction supplies no independent
all-degree vanishing argument; a new head is still needed.
GSC claim 91 also shows that trace iteration of the actual canonical
kernel terminates in two steps. Its new bidual description embeds the
evaluated defect's dual in a module E of injective dimension at most two,
as ker(E→E**). A projective approximation embeds one bidual but all
subsequent bidual maps acquire kernels; no length bound or defect
vanishing follows. The defect and selected summands remain unresolved.

Claim 89 proves that every rigid module over A⊗k[t]/(t²) comes from
a rigid A-module, over every field and with no projective-dimension
assumption. Full Boundedness and Auslander–Reiten are therefore
equivalent for these two algebras, as is Tachikawa II when A is
self-injective. This closes constant dual-number extensions as a
source of a new witness. Claim 87 also permits arbitrary noncommutative
local coefficient algebras in the finite-pd correspondence. Claim 90
extends finite-pd descent to nonconstant central flat Artinian
algebra deformations; its square-zero-base strengthening retains
an explicit R-freeness hypothesis.

Claim 82 now proves a general acyclic-support criterion for annihilated
degree-two arrows, over every field and including perfect retracts.
The [graded orbit and cycle-trace argument](notes/2026-09-09-025416-annihilated-arrows-and-the-full-asymmetric-triple.md)
closes the whole asymmetric quantum-pencil triple, including arbitrary
mixed shifts and cones. Claim 88 therefore classifies every presilting
object in each two-colour subcategory and in triples (0,2,4), (0,1,3)
and (0,2,3): only copies of one shifted original colour occur. In
particular these categories contain no nonzero presilting object with
zero ambient Grothendieck class. This classification does not establish
Boundedness for the ambient ordinary algebra. The wider construction
and the classical conjecture remain open.

Claim 84 strengthens the NRS obstruction: vanishing terminal Tor and
factorization of the target terminal map through any injective module
preserve the head's second extensions. An injective middle module
therefore also prevents the proposed repair. Claim 86 independently
excludes every radical free-coordinate terminal construction by positive
third extensions, without requiring vanishing Tor. The noninjective
regular-middle construction in the same evidence note has second Ext
of dimension (m−1)² for every ordered pair. More general terminal maps
remain outside these results.

Claim 85 excludes a stable twisted return of an original
self-orthogonal module over every field. None of these results
resolves Boundedness or supplies a new classical counterexample.

Claim 80 closes the nonsplit square-zero thickening of the
Neeman–Ranicki–Schofield localization for all fields and all numbers of
colours. The first transgression kills every original second-Ext class,
but the next Tor module forces new positive second extensions between
every pair of the proposed bricks. The obstruction is proved symbolically;
no finite cutoff is used. A nonsquare-zero construction with controlled
higher relative syzygies remains outside this result.

Claims 78–79 give a test for arbitrary objects in the rational-surface
phantom using their cohomology sheaves and adjacent second-extension
classes. Presilting and phantom membership become explicit Yoneda
composition rank conditions, with no restriction to a chosen cone
presentation. A class-zero presilting object cannot have exactly two
torsion-free cohomology sheaves of rank at most two in characteristic
zero. Claim 81 also excludes three consecutive torsion-free cohomology
sheaves of ranks (1,2,1) on every smooth complex surface with p_g=q=0,
including the rational surface. It uses rigidity and the Hodge index
theorem, allowing nonsplit unstable middle bundles. Other ranks, torsion
and longer sequences remain open; the criterion does not bound their
search or resolve Boundedness.

Periodicity allocation 40 is resolved at proved/agent status. The renewed
classical campaign returns to allocation 39, which remains unresolved.
The proper-class theorems and generalization obstructions below delimit the
current construction choices; none resolves the Boundedness Conjecture.

The generalization checks now also exclude two proposed shortcuts.
The maximal simple in claim 74 generates a copy of D^b(k) with neither
adjoint, and its one-sided perpendiculars lack the required finite
Ext-generators. Claim 77 realizes any prescribed module over a
finite-global-dimension algebra inside the first syzygy of a faithful
full-rank tilting and cotilting module. Its self-Ext survives into Ext
against the projective cover. Thus maximality and self-orthogonality alone
do not provide the admissibility or syzygy tau-rigidity needed for the
respective rank arguments.

Claims 74--76 fix three further boundaries. A ten-dimensional two-simple
monomial algebra has a maximal self-orthogonal simple of infinite projective
and injective dimension; its complete positive-Ext perpendicular normal form
excludes enlarging that simple. Formal lifting preserves self-orthogonality,
but an explicit flat diamond family admits no self-orthogonal specialization
of its generic example, despite constant primitive Cartan and global
dimension. Thus flat degeneration does not extend claim 64 by itself.
A direct mixed-projective kernel calculation does prove the same pd/id
dichotomy and Boundedness for the specified twelve-dimensional nonmonomial
Orlov algebra of global dimension five. All three proofs are proved/agent
and independently checked; no classical conjecture is resolved.

The September 8 continuation proves Boundedness for every two-simple
monomial algebra of finite global dimension over every field, for all
one-point extensions of symmetric
periodic complex algebras, and for all regular one-point extensions of
quantum-exterior complex algebras. These proper-class results are
proved/agent, independently audited, and leave the classical conjecture
open. Claims 64 and 67 record their exact scopes. The general framing
bound uses the open-orbit character lemma in claim 69; the intermediate
reduction may strictly decrease the number of indecomposable types.

The geometric results exclude the projected-point and each fixed-curve
thick closure (claim 65), all homogeneous cones between sums of standard
generators (claim 68), the extension closure of all projected torsion
sheaves and the exceptional pencil cones (claim 70), and the specified
mixed-shift line-chain family (claim 71). The torsion objects generate
the whole phantom as a thick subcategory, so arbitrary mixed shifts and
further cones remain the exact gap. Canonical Serre cones also cannot
enlarge the full-rank Krah collection, by the
[direct shift obstruction](notes/2026-09-08-185819-serre-cones-cannot-enlarge-krah-collection.md).
Claim 66 excludes all new tau-fixed modules under any generator Hom
functor, now including regular quantum-exterior blocks of every length.
The [orbit-geometry obstruction](notes/2026-09-08-190706-rigid-orbit-picard-and-resolution-boundaries.md)
shows that projective modules can already have orbit Picard group Z.
For longer resolutions, factoriality bounds degree-specific projective
positions and does not by itself give the algebra-rank bound.

Claim 64 now closes all ordinary and weighted Fibonacci module cases.
Every two-simple monomial algebra of finite global dimension has that
alternating block presentation. Aggregate terminal gates, weighted flag
deformations and an Euler estimate prove that a self-orthogonal whole
module has projective dimension at most one or injective dimension at
most one. The earlier noncanonical middle region is closed in every
dimension. The derived retraction of claim 73 remains independently
useful; arbitrary inner Ext surjectivity is still false, but was not
needed for the completed module theorem. The
[covering source check and tree example](notes/2026-09-08-193735-rigid-monomial-coverings-and-tau-rigidity-gap.md)
also show why lifting rigid monomial modules does not supply the missing
tau-rigidity needed for a summand bound.

For the exceptional-curve pair, claim 72 closes the geometric image,
all homogeneous cones of the pair, and every repeated degree-zero
evaluation with the first object fixed. A point-anchored alternative
has two unresolved composition ranks and still needs an additional
highest-Hom argument. It has not settled the whole generated category.

The exact primary formulation is Enomoto, arXiv:2301.13498v2, TeX lines
999--1001.  The established implication record is
[`homological-implications:19`](../homological-implications/CLAIMS.md#19-boundedness-projinj-and-maximal-self-orthogonal-branch):

```text
BC_all -> PIC_all and MSOC_all,
BC_R(A) -> ARC_R(A).
```

The first pair is universal and algebra-changing; it is not a fixed-algebra
implication.  A BC counterexample therefore need not be a Proj=Inj witness.

The finite-projective-dimension part of the campaign is now exactly equivalent
to the oversized-presilting problem.  If a basic presilting complex `P` has
`m>n(A)` summands, the Chang--Tang disk construction produces a faithful basic
finite-pd self-orthogonal module whose exact excess is `m-n(A)`.  Conversely,
minimal projective resolutions turn every finite-pd Boundedness witness into
an oversized presilting complex with the same summand count; see
`boundedness-counterexample:41`.

The full-rank non-generating Krah/Chang--Tang object supplies a sharper route.
Any nonzero presilting object in its total right orthogonal can be shifted far
enough to join it presiltingly, producing excess at least one; see
`boundedness-counterexample:42`.  The live geometric question is therefore
existence of a nonzero presilting object in that phantom orthogonal, without
restricting its width or geometric form.

The first countable-phantom construction has now been tested at its most
natural wall.  Shifted line bundles can never exceed `rank K_0`, even when
mixed across different exceptional collections; see
`boundedness-counterexample:43`.  Three consecutive Mi--Xie--Yang terminal
bundles do produce an explicit class-zero brick in the middle phantom, with
self-Ext dimensions `1,3,4` in degrees `0,2,3`, but the whole thick closure of
this brick contains no nonzero presilting object; see
`boundedness-counterexample:44-45`.  The broader highest-Hom theorem (claim 65) now also closes
all interactions among Mattoo's projected points and each fixed positive-n
curve family. The point-generated subcategory is proper. The twelve
standard generator summands lie beyond it, but claim 68 excludes every
summand of cone(X->Y[p]) with X,Y in their additive closure. Claims 70--71
also close all projected-torsion extension constructions, the exceptional
pencils, and the specified internally mixed line-chain cones. General
mixed shifts, further cones, mixed curve families, and distinct MXY wall
constructions remain open.

Any successful phantom object is forced to be genuinely derived in a sharper
sense: because its Grothendieck class is zero, presilting would force at least
one negative self-Hom.  Objects known to have no negative self-Homs, including
Mattoo's co-connective strong generator, therefore cannot work; see
`boundedness-counterexample:46`.

Every oversized presilting object, hence every finite-pd Boundedness
counterexample, has no silting sub-sum, a non-admissible thick closure, and a
non-smooth dg endomorphism algebra; in the formal case its endomorphism
algebra has infinite global dimension, and no `n` of its summands share a
two-term window; see `boundedness-counterexample:47`.  So silting-discrete
algebras satisfy finite-pd Boundedness, and in rank two a counterexample
supported in a three-term window contains a rigid indecomposable complex
with support of length three.

The direct rank-two presilting search has started on the sixteen
finite-global-dimension orbits of claim 37, using the Chang--Tang tensor
model so that the engine certifies every homotopy-category Ext.  With at
most four indecomposable projective summands per object, the rigid
indecomposables are only the projective stalks and four two-term complexes,
and the compatibility graphs of the windows `[0,2]` and `[0,3]`, including
the resolutions of the small self-orthogonal modules, have clique number 2;
see `boundedness-counterexample:48`.  Genuine three-term rigid objects need
larger presentations than this stratum allows, and one round of universal
extensions produces them: two or three per orbit, with up to thirteen
projective summands.  Each is compatible only with the object it was built
from, and the enlarged pools again have clique number 2; see
`boundedness-counterexample:50`.  This is forced: mutation edges and
common-window edges are silting pairs, and claim 47 excludes silting pairs
from every oversized presilting object, so every edge in those pools is
barred; see `boundedness-counterexample:51`.  A rank-two counterexample
needs three pairwise compatible objects with all three pairs non-silting.

Silting reduction sharpens this to the summands themselves: no summand of
size `n-1` of an oversized presilting object is partial silting, so in rank
two every summand of a counterexample is a non-completable presilting
object in the sense of Liu--Zhou's Complement Question, and finite-pd
Boundedness holds over every rank-two algebra whose presilting
indecomposables are all partial silting, in particular over
silting-discrete ones; see `boundedness-counterexample:52`.  Every rigid
object recorded so far over the rank-two hosts is partial silting, hence
cannot be a summand of a counterexample.  The rank-two problem is now: prove
the Complement Question for the hosts (proof route), or find non-completable
rigid objects there, for which a zero or non-primitive Grothendieck class is
a sufficient test (counterexample route).

For three-term objects the Complement Question has an exact handle: a
presilting `X` with `A>=X>=A[2]` is partial silting whenever the two-term
silting objects whose torsion class contains `H^0(X)` have a minimal
element.  So three-term presilting objects always complete over
`tau`-tilting finite algebras, and a non-completable one has its top
cohomology in a limit torsion class of an infinite descending chain of
support `tau`-tilting modules; see `boundedness-counterexample:53`.  The
first step of that chain already fixes the shape: in rank two a
non-completable three-term object has isotypic first and last terms, and
every summand of an oversized presilting object is a minimal complex of
length at least three; see `boundedness-counterexample:54`.  A first
budgeted hunt for rigid complexes with zero or non-primitive class (the
cheap non-completability detector) found none among 274,512 candidates over
the sixteen orbits; see `boundedness-counterexample:55`.  Partial-siltingness
of a three-term object is moreover decidable by a finite chain of two-term
mutations whenever it holds: the first step at which the top cohomology
leaves the chain's torsion classes exhibits a minimal element; see
`boundedness-counterexample:56`.  The top cohomology of any rigid three-term
complex is itself a rigid module, a cheap prefilter for enumerations; see
`boundedness-counterexample:57`.  The certificate is implemented and
validated: every rigid object of claim 50 is certified partial silting at
depth at most four, and the isotypic-end three-term shapes of total
multiplicity 5 and 6 carry no rigid indecomposable at all in the completed
range, so rigid three-term complexes over the hosts need at least seven
projective summands; see `boundedness-counterexample:58`.

A three-term presilting object whose top cohomology is `tau`-rigid is
partial silting, in any rank, since `Fac` of a `tau`-rigid module is the
least functorially finite torsion class containing it; so non-completable
three-term objects have rigid but not `tau`-rigid top cohomology, and
hereditary algebras have none.  The exact open problem left by the rank-two
reduction is whether every three-term presilting object over an algebra
with two simples is partial silting; Liu--Zhou's non-completable example
has three simples and does not decide it; see
`boundedness-counterexample:59`.  Rigidity also forces every map from the
first term to the top cohomology into its radical, so in rank two the
first and last terms of a non-completable three-term object are multiples
of the two different projectives; see `boundedness-counterexample:60`.
Module-level candidates for the top cohomology (rigid, not `tau`-rigid,
single simple in the top, inside the chain torsion classes to depth 10)
do exist over every host, between four and ten per host through dimension
six (96 in all, manifest
[presilting-window-rank2-gf2-topcoh-w3.md](../../results/boundedness-counterexample/presilting-window-rank2-gf2-topcoh-w3.md));
whether any is the top cohomology of a rigid three-term complex is open
except for two small strata.  The structure is now two-sided: for a rigid
three-term complex `Hom(H^{-1}X,H^0X)` is isomorphic to `Ext^2(H^0X,H^0X)`,
and in rank two the two-term silting objects above `X` and those below
`X[-1]` live on a single side of `2-silt A`, an upset and a downset that a
non-completable `X` keeps disjoint and without extremal elements; see
`boundedness-counterexample:61`.  Liu--Zhou's non-completable object is a
self-orthogonal module of projective dimension two, so the module-stalk
case is the first case to settle in rank two.  For that case the two-term
completion question is now a statement about the torsion lattice: a
self-orthogonal `N` of projective dimension two is two-term with respect
to some silting object exactly when a functorially finite torsion class
lies between `T(N)` and `{}^perp tau(Omega N)`, and it is partial silting
whenever `Omega N` is `tau`-rigid, that is `Ext^2(N,P(N))=0`; see
`boundedness-counterexample:62`.

The module-stalk case of projective dimension two is now closed over all
sixteen existing finite-global-dimension hosts, without a module-dimension
bound. More strongly, every module of projective dimension exactly two over
the square-zero extensions specified in claim 63 has nonzero second
self-Ext, over any field and on either side. This now holds with any
number `m>=2` of forward arrows: the two bijective bimodule actions force
resolution multiplicities that contradict Ext-two vanishing after reduction
modulo the square-zero ideal. These modules therefore cannot provide a
self-orthogonal witness at all. Projective-dimension-three modules and
complexes with nonzero negative cohomology remain outside the argument.

Global dimension at most two is now excluded entirely in rank at most two,
over arbitrary Artin algebras and on either side. The stronger mixed
criterion is `Ext^2(M,N)=0` exactly when `pd M<=1` or `id N<=1`;
applying it to a self-orthogonal direct sum gives a tilting or cotilting
completion. Thus the `(0,4)` host and its vertex swap satisfy BC without
a module-dimension bound, and every two-simple counterexample must have
global dimension at least three or infinite; see claim 40. Together with
claim 63 this closes the projective-dimension-at-most-two module case over
all eighteen finite-global-dimension orbits in claim 39. The module theorem
does not establish derived invariance or the presilting rank bound.

Claim 64 covers all two-simple finite-global-dimension monomial
algebras over every field. Their exhaustive alternating-block
classification also gives an aggregate terminal-syzygy formula. The
weighted deformation and Euler argument proves the pd<=1 or id<=1
dichotomy for every self-orthogonal whole module, hence classical
completion and the bound by two indecomposable types. There is no
module-dimension restriction. The theorem does not establish derived
invariance or bound arbitrary presilting complexes over these algebras.

For modules of finite projective dimension, a nonnegative semiorthogonal
sequence longer than the rank is already a Boundedness counterexample after
spacing its members by shifts of at least the maximal projective dimension;
the tensor power and End-residue hypotheses of claim 17 are unnecessary
there; see `boundedness-counterexample:49`.

Enomoto proves `|U|<=|A|` whenever `U^perp` has only finitely many
indecomposable objects; in particular representation-finite algebras satisfy
BC.  Existing project work gives further local exclusions: BC holds for local
radical-square-zero algebras (`proj-inj:9`), split local algebras of composition
length at most four (`proj-inj:10`), and basic connected self-injective
radical-cube-zero algebras over an algebraically closed field (`proj-inj:11`).

Thus the smallest open local search begins at split dimension five and Loewy
length at least three.  A computational survivor must also come with an
all-degree mechanism for Ext vanishing, such as a finite projective resolution
or a proved eventually periodic resolution whose full Ext pattern is
controlled.

A verified `GF(2)` search now excludes a witness through module dimension
four for all `624` non-radical-square-zero uniform quadratic quotients on the
two-vertex quiver with two loops and a two-cycle, with radical cube zero.  For
the `214` presentations whose quadratic quotient has dimension at most three,
the exclusion reaches module dimension five.  The computation uses a finite
closure of indecomposable syzygy types, so every positive Ext degree is
controlled; see `boundedness-counterexample:1`.  Individual self-orthogonal
modules were plentiful in parts of this scope, but their cross-Ext
compatibility graphs had no triangle.

A second verified `GF(2)` search isolates a structured source of cross-Ext
vanishing.  For every connected representation-infinite radical-square-zero
quiver on three or four vertices with at most one arrow per ordered pair, no
selection of indecomposable projectives and injectives gives a self-orthogonal
module with more summands than vertices; see `boundedness-counterexample:2`.
The scope contains `187` rank-three and `51,714` rank-four labeled
presentations.  In rank four, `672` algebras pass the oversized `Ext^1` test
but all fail in a higher degree, so first-degree screening alone is especially
misleading here.

The same projective–injective mechanism is now excluded in a first
Loewy-length-three stratum.  Among all `56,085` rank-three monomial
radical-cube-zero presentations over `GF(2)` on the `75` connected
simple-arrow quivers having non-Dynkin separated quiver and at most eleven
quadratic paths, `666` algebras have an oversized `Ext^1`-zero rectangle but
none has an all-degree rectangle; see `boundedness-counterexample:3`.  Every
retained algebra is representation-infinite because its radical-square-zero
quotient is, so this used no heavy representation-finiteness classifier.

The first complete homogeneous local dimension-five stratum is also excluded
to a nontrivial module bound. Over GF(2), all 35 algebras obtained by imposing
a two-dimensional relation plane in span{x^2,xy,yx,y^2} and killing every
cubic word have no self-orthogonal pair when both indecomposable modules have
total dimension at most five; see boundedness-counterexample:4. Every algebra
is representation-infinite via its two-loop radical-square-zero quotient, and
every positive Ext degree was controlled with no unresolved closure.

The remaining split local dimension-five strata have now been classified to
finite presentation lists. For embedding dimension three, the 511 nonzero
bilinear multiplication forms give 11 GL(3,2)-congruence orbits, and none of
their 1,376 indecomposable-module occurrences through dimension four is
self-orthogonal. For embedding dimension two and Loewy length four,
associativity leaves eight normalized deformations; none has a self-orthogonal
pair through dimension five. Combined with claim 4, this exhausts embedding
dimension two through summand dimension five; see
boundedness-counterexample:5.

A new multiple-arrow rank-two family changes the compatibility geometry but
does not produce a witness. On the quiver with parallel arrows a,b:1->2 and
one return arrow c:2->1, all 16 monomial radical-cube-zero quadratic masks
were searched through summand dimension six. Among 657 indecomposable-module
occurrences there are 69 self-orthogonal occurrences and 38 compatible
pairs, but no compatibility triangle; see boundedness-counterexample:6.
Every algebra is representation-infinite via the Kronecker component of its
radical-square-zero quotient.

The three-forward-arrow extension admits a complete quadratic-relation orbit
reduction rather than merely a monomial sample.  For the quiver with
`a,b,d:1->2` and `c:2->1`, every ordered pair of quadratic relation subspaces
is classified by the dimensions of the two subspaces and their intersection,
giving 20 isomorphism types.  Through summand dimension four these types have
2,964 indecomposable occurrences, 41 self-orthogonal occurrences, and six
compatible pairs, but no triangle.  For the seven types in which one entire
quadratic path space is killed, the exclusion reaches summand dimension five:
4,562 indecomposable occurrences, 25 self-orthogonal occurrences, 12 pairs,
and again no triangle; see `boundedness-counterexample:7`.  All retained
algebras are representation-infinite via their three-Kronecker
radical-square-zero quotient.

The first six-dimensional local radical-cube-zero enlargement is also
excluded to a nontrivial module bound. For every nonzero quadratic relation
`r` over `GF(2)`, the algebra
`GF(2)<x,y>/(r, every cubic word)` has no nonzero self-orthogonal
indecomposable through total dimension five. The complete 15-presentation run
contains 1,068 indecomposable occurrences and no unresolved closure; see
`boundedness-counterexample:8`. Every algebra is representation-infinite via
its two-loop radical-square-zero quotient.

The natural rank-reduction attempt on the 16 Kronecker-return algebras is now
closed in the previously certified module range.  For
`B_S=GF(2)·1+J(A_S)`, all 69 self-orthogonal indecomposable `A_S`-modules from
claim 6 restrict to distinct indecomposable `B_S`-modules, but none remains
self-orthogonal; see `boundedness-counterexample:9`.  This does not classify
all modules over the local algebras.

A complete small radical-square-zero multiplicity sweep gives a broader
rank-two baseline. Among the 38 connected cyclic two-vertex quivers with two
to four arrows and non-Dynkin separated quiver, there is no compatibility
triangle through summand dimension four: 2,279 indecomposable occurrences
produce 152 self-orthogonal occurrences and 68 compatible pairs. The richest
small row remains negative through dimension six; see
`boundedness-counterexample:10`.

The first one-point enlargement of a two-loop local core is also negative in
a complete small monomial scope. On the quiver `a:1->2` with loops `x,y` at
vertex 2, all 64 radical-cube-zero quadratic masks have no compatibility
triangle through summand dimension four. Three selected masks remain negative
through dimension five or six; see `boundedness-counterexample:11`. Every
presentation has a cheap representation-infinite quotient, so no heavy
representation-finiteness prefilter was needed.

A more structural rank-compression test starts with the many self-orthogonal
indecomposables in four explicit representation-finite cyclic Nakayama
algebras and identifies primitive idempotents by every proper set partition.
Across all 234 resulting block-idempotent subalgebras, the restricted source
modules never have an all-degree compatibility clique larger than the target
rank. Direct arbitrary-module searches through dimension six in 15 selected
targets also stop exactly at rank; see `boundedness-counterexample:12`. The
representation-finite sources are construction inputs, not candidate
counterexamples, and target representation type was deliberately not used as
an expensive front-end filter.

The remaining small monomial radical-cube-zero family with two arrows in each
direction is now completely searched through summand dimension four. Across
all 256 quadratic masks there are 10,912 indecomposable occurrences, 322
self-orthogonal occurrences, and 50 compatible pairs, but no compatibility
triangle; the richest selected mask remains negative through dimension six.
Every algebra has a representation-infinite radical-square-zero quotient, and
every positive Ext assertion is certified; see
`boundedness-counterexample:13`.

The nonuniserial split-local dimension-six long-Loewy frontier is now also
represented by a complete finite normalized list over `GF(2)`. Its 332
presentations have radical layers `(1,2,2,1)`, `(1,3,1,1)`, or
`(1,2,1,1,1)`. Across 17,884 indecomposable occurrences there is no nonzero
self-orthogonal indecomposable through dimension four, strengthened to five
in embedding dimension two. The exact regular/injective pair also fails in
every presentation: 104 are self-injective, 216 fail in `Ext^1`, and 12 fail
in `Ext^2`; see `boundedness-counterexample:14`.

A scalable construction obtained by amalgamating Rickard--Schofield arms over
one Kronecker core also stops exactly at rank in
its closed scopes. Over `GF(2)`, all 81 two-arm assignments through summand
dimension five, all 31 three-arm symmetry classes through dimension five, and
all 90 four-arm symmetry classes through dimension four have maximum
compatibility clique equal to ranks four, five, and six respectively, with no
unresolved all-degree closure; see `boundedness-counterexample:15`.

The block-idempotent rank-compression route has also been tested on the
rank-seven Happel--Unger coil algebra.  Across all 876 proper vertex
partitions, none of four explicit self-orthogonal source sums restricts to an
oversized self-orthogonal module.  For each of the 21 one-pair identifications,
a broader pool of 32 source types restricts to an exact all-degree
compatibility graph whose maximum clique is six, exactly the reduced rank;
see `boundedness-counterexample:16`.  This closes the recorded restriction
scopes, not arbitrary modules over the target algebras.

The five-dimensional local module recorded in the parallel thread's claim 10
is the ordinary indecomposable injective cogenerator, and its canonical dual
is the regular projective. Thus its reported one-way block is
`Ext^1(D(A),A)`, not a new non-injective rigidity mechanism; the identification
is audited in the note for claim 15.

A second tensor amplification mechanism now reduces the campaign to a weaker
one-way configuration.  If a split rank-`n` algebra has more than `n`
indecomposable self-orthogonal modules with split End-residues, ordered so that
all `Ext^d(M_r,M_s)` vanish for `d>=0` when `r<s`, fixed-composition tensor
words eventually give an oversized self-orthogonal module; see
`boundedness-counterexample:17`.  The full-rank coil and amalgamated
Rickard--Schofield pools reach sequence length exactly rank but never exceed
it, and all their certified End-residues are trivial; see
`boundedness-counterexample:18`.

The first complete mutation test of the smallest rank-two
Morita--Tachikawa host is also negative.  For the canonical self-orthogonal
pair `X=tau(S1)`, `Y=tau^(-1)(S2)`, every nonzero subspace of the
six-dimensional `Ext^1(X,Y)` was used to form its universal extension.
Across all 2,824 subspaces, every indecomposable middle summand has a positive
self-Ext, including all 24 stratumwise exotic-End types; see
`boundedness-counterexample:19`.

Tensor-word amplification has an exact directed-graph formulation, stronger
than the sequence criterion.  For two tensor words, all positive Ext vanishes
in one direction exactly when one coordinate is Hom-and-Ext orthogonal in
that direction, or every coordinate has vanishing positive Ext.  This gives a
concrete rank-two target: three elementary self-orthogonal modules `X,Y,Z`
with mutual positive-Ext orthogonality between `X,Y` and between `X,Z`,
one-way positive-Ext orthogonality `Y->Z`, and Hom-zero arrows
`X->Y`, `X->Z`, `Y->Z` produce five pairwise non-isomorphic self-orthogonal
tensor words over the rank-four tensor square; see
`boundedness-counterexample:20`.

The exact length-two word graphs are now closed in every recorded
Rickard--Schofield pool: all 10 two-arm, 31 three-arm, and 90 four-arm symmetry
classes have no clique larger than the corresponding tensor-square rank.  The
richest strong-edge Happel--Unger compression pool, obtained by merging
vertices 4 and 5, likewise has no 37-word clique.  These are pool exclusions,
not statements about arbitrary modules or longer words; see
`boundedness-counterexample:21`.

A structurally different finite-projective-dimension test gives the same
boundary.  For eight selected rank-three hereditary `GF(2)` path algebras,
all indecomposables through total dimension four together with every
projective and injective give exact tensor-square word graphs of maximum
clique nine, equal to the tensor-algebra rank.  The profiles `(2,2,0)` and
`(2,2,1)` remain exactly capped at nine through dimension five, even though
their elementary pools grow to 12 and 14 types; see
`boundedness-counterexample:22`.

The complete self-orthogonal pools of the four recorded representation-finite
Nakayama sources give the same boundary.  Their exact tensor-square clique
numbers are `rank^2`, including the rank-six Kupisch series
`[5,6,5,6,6,6]`, whose 20-letter pool has nontransitive one-way Ext geometry
but maximum word clique 36; see `boundedness-counterexample:23`.

At tensor length three, the three smaller complete Nakayama pools again stop
exactly at tensor rank: the Kupisch series `[5,6,6]`, `[3,4,4,4]`, and
`[3,4,3,4]` have unrestricted word-graph maxima 27, 64, and 64.  The hard
1,000-vertex row is closed by a complete 31-orbit forced-neighborhood
reduction; see `boundedness-counterexample:24`.  The 20-letter rank-six cube
was not opened without a mechanism predicting a break.

Mixing two different recorded elementary pools also preserves the boundary.
Every one of the 78 unordered products among eight hereditary pools, four
complete Nakayama pools, and the selected rank-six coil pool has unrestricted
mixed word-graph maximum exactly equal to product rank; see
`boundedness-counterexample:25`.

The first higher-factor capacity test is equally rigid.  Every one of the 84
unordered triples of distinct pools among the eight rank-three hereditary
pools and the `[5,6,6]` Nakayama pool has unrestricted word-graph maximum
exactly 27; see `boundedness-counterexample:26`.

Adding the two complete rank-four Nakayama pools does not change the pattern.
All 165 triples of distinct pools among these eleven rank-at-most-four pools
have unrestricted maximum exactly equal to product rank; see
`boundedness-counterexample:27`.  Rank-six triples are not closed: a bounded
pilot reached exact rank in several rows but timed out on the first hard coil
row.

The quantum-exterior triangular construction now satisfies Boundedness
over C for every finite regular extending module, allowing arbitrary
parameters, lengths and multiplicities. The stronger framing theorem
works over any self-injective complex base with a stable-duality fixed old
restriction, and covers every one-point extension of a symmetric periodic
algebra. If the base is local and the old module has no projective part,
the tau-fixed version gives only copies of the new projective or simple,
over any field. Claim 67 gives the precise hypotheses. Projective old
summands can produce new self-orthogonal indecomposables of infinite
projective dimension: the
[explicit 17-dimensional example](notes/2026-09-08-185819-rigid-gluing-can-merge-indecomposable-types.md)
shows that the proof needs an inequality of type counts, not equality or
cancellation of its gluing map. Independently, claim 66 excludes attempts
to rigidify a missing tau-fixed module through a generator endomorphism
algebra. It is not a general Boundedness theorem for those endomorphism
algebras.

The first mechanism-driven extension-field test changes the modules but
not the bound.  Over `GF(4)`, the exotic quadratic diamond point splits
into two conjugate self-orthogonal bricks, while its old second self-Ext
becomes cross-Ext between them.  The same scalar extension factors the
relation plane into two monomial relations, making the whole rank-three
algebra gentle of global dimension two; the gentle presilting rank theorem
therefore proves boundedness for this algebra.  The expanded 12-letter pool
also stops at tensor rank through word length three and in 80 new mixed
pair/triple decisions; see `boundedness-counterexample:33-34`.

The v2-transport pair persists over `GF(4)`, but the complete 256-map
projective-presentation cell `P2->P1` containing its `[6,2]` member has only
two cokernel types and only the known member is rigid; see
`boundedness-counterexample:35`.  This is a cell exclusion, not an
arbitrary-module or native-extension-field partner exclusion.

The original `GF(2)` v2 six-letter pool is now closed at every tensor word
length, not just at the square.  Its mutual-positive and strong graph has an
explicit two-coloring which injects every compatible length-`t` word family
into `{0,1}^t`; the words on `{M1,M2}` attain the resulting bound `2^t`,
exactly the tensor-algebra rank.  See `boundedness-counterexample:30`.

The five `GF(2)` orbits of two-dimensional relation planes on the
rank-three two-by-two chain are now classified.  For the two non-gentle
ruling/tangent types, every indecomposable module through total dimension
seven has been checked: their self-orthogonal pools have 20 and 21 letters
but direct maximum three.  Explicit product colorings prove exact tensor
capacity `3^t` at every word length, and 26 new mixed pairs plus the 55
tangent rank-at-most-four triples stop at product rank; see
`boundedness-counterexample:36`.

The coupled rank-two Loewy-four relation-plane stratum is also classified.
The 1,225 ordered pairs of quadratic planes form 58 arrow-change orbits;
Cartan unimodularity and exact simple resolutions leave precisely 16
finite-global-dimension orbits, all of global dimension three.  Through
total module dimension five, with projective/injective/first-AR completion,
every one has six self-orthogonal types, four edges, and clique number two;
see `boundedness-counterexample:37`.

The complementary 42 paired-plane orbits have infinite global dimension but
are also negative through total module dimension four.  Exact finite syzygy
closures leave only the two projectives and two injectives in each orbit,
with just the projective and injective edges and no unresolved case; see
`boundedness-counterexample:38`.

Allowing every relation-subspace dimension gives 4,489 ordered pairs and 238
coupled orbits.  Eighteen have certified finite global dimension, 200 are
Cartan-nonunimodular, and 20 determinant-`-1` orbits retain long simple
resolutions.  The new `(0,4)`, `(1,3)`, `(2,4)`, and `(3,3)` frontiers are
negative through module dimensions six, five, six, and six respectively,
with 2,623 total occurrences, 103 self-orthogonals, 56 edges, and no
unresolved closure or triangle; see `boundedness-counterexample:39`.

The `(0,4)` orbit is now closed for all modules by the global-dimension-two
theorem, claim 40. Its earlier universal-extension constructions remain in
the [construction note](notes/2026-07-22-224102-universal-extension-forest.md).

## Durable claims

- [`boundedness-counterexample:1`](CLAIMS.md#1-bounded-rank-two-radical-cube-zero-exclusion-over-gf2)
  — all-degree computational exclusion in a fixed representation-infinite
  radical-cube-zero family, with exact finite module-dimension bounds.
- [`boundedness-counterexample:2`](CLAIMS.md#2-projectiveinjective-rectangle-exclusion-in-radical-square-zero-ranks-three-and-four)
  — all-degree exclusion for projective/injective mixtures in the complete
  recorded rank-three/rank-four radical-square-zero simple-quiver scope.
- [`boundedness-counterexample:3`](CLAIMS.md#3-projectiveinjective-rectangle-exclusion-in-a-rank-three-monomial-radical-cube-zero-scope)
  — all-degree exclusion for projective/injective mixtures in a bounded
  rank-three monomial radical-cube-zero scope.
- [boundedness-counterexample:4](CLAIMS.md#4-local-dimension-five-radical-cube-zero-relation-plane-exclusion-over-gf2)
  — all-degree exclusion through summand dimension five for every homogeneous
  local dimension-five algebra on two loops over GF(2).
- [boundedness-counterexample:5](CLAIMS.md#5-split-local-dimension-five-embedding-dimension-exclusion-over-gf2)
  — together with the one-loop and radical-square-zero positive cases,
  completes the split-local dimension-five exclusion through summand
  dimension four, extended through dimension five in embedding dimension two.
- [boundedness-counterexample:6](CLAIMS.md#6-rank-two-kronecker-return-monomial-exclusion-over-gf2)
  — all-degree arbitrary-module exclusion through summand dimension six in a
  16-presentation multiple-arrow rank-two family.
- [boundedness-counterexample:7](CLAIMS.md#7-three-arrow-kronecker-return-quadratic-orbit-exclusion-over-gf2)
  — all-degree arbitrary-module exclusion through summand dimension four for
  every quadratic-relation orbit in the three-forward-arrow family, extended
  through dimension five when one quadratic path space is fully killed.
- [boundedness-counterexample:8](CLAIMS.md#8-local-dimension-six-two-loop-relation-line-exclusion-over-gf2)
  — all-degree exclusion through summand dimension five for every split local
  six-dimensional radical-cube-zero two-loop relation-line presentation over
  `GF(2)`.
- [boundedness-counterexample:9](CLAIMS.md#9-kronecker-return-local-restriction-obstruction-over-gf2)
  — the 69 self-orthogonal modules in claim 6 all lose self-orthogonality after
  restriction to the rank-one subalgebra `GF(2)·1+J(A)`.
- [boundedness-counterexample:10](CLAIMS.md#10-small-cyclic-rank-two-radical-square-zero-exclusion-over-gf2)
  — complete all-degree exclusion through summand dimension four for the 38
  small connected cyclic radical-square-zero multiplicity tuples, with one
  selected row extended through dimension six.
- [boundedness-counterexample:11](CLAIMS.md#11-one-point-two-loop-radical-cube-zero-exclusion-over-gf2)
  — complete all-degree exclusion through summand dimension four for all 64
  monomial quadratic masks on a one-point extension of the two-loop local
  core, with three targeted larger searches.
- [boundedness-counterexample:12](CLAIMS.md#12-vertex-partition-rank-compression-obstruction-for-four-nakayama-sources)
  — all 234 proper vertex partitions of four explicit Nakayama sources fail
  to create an oversized restricted clique, and 15 selected target algebras
  have no arbitrary-module witness through dimension six.
- [boundedness-counterexample:13](CLAIMS.md#13-two-by-two-rank-two-radical-cube-zero-exclusion-over-gf2)
  — complete all-degree exclusion through summand dimension four for all 256
  monomial quadratic masks on the rank-two quiver with two arrows in each
  direction, with the richest selected mask extended through dimension six.
- [boundedness-counterexample:14](CLAIMS.md#14-split-local-dimension-six-long-loewy-exclusion-over-gf2)
  — complete normalized-presentation exclusion through summand dimension four
  for every nonuniserial split-local dimension-six long-Loewy algebra over
  `GF(2)`, strengthened through five in embedding dimension two, together with
  an exact regular/injective-pair exclusion.
- [boundedness-counterexample:15](CLAIMS.md#15-amalgamated-rickard--schofield-line-family-exclusion-over-gf2)
  — all-degree exclusion in the complete two-arm parameter list and the
  symmetry-reduced three- and four-arm lists at the recorded module bounds;
  every compatibility graph reaches but does not exceed its rank.
- [boundedness-counterexample:16](CLAIMS.md#16-happel--unger-coil-block-compression-obstruction-over-gf2)
  — all 876 proper block-idempotent restrictions of four explicit coil source
  sums are negative, and every broadened one-pair restriction graph reaches
  but does not exceed the reduced rank six.
- [boundedness-counterexample:17](CLAIMS.md#17-tensor-permutation-amplification-from-a-long-nonnegative-semiorthogonal-sequence)
  — any split algebra admitting a nonnegative semiorthogonal sequence of
  elementary self-orthogonal modules longer than its rank yields a
  counterexample after a suitable tensor power.
- [boundedness-counterexample:18](CLAIMS.md#18-tensor-amplification-boundary-in-the-coil-and-rickard--schofield-gf2-pools)
  — the recorded full-rank coil and Rickard--Schofield pools have only trivial
  End-residues and maximum nonnegative semiorthogonal sequence length at most
  rank.
- [boundedness-counterexample:19](CLAIMS.md#19-universal-extension-lattice-obstruction-in-a-rank-two-gf2-gendo-host)
  — all 2,824 nonzero subspaces of the canonical six-dimensional extension
  group give middle summands with positive self-Ext, including every exotic
  residue type.
- [boundedness-counterexample:20](CLAIMS.md#20-exact-tensor-word-criterion-and-a-three-module-rank-two-reduction)
  — exact Kunneth criterion for directed tensor words, including an explicit
  three-module configuration over a split rank-two algebra that yields five
  self-orthogonal summands over its rank-four tensor square.
- [boundedness-counterexample:21](CLAIMS.md#21-exact-tensor-square-boundary-in-the-recorded-gf2-source-pools)
  — no oversized exact tensor-square word clique in any of the 131 recorded
  Rickard--Schofield pools or in the selected richest strong-edge coil pool.
- [boundedness-counterexample:22](CLAIMS.md#22-rank-three-hereditary-tensor-square-pool-boundary-over-gf2)
  — selected rank-three hereditary pools through the recorded dimension
  bounds have unrestricted tensor-square clique number exactly nine, equal to
  the tensor-algebra rank.
- [boundedness-counterexample:23](CLAIMS.md#23-complete-nakayama-source-pools-have-exact-tensor-square-capacity-equal-to-tensor-rank)
  — the complete self-orthogonal pools of all four recorded Nakayama sources
  have tensor-square clique number exactly equal to tensor rank.
- [boundedness-counterexample:24](CLAIMS.md#24-three-complete-nakayama-source-pools-have-exact-tensor-cube-capacity-equal-to-tensor-rank)
  — the three smaller complete Nakayama pools have exact length-three word
  capacity equal to tensor-cube rank, including a complete symmetry-reduced
  upper bound for the hard 1,000-vertex graph.
- [boundedness-counterexample:25](CLAIMS.md#25-pairwise-mixed-tensor-products-of-13-recorded-gf2-pools-stop-at-product-rank)
  — all 78 unordered mixed products among the eight hereditary, four
  Nakayama, and selected coil pools have unrestricted capacity exactly equal
  to product rank.
- [boundedness-counterexample:26](CLAIMS.md#26-all-mixed-triples-of-nine-recorded-rank-three-gf2-pools-stop-at-rank-27)
  — all 84 unordered triples of distinct recorded rank-three pools have
  unrestricted three-factor capacity exactly 27.
- [boundedness-counterexample:27](CLAIMS.md#27-all-mixed-triples-of-eleven-recorded-rank-at-most-four-gf2-pools-stop-at-product-rank)
  — all 165 triples of distinct pools among the eleven recorded
  rank-at-most-four pools have unrestricted capacity exactly equal to
  product rank.
- [boundedness-counterexample:28](CLAIMS.md#28-first-ext-obstruction-for-quotients-of-a-new-source-projective)
  — quotients `P/L` of a new-source projective satisfy
  `Ext^1(P/L,P/L)=Hom_A(L,rad(P)/L)`; over a local base every nonzero proper
  kernel therefore fails rigidity, including diagonal Schulz kernels.
- [boundedness-counterexample:29](CLAIMS.md#29-the-three-round-diamond-closed-point-pool-stops-at-tensor-rank-through-length-three)
  — three bounded mutation rounds from a quadratic closed point produce four
  new nonprojective self-orthogonal bricks, but their ten-letter pool has
  exact tensor capacities 9 and 27 at word lengths two and three.
- [boundedness-counterexample:30](CLAIMS.md#30-the-explicit-v2-transport-pool-has-tensor-capacity-exactly-two)
  — the only recorded rank-two mutually orthogonal nonprojective pair remains
  exact at rank in the six-letter projective/injective pool at every tensor
  word length.
- [boundedness-counterexample:31](CLAIMS.md#31-expanded-mixed-pair-and-rank-at-most-four-triple-capacities-equal-product-rank)
  — after adjoining the diamond and v2 pools, all 105 recorded pair products
  and all 286 rank-at-most-four triples remain exact at product rank.
- [boundedness-counterexample:32](CLAIMS.md#32-the-folded-diamond-seed-has-a-uniform-second-ext-obstruction-over-67-relation-subspaces)
  — folding the exotic diamond seed kills first self-Ext but leaves second
  self-Ext dimension two for every opposite-corner quadratic relation space;
  the baseline has only projective/injective self-orthogonals through
  dimension six.
- [boundedness-counterexample:33](CLAIMS.md#33-the-quadratic-diamond-over-gf4-is-gentle-and-satisfies-boundedness)
  — the quadratic relation pencil factors after scalar extension, giving a
  gentle global-dimension-two presentation and hence boundedness for the
  entire `GF(4)` algebra.
- [boundedness-counterexample:34](CLAIMS.md#34-the-split-gf4-diamond-pool-stops-at-tensor-rank-in-80-new-mixed-decisions)
  — the two split closed points are individually self-orthogonal, but the
  expanded pool is exact at tensor rank through length three and in 80 new
  mixed pair/triple decisions.
- [boundedness-counterexample:35](CLAIMS.md#35-the-gf4-v2-transport-p2-to-p1-cell-contains-only-the-known-rigid-cokernel)
  — all 256 maps in the `GF(4)` projective-presentation cell containing
  `M2` give only two cokernel types, with `M2` the unique rigid one.
- [boundedness-counterexample:36](CLAIMS.md#36-the-non-gentle-rank-three-relation-plane-pools-have-exact-all-length-tensor-capacity)
  — all modules through length seven in the ruling/tangent relation-plane
  representatives stop at direct rank, and explicit product colorings close
  every tensor word length for both finite pools.
- [boundedness-counterexample:37](CLAIMS.md#37-paired-rank-two-relation-planes-have-sixteen-finite-global-dimension-orbits-and-no-small-triangle)
  — the 1,225 coupled quadratic plane pairs reduce to 58 orbits, exactly 16
  of finite global dimension, and all modules through dimension five in
  those orbits stop at compatibility clique two.
- [boundedness-counterexample:38](CLAIMS.md#38-the-nonfinite-paired-relation-plane-orbits-have-only-projectiveinjective-self-orthogonals-through-dimension-four)
  — all modules through dimension four in the other 42 paired-plane orbits
  have exact finite syzygy decisions; only projectives and injectives are
  self-orthogonal, and every graph has clique number two.
- [boundedness-counterexample:39](CLAIMS.md#39-all-relation-dimensions-give-238-coupled-orbits-and-four-new-negative-frontiers)
  — all 4,489 relation-subspace pairs reduce to 238 coupled orbits; four new
  exact module-search frontiers have 2,623 occurrences and stop at clique
  number two with no unresolved closure.
- [boundedness-counterexample:40](CLAIMS.md#40-boundedness-in-rank-at-most-two-and-global-dimension-at-most-two)
  — all Artin algebras of rank at most two and global dimension at most two
  satisfy Boundedness; mixed second-Ext vanishing is equivalent to small
  projective dimension in the first variable or injective dimension in the second.
- [boundedness-counterexample:41](CLAIMS.md#41-finite-pd-boundedness-is-equivalent-to-oversized-presilting)
  — exact equivalence between finite-pd Boundedness witnesses and presilting
  complexes with positive summand defect; the Chang--Tang transfer preserves
  that defect and supplies a faithful module.
- [boundedness-counterexample:42](CLAIMS.md#42-a-presilting-object-in-the-full-rank-orthogonal-creates-positive-defect)
  — any nonzero presilting object in the total right orthogonal of a full-rank
  presilting object can be shifted to create an oversized presilting sum.
- [boundedness-counterexample:43](CLAIMS.md#43-shifted-line-bundle-presilting-admits-an-exceptional-ordering)
  — any presilting sum of shifted line bundles admits an exceptional ordering
  and therefore cannot have more summands than `rank K_0`.
- [boundedness-counterexample:44](CLAIMS.md#44-three-consecutive-mxy-collections-produce-an-eight-dimensional-wall-brick)
  — consecutive MXY collections yield an explicit class-zero phantom brick
  with self-Ext dimensions `1,3,4` in degrees `0,2,3`.
- [boundedness-counterexample:45](CLAIMS.md#45-a-positive-square-zero-cell-has-no-perfect-presilting-object)
  — no nonzero perfect object over a connected positive square-zero graded
  cell is presilting, closing the wall brick's entire thick closure.
- [boundedness-counterexample:46](CLAIMS.md#46-phantom-presilting-objects-necessarily-have-negative-self-hom)
  — any nonzero presilting object of Grothendieck class zero has a negative
  self-Hom, giving a necessary gate for every phantom construction.
- [boundedness-counterexample:47](CLAIMS.md#47-oversized-presilting-objects-have-no-silting-sub-sum-and-a-non-admissible-thick-closure)
  — an oversized presilting object has no silting sub-sum, a non-admissible
  thick closure, and a non-smooth dg endomorphism algebra; no `n` summands
  share a two-term window.
- [boundedness-counterexample:48](CLAIMS.md#48-the-windows-of-length-at-most-four-over-the-sixteen-rank-two-finite-global-dimension-orbits-have-no-small-oversized-presilting-object)
  — exact closure of the rank-two windows `[0,2]` and `[0,3]` at
  presentation size four, with small module stalks, over the sixteen
  claim-37 orbits: six rigid types, clique number 2, no rigid indecomposable
  of support length three or four.
- [boundedness-counterexample:49](CLAIMS.md#49-spaced-shifts-turn-a-finite-pd-nonnegative-semiorthogonal-sequence-into-a-presilting-object)
  — a finite-pd nonnegative semiorthogonal sequence longer than the rank is
  a Boundedness counterexample after spacing shifts; exact two-stalk
  presilting criterion.
- [boundedness-counterexample:50](CLAIMS.md#50-one-universal-extension-round-over-the-rank-two-orbits-yields-three-term-rigid-objects-but-no-oversized-presilting-object)
  — one universal-extension round adds two or three genuine three-term rigid
  objects per orbit, each compatible only with its mutation partner; clique
  number stays 2.
- [boundedness-counterexample:51](CLAIMS.md#51-mutation-edges-and-common-window-edges-are-silting-pairs)
  — mutation cones and common-window pairs are silting pairs, so every edge
  in the recorded pools is excluded from an oversized presilting object; the
  search must produce non-silting compatible pairs.
- [boundedness-counterexample:52](CLAIMS.md#52-oversized-presilting-objects-have-no-almost-complete-silting-summand-rank-two-reduces-to-non-completable-objects)
  — no summand of size `n-1` of an oversized presilting object is partial
  silting; in rank two every summand is non-completable, and finite-pd
  Boundedness holds when all presilting indecomposables are partial
  silting, in particular for silting-discrete rank-two algebras.
- [boundedness-counterexample:53](CLAIMS.md#53-three-term-presilting-objects-complete-when-the-two-term-silting-objects-above-them-have-a-minimal-element)
  — `U>=X` for two-term silting `U` means `H^0(X)` in `Fac M_U`; a minimal
  such `U` completes a three-term `X`; non-completable three-term objects
  need `tau`-tilting infinite algebras and top cohomology in a limit
  torsion class.
- [boundedness-counterexample:54](CLAIMS.md#54-non-completable-three-term-presilting-objects-in-rank-two-have-isotypic-end-terms)
  — in rank two a non-completable three-term presilting object has isotypic
  first and last terms; every summand of an oversized presilting object has
  length at least three.
- [boundedness-counterexample:55](CLAIMS.md#55-no-small-rigid-complex-with-zero-or-non-primitive-class-over-the-rank-two-orbits)
  — the 49 cheapest zero- or non-primitive-class shapes per orbit carry no
  rigid indecomposable complex.
- [boundedness-counterexample:56](CLAIMS.md#56-a-finite-completability-certificate-for-three-term-presilting-objects-in-rank-two)
  — the first step at which the top cohomology leaves the descending
  two-term chain certifies partial silting; non-completable objects survive
  every depth.
- [boundedness-counterexample:57](CLAIMS.md#57-the-top-cohomology-of-a-rigid-three-term-complex-of-projectives-is-a-rigid-module)
  — rigidity of a three-term complex forces rigidity of its top cohomology
  and factorization of maps from the bottom term through the first
  differential.
- [boundedness-counterexample:58](CLAIMS.md#58-no-rigid-three-term-complex-with-isotypic-ends-and-at-most-six-projective-summands-in-the-completed-range)
  — the completed isotypic-end shapes of totals 5 and 6 carry no rigid
  indecomposable complex; no survivor of the certificate.
- [boundedness-counterexample:59](CLAIMS.md#59-tau-rigid-top-cohomology-forces-completion-the-rank-two-three-term-completion-problem)
  — `tau`-rigid top cohomology forces partial silting; non-completable
  three-term objects have rigid non-`tau`-rigid top cohomology; the
  rank-two three-term completion problem is open and decisive.
- [boundedness-counterexample:60](CLAIMS.md#60-the-first-term-of-a-rigid-three-term-complex-avoids-the-top-of-its-top-cohomology)
  — maps from the first term to the top cohomology land in its radical; in
  rank two the first and last terms have different types.
- [boundedness-counterexample:61](CLAIMS.md#61-middle-cohomology-and-the-sides-of-the-two-term-silting-poset-for-rigid-three-term-complexes)
  — `Hom(H^{-1}X,H^0X)` is `Ext^2(H^0X,H^0X)` for rigid three-term `X`; in
  rank two the two-term silting objects above and below `X` form an upset
  and a downset of one side of `2-silt A`.
- [boundedness-counterexample:62](CLAIMS.md#62-the-syzygy-criterion-for-self-orthogonal-modules-of-projective-dimension-two)
  — a self-orthogonal module of projective dimension two with `tau`-rigid
  syzygy is partial silting; two-term completability is a torsion-interval
  condition; three-term complexes with `H^{-2}=0` are cocones of classes in
  `Ext^2(H^0,H^{-1})`.
- [boundedness-counterexample:63](CLAIMS.md#63-second-self-ext-is-nonzero-in-projective-dimension-two-over-the-specified-square-zero-kronecker-extensions)
  — no projective-dimension-two module over the specified square-zero
  generalized Kronecker extensions has vanishing second self-Ext.
- [boundedness-counterexample:64](CLAIMS.md#64-boundedness-and-terminal-syzygies-for-two-simple-monomial-algebras-of-finite-global-dimension)
  — Boundedness, classical completion, exhaustive block classification
  and aggregate terminal syzygies for all two-simple monomial algebras
  of finite global dimension, over every field.

## Current opportunities

- The finite-pd framing route must escape claim 107 by using nonprojective
  framing restrictions or nonzero cross-Hom among the finite-pd inputs.
  The [six-module bilinear input](notes/2026-09-13-142059-projective-framing-rank-obstruction.md)
  cannot be repaired with fewer than six added simples by projective
  framing, irrespective of bimodule size or the chosen maps.
  Claim 108 excludes enlarging any one of the six seeds inside its original
  algebra by modules of arbitrary dimension or by their shifts. A derived
  attack there needs complexes not isomorphic to shifts of modules; a
  presilting object in a total orthogonal must have negative self-Hom and
  at least three projective terms, up to shift. For a graded tensor route,
  claim 109 excludes all words from its ten-object square-zero pool;
  another source must escape the exceptional-specialization ordering
  certificate or use additional complexes outside that pool.
  Claim 110 now closes the enlargement by both entire Kronecker families
  over A_2 in all tensor powers and shifts, by retaining the internal grading. A further
  source must escape its coefficient-degree-zero chain-map ordering or
  use complexes outside that source family; increasing the Kronecker
  index, tensor length or shift range within it cannot give a counterexample.
  The tree-quiver Hom-cycle source avoids that ordering mechanism. Its
  30-module GF(2) pool has a live exact 37-word decision over a 36-simple
  tensor-square algebra; harvest the existing handle in `ACTIVE.md`
  before launching a replay. The finite a31 and regular-only comparisons
  have only their [recorded scopes](../../results/boundedness-counterexample/hereditary-hom-cycles.md).

- Claim 96 gives the exact NRS pairing matrices over symmetric local
  tensor algebras. A connecting bimodule must satisfy the linked omission
  configurations, the transgression basis condition, and the necessary
  infinite residual Ext tails in P or Q (claim 97). The explicit simple
  quotient needs actual colour maps M→E_i→U_i with the large stable
  Ext images in claim 98. Claim 99 gives exact augmentation kernels and
  cross Ext module splittings. Claim 100 excludes every finite positive odd-syzygy middle
  of the original E_h, with arbitrary maps and odd-U stabilization.
  Claim 101 excludes all natural-operator maps on arbitrary finite mixed
  even syzygies over every field, with no degree or multiplicity bound.
  Claim 102 gives full degree-two boundary and socle action normal forms.
  Claim 103 forces a surviving own canonical action at every tensor
  target B_i⊗N_else, allowing arbitrary finite copies, mixed degrees and
  all off-colour maps. A rank-two network passes every original U_l
  identity and still fails this test. Distinguished-factor period
  coefficients outside the excluded (ε+b)L+v family, other own operator
  tuples and other middles remain available. For the common quotient
  Q=R/(rad R)², R=Y^⊗m, claim 104 gives exact Ext dimensions and
  augmentation images. An odd E'-syzygy middle needs at least eight
  summands of each colour at m=5, even after arbitrary positive odd-Q
  stabilization. Every pure odd-Q/odd-U middle is excluded, and no colour
  map on any middle can factor through add(Q). Claim 105 classifies all
  epimorphisms ΩQ→E'_i and their deformed kernels; all retain positive
  Ext vanishing into C_h. A new syzygy construction needs extension
  classes not factoring through add(Q), or different module types or
  quotients. These restrictions permit every total cokernel F.
  The normalized common-map construction is excluded. Claim 95 still
  excludes all split local radical-cube-zero old
  corners. Nonlocal corners, other homological ring epimorphisms and other
  Boundedness constructions remain available.

- A single equivariant-lift construction needs a finite geometric Nakayama
  orbit and invariant-free positive self-Ext. Claims 91–92 and the cyclic
  eigenline note exclude the stated Schulz, Liu–Schulz tensor and
  Jordan-block families, but do not classify other modules or groups.
- Any maximal-object rank argument must provide its own adjoint or
  exact-category generator: claim 74 disproves both automatic assertions.
  Claim 77 similarly prevents promoting the sufficient syzygy condition
  in claim 62 to a universal reduction, even under faithfulness and full rank.
- General proof routes must accommodate the infinite-pd/infinite-id simple
  of claim 74. Its maximality excludes adjoining summands to that example.
  A monomial degeneration route also needs a mechanism beyond flatness,
  rigidity and formal lifting: claim 75 proves unavoidable failure even
  with constant primitive Cartan and global dimension. The mixed-kernel
  calculation of claim 76 closes only its explicit nonmonomial host.
- For a finite-global-dimension monomial module construction, move
  beyond two simple modules. Claim 64 closes the entire two-simple
  class, including arbitrary arrow multiplicities and higher-relation
  presentations through its classification theorem. Other rank-two
  possibilities are nonmonomial algebras or infinite global dimension.
- For the one-point-extension route, leave the stable-duality fixed
  restrictions of claim 67. Repeating regular quantum-exterior framings
  over C or periodic symmetric bases cannot yield a counterexample.
- For the owner-directed projective-dimension-two module attack, use hosts
  of global dimension at least three or infinite, outside the square-zero
  Kronecker extensions of claim 63 and the Fibonacci algebras of claim 64.
  Claims 40 and 63 close all eighteen
  finite-global-dimension hosts of claim 39 in this scope, in every module
  dimension. Over the sixteen global-dimension-three hosts, unresolved
  directions are projective-dimension-three modules and genuinely derived
  three-term complexes; the latter need not have an injective first differential.
- Geometric route: semiorthogonalize rather than directly sum the pathological
  blocks.  Mutate across the degree-two mixed class in the source--sink model
  and retain the route only if the cone does not consume the one-summand
  defect.  In parallel, compute exact generic linear-combination cones among
  distinct MXY wall/projection objects. Claims 65 and 68 exclude the
  projected-point and fixed-curve thick closures and all summands of cones
  X->Y[p] with X,Y unshifted sums of standard generators. A generator-based
  construction must allow internally mixed shifts or further cones;
  a point-based construction cannot escape its
  closed thick subcategory by increasing width or the number of points.
- For MXY wall/projection objects, begin with earlier and more distant terminal
  bundles projected into one fixed phantom.  Their forward Ext lives in
  degree two while the reverse Ext can live in degree one, so iterated mutation can behave
  asymmetrically.  Do not repeat mixtures of shifted line bundles or perfect
  constructions from a single wall brick: claims 43 and 45 close those routes.
  A nonzero presilting hit in the fixed phantom converts directly to positive
  summand defect by claim 42.
- Parallel structural route: seek a basic presilting complex with defect one
  directly over a non-silting-discrete algebra of finite global dimension.
  Claim 47 fixes the shape: no silting sub-sum, so in rank two every pair of
  summands is a non-silting presilting pair and some summand is a genuine
  three-term complex, and the dg endomorphism algebra must be non-smooth.
  Claim 48 closes presentation size four in the windows `[0,2]` and `[0,3]`
  over the sixteen claim-37 orbits; do not repeat that scope or enlarge the
  raw differential enumeration, whose cost grows exponentially.  Claim 50
  closes one universal-extension round at Ext cap four (all pairs of Ext
  dimension at most three) with
  [`presilting-window-universal-extensions-python-qpa.py`](../../experiments/boundedness-counterexample/presilting-window-universal-extensions-python-qpa.py);
  every new object pairs only with its mutation partner, and claim 51
  shows every such edge is a silting pair, hence useless for a triple.  Do
  not run further `Ext^1` rounds seeded from silting pairs expecting a
  triple.  By claim 52 the only counterexample material in rank two is a
  non-completable rigid indecomposable, and every recorded rigid object is
  partial silting.  Counterexample route, in 30-minute budgeted runs: hunt
  rigid objects with zero or non-primitive Grothendieck class (sufficient
  for non-completability); claim 55 closes the 49 cheapest shapes per
  orbit, and the 46 remaining three-term shapes with isotypic ends come
  first (four-term class-zero shapes are an order of magnitude more
  expensive).  Also test whether the recorded module pair
  `I_1 direct-sum tau(S_0)` is tilting.  Claim 56 turns claim 53 into a
  certificate: compute the descending mutation chains of each host in the
  tensor model (iterated universal extensions) and test whether the top
  cohomology of a rigid three-term candidate leaves their torsion classes;
  every candidate is then either certified completable or a survivor.
  Claim 58 closes the first 42 shapes of totals 5 and 6 with no rigid
  object; the claim-57 prefilter now halves the cost.  Rigid three-term
  objects need at least seven projective summands, where raw enumeration
  is expensive; prefer generating candidates at totals 7 and 8 by
  mutation-free constructions (cones along `Ext^2`, extensions of
  non-silting pairs) and certifying each with claim 56, or first finish
  the remaining isotypic-end shapes of totals 5 and 6 with the prefilter.
  Proof route (owner-directed, 2026-09-02): the rank-two three-term
  completion problem of claim 59.  By claim 59 a non-completable
  three-term object has rigid, non-`tau`-rigid top cohomology whose
  quotients all have nonnegative weight for the limit ray of its side, and
  by claim 54 a single simple in its top; the next step is to show that no
  such module exists over a rank-two algebra, or to construct one, using
  the wall-chamber description of the limit torsion classes (Asai,
  arXiv:1905.02180v2; Asai--Iyama, arXiv:2112.14908v3, both fetched).  Proof route: show that every
  presilting indecomposable over the sixteen hosts is partial silting; by
  claim 52 this proves finite-pd Boundedness for them.  Aihara--Mizuno's
  criterion (silting-discreteness) is unavailable, since the hosts are
  `tau`-tilting infinite; claim 53 reduces the three-term case to the limit
  torsion classes of the two infinite descending chains of support
  `tau`-tilting modules, so the next proof step is to describe those limit
  classes for the hosts and decide which modules in them are top
  cohomologies of rigid three-term complexes.  Claim 54 already restricts
  three-term candidates to shapes with isotypic first and last terms;
  restrict every future three-term enumeration to those shapes.
- Use claim 49 as the module-level criterion: a nonnegative semiorthogonal
  sequence of finite-pd self-orthogonal modules longer than the rank is a
  counterexample outright.  The recorded pools stop at sequence length rank
  (claim 18), so this needs a new pool or a new host, for instance modules
  over the finite-global-dimension orbit algebras beyond dimension five.
- Rank-compression and gluing remain eligible only when an exact functor gives
  a structural reason that indecomposability and all positive Hom-vanishing
  survive.  The old module-restriction sweeps did not provide such a reason.

- The `2x2` Loewy-four family is classified at every relation dimension:
  238 coupled orbits. The `(0,4)` host is closed for all modules by claim 40;
  the sixteen other finite-global-dimension hosts are closed for modules
  of projective dimension at most two by claim 63. A new module-stalk
  attack at projective dimension two therefore needs another host of global
  dimension at least three or infinite. The `(1,3)`, `(2,4)`, and `(3,3)`
  finite searches remain negative at their recorded bounds. Larger modules
  there need a structural all-degree Ext mechanism.
- The unbalanced square-zero extensions `A_r` and their band cokernels
  `N_m` have an exact periodic obstruction: for every field and `m>=r`,
  their first two self-Ext groups vanish but every odd self-Ext from degree
  three has dimension `m-r+1`. See the
  [proof and construction](notes/2026-09-05-131649-periodic-obstruction-for-unbalanced-kronecker-extensions.md).
  The `A_3/GF(2)` length-five census and six-object enlarged pool are also
  negative at their exact scopes. A continuation needs a changed construction;
  enlarging this band family cannot yield self-orthogonal witnesses.
- In the three-forward/one-return finite-global-dimension host, the candidate
  `tau^2(S0)` is exactly negative: its first self-Ext has dimension `18`, and
  the other proposed cross targets have dimensions `3` and `5`.  Do not
  resume this candidate; see
  [`rank2-three-forward-tau2.md`](../../results/boundedness-counterexample/rank2-three-forward-tau2.md).
- Do not read Mattoo's “co-connective” phantom dg algebra as a presilting
  object.  The paper proves absence of negative self-Homs, whereas presilting
  requires absence of positive self-Homs.  See the derived-amplifier
  checkpoint note.

- Target the three-module rank-two configuration in claim 20.  It needs two
  mutually positive-Ext-orthogonal pairs sharing `X`, one additional one-way
  positive-Ext direction, and the three Hom-zero arrows `X->Y`, `X->Z`,
  `Y->Z`.  This is weaker than a compatibility triangle and already gives a
  counterexample after one tensor square.
- The explicit v2-transport pair plus all projective and injective letters has
  only two strong arrows and exact tensor capacity `2^t` at every word length.
  Reuse the explicit matrices without repeating the expensive enumeration,
  but do not repeat any tensor power of this six-letter pool without a new
  module.  Its `GF(4)` scalar
  extension remains a viable setting for a genuinely new native partner,
  but claim 35 closes the single `P2->P1` cokernel cell containing `M2`.
- The non-gentle rank-three relation-plane representatives have no witness
  through summand dimension seven, and their complete recorded pools have
  exact tensor capacity at every word length.  Their 26 mixed pairs and the
  55 tangent/ruling rank-at-most-four triples are also exact at product rank.
  Continue only with a module outside these pools or a mechanism that bypasses
  the verified product coloring; do not enlarge the same tensor words.
- The first quadratic diamond closed-point mutation pool produces four useful
  split self-orthogonal bricks but stops exactly at tensor rank through word
  length three.  Do not repeat its three recorded rounds or these word
  lengths; retain the mechanism only with a changed algebra or a predicted
  new extension pattern.
- More generally, retain both positive and strong directed edge tables for
  every new elementary self-orthogonal pool and compute their exact tensor
  word capacity.  A long sequence from claim 17 is one sufficient graph
  pattern, not the only one.
- Record End-residues whenever a new self-orthogonal pool is found.  An exotic
  residue can activate `boundedness-counterexample-claude:6`, while a long
  one-way sequence can activate claim 17.
- The universal-extension lattice in the smallest rank-two
  Morita--Tachikawa host is complete and non-rigid.  Continue the gendo route
  only by changing the base algebra, generator-cogenerator, or module
  operation; do not repeat higher extension-subspace dimensions in this host.
- Audit the literature specifically for boundedness-counterexample
  constructions and known positive classes not already in the project catalog.
- Prefer a structurally different all-degree Ext mechanism over another
  dimension enlargement of the current small local and rank-two strata.
- The Happel--Unger coil block-compression sweep reaches the reduced rank but
  never exceeds it, and the richest strong-edge pool is also exact-tensor-square
  negative. Do not repeat vertex identification or that length-two word graph
  without a larger module pool, longer words, or a new Ext mechanism.
- The amalgamated Rickard--Schofield line family reaches rank uniformly for
  two, three, and four arms, and all 131 recorded pools are exact-tensor-square
  negative. Do not scale the arms or repeat length two without a new relation,
  module, or longer-word mechanism that can break the observed cap.
- The selected rank-three hereditary pools likewise reach tensor-square rank
  exactly, including two dimension-five rows with 12 and 14 elementary
  letters.  Do not enlarge these same bounds indiscriminately; require a new
  quiver motif, a predicted break in the directed graph, or longer words.
- The four complete Nakayama source pools are also exact-tensor-square
  negative, including the nontransitive rank-six example.  Do not repeat
  length two on these sources.  The three smaller pools are now also exact at
  length three; do not repeat them.  The 8,000-word rank-six cube requires a
  separate predicted mechanism before opening it.
- Pairwise mixed products among the eight recorded hereditary pools, four
  Nakayama pools, and selected coil pool are all exact at product rank.  Do
  not repeat these 78 products; a mixed continuation needs a new factor pool
  or a predicted higher-factor mechanism.
- The diamond and v2 pools add no break: the expanded list has all 105 pair
  products and all 286 rank-at-most-four triples exact at product rank.  Do
  not continue blanket tensor recombination without a new factor carrying a
  predicted break or a structural mechanism absent from these tables.
- Splitting the diamond closed point over `GF(4)` supplies two new
  self-orthogonal letters but still leaves the 12-letter pool exact through
  word length three, all 14 justified mixed pairs, and all 66 justified
  mixed triples.  The single algebra is gentle and satisfies boundedness
  outright.  Do not reopen this scalar extension or its recorded tensor
  scopes.
- The 84 triples of distinct pools among the nine recorded rank-three pools
  are also exact at rank 27.  Do not recombine these same nine pools at three
  distinct factors; seek new directed geometry.
- Adding the two rank-four Nakayama pools leaves all 165 distinct-pool
  triples exact at product rank.  Do not repeat this rank-at-most-four scope.
  Rank-six triples need symmetry reduction or a predicted break; a blanket
  pilot already reached a five-minute timeout.
- Do not treat the parallel thread's five-dimensional local module as an
  exotic rigid source: it is the injective cogenerator. A local continuation
  must find a genuinely non-injective self-orthogonal module or directly
  control a partner for the injective.
- The two-loop radical-cube-zero local layers `(2,2)` and `(2,3)` now have no
  witness through summand dimension five. Prefer a structural source of
  self-orthogonal modules over another homogeneous layer enlargement.
- All nonuniserial split-local dimension-six long-Loewy presentations over
  `GF(2)` have no self-orthogonal indecomposable at the current boundary.
  Do not enlarge these same module bounds indiscriminately; use a structural
  all-degree construction or move the local algebra frontier to dimension at
  least seven.
- A new-source one-point extension over a local base cannot shift the bad
  first Ext for any nonzero proper kernel, including diagonal or graph
  submodules: claim 28 computes it as a necessarily nonzero Hom space.
  Continue the triangular route only with a nonlocal Hom-zero geometry,
  changed orientation, or changed module operation.
- Use cheap structural certificates of representation-infinite type when
  available. Do not place a general representation-finiteness computation in
  front of cheaper module and Ext gates.
- Prefer a new quiver or a structured source of cross-Ext vanishing over
  denser relation spaces in the exhausted rank-two radical-cube-zero family.
- The folded diamond module is an exotic first-Ext-rigid rank-two seed, but
  all 67 opposite-corner quadratic relation spaces retain second self-Ext
  dimension two.  Its baseline also has no nonprojective-noninjective
  self-orthogonal through dimension six.  Do not enumerate all 67 module
  categories; change the representation or Loewy mechanism.
- In rank two, compatible pairs are plentiful in both searched quiver
  families but no triangle occurs. Prefer a mechanism that forces three-way
  compatibility over another one-dimension enlargement.
- The complete two-arrow-each-way monomial radical-cube-zero sweep also has no
  triangle. Do not enlarge its module bound indiscriminately; use a longer
  Loewy structure only when finite projective dimension or another structural
  Ext mechanism selects the presentations first.
- Restricting the 69 known Kronecker-return self-orthogonal modules to
  `GF(2)·1+J(A)` preserves their indecomposability but destroys
  self-orthogonality in every case.  A future rank-reduction construction must
  change the Ext mechanism, not merely enlarge this same restriction sweep.
- The larger Nakayama partition experiment reaches the reduced rank in several
  targets but never exceeds it. Do not enlarge the list of representation-finite
  source algebras merely to repeat idempotent identification; first obtain a
  structural criterion predicting survival of self- and cross-Ext vanishing.
- The complete three-arrow Kronecker-return orbit list is now covered through
  dimension four, with its seven full-side types covered through dimension
  five. Complete dimension-six enumeration is already expensive in the
  smallest representative; prefer explicit structured modules or a new
  quiver over an indiscriminate higher-dimensional sweep here.
- The projective–injective rectangle mechanism has now failed in the complete
  simple-quiver radical-square-zero ranks three and four and in a first
  rank-three monomial radical-cube-zero stratum.  Prefer arbitrary modules or
  a new all-degree cross-Ext mechanism before another dense enlargement of
  this rectangle search.
- Exploit structured infinite resolutions (periodic, eventually periodic, or
  controlled syzygy orbits) so that the infinite self-orthogonality condition
  admits a finite certificate.
````

## Former ACTIVE.md, verbatim

````text
# Framing after the natural-map audit

Updated: 2026-09-13T18:56:25+09:00
Agent: /root

Universal Boundedness is parked after the owner's pivot to the
[Tachikawa I proof campaign](../tachikawa-i-proof/LEDGER.md).
This is a preserved handoff, not a live construction assignment.
The last Boundedness audit made progress by proving that the matched-data route
cannot produce self-orthogonal lifts. The numerical data are correct;
their proposed cancellation maps are impossible.

## Closed current construction

Claim 115 now contains the first-Ext gate for any triangular algebra:
if Q_j is the image of V_j→Hom_H(L,M_j), then

    dim Ext¹_Γ(U_i,U_j)
      ≥ dim Ext¹_C(V_i,V_j)−dim Ext¹_C(V_i,Q_j).

The six wild framing modules have dimensions 37 and 6+δ_ij in
these two terms when Q_j=R_j. Every such lift therefore has
self-Ext¹ dimension at least 30. Constructing the previously proposed
N, its Ext¹ tails, or new off-diagonal maps cannot repair this.

The [audit note](notes/2026-09-13-183406-natural-first-ext-gates-and-hereditary-framing-exclusion.md)
also proves a broader exclusion. For a global-dimension-two old
corner, equal-class nonzero individually self-orthogonal modules that
are pairwise Hom-orthogonal admit at most two mutually self-orthogonal
lifts over a hereditary framing algebra with at most two simples.
The framing modules may have different classes. Equal framing classes
force at most one lift for any hereditary framing rank.

The old constant-off-diagonal-column obstruction remains valid in
its evidence note, but the canonical claim now records the stronger
natural-map constraints used for research allocation.

## Evidence retained

Claim 116's GF(7) old modules have Hom, Ext¹ and Ext² matrices
I,0,J−I. Its explicit C-modules Z_j and projective maps P_2→P_0
have the checked profiles and parameter ratios recorded there.
These are valid module constructions, not evidence of a realizable
self-orthogonal triangular lift. The result JSON now has a separate
proved/agent realization-exclusion field; its computed matrices and
original computation date are unchanged.

The proposed component ansatz L_1=P_2⊕S_1, L_0=P_0⊕N is no longer
a live target. Its exploratory socle-quotient calculations were not
promoted because the new arbitrary-bimodule gate already excludes
the intended output.

## Next construction requirements

Before a new framing search, require the quotient-induced maps

    Ext¹_C(V_i,V_j)→Ext¹_C(V_i,Q_j)

to be injective. This is a map condition, not just a favorable
dimension count. Prescribing Q_j=V_j automatically passes it but,
with Hom-orthogonal old restrictions, leaves no cross-Hom in the
final lifts and invokes the ordinary finite-pd Euler rank bound.

For the current type of old restriction, changing only the sizes of
the framing modules over a two-simple hereditary algebra is excluded.
Possible changes still in scope are genuinely nonhereditary framing,
hereditary framing of rank at least three with unequal module classes,
or old restrictions outside the Hom-orthogonal equal-class setup.
None is claimed to supply a witness.

A scratch test added one reverse arrow b to the three-arrow framing
and relations bx=by=bz=0. The inflated V_i,R_i still have first-Ext
dimensions 37 and 7, so this simple inflation does not escape the
gate. That diagnostic is not a durable new mathematical claim.

## Process state

No jobs are running. All earlier exec handles, including 36210 and
74949, are closed. The old cycle search was interrupted before its
length-ten decision and must not be reported as UNSAT. The two fixed
wild-framing verification programs completed successfully; their
outputs certify their stated modules and dimensions only.
````
