# Ledger history preserved during compaction

Date: 2026-10-07T08:01:27+09:00
Agent: claude (refactor helper)
Type: historical handoff; no new mathematical evidence

On 2026-10-07 the ledger was compacted to a present-facing record after the
open-resolution campaigns moved here from `homological-implications`. This
note preserves the whole former ledger (1,136 lines, as of commit
`993c99b3c`) verbatim: the dated owner-direction diary, the per-target
resolution narratives, the target-selection exclusion tables, the former
selection-boundary text and the audit record. Only relative link paths were
adjusted for this note's location; the text is unchanged.

This is not current authorization. Read [LEDGER.md](../LEDGER.md) for current
owner direction and eligibility rules, [CLAIMS.md](../CLAIMS.md) for current
claims and [SETTLED-CONJECTURES.md](../SETTLED-CONJECTURES.md) for the
settled-conjecture index.

Numbering caution: several labels below use an older umbrella numbering
(for example `paper-conjecture-resolutions:30` for current claim 32, and the
mistaken `global-jordan-holder:9` and `global-jordan-holder:8` for current
claims 12 and 26). The link anchors and titles give the current claim. The
open-resolution campaign record cites old `homological-implications`
184--216, now claims 40--72; see the
[split note](../../homological-implications/notes/2026-10-07-075440-thread-split.md).

## Former ledger (verbatim)

# Thread: paper-conjecture resolution umbrella

Status: active (fresh full-resolution campaign)
Active mode: full-resolution campaign with delegated target selection
Last updated: 2026-10-03T17:31:18+09:00 by /root (global JHP thread extraction)
Claim catalog: [`CLAIMS.md`](../CLAIMS.md)
Brick-related status overview: [conjectures around bricks](../../brick-conjectures/LEDGER.md)
Settled-conjecture index: [`SETTLED-CONJECTURES.md`](../SETTLED-CONJECTURES.md)
Active state: Xing derived-closure conjecture open; admissible targets descend to Brauer graph orbit algebras, with a certified obstruction to unrestricted ascent

## Absorbed open-resolution campaigns (2026-10-07)

The September 27--28 open-resolution campaigns, run inside
`homological-implications`, moved here on 2026-10-07 with their record
[OPEN-RESOLUTION-CAMPAIGN.md](../OPEN-RESOLUTION-CAMPAIGN.md). Their 33
results are claims 40--72 (old `homological-implications` 184--216; see the
[split note](../../homological-implications/notes/2026-10-07-075440-thread-split.md)).
Evidence notes stay in `../homological-implications/notes/`. The
twenty-eighth campaign finished with claim 72 (Xin–Zhang Question 4.17,
negative) and claim 71 (nonsplit square-zero silting lifting, intermediate).
Another such campaign requires owner renewal; audits stay deferred.

## Paper attribution — 1 October 2026

Chen reports the ordinary derived/sub-derived delooping comparison and new higher-k counterexamples. The newer Xing paper supplies compatible covering and geometric-equivalence results but does not settle unrestricted derived closure. Darpö–Iyama Question 6.3 must be distinguished from our resolved Conjecture 6.2.

Statement and version comparisons: [delooping](../../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#delooping); [brickchain](../../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#brickchain); [xing](../../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#xing); [near-misses](../../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#near-misses). Proofs were not audited in this update.

## Owner direction

The owner transferred the global Jordan–Hölder investigation and its manuscript
work to [global-jordan-holder](../../global-jordan-holder/LEDGER.md) on
2026-10-03. That thread owns the categorical criterion, Schur-closure
equivalence, Artin consequences, examples, and Gorsky–Williams JHP application.
Its claim catalog and proof notes are canonical; this umbrella retains the
campaign outcome in [SETTLED-CONJECTURES.md](../SETTLED-CONJECTURES.md).

The formerly allocated Marczinzik Serre-formality conjecture has now been
[refuted in its recorded signed interpretation](2026-09-28-074706-signed-serre-formality-counterexample.md)
by the homological-implications campaign (Claim 39). A 33-element lattice
algebra is combinatorially Serre formal but not Serre formal in
characteristic two. Its full constructing-agent proof and author-checked
integer certificate are preserved without independent audit or lead recheck.
The literal unsigned source premise is not satisfied, and bare fractional
Calabi–Yau periodicity is not addressed. The current Xing allocation below
continues separately.

Current target selection follows standing research conventions: only
conjectures already recorded in the repository may be selected. The earlier
permission below to discover new conjectures externally is superseded.

On 2026-09-13 the owner authorized a fresh resolution campaign, including
searching for new conjectures, and subsequently instructed the campaign to
move to the next conjecture. Target selection remains delegated under the
standing eligibility rules. Li--Zhang is released with its finite-dimensional
restriction proved/agent in [Claim 36](../CLAIMS.md#36-finite-dimensional-complexified-gentle-real-algebras-have-the-listed-forms);
its infinite-dimensional algebraic descent gap remains open in the
[previous checkpoint](2026-09-13-095117-li-zhang-finite-dimensional-descent.md).

The owner then released the symplectic target as too geometric and requested
conjectures in representation theory proper. Its
[correction](2026-09-13-104404-symplectic-cell-orbit-obstruction.md)
is retained as Claim 37, without counting it as a conjecture resolution.
Future selection requires substantial algebra/module content, rather than
quiver language alone; see standing research conventions.

The newly selected target is Bohan Xing, *Two-term tilting complexes of
biserial fractional Brauer graph algebras*, arXiv:2605.27738v1,
Conjecture 1.3 (TeX lines 452--458): every basic algebra derived equivalent
to a biserial fractional Brauer graph algebra is again in that class.
The scope is finite-dimensional algebras over an algebraically closed field,
all characteristics, both admissible and non-admissible cases. The paper's
tilting-discrete result is already known and is not the campaign target.
The renewed citation audit completed on both providers and returned only
Xing's invariants paper, arXiv:2604.06557v2, which still calls closure
conjectural. No full settlement was located.

The [first attack](2026-09-13-105917-xing-cyclic-cover-reduction.md)
proves a structural reduction for arbitrary tilting complexes over admissible
sources: every derived target admits a free cyclic Nakayama action whose
orbit algebra is an ordinary Brauer graph algebra. This does not assume
mutation-connectedness. [Claim 38](../CLAIMS.md#38-admissible-derived-targets-have-brauer-graph-orbit-algebras)
also records that this cover structure alone is insufficient: an explicit
12-dimensional self-injective cover is not even stably biserial. QPA checks
its radical layers and the obstruction over Q, GF(3), and GF(5).
This is an obstruction to unrestricted ascent, not a counterexample to Xing.
The remaining step is to establish a compatible homogeneous presentation
using the stably-biserial condition satisfied by actual derived targets.
Non-admissible stabilizers remain outside this reduction. The full conjecture
is open and no settled-conjecture entry is added.

The mandate permits proofs, literature, and exact computations, with eligible
pivots. Success means an agent-produced proof of the full selected conjecture
or a certified substantive counterexample, not an existing literature
resolution or a removable edge case. Return on resolution, a precise durable
obstruction, owner dependency, or clearly diminishing expected value. No
manuscript editing is allocated.

The dated checkpoints below preserve earlier allocations and outcomes; their
allocation language does not supersede this alignment instruction.

The September 3 historical allocation selected the formal conjecture in
René Marczinzik’s appendix to Kleinau, arXiv:2603.23354v1,
`main.tex`1710–1713, on combinatorial versus periodic Serre formality of
finite lattice incidence algebras. The [original census](2026-09-03-082930-kleinau-marczinzik-serre-formal-lattice-census.md)
explicitly adopted signed projective hits for the Coxeter matrix, correcting
the source’s incompatible unsigned wording. It tested the stalk/perfection
condition as well as periodicity. That finite check through 15 lattice
elements over GF(2), GF(3), GF(5), GF(7), and GF(101) remains valid at its
recorded evidence level; it did not resolve the unrestricted conjecture.

Claim 39 now refutes that signed interpretation in characteristic two using
a 33-element lattice. In particular, the periodic Serre-formality target
includes Serre formality; the shorthand periodicity-only sentence in the
old record must not be read as a claim about bare fractional Calabi–Yau
periodicity. The [new exact-scope note](2026-09-28-074706-signed-serre-formality-counterexample.md)
preserves both source boundaries and the complete author argument.
The current forward-citation queries resolved the correct source and
returned zero citing works; no exact prior closure was located within the
recorded search coverage. No independent audit or owner checking is claimed.

As of 2026-08-22, the owner delegated exact target choice to the campaign with
the standing goal of solving any conjecture the campaign selects.  The latest
campaign has returned successfully on Claim [35](../CLAIMS.md#35-zig-zag-principal-quiver-grassmannians-have-the-conjectured-deepest-fiber).  Fedotov--Feigin's formally
labelled Conjecture 5.6 in *PrIncipal quiver Grassmannians: conjectures*,
arXiv:2512.09731v1, asserts that for alternating `A_n` the deepest principal
quiver Grassmannian of expected dimension is carried by

```text
M^2 = (direct_sum_{i=1}^{n-1} U(i,i+1))
      direct_sum (direct_sum_{i=1}^n S_i^2),
```

and has `2^(n-1)` irreducible components of dimension `2n-1`.  For every
nonprojective interval `U`, this proposed module satisfies
`dim Hom(U,M^2)=dim U+1`.  A minimal Bongartz Hom-order witness against a
degeneration to `M^2` must embed, and its incidence family has dimension at
least `2n`; hence a representation has expected-dimensional fiber exactly
when it degenerates to `M^2`.  At `M^2`, the edge incidence equations are the
independent monomials `x_a y_a`, giving the asserted component count and
dimension.  The proof is recorded in
[`2026-08-22-172713-fedotov-feigin-zigzag-components-proof.md`](2026-08-22-172713-fedotov-feigin-zigzag-components-proof.md).
The internal registry contained only the different Conjecture 5.3.  The
identified forward paper arXiv:2607.20336v1 explicitly leaves the flat locus
open, and targeted current searches found no exact prior settlement.  This is
an agent-produced full-scope proof and meets the campaign return condition.
No target is currently allocated.

The preceding campaign returned successfully on Claim [34](../CLAIMS.md#34-incoming-semibricks-determine-bounded-torsion-classes).  Treffinger's
formally labelled Conjecture 3.19 in *Scattering diagrams for Artin algebras*,
arXiv:2608.04233v1, asserts that every bounded torsion class `T_l` is determined
by the two semibricks labelling the incoming and outgoing Hasse arrows.  For
the restriction `tors_l A -> tors_{l-1} A`, every fiber is in fact a power-set
lattice: its independent coordinates are exactly the length-`l` bricks which
lie in the fiber maximum but not its minimum.  Induction up the restriction
tower makes `tors_l A` strongly coatomic.  Given distinct `P,Q`, a lower cover
of `P` above `P meet Q` then has a brick label in `S^-_P` but not in `S^-_Q`.
Thus the incoming semibrick alone determines the bounded torsion class, proving
the conjecture at full scope for every Artin algebra and every length bound.
The proof is recorded in
[`2026-08-22-151246-treffinger-semibrick-determination-proof.md`](2026-08-22-151246-treffinger-semibrick-determination-proof.md).
An uncapped Semantic Scholar/OpenAlex audit found one forward citation, which
does not address the conjecture.  This is an agent-produced proof and meets the
campaign return condition.  No target is currently allocated.

The preceding Herschend--Iyama--Oppermann Conjecture 6.9 campaign was released
as open.  Coxeter-orbit positivity is only a numerical necessary condition and
does not realize a module; the higher-preprojective and self-extension routes
both require an existence or finiteness theorem absent from the general
`n`-representation-infinite hypotheses.  All explicit non-tame families found
in the current source trail already carry regular modules and hence have no
counterexample value.  The exact obstruction and conditions for a worthwhile
resumption are recorded in
[`2026-08-22-151204-hio-higher-regular-module-obstruction.md`](2026-08-22-151204-hio-higher-regular-module-obstruction.md).

The preceding magnitude campaign has moved to
[`magnitude-module-categories`](../../magnitude-module-categories/LEDGER.md).

As of 2026-08-20, new campaign targets must belong to representation theory
of algebras: for example modules over finite-dimensional or Artin algebras,
homological representation theory, tilting and tau-tilting theory, or related
cluster and derived categories.  Group representation theory by itself is
outside the target-selection scope.  Existing results such as Claim [26](../CLAIMS.md#26-millers-solvable-subgroup-detection-conjecture-is-true) retain
their evidence status, but do not set the scope for subsequent selections.

As of 2026-08-20, target selection is restricted to statements formally
labelled `Conjecture` in their source papers unless the owner explicitly says
otherwise.  Statements labelled `Question` or `Problem` and informal prompts
are ineligible even when they have a precise yes-or-no reading; they are often
lower-commitment observations which the authors have not developed.  They may
still be used as background or proof ingredients.  Historical resolutions of
questions and problems remain recorded with their original provenance but do
not weaken this rule for future selection.

As of 2026-08-20, the local literature catalog is not the target pool.  It must
be checked first for deduplication and existing availability, but target
discovery should also search current public literature, including papers not
yet present in the repository, and may fetch promising arXiv sources for exact
reading.  Local absence is neutral; eligibility is controlled by mathematical
scope, formal conjecture status, the internal exclusion registry, and the
current literature audit.

As of 2026-08-19, a `proved/literature` closure does not satisfy this
umbrella's campaign return condition.  Discovering that an existing paper
already settles an allocated target makes that target ineligible: record and
exclude it, then continue to another eligible target when the standing
mandate authorizes target selection.  Campaign success requires an
agent-produced proof at the exact scope or an agent-produced certified
refutation.  Literature may support proof ingredients, but the discovery of
an existing exact resolution is nonterminal.

The resumed campaign has returned successfully on Claim [33](../CLAIMS.md#33-a-minimal-ck-generator-need-not-be-tilting).  Dequêne--Roy's
formally labelled Conjecture `conj:TiltasmingenCK` in arXiv:2509.25012v3
asserts that a basic object is a minimal CK-generator of a maximally adapted
extension-closed subcategory if and only if it is tilting.  For the connected
nonsemisimple hereditary category `rep_k(1 -> 2 -> 3)` with its maximal exact
structure, the basic object

```text
T = [1,3] direct-sum [1,1] direct-sum [2,2]
```

minimally CK-generates the whole category: successive kernel/cokernel steps
add `[2,3]`, `[3,3]`, and `[1,2]`.  Removing any summand gives a proper
kernel--cokernel-closed subcategory, including
`add([1,3],[2,3],[1,1])` after removing `[2,2]`.  But the nonsplit extension
`0 -> [2,2] -> [1,2] -> [1,1] -> 0` shows that `T` is not rigid and hence not
tilting.  The full field-independent proof is recorded in
[`2026-08-20-214146-dequene-roy-ck-minimality-counterexample.md`](2026-08-20-214146-dequene-roy-ck-minimality-counterexample.md).
The internal registry contained no prior closure of this separate conjecture;
targeted current searches and a direct OpenAlex DOI audit found no later
settlement.  This is an agent-produced full-scope refutation in representation
theory of algebras and meets the campaign return condition.  No target is
currently allocated.

The latest allocated target, Hernandez--Walton--Yadav Conjecture 1.8 in
arXiv:2204.14182v3, was already settled by Chirvasitu,
*Coassociative structures on self-injective algebras*, arXiv:2509.21435v1.
Its Theorem 1.1 constructs an injective coassociative bimodule map
`A -> A tensor A` for every finite-dimensional self-injective algebra over an
arbitrary field (source TeX lines 533--537; proof lines 740--820), and
Proposition `pr:whencounit` identifies counital members of the constructed
family (lines 1230--1245).  Claim [32](../CLAIMS.md#32-self-injective-algebras-are-non-counital-frobenius) is therefore `proved/literature`, while
the repository's independent enveloping-algebra proof remains recorded as
agent evidence.  The correction is documented in
[`2026-08-20-211723-chirvasitu-settles-noncounital-frobenius.md`](2026-08-20-211723-chirvasitu-settles-noncounital-frobenius.md).
This literature closure does not satisfy the campaign return condition; the
campaign has resumed target selection.

The preceding resumed campaign returned successfully on Claim [31](../CLAIMS.md#31-minimal-dimensional-principal-quiver-grassmannians-are-equidimensional).
Fedotov--Feigin's formally labelled Conjecture 5.3 in arXiv:2512.09731v1
asserts that a principal quiver Grassmannian of the Euler expected dimension
is equidimensional.  For arbitrary `Gr_e(M)`, realize the quiver
Grassmannian inside `product_i Gr(e_i,M_i)` as the zero locus of the arrow
incidence section of `direct-sum_{alpha:i->j} S_i^* tensor Q_j`.  The ambient
dimension minus the bundle rank is exactly `<e,dim M-e>`.  Krull's height
theorem therefore puts every irreducible component at or above that expected
dimension; if the whole zero locus has that dimension, every component has
it.  This proves the conjecture and, more strongly, the corresponding
statement for every finite quiver.  The proof is recorded in
[`2026-08-20-192907-fedotov-feigin-equidimensionality-proof.md`](2026-08-20-192907-fedotov-feigin-equidimensionality-proof.md).
The local registry and current targeted searches, including the July 2026
follow-up on extremality, found no prior exact settlement.  This is an
agent-produced full-scope proof in representation theory of algebras and
meets the campaign return condition.  No target is currently allocated.

The preceding resumed campaign returned successfully on Claim [30](../CLAIMS.md#30-dequêne--roys-diamond-mutation-quotient-is-boolean).  Dequêne--Roy's
formally labelled Conjecture `conj:latticequotient` in arXiv:2509.25012v3
asserts that diamond-exact-structure mutation classes form a congruence on the
tilting lattice of every oriented `A_n`, with Boolean quotient `B_{n-1}`.  For
each interior edge, an orientation-dependent directed interval `D_i` defines
a coordinate by membership in `Fac(T)`.  The tilting torsion classes avoiding
`D_i` have the unique maximum `{}^perp D_i`, so this coordinate preserves both
meets and joins.  The interval Ext calculation identifies these coordinates,
up to fixed complements, with the source paper's left-endpoint bipartition.
Their product is therefore a surjective lattice homomorphism whose fibers are
exactly the diamond-mutation classes.  The proof is recorded in
[`2026-08-20-164555-dequene-roy-tilting-congruence-proof.md`](2026-08-20-164555-dequene-roy-tilting-congruence-proof.md).
Current searches found no prior exact settlement.  This is an agent-produced
full-scope proof in representation theory of algebras and meets the campaign
return condition.  No target is currently allocated.

The preceding resumed campaign returned successfully on Claim [29](../CLAIMS.md#29-reinekes-q-1-positivity-conjecture-is-false). Reineke's
formally labelled Conjecture `conjpos` in *Moduli of Representations of
Quivers*, arXiv:0802.2147v1, asserts that every counting polynomial for
absolutely simple quiver representations has nonnegative coefficients in
`q-1`. For the bidirected path `0 <-> 2 <-> 1` and dimension vector
`(2,2,2)`, a direct count of absolutely irreducible pairs in `GL_2(q)` gives

```text
P(q) = q^5-3q^4+3q^3-2q^2+2q-1
     = (q-1)^5+2(q-1)^4+(q-1)^3-(q-1)^2.
```

Thus the quadratic coefficient is `-1`. The reduction and field-independent
count are proved in
[`2026-08-20-152342-reineke-qminus1-positivity-counterexample.md`](2026-08-20-152342-reineke-qminus1-positivity-counterexample.md),
and independent Sage enumeration over `GF(2)` and `GF(3)` agrees. Current
targeted searches found no prior exact resolution. This is an agent-produced
full-scope refutation in representation theory of algebras and meets the
campaign return condition. No target is currently allocated.

The formally labelled two-part acyclicity conjecture of
Chan--Iyama--Marczinzik, arXiv:2604.19582v1, TeX lines 987--1003,
is **refuted**. Tomonaga, arXiv:2510.26206v2 (10 August 2026),
constructs a 3-homogeneous 2-representation-finite algebra with an
oriented cycle, also refuting the twisted fractional Calabi--Yau assertion.
The [exact source match and audit](../../homological-implications/notes/2026-09-10-234143-existing-refutation-of-fractional-calabi-yau-acyclicity.md)
correct the earlier missed-source status. This existing literature
resolution is not a campaign-produced result. The
[August 20 bounded mutation investigation](2026-08-20-141322-chan-iyama-marczinzik-acyclic-ext-quiver-obstruction.md)
retains its finite computational scope; the target is no longer eligible.

The resumed algebra/cluster-representation campaign has returned successfully
on Claim [28](../CLAIMS.md#28-fontaine--plamondons-exceptional-frieze-count-conjecture-is-false).  Fontaine--Plamondon's formally labelled Conjecture
`conj::other` in arXiv:1409.3698v2 asserts that the exceptional Dynkin types
`E6`, `E7`, `E8`, and `F4` have respectively `868`, `4,400`, `26,592`, and
`112` positive integral friezes.  The repository's already completed exact
mutation census gives `26,952` in type `E8`: `25,080` unitary points, `1,596`
`D4`-core extensions, `272` `D6`-core extensions, and four interior `E8`
points.  Exact tuple deduplication and the complete elementary-core
classification certify the count.  Thus the `E8` equality, and hence the
four-part conjecture, is false.  This is an agent-produced certified
refutation, not a literature-only closure, and meets the return condition.
Treffinger Conjecture 3.19 was initially released at the unresolved
endpoint-coatomicity step for intervals in `tors_l`; Claim [34](../CLAIMS.md#34-incoming-semibricks-determine-bounded-torsion-classes) now closes that
step by proving that the one-level restriction fibers are Boolean and hence
that `tors_l` is strongly coatomic.

The preceding algebra-only campaign returned successfully on Claim [27](../CLAIMS.md#27-treffingers-connected-bounded-length-torsion-lattice-conjecture-is-false). Treffinger's
formally labelled Conjecture 3.18 in arXiv:2608.04233v1 asserts that the Hasse
quiver of `tors_l A` is connected for every Artin algebra `A` and every `l`.
For the complex Kronecker algebra at `l=2`, the paper's own Example 3.20
identifies a power-set block indexed by `P^1(C)`, attached to the rest of the
Hasse quiver only at the empty and full subsets. Covers inside the block
change one point. Hence a vertex indexed by an infinite coinfinite subset
cannot reach either attachment along a finite path, so the Hasse quiver is
disconnected. This is an agent-produced full-scope refutation in
representation theory of algebras and meets the campaign return condition.
Conjecture 3.19 was not addressed by that refutation; it is now proved by
Claim [34](../CLAIMS.md#34-incoming-semibricks-determine-bounded-torsion-classes).

The owner resumed the campaign and it has returned successfully on Claim [26](../CLAIMS.md#26-millers-solvable-subgroup-detection-conjecture-is-true).
Miller's formally labelled solvable-subgroup detection conjecture in
arXiv:2608.18015v1 asserts that a non-orientable real representation sphere
has nonconstant fixed-space parity on the solvable subgroups.  Solomon
induction proves the contrapositive.  Applied inside an arbitrary subgroup
`H`, it writes `1_H` as an integral linear combination of trivial characters
induced from quasi-elementary, hence solvable, subgroups.  Frobenius
reciprocity expresses `dim V^H` by the same combination of their fixed-space
dimensions; pairing the induction identity with `1_H` shows that the
coefficients sum to one.  Constancy modulo two on solvable subgroups therefore
forces constancy on every subgroup, which excludes Miller's index-two
non-orientability witness.  This is an agent-produced full-scope proof, so it
meets the campaign return condition.  No target is currently allocated.

The resumed campaign has now returned successfully on Claim [25](../CLAIMS.md#25-darpö--iyama-conjecture-62-is-false).  Darpö--Iyama
Conjecture 6.2 in arXiv:1702.01866v3 asserts that a fixed finite-dimensional
`k`-algebra is `d`-representation-finite for only finitely many positive
integers `d`.  The algebra `A=k` is a counterexample: `mod(k)=add(k)` is
semisimple and functorially finite in itself, hence `k` is a
`d`-cluster-tilting module for every positive `d`.  This is an agent-produced
full-scope refutation, so it meets the campaign return condition.  No target is
currently allocated.  Gorsky--Williams Conjecture 3.26 is released at the
Claim [8](../../global-jordan-holder/CLAIMS.md#8-relative-simples-along-a-jhp-cover) obstruction in that earlier campaign. The later four-source union
attack first resolved the algebraically closed case and now closes the full Artin scope in Claim [3](../../global-jordan-holder/CLAIMS.md#3-artin-finiteness-and-maximal-green-sequences).

The owner then resumed the campaign.  Claim [24](../CLAIMS.md#24-gorsky--williamss-coxeter-inversion-inclusion-order-can-be-larger) now supplies the required
agent-produced certified refutation.  In type `D4`, with central generator `2`
and `c=s1 s2 s3 s4`, the commutation classes of

```text
u = 1 2 1 4 2 3 2 1 4 2 3 4,
v = 3 2 4 2 1 3 2 3 4 2 1 2
```

have nested rank-two inversion sets relative to the `c`-sorting word, but
`[u]` does not precede `[v]` in the increasing-polygon-move order.  This
refutes Gorsky--Williams Problem 8.4(ii), arXiv:2506.08858v1, TeX lines
2337--2341.  The complete exact census has 2,316 reduced words, 182
commutation classes, 16 rank-two packets, and 324 directed covers; a
standalone verifier and an independent Sage audit agree.  This instance has
one source and one sink, so Problem 8.4(i) remains open.  The current campaign
run stops at this successful return and no subsequent target is allocated.

Lapid's Conjecture 4.15, recorded and released unresolved on August 20,
is now `proved/literature` in its full algebraically closed, arbitrary-characteristic
scope. Lapid–Shusterman arXiv:2609.06601v1, Theorem `thm:mainB`
(TeX356–360; restated1755–1760), proves rigidity inheritance under an
endpoint-separated multisegment partition; the original incidence dictionary
identifies this precisely with secluded-submatrix inheritance. Its general
two-block corank inequality also covers the previously missing ideal-corner
inequality. See the [exact source comparison](../../homological-implications/notes/2026-09-27-222300-lapid-rigidity-existing-resolution.md).
The September 27 homological campaign independently constructed an argument
before reading the follow-up proof; that argument is preserved without an
independent audit and carries no novelty claim. This is a selection correction,
not a new eligible campaign closure. Do not reallocate the conjecture.
The [August obstruction record](2026-08-20-083233-lapid-secluded-submatrix-defect-obstruction.md)
remains historical evidence only. This correction does not change the separate
Xing campaign's allocation.

On 2026-08-20 a target-selection pass mistakenly reallocated Robin Zhang's
Conjecture 3 in *On maximal Dynkin friezes*, arXiv:2606.02870v1, TeX lines
586--599:

```text
u_{B_n,N} = F_{n+1} F_{n+2} - 1,       n >= 2,
u_{D_n,N} = F_n F_{n+1} - 1,           n >= 4,
```

This is exactly the target already proved at full scope in Claim [4](../CLAIMS.md#4-exact-maximal-entries-in-type-b-and-d-dynkin-friezes) on
2026-08-10, with a stronger exact stratification by puncture valence.  It was
already present in the substantive-resolution exclusion table below with the
instruction `never retarget`.  The new pass checked the source and external
literature but failed to check the internal claim and exclusion registries.
The duplicate allocation is released; it produced no new mathematical result
and does not count as campaign progress.  Target selection now requires the
internal registry search recorded in `docs/CAMPAIGN-CONTRACT.md` in addition
to the literature audit.

Gorsky–Williams Conjecture 3.26 is proved for every Artin algebra at
`proved/agent` level; see [global-jordan-holder:3](../../global-jordan-holder/CLAIMS.md#3-artin-finiteness-and-maximal-green-sequences).
The structural developments and subsequent owner-directed manuscript work
are maintained in that thread. This completes union target eleven without
counting the later developments as separate campaign resolutions.

The latest literature closure concerns Henning Krause's formal conjecture in
*Morphisms determined by objects and flat covers*, arXiv:1403.6039v2, TeX
lines 829--835:

> Given an almost split sequence `0 -> X -> Y -> Z -> 0` in any module
> category, the module `Z` is finitely presented.

Claim [23](../CLAIMS.md#23-krauses-almost-split-finite-presentation-conjecture-is-true) records a full literature proof.  Šaroch,
*On the non-existence of right almost split maps*, arXiv:1504.01631v4, TeX
lines 435--439, proves the stronger arbitrary-ring theorem that a module is
the codomain of a right almost split map if and only if it is finitely
presented and has local endomorphism ring.  Since the last map in an almost
split sequence is right almost split, this gives Krause's conclusion
immediately; Šaroch also states that corollary explicitly at lines 445--450.
The source works with unitary right modules over rings with enough
idempotents, which includes ordinary unital rings, and passage to the
opposite ring covers left-module conventions.  See
[`2026-08-19-214716-saroch-proves-krause-almost-split-conjecture.md`](2026-08-19-214716-saroch-proves-krause-almost-split-conjecture.md).
This corrects the target's literature status and excludes it from future
selection; under the owner rule above, it is not a successful campaign return.

On 2026-08-19 the owner resumed the full-resolution campaign and left target
selection to the campaign.  The selected target is the formally labelled
conjecture in Torkil Stai, *The triangulated hull of periodic complexes*,
arXiv:1510.03574v1, TeX lines 1185--1193.  Under the paper's standing
conventions at lines 104--105, let `k` be any field and let `Lambda` be a
finite-dimensional `k`-algebra of finite global dimension.  The exact target
is:

> For every positive integer `n`, the compression embedding
> `Delta_n: D^b(mod Lambda)/Sigma^n -> D_n(mod Lambda)` is dense if and only
> if `Lambda` is piecewise hereditary.

The piecewise-hereditary-to-density implication is known.  Thus a positive
resolution must prove the converse for every field, every finite-dimensional
finite-global-dimension algebra, and every `n>=1`; a negative resolution needs
one exact algebra and period for which compression is dense although the
algebra is not piecewise hereditary.  The source's right-module conventions
are retained.  A current local-source and primary-source search found no full
resolution: Stai's arXiv:1602.06795v2 proves the statement for stably
hereditary and gentle one-cycle algebras and proves period-independence in its
algebraically closed basic setting, while Liu's arXiv:2109.08831v1 extends the
triangulated-hull framework without establishing the conjectured converse.
The campaign may use theory, exact examples, and computations, but finite
screens are diagnostic only.  It returns on proof, certified refutation, or a
precise durable obstruction after credible routes reach diminishing expected
value.

The Stai target remains open and has been released after a precise durable
obstruction.  At period one its unknown converse is exactly the following
restricted reverse-gradability implication for the graded dual-number algebra
`R=Lambda[epsilon]/(epsilon^2)`: if every ungraded `R`-module whose underlying
`Lambda`-module is projective is gradable, then the graded lengths of the
indecomposable graded modules in that relative-projective subcategory are
uniformly bounded.  The conclusion is finite strong global dimension and
hence piecewise heredity.  General graded-ring theory proves the forward
width-to-gradability implication, while the unrestricted reverse is itself a
published open question.  Happel--Zacharia's arbitrarily wide complexes and
Stai's periodic-complex construction both stop at this same reverse step in
the remaining triangular non-piecewise-hereditary case.  See
[`2026-08-19-211837-stai-density-gradable-width-obstruction.md`](2026-08-19-211837-stai-density-gradable-width-obstruction.md).

The preceding successful target is Fontaine--Plamondon's formal unitary-frieze
bound in *Counting friezes in type D_n*, arXiv:1409.3698v2, TeX lines
386--392.  Its complete sentence is:

> The value of a frieze at a node in a Dynkin diagram is less than the maximal
> value of the node over the set of unitary friezes, that is, friezes obtained
> by evaluating all cluster variables in a given cluster to `1`.

The immediately preceding sentence fixes the application to the remaining
exceptional types `E6`, `E7`, `E8`, and `F4`, and the following sentence calls
the asserted comparison an upper bound.  Claim [22](../CLAIMS.md#22-fontaine--plamondons-exceptional-unitary-frieze-bound-is-true) proves the intended
non-strict comparison at every node in all four types; the literal strict
reading is not used, since a maximizing unitary frieze itself gives equality.
The proof combines the complete elementary-core classification with an exact
mutation census of all 868, 4,400, 26,952, and 112 friezes respectively.  In
each type, the nodewise maximum over all friezes equals the nodewise maximum
over unitary friezes.  See
[`2026-08-19-005204-fontaine-plamondon-exceptional-unitary-bound.md`](2026-08-19-005204-fontaine-plamondon-exceptional-unitary-bound.md).

The preceding successful target is Brüstle--Hermes--Igusa--Todorov's formally
named Finiteness Conjecture in *Semi-invariant Pictures and two Conjectures on
Maximal green sequences*, arXiv:1503.07945v2, TeX lines 298--300.  Its
complete sentence is:

> If the valued quiver `Q` is mutation equivalent to an acyclic quiver of
> tame type, then `Q` has only finitely many maximal green sequences.

Claim [21](../CLAIMS.md#21-the-tame-maximal-green-finiteness-conjecture-is-true) records a full literature proof.  The paper proves the stronger
statement that, for every `r>=0`, each valued quiver mutation equivalent to an
acyclic valued quiver of tame representation type has only finitely many
`r`-reddening sequences.  Its tame null-root argument establishes finiteness
in the acyclic case, and the Rotation Lemma transports it across the entire
mutation class without changing the red-mutation count.  This does not settle
the broader arbitrary-exchange-matrix conjecture.  See
[`2026-08-18-202532-tame-maximal-green-finiteness-conjecture.md`](2026-08-18-202532-tame-maximal-green-finiteness-conjecture.md).

The preceding successful target was Kuznetsov's formal Nonvanishing Conjecture in
*Hochschild homology and semiorthogonal decompositions*,
arXiv:0904.4330v1, TeX lines 3344--3351.  Its complete sentence, with the
section's standing smooth-projective hypothesis made explicit, is:

> Let `X` be a smooth projective variety.  If `A` is an admissible
> subcategory of `D^b(X)` and `HH_*(A)=0`, then `A=0`.

Claim [20](../CLAIMS.md#20-kuznetsovs-nonvanishing-conjecture-is-false) records a full literature refutation.  Böhning--Graf von Bothmer--
Katzarkov--Sosna, arXiv:1210.0343v1, construct a generic determinantal Barlow
surface `S_t` with a semiorthogonal component `A_t` which is a phantom:
`A_t` is admissible and `HH_*(A_t)=K_0(A_t)=0`.  Their non-fullness corollary
explicitly proves that `A_t` is nontrivial, so it satisfies the conjecture's
hypotheses and contradicts its conclusion without any numerical or
typographical issue.  See
[`2026-08-18-113816-kuznetsov-nonvanishing-conjecture-phantom-counterexample.md`](2026-08-18-113816-kuznetsov-nonvanishing-conjecture-phantom-counterexample.md).

The preceding successful target was Booth's formal universal-framed-
prodeformation conjecture in *The derived deformation theory of a point*,
arXiv:2009.01590v2, TeX lines 1783--1786.  Its complete sentence is:

> Let `A` be a connective dga and let `S` be a one-dimensional `A`-module.
> Let `E := REnd_A(S)` be the derived endomorphism dga of `S`. Then the image
> of the deformation `E! in Def_A^fr(S)(E!)` along the map
> `Def_A^fr(S)(E!) -> proDef_A^fr(S)(B^sharp E)` of Remark `prodefob` is the
> universal framed prodeformation of `S` as an `A`-module.

Claim [19](../CLAIMS.md#19-booths-universal-framed-prodeformation-conjecture-is-true) proves this at the full stated scope over the characteristic-zero
field fixed in the paper's deformation section.  After identifying the
one-dimensional module with the augmentation module `k`, the natural
Koszul-duality equivalence gives `E ~= A!` and the candidate becomes the
regular double dual `A!!` with left action through `A->A!!`.  At every finite
coalgebra-dual quotient, the bar/cobar triangle identity identifies its
reduction with the framed twist classified by the canonical projection.
Naturality identifies the whole compatible diagram with the identity of
`B^sharp E`, rather than inferring finite base change from a homotopy-limit
calculation.  See
[`2026-08-18-095447-booth-universal-framed-prodeformation-conjecture.md`](2026-08-18-095447-booth-universal-framed-prodeformation-conjecture.md).

The preceding successful target was Ardizzoni--Galluzzi--Vaccarino's formal
conjecture in *A new family of algebras whose representation schemes are
smooth*, arXiv:1307.4304v3, TeX lines 178--184.  Its complete sentence is:

> The image of the embedding
> `Harr^2(V_n(A),{_f k}) -> Ext^2(M,M)` contains the subspace of
> `Ext^2(M,M)` of the obstructions to integrate the infinitesimal
> deformations of `M`.

Claim [18](../CLAIMS.md#18-ardizzoni--galluzzi--vaccarinos-obstruction-image-conjecture-is-true) proves this at the full stated scope.  More strongly, for every small
extension of commutative local deformation bases, the obstruction to lifting
the corresponding module representation is the image under the paper's
Harrison-to-Ext embedding of the obstruction to lifting the
representation-scheme point.  Entrywise, the matrix-valued multiplicativity
defect is the precise matrix cocycle used to define that embedding.  See
[`2026-08-18-090306-ardizzoni-galluzzi-vaccarino-obstruction-image-conjecture.md`](2026-08-18-090306-ardizzoni-galluzzi-vaccarino-obstruction-image-conjecture.md).

The preceding successful target was Caldero--Chapoton--Schiffler's formal
winding-number conjecture in *Quivers with relations and cluster tilted
algebras*, arXiv:math/0411238v1, TeX lines 743--747.  Its complete sentence is:

> Suppose the situation of Proposition \ref{shortest}(2). Then the winding
> number `a` is equal to `1` if `p_{21}` is a shortest path.

In expanded form, for the cluster-tilted quiver of a simply-laced Dynkin
cluster, every oriented chordless cycle has winding number one in the derived
orbit category.  Claim [17](../CLAIMS.md#17-caldero--chapoton--schifflers-winding-number-conjecture-is-true) proves this at the full scope of the paper.  The
proof identifies winding number with total orbit degree; graded
quiver-with-potential mutation makes the potential homogeneous of degree one;
and the shortest-relation theorem forces every chordless cycle to occur in
that potential with nonzero coefficient.  See
[`2026-08-18-004242-caldero-chapoton-schiffler-winding-conjecture.md`](2026-08-18-004242-caldero-chapoton-schiffler-winding-conjecture.md).

The preceding successful target was Marczinzik's formal conjecture that, for a
local self-injective algebra `A` and an indecomposable nonprojective module
`M`, the algebra `End_A(A direct-sum M)` is a finitistic Auslander algebra of
dominant dimension `2`, arXiv:1701.00972v2, TeX lines 479--482.  Claim [16](../CLAIMS.md#16-marczinziks-local-finitistic-auslander-conjecture-is-false)
refutes it over every field using

A public commutative `F_2` example in Böhmler–Marczinzik, arXiv:2608.09701v1, refutes Marczinzik's local finitistic-Auslander conjecture.


The preceding successful target was McMahon's formal conjecture that `d`-strong
torsion classes are in bijection with maximal support pre-`d`-tilting modules,
arXiv:1808.05184v1, TeX lines 535--537.  Claim [15](../CLAIMS.md#15-mcmahons-strong-torsionmaximal-pre-tilting-conjecture-is-false) refutes it over `GF(2)` in
the paper's own `d=2`, type-`A_3` example: there are at least `64` strong
classes but at most `59` pre-tilting candidates, even under the broader
support-quotient interpretation.  The lower bound has a structural proof from
quotient-closed exposed faces of the dimension-vector cone; the Ext,
support-quotient, and quotient-closure census is certified by Python/QPA.  See
[`2026-08-17-215852-mcmahon-strong-torsion-counterexample.md`](2026-08-17-215852-mcmahon-strong-torsion-counterexample.md).

The preceding successful target was McMahon's formal conjecture that every
resonant collection of wide subcategories for the `d`-Auslander algebra of
linearly oriented type `A_n` is totally ordered by `prec`,
arXiv:1808.05184v1, TeX lines 642--646.  Claim [14](../CLAIMS.md#14-mcmahons-resonant-total-order-conjecture-is-false) refutes it over every field
already for `d=2,n=3`, using the paper's own explicitly resonant, nonnested
pair.  The two wide subcategories share `[1;2;3]`; additivity and the paper's
Hom-vanishing definition make them incomparable.  The natural repair that
tests only indecomposable objects also fails by the arrow-induced maps
`[1]->[1;2;3]` and `[1;2]->[1;2;3]`.  See
[`2026-08-17-205718-mcmahon-resonant-total-order-counterexample.md`](2026-08-17-205718-mcmahon-resonant-total-order-counterexample.md).

The preceding successful target was Barnard--Hanson's formal full-rank
semibrick-pair conjecture in arXiv:2010.08645v3, TeX lines 2408--2415.  Claim [13](../CLAIMS.md#13-barnard--hansons-full-rank-semibrick-pair-conjecture-is-false) refutes it over every field using the eight-dimensional radical-square-zero
diamond algebra

```text
k(0->1,0->2,1->3,2->3)/(all length-two paths).
```

The four arrow modules, split into the two source arms `D` and two sink arms
`U`, form a full-rank semibrick pair `D disjoint-union U[1]`.  They generate
all of `mod A` as a wide subcategory but are not completable: the projective
at vertex zero lies in `left-perp(U)` but not in `Filt(Fac(D))`.  This also
refutes the stronger full-rank expectation immediately preceding the formal
conjecture and shows that the paper's size-at-most-three theorem is sharp.
See
[`2026-08-17-202449-barnard-hanson-full-rank-counterexample.md`](2026-08-17-202449-barnard-hanson-full-rank-counterexample.md).

On 2026-08-17 the owner directed the campaign to attack a formally labelled
paper `Conjecture`, rather than a question or future-work observation, and
required all arXiv literature work to use the repository's arXiv source
ecosystem rather than web fetches.  An earlier successful target under this
direction was Hanson--Igusa's formal 0-Hall picture-group conjecture in
arXiv:1904.03166v5, TeX lines
1434--1438.  Claim [12](../CLAIMS.md#12-hanson--igusas-0-hall-picture-group-conjecture) proves it for every tau-tilting finite algebra in the
paper's power-series 0-Hall setup.  If `h_T` is the characteristic series of a
torsion class, a cover `T -S-> U` has the exact factorization

```text
h_T = (1-[S])^(-1) h_U.
```

This is the defining relation in the torsion-class presentation of the picture
group.  The proof uses uniqueness of torsion decomposition and the standard
cover identity `T intersect U^perp=Filt(S)`; it avoids the polygon
classification which motivated the conjecture.  See
[`2026-08-17-194950-hanson-igusa-zero-hall-conjecture.md`](2026-08-17-194950-hanson-igusa-zero-hall-conjecture.md).

On 2026-08-18 the owner clarified that “paper conjecture” includes the formal
homological conjectures catalogued in
[`homological-implications`](../../homological-implications/LEDGER.md).  The paper
requirement controls provenance and formality; it does not exclude the
project's central homological-conjecture nodes.  Existing owner-paused or
separately active campaigns retain their own scope and are not silently
duplicated.

On 2026-08-17 the owner resumed the full-resolution campaign with success
defined as proving or refuting a conjecture stated in a representation-theory
paper.  The selected target was the remaining general-`k` part of Guo--Igusa
Question 5.1(1), arXiv:2311.00661v2, TeX lines 1144--1153.  Claim [10](../CLAIMS.md#10-the-general-k-delooping-comparison-is-false) refutes
the proposed comparison already at `k=2`: over each of `GF(2)`, `GF(3)`, and
`GF(5)`, the
six-dimensional local monomial algebra

```text
k<x,y>/(x^2,y^2,yxy)
```

satisfies `2-sub-ddell Lambda=0<2-ddell Lambda`.  The proof gives an explicit
field-independent length-two coresolution certificate; exact Python-QPA checks
over the three fields make the stable second-syzygy decision and audit the
module decompositions.  This resolution meets
the resumed campaign's success condition.  No subsequent target is allocated
at this checkpoint.  See
[`2026-08-17-005135-guo-igusa-general-k-counterexample.md`](2026-08-17-005135-guo-igusa-general-k-counterexample.md).

On 2026-08-13 the owner paused the no-gap campaign after the exact obstruction
checkpoint.  Before cleanup, simultaneous finite screens proved no-gap for all
nonempty doubled-nonedge masks over the displayed standard `A7` and `D7`
orientations (32,767 masks each), while the displayed `E7` orientation was
completed only for the 575 masks with at most three doubled nonedges.  See
[`fixed-dynkin-reduction-mask-screens`](2026-08-13-090040-fixed-dynkin-reduction-mask-screens.md).

On 2026-08-13 the owner authorized a full-resolution campaign on the no-gap
conjecture for finite-dimensional hereditary algebras over an algebraically
closed field.  Equivalently, for every finite acyclic ordinary quiver `Q`, the
target is to prove that the lengths of maximal green sequences of `Q` form an
integer interval, or to give a certified acyclic-quiver counterexample.  The
Dynkin and tame hereditary cases are already proved in the literature, so the
genuinely unresolved scope begins with wild acyclic quivers.  A proof must
cover all such quivers; a refutation must include an exact maximal-green
certificate establishing an actual missing intermediate length, not a bounded
search.  Literature discovery, theory development, scratch calculations, and
exact framed-quiver mutation computations are in scope.  Bounded searches are
diagnostic only, papers excluded by standing research conventions remain excluded, and the
campaign returns on resolution or a precise durable obstruction after the
credible proof and counterexample routes have been exhausted.

The current checkpoint audited the literature and pursued both routes.  The
tame proof depends on a finite connected transversal cut out by the unique null
root; no analogue is available in wild type.  On the counterexample side,
Claim [11](../CLAIMS.md#11-no-gap-holds-through-rank-five-for-dynkin-multiple-edge-free-reductions) proves no-gap exactly for every rank-at-most-five acyclic quiver whose
multiple-edge-free reduction is Dynkin: all `36,561` wild patterns have
interval spectra.  Direct bounded screens found no gap for the 19 simple wild
rank-four orientations through length 30, the 591 simple wild rank-five
orientations through length 12, or the 605 mixed rank-four patterns through
length 15.  Yet the rank-four quivers admit green prefixes of length at least
200.  Thus the precise missing step is either a structural point-of-no-return
theorem or a construction steering such a long prefix back to an all-red seed.
The evidence, exact commands, and handoff boundary are in
[`2026-08-13-084405-no-gap-wild-hereditary-obstruction.md`](2026-08-13-084405-no-gap-wild-hereditary-obstruction.md).

On 2026-08-13 the owner authorized the next paper-conjecture campaign. The
successful target is the ordinary part of Guo--Igusa Question 5.1(1),
arXiv:2311.00661v2, TeX lines 1144--1153: must
`ddell Lambda<=sub-ddell Lambda` hold for every Artin algebra? Claim [9](../CLAIMS.md#9-derived-delooping-is-bounded-by-sub-derived-delooping) proves
the stronger modulewise inequality

```text
ddell M <= sub-ddell M
```

for every finitely generated module. The proof uses a double rotation of a
monomorphism `M->N` to make a length-one derived-delooping certificate without
increasing `dell N`. This resolves the ordinary inequality at full stated
scope. At that checkpoint the paper's general-`k` comparison remained open,
because the argument uses the special fact that a first syzygy has ordinary
delooping level zero; it is now refuted by claim [10](../CLAIMS.md#10-the-general-k-delooping-comparison-is-false). The ordinary proof and
its current-literature audit are in
[`2026-08-13-042003-derived-versus-sub-derived-delooping.md`](2026-08-13-042003-derived-versus-sub-derived-delooping.md).
No subsequent target is allocated at this checkpoint.

On 2026-08-12 the owner redirected the campaign from the Gorsky--Williams
pairwise follow-up to resolving the next conjecture in a representation-theory
paper.  The first selected target was the current `2`-Gorenstein acyclic
Coxeter--Bruhat question of Klász--Marczinzik--Thomas,
arXiv:2501.09447v2, TeX lines 907--912.  Exact and structured searches through
ranks four to six, together with targeted one-point-extension and rank-seven
screens, found no counterexample.  The route reached diminishing expected
value without resolving the question, so the campaign pivoted; that v2
question remains open in this repository.

The successful target is the final question of Ruoyu Guo,
*Homological Invariants of Left and Right Serial Quiver Algebras*,
arXiv:2506.02307v2, TeX lines 621--623: can left serial algebras have
arbitrarily large differences
`dell Lambda^op-Findim Lambda` or
`ddell Lambda^op-Findim Lambda`?  Claim [7](../CLAIMS.md#7-left-serial-delooping-gaps-are-at-most-one) proves the sharp uniform bounds

```text
Findim Lambda <= ddell Lambda^op <= dell Lambda^op <= Findim Lambda+1.
```

Thus both requested gaps are at most one and no such unbounded class exists.
The current-source and literature audit, path-arm reversal proof, and sharpness
check are in
[`2026-08-12-171126-left-serial-delooping-gap-bound.md`](2026-08-12-171126-left-serial-delooping-gap-bound.md).
This resolution satisfies the owner's resumed campaign request.  No subsequent
target was allocated at that checkpoint.

The next selected target was Klász--Marczinzik's final problem in
arXiv:2508.19079v1, TeX lines 1392--1395: explicitly enumerate Auslander
regular connected linear Nakayama algebras with `n` simple modules.  The
problem was open in the checked literature and is now solved in the dedicated
[`linear-nakayama-enumeration`](../../linear-nakayama-enumeration/LEDGER.md)
thread.  If
`B(x,y)` is the unique zero-constant-term series satisfying

```text
B(x,y) = y/(1-x+y-B(xy,y(1+x))),
```

then `B(z,z)` is the ordinary generating function.  The proof combines the
recursive leaf-pruning characterization with an exact leaf-expansion
factorization; the apparent extra level statistic is just the number of
connected components.  The direct census through rank fourteen independently
audits the formula and refutes the earlier OEIS `A092422`/`A092423` guess.
See
[`2026-08-12-190247-linear-nakayama-enumeration-functional-equation.md`](2026-08-12-190247-linear-nakayama-enumeration-functional-equation.md).

The owner transferred the Ringel brick-chain-filtration strand to
[`ringel-brick-chain-filtrations`](../../ringel-brick-chain-filtrations/LEDGER.md)
on 2026-09-06. That thread owns finiteness, uniform and factorial bounds,
refinement theory, homogeneous categories, and the Pavón/HRS applications.
Its [claim catalog](../../ringel-brick-chain-filtrations/CLAIMS.md) and linked
proofs are canonical. The manuscript remains at
`paper/brick-chain-filtrations`,
under its existing writing session. The union campaign retains its shared
mandate and outcomes. Gorsky–Williams JHP results are now owned by [global-jordan-holder](../../global-jordan-holder/LEDGER.md).

A read-only correctness audit of the
2026-09-06 manuscript found no mathematical error, reproduced the
appendix certificate and the counts `K(3,2,2)=21` and smaller cases by
Gröbner degrees, and verified every citation including Crawley-Boevey
1996 from Benson. It records six revision suggestions: Section 2 over any
field, Theorem 3.3 in dimension form over any field and length form for
split algebras, a padding remark for the Bézout lemma, Section 4 over any
algebraically closed field of any characteristic, Crawley-Boevey
attribution, and an existence-only scope sentence for Ringel's second
question.

The next selected target was Cruz--Marczinzik's final question in
arXiv:2508.18398v1, TeX lines 1034--1037: must a gendo-symmetric algebra `A`
of finite global dimension `g` satisfy `idim_(A^e) A=2g`? Claim [8](../CLAIMS.md#8-the-gendo-symmetric-bimodule-injective-dimension-equality-is-false) refutes the
equality over the algebraically closed field `Qbar`. For
`C=k(1->2->3)/(the length-two path)`, `B=T(C)`, and
`A=End_B(B direct-sum C)`, one has `gldim A=4` but
`idim_(A^e) A=6`. The construction, explicit six-vertex presentation,
scalar-extension argument, and exact QPA certificate are in
[`2026-08-13-013303-cruz-marczinzik-gendo-symmetric-counterexample.md`](2026-08-13-013303-cruz-marczinzik-gendo-symmetric-counterexample.md).
This supplies the requested representation-theory paper-conjecture resolution;
no subsequent target is allocated at this checkpoint.

The owner resumed the full-resolution campaign on 2026-08-12, with success
defined as proving or refuting a conjecture stated in a representation-theory
paper.  Claim [6](../CLAIMS.md#6-gorsky--williams-conjecture-411-is-false) refutes Gorsky--Williams Conjecture 4.11 and meets that success
condition.  The owner then allocated a follow-up campaign: distinguish each
pair of the deformation, summand, and Harder--Narasimhan orders, allowing
different algebras for different pairs.  Proving that a remaining pair of
orders always coincides also counts as resolution.  Claim [6](../CLAIMS.md#6-gorsky--williams-conjecture-411-is-false) now separates the
deformation order from each global order.  The sole remaining pair is summand
versus HN; no separation or general equality proof is presently established.

When active, maintain a single historical exclusion registry for conjectures,
questions, and problems explicitly stated in genuine mathematics papers that
have already been settled in this repository or in checked later literature.
Use it before selecting a new target. Then prove or substantively refute
another formally labelled paper `Conjecture`, pivoting when a route reaches a
genuine wall.

The owner explicitly ruled that a removable omitted-hypothesis edge case does
not count as a counterexample. In particular, `A=K` is not to be treated as a
counterexample to the Marczinzik--Owens local-commutative cluster-tilting
conjecture. Internal working conjectures never qualify. 

## Eligibility and exclusion rules

A target is eligible only when:

1. it is formally labelled `Conjecture` by the source paper, unless the owner
   explicitly authorizes another class of statement for that campaign;
2. its exact statement and conventions have a checkable locator in an
   identified paper;
3. a current-literature check does not already settle it at the intended
   scope;
4. the proposed proof or counterexample addresses the substantive intended
   statement, not merely a semisimple, empty, or similarly removable boundary
   that the authors plainly omitted; and
5. it is not an internal repository conjecture or an owner-excluded source.

If a later audit shows that item 3 failed, a `proved/literature` record may be
added for canonical accuracy, but the campaign must not stop there.  It pivots
to another eligible target when authorized, or returns for new target authority
without claiming success.

The tables below are target-selection exclusions, not duplicate mathematical
claims. Evidence and exact statements remain in the linked owning threads.

## Substantive resolutions produced in the repository

| Paper-stated target | Status and scope | Primary repository evidence | Selection consequence |
|---|---|---|---|
| Hu--Luo--Xiong--Zhou: is A tensor B CM-free exactly when both factors are CM-free? (arXiv:1702.08669v3, TeX lines 898--902) | Refuted over every field by Kvamme's prior sixteen-dimensional tensor product and three-dimensional Gorenstein-projective module; independently reproved with a complete periodic resolution | [`homological-implications:75`](../../homological-implications/CLAIMS.md#75-tensor-products-do-not-preserve-cm-freeness) | Already refuted in literature, including over C; never retarget or count the source discovery as a new campaign resolution |
| Ringel: is there a module of length m with more than m! brick chain filtrations? (arXiv:2411.18427v4, TeX lines 613--618) | `proved/agent` affirmative answer over C for the three-arrow Kronecker algebra; the universal factorial bound is refuted | [`ringel-brick-chain-filtrations:18`](../../ringel-brick-chain-filtrations/CLAIMS.md#18-generic-kronecker-filtration-counts-and-failure-of-the-factorial-bound) | Question resolved mathematically; the tau-tilting-finite refinement is also proved in [Ringel claim 22](../../ringel-brick-chain-filtrations/CLAIMS.md#23-tau-tilting-finite-algebras-satisfy-a-multinomial-filtration-bound); novelty audit remains incomplete |
| Hernandez--Walton--Yadav Conjecture 1.8: is every finite-dimensional self-injective algebra non-counital Frobenius? (arXiv:2204.14182v3, TeX lines 269--271) | `proved/literature`: Chirvasitu, arXiv:2509.21435v1, Theorem 1.1 (TeX lines 533--537; proof lines 740--820), proves the stronger injective-map statement over every field; independently reproved/agent | [`paper-conjecture-resolutions:30`](../CLAIMS.md#32-self-injective-algebras-are-non-counital-frobenius) | Formal conjecture settled positively in prior literature; never retarget, and do not count it as a campaign return |
| Fedotov--Feigin Conjecture 5.3: is every principal quiver Grassmannian of Euler expected dimension equidimensional? (arXiv:2512.09731v1, TeX lines 644--648) | `proved/agent` at full scope; more generally, every nonempty quiver Grassmannian for a finite quiver is equidimensional whenever its dimension equals the Euler expected dimension | [`paper-conjecture-resolutions:29`](../CLAIMS.md#31-minimal-dimensional-principal-quiver-grassmannians-are-equidimensional) | Formal conjecture settled positively; never retarget |
| Fedotov--Feigin Conjecture 5.6: for alternating `A_n`, is the deepest expected-dimensional representation `direct_sum_i U(i,i+1) direct_sum_i S_i^2`, with `2^(n-1)` components of dimension `2n-1`? (arXiv:2512.09731v1, TeX lines 694--698) | `proved/agent` at full scope; the expected-dimensional locus is exactly the degeneration ideal below the asserted deepest representation, whose incidence ideal is the squarefree complete intersection `(x_a y_a : a in Q_1)` | [`paper-conjecture-resolutions:33`](../CLAIMS.md#35-zig-zag-principal-quiver-grassmannians-have-the-conjectured-deepest-fiber) | Formal conjecture settled positively; never retarget |
| Fontaine--Plamondon Conjecture `conj::other`: are the numbers of exceptional Dynkin friezes in `E6`, `E7`, `E8`, and `F4` equal to `868`, `4,400`, `26,592`, and `112`? (arXiv:1409.3698v2, TeX lines 394--396) | Refuted in type `E8`: the exact complete census has `26,952` friezes, decomposed as `25,080+1,596+272+4`; the other three asserted counts are correct | [`paper-conjecture-resolutions:26`](../CLAIMS.md#28-fontaine--plamondons-exceptional-frieze-count-conjecture-is-false) | Formal conjunction settled negatively; never retarget |
| Treffinger Conjecture 3.18: is the Hasse quiver of `tors_l A` connected for every Artin algebra and every `l`? (arXiv:2608.04233v1, TeX lines 1142--1144) | Refuted for the complex Kronecker algebra at `l=2`: the paper's Example 3.20 contains an infinite power-set block, whose components are indexed modulo finite symmetric difference | [`paper-conjecture-resolutions:25`](../CLAIMS.md#27-treffingers-connected-bounded-length-torsion-lattice-conjecture-is-false) | Formal conjecture settled negatively; never retarget |
| Treffinger Conjecture 3.19: is every element of `tors_l A` determined by its incoming and outgoing semibricks? (arXiv:2608.04233v1, TeX lines 1146--1148) | `proved/agent` at full scope for every Artin algebra and every `l`; every one-step restriction fiber is Boolean, `tors_l A` is strongly coatomic, and the incoming semibrick alone determines the element | [`paper-conjecture-resolutions:32`](../CLAIMS.md#34-incoming-semibricks-determine-bounded-torsion-classes) | Formal conjecture settled positively; never retarget |
| Gottesman--Klász--Kleinau--Marczinzik: if `KL` has a pure minimal injective coresolution for a finite lattice `L`, then `L` is distributive (arXiv:2511.03385v2, TeX lines 473--477) | `proved/agent`, every field; independently audited | [`pure-injective-lattice-distributivity:2`](../../pure-injective-lattice-distributivity/CLAIMS.md) | Settled; never retarget |
| Gottesman--Klász--Kleinau--Marczinzik: characterize perfect antichain modules (same source, lines 253--263) | `proved/agent`, every field, without the paper's minimal-resolution hypothesis | [`pure-injective-lattice-distributivity:10`](../../pure-injective-lattice-distributivity/CLAIMS.md) | Question settled; structural refinements may be new work, but not the original question |
| Marczinzik--Owens: for a precluster tilting `M`, does `det C(End_A(M))=1` characterize cluster tilting? (arXiv:2505.12915v1, TeX lines 356--364) | Refuted over every field by `A=T(kQ)` for bipartite `E8` and `M=A`; Python QPA reproduction over `Q`, `GF(2)`, `GF(5)` | [`cartan-determinant-counterexample:62`](../../cartan-determinant-counterexample/CLAIMS.md) | Settled in the stated generality; strengthened non-self-injective/nonprojective-summand versions are different questions |
| Defant--Jiang--Marczinzik--Segovia--Speyer--Thomas--Williams: for a vertebral linear extension of an independence poset, is echelonmotion rowmotion? (arXiv:2507.18230v1, TeX lines 743--748) | `proved/agent` negative answer for the direct-mimic definition; directed path `4 -> 3 -> 2 -> 1`, eight-element independence poset | [`paper-conjecture-resolutions:1`](../CLAIMS.md) | Settled under the definition advertised immediately before the question; an unstated alternative refinement would be a different question |
| Gélinas: the higher double-Ext evaluation on `Ext^n(M,Lambda)` is a section whenever `grade(M)=n` and `grade Ext^n(M,Lambda)>=n` (arXiv:2004.04828v1, TeX lines 1145--1150) | `proved/agent` for every two-sided Noetherian semiperfect ring, by the triangle identity for derived duality and identification of the paper's map with the bottom-cohomology edge map; independently audited, including a chain-level recheck of the edge-map identification and a prior-resolution literature check | [`paper-conjecture-resolutions:2`](../CLAIMS.md) | Conjecture settled at its full stated scope; exclude from future target selection |
| Ingalls--Paquette Conjecture 4.7: if `e` is acyclic and both `A` and `(1-e)A(1-e)` have finite global dimension, then `Y(e)` has finite global dimension (arXiv:1703.08725v2, TeX lines 253--261; *Sci. China Math.* 63 (2020), Conjecture 4.7) | Refuted over every field by the 12-dimensional cyclic Nakayama algebra `k(1->2->3->4->1)/(a1 a2,a2 a3 a4)` with `e=e1+e3+e4`; exact Python-QPA verification over `Q`, `GF(2)`, and `GF(5)` | [`paper-conjecture-resolutions:3`](../CLAIMS.md) | Settled in the stated generality; Klapproth's later all-sandwiched-corners theorem remains compatible because an intermediate corner in the example has infinite global dimension |
| Zhang Conjecture 3: the maximal entries of positive integral `B_n`- and `D_n`-friezes are `F_{n+1}F_{n+2}-1` and `F_nF_{n+1}-1` (arXiv:2606.02870v1, TeX lines 591--599) | `proved/agent` for `B_n`, `n>=2`, and `D_n`, `n>=4`; stronger exact stratification by puncture valence for every once-punctured polygon frieze | [`paper-conjecture-resolutions:4`](../CLAIMS.md) | Settled at the full standard Dynkin scope; never retarget |
| Fontaine--Plamondon: is every exceptional Dynkin-frieze value at a fixed node bounded by the maximum there among unitary friezes? (arXiv:1409.3698v2, TeX lines 386--392) | `proved/agent` for every node in `E6`, `E7`, `E8`, and `F4`; exact mutation census shows equality of the all-frieze and unitary nodewise maxima | [`paper-conjecture-resolutions:21`](../CLAIMS.md#22-fontaine--plamondons-exceptional-unitary-frieze-bound-is-true) | Formal conjecture settled throughout the exceptional-type scope fixed by its surrounding paragraph; never retarget |
| Gorsky--Williams Problem 8.4(ii): does the increasing-polygon-move order associated to a `c`-sorting word always coincide with inclusion of rank-two inversion sets? (arXiv:2506.08858v1, TeX lines 2337--2341) | Refuted in type `D4` for `c=s1 s2 s3 s4`: two explicit commutation classes have inversion masks `2048 subset 65277` but no directed path; all 2,316 reduced words, 182 classes, and 324 covers were checked by a standalone exact verifier and independently by Sage | [`paper-conjecture-resolutions:23`](../CLAIMS.md#24-gorsky--williamss-coxeter-inversion-inclusion-order-can-be-larger) | Part (ii) settled negatively; part (i), unique minimum and maximum, remains open and holds in this particular instance |
| Klász--Marczinzik--Thomas v1: does 1-Gorenstein plus finite global dimension and `U_1=id` in an admissibly ordered Coxeter Bruhat factorization imply Auslander regularity? (arXiv:2501.09447v1, TeX lines 775--819) | Refuted over every field by the 29-dimensional cyclic Nakayama algebra with Kupisch series `(4,4,5,6,5,5)`; exact Python-QPA verification over `Q`, `GF(2)`, and `GF(5)` | [`paper-conjecture-resolutions:5`](../CLAIMS.md) | Historical v1 formulation settled.  The current v2 question assumes `2`-Gorenstein and an acyclic quiver; this witness satisfies neither assumption and does not settle v2 |
| Gorsky--Williams Conjecture 4.11: do the deformation, reverse-summand-inclusion, and HN orders on square-equivalence classes of maximal green sequences coincide? (arXiv:2301.08681v3, TeX lines 1341--1354) | Refuted over `Q` and over `GF(q)` for `q in {2,3,4,5,7,8,9,11,101,1009}` by the eight-dimensional radical-square-zero algebra on `0->1,0->2,0->3,1->2`; its deformation order differs from both global orders, verified by Python/QPA and GAP/QPA, with `Fac` membership independently audited over `GF(2)` and `GF(3)` | [`paper-conjecture-resolutions:6`](../CLAIMS.md) | Settled in the stated generality; summand versus HN remains the active pairwise follow-up, and the paper's separate JHP/bricks conjecture is unaffected |
| Guo: for left serial quiver algebras, can `dell Lambda^op-Findim Lambda` or `ddell Lambda^op-Findim Lambda` become arbitrarily large? (arXiv:2506.02307v2, TeX lines 621--623) | `proved/agent` negative answer: `Findim Lambda <= ddell Lambda^op <= dell Lambda^op <= Findim Lambda+1`; the ordinary gap-one bound is sharp | [`paper-conjecture-resolutions:7`](../CLAIMS.md) | Settled at the full stated scope; exclude both unbounded-gap questions from future selection |
| Klász--Marczinzik: explicitly enumerate Auslander-regular linear Nakayama algebras with `n` simple modules (arXiv:2508.19079v1, TeX lines 1392--1395) | `proved/agent`: the unique series `B(x,y)=y/(1-x+y-B(xy,y(1+x)))` has `B(z,z)` as the ordinary generating function | [`linear-nakayama-enumeration:1`](../../linear-nakayama-enumeration/CLAIMS.md) | Settled at the full connected split linear-Nakayama scope; exclude from future selection |
| Cruz--Marczinzik: for gendo-symmetric `A` of finite global dimension `g`, is `idim_(A^e) A=2g`? (arXiv:2508.18398v1, TeX lines 1034--1037) | Refuted over `Qbar` by `A=End_{T(C)}(T(C) direct-sum C)` for `C=k(1->2->3)/(length-two path)`; `gldim A=4` and `idim_(A^e) A=6`; exact QPA checks also over `Q`, `GF(2)`, and `GF(5)` | [`paper-conjecture-resolutions:8`](../CLAIMS.md#8-the-gendo-symmetric-bimodule-injective-dimension-equality-is-false) | Settled in the algebraically closed setting; never retarget |
| Guo--Igusa: does `ddell Lambda<=sub-ddell Lambda` hold for every Artin algebra? (arXiv:2311.00661v2, Question 5.1(1), TeX lines 1144--1153) | `proved/agent`, in the stronger modulewise form `ddell M<=sub-ddell M` for every finitely generated module | [`paper-conjecture-resolutions:9`](../CLAIMS.md#9-derived-delooping-is-bounded-by-sub-derived-delooping) | Ordinary (`k=1`) inequality settled at full scope |
| Guo--Igusa: does `k-ddell Lambda<=k-sub-ddell Lambda` hold for general `k`? (same source and locator) | Refuted at `k=2` over `GF(2)`, `GF(3)`, and `GF(5)` by `Lambda=k<x,y>/(x^2,y^2,yxy)`, with `2-sub-ddell Lambda=0<2-ddell Lambda`; exact QPA verification in each field | [`paper-conjecture-resolutions:10`](../CLAIMS.md#10-the-general-k-delooping-comparison-is-false) | General-`k` comparison settled negatively; never retarget |
| Brüstle--Dupont--Pérotin no-gap conjecture for acyclic quivers whose multiple-edge-free reduction is Dynkin, through rank five | `proved/agent`; exact simultaneous-mutation census of all `36,561` wild normalized patterns, using the Igusa--Zhou reduction | [`paper-conjecture-resolutions:11`](../CLAIMS.md#11-no-gap-holds-through-rank-five-for-dynkin-multiple-edge-free-reductions) | Exact subfamily settled; the full wild-hereditary conjecture remains open |
| Hanson--Igusa: for every tau-tilting finite algebra, does `X_S |-> (1-[S])^(-1)` define a homomorphism from the picture group to the units of the power-series 0-Hall algebra? (arXiv:1904.03166v5, TeX lines 1434--1438) | `proved/agent` at the full scope of the paper's 0-Hall setup; the torsion-class generator `g_T` maps to the characteristic series `h_T` | [`global-jordan-holder:9`](../CLAIMS.md#12-hanson--igusas-0-hall-picture-group-conjecture) | Formal conjecture settled; never retarget |
| Barnard--Hanson: is a semibrick pair over a tau-tilting finite algebra completable exactly when its smallest containing wide subcategory has the same number of simples? (arXiv:2010.08645v3, TeX lines 2408--2415) | Refuted over every field by the radical-square-zero diamond algebra; the four arrow modules form a full-rank noncompletable pair whose wide closure is `mod A`; exact QPA checks over `Q`, `GF(2)`, and `GF(5)` | [`paper-conjecture-resolutions:12`](../CLAIMS.md#13-barnard--hansons-full-rank-semibrick-pair-conjecture-is-false) | Formal conjecture and the preceding stronger full-rank expectation are settled negatively; never retarget |
| McMahon: is every resonant collection of wide subcategories for the `d`-Auslander algebra of linearly oriented type `A_n` totally ordered by `prec`? (arXiv:1808.05184v1, TeX lines 642--646) | Refuted over every field already for `d=2,n=3` by the paper's own explicitly resonant nonnested pair; its nonzero overlap makes both Hom-vanishing directions fail, including under the indecomposable-only reading | [`paper-conjecture-resolutions:13`](../CLAIMS.md#14-mcmahons-resonant-total-order-conjecture-is-false) | Formal conjecture settled negatively; any repaired disjoint/canonical formulation is a different statement |
| McMahon: are `d`-strong torsion classes in bijection with maximal support pre-`d`-tilting modules? (arXiv:1808.05184v1, TeX lines 535--537) | Refuted over `GF(2)` already for the paper's `d=2`, type-`A_3` example: at least `64` strong classes versus at most `59` pre-tilting candidates even under the support-quotient reading; exact Python-QPA support, Ext, and quotient-closure census | [`paper-conjecture-resolutions:14`](../CLAIMS.md#15-mcmahons-strong-torsionmaximal-pre-tilting-conjecture-is-false) | Formal conjecture settled negatively; a restricted replacement correspondence would be a different statement |
| Marczinzik: for local self-injective `A` and indecomposable nonprojective `M`, is `End_A(A direct-sum M)` a finitistic Auslander algebra of dominant dimension `2`? (arXiv:1701.00972v2, TeX lines 479--482) | Refuted by the published commutative `F_2` example in Böhmler–Marczinzik, arXiv:2608.09701v1 | — | Formal conjecture settled negatively over `F_2`; the second Tachikawa conjecture remains unaffected because `Ext^3(M,M)` is nonzero |
| Caldero--Chapoton--Schiffler: “Suppose the situation of Proposition `shortest`(2). Then the winding number `a` is equal to `1` if `p_21` is a shortest path.” (arXiv:math/0411238v1, TeX lines 743--747) | `proved/agent` at the full stated simply-laced Dynkin scope: winding is total orbit degree, the natural mutated potential is homogeneous of degree one, and every shortest-path cycle occurs in it with nonzero coefficient | [`paper-conjecture-resolutions:16`](../CLAIMS.md#17-caldero--chapoton--schifflers-winding-number-conjecture-is-true) | Formal conjecture settled positively; equivalently every oriented chordless cycle has natural orbit degree one |
| Ardizzoni--Galluzzi--Vaccarino: “The image of the embedding `Harr^2(V_n(A),{_f k}) -> Ext^2(M,M)` contains the subspace of `Ext^2(M,M)` of the obstructions to integrate the infinitesimal deformations of `M`.” (arXiv:1307.4304v3, TeX lines 178--184) | `proved/agent` at the full stated scope; more strongly, the point and module obstruction classes commute with the embedding for every small commutative base extension | [`paper-conjecture-resolutions:17`](../CLAIMS.md#18-ardizzoni--galluzzi--vaccarinos-obstruction-image-conjecture-is-true) | Formal conjecture settled positively; exclude from future target selection |

## Settled by checked literature or source correction

These were encountered as possible targets but cannot count as new repository
resolutions.

| Target | Checked closure | Repository locator |
|---|---|---|
| Singular Presilting Conjecture of Chen--Hu--Qin--Wang (arXiv:2011.02729v1, TeX lines 246--253) | Refuted in positive characteristic by Xi--Zhang, arXiv:2608.29044v1; their local radical-cube-zero examples can be taken over algebraically closed fields of positive transcendence degree | [`homological-implications:68`](../../homological-implications/CLAIMS.md#68-the-singular-presilting-conjecture-is-false-in-positive-characteristic) |
| Krause's almost-split finite-presentation conjecture (arXiv:1403.6039v2, TeX lines 829--835) | Šaroch proves the stronger arbitrary-ring characterization of codomains of right almost split maps in arXiv:1504.01631v4, TeX lines 435--450 | [`paper-conjecture-resolutions:22`](../CLAIMS.md#23-krauses-almost-split-finite-presentation-conjecture-is-true) |
| Odd Ext multiplicity conjecture for Auslander--Gorenstein Nakayama algebras | Shen proves a stronger Artin-algebra statement in arXiv:2607.17497v1 | [`odd-ext-nakayama`](../../odd-ext-nakayama/LEDGER.md) |
| Auslander--Reiten-map characterization of Auslander--Gorenstein algebras | Klász--Kleinau--Marczinzik--Marquardt prove it over every field in arXiv:2608.03856v1 | [`ar-map-characterization-paper-review`](../../ar-map-characterization-paper-review/LEDGER.md) |
| Han's conjecture | Refuted by Kong--Liu--Shen, arXiv:2608.00177v1 | [`han-counterexample-paper-review`](../../han-counterexample-paper-review/LEDGER.md) |
| Auslander--Reiten--Smalø problem `P10` on bounded endomorphism rings | Smalø--Venås (1998) solve the full Artin-algebra problem; the repository supplies the second printed alternative and a split strengthening | [`bounded-endomorphism-rings`](../../bounded-endomorphism-rings/LEDGER.md) |
| Connected Auslander-regular-poset echelonmotion conjecture | The stronger acyclic Auslander-regular-algebra theorem in arXiv:2604.02146v1 closes it | [`terminal-ideas-campaign`](../../terminal-ideas-campaign/LEDGER.md) |
| Modular-lattice echelonmotion cover-number conjecture | Defant, arXiv:2605.19979v1, gives a proof | Selection audit recorded in the present umbrella note below |
| Injective dimension of the Jacobson radical equals global dimension | Chen--Iyengar--Marczinzik, arXiv:2210.08691v1, prove Marczinzik's conjecture | Selection audit recorded in the present umbrella note below |
| Kuznetsov's maximal-length exceptional-collection conjecture | Krah constructs a non-full exceptional collection of the required length and explicitly records the refutation in arXiv:2304.01269v2, TeX lines 325--328 | Selection audit recorded in the present ledger |
| Orlov's conjecture excluding phantoms `Perf R` for smooth finite-dimensional dg algebras | Krah's same example refutes it, arXiv:2304.01269v2, TeX lines 329--333; the original statement is arXiv:1907.08162v2, lines 1916--1918 | Selection audit recorded in the present ledger |
| Marczinzik's NASG finitistic-Auslander conjecture | Gélinas proves the stronger equality of dominant and finitistic dimensions for an Artin algebra with a unique non-injective indecomposable projective module, *Algebr. Represent. Theory* 25 (2022), 793--800, DOI 10.1007/s10468-021-10046-w; the original conjecture is arXiv:1701.00972v2, TeX lines 679--683 | Selection audit recorded in the present ledger |

## Historical records

The repository contains two negative answers to questions in a Marco Armenta
paper: smooth derived invariance of tau-Hochschild theory and the proposed
Hochschild action on tau-cohomology in
[`tau-hochschild-derived-invariance`](../../tau-hochschild-derived-invariance/LEDGER.md).

## Explicit non-results and non-targets

- The owner's joint paper arXiv:2608.18024v1 is excluded as a campaign
  target because its conjectures were already considered in full in the
  authors' own research thread without a useful next step.  Its downloaded
  source remains available only for reference and background.
- The semisimple observation `A=K` for the Marczinzik--Owens
  local-commutative conjecture is a removable formulation edge case. It has
  been deleted from the Cartan thread's claim catalog and is not a resolution.
- The former “Conjecture C” about principal-interval certificates was an
  internal working conjecture, not a paper statement. Its refutation remains
  mathematical method evidence only.
- Internal Conjectures A and B in the pure-injective theory program are not
  eligible unless a matching external paper statement is identified.

## Current selection boundary

The Børve--Horiatakis--Kalck Conjecture A campaign has been transferred, by
owner direction, to the dedicated
[`magnitude-module-categories`](../../magnitude-module-categories/LEDGER.md)
thread. That thread owns its exact target, proof routes, and new claims.
This umbrella retains its historical claims and settled-conjecture index
for target deduplication. Its current allocated target is Li--Zhang's
classification, under the September 13 mandate above; the older candidate
lists below are historical discovery records.

The preceding successful return was Claim [35](../CLAIMS.md#35-zig-zag-principal-quiver-grassmannians-have-the-conjectured-deepest-fiber).
Claim [34](../CLAIMS.md#34-incoming-semibricks-determine-bounded-torsion-classes) proves Treffinger's incoming/outgoing semibrick determination
conjecture, and Claim [35](../CLAIMS.md#35-zig-zag-principal-quiver-grassmannians-have-the-conjectured-deepest-fiber) proves Fedotov--Feigin's zig-zag deepest-fiber and
component conjecture.  Dequêne--Roy's different conjecture
`conj:latticequotient` remains settled by Claim [30](../CLAIMS.md#30-dequêne--roys-diamond-mutation-quotient-is-boolean).  Claim [32](../CLAIMS.md#32-self-injective-algebras-are-non-counital-frobenius) was already
proved by
Chirvasitu, arXiv:2509.21435v1, before the repository's independent proof, so
it is a target-selection correction rather than a successful campaign return.
The next target must pass both the internal settled-conjecture registry and a
forward-citation audit before allocation.  Claim [31](../CLAIMS.md#31-minimal-dimensional-principal-quiver-grassmannians-are-equidimensional) previously proved
Fedotov--Feigin's principal-quiver-Grassmannian
equidimensionality conjecture by the incidence-section realization and
Krull's height theorem.  Claim [30](../CLAIMS.md#30-dequêne--roys-diamond-mutation-quotient-is-boolean) previously proved Dequêne--Roy's
diamond-mutation quotient conjecture at full scope.
Claim [27](../CLAIMS.md#27-treffingers-connected-bounded-length-torsion-lattice-conjecture-is-false) previously refuted Treffinger's connectedness Conjecture 3.18 for
the complex Kronecker algebra at length bound `2`.
Claim [34](../CLAIMS.md#34-incoming-semibricks-determine-bounded-torsion-classes) now proves the same paper's semibrick-determination Conjecture 3.19;
the incoming semibrick alone is sufficient.
Claim [26](../CLAIMS.md#26-millers-solvable-subgroup-detection-conjecture-is-true) previously proved Miller's solvable-subgroup detection conjecture by
Solomon induction at its full stated scope, but group representation theory is
outside the current target-selection boundary.
Gorsky--Williams Conjecture 3.26 was reattacked in the four-source union
campaign; Claim [3](../../global-jordan-holder/CLAIMS.md#3-artin-finiteness-and-maximal-green-sequences) now proves it for every Artin algebra. The split-field uniseriality argument is supplemented by the socle and tail-submodule argument for nonsplit algebras.
Xin--Zhang Question4.17 was historically released under the formal-Conjecture
rule. The later homological-implications campaign explicitly admitted recorded
Questions and answered it negatively: a connected 18-dimensional string
algebra has red punctures in every saturated geometric model but none of
the three literal-arrow configurations
([paper-conjecture-resolutions:72](../../paper-conjecture-resolutions/CLAIMS.md#72-red-punctures-need-none-of-xin-zhangs-three-configurations)).
This symbolic constructing-agent proof is not independently audited. The
question is now closed as stated, while a formulation permitting subdivisions
is not addressed. It must not be reselected as an open target.
The exact `D4` witness from the preceding return remains recorded above;
Gorsky--Williams Problem 8.4(i) is open but ineligible unless explicitly
authorized.  Claim [23](../CLAIMS.md#23-krauses-almost-split-finite-presentation-conjecture-is-true) records Šaroch's full literature proof of Krause's
almost-split finite-presentation conjecture, but that discovery is explicitly
nonterminal and did not satisfy the campaign.  The Stai density conjecture was
released at the exact reverse-gradability obstruction recorded above and
remains open.  Claim [22](../CLAIMS.md#22-fontaine--plamondons-exceptional-unitary-frieze-bound-is-true) proves Fontaine--Plamondon's formal nodewise
unitary-frieze bound in the exceptional types `E6`, `E7`, `E8`, and `F4`;
claim [21](../CLAIMS.md#21-the-tame-maximal-green-finiteness-conjecture-is-true) is a literature closure and likewise would not meet the strengthened
future return condition.

Claim [16](../CLAIMS.md#16-marczinziks-local-finitistic-auslander-conjecture-is-false) previously refuted Marczinzik's formal local-self-injective
finitistic-Auslander conjecture.  Its counterexample is over every field and
gives dominant dimension `4` instead of `2`; the later public `F_2` example
independently corroborates the contradiction.

The owner-paused no-gap campaign remains open in wild hereditary type.  Claim [11](../CLAIMS.md#11-no-gap-holds-through-rank-five-for-dynkin-multiple-edge-free-reductions) settles the exact rank-at-most-five Dynkin-reduction family; any future
resume must address one of the two obstructions in its owner-direction
checkpoint rather than repeat unstructured bounded enumeration.

The linear-Nakayama enumeration target is resolved by
[`linear-nakayama-enumeration:1`](../../linear-nakayama-enumeration/CLAIMS.md).
Ringel's filtration/type-finiteness target is resolved by claim [1](../../ringel-brick-chain-filtrations/CLAIMS.md#1-uniform-finiteness-of-torsion-parts-filtrations-and-brick-labels) for all
finite-dimensional algebras over fields, but not yet for arbitrary Artin
algebras. The exact residual issue there is whether finiteness of solid
submodules (`Hom_A(U,M/U)=0`) extends to a module-finite algebra over an
infinite non-field commutative Artinian base. Ringel's separate universal
factorial bound is refuted by claim [18](../../ringel-brick-chain-filtrations/CLAIMS.md#18-generic-kronecker-filtration-counts-and-failure-of-the-factorial-bound); its representation-finite and
tau-tilting finite restrictions remain open here.
The broader candidate audit also left the Marczinzik--Owens large local
cluster-tilting problem and Cianci--Ottina's finite-`T_0` torsion bound
unresolved. The formerly open Cruz--Marczinzik gendo-symmetric bimodule
injective-dimension equality is now refuted by claim [8](../CLAIMS.md#8-the-gendo-symmetric-bimodule-injective-dimension-equality-is-false).
The ordinary Guo--Igusa comparison is proved by claim [9](../CLAIMS.md#9-derived-delooping-is-bounded-by-sub-derived-delooping).  Its general-`k`
extension is refuted by claim [10](../CLAIMS.md#10-the-general-k-delooping-comparison-is-false) already for `k=2`, over `GF(2)`, `GF(3)`, and
`GF(5)`, for a six-dimensional local monomial algebra.

The next target must be outside every row above. Existing open campaigns such
as Cartan determinant, Gorenstein symmetry, stable-simple rank, Yamagata, and
self-orthogonal tau-tilting retain their own owner direction and are not
silently duplicated here. Parked targets may be resumed when the owner has
allowed it, but a new attack still begins from their current canonical
boundary rather than restarting their earlier search.

Promising unallocated paper-stated candidates after the initial audit are:

- Cianci--Ottina's finite-`T_0` torsion bound
  `torsion H_k(X) => |X|>=2k+11` for `k>=2`;
- Stai's density conjecture for periodic orbit categories and piecewise
  hereditary algebras.

The nonsemisimple Marczinzik--Owens local-commutative cluster-tilting
conjecture is separately allocated and owner-paused in the
[Boehmler--Marczinzik campaign](../../boehmler-marczinzik-counterexample-campaign/LEDGER.md).
It is not an unallocated target. Cianci--Ottina is also outside the current
representation-theory scope; its presence in this historical candidate list
does not authorize allocation.

Each requires a fresh current-literature check before allocation.

The current first question of Klász--Marczinzik--Thomas,
arXiv:2501.09447v2, TeX lines 907--912, asks about `2`-Gorenstein acyclic
quiver algebras.  It is not excluded by the historical v1 row above and remains
open in this repository.  The v1 witness is cyclic and has `pd I^1=6`.  The
2026-08-12 v2 search found no counterexample through the recorded structured
small-rank boundary and was pivoted after diminishing returns; a future attack
must begin from that boundary rather than rerunning it.

The Gélinas higher double-Ext conjecture was selected outside that provisional
list because its map admits a derived-duality interpretation.  The resulting
triangle-identity proof is claim [2](../CLAIMS.md#2-gélinass-higher-double-ext-map-is-a-section).  A later pivot to Ingalls--Paquette
Conjecture 4.7 produced the cyclic-Nakayama counterexample in claim [3](../CLAIMS.md#3-ingalls--paquette-conjecture-47-is-false).  Zhang's
maximal type-`B`/`D` Dynkin-frieze conjecture was then proved by reducing all
type-`D` friezes to periodic Farey chains and deriving a sharp denominator
bound; this is claim [4](../CLAIMS.md#4-exact-maximal-entries-in-type-b-and-d-dynkin-friezes).  The v1 Klász--Marczinzik--Thomas 1-Gorenstein Bruhat
converse was subsequently refuted by a cyclic Nakayama algebra; this is claim [5](../CLAIMS.md#5-the-v1-1-gorenstein-coxeter-bruhat-converse-is-false).  Version 2 strengthened that question to the still-open `2`-Gorenstein
acyclic case.  The settled targets at their recorded version and scope are
excluded, and the umbrella remains available as the exclusion registry for
subsequent targets.

The owner resumed the campaign on 2026-08-12.  A complete finite
support-`tau`-tilting computation for an eight-dimensional radical-square-zero
algebra then produced two maximal green sequences comparable in the summand
order but not in the deformation order, refuting Gorsky--Williams Conjecture
4.11; this is claim [6](../CLAIMS.md#6-gorsky--williams-conjecture-411-is-false).  That resolution meets the resumed campaign's success
condition.  The owner subsequently requested pairwise separation of all three
orders, with a proof of equality also accepted for a remaining pair.  The same
finite census, combined with the canonical HN maximum for acyclic quivers,
separates deformation from HN.  Summand versus HN is the remaining active
pairwise question but is not the live target after the owner's redirection;
the exact and bounded search boundary is recorded in
[`2026-08-12-131436-gorsky-williams-deformation-hn-separation.md`](2026-08-12-131436-gorsky-williams-deformation-hn-separation.md).

The next representation-theory target selected after that redirection was the
KMT v2 question above.  When its computational route reached diminishing
returns, the campaign pivoted to Guo's left-serial unbounded-gap question.
The path-arm reversal bound in claim [7](../CLAIMS.md#7-left-serial-delooping-gaps-are-at-most-one) resolves both the ordinary and derived
delooping versions, and Guo's Example 4.7 shows that the ordinary gap-one
bound cannot be improved.

## Audit record

See
[`2026-08-06-215944-initial-resolution-registry-and-eligibility-correction.md`](2026-08-06-215944-initial-resolution-registry-and-eligibility-correction.md)
[`2026-08-06-222201-directed-path-independence-echelon-counterexample.md`](2026-08-06-222201-directed-path-independence-echelon-counterexample.md),
and
[`2026-08-07-074255-gelinas-conjecture-audit.md`](2026-08-07-074255-gelinas-conjecture-audit.md)
(independent audit of the Gélinas resolution), and
[`2026-08-09-231058-ingalls-paquette-conjecture-4-7-counterexample.md`](2026-08-09-231058-ingalls-paquette-conjecture-4-7-counterexample.md), and
[`2026-08-10-053756-zhang-maximal-dynkin-frieze-conjecture.md`](2026-08-10-053756-zhang-maximal-dynkin-frieze-conjecture.md), and
[`2026-08-11-001621-kmt-bruhat-counterexample.md`](2026-08-11-001621-kmt-bruhat-counterexample.md),
and
[`2026-08-11-155106-kmt-v2-scope-correction.md`](2026-08-11-155106-kmt-v2-scope-correction.md), and
[`2026-08-12-043127-gorsky-williams-counterexample.md`](2026-08-12-043127-gorsky-williams-counterexample.md), and
[`2026-08-12-100846-gorsky-williams-counterexample-audit.md`](2026-08-12-100846-gorsky-williams-counterexample-audit.md)
(independent audit of the Gorsky--Williams resolution and manuscript), and
[`2026-08-12-131436-gorsky-williams-deformation-hn-separation.md`](2026-08-12-131436-gorsky-williams-deformation-hn-separation.md), and
[`2026-08-12-171126-left-serial-delooping-gap-bound.md`](2026-08-12-171126-left-serial-delooping-gap-bound.md), and
[`2026-08-13-000838-ringel-factorial-reduction-and-search-boundary.md`](../../ringel-brick-chain-filtrations/notes/2026-08-13-000838-ringel-factorial-reduction-and-search-boundary.md), and
[`2026-08-13-013303-cruz-marczinzik-gendo-symmetric-counterexample.md`](2026-08-13-013303-cruz-marczinzik-gendo-symmetric-counterexample.md), and
[`2026-08-13-042003-derived-versus-sub-derived-delooping.md`](2026-08-13-042003-derived-versus-sub-derived-delooping.md), and
[`2026-08-17-102349-gorsky-williams-jhp-partial-theorems.md`](../../global-jordan-holder/notes/2026-08-17-102349-gorsky-williams-jhp-partial-theorems.md), and
[`2026-08-17-194950-hanson-igusa-zero-hall-conjecture.md`](2026-08-17-194950-hanson-igusa-zero-hall-conjecture.md), and
[`2026-08-17-205718-mcmahon-resonant-total-order-counterexample.md`](2026-08-17-205718-mcmahon-resonant-total-order-counterexample.md), and
[`2026-08-18-202532-tame-maximal-green-finiteness-conjecture.md`](2026-08-18-202532-tame-maximal-green-finiteness-conjecture.md), and
[`2026-08-19-005204-fontaine-plamondon-exceptional-unitary-bound.md`](2026-08-19-005204-fontaine-plamondon-exceptional-unitary-bound.md), and
[`2026-08-19-231521-gorsky-williams-coxeter-inclusion-counterexample.md`](2026-08-19-231521-gorsky-williams-coxeter-inclusion-counterexample.md), and
[`2026-08-20-101122-treffinger-connected-torsion-lattice-counterexample.md`](2026-08-20-101122-treffinger-connected-torsion-lattice-counterexample.md).

The September 8 full-Artin JHP checkpoint produces `data/global-jordan-holder/jhp-artin/gorsky-williams-citations.json` and `data/global-jordan-holder/jhp-artin/gorsky-williams-title-citations.json`. The identifier query failed on a shortened metadata title; the exact-title retry completed Semantic Scholar with two results but OpenAlex remained unmatched. The proof is analytic.
