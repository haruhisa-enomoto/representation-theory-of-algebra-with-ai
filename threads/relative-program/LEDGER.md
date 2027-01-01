# Thread: relative-program

Status: finite-type bijection and arbitrary cardinal counts at finite sizes with enough projectives and injectives resolved (38, 145, proved/agent). Streamlined proofs and their remaining dependencies are mapped below. Dec 16 general theory program paused.
Active mode: directed investigation (infinite type, 2027-01-01); [Finite-size AR campaign](CAMPAIGN.md) resolved.
Companion Lean formalization: `extriangulated-equidistribution-formalization` (four targets verified, see scope).
Last updated: 2027-01-01T10:01:21+09:00 by Codex /root
Claim catalog: CLAIMS.md
Active state: none

## Owner direction

Owner direction, 2027-01-01, natural infinite-type proofs and positive focus, verbatim:

> Good, but you may guess, I am not satisfied with infinite case. Still too complicated and I can see no reason why we should care about torsion class or bricks or stability or pencil or alg group action etc. What do you think about these?

> 2 is a bit technical. So pursue 1 and 3 and repeat until you think I will comment "oh now it seems proofs or every machinery are very natural"

> Actually, we are not so interested in "why this method fails: counterexample exist". Codex tends to explain and pursue "possible shortcuit is impossible" type of negative results by constructing engineered complex delicate counterexample, which I think adds very little value to actual positive direction.

Interpretation (agent) — prioritize (1) a direct, natural positive proof of the one-finite-count theorem without torsion-class/brick/stability/HRS-tilt/pencil/group-action or universal-localization machinery, and (3) the intrinsic approximation-theoretic framing of infinite-type equidistribution; focus on positive theory rather than engineered counterexamples to shortcuts.

Owner direction, 2027-01-01, finite-type simplification/equivalence and infinite-type conceptual proofs (via surrogate relay with GPT-6.3 Astra), verbatim:

> Then I want you to try about extri-cat equidistribution. Currently for finite type we have clear induction proof, and independent codex proposed somewhat mutation theoretical combinatorial proofs. So I want codex to simplify these two, and also prove equivalence of these two bijections in good nice way. And then I obviously want infinite case. Current proof uses still heavy machinaries, so I want "Aha" for infinite case proofs. We don't have to stick to e.g. graph interpretation etc. Some typical mistakes or cons of codex is that he treat my words too literaly and stick to my direction and previous wordings, so when I said "graph looks interesting and intuitive", then he too stick to this approach and narrow scope to it hiddenly. So I want you to do these two things and pursue until you think "oh now Haruhsia Enomoto will satisfy and enjoy the results". Use GPT-6.3 Astra with high effort. Good luck!

Interpretation (agent) — simplify both finite-type proofs (costable induction and mutation/combinatorial) and prove direct agreement of their bijections; explore genuinely simpler infinite-type proofs (two-sided hulls, the missing-end / finite-count alternative, and arbitrary-cardinality comparison) without treating the graph framing literally; keep `paper/` and `formalization/` read-only.

[Owner direction, 2026-12-31, on simplifying the missing-end
argument](QUESTIONS.md#original-questions-and-scope).

[Owner direction, 2026-12-31, on a poset defined without either
kind of closed family](QUESTIONS.md#original-questions-and-scope).
Finite type suffices first.

Owner direction, 2026-12-30, on realizing components as Hasse quivers

> Actually I am not interested in components not containing quot-closed. So you may consider question variant which exclude it, and so pursue it.

Interpretation (agent) — restrict the current poset question to
components containing a deflation-closed vertex. Keep infinite
extriangulated and exact categories in scope.

[Owner direction, 2026-12-30, questions about adjacency, mutation, orders and
the two ends of components](QUESTIONS.md). The graph is the one drawn
in the local AR Atlas.
The [scope includes infinite components in extriangulated and
exact categories](QUESTIONS.md#when-the-component-itself-is-infinite).

Owner direction, 2026-12-29, conceptual simplification of the infinite-type proof

> Good, try simplification which "I (Haruhisa Enomoto)" will like the entire proofs or conceptual things or new theories, so that after new theory or general theorems etc our bijection and key lemmas or propositions becomes like "oh we have this beautiful theory, very intuitive and interesting or new findings in its own, then apply it to our case, oh we obtain bijections or lemmas or etc!".

Interpretation (agent) — directed investigation of the mechanisms
behind the finite-size theorem, with the earlier preference for
finite counts and algebraically closed fields. The live draft and
preparing a PDF are outside this investigation.

Owner direction, 2026-12-27, finite-size equidistribution in infinite type

> Actually then obviously I suspect we can prove it under AR duality and enoug proj and inj (or progen inj cogen finite genration) assumption, so go ahead for that direction.

Interpretation (agent) — directed investigation of this question within
the otherwise paused program.

Owner direction, 2026-12-16, pause of the equidistribution investigation

> Okay pause and commit. No further investigation for now.

Owner direction, 2026-12-16, theory behind equidistribution

> Build a general theory around our new proofs of equidistribution conjecture: it seems that we can prove it under even extri cat, but mysterious coxeter groups and Z-covering of AR quiver appears, and proofs are a bit technical. So And the aim is that we want "hidden theory" behind current proof. Of course it is important that we have a proof, but we are not sure why this works at all. Currently our proof is a kind of "engineer lot so that we have proof, without noticing any surrounding new mathematics or hidden beautiful theories or natural connection to other areas". So I want to "conceptualize" (or Grothendieck-alize) our proofs, and related surrounding beautiful hidden theorems yet to be discovered, because we are blind at general mechanisms or related theories. This is open-ended. So explore freely and seek for new interesting "Aha" math as you like, as mathematician usually prefer and do, instead of one-shot huge countereaxmple constructions. So enjoy math!

Interpretation (agent): develop the mechanisms behind both proofs in
this thread, including their specialization to modules. The separate
dormant questions below and the live paper are outside this program.

Owner direction, 2026-12-15, finite-exact equidistribution request

> Settle the following extension of equidistribution conjecture:
> Let E be a Hom-finite exact category with finitely many indecomposables up to isomorphisms over a commutative artinian algebra.
> Then do the number of deflation-closed subcategories of size i and inflation-closed subcategories of size i coincide?

Owner direction, 2026-12-15, clarification

> Sorry assume idem comp.

Owner direction, 2026-12-15, extriangulated extension

> Good. Then actually does it generalize to extriangualted category also?

Interpretation (agent): keep idempotent completeness, Hom-finiteness
and finite type for the extriangulated question. The other parts of the July 12 deformation
program remain dormant. The earlier bounded Carrier-Theorem
attack is spent and needs a new idea or owner steer. Do not pursue the
quiver-free CFY dichotomy; the SP problem remains in `td-interpolation` and
rank-polynomial questions that migrated to BH remain there.

## Conventions

`A` is representation-finite artin, split/algebraically closed where stated;
subcategories are subsets of `ind A`. `E` is an extension-closed subcategory of
`mod A` (or a finite Krull--Schmidt exact category with nilpotent radical) with
an induced or coarser exact structure. A deflation is an admissible epimorphism;
`D(E)`/`I(E)` mean admissible-quotient-/admissible-subobject-closed
subcategories, not Sauter's two-out-of-three terminology. Exact structures on
`mod A` are indexed by subsets `D` of nonprojective indecomposables/AR
conflations; `E_D` denotes the vertex. A nonempty bi-closed `U` is stuck when
it has no simultaneously relatively split-projective and split-injective
object. Relative OP profiles use the number of present indecomposable
isoclasses. Memo numbers are forked; cite filenames.

## Current theory map

### Infinite type through approximations

For a finite deflation-closed T with a projective deflation onto
a generator, the canonical matching is defined exactly when
[that projective admits a left approximation](notes/2027-01-01-090321-one-approximation-decides-whether-a-closed-family-has-a-partner.md)
by its hull. With enough of both ambient boundaries these are precisely
the functorially finite hulls on each list (248). Weak kernels which
are inflations and the dual condition suffice throughout. This covers
finite windows of t-structures with enough of both boundaries. See [the exact examples](notes/2027-01-01-090321-admissible-kernels-and-a-gorenstein-example-in-dimension-two.md)
for abelian categories without ambient hypotheses, quasi-abelian
categories, relative structures and the change from Gorenstein
dimension one to two (249).

For a direct proof using one finite count, [the finite union](notes/2027-01-01-090321-one-approximation-decides-whether-a-closed-family-has-a-partner.md#5-the-precise-test-using-the-finite-union)
gives a particular approximation to test. [Acyclicity after an exact
functor](notes/2027-01-01-090321-a-finite-count-rules-out-cycles-after-an-exact-functor.md) uses the count positively and treats the relative
parallel arrows even over the dual numbers (250). [The elementary
parallel-arrow dichotomy](notes/2027-01-01-090321-packing-copies-of-parallel-arrows-and-lifting-a-generator.md) handles an arbitrary test module over
any field and transfers a generator through presentations (251).
A direct proof for general hulls under the same restrictions remains
open. The established proof of the numerical statement is in item 3.

[Generators pass both ways through the annihilator reduction](notes/2027-01-01-091753-generators-pass-both-ways-but-the-count-can-grow.md)
(252). The finite count controls lists splitting on all mixed sums.
The count itself can grow even starting in Dynkin D₄. In the reduced
category minimal objects filter every object, but [infinitely many
minima can coexist with a finite singleton count](notes/2027-01-01-091753-infinitely-many-minimal-objects-with-finite-singleton-count.md), and even
[the unique shortest object](notes/2027-01-01-091753-the-unique-shortest-object-and-removing-projectives.md) can fail on powers (253).
[Maximal minima under ordinary surjection](notes/2027-01-01-091753-maximal-minimal-objects-and-two-failures-of-acyclicity.md) give a direct proof
for hereditary reduced algebras when they dominate all minima, in
particular for bounded minimal lengths. On all minima there can be
extension cycles even with both counts finite at every size (254).

For arbitrary reduced algebras [remove all relative projectives at once](notes/2027-01-01-100121-removing-all-relative-projectives-at-once.md)
(259). The smaller test has exactly as many simple types as the
shortfall in projective types and becomes projective-free after
annihilator reduction. Lifting splitting families still allows
the old projectives as subobjects. Directly in the hull,
[the quotient by maps becoming projectively trivial after a deflation](notes/2027-01-01-100121-what-survives-every-deflation-in-a-hull.md)
detects the missing end and supplies an infinite chain avoiding
any fixed finite list (260). Its dual on the module side is
[an idempotent subfunctor detecting right approximations](notes/2027-01-01-100121-the-submodule-that-survives-all-deflations.md)
(261). The remaining implication for this approach is that a
finite ambient count forces a nonzero functor taking deflations
onto to have a simple quotient.

For hereditary tests [delete any nonzero projective](notes/2027-01-01-094617-deleting-a-projective-of-a-hereditary-test-category.md)
to reduce to a smaller hereditary algebra. [Sink reflection](notes/2027-01-01-094617-sink-reflection-and-nonnegative-hereditary-forms.md)
gives an elementary proof for all acyclic quivers with nonnegative
quadratic form over any field (255). [Adjoining a sink](notes/2027-01-01-094617-adjoining-a-sink-and-removing-the-part-invisible-there.md)
also gives the proof on wild quivers when each incoming map of W
has at most one independent relation (256). With several relations,
a star transfers generators, but a three-vertex example prevents
unrestricted transfer of splitting lists.

[Adjoining a source and deleting a vertex in the socle](notes/2027-01-01-094617-a-splitting-family-survives-adjoining-a-source.md)
give reductions even with relations (257). [One extra arrow killing
all longer paths through it](notes/2027-01-01-094617-adding-one-arrow-which-kills-all-radical-paths.md) gives a generator test
and a partial converse via the old projectives (258). These methods
leave the general projective-free wild hereditary case and coupled
relations open for an elementary proof.

### Reading order for equidistribution

1. **Finite type (38).** [The diamond and the last almost split row](notes/2027-01-01-020357-a-diamond-for-mutations-and-the-last-almost-split-row.md)
   gives costable induction in §2, mutation in §§3–5 and their direct comparison
   in §6. Arbitrary single exchanges terminate. Biadditivity of extensions suffices.
2. **Two-sided hulls in arbitrary type (241).** [Two lifts of a mutation path](notes/2027-01-01-023103-two-lifts-of-a-mutation-path-in-an-infinite-hull.md)
   uses a pullback to retain enough projectives and lifts the shorter path
   to identify maximal mutation with the costable matching. This applies to
   module categories of representation-infinite Artin algebras too. Arbitrary
   single exchanges can now continue forever.
3. **Missing end and one finite count (135, 149, 246).** Over an algebraically
   closed field read [Two simple objects](notes/2027-01-01-025906-two-simple-objects-for-the-missing-end.md)
   §1, [shortest quotients and separation](notes/2027-01-01-031716-a-shortest-quotient-exposes-the-missing-weight.md) in place of §2, then §§3–5.
   The proof uses the tilted heart, two smaller problems at each face and
   general presentations. For the Artin base use [the local argument](notes/2026-12-29-093306-one-finite-count-without-ambient-ar-serre-duality.md).
4. **Arbitrary cardinal counts (145).** [The combined test and counting argument](notes/2027-01-01-023103-arbitrary-cardinal-counts-without-ambient-ar-duality.md)
   needs no ambient AR–Serre duality. For the marked row use §5 of Two simple
   objects on a nonlength ray over an algebraically closed field. For covered
   rays use [retention by image modules](notes/2027-01-01-031716-retaining-a-covered-ray-by-comparing-image-modules.md), with [restriction](notes/2026-12-29-065827-a-chain-after-restriction-at-a-covered-extreme-ray-over-a-local-base.md)
   and [prescribed shifts](notes/2026-12-29-063227-all-finite-sizes-with-prescribed-projective-shifts.md). For general residue fields
   the earlier splitting and descent results still enter. This compares totals.
   If one count is finite at a size exceeding the zero closure, matching
   preserves hulls at all finite sizes.

### Related mechanisms and alternatives

[Annihilator lifting and the example without bricks](notes/2027-01-01-025906-lifting-through-an-annihilator-and-a-missing-end-without-bricks.md)
and [translation after reduction](notes/2027-01-01-031716-translation-finite-separation-and-pencils-before-rank-one.md) explain the role of injectives (244, 247).
[Generation modulo semistables](notes/2027-01-01-025906-generation-modulo-the-semistable-category-by-one-pullback.md) gives the perturbation
estimate by a pullback (245). [The trace variant](notes/2027-01-01-025906-a-trace-coordinate-and-an-open-set-for-all-multiplicities.md)
gives open splitting over infinite fields (234).

**[From a rank-one test to a flag](notes/2027-01-01-023103-from-the-snake-lemma-to-a-common-flag.md).**
Over an algebraically closed field two lattices of subspaces in
the snake sequence give the common flag and the strict-sign
criterion without tilting (242). [Triangular elimination](notes/2027-01-01-023103-splitting-all-powers-by-triangular-elimination.md)
uses block permutations to split mixed powers without a cyclic
shift or a spectral operator (243). This route to the finite-count
theorem retains the convex selection of a weight and general
presentations. The [enlargement check](notes/2027-01-01-023103-splitting-all-powers-by-triangular-elimination.md#how-far-can-one-get-by-enlargement-alone)
explains the limitation of chains and singleton witnesses.

**[From a missing projective generator to the opposite families](notes/2026-12-31-195036-the-missing-projective-generator-and-a-category-of-maps-between-projectives.md)**
gives a single proof for arbitrary finite-dimensional algebras
over algebraically closed fields (149, 238–239). It uses
[optimal ranks](notes/2026-12-31-181816-the-torsion-pair-obtained-by-taking-traces-of-cokernels.md)
and a pullback argument for the uniform estimate. It retains
convexity in the multiplicities of the projectives. The rank
tests are numerically equivalent to stability inequalities.
[One cyclic shift](notes/2026-12-31-193031-one-cyclic-shift-for-ranks-and-splitting.md)
gives splitting in arbitrary multiplicities with two scalar
parameters (234–235). No hereditary hypothesis enters.

**[The category of projective maps inverted by S](notes/2026-12-31-184449-enough-projectives-among-the-maps-inverted-by-a-semibrick.md)**
has enough projectives and enough injectives precisely according
to functorial finiteness of Filt Sub S and Filt Fac S respectively,
when the summands of S are simple in one inversion category.
[Both closures](notes/2026-12-31-185635-the-two-closures-of-a-category-defined-by-inverting-maps.md)
are computed by injection and surjection (236–237).
Prescribing a second module of class m[S] gives a
[finite poset or a descending chain](notes/2026-12-31-191903-finitely-many-categories-of-inverted-maps-or-a-descending-chain.md)
of such categories (239). Failure of an end gives one
[of rank one without rigid objects](notes/2026-12-31-191457-rigidity-and-simultaneous-inversion-when-the-indices-span-a-line.md)
(238). [Reflection into the modules inverting a rigid map](notes/2026-12-31-192925-reflecting-a-module-into-the-modules-that-invert-a-rigid-map.md)
is one pushout followed by a trace quotient, with a bound on
the change in length (240).

Related proofs treat the [endomorphisms of the unique simple in
a quotient heart](notes/2026-12-31-121313-how-one-simple-object-supplies-the-closed-families-in-a-one-sided-hull.md)
and [lifting relations by Yoneda](notes/2026-12-31-121313-one-universal-quotient-suffices-for-every-multiplicity.md)
(230–231), the [hereditary special case](notes/2026-12-31-123619-a-perpendicular-category-in-which-admissible-submodules-split.md)
(232) and [irreducibility in two parameters](notes/2026-12-31-174917-two-scalar-parameters-suffice-to-make-all-powers-split.md)
(233).

**[A self-dual poset in finite type](notes/2026-12-31-002858-a-self-dual-poset-of-families-in-finite-type.md).**
One condition on rigid presentations at A, equivalently an
iteration of approximations and lifting in A alone, selects the
vertices. The condition is self-dual and the order reverses.
The Hasse components are finite lattices pairing all the
required families. The proof of the bijection can use just
the descent of ideals and local hereditary categories (228).
A [numerical test using self-extensions and traces](notes/2026-12-31-004024-detecting-the-vertices-by-two-numerical-inequalities.md)
recognizes these components inside an order on pairs of ideals
defined for every basic object, and gives the distances to
the two ends (229).

**[One order on the original families](notes/2026-12-30-235718-one-order-on-all-families-above-a-deflation-closed-family.md).**
In each finite size a single presentation test compares the families
above deflation-closed vertices in C. Equivalently use right
divisibility of ideals or inclusion of classes of deflations.
The principal filters of the minimal
elements are the selected components. Their single exchanges are
precisely the Hasse arrows, even without an inflation-closed end
(227).

**[Commuting choices and distributive lattices](notes/2026-12-30-224901-when-pairs-of-mutations-commute-acyclicity-gives-a-distributive-lattice.md).**
When all single exchanges have permanently fixed middle terms,
acyclicity suffices for a distributive lattice in any type.
If extensions have at most one partner each way, the [complete
graph description](notes/2026-12-30-225037-placing-marks-on-the-chains-and-cycles-of-the-extension-relation.md) uses marked sites
on paths and cycles (219–220).

**[A poset in arbitrary type](notes/2026-12-30-221326-recovering-the-exchanges-from-a-poset-of-hereditary-subcategories.md).**
Order hereditary subcategories by restriction. Its bottom two
levels recover all single exchanges. For exact and dg-realizable
extriangulated categories, [a covering by silting subcategories](notes/2026-12-30-221531-lifting-the-entire-component-to-silting-subcategories-over-one-vertex.md)
keeps the directions and the entire order on each arrow interval,
even in infinite neighbourhoods (212–213).

**[Lattices with infinite intervals](notes/2026-12-30-231705-a-lattice-of-lifts-without-finite-neighbourhoods.md).**
Local binary joins going out and binary meets coming in suffice
for the lattice of lifts. This includes size two. The [complete
local orders](notes/2026-12-30-231833-completing-the-outgoing-orders-and-passing-across-an-arrow.md) test existence of
joins and meets and identify intervals across each arrow (222–223).
With [two free places](notes/2026-12-30-232315-two-free-summands-and-the-triangulated-part-of-the-category.md), distinct lifts
in an acyclic component force arbitrarily many shifts in both
directions modulo the fixed family F. In exact categories they
require a nonperiodic rigid indecomposable Gorenstein-projective
over the endomorphism algebra of F (224). [A shift bound](notes/2026-12-30-232706-a-shift-bound-detects-the-order-when-two-summands-vary.md)
rules this out if one pair in the triangulated part has vanishing
positive self-extensions in all sufficiently high degrees (225).

**[Infinite components](QUESTIONS.md#when-the-component-itself-is-infinite).**
In [presilting components](notes/2026-12-30-220246-the-order-in-a-presilting-component-without-any-finiteness-of-neighbourhoods.md)
the single exchanges are still the covers for reachability.
Even then one can [lose joins, or all common upper bounds of a pair](notes/2026-12-30-220422-two-vertices-without-a-join-and-two-without-any-common-upper-bound.md)
in module categories (210–211). The possibility of a bypass of a
single exchange in an arbitrary infinite acyclic component is open.
[Two infinite paths of exchanges](notes/2026-12-30-233150-a-detour-forces-infinite-paths-in-both-directions.md)
would be necessary, one forward from the target and one backward
from the source, both within the extension and summand closure
of the finite diagram (226).
The [return test](notes/2026-12-30-222201-how-a-summand-can-disappear-and-return-and-a-correction-to-the-degree-bound.md)
forces self-extensions in degrees up to the number of arrows of
a detour, inclusive (214, correcting the auxiliary bound in §3
of the presilting note).
[Completion along a path](notes/2026-12-30-223204-carrying-a-rigid-family-along-a-path-and-two-obstructions-to-a-detour.md) gives
additional obstructions at the exchanged objects. [At least five single exchanges](notes/2026-12-30-230654-how-short-can-a-detour-across-a-single-exchange-be.md)
are needed for a detour if neither endpoint is on a cycle (221).
A [relative
syzygy pairs two induced subgraphs](notes/2026-12-30-223419-isomorphic-subgraphs-on-the-two-sides-of-a-relative-syzygy.md)
and partitions their neighbouring vertices into local intervals
(215–216).
An [acyclic interval alone](notes/2026-12-30-224102-a-single-exchange-with-an-acyclic-interval-and-a-six-step-detour.md)
can have a detour for the preprojective algebra of A₃. For acyclic components
[finite intersections of defect supports](notes/2026-12-30-224208-two-defect-supports-and-a-sufficient-condition-for-finite-components.md)
suffice to rule it out (217–218).

**[Local silting orders](notes/2026-12-30-214458-rigid-completion-and-the-local-silting-orders.md).**
Universal extensions complete a rigid family and give a short
proof of the size bound and the reverse approximation in the
hereditary graph. The simultaneous arrows correspond to
0-Auslander categories. The [AR translates of the removed
summands](notes/2026-12-30-214657-the-exchange-partner-and-the-auslander-reiten-translate.md) correspond to injectives
of the quotient algebra, while the exchange partners correspond
to projectives (207–208).

**[Exchange of a single summand](notes/2026-12-30-212220-four-ways-to-recognize-an-adjacent-arrow.md).**
Among hereditary arrows an adjacent one changes just one
summand, equivalently has one nonsplit minimal sequence. It is
a [relative syzygy](notes/2026-12-30-210808-one-exchange-as-a-relative-syzygy.md).
The [join of several mutations](notes/2026-12-30-211613-simultaneous-mutation-and-the-polygons-between-exchange-sequences.md)
is given by approximations by the remaining summands. Two
mutations give polygon relations in finite neighbourhoods
(201, 203). Uniqueness among [all nonsplit indecomposable
sequences](notes/2026-12-30-213511-one-minimal-row-versus-one-nonsplit-indecomposable-sequence.md) requires a division ring.
A [perfect matching](notes/2026-12-30-213346-a-perfect-matching-detects-when-temporary-summands-are-needed.md) detects exactly
when temporary summands are necessary on a mutation path (206).

**[The order on components](notes/2026-12-30-211004-a-lattice-over-every-component-of-the-hereditary-graph.md).**
Every [finite component, even in infinite type](notes/2026-12-30-212342-finite-neighbourhoods-suffice-in-arbitrary-representation-type.md),
is either an acyclic lattice under reachability, or cyclic
without sources or sinks. Remembering paths up to subdivision
gives a lattice above both kinds. There are [limits on the
order and on collapsing cycles](notes/2026-12-30-211940-two-limits-on-the-order-in-components-without-closed-vertices.md).
Even a two-vertex chain may lack both closed families. The
[finite test in module categories](notes/2026-12-30-212846-recognizing-a-component-with-closed-ends-without-enumerating-it.md)
detects closed ends without enumerating the component (202, 204–205).
The [common object ideal in a finite component](notes/2026-12-30-215158-the-two-closures-in-components-without-closed-vertices.md)
also detects its closed ends by the size on either side (209).

**[From the AR quiver of A₃ to the bijection](hereditary-graph.html).**
This offline introduction works out all three matches of size five
and explains how a single ideal of maps recovers both ends of a
component. It also outlines the general proof and the hypotheses
for extriangulated categories.

**[Intersect the ordinary object ideals](notes/2026-12-30-171229-intersect-the-object-ideals-in-a-component.md).**
Keep maps factoring separately through every representative
of one component. Deflation targets and inflation sources
give its two ends. Inside the hull the least ideal with these
readings is generated by a single morphism. This proof of the
common parameter uses no torsion-class coordinates (200).

**[Why a hereditary path exists](notes/2026-12-30-163936-reaching-the-other-end-by-making-injectives-projective.md).**
Keep T fixed. Require the conflations to lift maps from the
current injectives and restrict to the new hull. Projectives
pass to the smaller hull by one pullback. The return steps
give hereditary arrows by the ordinary AR pairing. This gives
the repeated s rule by opposites without a relative quotient
or any iteration on torsion classes (196).

**[Draw one arrow for each hereditary category](notes/2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md).**
Its injectives and projectives determine the full subcategory
and its conflations. Each arrow gives a whole interval of
rigid families. Components satisfying the approximation
condition and having a source and a sink parametrize the
matching. The two ends are detected by single exchanges (191).
In finite type [omitting one indecomposable](notes/2026-12-30-163321-omitting-one-indecomposable-gives-the-auslander-reiten-chains.md)
recovers the chains of AR translation. For several noninjective
omissions disjoint from their inverse translates the possible
moves form a distributive lattice (195).
For one omission the [backward irreducible arrows](notes/2026-12-30-170238-which-maps-survive-an-ordered-product-of-object-ideals.md)
explain when factoring separately through every family differs
from factoring along the path. This happens already in an
ordinary module category (198).

**[A graph on all ordinary objects](notes/2026-12-30-154430-a-graph-of-ordinary-objects-detects-the-matching.md).**
Join A to B if A⊆Q B, B⊆Sub A, extensions inside A are
detected by pullback from B and those inside B by pushforward
to A. Forget directions. Each component contains at most one
closed vertex of each kind, of maximum size. The ones with both
give precisely the matching. This works even through changes
of size. For hereditary algebras the component of the injectives
consists of all faithful rigid basic modules (188).

**[From any vertex of the same size](notes/2026-12-30-155434-all-vertices-of-the-same-size-between-the-closed-families.md).**
In the size-n component of T, s takes the unique outgoing
neighbour receiving arrows from all outgoing neighbours.
The dual rule gives q. On two-sided hulls each gives a shortest
path to its closed end, reading q in reverse. The entire graph
is the functorially finite torsion classes Θ of T-defects with
FΘ⊆Θ and FⁿΘ=0, with arrows Θ→Ω for FΩ⊆Θ⊆Ω. This also proves
the graph construction directly without AR recursion (189).

**[The intrinsic order on the component](notes/2026-12-30-160108-the-order-between-the-closed-families-and-its-spaces-of-maps.md).**
A≤B when some subbimodule of Hom from B to A has the two
approximation systems. Then q is left adjoint to s and A→B
means A≤B≤s(A). The same ordered set of choices of maps and
the same multiplication work between all comparable vertices
in a component with both closed ends (190).

**[A common defect on the two families](notes/2026-12-30-162033-the-common-defect-on-two-finite-families.md).**
The same subspace W of extensions is the defect at either end.
Then D Hom(W,−) is an exact duality between the two classes
of defects. Under it the defect operations are adjoint, and the
stability conditions correspond on the full torsion intervals
before imposing functorial finiteness (192).

**[Every interval has its own defect coordinates](notes/2026-12-30-162320-torsion-classes-and-the-defect-operation-on-any-interval.md).**
Tensoring changes coordinates and commutes with the defect
operation (193). The [single exchanges](notes/2026-12-30-162412-moving-inside-an-interval-by-changing-one-summand.md)
are precisely covers. One can always take a cover toward any
larger vertex. On finite intervals this gives the full lattice
of stable torsion classes. In infinite type the cover graph can
be disconnected already for the Kronecker algebra (194).
The [alternating square](notes/2026-12-30-164202-finite-counts-and-an-infinite-sequence-of-exchanges-at-the-same-size.md)
has both counts 36 at size four and still admits infinitely
many successive exchanges from the injectives (197).
For [the four arrows into one sink](notes/2026-12-30-170811-a-sum-of-images-distinguishes-two-matches-with-the-same-direct-sum.md)
both counts at size six are 179. Two matches have the same
direct sum of their ends. Exactness on a sum of images
distinguishes them (199).

**[Two approximation operations and their orbits](notes/2026-12-30-151554-two-approximation-operations-and-their-finite-orbits.md).**
From a finite deflation-closed T with a two-sided hull, take
inflation sources into T lifting through every T-deflation whose
first arrow is a left T-approximation. Repeat on the resulting
family. Every step preserves size, and by step |ind T| one reaches
the partner. The dual rule goes back. Their joint orbits are
intrinsic common parameters in C, each a product of chains with
the two closed families at opposite extremes (185).

On [any increasing path between the extremes](notes/2026-12-30-152228-multiplying-along-the-paths-between-two-closed-families.md)
the product of the object ideals gives the greatest admissible
ideal. Replacing either end by its final marks gives the least.
Composition identifies the balanced tensor product with the
common maps. In the exact case every segment gives a two-term
equivalence (186).

The [theorem for arbitrary chains](notes/2026-12-30-153530-one-direction-of-approximation-suffices-on-a-whole-chain.md)
gives the ordinary tensor assertion and both approximation
systems on every segment even for extriangulated C. For families
of equal finite size ending at an inflation-closed one it suffices
at each step A→B that A⊆Q B and every extension between members
of A killed by pullback from B splits (187).

**[A common parameter in the original category](notes/2026-12-29-195200-closed-subcategories-from-one-ideal-of-the-ambient-category.md).**
At each finite size use the minimal two-sided ideals generated both
by inflations and by deflations with the two approximation properties
of claim 176. Deflation targets give one bijection, so inflation
sources give the other by taking opposites. This works in infinite
type on the two-sided hulls and covers every finite size under the
one finite count hypothesis above the minimum.

**[One ordinary object suffices](notes/2026-12-29-213030-a-symmetric-construction-from-one-ungraded-object.md).**
Use its subobjects and quotients as bounds. At each stage take the
largest hull generated on both sides inside the bounds. Identify
objects giving the same list. The largest basic generator and
cogenerator in each class give the two closed families. One finite
bound and enough projectives and injectives in the initial hull
suffice. The order by first differing hull extends both inclusion
orders (182).

The [forward construction](notes/2026-12-30-150058-from-hom-to-dual-extensions-inside-the-original-category.md)
shrinks two full subcategories of the original hull, starting with
ordinary Hom between them. Update by tensoring with the dual
extensions on either side and compare by two traces. The final
lists themselves are the matched families (183).

For one finite input, the [descending lists](notes/2026-12-30-150518-a-descending-list-from-deflations-in-one-family.md)
come from splitting and lifting tests on deflations within that
input. They compute the common order, and a succession of almost
split conflations in these full subcategories tests an individual
object for membership in the partner (184).

**[The graded construction](notes/2026-12-29-210055-constructing-the-ideal-from-a-graded-object.md).**
An object determines the least admissible ideal with its hull by
using all maps from projectives to injectives there, when both
boundaries are finite and suffice. A bounded graded object of C
gives the general construction. Taking opposites reverses
degrees. At each stage test both projections of a map against the
same smaller ideal. The inflations and the deflations passing the
test separately generate the same canonical ideal (180).

The [two finite lists](notes/2026-12-29-211919-what-the-two-projections-remember-about-an-ideal.md)
of projectives and injectives lifted back through the respective
projections suffice. Use either test on maps between the lists
to generate the ideal. For the two closed families alone one may
simply intersect both inverse images at every step. The difference
modulo the canonical ideal is nilpotent and can be nonzero (181).

**[Existence by multiplication](notes/2026-12-29-204326-deleting-a-boundary-from-a-two-sided-ideal.md).**
The [ordinary product](notes/2026-12-29-204326-multiplication-of-ideals-with-two-approximation-properties.md)
composes two such ideals along their common family. In the hull B
of T, pull the smaller ideal back by stable projection and AR
translation, then multiply on the left by [T]. This gives an
order isomorphism on all choices of ideal (177–178).

**[Existence by a single square](notes/2026-12-29-201952-one-deflation-and-one-inflation-generating-the-same-least-ideal.md).**
One deflation and one inflation generate the same least ideal.
The [iteration on ideals](notes/2026-12-29-203035-recovering-the-next-deflations-from-the-current-ideal.md)
tests extension of maps modulo the first arrow of a conflation.
The right extension property detects stabilization. The older
weaker marking rule fails already in type A₃.

For an individual map the [tensor and trace formula](notes/2026-12-29-204655-computing-the-ideal-by-tensor-powers-and-traces.md)
computes membership in the least ideal on End(t), where T=add t.
It starts from a single projective deflation in the hull (179).

**[Short proof guide, including infinite type](notes/2026-12-29-143329-why-a-finite-closed-family-has-a-partner-and-what-happens-when-it-does-not.md).**
One diagram gives the two inverse bases directly from the common
maps. The greatest class of iterable defects then gives the unique
closed partner. In the additional argument for one finite count,
[localization at the generic point](notes/2026-12-29-143329-splitting-all-powers-by-localization-at-the-generic-point.md)
handles unbounded repetitions using the snake lemma.

**[Lifting one conflation](notes/2026-12-29-150708-lifting-one-conflation-and-why-the-next-defect-category-occurs.md).**
For compatible pairs, the obstruction remaining after testing both
ends is dual to a stable Hom in the next defect category of the
recursion. The kernel on extensions is the ordinary exact structure
of pairs split in the hull. AR translation for the two resolutions
interchanges the left and right lifts by the translation of the
hull and descends to this exact structure (175).

**[A universal exact category](notes/2026-12-29-145622-the-universal-exact-category-of-a-hereditary-extriangulated-category.md).**
For a hereditary extriangulated category with enough projectives,
evaluate at projectives and kill maps annihilated by an inflation.
This gives the universal functor taking conflations to short exact
sequences. For matched families in any extriangulated hull,
the same universal construction on compatible pairs gives a
hereditary exact category. The common maps are a [classical
tilting bimodule on the two faithful quotients](notes/2026-12-29-145622-classical-tilting-on-the-quotients-acting-faithfully-on-the-common-maps.md).
The discarded types pair by partial suspension. The
[first extension calculations](notes/2026-12-29-145622-first-extensions-from-both-resolutions-of-a-compatible-pair.md)
also give a hereditary extriangulated structure before reduction
if either action is faithful (172–174).

**[The first size above zero](notes/2026-12-29-142306-the-defect-rule-never-loses-just-one-type.md).**
The direct rule always produces a finite opposite closed family.
The size is preserved precisely when the hull has both boundaries
and otherwise drops by at least two. Thus at size |Q(0)|+1 there
is a hull-preserving bijection without assumptions on ambient
projectives, injectives or finiteness of the counts (171).
The size difference counts simples in a [reduction of the fixed
torsion class](notes/2026-12-29-142306-the-partial-basis-of-a-torsion-class-and-the-rank-after-reduction.md).

**[The universal property of the partner](notes/2026-12-29-140057-the-least-inflation-closure-among-tilting-equivalences-over-the-hull.md).**
In an exact hull with enough projectives, vary the finite
additive U with a triangle equivalence Kᵇ(T)→Kᵇ(U) over Dᵇ(B)
taking T to degrees −1,0. The partner of T is the least of
their inflation closures. In the extriangulated case use the
two systems of conflations below. All choices of maps for
the matched pair are parametrized by invariant functorially
finite torsion classes on the surviving module category (169).
The [stopping argument](notes/2026-12-29-140057-stopping-defect-iteration-by-exchanging-injectives-and-projectives.md)
uses just Ext¹ duality to exchange injectives and projectives.

**[Matching by a bimodule inside Hom](notes/2026-12-29-133909-recognizing-matched-subcategories-by-a-bimodule-inside-hom.md).**
In a matched pair T,U one has conflations u→a→b and c→d→t,
with a,b∈T and c,d∈U. The maps u→t extending across u→a are
exactly those lifting along d→t. These common images, with two
surjectivity conditions, characterize the partner. In an exact
category they give a classical tilting bimodule. Equivalently
Kᵇ(T) and Kᵇ(U) are equivalent over the derived category of the
hull with T going to degrees −1,0 (167).

**[The hereditary category above the hull](notes/2026-12-29-135003-a-hereditary-exact-category-over-the-common-hull.md).**
There is a least such bimodule K, the same from either side. Over X
take maximal families of maps U→X and X→T whose composites are
in K. In an exact hull this gives a hereditary exact category with
projectives U and injectives T. Forgetting the families has two
fully faithful adjoints (168). In [type A₃](notes/2026-12-29-135003-splitting-one-role-into-two-in-type-a3.md)
the construction gives separate projective and injective copies
of the middle simple.

**[In a dg realization](notes/2026-12-29-141237-matching-by-a-perfect-equivalence-and-the-intersection-of-two-categories-of-presentations.md).**
Keep all nonpositive Hom complexes on T and U. The two perfect
categories are equivalent over the ambient realization. In that
common category, objects admitting both a length-one resolution
by U and a length-one coresolution by T form the hereditary
extriangulated category of compatible maps (170).

**[Direct construction from the finite input](notes/2026-12-29-133909-a-direct-bijection-by-iterating-the-defect-of-a-conflation.md).**
Start with the defects of deflations in T. Retain the modules
for which taking the other defect and dualizing can be repeated
indefinitely. At most [|ind T| tests](notes/2026-12-29-133909-when-iteration-of-the-defect-stabilizes.md) suffice
when the defects are functorially finite. Take first terms
of the projective presentations for this torsion class.
The proof of bijectivity needs no AR translation. The result
[agrees with the recursive matching](notes/2026-12-29-133909-comparing-first-terms-of-projective-presentations-with-the-stable-category-bijection.md)
also in infinite type (166).

**Why equidistribution works**
([TeX](equidistribution-guide.tex), [interactive example](equidistribution-a3.html)).
Read pp. 1–3 for the proof and the fork, pp. 4–13 for the reflections.
Pages 54–57 give reading routes and a linked proof index. The research
results below have status `proved/agent`, no independent audit or owner check.

**[The two boundaries](notes/2026-12-16-105839-a-categorical-proof-by-passing-to-the-costable-category.md).** In an idempotent-complete
extriangulated category of finite type, Hom-finite and linear as an
additive category over a commutative Artinian ring, the deflation-
and inflation-closed families correspond. Include maps from and into
zero. Inside the common hull one must keep the injectives on the
left and the projectives on the right. Deleting them by relative
reduction leaves [equivalent extriangulated categories](notes/2026-12-16-173637-exact-ar-translation-with-two-scalar-actions.md)
even for two scalar actions on extensions. This preserves size, hull
and boundary multisets of residue division rings throughout (38, 97).

**[Dynkin extended hearts](notes/2026-12-19-090811-deflation-polynomial-of-the-dynkin-extended-heart.md).**
In the standard n-extended heart only degree zero varies under
deflation closure. With N positive roots, the size polynomial is
q^((n−1)N) times the Weyl polynomial over any field (112).

**[Infinite type](notes/2026-12-27-154317-kronecker-preprojective-finite-size-failure.md).**
Dropping finite type fails already for the exact category of Kronecker
preprojectives. At every finite size n ≥ 2 the deflation and inflation
counts are 0 and 1, respectively (113). For full module categories over
finite-dimensional algebras the [finite-size bijection](../op-invariance/CLAIMS.md#38-finite-size-equidistribution-in-arbitrary-representation-type)
still holds.

**[Size one](notes/2026-12-27-165731-closed-singletons-and-simple-objects.md).**
In arbitrary type, if zero is closed, the two singleton lists coincide.
They require splitting at every finite sum of copies of the object.
Ordinary exact simplicity can fail this test at any prescribed power
r ≥ 2. If zero forces objects, the partial suspension matches the
only possible singletons (116).

**[Finite sizes without ambient AR–Serre duality](notes/2027-01-01-023103-arbitrary-cardinal-counts-without-ambient-ar-duality.md).**
With enough projectives and injectives the
two total cardinalities agree at every finite size in arbitrary
representation type (145). This holds for essentially small,
idempotent-complete, Hom-finite extriangulated categories over a
commutative Artinian ring with bilinear extensions. There is no
bound on the number of indecomposables or generators. The relative
deflation test uses 𝔼(−,b) for the old finite family, so the
[earlier support proof](notes/2026-12-29-065827-finite-size-equidistribution-under-ar-serre-duality-in-arbitrary-cardinality.md)
applies with these hypotheses (143–145).

**[When one count is finite](notes/2026-12-29-093306-one-finite-count-without-ambient-ar-serre-duality.md).**
There is also a proof of equality for one finite count by
[passing that count to the costable quotient](notes/2026-12-29-111506-passing-a-finite-count-to-the-costable-quotient.md).
Above the common size forced by zero this gives a hull-preserving bijection
at all finite sizes (149). A [test by the defects of deflations](notes/2026-12-29-093306-recovering-ar-serre-duality-inside-a-hull-from-deflations.md)
recovers AR–Serre duality inside each hull with finite generators
on both sides, even without ambient projectives or injectives (153).
The [torsion class after deletion](notes/2026-12-29-080151-the-torsion-class-after-deleting-a-full-hull-input.md)
gives a shorter recursion and boundary count (147). A failure of
functorial finiteness would give [distinct shared hulls indexed
by subsets](notes/2026-12-29-080151-matching-families-for-which-every-subset-is-closed.md)
at every such size (148). In the exact case the subsets themselves
are closed both ways. The finite-count route uses [direct lifting
of approximations](notes/2026-12-29-081457-both-approximations-to-a-hull-from-one-module-category.md)
and a [trace argument for splitting](notes/2026-12-29-081457-splitting-on-all-sums-by-generic-matrices-and-a-trace.md)
in place of the calculation of the commutative residue field.

**[Enlarging a hereditary structure](notes/2026-12-29-125106-enlarging-a-hereditary-extriangulated-structure.md).**
For a finite deflation-closed T in its hull B, retain just the
extensions killed by pushing to T. This is hereditary with injectives
T. Enlarging back to B pairs the projective and injective types lost
by AR translation when there are enough projectives (160). Schanuel's
lemma then gives the [index sequence](notes/2026-12-29-125106-two-torsion-classes-on-a-finite-deflation-closed-subcategory.md#3-the-index-sequence)
and equality of boundary sizes (154). At each deletion one
[restricts the same defect class](notes/2026-12-29-113619-recursion-by-restriction-of-the-defect-category.md).

**[Two torsion classes on T](notes/2026-12-29-125106-two-torsion-classes-on-a-finite-deflation-closed-subcategory.md).**
The defects L⊆V for the two structures form a wide interval, with
L equivalent to B/[T] and wide subcategory equivalent to mod(T/[I]).
The [torsion radical](notes/2026-12-29-122346-the-two-parts-of-a-defect-and-one-sided-ar-translation.md)
also gives one-sided AR translation (159). Restriction along the
projection and along relative translation embeds mod(T/[I]) in
mod T in [two ways](notes/2026-12-29-125106-two-embeddings-and-every-subsequent-deletion.md). Iterating the equivalence
of the images recovers all successive boundaries and a nested
sequence of wide intervals, even when B lacks projectives (161).

**[A Boolean interval of extriangulated structures](notes/2026-12-29-130512-a-boolean-interval-of-structures-with-one-finite-deflation-closed-cogenerator.md).**
Within a given structure, the substructures making a fixed finite
T a deflation-closed cogenerator form one Boolean interval when
nonempty. Test the third term of each radical approximation in T.
For exact structures test projective dimension two of the corresponding
covariant simples (162). The two embeddings are related by
[first extension duality](notes/2026-12-29-130512-a-partial-serre-functor-and-a-graph-on-the-finite-input.md), by a shifted Nakayama
functor in the exact case. All deletion numbers are distances in one
finite graph on the indecomposables of T (163).

**[The obstruction over an algebraically closed field](notes/2026-12-29-090404-inflation-sources-as-ordinary-module-quotients.md#application-to-the-finite-count-problem).**
Inflation sources are described by ordinary module quotients (150).
The [Asai cogenerator](notes/2026-12-29-090404-the-length-criterion-and-perturbation-from-one-cogenerator.md)
tests length after quotienting a tilted heart by its zero-size
objects. Infinite length is detected by a [pencil of semistable
extensions](notes/2026-12-29-095710-infinite-length-and-pencils-of-semistable-extensions.md) (151). [Two weights on each face](notes/2026-12-29-094803-two-endpoint-weights-on-a-common-stability-cone.md)
give the needed ray. A [single tensor test](notes/2026-12-29-100121-one-tensor-test-by-equality-of-composition-vectors.md)
passes to quotients by equality of composition vectors. For finite
counts use [the snake lemma and determinant](notes/2026-12-29-095710-lemma-two-by-a-pencil-of-extensions-and-a-trace.md)
with localization as in the short guide. [Lifting projections](notes/2026-12-29-091509-splitting-all-quotients-of-generic-powers-by-lifting-projections.md)
also gives one compatible infinite list (152).

**[A thick hereditary subcategory without rigid objects](notes/2026-12-29-120620-a-thick-hereditary-subcategory-with-no-rigid-objects.md).**
In the same obstruction over an algebraically closed field the
single test cuts out a thick subcategory of modules, closed under
the allowed quotients. A functorial flag and [Galois transitivity](notes/2026-12-29-120620-irreducibility-over-a-function-field-forces-splitting-on-all-powers.md)
give a family on which all these quotients split (155–156).
A [torsion radical](notes/2026-12-29-120620-recovering-a-subcategory-of-the-hull-by-a-torsion-radical.md)
recovers the objects in the hull and detects inflations. The
resulting inflation-closed subcategory admits a [hereditary
extriangulated structure](notes/2026-12-29-123446-lifting-the-hereditary-exact-structure-and-bounding-the-kernel-on-maps.md) with nonzero
self-extensions at every object outside S(0). For exact input it
is biclosed and equivalent to the opposite of the thick subcategory
(157).

**[Two kinds of hereditary obstruction](notes/2026-12-29-131620-two-kinds-of-hereditary-obstruction-to-finite-counts.md).**
Either one has a compatible family of rank-one objects with zero
first extensions between distinct members, or all ordered pairs
have first extension dimension at least the product of their ranks.
In the second case compatible indecomposables exist simultaneously
in every large rank (165). [Parallel arrows](notes/2026-12-29-131620-the-two-obstructions-for-parallel-arrows.md)
give both cases by inverting one arrow. Behind the dichotomy is a
[theorem on multiples of a presentation](notes/2026-12-29-131620-presentations-determined-up-to-a-ray-by-semistability.md). When the
semistable classes span the weight hyperplane, a primitive weight
with positive generic E has generically indecomposable presentations
at every multiple (164).

**[The stable factors of one composition vector](notes/2026-12-29-121443-the-stable-factors-of-all-multiples-of-one-composition-vector.md).**
On the stability cone of a module S, take the stable factors of S
on each face. Functorial finiteness of all their torsion closures
is equivalent to the same for torsion-free closures, and to having
just one multiset of stable factors at every multiple of [S] at
each weight. Failure gives projective families of arbitrarily large
dimension at one integral weight (158). The same determinant
controls the stable factors and the operator on the opposite side.

**[Finite generators and large counts](notes/2026-12-29-071949-arbitrarily-large-finite-size-counts-with-one-projective-injective-generator.md).**
Even with just one indecomposable projective-injective generating
a Frobenius extriangulated category, the two counts can be any
prescribed infinite cardinal at all positive finite sizes (146).
Over a field k, a projective generator P with faithful Hom(P,−)
gives the bound max(ℵ₀, |k|), so truncation suffices in that case.

**Hulls.**
Functorially finite hulls contribute equally at all sizes. The
costable reduction with finite boundaries also has unrestricted
equidistribution (114). A [relative Kronecker example](notes/2026-12-27-161450-unequal-hull-contributions-with-ar-duality.md)
rules out matching inside every hull even with finite generators
(115). A hull with a finite closed input occurs on both sides exactly
when it is functorially finite. The [finite algebra test](notes/2026-12-27-172101-a-torsion-class-detects-one-sided-hulls.md)
after removing the forced objects is exact by [projective deflations](notes/2026-12-29-025632-projectives-in-a-hull-and-unrestricted-deflation-presentations.md)
(117). Within a hull [finite inputs extend one object at a time](notes/2026-12-27-203506-extending-a-family-and-extending-a-weight.md)
until the hull is exhausted (121).

**[The numerical obstruction is settled](notes/2026-12-29-045954-a-missing-weight-on-every-face-with-noncompact-perpendicular.md).**
Every face with noncompact perpendicular contains a missing weight
passing the sign test (135). A [single induction on the common
stability cone](notes/2026-12-29-080151-a-single-induction-on-the-common-stability-cone.md)
uses the two lower dimensions on each proper face, together with [maximal classes](notes/2026-12-29-022409-maximal-weak-quotient-conditions-on-a-common-cone.md)
and [one-sided perturbation at a rational weight](notes/2026-12-29-044957-uniform-one-sided-perturbation-at-a-rational-weight.md)
(134). This supplies [splitting on all powers](notes/2026-12-27-190020-splitting-all-powers-at-a-missing-stability-weight.md)
with [descent to any residue field](notes/2026-12-27-192051-descent-of-splitting-families-and-the-two-choice-count.md)
(118). [Minimal lifts](notes/2026-12-27-190605-two-choices-beyond-the-objects-forced-by-zero.md)
give κ compatible opposite labels in each one-sided hull over a local
base, with κ=max(ℵ₀,|residue field|) (119, 136).

**[How the cardinal bound is removed](notes/2026-12-29-065827-finite-size-equidistribution-under-ar-serre-duality-in-arbitrary-cardinality.md#3-bounding-the-support).**
A one-object enlargement on the deflation side has an
[inflation witness at every finite size](notes/2026-12-29-065827-keeping-a-covered-extreme-ray-after-returning-to-the-original-category.md)
above the forced size within its hull (144). A [chain after restriction](notes/2026-12-29-065827-a-chain-after-restriction-at-a-covered-extreme-ray-over-a-local-base.md)
and a [Grothendieck group bound](notes/2026-12-29-063227-bounding-the-grothendieck-group-when-finitely-many-first-terms-occur.md)
control coincidences of first terms. The [component deletion argument](notes/2026-12-29-065827-enlarging-a-finite-hull-by-deleting-components-of-inflations.md)
extends a finite hull at a step of this chain using
[prescribed shifts](notes/2026-12-29-063227-all-finite-sizes-with-prescribed-projective-shifts.md)
(140, 142–143). Over a local base, if the opposite count at a
given size is at least κ, start with both closures of zero and all
opposite families of that size. Closing under finite sums, summands
and extension middles then contains every input of that size.

**[Common parameters](notes/2026-12-16-151642-choosing-the-next-hull-by-a-single-extension.md).** A single extension
between boundary objects can select the next hull. For modules the
first parameter is the annihilator ideal. In a dg window use a
subbimodule of bottom cohomology. Hom between the actual boundaries
can lose distinctions. [Universal paths](notes/2026-12-16-151337-universal-boundary-paths-separate-the-hulls.md) or
[a sequence of square-zero extensions](notes/2026-12-16-180708-restoring-boundary-maps-by-square-zero-extensions.md) recover
them. Prescribing the projective-injectives reduces every case to
the [same underlying quotient](notes/2026-12-16-160042-fixing-the-projective-injectives-reduces-to-one-quotient.md) (73–75, 81, 99).

**[Paths of every length](notes/2026-12-16-200853-matched-families-generate-the-same-paths-of-every-length.md).** Matched
families generate the same composites from a projective to
an injective using any number of dual extensions. More generally
the existence of a subrepresentation between prescribed boundary
bounds agrees. Reduction interchanges ordinary maps and dual
extensions (110).

An inflation-closed family is generated by the
[successive inverse AR translates](notes/2026-12-16-201439-following-inverse-translation-inside-one-closed-family.md) of its projectives,
taking stable representatives inside the family. First occurrences
are exactly the successive boundaries (111).

**[The integer cover](notes/2026-12-16-113351-radical-filtrations-on-irreducibles-and-reflection-functors-on-defects.md).** A new pair has degree one
plus the ambient Loewy length of its simple defect. Cutting the
cover shows two consecutive layers. Moving the cut is reflection
on a hereditary category. [Schur restriction and principal deletion](notes/2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md)
are [dg corners and quotients](notes/2026-12-16-121503-full-subcategories-of-graded-dg-mesh-categories.md). The [recursive matching](notes/2026-12-16-104941-what-the-reflections-remember-about-restriction.md)
gives the same map as periodic Coxeter sorting. The crossings give
a Bruhat chain with individual roots. On finite categorical input
each legal periodic Hecke state is unique (40–42, 46–54).

**[One noncrossing partition](notes/2026-12-16-132814-a-noncrossing-partition-recovers-a-category-of-defects.md)** or even its
moved space recovers the induced category of defects. The common
parameters form descending [flags with extra labels](notes/2026-12-16-133052-common-noncrossing-flags-and-the-factors-of-the-sorting-word.md).
The shift of the cut appears in a [sheaf on the projective line](notes/2026-12-16-143638-the-grothendieck-group-along-the-integer-lift.md).
Its reversible part has finite order. In module categories all radical
ideals cut strings in [one exceptional sequence](notes/2026-12-16-135807-all-radical-ideals-select-subwords-of-one-exceptional-sequence.md).
Ideal multiplication survives the AR grading. A degree equality
detects abelianness of a strict finite τ-category (56–65, 67–69, 71).

**[Triangulated part](notes/2026-12-16-153921-the-reversible-roots-and-the-largest-triangulated-subcategory.md).** The first sign change
detects objects forced by zero and recovers their inverse suspension.
Cycles give the largest triangulated subcategory. Its [thick subcategories](notes/2026-12-16-154246-thick-subcategories-as-fixed-noncrossing-partitions.md)
are fixed noncrossing partitions and its [integer lift](notes/2026-12-16-155346-the-integer-lift-as-a-hereditary-derived-category-and-a-dg-orbit.md)
is a hereditary derived category. Periodic vectors can outnumber
the dimensions spanned by periodic roots by arbitrarily much
(76–80, 82).

**[Algebraic realization](notes/2026-12-16-173000-ordinary-conflations-and-algebraic-structures-from-the-minimal-relations.md).** Over a field with
separable residues the admissible AR pairs can be chosen independently.
They determine all ordinary conflations. Include the bimodules at
empty pairs to classify dg-realizable structures. The [whole recursion](notes/2026-12-16-174127-the-entire-recursion-inside-one-triangulated-category.md)
lives in a single derived category of the relations. The abelian
principle and higher translation tests also work independently of a
dg realization under their stated hypotheses (43–45, 58, 96–98).

**[Reconstruction](notes/2026-12-16-165926-reconstruction-from-the-stable-category-with-its-simple-objects-marked.md).** A negative Calabi–Yau
configuration fills a complete exceptional sequence. The projected
reflection gives a finite self-injective dg window. With separable
residues the stable additive category, suspension on isolates and
ordinary simple labels recover the basic projective dg algebra
up to quasi-isomorphism, omitting semisimple factors at d = 1.
[Higher mesh terms](notes/2026-12-16-161242-higher-terms-in-mesh-relations-preserve-every-cohomology-layer.md) preserve all cohomology layers.
The terms discarded by the radical recurrence compute
[corner singularities](notes/2026-12-16-164909-approximation-kernels-tor-and-singularities-over-an-artin-base.md) via the complementary mesh
(66, 70, 72, 83–92).

**[Extensions below zero](notes/2026-12-16-170755-the-two-closures-of-zero-give-adjoint-shifts-and-negative-extensions.md).** Monic projective
sinks give adjoint shifts and an initial system. For hereditary
categories with enough projectives and injectives terminality
reduces to a groupoid in degree −1. A [three-object family](notes/2026-12-16-171811-three-object-obstruction-to-universal-bivariant-extensions.md)
with the same closures as A₂ refutes general existence in
Gorsky–Nakaoka–Palu Question 5.40 (93–95).

**[Beyond finite Hom](notes/2026-12-16-183934-equidistribution-for-arbitrary-finite-translation-quivers.md).** Equidistribution works
for all finite translation quivers with the stated valuations,
including infinite ladders. This resolves TQ-OP. Detection from
the original boundaries is additional to the mixed sign tests.
The latter see [paths from infinity](notes/2026-12-16-192601-paths-from-the-boundary-and-paths-from-infinity.md) and give
[periodic sorting](notes/2026-12-16-193002-the-matching-in-a-long-window.md) with a polynomial window
bound. Agreement on all sets on either side is equivalent to
[finite Hom realization](notes/2026-12-16-181649-one-strict-inequality-per-mesh-characterizes-finite-hom-realization.md), characterized by
one strict inequality per mesh (100–101, 105–106).

**[Sorting in all Coxeter systems](../op-invariance/notes/2026-12-16-190459-periodic-coxeter-sorting-without-a-finiteness-condition.md).**
The two greedy scans are adjoint in Bruhat order between the ends
of a gallery. The [periodic wall signs](../op-invariance/notes/2026-12-16-191209-periodic-wall-signs-and-individual-exterior-characters.md)
give reversal symmetry for each exterior character
(op-invariance:20, 30). In the mesh problem a match has a
[walk class](notes/2026-12-16-184605-the-homotopy-class-of-a-match.md) determining it on every cover.
The universal cover gives a tree. Its roots can change sign
exactly when orthogonal to all nonidentity deck translates over
the height graph (102–104).

**[Closed walks](notes/2026-12-16-193357-polynomial-equivalence-and-closed-walks-under-sorting.md).** Both matchings preserve
all twisted determinants. Sorting also preserves the polynomial
cokernel. The actual ideal quotients can have different gluings,
while the two omitted meshes have the [same perfect pieces](notes/2026-12-16-194059-common-mesh-pieces-and-cyclic-homology.md)
and the same Hochschild mixed complexes separately on each
conjugacy class of closed walks (55, 107–109).

Deflation- and inflation-closed subcategories form convex geometries throughout
the finite exact setting. Defect supports encode the Boolean deformation cube;
activation can catalyze new junctions, and Theorem W characterizes common words
by the absence of stuck bi-closed subsets rather than by local circuits. For
torsion-free classes, Fac-primality controls distributivity, while the Carrier
Theorem is the exact remaining bridge to the simple-top characterization.

Dual wall transport is `D^vee={D_k(tau Z):Z in D}`. Equidistribution
requires neither a closure-system isomorphism nor palindromy nor a common
word (claim 39).

## Durable claims

See [claim 38](CLAIMS.md#38-equidistribution-in-finite-extriangulated-categories)
for finite type and [claim 145](CLAIMS.md#145-finite-size-equidistribution-in-arbitrary-cardinality)
for arbitrary cardinal counts at finite sizes. Historical notes use
the numbering at the time.

## Current opportunities

How does the bijection vary with orientation for a Dynkin quiver?
The [preprojective handoff](notes/2026-12-16-201743-handoff-on-the-preprojective-algebra.md) records the unfinished argument.
When do the polynomial cokernels agree beyond the finite Hom case?
Which further data of the two gluings follow from the common factors?

The following separate questions remain available on re-entry.

| ID | Dormant question | Current leverage | Best next discriminator |
|---|---|---|---|
| O3 | Carrier Theorem (row 34) | Row 35 isolates mixed-top Ext existence and the isotypic corner. | A new mechanism beyond the spent bounded core attack. |
| O4 | Stuck-freeness and deformed meet | Theorem W is final; row 23 gives the circuit-free 2-cycle obstruction. | An intrinsic escaping-quotient criterion, including exact-structure cube vertices. |
| O5 | Relative local/invariant theory | Defect production tables, copoints, and counterexamples delimit the problem. | A representation-theoretic formula, not another blind cube census. |

## Corrections and durable obstructions

1. "Geometrically inert AR sequences exist / injectivity is orientation-dependent" (NONINJ) — WITHDRAWN: artifact of a zigzag-convention bug in a hand-rolled hom solver; all linear-A3 numbers of `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-1400-deformation-theory.md` were wrong. `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-1600-cube-corrected.md` §1.
2. First lollipop cube table (`archive/2026-07-11-structural-reset/scripts/python/deformation_cube_lollipop.py`) — superseded: missed the productions W_k ↠ U_j; use `archive/2026-07-11-structural-reset/scripts/python/deformation_cube.py` (anchor discipline mandatory). Same memo §1.
3. "Conjecture D-LOC" + fork theorem + gluing-line theorem — re-derivations of CFY Thm 4.4/4.7 and the project's own June work; withdrawn as new. Standing owner instruction (pre-thread, restated in the memo cited): do NOT pursue the quiver-free CFY dichotomy. `archive/2026-07-11-structural-reset/agents/codex/2026-07-06-1200-cfy-correction.md`.
4. Fork-extraction descent toward "sub-closures of non-locals contain non-primes" — target refuted (#26); the gap is unfixable (C has no forks for the descent to terminate at). `archive/2026-07-11-structural-reset/agents/codex/2026-07-06-1600-r1-refuted.md` (1).
5. Circuit form of the relative meet theorem + any termination measure for the Harada–Sai engine — refuted/provably impossible in general (#23); Theorem W is the final form. `archive/2026-07-11-structural-reset/agents/codex/2026-07-06-0300-counterexample.md`.
6. Component-inflation lemma ("engine-monos have cokernels in F", used in the escaping-quotient memos) — FALSE as stated; what lies in F is Y1/i1(ker i2), not Y1/i1(s). `archive/2026-07-11-structural-reset/agents/codex/2026-07-06-0300-counterexample.md` (3).
7. Naive sQH verdict transfer "N ∈ F ⇒ relative mixed circuit ⇒ not sQH" — false; circuits must be conflation-anchored/fully attached; the A4 verdict columns of the first Cambrian tables are INVALIDATED and were never recomputed/filed as a table (sQH status now decidable via Theorem W stuckness; the `archive/2026-07-11-structural-reset/agents/codex/2026-07-06-0300-counterexample.md` sweep covers A3 (RL, RR) + all 8 A4 orientations). `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-2000-cambrian-program.md`.
8. Hand computation of defect supports — demoted to heuristics after two wrong hand predictions; machine (QPA) is authoritative. `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-1800-audit-and-reconstruction.md` §1.
9. The ambient pincer/interaction theory does not relativize as stated (images of maps need not lie in E). `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-1200-deflation-geometries.md` Tier 3.
10. Pure two-antimatroid common-word theory — hopeless without the conflation coupling; no local obstruction theory exists. `archive/2026-07-11-structural-reset/agents/codex/2026-07-05-2200-relative-meet-theorem.md` §1.
11. AR-middle hypothesis for the carrier ("the carrier presentation is the almost-split sequence of the small piece") — REFUTED on algebra C (τ(T) = S_v, middle [2,1] ≠ the carrier presentation); the loop_x2 match was a small-algebra coincidence. `archive/2026-07-11-structural-reset/agents/codex/2026-07-09-1200-carrier-attack-2.md` (QPA check inline; no separate certificate file).
12. SP (quotient + E-extension side) is NOT this thread: owner refocus explicitly separated and re-parked it. `archive/2026-07-11-structural-reset/agents/codex/CODEX.md` milestone entry 163.
13. Naive Frobenius-syzygy interchange is false: in `mod k[t]/(t^3)`,
    syzygy sends the closed singleton `{M1}` to the nonclosed singleton `{M2}`
    and does not act on the projective ground point. This does not refute
    Frobenius relative OP; it blocks only the objectwise route (row 37).
14. Reusing identical printed wall labels across `A` and `A^op` is invalid in
    paired-cube OP checks. Transport each wall ending at `Z` to the wall ending
    at `D_k(tau_A Z)` (row 36).
