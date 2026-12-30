# Ledger history preserved during compaction

Date: 2026-10-07T07:55:18+09:00
Agent: claude (refactor helper)
Type: historical handoff; no new mathematical evidence

This note preserves the complete prior text of the thread ledger, as it
stood before the 2026-10-07 compaction, including the inline durable-claim
table with identifiers `P1`--`P63`. It is not current authorization.
Read [LEDGER.md](../LEDGER.md) for current owner direction and
[CLAIMS.md](../CLAIMS.md) for current claims. The
[catalog-creation crosswalk](2026-10-07-075547-claim-catalog-creation.md)
maps each old `P` identifier to its current catalog entry.

The text below is copied verbatim. Its relative links resolve from the
thread directory (`threads/phantom-counterexample/`), not from this note.

---

# Thread: phantom-based counterexamples

Status: active
Active mode: full-resolution campaign
Last updated: 2026-10-01T23:03:15+09:00 by /root (paper attribution only)
Claim catalog: inline
Active state: none
Campaign contract: [CAMPAIGN.md](CAMPAIGN.md)

## Paper attribution — 1 October 2026

Hu–Shende–Wang report a proper dg algebra that does not cogenerate. This concerns a different Keller question and does not supply the ordinary finite-dimensional algebra realization missing here.

Statement and version comparisons: [dg-boundary](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#dg-boundary). Proofs were not audited in this update.

## Owner direction

Find and certify a counterexample to a named conjecture in representation
theory or the homological theory of finite-dimensional algebras.  The owner
authorized a full-resolution campaign on 2026-08-04 and encouraged learning
constructional ideas from Kong--Liu--Shen, arXiv:2608.00177v1.  Ordinary Han
is the input example, not a completion target.  The tau-Han calculation is
parked.  On 2026-08-04 the owner clarified that an easy consequence of an
already published construction is real progress but does not finish the
campaign.

On 2026-08-05 the owner corrected an overly narrow interpretation of the
campaign: KLS is one construction reference in the full toolkit, not a
required template for the final witness.  The counterexample may use a very
different algebra and need not contain a phantom or materially reuse the KLS
algebra.  A failure of one KLS-derived family closes only that family, never the
named-conjecture route as a whole.  Completion requires a genuinely new,
certified named-conjecture counterexample, regardless of which authorized
construction produces it.

Exact scope, evidence standard, exclusions, and return conditions are in
[CAMPAIGN.md](CAMPAIGN.md).

On 2026-09-25 the owner authorized revisiting phantom applications using
Liu--Shen, arXiv:2609.27191v1, with freedom to choose the approach and the
aim of settling named conjectures. The present allocation is in this
thread; it does not resume every older parked campaign whose evidence is
reused. Boundedness and Extension are the first two targets tested.
The owner then authorized pursuing simultaneous design of the algebra
and the target object, including grading and obstructed deformations.

## Conventions

- `P` denotes Krah's nonzero universal phantom in the blowup of `P^2` at ten
  general points, and `U=C[t,t^{-1}]` with `|t|=1`.
- The audited KLS realization is
  `D_sg(A) ~=_Morita Perf(P tensor U)` for an ordinary finite-dimensional
  complex algebra `A`.
- KLS-derived claims below retain their exact local scope.  They are a library
  of constructions and obstructions, not an eligibility filter for new targets
  and not a global elimination of the named conjectures discussed there.

## Current theory map

Simultaneous design now supplies an explicit class-zero object with a
finite, nontrivial deformation hull. For every n>=2, an ordinary
three-simple algebra A_n of dimension 2n+7 and global dimension two
contains a brick X_n with self-Hom dimensions `(1,1,1,1)` in degrees
0,...,3, no other self-Homs, and completed deformation hull
`k[t]/(t^n)` (P63). Its complete deformation dg model is
`k<<t,u,v>>`, degrees `(0,-1,-2)`, with `du=t^n` and `dv=0`.
The [construction note](notes/2026-09-25-132335-fatpoint-projection.md)
proves the uniform family; QPA checks n=2,...,6 over Q. The Extension
gap is now realization of this dg model at an ordinary simple of a
finite-dimensional algebra. Taking just its degree-zero hull restores
an infinite self-Ext tail. No full phantom category is claimed for this
family, and no named conjecture is settled.

The grading proposal meets a general restriction (P62): in the residual
of a full-rank internally graded exceptional sequence over a directed
algebra, the Euler characteristic vanishes separately in every weight.
A nonzero object without negative self-Homs therefore has a positive
odd self-Hom of weight zero, which survives every Liu--Shen regrading.
Any successful presilting regrading must start with negative odd
weight-zero self-Hom. The
[proof](notes/2026-09-25-132335-weightwise-euler-obstruction.md)
also rules out changing the degree of a class-zero spherelike object's
sole nonidentity self-Hom by a liftable internal regrading.

The new Liu--Shen model is a 25-dimensional, three-simple algebra of
global dimension two. Its exceptional triple and the relevant endpoint
Ext groups have been checked exactly over Q. A new thin exceptional
module H supplies an explicit nonzero projected brick, with self-Hom
profile `(1,5,9,5)` in degrees zero through three. This also gives a
short nonvanishing proof for every regraded phantom, without the paper's
inverse-Serre calculation.

The first applications meet precise obstructions. Every homogeneous
single cone between arbitrary sums of the three ungraded projected
projectives, including every nonzero direct summand, has positive
self-Hom (P60). The projected simples and projectives fail the
Golod--Shafarevich finiteness test; the smaller projected H passes that
numerical test but has a deformation hull surjecting onto a formal
power-series ring in four variables (P59). Regrading the displayed
simples or H preserves specified positive self-Homs for every integer
parameter (P61). No named conjecture is settled. Mixed shifts and
iterated cones remain open; the complete result and computational scope
are in the [Liu--Shen note](notes/2026-09-25-124915-liu-shen-projection-boundaries.md).

The campaign now works **target-first and construction-second**.  For a sourced
named conjecture, first isolate a finite, checkable failure certificate and its
known positive boundary; then synthesize the smallest promising algebra using
the full finite-dimensional-algebra toolkit.  KLS techniques may be imported
when useful, but no visible KLS component is required.  Claims P1--P33 below
record what happens in specified Krah/KLS, phantom, fold, orbit, and
trivial-extension families.  They must not be read as closing the same
conjectures for unrelated constructions.

The KLS construction supplies a nonzero singularity category which is
invisible to **every additive Morita invariant**, not only Hochschild
homology.  If `E` is additive, then `C |-> E(C tensor U)` is additive; the
universal-phantom property therefore gives

```text
E(D_sg(A)) = E(P tensor U) = 0.
```

This applies to connective and nonconnective `K`, `KH`, mixed complexes and
the cyclic variants, `THH`, and `TC`.  Nonconnective `K`-localization gives
the spectrum equivalence `K(A) ~= G(A)` despite `gldim(A)=infinity`.
For the 26-simple basic representative `B`, the radical quotient
`B -> C^26` is a mixed-complex and connective `K`-equivalence, and `B` is
`K_n`-regular for every `n>=0`.

The reusable compiler pattern is:

```text
nonzero categorical component P with E(P)=0
        + periodization/folding
        + realization D_sg(A) ~= Perf(P tensor U)
        + a comparison from E(D_sg(A)) to an ordinary invariant T(A)
        => T(A) has the conjecturally impossible vanishing pattern while
           gldim(A)=infinity.
```

The comparison step from the singularity category back to an ordinary
algebraic condition is invariant-specific.  In particular, Hochschild
cohomology, tau-Hochschild invariants, Ext-patterns, and module-theoretic
dimensions are not automatic consequences of additive invisibility.

The historical first campaign stratum was a source-checked invariant-transfer audit:
formalize the pattern, harvest consequences of the existing KLS algebra, and
rank exact named conjectures by the availability of the missing comparison.

Reverse-engineering the pre-periodization input yielded one exact but
non-novel consequence.  Krah's 13-summand presilting object, transported to a
finite-dimensional finite-global-dimension algebra by Kalck, has as many
summands as the algebra has simple modules but is not silting.  It therefore
answers Liu--Zhou's named Rank Question negatively.  Krah and Kalck already
record all decisive ingredients, so this is a literature cross-identification,
not campaign completion.

An early constructional lead was the Extension Conjecture.  In
Mattoo's model of the Krah phantom, each projected line bundle
`F_i=i^*O(E_i)` is a brick with no negative self-Homs, at least 21 independent
first self-extensions, and only finitely many nonzero self-extension degrees.
This is the exact categorical pattern of an Extension counterexample.  It is
not yet an ordinary-simple counterexample: Booth's derived-quotient criterion
reduces realization to finite-dimensionality of the completed
Maurer--Cartan algebra `H^0(RHom(F_i,F_i)^!)` and an idempotent lift.  Direct
KLS folding cannot do this by itself, because the canonical fold sequence
makes every nonprojective fold one-periodic and hence gives nonzero self-Ext
in every positive degree.

Appending the fold of `F_i` as one more summand of the KLS endomorphism
generator gives a sharper ordinary candidate `A_i`.  Its ordinary
degree-zero idempotent quotient is the finite local total self-Ext algebra of
`F_i`, with at least 21 loops, so the new vertex certainly meets the
antecedent of the Extension Conjecture.  A two-stage derived-quotient
argument, applying Booth's general noncommutative comparison first to the
projective `Lambda` block and only then deleting the one-sided exceptional
block, proves
`Q_i ~= tau_{<=0}(RHom(F_i,F_i) tensor C[t,t^{-1}])` without Chen's
hypothesis.  Its vertex self-Ext is the Koszul dual `Q_i^!`.  Armenta's
protected-corner theorem rules out triangular completions, but `A_i`
provably evades it through a two-way channel between the new fold and a
projective `Lambda` vertex.

The weighted Koszul dual of this **one-periodic** candidate is now decided
without computing its higher multiplications.  Signed multiplication by the
odd Laurent parameter gives a two-cell left-module resolution of the local
corner `D_i`.  If the vertex self-Ext were bounded, a minimal-semifree
argument would make its residue field perfect over the derived quotient.
Extension to `D_i` would then give a perfect `D_i`-complex of vector-space
Euler characteristic `2`, impossible because every perfect complex over the
local algebra `D_i` has Euler characteristic divisible by
`dim(D_i)>=22`.  Hence the new vertex has self-extensions in infinitely many
positive degrees and satisfies the Extension Conjecture.  The odd Laurent
class is not Hochschild-central; the proof is deliberately one-sided.

A separate fold-endomorphism theorem also closes the most obvious
module-theoretic tests on the original KLS algebra.  Its left and right little
finitistic dimensions are finite, its singularity category has no nonzero
presilting objects by one-periodicity, and it is nonselfinjective.  It
therefore satisfies Gorenstein symmetry, Nakayama, ARC, GPC, and TC1.  These
arguments do not transfer automatically after adjoining `X_i`, because the
new stable-endomorphism quotient contains the nonsemisimple local block
`D_i` and has infinite global dimension.

Twisting the orbit does not rescue Krah's presilting object in the standard
ways.  The Krah tilting algebra has finite Picard group, so every pure
automorphism or invertible-bimodule twist has a finite power which restores a
positive-degree identity.  A standard Nakayama-times-rigid repetitive twist
instead gives the `O_X` summand an explicit positive self-map detected by
`H^1(X,O_X(-sK_X))`.  The associated skew dual-number algebra is a useful
ordinary finite-dimensional IG realization of the twisted orbit, but it does
not produce a Singular Presilting counterexample from this object.

Xi--Zhang, arXiv:2608.29044v1, now refute the Singular Presilting
Conjecture directly by a local radical-cube-zero algebra in positive
characteristic; the proof passes audit in
[`homological-implications:68`](../homological-implications/CLAIMS.md#68-the-singular-presilting-conjecture-is-false-in-positive-characteristic).
SPC is therefore no longer an eligible counterexample target for this
campaign. P9 and P12 remain correct, reusable obstructions for the specified
Krah/KLS orbit compilers, but they are not evidence that SPC itself is open.

On a very-general ten-point blow-up, Hu--Krah's classification closes the
former exotic-derived-twist gap as well.  Every derived autoequivalence is an
automorphism followed by a line-bundle twist and a shift.  For Krah's 13
shifted line bundles, a nonzero shift always produces a positive orbit
self-map; with zero shift, some orbit Hom-space is infinite-dimensional.
Thus no Hom-finite derived-autoequivalence orbit, including an admissible
repetitive realization with the standard covering formula, preserves this
object's presilting vanishing. For this particular object, only a special
point configuration with new autoequivalences or a genuinely non-orbit
compiler remains.

Even-period folding also has an exact ordinary realization.  For the
radical-square-zero two-cycle `I_2`, the algebra
`Lambda_2=Gamma tensor I_2` is IG and
`D_sg(Lambda_2) ~= K_2(proj Gamma)`; adjoining the parity fold of a marked
object gives a derived quotient
`tau_{<=0}(RHom(G,G) tensor C[s,s^{-1}])`, `|s|=2`.  Mattoo's projected
skyscraper then gives an ordinary vertex simple with at least 92 loops.
This candidate still satisfies the Extension Conjecture: because its self-Ext
is supported only in degrees zero through four, the ordinary degree-zero bar
complex splits off and contributes nonzero classes in every bar length.  The
same obstruction closes every pure period `p>=2` fold of any such
low-amplitude input; period two can escape it only when degree-five or higher
self-Ext permits a relevant higher multiplication.

The selfinjective trivial extension `R=T(Gamma)` supplies another exact
ordinary compiler: forgetting the grading turns a surface object `E` into an
`R`-module whose self-Ext is the orbit sum under
`nu[1]=(- tensor omega_X)[3]`.  A twisted-trace splitting now forces a
degree-seven return for **every nonzero-rank perfect complex**, with no
amplitude or rigidity hypothesis.  Rank-zero coherent sheaves return by
degree five.  Müller's formula therefore bounds all resulting coherent-sheaf
14-simple endomorphism algebras by dominant dimension eight, and line bundles
attain eight.  The same trace closes all nonzero-rank ambient and internal
Krah helices.  A separate cellwise scalar-action argument closes every
nonzero object of the entire thirteen-line-bundle exceptional block, even in
rank zero.  The first infinite family outside that block is now closed as
well: for every geometric `(-1)`-curve on a countable very-general Krah
surface, the rank-zero mutation
`Cone(O(C-2K)[-2] -> O)` has exact first Happel return four, independently
of the curve degree.  Thus a renewed Yamagata route needs a genuinely new
rank-zero family, potentially nonexceptional, with a growing
self-extension-free orbit window.

Keller's singular-Hochschild conjecture has now been reduced to its genuine
cochain-level content.  Keller's theorem already identifies singular
Hochschild cohomology of the KLS algebra with Hochschild cohomology of its dg
singularity category as a graded algebra.  A two-cell diagonal resolution of
the odd Laurent algebra gives one Hochschild-cohomology class in every
integer degree; tensoring with Krah's explicitly known phantom cohomology
shows that both sides have dimension 1732 in every degree.  The first
possible failure is therefore a singular Gerstenhaber-bracket comparison,
not an additive or dimensional discrepancy.

The even Laurent class has a separate ordinary consequence.  Under Keller's
graded-algebra comparison, `1_P tensor t^2` becomes an invertible
degree-two Tate--Hochschild class of the diagonal bimodule.  Usui's criterion
therefore makes the original KLS algebra `(r,2)`-eventually bimodule-periodic
for a finite periodic dimension `r`; odd graded units are impossible over
`C`, so the eventual period is exactly two.  All finite-module Ext pairs are
two-periodic above `r`, on both sides.  This proves the uniform Auslander
condition, lFAC, rFAC, and finite derived delooping level for the exact
algebra.  It does not make the nonselfinjective algebra periodic from degree
zero and does not automatically transfer to a marked enlargement.

Selfinjective realization has sharper obstructions than Cartan
unimodularity.  Nonsemisimple symmetric algebras with unimodular Cartan
matrix do exist, but a nonzero one-periodic stable module category has
Grothendieck group `(Z/2)^s`; hence it cannot realize the one-periodic KLS
category with zero `K_0`.  The unperiodized proper phantom cannot be a whole
stable module category either.  Symmetric stable categories also retain a
nonzero degree-zero/one singular-Hochschild trace defect.  Finally, a
generator contained in the Gorenstein-projectives of a nonselfinjective IG
algebra has nonselfinjective endomorphism algebra, closing the formerly
undecided higher-period fold cases.

The Periodicity Conjecture is closed for every standard KLS compiler.  The
new simples in the original exceptional folds have eventually vanishing
self-Ext, whereas those from the projected skyscraper have exponentially
growing self-Ext in every period.  Trivial and repetitive completions fail
the twisted-fractional-CY criterion.  A surviving construction would have to
engineer an infinite-order stably inner bimodule-syzygy twist, not merely a
periodic stable category.

The numerical-GARC test over the symmetric trivial extension is also exact
for every explicit Mattoo object.  Extreme hyper-Ext terms give infinite
self-extension progressions for the projected exceptional line bundles, the
projected skyscrapers, and the two-cohomology family.  More generally, the
quadratic Riemann--Roch term excludes every derived object whose bottom and
top cohomology sheaves both have positive rank.  A remaining anti-canonical
candidate must have extremal torsion and pass three eventual orthogonality
tests before any full orbit calculation is warranted.

Positive line-bundle twists cannot repair that failure.  For every nonzero
perfect object, an ample twist gives nonzero positive-direction Hom returns
and, by Serre duality, negative-direction top-Ext returns.  Every shifted
ample orbit therefore has infinitely many positive self-extension degrees
(or is not Hom-finite when unshifted).  Keller supplies an exact
finite-total-dimensional dg orbit compiler, but not an ordinary
selfinjective algebra.  On the Krah surface an independent repetitive-
category argument rules out every standard ordinary selfinjective lift: an
admissible repetitive automorphism realizing tensor by `L` would force
`N c_1(L)=rK_X`, impossible because `L^2>0` and `K_X^2=-1`.

There is an exact moving-support compiler, but it marks a materiality
boundary rather than completing the campaign.  Tensoring the Krah algebra
with the two-Kronecker algebra and taking a twisted trivial extension gives
a 26-simple selfinjective algebra.  A projected skyscraper tensored with a
regular Kronecker simple has self-Ext dimensions
`(15,106,231,199,60)` in degrees one through five and zero thereafter, hence
violates numerical GARC and Auslander's Condition.  However, deleting the
Krah factor gives the eight-dimensional two-vertex Double Nakayama example
with the same parameter-drift mechanism.  The phantom only decorates a known
counterexample, so this is durable progress but not campaign completion.

The residual extremal-torsion gap in the internal symmetric-GARC route is
now closed.  The Krah phantom contains no nonzero object all of whose
cohomology sheaves are torsion.  Every nonzero phantom object consequently
has at least two positive-rank cohomology sheaves, because its `K_0` class is
zero.  On the ten-point blowup, the permanent middle column of the
cohomology-sheaf hyper-Ext spectral sequence and the negative quadratic
Riemann--Roch term then force anti-canonical self-returns for all large
twists.  The corresponding module over `T(Gamma)` has nonzero self-Ext in an
infinite arithmetic progression.  Thus **no** nonzero internal phantom
object can refute numerical GARC or Auslander's Condition through this
compiler.  Symmetric GARC counterexamples already occur in the classical
Liu--Schulz family, so symmetry alone would not restore materiality.

The unperiodized Extension route has also acquired a precise structural
boundary.  For a projected exceptional line bundle `F_i`, its proper
positive augmented corner `R_i=RHom(F_i,F_i)` is not homologically smooth:
smoothness would make `thick(F_i)` admissible and inject its nonzero `K_0`
into `K_0(P)=0`.  Its Koszul dual `R_i^!` therefore has infinite-dimensional
total cohomology.  This does not decide its degree-zero completed
Maurer--Cartan algebra, which may remain finite local while all infinitude
lies in a negative Tor tail.  The full generator algebra has the opposite
defect: it is smooth proper but admits no nonzero semisimple augmentation,
again by `K_0(P)=0`.  Thus ambient smoothness and tangent-space dimension
alone do not decide the finite-`H^0` formal-hull question; an actual relation
calculation or inequality is required.

For the projected exceptional line bundles, that formal-hull gate is now
decided negatively.  The projection spectral sequence degenerates and gives
the exact self-Ext vector `(1,254,1735,1482)`.  Booth's completed
Maurer--Cartan presentation therefore has 254 minimal generators and at most
1735 relations.  Complete Golod--Shafarevich forces this algebra to be
infinite-dimensional, since a finite-dimensional complete algebra on 254
minimal generators would require more than `254^2/4=16129` relations.  More
generally, any proper positive augmented `A_infinity` algebra `E` with
finite-dimensional `H^0(E^!)` must satisfy
`dim E^2>(dim E^1)^2/4`.  Thus the `F_i` candidate is closed independently
of its higher products, and future unperiodized Extension candidates must
first pass this relation-density test.

The remaining summands of Mattoo's explicit strong generator pass that
numerical gate but fail geometrically.  Their exact self-Ext vectors are
`(1,10,216,387,180)` for `i^*O(F)` and
`(1,55,1296,2322,1080)` for `i^*O(2F)`.  Projection identifies shifts of
these objects with projections of line bundles on the unique curve
`C in |-3F|`; the ten-dimensional Picard family of `C` survives in their
deformation spaces.  Their formal hulls are therefore infinite.  Together
with Mattoo's moving skyscrapers and two-cohomology objects, P21, and
`i^*O=0`, this closes every object in Mattoo's published explicit list as a
single-object unperiodized Extension candidate.  It also closes them inside
any positive multi-object realization: deleting all other vertices from a
joint completed Koszul dual recovers the individual formal hull as a quotient,
so a finite joint algebra cannot repair an infinite vertex hull.

An independent recollement audit decides two further named conjectures
positively for the exact KLS algebra.  Although
`Ae tensor^L_{eAe} eA` is unbounded below, the cohomology of its recollement
kernel consists of quotient modules with a uniform injective-dimension
bound.  A bounded-above injective-model lemma puts that whole kernel in the
localizing subcategory generated by injectives.  Gluing from the
Iwanaga--Gorenstein corner proves that injectives generate for `A` and
`A^op`; Rickard then gives finite big finitistic dimension on both sides.
The marked enlargement does not inherit the uniform bound and remains open.

The direct Boundedness/Wakamatsu interpretation of Krah's noncompletable
presilting object is also closed.  A self-orthogonal stalk module transports
to an object with no self-Homs in **either** nonzero direction, whereas
Krah's object has an explicit nonzero `Hom(S,S[-2])`.  Any fully rigid object
with more than 13 summands must have singular Cartan matrix; shifted line
bundles remain bounded by 13, and the natural projection lifts, mutation
triples, tensor powers, and finite-period folds do not produce the required
cyclic configuration.  Fishing's large completion is necessarily noncompact
and retains the negative self-Hom, while passing to `H^0 RHom(S,S)` discards
the phantom obstruction.  Hence no direct WTC, PIC, MSOC, or wMSOC candidate
results.

Two infinite/frontier calculations sharpen the remaining searches.  First,
every projection `P(j_*O_C(a))`, for every geometric `(-1)`-curve `C` and
every integer `a`, is a nonnegative brick of self-Ext amplitude four, but has
`4 dim Ext^2 < (dim Ext^1)^2`; complete Golod--Shafarevich therefore makes
every one-vertex formal hull infinite.  The same imbalance holds uniformly
for the projected structure sheaf of every smooth rational curve with
self-intersection at least minus one, even though projection makes every
linear-system motion constant.  Natural higher `(-1)`-curve thickenings fail
earlier because their projections are not bricks.  Second, the marked KLS
enlargement's local dg quotient has `i^!DA~=DQ` and a concrete nonzero
periodic object `W in (DQ)^perp`.  This does not transfer to the ordinary
algebra.  A transpose/coinduction calculation now proves
`RHom_A(DA,W)!=0`, so this canonical `W` is not an ordinary Injectives
Generate witness.  Whether another perpendicular object exists remains
open.  The calculation also retracts an invalid tensor--evaluation formula
for the bi-infinite nonperfect module `W`; Big Finitistic Dimension lies
outside this periodic stratum altogether.

The first attempt to combine the two relation-dense projected line bundles
also closes structurally.  Their cross-Ext vectors are
`(0,12,426,774,360)` and `(0,36,657,1161,540)`, and every nonzero degree-one
class produces a new nonnegative brick.  Each such cone is nevertheless the
projection of a rank-two bundle on the fixed integral genus-ten curve in
`|-3F|`; its ten-dimensional `Pic^0` tangent survives projection and forces
an infinite formal hull.  The same obstruction applies to actual iterated
vector-bundle extensions on that curve, but not to arbitrary higher cones or
other supports.

The first target-first algebraic stratum has now produced several construction
boundaries and one exact near-miss census.  For the Extension Conjecture, an
uncoupled two-vertex funnel has `S_x` as a split summand of `Omega^4(S_x)`;
and Booth's Pagoda simple shows that a finite ordinary deformation hull can
coexist with finite self-Ext amplitude, but every central Artinian slice
restores the exact tail
`dim Ext^(2r)=dim Ext^(2r+1)=(r+1)^2`.  The minimal noncentral marked-theta
realization is now closed as well.  Its nonzero reverse pairing gives an
explicit two-periodic matrix factorization, while its zero-pairing branch
splits `S_x` from `Omega^6(S_x)`.  Unfolding the auxiliary loop onto the
acyclic chain `A_2` merely replaces this by a three-matrix periodic complex
or a split return in `Omega^3`.  The remaining Pagoda move must therefore
retain the negative dg cells through a genuinely coupled noncentral
realization, not a cutoff or a zero-pairing acyclic resolution.

For Boundedness, the explicit v2 pair is a classical tilting module.  A
same-rank completion must therefore make a summand genuinely singular.  A
one-socle stretch creates a projective-injective and preserves all pair Ext
through degree two but fails in degree three; a balanced rank-three gendo host
and two universal-extension fourth letters pass degree one and fail degree
two. The former AR-map-characterization route produced two endomorphism
algebras built from Iwanaga's 11-dimensional 2-Gorenstein example which miss
bijectivity by one terminal collision; all 3,070 nonzero vertex corners were
classified, and the minimal repairs were structurally diagnosed. That route
is now closed globally for a different reason:
Klász--Kleinau--Marczinzik--Marquardt, arXiv:2608.03856v1, proves that a
well-defined bijective right Auslander--Reiten map characterizes
Auslander--Gorenstein algebras over every field. P39 remains exact
constructional data but is no longer evidence about an open conjecture.

Finally, nonsplit descent cannot turn the cyclic YamDom cover into a
fixed-rank family.  The cover uses the split dual Hopf algebra, and every
genuine quiver form acts by translations.  Cross-Ext after descent makes the
first return `2n-1` when there are `n` vertex orbits, reproducing dominant
dimension `2(n+1)-2` after adjoining the marked module.

## Durable claims

| Claim | Status | Exact statement | Evidence |
|---|---|---|---|
| P1: tensor-stable additive invisibility | proved/agent | For every additive Morita invariant `E` of small complex dg categories, `E(D_sg(A))=0`, although `D_sg(A)!=0`. | [Additive-invisibility note](notes/2026-08-04-205859-additive-invisibility-and-k-regularity.md#1-the-tensor-stable-phantom-lemma) |
| P2: spectrum-level Cartan equivalence | proved/agent | Nonconnective `K(A) -> G(A)` is an equivalence of spectra although `gldim(A)=infinity`. | [Additive-invisibility note](notes/2026-08-04-205859-additive-invisibility-and-k-regularity.md#2-spectrum-level-cartan-equivalence) |
| P3: radical and polynomial invisibility | proved/agent | For the 26-simple basic representative `B`, `B -> B/rad ~= C^26` is a mixed-complex quasi-isomorphism and a `K_n`-isomorphism for every `n>=0`; moreover `B` is `K_n`-regular for every `n>=0`. | [Additive-invisibility note](notes/2026-08-04-205859-additive-invisibility-and-k-regularity.md#3-the-radical-quotient-and-polynomial-k-regularity); [`tau-hochschild:6`](../tau-hochschild/CLAIMS.md#6-hochschild-homology-chi-law-at-finite-homological-dimension) |
| P4: Krah--Kalck answers the presilting Rank Question | proved/agent | There is a 13-simple finite-dimensional complex algebra `Gamma` of finite global dimension and a basic presilting `S in K^b(proj Gamma)` with `|S|=|Gamma|=13` which is not silting.  This is an immediate cross-identification of Krah's and Kalck's published construction, not a new counterexample. | [Rank-Question note](notes/2026-08-04-220418-krah-kalck-rank-question.md) |
| P5: categorical Extension pattern in the phantom | proved/agent | For each exceptional divisor `E_i`, Mattoo's projected object `F_i=i^*O(E_i)` has no negative self-Homs and exact self-Ext dimensions `(1,254,1735,1482)` in degrees `0,...,3`.  Thus it has the bounded categorical Extension pattern, although P21 rules out its ordinary-simple realization. | [Extension-frontier note](notes/2026-08-04-231438-extension-categorical-pattern-and-realization-boundary.md); [formal-hull obstruction](notes/2026-08-05-034135-formal-hull-golod-shafarevich-obstruction.md) |
| P6: exact folded-corner compiler | proved/agent | For `A_i=End_Lambda(M_0 direct-sum Fold(F_i))`, the ordinary quotient at the `F_i` vertex is the finite local total self-Ext algebra of `F_i`; its vertex simple has at least 21 first self-extensions and is unprotected in Armenta's sense.  Its derived quotient is `Q_i ~= tau_{<=0}(RHom(F_i,F_i) tensor C[t,t^{-1}])`, and `RHom_{A_i}(S_i,S_i)=Q_i^!`. | [Extension-frontier note](notes/2026-08-04-231438-extension-categorical-pattern-and-realization-boundary.md#5-the-exact-folded-corner-compiler) |
| P7: fold-endomorphism finitistic and rigidity theorem | proved/agent | For the original KLS algebra, both little finitistic dimensions are finite and the algebra is nonselfinjective; one-periodicity of its nonzero singularity category implies SPC.  Consequently this algebra satisfies GSC, Nakayama, ARC, GPC, and TC1. | [Fold-endomorphism audit](notes/2026-08-05-000812-fold-endomorphism-finitistic-and-rigidity-audit.md) |
| P8: one-periodic Extension obstruction | proved/agent | The vertex simple `S_i` of P6 has `Ext^1(S_i,S_i)` of dimension at least 21 and nonzero self-extensions in infinitely many positive degrees.  Eventual vanishing would force a perfect complex over the local corner `D_i` with Euler characteristic `2`, contradicting `dim(D_i)>=22`.  Thus the explicit one-periodic compiler satisfies the Extension Conjecture. | [One-periodic obstruction](notes/2026-08-05-000617-one-periodic-extension-obstruction.md) |
| P9: standard twisted-folding obstruction | proved/agent | The basic Krah tilting algebra has finite Picard group, so every pure automorphism/invertible-bimodule twisted shift restores a positive identity after a finite power.  Standard Nakayama-times-rigid repetitive folding gives the `O_X` summand of Krah's object a positive self-map.  Neither route yields a Singular Presilting counterexample from that object. | [Twisted-folding audit](notes/2026-08-05-001232-twisted-and-repetitive-folding-obstructions.md) |
| P10: even-period compiler and low-amplitude bar obstruction | proved/agent | `Gamma tensor I_2` realizes the `[2]` orbit by an ordinary finite-dimensional IG algebra.  Folding Mattoo's projected skyscraper gives a vertex simple with at least 92 loops, but its self-Ext is nonzero in every positive degree.  More generally, for an input supported in self-Ext degrees `0,...,4`, every pure period-`p` fold with `p>=2` either has no loop or has an infinite self-Ext tail. | [Even-period obstruction](notes/2026-08-05-004327-even-period-compiler-and-low-amplitude-bar-obstruction.md) |
| P11: Krah-surface Serre-orbit return bound | proved/agent | Let `R=T(Gamma)` and let `X_E` be the ungraded Happel lift of an indecomposable coherent sheaf `E` on the Krah surface.  Then the connected nonselfinjective algebra `End_R(R direct-sum X_E)` has 14 simples and dominant dimension at most 8.  For every line bundle the dominant dimension is exactly 8. | [Trivial-extension return bound](notes/2026-08-05-005907-trivial-extension-return-time-bound.md) |
| P12: full derived-twist obstruction | proved/agent | On a very-general Krah surface, for every autoequivalence `F` of `D^b(X)`, the direct-sum orbit of Krah's 13-summand presilting object is either not presilting or not Hom-finite.  Hence no admissible repetitive fold, or other fully faithful Hom-finite realization with the orbit Hom formula, yields a Singular Presilting counterexample from this object. | [Full derived-twist obstruction](notes/2026-08-05-011201-full-derived-twist-obstruction.md) |
| P13: singular Hochschild cohomology and brace boundary | proved/agent | For the exact KLS algebra, `dim HH_sg^n(A)=dim HH^n(D_sg(A))=1732` for every `n in Z`.  Keller's conjecture is already true here at the graded-algebra level; its first unresolved test is whether the canonical preimages of the Laurent Euler class and `t^2` have singular bracket `2t^2`. | [Singular-Hochschild reduction](notes/2026-08-05-011729-singular-hochschild-cohomology-and-brace-boundary.md) |
| P14: selfinjective realization and trace obstructions | proved/agent | The nonzero one-periodic KLS singularity category, whose triangulated `K_0` is zero, is not the stable module category of any finite-dimensional selfinjective algebra; the proper unperiodized Krah phantom is not such a whole stable category either.  Every current finite-period generator-fold algebra is nonselfinjective, and every connected nonsemisimple symmetric stable category has nonzero singular `HH_0` and `HH_1`. | [Selfinjective-realization audit](notes/2026-08-05-014231-selfinjective-realization-and-trace-obstructions.md) |
| P15: standard Periodicity-compiler closure | proved/agent | No pure finite-period fold, tensor/skew-dual-number realization, trivial extension, or standard repetitive completion currently derived from Krah/KLS satisfies the usable all-simple-periodic antecedent.  The projected-skyscraper fold has exponentially growing marked-simple self-Ext in every period, while the original exceptional fold has eventually vanishing marked-simple self-Ext.  A remaining compiler must realize an infinite-order stably inner bimodule-syzygy twist with no untwisted period. | [Periodicity audit](notes/2026-08-05-014330-periodicity-compiler-closure.md) |
| P16: extreme hyper-Ext GARC-tail obstruction | proved/agent | Over `R=T(Gamma)`, each projected exceptional line bundle, each projected skyscraper, and every object in Mattoo's two-cohomology family has nonzero self-Ext in an explicit infinite arithmetic progression.  More generally, this holds for every derived object whose bottom and top cohomology sheaves both have positive rank.  Hence none can refute numerical GARC or Auslander's Condition by eventual self-Ext vanishing. | [Extreme-hyper-Ext audit](notes/2026-08-05-015239-extreme-hyperext-and-garc-tail-obstruction.md) |
| P17: positive-twist and repetitive-orbit obstructions | proved/agent | For every ample `L` and nonzero `E in Perf(X)`, every shifted orbit under `- tensor L` has infinitely many positive self-Ext returns, while the unshifted orbit is not Hom-finite.  On the Krah surface no admissible automorphism of the standard repetitive category induces this ample orbit. | [Positive-twist audit](notes/2026-08-05-023217-positive-twist-and-orbit-realization-obstructions.md) |
| P18: twisted-Kronecker GARC compiler and materiality boundary | proved/agent | A 26-simple twisted trivial extension built from `Gamma tensor Kronecker` has a nonprojective module with self-Ext dimensions `(15,106,231,199,60)` in degrees `1,...,5` and zero thereafter, so it violates numerical GARC and AC.  Removing `Gamma` leaves the known two-vertex Double Nakayama parameter-drift example; therefore the phantom is not load-bearing and this is not campaign completion. | [Twisted-Kronecker audit](notes/2026-08-05-023217-twisted-kronecker-garc-compiler-and-materiality-boundary.md) |
| P19: complete internal phantom GARC-tail obstruction | proved/agent | For every nonzero `E in P`, its module over the symmetric trivial extension `T(Gamma)` has nonzero self-extensions in an infinite arithmetic progression.  Thus no internal phantom object gives eventual self-Ext vanishing through the anti-canonical Happel compiler. | [Complete GARC-tail obstruction](notes/2026-08-05-031933-complete-phantom-garc-tail-obstruction.md) |
| P20: marked-corner smoothness and Koszul-dual boundary | proved/agent | For `R_i=RHom_P(F_i,F_i)`, `R_i` is proper and augmented but nonsmooth, and `R_i^!` has infinite-dimensional total cohomology.  The full generator algebra is smooth proper but has no nonzero semisimple augmentation.  P21 separately proves that even `H^0(R_i^!)` is infinite. | [Marked-corner boundary](notes/2026-08-05-032017-extension-marked-corner-smoothness-boundary.md) |
| P21: complete Golod--Shafarevich formal-hull obstruction | proved/agent | If `E` is a proper positive augmented minimal `A_infinity` algebra and `H^0(E^!)` is finite-dimensional, then `dim E^2>(dim E^1)^2/4`.  For `E=RHom_P(F_i,F_i)`, the exact dimensions are `dim E^1=254` and `dim E^2=1735<16129`, so `H^0(E^!)` is infinite-dimensional and `F_i` cannot be realized as the required ordinary-simple Extension counterexample. | [Formal-hull obstruction](notes/2026-08-05-034135-formal-hull-golod-shafarevich-obstruction.md) |
| P22: complete explicit-object Extension closure | proved/agent; finite rank subclaim verified-computationally | Mattoo's remaining generator summands have exact self-Ext vectors `(1,10,216,387,180)` and `(1,55,1296,2322,1080)`, but both retain a ten-dimensional unobstructed Picard family and hence have infinite formal hull.  Together with P21 and Mattoo's deformation results, every object in his published explicit list is excluded, even as a vertex of a positive multi-object formal-hull realization. | [Explicit-candidate closure](notes/2026-08-05-040345-mattoo-extension-candidate-closure.md); [fat-point rank record](../../results/phantom-counterexample/fat-point-jet-ranks.md) |
| P23: injective generation and big finitistic dimension | proved/agent | For the exact KLS algebra `A`, injectives generate `D(Mod-A)` and `D(Mod-A^op)`, and both big finitistic dimensions are finite.  This holds although the standard idempotent tensor is unbounded below; a uniform injective-dimension bound on the recollement-kernel cohomology supplies the gluing argument. | [Injective-generation audit](notes/2026-08-05-040458-kls-injective-generation-and-big-finitistic-dimension.md) |
| P24: phantom-twisted Boundedness and width obstructions | proved/agent | A fully rigid basic object with more than 13 summands on the Krah surface must have singular degree-zero Cartan matrix.  Fully rigid sums of shifted line bundles have at most 13 summands; Krah's presilting object has `Hom(S,S[-2])!=0`; and the natural same-class projection lifts, mutation triples, tensor powers, and finite-period folds do not yield Enomoto Boundedness modules.  Separately, a perfect object of standard width `w` with `(rank,chi_self)!=(0,0)` returns in the trivial-extension Serre orbit by degree `2w+8`. | [Boundedness obstruction](notes/2026-08-05-041804-phantom-twisted-boundedness-obstructions.md) |
| P25: Wakamatsu compactness and heart obstruction | proved/agent | Krah's noncompletable presilting object cannot lie in any transported module heart because of its negative self-Hom.  Its large silting completion is necessarily noncompact and retains that class, while the ordinary algebra `H^0 RHom(P,P)` has finite global dimension and discards it.  Thus the direct Krah--Kalck route gives no WTC, PIC, MSOC, or wMSOC counterexample. | [Wakamatsu obstruction](notes/2026-08-05-042315-wakamatsu-and-large-completion-obstructions.md) |
| P26: marked local non-generation and exact transfer boundary | proved/agent | For the marked enlargement, `i^!(DA)=DQ`, and Laurent localization gives a concrete nonzero `W in (DQ)^perp`.  On the ordinary `A`-side the `W`-local perpendicular is instead `(DA tensor_A^L W)^perp`.  P34 proves that this particular `W` is not perpendicular to `DA`, while generation by the localized relative dualizing module and existence of another witness remain open.  No nonzero `W`-local object is bounded below, so this stratum cannot refute Big Finitistic Dimension. | [Marked localization boundary](notes/2026-08-05-042440-marked-injective-generation-localization-boundary.md); [costalk and gluing obstruction](notes/2026-08-05-051017-marked-relative-dualizing-costalk-obstruction.md); [P34 correction](notes/2026-08-05-080311-marked-periodic-object-is-not-an-injective-generation-witness.md) |
| P27: all `(-1)`-curve formal hulls are infinite | proved/agent; finite degree subclaim verified-computationally | For every geometric `(-1)`-curve `C` on the ten-point blowup and every `a in Z`, `G_a=P(j_*O_C(a))` is a nonzero brick with no negative self-Homs and self-Ext only in degrees `0,...,4`.  Every twist satisfies `4 dim Ext^2(G_a,G_a)<(dim Ext^1(G_a,G_a))^2`, so its completed Maurer--Cartan algebra is infinite-dimensional by P21.  The two twist tails and curve degrees at least 25 are symbolic; the exact finite audit checks 1,095 numerical multiplicity types and 56,520 middle pairs in degrees at most 24. | [All-`(-1)`-curve theorem](notes/2026-08-05-055038-all-minus-one-curves-fail-formal-finiteness.md); [finite audit](../../results/phantom-counterexample/minus-one-curve-formal-hulls.md); [original-divisor calculation](notes/2026-08-05-042629-all-exceptional-curve-projections-fail-formal-finiteness.md) |
| P28: derived Yamagata trace and locality theorem | proved/agent | Every nonzero-rank perfect complex on the Krah surface has a forced `Ext_R^7` return after ungraded Happel lifting, because twisted trace injects `H^1(omega_X^{-2})=C^2` into `Ext_X^1(E,E tensor omega_X^{-2})`.  Every exceptional derived object's finite orbit endomorphism algebra is local.  In particular all ambient and internal Krah helices have return time at most 7; only genuinely derived rank-zero families remain. | [Derived Yamagata obstruction](notes/2026-08-05-044742-derived-yamagata-trace-and-internal-helix-obstructions.md) |
| P29: rank-zero cellwise scalar return | proved/agent | Scalar action injects `H^1(M)` into `Ext^1(X,X tensor M)` for every nonzero object `X` in Mattoo's thirteen-line-bundle exceptional block and every line bundle `M`.  Hence `H^1(omega_X^{-2})=C^2` forces a degree-seven return for every object of that block, including all genuinely derived rank-zero internal helices.  The concrete rank-zero mutation `L_(O(-D_j))(O)` is not a sheaf shift and has exact first return four. | [Cellwise scalar-return note](notes/2026-08-05-052843-rankzero-cellwise-scalar-return.md) |
| P30: exact eventual bimodule period and FAC | proved/agent | For the original KLS algebra, the diagonal bimodule is `(r,2)`-eventually periodic for a finite bimodule periodic dimension `r`, with exact eventual period two.  On both module sides every finite Ext pair is two-periodic above `r`; hence `gAb`, `flAb`, `frAb`, big finitistic dimension, delooping level, and derived delooping level are all at most `r`.  In particular the exact algebra satisfies lFAC, rFAC, and DDLC. | [Eventual-periodicity and FAC note](notes/2026-08-05-060157-kls-eventual-bimodule-periodicity-and-fac.md) |
| P31: rational-curve and thickening formal-hull obstructions | proved/agent | For every smooth rational curve `C` with `C^2>=-1`, `P(O_C)~=P(O(-C))[1]` is a nonnegative brick with an exact self-Ext formula depending only on `h=(-F).C` and `s=C^2`; uniformly `4 dim Ext^2<(dim Ext^1)^2`, so its completed Maurer--Cartan algebra is infinite.  Projection makes motion inside `|C|` constant, so this is not a moving-support argument.  For every `(-1)`-curve, every block line bundle `L`, and every `m>=2`, `P(L(-mC))` instead has at least `m(m+1)/2` degree-zero endomorphisms and is not a brick. | [Rational-curve and thickening note](notes/2026-08-05-061618-rational-curve-and-thickening-formal-hull-obstructions.md) |
| P32: Picard obstruction for relation-dense extension cones | proved/agent | The cross-Ext vectors of `Q=P(O(F))` and `R=P(O(2F))` are `(0,12,426,774,360)` and `(0,36,657,1161,540)`.  Every nonzero `alpha in Ext^1(Q,R)` gives a nonnegative brick `E_alpha` of finite self-Ext amplitude, but `E_alpha~=P(j_*V_alpha)[-1]` for a rank-two bundle on the fixed integral arithmetic-genus-ten curve `C in |-3F|`.  The injective scalar `H^1(O_C)` tangent integrates through `Pic^0(C)`, so every such brick has infinite completed Maurer--Cartan algebra. | [Extension-cone Picard obstruction](notes/2026-08-05-064604-picard-obstruction-for-extension-cones.md) |
| P33: uniform return for reflected rank-zero mutations | proved/agent | If a geometric `(-1)`-curve `C` satisfies `H^*(O(C-2K_X))=0`, then `Z_C=Cone(O(C-2K_X)[-2]->O)` is a genuinely derived rank-zero exceptional object with exact first ungraded Happel return four; its 14-simple Mueller algebra has dominant dimension five.  The acyclicity holds for every geometric `(-1)`-curve simultaneously on a countable very-general Krah locus. | [Reflected-mutation return theorem](notes/2026-08-05-064712-reflected-minus-one-mutations-return-in-degree-four.md) |
| P34: the marked periodic object is not an Injectives Generate witness | proved/agent | For the first marked KLS enlargement and its canonical localized periodic object `W`, `RHom_A(DA,W)!=0`.  The proof uses the canonical fold-period costalk, transpose duality, and coinduction; it retracts the invalid formula `DA tensor_A^L W ~= D RHom_A(W,A)`.  This excludes `W` itself but does not prove that injectives generate for the enlargement. | [Marked periodic-object theorem](notes/2026-08-05-080311-marked-periodic-object-is-not-an-injective-generation-witness.md) |
| P35: cyclic-cover nonsplit-descent cap | proved/agent | For every semilinear quiver form of the recorded `Z_r` YamDom cover, the vertex action is translational.  If its translation subgroup is `n Z_r`, the descended marked module has vanishing self-Ext exactly through degree `2n-2` and nonzero `Ext^(2n-1)`; the associated Mueller algebra has `n+1` simples and dominant dimension `2n=2(n+1)-2`.  Factoring `k Z_r` cannot change this because the smash product uses the split dual `(k Z_r)^*=k^r`. | [Nonsplit-descent theorem](notes/2026-08-05-091720-cyclic-cover-nonsplit-descent-cap.md) |
| P36: fourth-syzygy splitting in the Extension funnel | proved/agent | For right modules over `kQ/(a^2-bc,p^2,cb,cab,abp)`, with `a:x->x`, `b:x->y`, `c:y->x`, and `p:y->y`, one has `Omega^4(S_x) ~= S_x direct-sum (pP_y)^3` and `Omega(pP_y)~=pP_y`.  More generally, the `S_x` summand survives every enlargement in which the corresponding `ca` kernel vector remains socle and nonradical in the fourth syzygy. | [Fourth-syzygy splitting theorem](notes/2026-08-05-091801-extension-funnel-fourth-syzygy-splitting.md) |
| P37: Pagoda finite-H0 gate and central-slice tail | proved/agent; Pagoda input proved/literature; finite anchors verified-computationally | Booth's Pagoda NCCR has a vertex simple with self-Ext Hilbert series `1+t+t^2+t^3` and derived quotient `D` with `H^0(D)=k[xi]/(xi^n)`.  For every `n,N>=2` in characteristic not two, its central slice by `(u,v,y^N)` is finite-dimensional and the same simple satisfies `dim Ext^(2r)=dim Ext^(2r+1)=(r+1)^2` for every `r>=0`. | [Pagoda central-slice theorem](notes/2026-08-05-091833-pagoda-finite-h0-central-slice-obstruction.md); [finite anchors](../../results/phantom-counterexample/pagoda-central-slices.json) |
| P38: v2 tilting wall and singular Boundedness near misses | verified-computationally; perfect-summand wall proved/agent | Over `GF(2)`, the two v2 transport modules form a classical tilting module over their rank-two host.  A 21-dimensional one-socle stretch adds a projective-injective and preserves their self/cross Ext through degree two but first fails in degree three.  In the 23-dimensional balanced rank-three gendo host, `P1 direct-sum P2 direct-sum tau^(-1)S3` is tilting; two universal-extension fourth letters pass degree one and fail degree two. | [Tilting and near-miss note](notes/2026-08-05-091923-boundedness-tilting-and-completion-near-misses.md); [verification manifest](../../results/phantom-counterexample/boundedness-completion-near-misses.json) |
| P39: Iwanaga near-miss corner and minimal-deformation boundary | verified-computationally | Over `GF(2)`, the 10- and 11-vertex Iwanaga generator-cogenerator near misses have well-defined nonbijective right AR maps, and none of their 3,070 nonzero vertex corners is a counterexample or unresolved.  In the 10-vertex host every nonzero diamond-coefficient deformation has the same collision; the monomial boundary that reroutes the missing terminal simultaneously deletes the Auslander violation and first gate.  A minimal sink repair has a decomposable terminal term, while the canonical `+S2` completion repairs the permutation but is Auslander--Gorenstein.  The corner conclusion transfers to the algebraic closure of `GF(2)`. | [Iwanaga census and deformation note](notes/2026-08-05-091633-iwanaga-ar-map-corner-census.md); [scalar-extension theorem](../ar-map-counterexample/notes/2026-07-21-110658-scalar-extension-invariance.md); [census manifest](../../results/phantom-counterexample/ar-map-iwanaga-corner-census.json); [deformation manifest](../../results/phantom-counterexample/ar-map-iwanaga-deformations.json) |
| P40: marked-theta and acyclic-unfolding return theorem | proved/agent | For every `n,N>=2`, both minimal nilpotent marked-theta closures `a^n=bc,ab=bp,pc=ca,p^N=0` with `cb=p^n` or `cb=0` give the marked simple infinitely many nonzero self-extensions: the first has an explicit alternating minimal resolution and the second splits `S_x` from `Omega^6(S_x)`.  Replacing the auxiliary loop by the clean zero-pairing acyclic `A_2` chain also fails for every nonzero bridge coefficient: the balanced case has a three-matrix periodic resolution and the unbalanced case splits `S_x` from `Omega^3(S_x)`. | [Return theorems](notes/2026-08-05-101740-marked-theta-and-acyclic-return-theorems.md) |
| P41: drift-corner swallowing lemma and coherent funnel closures | swallowing lemma and coherence dichotomy proved/agent; stratum outcomes verified-computationally | Over the quantum exterior corner `L_q` with `e_yAe_x` of full width, `ann(u-lambda v)=(u+q lambda v)A`, so `Z_lambda=P_y/(u-lambda v)A` satisfies `Omega(Z_lambda)~=Z_{-q lambda}` with pure-`S_y` syzygy tops forever; an Extension counterexample results from any such algebra whose marked simple has a syzygy in `add{Z_lambda}`.  The coherent single-bridge funnel `A(t)` fails for all 1008 `t` in `GF(1009)^*`: `t=1` is a square-zero matrix factorization, `t=q^{-1}` grows, and the 1006 generic values collapse `Omega^4(S_x)~=S_x` onto the corner `x`-socle.  The one-sided noncentral Pagoda slices `B(n,N)=Lambda/(bs,ta,l^N,m^N)` and the `(bs,at)` variant fail by Betti growth for `(n,N) in {(2,2),(2,3),(2,4),(3,4)}`; a pure-power cutoff at the marked vertex spawns a periodic or growing socle branch. | [Swallowing and closure note](notes/2026-08-05-122302-drift-corner-swallowing-and-funnel-closures.md); [verification manifest](../../results/phantom-counterexample/drift-funnel-closures.json) |
| P42: parity obstruction and odd-`P_x` design closures | parity lemma proved/agent; family closures verified-computationally; covering-current conservation observed/conjectural | If every indecomposable projective has even dimension, every syzygy of the one-dimensional `S_x` has odd dimension, so it never lands in the even-dimensional pure-`y` category `add{Z_lambda, uA, vA, P_y/uvA, P_y}`; the generic-`t` period-four collapse of P41 is thereby forced, not accidental.  The parity fix (`dim P_x` odd) is realized by the sparse-odd family (`bu = bvc = 0`, `dim P_x = 5`) and the twin two-bridge family (`b1u = b2v = b1vc = b2uc = 0`, `dim P_x = 7`); both fail by Betti growth on closed strata: all 1009 `mu` in `GF(1009)` (with `mu = 1` giving an exact Fibonacci `x`-column) and two full `(rho1, rho3)` lines, 2017 cases, exactly two profile classes.  Mechanism: the loop-ladder `x`-generator needs one more independent covering current than the diamonds allow; every added current forces a kill in a `c`-direction that spawns a new uncovered `x`-ender.  Conjecture: for two-vertex algebras with full-width `L_q` corner the `x`-column of `S_x` never terminates. | [Parity and odd-design note](notes/2026-08-05-132009-parity-obstruction-and-odd-corner-designs.md); [verification manifest](../../results/phantom-counterexample/parity-and-odd-designs.json) |
| P43: three-vertex routing, sink absorption, and the bounded-ladder class | diamond forcings and sink-absorption lemma proved/agent; coupled-sink t-line verified-computationally (closed); mirror/twisted/scatter/split-sink verified on exact pilot lists; conservation statement observed/conjectural | Routing the return through a second corner (`x->y->z->x`, `L_q` at `y`, `L_{q'}` at `z`) forces the Moebius constraint `q' = (q - theta phi)/(1 - theta phi q)` on the transports, `da = (tau1+tau2)d`, `cdb = (1+q)uv`, `dbc = (1+theta)(1+phi)(1+q')st`, with no kills and `dim P_x = 13` odd for free; the forced transport match makes the kernel element `(a, -cd)` recur, giving a fourth outcome class: bounded ladder, Betti tops constantly `(1,1,0)`.  A sink vertex absorbs kills debt-free and dissolves the parity obstruction entirely, but split and coupled sink attachments leave the funnel core invariant: over all 1008 `t`, 1006 period-four, `t=1` bounded ladder, `t=q^{-1}` the universal growth prefix `1,1,1,1,2,2,2,3,4,4,5,7,8`.  Strengthened conjecture: on the whole architecture class (marked loop + quantum-exterior corners + sinks, transport/pairing relations) the Extension Conjecture holds, via transport match or kill-debt recirculation. | [Three-vertex routing note](notes/2026-08-05-134014-three-vertex-routing-and-sink-absorption.md); [verification manifest](../../results/phantom-counterexample/three-vertex-routing.json) |
| P44: drift bi-orthogonality and the one-dimensional Boundedness wall | adjacency law proved/agent and verified on a closed stratum; host/cubic profiles verified-computationally; linear-part rigidity proved/agent; all-degree separation open | Over the quantum plane corner, `Ext^i(Z_lambda, Z_mu) != 0` iff `(-q)^i lambda in {mu, -q mu}`, each space one-dimensional; verified exactly on all 400 pairs `(lambda,mu) in {1..20}^2` in degrees 1..12.  Over the funnel host `A(2)` the drift letters `{Z_1, Z_3, Z_9}` have diagonal Ext profile `[1,0,...,0]` and identically zero cross profiles: a self-orthogonal family of arbitrary size over a two-simple algebra is blocked by exactly one dimension of `Ext^1` per letter.  The universal self-extension doubles the diagonal (`[4,4]` indecomposable, `Ext^1 = 2`) and the cubic corner `u^3, v^3, vu - quv` repeats the signature; the linear-part rigidity lemma (any `xi` with `xi * r-ann(u - lambda v) = 0` has linear part proportional to `u - lambda v`) shows the degree-1 diagonal is intrinsic to cyclic drift letters over quantum plane corners.  Matrix-drift letters `N_C = L^n/(uI - vC)L^n` are syzygy-closed via `(uI - vC)(uI + qvC) = 0` with drift `C -> -qC`, but the wall scales with rank: split spectra reduce to the adjacency law (25 cases), socle deformations are changes of basis (9 cases), and Jordan blocks `J_2, J_3` are indecomposable with diagonal `Ext^1` exactly `n` and zero cross profiles.  The only factoring route for the socle class -- a new corner element `omega = cb` with a non-graded socle relation `u cb u = uv` -- kills the degree-1 class by hand but detonates the resolution: both minimal omega hosts show growing diagonal `Ext^1` (5 resp. 2) and exponential syzygy growth (5, 12, 56, 192 resp. 5, 8, 31, 82); the wall trades one dimension of `Ext^1` for wild homology.  ARC shields local self-injective corners (a totally rigid non-projective module there would refute the Auslander--Reiten conjecture), so the viable arena is multi-vertex non-self-injective hosts; remaining moves: tame the omega branch with additional vertices, non-quantum-plane corners, or abandon the drift-letter shape.  Schulz's published rigid modules vanish only in degree one, so the novelty position is clear. | [Drift orthogonality note](notes/2026-08-05-135704-drift-orthogonality-and-the-one-dimensional-wall.md); [verification manifest](../../results/phantom-counterexample/drift-orthogonality.json) |
| P45: radical-square-zero cliques and the tangent wall | socle-covering reduction and clique computations proved/agent and verified-computationally; tangent wall proved/agent (deformation-theoretic); branch-counting inequality open | Over `kQ/rad^2` all-degree self-orthogonality reduces to finite socle-covering combinatorics (syzygies are semisimple; if the reachable set is the whole quiver, every letter must be injective).  Star quivers (loop at 1, arrows `b_i: i -> 1`) carry exact `n`-cliques `P_1 + N_2 + ... + N_{k+1}` of pairwise all-degree-orthogonal indecomposables with infinite-pd string letters `N_i` (`Omega N_i = S_1`), verified to depth 12 for `k = 1, 2, 3`.  The `(n+1)`-st letter is blocked by branch counting: `dim Ext^1(I_1, P_1) = k - 1` (the `k` syzygy branches of `I_1` are covered only diagonally), and at `k = 1` the letter collapses (`I_1 = N_2`).  The theta-family (doubled leaf arrow) has cross profiles zero and diagonal `[1, 0, ...]` -- the P44 wall signature over a 5-dimensional algebra; the diagonal class is the Kodaira--Spencer tangent, so continuous families can never furnish the letters.  Sharpened hunt: `n+1` discrete pairwise-orthogonal letters over a non-self-injective algebra with injective-covered `Hom(U, tau U)`; in the rad-square-zero model this is a pure branch-counting inequality, realized as equality in every closed stratum. | [Rad-square-zero clique note](notes/2026-08-05-143538-radical-square-zero-cliques-and-the-tangent-wall.md); [verification manifest](../../results/phantom-counterexample/radical-square-zero-cliques.json) |
| P46: phantom extensions and the minimal phantom object | Lemmas A, B and the reduction proved/agent (LES chases, no search space); minimal-phantom existence open | Reorientation to the KLS/phantom library: the P44/P45 walls are counting obstructions, and Krah's phantom (`K_0(P) = 0`) is exactly where counting collapses -- every phantom object has class zero in `K_0(X) = Z^13`, so all Euler pairings against it vanish identically.  Lemma A: no phantom object is fully rigid (`chi(X,X) = 0` plus the identity forces a nonzero odd self-Hom; total self-Hom dimension `>= 2`, minimum attained by `RHom(X,X) = C + C[-1]`, the "minimal phantom").  Lemma B: single mutations never give P24's same-class pair -- for `L = L_E U` with `chi(E,U) = 0`, `W = RHom(E,U) != 0`, the unit-cokernel bound gives `hom^1(L,U) = sum w_i^2 - 1 >= 1`, uniformly over all varieties and `W`-shapes.  Theorem C: a triangle `X -> V -> U -> X[1]` with `X` a minimal phantom, `RHom(X,U) = 0`, `RHom(U,X) = C + C[-1]` balanced, and cup-with-`e` an isomorphism makes `V` exceptional, `[V] = [U]`, all four `RHom` blocks concentrated in degree 0, both compositions zero automatically: `End(U + V)` is the radical-square-zero two-cycle, exactly P24's residual target with singular Cartan block.  The whole front reduces to one existence question: a minimal phantom object with an adapted exceptional partner.  Next strata: full `RHom(S,S)` for Krah's generator in Mattoo's model, twist-cone search at the total-dimension-2 floor, Serre-functor obstruction check. | [Phantom extension note](notes/2026-08-05-144458-phantom-extensions-and-the-minimal-phantom-object.md) |
| P47: minimal-object equivalence and the class-zero forcing | Theorem C' (converse) and class-zero forcing proved/agent; Mattoo audit proved/source; class-zero minimal existence open | The reduction of P46 is an exact equivalence: from any same-class pair `(U,V,f)`, the fiber `X = fib(f)` has `RHom(X,U) = 0`, `RHom(U,X) = C + C[-1]`-balanced, and `RHom(X,X) = C + C[-1]` -- exactly the minimal object with its partner conditions, automatically.  Class-zero forcing: `[X] = 0` disqualifies every geometric realization of the minimal self-Hom pattern (homogeneous-tube quasi-simples, `O_C(a)` on fiber-class rational curves, `O_E` on elliptic curves -- all "pencil objects" whose odd self-Hom is the Kodaira-Spencer tangent, and all of nonzero class); the tangent wall is harmless on the glue object since it is not a letter.  Audit of Mattoo's phantom objects: `i*kappa(x)` has self-Hom dims `(1,14,92,139,60)` in degrees 0..4 (total 306, `chi = 0`), `P` from `\|-nF\|`-curves has `(1, e1, 4n^2+e2, 3n^2)` (total `>= 74`), the generator `Q` is co-connective: all far above the floor 2 and all in non-negative degrees.  The minimal object's Ext-algebra is intrinsically formal (`Lambda[theta_d]`), and `thick(X)` is never admissible in a phantom (`K_0 = Z` cannot inject into `0`).  New finite search surface: `g`-vector-zero two-term complexes `P -> P` over small algebras with homotopy self-Hom pattern `(1,1,0)` in degrees `(0,-1,+1)`, up to `Aut x Aut`. | [Minimal-object equivalence note](notes/2026-08-05-145818-minimal-object-equivalence-and-the-class-zero-forcing.md) |
| P48: two-term glue impossibility | proved/agent (complete elementary proof; no search space) | Over every finite-dimensional algebra, no class-zero two-term complex `P -> phi -> P` realizes the minimal self-Hom pattern, in either normalization.  With `phi in rad End(P)`: `Hom(X,X[1]) = E/(phi E + E phi)` surjects onto `E/rad != 0`, killing the `d = -1` pattern; the `d = +1` pattern forces `E` local with `rad E = phi E + E phi`, hence `rad/rad^2` one-dimensional, hence `E = k[phi]/(phi^N)` commutative, and then the two-sided annihilator `(phi^{N-1}) != 0` gives `Hom(X,X[-1]) != 0`.  For symmetric `E` there is independently a duality `hom^{-1} = hom^{+1}`.  Consequence: the glue object needs at least three homological levels; at three terms class zero forces `P^{-1} = P^0 + P^{-2}` and the identity-detector breaks, so length three is a genuine frontier.  Via tilting, minimal objects on the Krah surface are minimal complexes over Kalck's algebra: the geometric and algebraic hunts coincide. | [Two-term impossibility note](notes/2026-08-05-150212-two-term-glue-impossibility.md) |
| P49: three-term minimal-pattern engine and first strata | hereditary exclusion proved/agent; engine and strata verified-computationally (Euler self-test passes in all 568 cases) | Generic homotopy self-Hom engine for three-term class-zero complexes `R -> Q+R -> Q` with radical differentials, all five degrees `-2..2` as chain-kernel-mod-homotopy linear algebra over `GF(1009)`; correctness guarded case-by-case by the class-zero Euler identity `sum (-1)^n hom^n = 0`.  Closed strata (all ordered `(Q,R)` pairs, coefficients `{0,1,2}`, `phi psi = 0`, radical, not all zero): star k=1 (108 cases), star k=2 (136), theta host (324) -- zero minimal-pattern hits.  Hereditary algebras are excluded at every width by proof: every indecomposable object of `D^b` is a shifted module, so no class-zero indecomposable exists.  Addendum: the Euler identity collapses the pattern to three conditions (`End = 1`, `hom^{+-2} = 0`); on an engineered 7-dim host both outer conditions hold in 990 of 2192 closed cases with End floor 3, and the quantum-coupled 8-dim variant (`u b2 = q b1 s`, 9800 cases) drops the floor to `(End, h-1, h+1) = (2, 0, 2)`: the floor moves with the deformation, one endomorphism dimension left.  Further strata closed clean: A3 rad-square (16), Auslander of k[x]/x^2 (132), local k[x]/x^3 (143).  Frontier sharpened by two more closed strata: three coupled arrows are structurally excluded (bimodule top of `Hom(R,Q)` exceeds the two generators `beta, gamma`; 19682 solved cases, no outer-zero), and deep loops `u^3 = s^3 = 0` keep the floor (19392 cases, again exactly `(2,0,2)`).  The floor's source is isolated by hand in the two smallest hosts: the unkillable class is the relative nilpotent between the two occurrences of the repeated projective (class zero forces `P^{-1} = P^0 + P^{-2}`), which one homotopy parameter can never cancel.  Emerging all-width no-go: if it holds, no minimal object exists over any finite-dimensional algebra, hence none on the Krah surface, and the P46/P47 same-class-pair route closes with an obstruction theorem.  Both checks closed by hand: endo-simple repetition makes the complex split (width 3), and width-4 multiplicity-one shapes always contain an adjacent repetition (Krull-Schmidt), giving the dichotomy: at multiplicity one every class-zero complex either splits or carries the relative-nilpotent endomorphism -- `End = 1` unreachable.  Last open door: middle-term multiplicity >= 2, where matrix homotopies may kill the relative class.  Outer-disjointness trap (P48-style, every width): outer terms sharing a summand force `hom^{+2} != 0`, killing all-`Q` shapes at every multiplicity; admissible width-3 shapes are exactly outer-disjoint with middle `= P^0 + P^{-2}`.  The multiplicity door has one minimal shape: `R -> Q^2 + R -> Q^2`, the first where matrix-valued homotopies match the relative-nilpotent family.  The `(2,1)` stratum is now closed over the quantum host: 47 nilpotent alphas x 2 deltas, 23,647 cases, zero hits, Euler-clean; minimality forces `alpha = u (x) N`, and at invertible `N` the hand count gives `End(X) = 11 - 9 = 2` exactly -- the matrix homotopies do kill the Q-relative class (profile moves `(2,0,2) -> (2,1,1)`) but the surviving class `e_1 - d_1` is the socle difference across the repeated `R`: the obstruction migrates between repetitions and class zero guarantees one always exists.  Migration principle recorded; remaining gap to the full obstruction theorem: a general (all hosts, all multiplicities) proof that some repetition's relative class survives.  Sharpened to a host-level criterion (annihilator channel): the surviving class is always the annihilator endo `(0, [[A',b],[0,0]], delta')`, `delta' in ann(delta)`, whose existence is one linear equation `A' gamma + b delta = gamma delta'` under `alpha A' = alpha b = 0`; `End = 1` needs this unsolvable while `hom^{+2} = 0` forces coverage -- a pure subspace test on the host algebra, so the next stratum is a cheap host search, no engine runs. | [Engine note](notes/2026-08-05-151110-three-term-minimal-pattern-engine-and-first-strata.md); [verification manifest](../../results/phantom-counterexample/three-term-minimal-patterns.json) |
| P50: class-zero presilting and the silting bridge | identification proved/agent; nc-host and designed-host strata verified-computationally; named-question status corrected by literature | The width-3 minimal object is exactly a class-zero presilting complex (or its dual): `hom^i = 0` for `i >= 3` is automatic, so the pattern forces `Hom(X, X[>0]) = 0`.  Silting summands have linearly independent g-vectors, so any hit is automatically non-partial-silting.  This would be a new specialized counterexample, but not the first negative answer to presilting completability: Liu--Zhou arXiv:2302.12502 and Kalck arXiv:2304.08417 already refute the general question.  New host filter: silting-discrete algebras are dead by Aihara--Mizuno (this retroactively re-proves the P48 two-term no-go via AIR).  Noncommutative-end strata closed (nc1/nc2 6184 cases each, nc3/nc4 in manifest): floors RISE to 3 -- asymmetric relations open more solution directions than commutator shifts close.  Fully-designed host V7 (`u^2=0`, `s^3=0`, `ug=hs`, `uh=hs^2`, multiplicity (2,2), off-diagonal gamma): every hand-identified channel verified blocked, engine gives `(6,0,6)` -- the waterbed effect: sealing channels redistributes End, never removes it; ~10 configurations, ~90k cases, floor still 2.  Open proof direction: theta-cone tower for Case-A objects. | [Silting-bridge note](notes/2026-08-05-160216-class-zero-presilting-and-the-silting-bridge.md); [status correction](notes/2026-08-06-011503-presilting-completion-status-correction.md); [nc-host verifier](../../experiments/phantom-counterexample/verify_nc_host_search.py); [V7 verifier](../../experiments/phantom-counterexample/verify_v7_designed_host.py) |
| P51: band objects and the class-zero band hunt | identification proved/agent; obstruction layers proved/agent; nc stratum closed (207,516 cases total) | Over gentle algebras, a simple closed curve with rank-1 local system has self-Homs `k + k[-1]`: exactly the Case-B minimal pattern.  The minimal object exists over a gentle algebra iff some gradable simple closed curve has vanishing signed vertex sum (K_0-class) -- a finite combinatorial condition per algebra.  Proved obstructions: leveled quivers pin every vertex to one degree (kills Liu-Zhou's host); bipartite underlying graphs fix degree parity per vertex (kills all two-vertex gentle algebras); cancellation needs an odd-separation revisit in the cyclic word.  First non-bipartite hand test (triangle + double arrow, dim 10) admits only Kronecker-type bands.  Partner obstruction: interior-intersection symmetry blocks the adapted exceptional partner inside the same gentle model; escape = transport through derived equivalence.  A class-zero band refutes the all-shapes no-go and yields the first genuine minimal object.  Liu-Zhou arXiv:2302.12502 (in library) gives the 3-term presilting non-completable arc -- class (1,-1,1), not ours, but its geometric model is the new engine.  ADDENDUM -- gentle exclusion theorem (sketch/agent + exhaustive corroboration): the band class equals the homological intersection vector, so class zero forces null-homologous = separating, and separating curves have forced line-field winding `2(1-2g) != 0` = ungradable; hence NO class-zero minimal object exists over any gentle algebra (both orientations, every width).  Exhaustive check: all 284 finite-dim 3-vertex gentle algebras, words to length 10, zero hits.  The hunt must leave surface-model algebras entirely. | [Band-hunt note](notes/2026-08-05-161500-band-objects-and-the-class-zero-band-hunt.md); [nc manifest](../../results/phantom-counterexample/nc-host-search.json) |
| P52: phantom rigidity and the Kalck cross-check | proved/agent (one-line proofs); literature cross-check | Kalck arXiv:2304.08417 independently confirms the gentle exclusion (APS 3.7, JSW 4.15: gentle presilting at rank r is silting, at r-1 partial silting; no phantoms behind presilting over gentle algebras).  Phantom rigidity: a phantom contains no silting object (Aihara-Iyama rank count) and hence admits no bounded co-t-structure and no bounded t-structure with length heart -- the minimal-phantom hunt cannot use reduction towers.  Frontier restated: does a nonzero smooth proper dg algebra B with K_0(per B) = 0 admit an object with total self-cohomology 2?  Positive answer on the Krah phantom + adapted partner = same-class pair = the Boundedness attack. | [Rigidity note](notes/2026-08-05-164500-phantom-rigidity-and-the-kalck-crosscheck.md) |
| P53: theta-cone tower and the spherelike identification | proved/agent (LES tower + intrinsic formality); hunt reduced to one embedding question | Tower: cone of theta over a Case-A minimal object is again indecomposable class-zero with End = k but self-Homs in degrees {0,-1,2,-3} -- propagation, not descent; the naive no-go proof fails and the cone leaves the presilting world.  Formality: RHom(X,X) is intrinsically formal, so thick(X) = Holm-Jorgensen T_{+1} (Case B, the band category) or T_{-1} (Case A, negative-CY, no t-structures), unique up to equivalence.  Minimal object = (+-1)-spherelike perfect complex (Hochenegger-Kalck-Ploog) with class zero.  Final form: does T_{+-1} embed thickly in K^b(proj A), A ordinary, with K_0-trivial generator?  Known spherelike examples live over gentle hosts, hence K_0-faithful by the gentle exclusion.  Next strata: skew-gentle/clannish orbifold models where the separating-curve winding obstruction can fail; K_0-theoretic no-go via negative K-theory of T_w. | [Spherelike note](notes/2026-08-05-171500-theta-cone-tower-and-the-spherelike-identification.md) |
| P54: skew-gentle orbifold stratum opened | width-3 sweep + five-term unfoldings closed; class-zero mechanism found; construction gap identified | Circle around two punctures on a skew-gentle orbifold model is gradable (puncture winding 1) and has identically-vanishing K_0 class (loop letters cancel every vertex pairwise) -- the first structural class-zero mechanism.  Host 1 (I={ab}) width-3 sweep: 38,371 cases, floor (2,1,1), zero hits.  Host 2 (I={ab,bc}) five-term unfoldings: same-tag = C + C[-1] (decomposable), mixed-tag class nonzero (chi = 4 = Euler check; new general-length chain engine validated both ways).  Epsilon-turn analysis: invertible turns contract, degenerate turns disconnect -- the naive unfolding cannot glue; the true circle object needs the Burban-Drozd triple construction of arXiv:2212.10369 (now in references/). | [Orbifold note](notes/2026-08-05-190000-skew-gentle-orbifold-stratum-opened.md) |
| P55: radical-square-zero exclusion theorem | proved/agent | Any algebra with rad^2 = 0: minimal complexes = representations of the separated quiver unrolled over Z; each indecomposable lives in one component where degree signs are coherent, so class zero forces the zero complex.  No minimal object, class-zero presilting, or class-zero spherelike over any rad-square-zero algebra.  Closes P54 Host 2 (its unrolled component is D~5) and proves the observed decompositions were necessary.  Hypothesis correction: needs bipartite underlying quiver (dual numbers break it via the loop; odd cycles kill sign coherence -- same parity mechanism as P51's bipartite layer).  Design outcome: the punctured-triangle host (a:1->2, b:2->3, c:3->1, I={ab,bc,ca}, Sp={1,2}) has an odd cycle and c eps_1 a != 0 keeps split rad^2 alive with quantum-host-style sum relations; circle word eps_1 a eps_2 a^{-1} is junction-free.  Sharpest candidate host; engine next. | [Rad-square-zero note](notes/2026-08-05-194500-radical-square-zero-exclusion.md) |
| P56: covering criterion; P54 class claim corrected | proved/agent; punctured-triangle strata closed (124k cases, explained); twice-punctured disk proved dead | Skew-gentle = Z/2-skew-group of gentle on the branched double cover.  Minimal object exists iff the cover has an essential curve c with winding 0, c disjoint from sigma c (lambda^2 != 1 if isotopic), zero crossings with branch-through arcs, anti-balanced crossings on swapped arc pairs; then End*(Ind X) = k + k[-1] and class = 0 automatically.  CORRECTION: P54's identical-cancellation claim was wrong (eps-calculus double-counts special vertices); the simple circle has class != 0, explaining all empty sweep profiles.  Twice-punctured disk dead (annulus cover: core curves must cross fixed arcs).  Live: orbifold annulus with two cone points -- cover has chi = -2 and curves avoiding both fixed arcs. | [Covering note](notes/2026-08-05-210000-covering-criterion-and-p54-correction.md) |
| P57: torus-cover reduction and the bipartite wall | proved/agent; three hosts closed by hand | Covering criterion reduced to word conditions over the gentle cover B: band b gradable, class coeffs zero at fixed vertices and anti-balanced on free pairs, Hom*(X_b, X_sigma-b) = 0 (engine-checkable = disjointness).  NEW WALL: bipartite cover graphs are unsatisfiable (free pairs always share a part via sigma-symmetric paths from a fixed vertex); non-bipartite needs a downstairs odd arc-cycle enclosing one cone point + inner boundary.  Hosts closed: 4-arc annulus (bipartite), loop-arc (self-loops impossible in admissible dissections), 6-arc triangle cover (odd cycle band-impassable).  Next: programmatic enumeration of small orbifold-annulus dissections with the three filters. | [Torus-cover note](notes/2026-08-05-223000-torus-cover-reduction-and-bipartite-wall.md) |
| P58: skew-group band hunt -- triangle walls, pentagon bricks | closed strata/agent+engine; deep strata closed | Word-level pipeline over gentle twin-sheet hosts (engine: honest arrow morphisms, calibrated on Kronecker bands).  Twin-triangle families closed: 48+24 hosts, first anti-balanced words at length 16 (48 of them), all End^0 = 3 with Hom(X,sX) != 0 -- single w-tilde forces passage-letter reuse.  Saturation theorem: two full w-tildes on triangles impossible (gentle + all vertices saturated => infinite-dim).  PENTAGON BRICKS: 96 one-cross hosts give 4 bricks with End* = {0:1,1:1} -- the exact minimal-object End profile; 288 two-cross hosts give 48 bricks; ALL have dim Hom*(X, sigma X) = 2 or 10 (curve meets its sigma-image).  Two escape routes closed: sigma-letter-disjoint words don't exist at len<=18 (0/522); orientation-reversing isotopic curves (sigma w ~ rot(rev-inv w), lambda^2 != 1) can NEVER be anti-balanced -- position involution has 2 branch fixed points, C even, coeff(sigma v) = +coeff(v): theorem, any host, any length.  Remaining: asymmetric curve with i(gamma, sigma gamma) = 0 (even, no parity obstruction) -- length-20 sweep + richer hosts (2 w-tildes + 2 cross-pairs on pentagons, non-saturating). | [Band-hunt note](notes/2026-08-05-185700-skewgroup-band-hunt-pentagon-bricks.md) |
| P58b: sigma-intersection wall across six families | closed strata/engine; proto-theorem stated | Deep sweeps: two-cross pentagons len 20 (116 bricks), 2/3/4-w-tilde pentagon families (96/288/768 bricks, the last on the hyperelliptic-torus-like 4-branch cover at len 16).  ALL 1220 bricks have dim Hom*(X, sigma X) = 2, one sigma-orbit of intersections in degrees {0,1} (degree pair {d,1-d} forced by sigma-equivariance).  Proto-theorem: disjoint gamma, sigma-gamma with anti-invariant class bound a region; quotient winding-0 forces disk-with-2-cone-points => annulus cover => symmetric case => dead by C-parity.  Remaining gap: regions with inner boundary (mu(inner) marked-point count).  Next: finish the HKK winding case analysis or build the host the gap prescribes. | [Band-hunt note](notes/2026-08-05-185700-skewgroup-band-hunt-pentagon-bricks.md) |
| P59: explicit Liu--Shen witness and deformation obstruction | proved/agent; exact rational inputs verified-computationally | In characteristic zero, the projected thin module H has self-Hom dimensions `(1,5,9,5)` in degrees 0,1,2,3, no other self-Homs, and a completed deformation hull surjecting onto `k[[s,t,u,v]]`. The projected vertex simples and projectives have the profiles in the linked note and infinite-dimensional completed deformation hulls. | [Projection note](notes/2026-09-25-124915-liu-shen-projection-boundaries.md); [certificate manifest](../../results/phantom-counterexample/liu-shen-projection-boundaries.md) |
| P60: Liu--Shen projected-projective single-cone obstruction | proved/agent | In the ungraded characteristic-zero Liu--Shen phantom, put `Q=pi(P_1+P_2+P_3)`. For every integer p, X,Y in add(Q), and map `X->Y[p]`, no nonzero direct summand of its cone is presilting. Individual internal shifts among the summands of X or Y are outside this statement. | [Projection note](notes/2026-09-25-124915-liu-shen-projection-boundaries.md#all-homogeneous-single-cones-of-the-projected-projectives) |
| P61: persistent positive self-Homs under Liu--Shen regrading | proved/agent | For every integer m in characteristic zero, the regraded projections of S_1,S_2,S_3 have degree-three self-Hom subspaces of dimensions 20,52,11, and the regraded projected H has a degree-one self-Hom subspace of dimension 2. Its nonzero identity also witnesses nonvanishing of every phantom P_m. | [Projection note](notes/2026-09-25-124915-liu-shen-projection-boundaries.md#nonvanishing-and-regrading) |
| P62: weightwise Euler obstruction to regrading | proved/agent | In the residual of a full-rank internally graded exceptional sequence over a split directed algebra, every graded perfect object has zero graded K_0 class. Every nonzero such object without negative self-Homs has positive odd weight-zero self-Hom and stays non-presilting under `(p,w)->p+2mw`. Separately, a graded perfect class-zero object over a finite-global-dimension bound-quiver algebra with exactly two self-Hom dimensions has its nonidentity class in weight zero. | [Graded Euler proof](notes/2026-09-25-132335-weightwise-euler-obstruction.md) |
| P63: class-zero objects with finite obstructed deformation hulls | proved/agent; rational inputs for n=2,...,6 verified-computationally | In characteristic zero, for every n>=2 an explicit algebra A_n of dimension 2n+7 and global dimension two contains a class-zero brick X_n with self-Hom dimensions `(1,1,1,1)` in degrees 0,...,3 and zero otherwise. Its completed deformation dg algebra is `k<<t,u,v>>`, degrees `(0,-1,-2)`, `du=t^n`, `dv=0`; its degree-zero hull is `k[t]/(t^n)`. Ordinary-simple realization remains open. | [Construction and proof](notes/2026-09-25-132335-fatpoint-projection.md); [finite certificate](../../results/phantom-counterexample/fatpoint-projection.md) |

The input Han counterexample remains owned by
[`han-counterexample-paper-review`](../han-counterexample-paper-review/LEDGER.md).

## Current opportunities

- For Extension, investigate an ordinary finite-dimensional marked
  realization of P63's explicit dg algebra with `du=t^n`, `dv=0`.
  Its finite degree-zero hull and bounded categorical self-Ext are proved;
  preserving the negative cells at an ordinary simple is the remaining
  condition. This is distinct from the Pagoda model's `dv=[t,u]`.
- For Boundedness, simultaneous design using internal regrading must
  include negative odd weight-zero self-Homs from the outset (P62).
  Reassigning weights to nonnegative residual objects cannot work.
- For the Liu--Shen model, seek a nonzero presilting object through mixed
  shifts or iterated cones. Every object is built from the three projected
  simples by two successive extensions with arbitrary shifts and
  multiplicities, using the three radical layers of the ordinary algebra.
  This is a construction bound, not a finite search bound. Any new
  Extension candidate must avoid both the relation-count obstruction and
  the explicit four-parameter deformation family of P59.
- Rebuild target selection without a KLS-materiality filter.  Audit sourced
  named conjectures by: exact finite failure certificate, weakest unresolved
  hypotheses, separation from known counterexamples, constructional degrees
  of freedom, and feasibility of proof or exact QPA verification.  Prefer a
  small certifiable algebra over a large geometric realization when both can
  express the same failure pattern.
- Use unrestricted finite-dimensional-algebra synthesis around the best
  targets: one-point extensions and coextensions, triangular and block matrix
  algebras, relation and trivial extensions, skew/orbit constructions,
  endomorphism rings, idempotent gluing, deformations, and exact quiver search
  are all live.  KLS folding, partial resolutions, and invisible components
  are optional operations in this larger library.
- P34 finishes and demotes the marked-KLS canonical-object calculation:
  `Theta=RHom_A(DA,W)` is nonzero, so `W` is not a witness.  Reopen that
  family only for a genuinely different perpendicular object or a proof that
  the localized relative dualizing module fails to generate.  The default
  `GF(41)` seed fails Krah generality and is only an engineering diagnostic.
  Exact KLS computations must use the certified
  `GF(1009)` configuration or a separately verified characteristic-zero
  instance.
- The Extension Conjecture remains globally live.  P36 requires a successful
  attachment to couple an early relation block and radicalize the surviving
  marked socle class.  P37 supplies a stronger non-KLS starting point: the
  Pagoda simple already has finite `H^0` deformation hull, but central slicing
  is impossible.  P40 closes every nilpotent cutoff of the minimal
  marked-theta model and the clean zero-pairing acyclic `A_2` unfolding.
  P41 adds the reusable drift-swallowing tail (`Z_lambda` never returns to
  the marked vertex) and closes the coherent single-bridge quantum-exterior
  funnel and the one-sided noncentral Pagoda slices.  P42 adds the parity
  lemma (even projectives force odd syzygies of `S_x`, so landing in the
  even-dimensional pure-`y` category needs an odd-dimensional projective),
  closes the two parity-fixed odd-`P_x` families (sparse-odd, all 1009
  `mu`; twin two-bridge, two full parameter lines, 2017 cases; growth
  everywhere), and records the covering-current pattern: every diamond-
  forced kill in a `c`-direction spawns one more `x`-ender than the design
  covers.  The two-vertex full-width `L_q`-corner architecture is
  conjecturally dead.  P43 closes the three-vertex routings as well: the
  mirror-corner and scatter families land in a new bounded-ladder class
  (transport match forced by the diamonds), and sink gadgets dissolve the
  parity obstruction and absorb kills debt-free yet leave the funnel core
  invariant on the full closed `t`-line.  The whole drift-corner transfer
  architecture (marked loop + quantum-exterior corners + sinks) is now
  conjecturally dead via the P43 conservation statement; the live moves
  are (i) prove that statement (ILP-trace style) as the closing theorem,
  (ii) leave this architecture for genuinely different corners or
  transfer functors.  Unrelated local and bound-quiver algebras remain
  fully eligible.
- Numerical GARC and Auslander's Condition remain globally live outside the
  anti-canonical phantom compiler closed by P19.  Any candidate must be
  novelty-audited against Liu--Schulz, Double Nakayama, and standard tensor or
  moving-support variants; P18 shows why a removable extra factor does not
  count.
- Yamagata's conjecture remains live outside P11, P28--P33, and the exact
  cyclic forms in P35.  A new cover attempt needs several rationally permuted
  arrow colours or a non-cover return mechanism; splitting a group algebra or
  descending the one-arrow cover cannot produce fixed-rank growth.
- For Boundedness, the current sufficient target is **any nonzero
  presilting object** in the total orthogonal of a full-rank presilting
  exceptional collection. The
  [oversized-presilting transfer](../boundedness-counterexample/notes/2026-08-24-124452-oversized-presilting-transfer.md)
  then supplies an ordinary finite-pd self-orthogonal module with excess
  summands. P46's minimal phantom object with an adapted partner is a
  narrower sufficient mechanism, not an equivalent formulation of the
  whole target. An object shift cannot change its self-Hom degrees.
  The old module-side drift, tangent, branch-counting, and mutation
  obstructions keep their stated scopes. Any witness over the drift
  architecture still needs a field where `-q` has infinite order and an
  all-degree proof of cross-vanishing.
  P38 says any v2-style tilting deformation must cross the singular wall
  and cancel the first degree-two or degree-three return while retaining
  the projective-injective count.  P12, P15, and P24--P25 still close only
  specified Krah/KLS orbit, periodicity, Boundedness, and Wakamatsu
  constructions.  Unrelated Frobenius, exact-category, and module-heart
  constructions remain eligible.
- Keller's singular-Hochschild route is still the explicit P13 bracket test,
  but it has lower expected value until a concrete brace-level mismatch is
  visible.  The graded dimensions and products alone cannot refute it.

## Corrections and durable obstructions

- `K_0(D_sg(A))=0` makes the KLS Cartan matrix unimodular at infinite global
  dimension.  This refutes an unnamed converse, not the Cartan determinant
  conjecture, whose hypothesis is finite global dimension.
- The KLS example does not automatically decide tau-Han, Keller's
  singular-Hochschild conjecture, or the periodicity conjecture.  P7 now
  decides FDC, GSC, ARC, Nakayama, GPC, and TC1 positively for the exact
  original algebra; TC2 is inapplicable because it is nonselfinjective.
- Full `K_n`-regularity refutes the direct noncommutative dimension-zero
  analogue of Vorst's implication, not Vorst's commutative conjecture.
- P4 is mathematically exact, but it uses the already published Krah--Kalck
  object.  Do not describe it as a new counterexample, speculate that the
  authors missed it, or use it to close this campaign.
- P5 is a categorical counterexample pattern only.  Smooth proper ambient
  realization does not make an object the derived endomorphism of an ordinary
  simple, and the canonical fold sequence forces every nonprojective fold to
  have nonzero self-extensions in all positive degrees.
- P6 remains an exact compiler, but P8 closes its one-periodic Extension test
  positively without determining all higher `A_infinity` operations.  The
  odd Laurent element is not a Hochschild-central or bimodule-periodicity
  class; only its signed one-sided multiplication is used.  The candidate is
  unprotected through a projective-fold return channel, showing that
  Armenta's protected-corner theorem was not the reason for its infinite Ext
  tail.
- Finite-order pure twists and standard Nakayama-times-rigid repetitive
  twists do not preserve the presilting vanishing of Krah's object after
  folding (P9).  The skew dual-number realization is IG, not generally
  self-injective; a twisted trivial extension by `D Gamma` belongs to the
  Serre-twisted repetitive case.
- P12 supersedes P9's residual "exotic repetitive automorphism" gap on a
  very-general configuration.  It uses Hu--Krah's full autoequivalence
  classification and the direct-sum orbit formula.  It does not rule out a
  special configuration with extra autoequivalences or a non-orbit compiler,
  and it makes no blanket Hom-finiteness claim for arbitrary non-Gorenstein
  singularity categories.
- Xi--Zhang's refutation of SPC does not invalidate P9 or P12: their
  conclusions concern whether Krah's particular presilting object survives
  specified orbit realizations. It does remove SPC from the campaign's pool
  of unresolved named conjectures. The Xi--Zhang module is not
  self-orthogonal, so it does not transfer to the Boundedness target.
- Period two does reach the Extension antecedent with 92 loops, but zero Euler
  characteristic is not enough to make the Koszul dual bounded.  P10's direct
  bar summand forces an infinite Ext tail without knowing the higher
  multiplications.  Do not invest in an explicit presentation or QPA
  resolution of this very large closed candidate.
- The ungraded self-Ext formula in P11 is exact for modules obtained by
  forgetting a Happel grading.  It is not an assertion that the entire
  ungraded stable category is the naive orbit category.  The sheaf return
  bound also does not extend formally to numerically invisible derived
  complexes, whose Euler pairings may vanish.
- P13 corrects any suggestion that the periodized phantom is invisible to
  Hochschild cohomology: only its Hochschild homology vanishes.  Keller's
  canonical comparison is already a graded-algebra isomorphism over `C`;
  the conjecture asks for its `B_infinity` lift.  Chen--Li--Wang's known
  preservation routes do not presently cover the KLS partial-resolution
  quotient.
- Zero triangulated `K_0` is not by itself a symmetric-stable obstruction:
  P14 gives a nonsemisimple symmetric algebra with unimodular Cartan matrix.
  It is the combination with one-periodicity that rules out a selfinjective
  realization of the exact KLS category.  For longer folds, do not iterate
  P7's short Hom-resolution proof without internal Ext exactness; use P14's
  generator--Gorenstein-projective lemma instead.
- Periodicity of all stable objects is not the conclusion of the Periodicity
  Conjecture.  P15 separates twisted bimodule periodicity from genuine
  periodicity: the associated stably inner automorphism must have infinite
  order in `Out(B)` to produce a counterexample.
- Numerical triviality does not imply eventual Serre-orbit orthogonality on
  the Krah surface.  P16 gives explicit infinite self-Ext tails for every
  currently known phantom-object family; the extreme hyper-Ext terms must be
  checked before using Euler cancellation as evidence for GARC or Auslander's
  Condition.
- An ample twist cannot produce eventual orbit orthogonality for any nonzero
  perfect object (P17), independently of numerical invisibility.  Keller's dg
  orbit algebra is not an ordinary selfinjective realization, and no
  admissible repetitive automorphism realizes the ample twist on the Krah
  surface.
- The P18 twisted-Kronecker algebra really does refute numerical GARC and AC,
  but its Krah factor is formally removable.  It belongs to the already known
  Double Nakayama/Schulz parameter-drift mechanism and must not be reported as
  a genuinely new counterexample or campaign completion.
- P19 supersedes P16's extremal-torsion opening.  There is no nonzero
  all-torsion-cohomology object in the Krah phantom, and the permanent middle
  hyper-Ext column forces an infinite anti-canonical self-Ext tail for every
  remaining nonzero object.  This is a module-family obstruction, not a proof
  that `T(Gamma)` satisfies GARC globally.
- P20 corrects the tempting use of ambient smoothness in the Extension route.
  The full generator algebra is smooth but unaugmentable; the augmented brick
  corner is nonsmooth and has a nonproper Koszul dual.  Nonproperness does not
  by itself imply that its degree-zero completed Maurer--Cartan algebra is
  infinite; P21 supplies the additional Golod--Shafarevich argument that does
  so for `F_i`.
- P21 supersedes the former request to compute the higher products of `F_i`.
  Its 254 tangent generators and at most 1735 obstruction relations are far
  below the complete Golod--Shafarevich finiteness threshold.  The formal hull
  is infinite-dimensional for every possible minimal `A_infinity` structure
  compatible with the exact self-Ext dimensions.
- P22 closes the tempting inference that the rigid ambient line bundles
  `O(F)` and `O(2F)` should have isolated projections.  Their projections are
  shifted curve-supported objects, and the Picard directions survive.  It
  also closes the proposed multi-object repair: a finite joint hull would
  force every one-vertex hull to be finite.
- P23 corrects the use of Cummings's bounded-tensor criterion as the only
  available injective-generation route.  Its boundedness hypothesis really
  fails for KLS, but a uniform cohomological injective-dimension argument
  proves the conjecture anyway.  This does not decide the marked enlargement.
- P24 separates full self-orthogonality from presilting.  Krah's negative
  self-Hom prevents a stalk-module realization, and a raw excess of
  presilting summands is not Enomoto's Boundedness Conjecture.  The Yamagata
  width estimate does not exclude rank-zero, self-Euler-zero presilting
  complexes.
- P25 prevents using a large silting complement as a Wakamatsu module.  The
  complement is noncompact, its coheart is not automatically abelian, and
  passage to the degree-zero endomorphism algebra loses the load-bearing
  negative dg class.
- P26 corrects a left/right-adjoint error: `i^!DA=DQ` controls the local dg
  category but not perpendicularity to `DA` after restriction.  The latter
  uses `i^*DA`, equivalently the localized relative dualizing module.  Its
  nonvanishing cannot be read from a finite-width periodic Tor page, and its
  exact costalk formula retains a dual contribution from the exceptional
  block.  Local one-periodicity also rules out using `W` for Big FDC.
- P27 closes the full rigid Cremona/Weyl family, not only the ten original
  divisors.  Every `j_*O_C(a)` on a geometric `(-1)`-curve is exceptional
  before projection, but projection creates too many tangent generators
  relative to obstruction relations for every integer twist.
- P28 supersedes P11's former degree-eight return bound and removes amplitude
  as an escape for nonzero rank.  Twisted trace forces degree seven for every
  nonzero-rank perfect complex.  The only remaining Yamagata stratum is
  genuinely derived and rank zero; locality is automatic when such an input
  is exceptional.
- P29 closes the most concrete part of that residual stratum.  Rank
  cancellation does not kill anti-bicanonical scalar classes inside the
  nonfull exceptional block: its degree-two cell differentials cannot make a
  raw degree-one scalar map null-homotopic.  Remaining rank-zero candidates
  must lie outside this block.
- P30 sharpens the distinction between one-periodicity of the KLS singularity
  category and periodicity of its diagonal.  The odd Laurent morphism is not
  a Hochschild-central unit; its square is, and yields exact eventual
  bimodule period two.  Since `A` is nonselfinjective, it is not a periodic
  algebra in the standard degree-zero sense.  FAC and derived delooping are
  positive for this exact algebra, not resolved universally.
- P31 closes the strongest reduced-rational support test precisely where the
  usual deformation shortcut disappears: `P(O_C)` is constant as `C` moves
  in its linear system, yet its tangent/relation imbalance is uniformly too
  large.  Passing to a nonreduced multiple of a `(-1)`-curve creates extra
  degree-zero endomorphisms rather than a finite obstructed brick.
- P32 closes the first attempt to kill the projected line bundles' Picard
  motion by joining them in an extension.  The extension is a new bounded
  nonnegative brick, but it is still a vector bundle on the same integral
  genus-ten curve and retains all ten scalar Picard directions.  Do not use
  its untwisted two-cell filtration as an exact self-Ext calculation.
- P33 makes the quantifier over all geometric `(-1)`-curves only on the
  countable very-general Krah locus.  On a surface satisfying merely the
  published finite generality list, retain the explicit acyclicity
  hypothesis `H^*(O(C-2K_X))=0`.  This closes an exceptional mutation
  family, not all rank-zero or nonexceptional Yamagata inputs.
- P35 rules out the proposed nonsplit shortcut on the exact cyclic cover, not
  all Galois constructions.  The factorization of `k Z_r` is irrelevant to a
  smash product with `(k Z_r)^*`, and genuine descent adds cross-Ext terms.
- P36 and P37 are complementary Extension obstructions.  The first says an
  uncoupled ordinary funnel retains its starting simple in the fourth
  syzygy; the second says central finite-dimensional reduction of a genuine
  finite-`H^0` dg model restores an infinite tail.  Neither is a global
  positive theorem for the Extension Conjecture.
- P38 corrects the interpretation of the v2 pair: both modules have
  projective dimension one and together form a tilting module.  Any
  same-rank Boundedness completion must destroy perfectness rather than merely
  adjoin a projective-injective.
- P39 closes every vertex corner of the two fixed Iwanaga near misses.  It
  also closes nonzero diamond coefficients and the two minimal one-point
  repairs.  It does not close more strongly coupled relation deformations or
  attachments that preserve the repaired permutation while recreating an
  early Auslander violation.
- P40 closes only the displayed minimal marked-theta closures and clean
  zero-pairing `A_2` unfolding.  Its periodic/split-return dichotomy is not a
  positive result on the Extension Conjecture and does not exclude a
  nonperiodic donor, a genuinely coupled reverse pairing, or an unrelated
  algebra.
