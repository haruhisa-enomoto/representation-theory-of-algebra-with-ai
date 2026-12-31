# Retired questions: extension-closed-subcategories

## hom-vector-cones: Are the mesh-weight cone and the simple-family cones one cone?

Observation: Claim 1 describes closed supports as zero sets of nonnegative
mesh-inequality weights; claims 21 and 25 describe them through cones of
dimension vectors, on a finite cover for strings. The two are never compared,
and in the gentle example Q and M are distinct simples with equal vector
(2,1) ([note](notes/2026-10-06-233708-intrinsic-cone-recognition-for-linear-nakayama.md)).
Explanations: Hom vectors dim Hom(Y,-) are the general vector side, dual to
the mesh weights, and the cover cone is their shadow; or cover occurrence
data carries information that Hom vectors lose.
Next action: compute Hom vectors of P, Q, M, I in that gentle example and test
extreme rays and the claim 21 overlap conditions in Hom-vector space.
Either way: a candidate recognition criterion for all representation-finite
algebras, or the exact information that covers add.

Retired: 2026-10-09; Answered negatively for the proposed Hom-column substitution: invertibility makes extremality automatic and cone membership purely additive; see notes/2026-10-09-220055-hom-cones-and-exact-additivity.md.

## cuts-beyond-strings: What replaces arrow cuts outside string algebras?

Observation: For representation-finite strings, claim 20 shows that testing
the finitely many arrow cuts of X decides whether X is an intrinsic simple of
C, rather than all short exact sequences ending in X.
Explanations: indecomposable sub-end terms suffice in general, as claim 4 does
for extension closure; or an AR-computable family (radical or τ data) plays
the role of arrow cuts; or no finite canonical family exists.
Next action: test the indecomposable-end-term reduction for simplicity on the
non-string special biserial example in claim 13's evidence.
Either way: a general simplicity test, or the first place where strings are
special.

Retired: 2026-10-09; Answered: indecomposable endpoints detect intrinsic nonsimplicity over every Artin algebra; see claim 26 and notes/2026-10-09-220055-binary-detection-of-intrinsic-nonsimplicity.md. AR construction of the triple table is a separate question.

## anti-exchange-converse: Does every decomposable middle create a mutual-forcing pair?

Observation: Claim 22 proves anti-exchange when every nonsplit extension with
indecomposable end terms has indecomposable middle; equioriented A3 fails it
through a cover adding two indecomposables at once
([note](notes/2026-10-06-230434-simple-families-covers-and-lattice-obstructions.md)).
Explanations: decomposable middles always yield a mutual-forcing pair, giving
a characterization; or other rules can force the extra summands first.
Next action: trace the A3 failure back to its decomposable middle and test
whether that construction applies to any decomposable middle.
Either way: a characterization of convex geometries, or a separating example
naming the right condition.

Retired: 2026-10-09; Refuted by the five-dimensional real hereditary algebra in notes/2026-10-09-223739-anti-exchange-with-a-decomposable-middle.md. Its closure is anti-exchange despite the nonsplit middle X⊕X; the algebraically closed-field converse is a new question.

## cover-labels: When does a cover admit a left Hom-orthogonal label?

Observation: Two added left-orthogonal objects must have mutual nonzero Hom;
this proves uniqueness for linear Nakayama algebras. The four D₂ censuses
also have no repeated labels ([note](notes/2026-10-09-223413-orthogonal-cover-labels-and-hom-cycles.md)).
Explanations: cover minimality may force an invertible composition between
two candidates; or both composite ideals can remain radical.
Next action: for two hypothetical orthogonal upper simples, use cover
generation to force a unit in their composite ideals, or construct a cover
with both ideals radical. Left C-approximations alone are zero.
Either way: a general uniqueness theorem where the label exists, or a
counterexample specifying the remaining need for set-valued labels.

Retired: 2026-10-09; Conditional uniqueness remains open, but the cogenerator obstruction excludes every cover above add I, so the selector is too narrow for the current general labelling objective. See notes/2026-10-09-224809-orthogonal-labels-do-not-cover-general-mutation.md.

## unary-cover-mutation: Do one-new-object implications recover every cover?

Observation: Orthogonal labels miss the whole interval above the injectives;
a mutation rule must use all added modules ([assessment](notes/2026-10-09-224809-orthogonal-labels-do-not-cover-general-mutation.md)).
Explanations: at a closed C, arrows X→Y from binary extensions with endpoints
in C∪{X} may make sink strongly connected components exactly the cover
additions; or rules needing two distinct new endpoints create larger blocks.
Next action: compare sink components with actual cover differences in a
small split example, then prove sufficiency or exhibit the missing activation.
Either way: a local graph mutation rule covering all edges, or the precise
binary information a complete mutation procedure must retain.

Retired: 2026-10-09; Superseded by the complete SCC-completion mutation procedure (claim 28), which returns every upper cover. Raw-graph sufficiency over algebraically closed fields is not separately asserted; see notes/2026-10-09-225348-completed-implication-graphs-give-cover-mutation.md.

## mutation-simple-update: How does a cover block change the intrinsic simples?

Observation: Claim 28 constructs every added support block K at C, but gives
no update of the simple family; a cover can remove arbitrarily many old
simples ([mutation proof](notes/2026-10-09-225348-completed-implication-graphs-give-cover-mutation.md)).
Explanations: actual binary cuts meeting K may determine the exchange locally,
with the shortest new modules providing labels on every cover; or finding
upper simples still requires fresh global reconstruction.
Next action: apply claim 26 to C⊂C∪K, separating old nonsimples, old
simples, and added objects; test what the minimum length in K guarantees.
Either way: an exact simple-family mutation rule with universally available
labels, or the additional information the support-mutation graph lacks.

Retired: 2026-10-09; Answered by the incident-cut update with its actual-cut proviso and the universally available shortest-simple label sets; the symmetric D₄ cover prevents an equivariant single added-simple choice. See notes/2026-10-09-230158-simple-exchange-and-symmetric-cover-labels.md.

## simple-input-mutation: Can simple generators determine a cover update directly?

Observation: Claim 28 finds every cover from the full closed support, and
incident cuts update its simple family, but both still use that support
([update](notes/2026-10-09-230158-simple-exchange-and-symmetric-cover-labels.md)).
Explanations: old simple generators and proposed shortest new labels may
encode the needed mutation locally; or intermediate nonsimple modules carry
information that a direct rule must reconstruct.
Next action: for linear Nakayama intervals, compare completed cover blocks
with overlaps and cuts among old simple intervals and a proposed new label;
derive a direct cover criterion and update, or isolate needed intermediates.
Either way: a mutation rule on the simple-family parametrization, or a
precise obstruction beyond the already solved support-based procedure.

Retired: 2026-10-09; Answered for the requested linear Nakayama test scope by generator repairs and ambient-interval cover queries, without first constructing the closed support. The general representation-finite extension remains open. See notes/2026-10-09-232027-mutation-on-interval-simple-generators.md.

## new-simple-size: Can a cover insert arbitrarily many intrinsic simples?

Observation: An A₄ cover inserts two upper simples after adjoining one
shortest interval ([generator mutation](notes/2026-10-09-232027-mutation-on-interval-simple-generators.md)).
Explanations: crossing repair may produce only a bounded number of new
simple generators; or many old intervals can propagate one new endpoint
across an arbitrarily large family.
Next action: arrange old intervals with several left endpoints and two
right endpoints; insert an intermediate right endpoint and test whether
all new intervals force one another over the old category.
Either way: a bound on simple-family mutation, or a family showing why
one new shortest label need not mean few new simple objects.

Retired: 2026-10-09; No uniform bound: a hereditary linear A_(m+2) cover inserts m upper simples and can simultaneously remove m old simples, while its unique shortest added interval has length two. See notes/2026-10-09-232347-covers-insert-and-remove-arbitrarily-many-simples.md.

## split-anti-exchange: Does the converse hold over algebraically closed fields?

Observation: The real triangular algebra has anti-exchange closure and middle
X⊕X, but scalar extension to ℂ gives an inward A₃ algebra where anti-exchange
fails ([proof](notes/2026-10-09-223739-anti-exchange-with-a-decomposable-middle.md)).
Explanations: the division field and repeated middle summand enable the
counterexample; or other redundant rules suppress mutual forcing in split type.
Next action: over an algebraically closed field, analyze a decomposable
indecomposable-endpoint middle and test whether a summand can always be
paired with an endpoint to force a two-element cover difference.
Either way: a sharp split-field characterization, or a counterexample
showing that the obstruction survives without valuation or field effects.

Retired: 2026-10-09; Answered: in algebraically closed finite type, anti-exchange is equivalent both to indecomposable nonsplit binary middles and to being Morita equivalent to a product of radical-square-zero Nakayama algebras. See notes/2026-10-09-232951-anti-exchange-classifies-radical-square-zero-nakayama.md.


## relative-anti-exchange: Does the binary-middle converse hold inside exact subcategories?

Observation: Claim 30 settles anti-exchange for whole module categories,
but its proof uses the ordinary quiver and ambient simples
([classification](notes/2026-10-09-232951-anti-exchange-classifies-radical-square-zero-nakayama.md)).
Explanations: over an algebraically closed field, a decomposable nonsplit
binary middle may still force mutual generation inside every inherited
exact subcategory; or missing ambient simples may suppress that forcing.
Next action: in a proper extension-closed subcategory, test whether a
binary decomposable middle can coexist with singleton cover differences;
trace which ambient-simple backgrounds in the proof are unavailable.
Either way: a relative criterion on exact categories, or the reason the
whole-module classification cannot describe intervals [0,E].

Retired: 2026-10-10; refuted: the proper A₃ category add{12,23,123,2} has anti-exchange closure with sole rule {12,23}→{123,2}, despite a nonsplit decomposable binary middle.


## interval-shortest-labels: Is the shortest added interval unique at every cover?

Observation: Linear A_n covers can add arbitrarily many upper simples,
yet the new family has a unique shortest member of length two
([family](notes/2026-10-09-232347-covers-insert-and-remove-arbitrarily-many-simples.md)); D₄ can have two shortest labels.
Explanations: every linear Nakayama cover block may have a common left or
right endpoint, forcing uniqueness; or a block can move both endpoints
and carry two distinct intervals of the same minimum length.
Next action: test cover differences for changing both endpoints, then
analyze mutual forcing by crossing unions and intersections to prove
the endpoint constraint or extract a counterexample.
Either way: a canonical single-simple label for this class, or the precise
limit of the interval analogy behind generator mutation.

Retired: 2026-10-10; answered: every linear Nakayama cover block has a least interval under containment, hence a unique shortest upper intrinsic simple; common endpoints hold in the hereditary case but fail with relations.


## relative-interval-obstructions: Which extension configurations obstruct relative anti-exchange?

Serves: anti-exchange recognition in inherited exact subcategories of
arbitrary representation-finite algebras; interval unions supplied a test.
Observation: In linear Nakayama subcategories every failure compresses to
one of two three-interval return configurations
([criterion](notes/2026-10-10-071924-relative-anti-exchange-return-configurations.md)).
Explanations: categorical extension diagrams may always compress a failure
to two steps; or the least-interval property hides longer necessary cycles.
Next action: seek a categorical replacement for the least interval and its
union expression; test whether two binary implications over an endpoint-generated
background witness every failure, or construct a minimal longer return cycle.
Either way: general local recognition, or the precise obstruction to
transferring the completed interval criterion beyond this test class.

Retired: 2026-10-10; dropped: owner excludes relative anti-exchange from further research allocation.

## interval-cover-rectangles: What intrinsic structure determines cover blocks and their mutation?

Serves: mutation of extension-closed subcategories for arbitrary finite-type
algebras; linear Nakayama provides the endpoint-product test model.
Observation: Interval blocks are order ideals in their endpoint products;
rectangularity is equivalent to the outer corner being valid and new
([reduction](notes/2026-10-10-072516-cover-blocks-and-the-outer-interval-obstruction.md)).
Explanations: mutual generation may force a new outer corner; or relations
and an old outer interval may allow a staircase with several maximal members.
Next action: analyze mutual generation at the two extreme added intervals,
ruling out or realizing an invalid or old outer union; isolate the categorical
property behind this before extending the model beyond intervals.
Either way: a structural mutation description, or the obstruction showing
what data must supplement the canonical shortest label in the test class.

Retired: 2026-10-10; superseded by general-simple-mutation: owner excludes Nakayama- and type-A-specific research; retain the general mutation problem using categorical evidence.

## covering-free-string-proofs: Can the full arrow-cut simplicity theorem avoid coverings?

Serves: the confirmed simplicity-only goal, at full representation-finite
string scope over every field; not closure, Jordan–Hölder or monoid presentations.
Observation: At all multiplicities, binary arrow defects reduce to endpoint
spaces of dimension at most two, and one valid arrow class can be subtracted
to leave a rank-additive remainder
([reduction](notes/2026-10-14-212052-arrow-defects-reduce-to-endpoint-spaces.md)).
Explanations: a suitable choice may yield a cut, but fixed coordinate
subtraction can fail even with one-dimensional residue spaces.
Next action: analyze endpoint-stabilizer choices in the remainder-to-cut step,
or return to direct flag normalization for repeated and mixed orientations.
Either way: a full covering-free proof, or a precise further obstruction;
partial cut-extraction and normalization results do not complete the goal.

Retired: 2026-10-14; answered: the full all-field simplicity theorem has a covering-free proof by cut-minimized mesh weights, including arbitrary relations and repeated arrows, at proved/agent; see [proof and dependency account](notes/2026-10-14-220427-covering-free-simplicity-by-cut-minimized-mesh-weights.md). The stronger endpoint-preserving extraction question is not needed for the confirmed goal.

## covering-free-string-closure: Can local string closure be justified without coverings?

Serves: the confirmed full-scope extension-closure proof replacement, over
all fields with arbitrary monomial relations and repeated arrow occurrences.
Observation: The [two-middle mesh system](notes/2026-10-15-172808-direct-rank-additive-mesh-separation.md)
characterizes rank-additive closure; [single overlaps and canonical AR rectangles](notes/2026-10-15-180725-support-cancellation-and-ar-rectangles.md)
admit support cancellation, including repeated module labels.
Explanations: general nonnegative mesh combinations may be reducible to these
rectangles with controlled sign support, but ordinary telescoping is insufficient.
Next action: analyze multi-rectangle cancellation certificates, retaining folds
and multiplicities rather than assuming no sectional cycles.
Either way: a complete covering-free replacement for claim 13, or a precise
obstruction; the base case does not itself finish the goal.

Retired: 2026-10-15; answered: the full all-field local extension-closure theorem has a covering-free proof by graph-map lifting tests and cut-minimized mesh weights, including arbitrary relations, repeated occurrences, arbitrary extension classes and decomposable endpoints; see the [proof and dependency account](notes/2026-10-15-183519-covering-free-local-closure-by-lifting-tests.md). Necessity and closure iteration are included. Status: proved/agent, not independently audited or owner-checked.

## covering-free-string-k0: Can relative almost-split sequences remove the coprime covers?

Serves: the owner's full-scope integral K₀ and Jordan–Hölder proof replacement.
Observation: the new graph-map pullback lemma prevents cancellation between
rank-additive overlap coordinates, while rank defects bound binary middles by two.
Explanations: relative almost-split sequences may themselves be elementary;
otherwise a further integral generation argument is needed beyond separation.
Next action: identify relative almost-split sequences in every finite-string
extension-closed category and apply the finite exact-category relation theorem.
Either way: an integral covering-free proof, or the precise missing relation.

Retired: 2026-10-15; answered: every relative almost-split sequence is elementary, giving nonnegative integral generation and the full JHP/unique-length tests without coverings; see [proof and source/dependency account](notes/2026-10-15-213805-relative-almost-split-sequences-and-elementary-k0.md). Constructing-agent proof, not independently audited or owner-checked.

## covering-free-string-cones: Can occurrence coordinates replace lifted dimension cones?

Serves: the owner's approved direct replacement for the finite-string cone
classification, preserving order and the intrinsic-simple extreme-ray data.
Observation: [The input-word proof](notes/2026-10-06-234318-intrinsic-recognition-from-overlaps-of-proposed-simples.md)
tests partitions on finite coefficient intervals; only its geometric version
uses a cover to make these intervals distinct in dimension coordinates.
Explanations: separate occurrence spaces may retain exactly the partition
information; identifying coordinates too early may lose distinct simple words.
Next action: construct one finite ambient cone space from word occurrences
and prove membership, order reflection and the precise extreme-ray correspondence.
Either way: a complete covering-free model or an explicit obstruction to it.

Retired: 2026-10-15; answered: the [direct occurrence-cone construction](notes/2026-10-15-214223-direct-occurrence-cones-for-string-subcategories.md) gives membership recognition, an order embedding and extreme rays exactly labelled by intrinsic-simple occurrences; equality of labels replaces deck orbits, with a distinguished full-word ray for each simple. This is the owner-approved replacement, at proved/agent, not independently audited or owner-checked.

## structural-string-jhp: Do simple overlaps and word-partition ambiguities detect every failure?

Serves: the owner's structural JHP investigation for all finite-type strings.
Observation: a nonsplit decomposable extension of intrinsic simples obstructs
JHP, while a word can also have different simple partitions using only arrows.
Explanations: these two mechanisms may exhaust all failures, or composite
overlap endpoints may create a third obstruction not visible on simple words.
Next action: propagate simple-partition data through a shortened overlap and
isolate the minimal occurrence configurations left by the induction.
Either way: a structural obstruction theorem or a precise missing mechanism.

Retired: 2026-10-15; answered: [the two-obstruction theorem](notes/2026-10-15-220928-simple-overlaps-and-opposed-cut-diamonds.md) proves completeness and shows that minimal partition diamonds have opposed cut orientations once simple overlaps are excluded; the two mechanisms are independent. Status: proved/agent, not independently audited or owner-checked. Whether balanced diamonds can occur is retained as a separate sharpening question.

## simple-projective-recognition: Can relative projectives be recognized by a short word condition?

Serves: the owner's simple projective-recognition target for arbitrary
extension-closed subcategories of representation-finite string algebras.
Observation: [Marked matching paths](notes/2026-10-16-094550-projective-recognition-by-marked-matching-paths.md)
test projectivity against intrinsic simples, but require the projective cover
and its monomial kernel generators; the elementary-extension test is rejected.
Explanations: path endpoints may admit a direct word description;
or annihilator information at internal occurrences is indispensable.
Next action: express allowed matches and marks directly on the two words,
then determine whether propagation along the paths can be eliminated.
Either way: a genuinely shorter criterion, or a precise obstruction to this
simplification; maximality and a new order are not required.

Retired: 2026-10-16; answered: the word-only peak/valley criterion in notes/2026-10-16-095509-projectives-by-peaks-and-valleys-in-common-matches.md eliminates projective covers and auxiliary matching paths, retaining the necessary monomial-relation check; no claim of aesthetic optimality.

## balanced-string-diamonds: Can an opposed partition diamond be label-balanced?

Serves: simplify the general finite-string JHP obstruction theorem into a
criterion without comparing multisets of simple labels.
Observation: a [unique protected substring](notes/2026-11-08-202514-protected-substrings-and-balanced-diamonds.md)
rules out balance; the same note gives a finite transition graph whose cycles
certify bands with every monomial seam checked. The full question remains open.
Explanations: finite type may force such a substring or a transition cycle
from a balanced matching; alternatively balance may force an unbalanced diamond elsewhere.
Next action: prove or refute the protected-substring assertion for finite-type
host words; if it fails, test the obstruction against the transition graph.
Either way: a general exclusion mechanism or its precise limitation; retain the
[earlier boundary example](notes/2026-10-16-090226-balanced-diamonds-and-the-finite-type-boundary.md),
since a balanced example alone would not refute the global JHP criterion.

Retired: 2026-11-08; answered: [unique directed runs exclude balanced opposed-cut diamonds](notes/2026-11-08-204456-unique-directed-runs-and-unlabelled-jhp.md), even for arbitrary piece families. Hence the full finite-string JHP criterion requires no label comparison. Status: proved/agent, not independently audited or owner-checked. The owner-selected full-resolution campaign is complete.

## input-simple-families: Can morphism data recognize a proposed intrinsic-simple family?

Serves: the owner's general input-only simple-family classification, without
first constructing Filt B or extension-and-summand closure.
Observation: All binary input extensions can pass while a three-factor
filtration introduces an unfiltered summand, even for rigid Hom-orthogonal
inputs ([obstruction](notes/2026-10-10-075903-binary-input-checks-miss-a-three-factor-obstruction.md)).
Explanations: approximation maps may control these longer filtrations; or
an input-only rule needs additional higher-extension information.
Next action: find a morphism condition that detects this three-factor
obstruction and prove how it propagates through arbitrary filtration length;
retain semibricks and the valid nonbrick four-simple family as positive controls.
Either way: a recognition mechanism, or a precise further information barrier.

Retired: 2026-12-31; answered: [lifting against the input presentations detects every length of filtration](notes/2026-12-31-190538-recognizing-intrinsic-simple-families-by-lifting.md). Status: proved/agent, without independent audit or owner check.

## general-simple-mutation: What determines a minimal enlargement from its simple generators?

Serves: mutation of extension-closed subcategories for arbitrary finite-type
algebras, with no Nakayama or type-A-specific target.
Observation: Every cover has added intrinsic simples, but one cannot always
choose one equivariantly, and actual cuts still enter the exact update
([general update](notes/2026-10-09-230158-simple-exchange-and-symmetric-cover-labels.md)).
Explanations: extension and approximation maps on the simple generators may
determine the update; or full support information remains indispensable.
Next action: test whether relative left and right approximations of an added
simple by the old simple generators determine which old simples cease to
be simple, isolating the necessary longer extensions.
Either way: a general categorical mutation rule, or an explicit obstruction
to a generator-only rule and the extra information it requires.

Retired: 2026-12-31; answered: [lost lifting tests recognize covers and update the simple family](notes/2026-12-31-190802-mutating-simple-generators-by-the-lifting-tests-they-remove.md). Status: proved/agent, without independent audit or owner check.
