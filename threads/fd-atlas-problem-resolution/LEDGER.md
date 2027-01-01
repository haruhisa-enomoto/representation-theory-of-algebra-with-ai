# Thread: FD Atlas problems and conjectures

Status: active
Active mode: Atlas research. The pivoting resolution campaign completed FDA23-050 (proved/agent). FDA23-061 and FDA23-068 remain unresolved.
Last updated: 2027-01-01T09:14:31+09:00 by Codex
Claim catalog: [`CLAIMS.md`](CLAIMS.md)
Question catalog: `QUESTIONS.md` (`FDA23-001`--`FDA23-070`)
Status audit: [`STATUS.md`](STATUS.md) (54 of 70 resolved)
Related implication thread: [`homological-implications`](../homological-implications/LEDGER.md)
Active state: [completed pivot campaign](PIVOT-CAMPAIGN.md); [released fixed-quiver attack](FIXED-QUIVER-CAMPAIGN.md); [completed reconstruction campaign](GLOBAL-DIMENSION-CAMPAIGN.md); [completed Hom-order campaign](RESOLUTION-CAMPAIGN.md); [separate shared union campaign](../auslander-reiten-smalo-book-problems/UNION-CAMPAIGN.md)

## Nagase minimality

[Claims 97–98](status/FDA23-024.md) classify both minimal wild classes with split semisimple quotient and radical square zero over every field. The Nagase test uses only the unmatched vertices of the separated graph. Of the 6,534 basic classes, 5,409 are Nagase-minimal. The highest rank falls from ten to nine.

[Claims 99–100](status/FDA23-024.md) give the general parametric classification, with unbounded indices. Over every field one uses faithful indecomposable self-extensions and two matrix filters. Over algebraically closed fields one can use only dimensions of loci with fixed filtration factors and obtain parameters without repetitions.

## The Tits implication

[Claims 95–96](status/FDA23-025.md) give a finite test on every acyclic quiver for the implication to hold uniformly, also with prescribed radical layers. For relations generated in lengths at most m the sharp girth bound is greater than m+8. The tree criterion gives the ten-simple bound in [Ringel Problem 2](status/FDA23-023.md) for monomial algebras and triangular algebras monomial modulo the ninth radical power.

## Special biserial limits

[Claims 92–93](status/FDA23-070.md) characterize deformations of special biserial algebras by ranks on products of path determinants. Ringel Problem 16 uses orbit closure. For varying relations in a fixed finite algebra the test keeps only one-to-one matches of the matrix blocks of the semisimple quotient. This is a strictly smaller class.

## Modular symmetric groups

[Claims 90–91](status/FDA23-027.md) answer both computational requests in FDA23-027. The recurrence uses sizes of word orbits and a table of linear maps built by successively adding partitions. The first-extension formula uses only the column for the trivial representation. It gives an explicit period and starting point at fixed tails. The cost for growing tails can be large.

## Components

[ARS Claim 14](../auslander-reiten-smalo-book-problems/notes/2026-12-23-121533-endolengths-in-infinitely-many-ar-components.md) proves FDA23-060 and hence FDA23-059 in full Artin scope. Infinitely many endolengths each occur in infinitely many components. Earlier perfect-field literature and the Hexagon general theorem are distinguished in the proof.

## Gorenstein symmetry and the dual regular module

[Gorenstein symmetry, claim 255](../gorenstein-symmetry-counterexample/CLAIMS.md#255-gorenstein-symmetry-fails-over-every-field) refutes [FDA23-018](status/FDA23-018.md) over each field. The opposite algebra refutes [FDA23-057](status/FDA23-057.md) by duality. These are two entries for one counterexample.

## Iyama's two questions

[Claim 105](notes/2027-01-01-005746-infinite-maximal-ext-orthogonal-families-over-every-field.md) answers **FDA23-050** over every field.
The symmetric trivial extension of the tubular tensor square has an
infinite family of indecomposables with rigid direct sum whose two
first Ext-perpendiculars on finite modules equal its additive closure.
Use the 𝔽₄ algebra with scalars restricted for 𝔽₂. This completes
the pivoting mandate. The proof is by the constructing subagent iyama,
without independent audit or owner check.

[The higher construction](notes/2027-01-01-030542-infinite-families-equal-to-both-higher-perpendiculars-over-every-field.md) gives exactly
continuum many subcategories equal to both higher perpendiculars on
one symmetric algebra for each n≥2 over every field. Every such
subcategory there has countably infinitely many indecomposables.
The approximation question remains separate (subagent iyama).

**[Claim 107](notes/2027-01-01-015909-an-infinite-two-cluster-tilting-subcategory-in-a-finite-module-category.md) refutes Iyama's additive generator assertion
with both approximations** at n=2 over the algebraic closure of 𝔽₇.
Use the two-fold trivial extension of the fifth tensor power of the
standard canonical algebra of type (2,2,2,2). Its category of finite
right modules has a 2-cluster tilting subcategory and every such
subcategory is infinite. This is a separate construction by the same
agent, also proved/agent without independent audit or owner check.
[The extension to every algebraic extension of every finite field](notes/2027-01-01-020651-infinite-two-cluster-tilting-over-every-algebraic-extension-of-a-finite-field.md)
also covers the prime fields. One algebra over each prime field works
throughout its algebraic extensions. Characteristic two uses the
weights (3,3,3) and a three-fold trivial extension.
[The construction over ℚ](notes/2027-01-01-021652-infinite-two-cluster-tilting-over-every-algebraic-extension-of-the-rationals.md)
works over every algebraic extension of ℚ (subagent iyama).
[The curve obstruction](notes/2027-01-01-021710-a-curve-of-positive-genus-obstructs-rigid-presentations-after-adjoining-one-parameter.md)
by /root shows that over **every** transcendental extension of the
prime field the corresponding algebra admits no 2-cluster tilting
subcategory. [The ordinary symmetric trivial extensions](notes/2027-01-01-023742-symmetric-algebras-with-infinite-two-cluster-tilting-over-precisely-the-algebraic-extensions.md)
have this same exact field range (subagent iyama). These are agent proofs pending review. This does not
change the number of resolved frozen Atlas entries.

[Claim 109](notes/2027-01-01-024349-infinite-two-cluster-tilting-over-rational-function-fields.md)
extends the negative answer to **all fields of characteristic zero
and finite transcendence degree** and, with 107, **every finitely
generated field**. The algebra uses the chosen transcendence basis
as marks. It works [exactly over the separable algebraic extensions](notes/2027-01-01-053023-the-exact-separability-condition-for-marked-examples-of-infinite-cluster-tilting.md)
of that rational function field. Thus even passage from the separable
closure to the algebraic closure can destroy 2-cluster tilting.
[Claim 116](notes/2027-01-01-055415-cluster-tilting-coherence-and-arbitrary-field-extensions.md) treats arbitrary scalar extensions for all
n≥2. The two approximation properties rise and fall together.
For separable extensions they suffice. For algebraic extensions
there is an exact test by rigidity after restriction. Failure in
that test rules out every n-cluster tilting subcategory even
after further extension (proved/agent by /root, pending review).

[Claim 117](notes/2027-01-01-054055-independent-changes-on-infinitely-many-higher-auslander-reiten-orbits.md)
gives continuum many genuine 2-cluster tilting subcategories
for each example in Claims 107 and 109 in its field range, even
up to k-linear equivalence and finite changes. Arbitrarily many
well-separated translation cycles can be changed independently
(proved/agent by /root, pending review).

[Claim 118](notes/2027-01-01-060326-perpendicular-equalities-persisting-over-every-scalar-extension.md)
allows one choice in Claim 107 retaining both perpendicular
equalities over every extension even though both approximation
properties fail over every transcendental extension (proved/agent
by /root, pending review).

[Claim 119](notes/2027-01-01-061708-a-composition-test-for-infinite-three-cluster-tilting.md)
gives an individual composition test sufficient for genuine
3-cluster tilting (proved/agent, subagent iyama). For the sixfold
construction it remains open on objects missing one cohomology
residue.

[Claim 110](notes/2027-01-01-024515-higher-rigidity-and-finite-type-in-bounded-extension-layers.md)
shows that when n-cluster tilting exists, finite type of any one such
subcategory, finite type of all, representation dimension at most
n+1 and extension dimension at most n−1 are equivalent (proved/agent
by subagent iyama). One-sided approximations suffice for the
underlying finiteness theorem on n extension layers.

For n-representation infinite algebras [one-sided graded coherence](notes/2027-01-01-025245-representation-dimension-from-one-sided-graded-coherence.md)
gives the representation dimension lower bound n+2 and derived
dimension n. [Higher representation tame algebras](notes/2027-01-01-025245-higher-representation-tame-algebras-exclude-the-two-perpendicular-equalities.md)
admit no subcategory equal to both higher perpendiculars, even
without approximations, over any field (Claims 111–112 by
subagent iyama, proved/agent).

For n-representation tame algebras [Odim is n](notes/2027-01-01-030542-polynomial-lattices-of-dimension-n-on-the-higher-regular-modules.md)
over every field, with injectivity on all Ext between finite-length
parameters on a dense open (subagent iyama, proved/agent).

[Every fixed regular simple top or socle](notes/2027-01-01-031759-every-regular-support-block-in-higher-representation-tame-type.md)
already attains dimension n in the derived category. HIO Conjecture
4.29 holds in this tame case (subagent iyama, proved/agent). In
general it is refuted in paper-conjecture-resolutions:83.

[Claim 113](notes/2027-01-01-032554-a-transcendental-parameter-excludes-cluster-tilting-for-semiprime-goldie-higher-preprojective-algebras.md) excludes n-cluster
tilting in n-representation infinite type with semiprime left and
right Goldie higher preprojective algebra over algebraically closed
fields of infinite transcendence degree, and over every field in
the Auslander-regular case. [Two-sided noetherianity of Π suffices
for the semiprime Goldie hypothesis](notes/2027-01-01-033857-prime-decomposition-and-the-cluster-tilting-obstruction-for-noetherian-higher-preprojective-algebras.md)
by Liu’s decomposition theorem applied to higher preprojectives.
For two-sided noetherian Π [there is
no n-cluster tilting subcategory over any field, for every n≥2](notes/2027-01-01-041906-no-cluster-tilting-in-higher-representation-infinite-type-with-noetherian-preprojective-algebra.md).
[Polynomial growth of Π suffices without noetherianity over every field](notes/2027-01-01-044753-polynomial-growth-excludes-cluster-tilting-over-every-field.md)
(subagent iyama, proved/agent).

[One factor of polynomial growth](notes/2027-01-01-050319-a-polynomial-factor-excludes-cluster-tilting-in-tensor-products.md) suffices for tensor products, even if total growth is exponential. [The regular dimension assertion](notes/2027-01-01-050319-derivations-and-the-dimension-of-regular-modules-in-tensor-products.md) holds for products of representation-infinite path algebras and higher representation tame factors under the global dimension condition in Claim 115. The same proof excludes cluster tilting in degrees 2 through n for products of n multiple-arrow Kronecker algebras over every field. Two representation-infinite connected path algebra factors with at least one wild give [graded coherence on both sides](notes/2027-01-01-051419-graded-coherence-for-tensor-products-with-a-wild-hereditary-factor.md) of the higher preprojective algebra (subagent iyama). [Periodic regular modules](notes/2027-01-01-052329-periodic-regular-modules-exclude-cluster-tilting-for-products-of-two-wild-trees.md) exclude 2-cluster tilting even for certain products of two wild trees over every field. This includes the [square of every wild star over every field](notes/2027-01-01-073831-the-square-of-every-wild-star-over-every-field.md), as well as [pairs of branched trees](notes/2027-01-01-055518-periodic-modules-for-products-of-branched-trees.md). [One noetherian preprojective factor](notes/2027-01-01-054055-graded-coherence-after-tensoring-a-noetherian-case-with-a-hereditary-algebra.md) also gives graded coherence in the product with a representation-infinite path algebra. [Classical preprojective algebras](notes/2027-01-01-055808-graded-coherence-with-noetherian-coefficients-and-segre-products.md) in that range remain graded coherent with arbitrary noetherian coefficients.

[Changing the projective slice](notes/2027-01-01-063942-transport-by-changing-the-projective-slice-in-higher-representation-infinite-type.md)
transports all higher cluster tilting subcategories under the
eventual module condition in Claim 122. In particular every
tree orientation works in the preceding nonexistence examples
(proved/agent, subagent iyama).

[A rigid module restricting to a regular module over
a generalized Kronecker factor is zero](notes/2027-01-01-071918-rigidity-excludes-regular-restriction-to-a-generalized-kronecker-factor.md).
[Rigid complexes](notes/2027-01-01-072628-a-rigid-complex-has-transjective-restriction-to-a-generalized-kronecker-factor.md)
have only preprojective and preinjective summands on restriction
of each cohomology. Thus any r-representation infinite algebra times such a
factor admits no (r+1)-cluster tilting, over every field
(Claim 124, subagent iyama).

[Every bounded sheaf vanishes](notes/2027-01-01-091417-bounded-sheaves-cannot-occur-in-two-representation-infinite-type-with-two-cluster-tilting.md)
under 2-cluster tilting in 2-representation infinite type over
algebraically closed fields. [Distant maps](notes/2027-01-01-081822-distant-maps-between-regular-modules-come-from-bounded-sheaves.md)
between regular modules therefore vanish. Over perfect fields
there is a [criterion by separate orbit rigidity](notes/2027-01-01-091417-separate-rigidity-and-two-cluster-tilting-in-two-representation-infinite-type.md)
with completion of each finite compatible collection of regular
orbits (Claims 125 and 127, proved/agent by iyama).
[Distinct](notes/2027-01-01-074756-commensurable-but-distinct-growth-rates-in-products-of-wild-hereditary-algebras.md) or [equal](notes/2027-01-01-075258-equal-integral-squared-radii-exclude-cluster-tilting-for-hereditary-products.md) growth rates with a common positive power
exclude 2-cluster tilting for wild bipartite products with
integral squared adjacency radii, in the orientations in
Claim 123. This includes the stars with 5 and 9 leaves.
[Growth on the Grothendieck group](notes/2027-01-01-070200-different-rates-of-growth-and-asymptotic-ext-vanishing-in-a-hereditary-product.md)
gives exclusions on adding a faster wild bipartite factor
to an algebra with a periodic regular. These include all-wild
examples in each dimension ≥3 (Claim 123, subagent iyama).

[The bounded subcategory of the higher preprojective heart](notes/2027-01-01-063235-the-bounded-part-of-a-hypothetical-two-cluster-tilting-subcategory.md)
would have only periodic simples, very few extensions on each
orbit and its own 2-cluster tilting subcategory. For hereditary
products there is also a [dichotomy on indecomposable pairs](notes/2027-01-01-063234-a-dichotomy-for-indecomposable-pairs-in-a-hereditary-product.md).
[Vertex evaluation](notes/2027-01-01-062138-vertex-evaluation-and-tilting-on-bipartite-hereditary-factors.md)
for a bipartite second path algebra would yield whole tilting
families on the supports of individual multiplicities in
any 2-cluster tilting subcategory (proved/agent, subagent iyama).

[Claim 108](notes/2027-01-01-023236-rigid-generation-and-the-number-of-independent-parameters.md)
forces unbounded indecomposable approximation terms on a fixed input
dimension over infinite fields in Claim 107, and exponential growth of
the total dimension of distinct terms up to input size over finite
fields. Over fields of infinite transcendence degree n-cluster tilting
requires Oppermann dimension at most n−1.

The 512-dimensional symmetric trivial extension of the tubular tensor square has an [infinite 2-precluster tilting subcategory](notes/2026-11-26-090416-infinite-tubular-precluster-tilting-and-completions.md) over ℂ and the algebraic numbers. Its two first perpendiculars agree, and an enlargement detects all products of ordinary points. [Claim 104](notes/2027-01-01-004731-rigid-presentations-and-points-on-kummer-surfaces.md) excludes **every** 2-cluster tilting subcategory on the tensor product of two canonical algebras of type (2,2,2,2) with rational marks and on its trivial extension in characteristic zero, including over the algebraic numbers (proved/agent). The [odd-characteristic argument](notes/2027-01-01-012151-rigid-presentations-and-the-sixteen-point-blowup-in-odd-characteristic.md) extends this to positive transcendence degree and to standard marks ∞,0,1,−1 over any field of characteristic three. The [deformation obstruction](notes/2026-11-26-090208-deformation-classes-obstruct-cluster-tilting-in-tensor-products.md) treats more general products under a field hypothesis.

For the weaker Atlas question FDA23-050, a single module from the three- or four-vertex sl₂ family already conflicts with its forced higher translate. For the question with approximations, the 21-, 56- and 3249-dimensional realizations cannot retain infinitely many sl₂ labels in any rigid enlargement with even one approximation property. The latter obstruction concerns approximations. [Higher translate](notes/2026-11-26-090302-higher-translation-excludes-the-sl2-semibrick.md) · [Weight-line obstruction](notes/2026-11-26-090902-weight-lines-obstruct-approximations-of-sl2-families.md)

## Brauer–Thrall and generic existence

The [finite-dimensional results of hexagon:2612.04906v1](../large-indecomposable-modules/notes/2026-12-21-092918-arbitrary-field-brauer-thrall-iii.md#finite-dimensional-consequences)
supply literature proofs of [FDA23-003](status/FDA23-003.md),
[FDA23-004](status/FDA23-004.md) and [FDA23-007](status/FDA23-007.md)
at their frozen field scopes. See [BTII Claim 17](../brauer-thrall-ii-simpler-proof/CLAIMS.md#17-simultaneous-progressions-with-prescribed-jordan-blocks-over-fields).

[Claim 82](CLAIMS.md#82-endolength-brauerthrall-and-generic-existence-for-artin-algebras) follows from the [Artin proof](../brauer-thrall-ii-simpler-proof/notes/2026-12-16-031309-brauer-thrall-for-artin-algebras.md) and CB92. This resolves [FDA23-004](status/FDA23-004.md) over every infinite field and [FDA23-007](status/FDA23-007.md) over every field, at agent level. The [stronger progression](../brauer-thrall-ii-simpler-proof/notes/2026-12-16-042355-every-multiple-of-one-endolength.md) gives every positive multiple of one endolength, simultaneously with the multiples of one composition vector for infinite residue fields. The subspace theorem replaces the input affected by the [deletion issue](../brauer-thrall-ii-simpler-proof/notes/2026-12-16-012548-deletion-and-the-first-family.md).

Under fixed-field wildness, generically tame implies nonwild over every field. The converse fails for both local and hereditary algebras with a nontrivial finite separable coefficient extension. [FDA23-008](status/FDA23-008.md) · [Audit of the four December 5 preprints](notes/2026-12-06-105454-four-hexagon-preprints.md)

## Endomorphism rings and finite representation type

The Artin argument yields [individual nilpotence](../brauer-thrall-ii-simpler-proof/notes/2026-12-16-012729-prescribed-individual-nilpotence.md) for every Artin algebra of infinite type, resolving [FDA23-003](status/FDA23-003.md).

## Finite-pd summand bound

[FDA23-049](status/FDA23-049.md) is refuted over ℂ with exact excess d for each d≥1 and a faithful projective summand. Over every field, [the doubled interval](../boundedness-counterexample/notes/2027-01-01-080843-unbounded-excess-on-a-fixed-quasi-hereditary-cellular-algebra-over-every-field.md) gives all positive excesses with the same faithful projective summand on one connected quasi-hereditary cellular algebra (proved/agent).

## No-loop, strong no-loop and Extension

[Claim 86](notes/2026-12-13-081238-tang-no-loop-audit.md) refutes [FDA23-036](status/FDA23-036.md) and [FDA23-037](status/FDA23-037.md). Over F₂ the simple has endomorphism field F₈ and a Frobenius-twisted loop despite finite global dimension. [Claims 65–66](notes/2026-11-21-052628-no-loop-laurent-determinant.md) still detect diagonal loops, including all loops over separably closed fields. The [quadratic and graded tests](status/FDA23-037.md) retain their hypotheses.

[FDA23-038](status/FDA23-038.md) fails for the same simple since its resolution terminates. The separate elementary example over every characteristic-zero field has infinite projective dimension and last self-extension in degree eight.

## Fixed quiver and bounded global dimension

[Claim 101](notes/2026-12-31-212545-prescribed-global-dimension-by-trails-and-component-weights.md) gives a criterion for
[FDA23-040](status/FDA23-040.md) through degree four for every quiver over
every field. For quadratic monomial quotients use directed trails in
every degree d≥2. For arbitrary ideals and components which are singletons,
directed cycles or two-vertex cycles with one return arrow, a weighted
longest path in the condensation gives the maximum. Every intermediate
dimension at least two occurs. General prescribed dimension remains open.

On the fixed loopless three-vertex quiver with five arrows in every ordered direction between distinct vertices, admissible monomial quotients of finite global dimension have unbounded dimension over every field. This refutes [FDA23-042](status/FDA23-042.md). The conditional FDA23-041 remains open. [Proof audit](notes/2026-12-05-144830-tang-endo-wildness-and-fixed-quiver.md)

[Claim 102](notes/2026-12-31-212750-repetition-in-normal-paths-forces-long-projective-resolutions.md) settles [FDA23-041](status/FDA23-041.md)
for all monomial quotients. A fixed quiver and a common global dimension
bound give a computable dimension bound, independent of the field.
Hence on Tang's three-vertex quiver both suprema are infinite.
[Claim 126](notes/2027-01-01-083213-global-dimension-on-a-fixed-planar-quiver-of-maximum-degree-three.md) gives at least doubly exponential
growth of the dimension bound with the global dimension even on
a fixed planar bipartite quiver of maximum degree three. The
reduction preserves both Cartan determinant and finiteness of
global dimension for arbitrary split basic loopless inputs with
a prescribed vertex count (proved/agent by /root).
[A universal corner](../representation-at-infinity/notes/2027-01-01-090515-a-universal-fixed-quiver-for-corners-resolutions-and-singularity-categories.md)
also handles inputs with loops. It implies [undecidability of finite
global dimension on a single such quiver](../representation-at-infinity/notes/2027-01-01-091000-undecidability-within-homogeneous-relations-on-one-sparse-quiver.md)
even with homogeneous relations and a supplied Gröbner basis
(representation-at-infinity Claims 108–109, proved/agent by /root).
For arbitrary relations [Claim 77](notes/2026-11-21-074639-fixed-quiver-monomial-global-dimension-three.md)
gives a Cartan order criterion and a vertex-deletion and second-syzygy
top test in degree three.

## Unbounded global dimension in one derived class

[Claim 87](CLAIMS.md#87-unbounded-global-dimension-in-one-derived-class) refutes [FDA23-045](status/FDA23-045.md).
Over each field there is a fixed algebra Γ of finite global dimension d
whose derived class realizes every integer ≥ d. [Claims 88–89](notes/2026-12-15-210348-tang-unbounded-global-dimension.md)
give the completion to an ordinary tilting generator and the exact growth
law under right approximation. All changes of category precede the choice
of Γ.

[Claims 72–76](status/FDA23-045.md) retain their bounds for special
corners, classes and families of completions. The separate five-simple
example reaches 3 through 7. Its completions retaining the three specified
projectives have global dimension at most 25.

## Large indecomposable modules over arbitrary fields

[Large modules Claim 15](../large-indecomposable-modules/CLAIMS.md#15-exact-count-over-arbitrary-fields-and-maps-between-arbitrary-sums)
resolves [FDA23-002](status/FDA23-002.md) at proved/literature.
The [audit of hexagon:2612.04906v1](../large-indecomposable-modules/notes/2026-12-21-092918-arbitrary-field-brauer-thrall-iii.md) gives the exact count
|k|^κ at every infinite dimension κ, on either side. Claims 48–64
retain separate constructions and restrictions on endomorphism rings,
including [mutual Hom-orthogonality](notes/2026-11-21-035559-product-four-large-modules.md)
and [a square-zero radical](notes/2026-11-21-040615-nonsplit-radical-square-zero.md).
These are agent results with independent audit pending.

## Components of one-domestic algebras

[Claim 28](CLAIMS.md#28-one-domestic-one-point-extensions-of-the-four-subspace-algebra) covers every one-domestic one-point extension of the four-subspace algebra, including an example with exactly four exceptional components. [Claim 29](notes/2026-11-20-225146-two-step-tits-forms.md) exhausts the ten two-step extensions in that construction. [Claim 30](notes/2026-11-20-225350-one-domestic-local-algebras.md) characterizes all one-domestic local algebras and proves FDA23-062 for them. For a radical-cube-zero two-simple algebra with a separated square, the projective-quotient test excludes a two-dimensional quadratic corner or four nonzero corners. The explicit three-corner test is complete by [Claim 31](notes/2026-11-20-231233-three-quadratic-corners.md); it is one-domestic and has finitely many exceptional components. The arbitrary-algebra question remains open; FDA23-061 asks about growth along a single orbit.

[Claim 35](notes/2026-11-21-002800-one-domestic-quotient-and-singular-triangle.md) isolates the minimal representation-infinite quotient of any one-domestic algebra. Its tube-lifting lemma preserves all quasi-lengths once a quotient mouth lies in a homogeneous tube upstairs. The singular triangle is reduced to ten active block types; six short types still need to be combined with the classified flagged matrix pencils.

## Finite-projective-dimension summand bound

[Claim 36](notes/2026-11-21-004300-presilting-rank-and-phantom-obstruction.md) gives the complex-to-module rank reduction and excludes arbitrary cones and summands of two known families, taken separately, in Mattoo’s phantom. [Claim 37](notes/2026-11-21-010900-phantom-cone-self-maps.md) exhausts all two-term degree-zero cones on the corrected strong generator and tests nonzero higher-degree maps. [Claim 38](notes/2026-11-21-013000-phantom-top-bimodule.md) computes both actions and proves the quotient always vanishes on a canonical lift. The finite-projective-dimension bound has since been refuted. [FDA23-049](status/FDA23-049.md)

## Strict wildness versus endo-wildness

[Claims 45–46](notes/2026-11-21-030100-endo-wild-central-fibres-and-socle-cuts.md) establish a central-fibre and uniform top/socle reduction and exclude a two-simple minimal counterexample with a three-dimensional detecting corner and two arrows in that direction. The strict branch has a five-leaf functor also over finite fields. [Claim 47](notes/2026-11-21-032707-one-arrow-and-vertex-identification.md) settles the one-arrow test with independent square-zero loop directions at one endpoint. Colour gluing can introduce strict wildness, obstructing descent from two simples. Tang proves the general converse over every field and gives a single ten-dimensional endomorphism algebra detecting strict wildness. [Proof audit](notes/2026-12-05-144830-tang-endo-wildness-and-fixed-quiver.md)

## Minimal algebras without multiplicative Cartan bases

[Claim 94](status/FDA23-021.md) gives a recursive, irredundant list for Ringel Problem 1 in all dimensions. The basic laws use one new socle symbol and a graph of pairs in a smaller table. Each isomorphism class is recovered from a polynomial that splits into linear factors. Claims 39–44 give more explicit forms, exclusions and the full-socle description for comparison.

## Open neighborhood and literature update

[Claim 32](notes/2026-11-20-232000-open-neighborhood-of-the-three-corner-algebra.md) establishes the bound one on an open subset of alg(9). The longer local fibers with surplus at both diagonal corners are nondomestic by explicit bands. The length-three main factor is a projective-injective socle extension of A(1) and gives a second open neighborhood in alg(10). The full connected class under the specified Peirce hypotheses is now classified. The zero-parameter nine-dimensional fiber is nondomestic by bands. The two one-dimensional off-diagonal spaces are classified even for zero products. The remaining length-two one-sided-zero case is A(1)/(bc); all locally monogenic diagonal cases with the reverse space of dimension one are now classified for arbitrary products. The doubly cyclic length-two twist is also one-domestic by killing two projective-injective socles. The four-corner quotient with all paths nonzero is nondomestic for arbitrary proportionality constants in every characteristic by [Claim 33](notes/2026-11-20-234200-four-corners-euclidean-algorithm.md); the final band argument handles all remaining zero-path patterns. Thus all four-nonzero-corner algebras are excluded. The three-corner diagonal deletion is also one-domestic, and the untwisted case has finitely many exceptional components. For nontrivial twists, [Claim 34](notes/2026-11-20-235700-twisted-triangle-ar-components.md) now determines the six series, their complete neighbor table, and exactly five exceptional components in both configurations. Next is the singular non-diagonal path example at the end of that note. The general FDA23-068 remains open. [FDA23-006 source audit](notes/2026-11-20-232300-homogeneous-implies-tame-source-match.md) identifies Zhang–Xu’s full-scope preprint theorem; independent proof verification is pending.

## Minimal wild algebras over the ground field

[FDA23-023](status/FDA23-023.md) has a positive answer over any k with a nontrivial finite cyclic Galois extension. The hereditary twisted cycle realizes every even number of simples ≥4. Over ℚ it gives twelve simples in dimension 50. The algebraically closed case remains open. [Claim 26](CLAIMS.md#26-minimal-wild-rational-algebras-have-unbounded-numbers-of-simples)

## Wildness over an imperfect ground field

[FDA23-010](status/FDA23-010.md) is refuted by [Claim 25](CLAIMS.md#25-a-wild-algebra-over-its-ground-field-can-fail-controlled-wildness). A ten-dimensional algebra over the separable closure of F₂(t) is wild but has neither form of controlled wildness. The proof uses the arbitrary ground field in Atlas §2.2; algebraically closed fields remain outside the refutation. That checkpoint brought the full-resolution count to 31/70.

## Donovan source correction — 12 October 2026

OpenAI family 203 claims a **positive full solution**, not a refutation,
of FDA23-015 over every algebraically closed field of positive characteristic,
with an integral companion. The [source and scope check](notes/2026-10-12-172655-openai-donovan-positive-claim-source-check.md)
matches its theorem to the Atlas assertion but does not audit the proof.
Record this as a claimed resolution, unverified here; it does not inherit the
October 7 homological audits. At that checkpoint the certified count stayed 30/70, and the
FDA23-061 allocation was unchanged then. The earlier catch-up's treatment of Donovan
as an ordinary remaining open target is superseded.

## Audited external resolution — 7 October 2026

The [audit and field scope](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md) changes sixteen frozen questions to refuted in their universal scope: 019–020, 029–035, 048, 051–053, 055–056 and 058. STATUS.md and the individual dossiers contain exact witnesses and provenance. This brought the October 7 count to 30 resolved statements of 70. FDA23-061 remained separate then.

## Paper attribution — 1 October 2026

FDA23-017 now has Enomoto’s periodicity preprint as a direct paper attribution. The Cartan paper covers representation-finite algebras; the AR-component theorem does not settle FDA23-061’s AR-orbit-growth target. Revised tilting and global-equivalence papers are also indexed.

Statement and version comparisons: [periodicity](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#periodicity); [cartan](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#cartan); [equivalences](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#equivalences); [arcomponents](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#arcomponents); [tilting](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#tilting). Proofs were not audited in this update.

## Owner direction

The separate homological-implications campaign has refuted
[FDA23-008](status/FDA23-008.md), the arbitrary-field equivalence of
non-wildness and generic tameness, at constructing-agent evidence level
([paper-conjecture-resolutions:65](../paper-conjecture-resolutions/CLAIMS.md#65-non-wildness-over-the-base-field-does-not-imply-generic-tameness)).
The witness is a ten-dimensional hereditary F₂-algebra with central F₄.
Its non-wildness uses the Atlas's stated F₂-linear exact-functor definition;
it has infinitely many generic modules of endolength two. Independent
audits and owner checking are deferred. This factual update does not change
the then separate FDA23-061 allocation.

The owner directed an immediate pivot away from FDA23-042 and a revised
resolution goal allowing pivots after several turns. The
[mandate](PIVOT-CAMPAIGN.md) concluded with Claim 105 on FDA23-050
after the third-turn review released FDA23-061.

Earlier, after discussing the FDA23-013 literature, the owner authorized another
agent-selected resolution campaign, excluding open-ended questions. The
[then-current mandate](FIXED-QUIVER-CAMPAIGN.md) selected FDA23-042 on fixed-quiver
bounds and retains autonomous pivots, prior exclusions and exact completion
requirements. Tang subsequently refuted the fixed-quiver bound.

After the FDA23-066 resolution, the owner requested the next conjecture
in the FD Atlas. The [new campaign](GLOBAL-DIMENSION-CAMPAIGN.md)
initially selected FDA23-043, the bound gl.dim A≤dim A for finite global dimension, with
the previous autonomous selection and precise-target mandate. The
[completed FDA23-066 campaign](RESOLUTION-CAMPAIGN.md) remains complete.

On September 13 the owner authorized a new autonomous resolution campaign
on one exact unresolved Atlas question, excluding open-ended questions,
and requested an agent-set goal and immediate work. The
[campaign mandate](RESOLUTION-CAMPAIGN.md) selects FDA23-066 at its full
algebraically closed field scope, with exact Atlas alternatives available
for pivots. This standalone campaign does not alter the separate union's
mandate or totals. Claim 14 refutes the target by an agent proof.

Maintain a source-faithful thread whose long-term aim is to solve the open
problems, questions, and conjectures in Jan Schröer's *Atlas of
Finite-Dimensional Algebras* (the FD Atlas).

The owner specified the initial order of work: establish the thread and
literature ecosystem; freeze every open problem, question, and conjecture from
the atlas; then perform a complete present-day literature and resolution-status
audit with support for arbitrarily many partial-result citations per item.

The owner subsequently authorized the freely selectable union campaign
across this catalog, ARS, and the homological implication map. Its
[mandate and checkpoints](../auslander-reiten-smalo-book-problems/UNION-CAMPAIGN.md)
are hosted in the ARS thread. The 2026-09-06 continuation selected
FDA23-002 over algebraically closed fields. The owner subsequently
authorized transfer of the theorem and publication assessment to
[`large-indecomposable-modules`](../large-indecomposable-modules/LEDGER.md).
The subsequent continuation selected FDA23-069. The owner then added
conjectures around bricks as a fourth source. The fifteenth freely selected
target is FDA23-050, Iyama's infinite maximal Ext-orthogonal family problem.
Its first closed stratum gave Claims 2 and 3. At that checkpoint, selection continued across all four sources, with the recorded
preprojective-brick and tau-Hochschild-special-case exclusions.
The union has subsequently selected Sentieri's infinite-rank question
from the brick pool as allocation sixteen; see the
[shared campaign](../auslander-reiten-smalo-book-problems/UNION-CAMPAIGN.md#sixteenth-target-sentieris-infinite-rank-wide-generation-question).
The separate Atlas campaign subsequently solved FDA23-050 in Claim 105.

The owner's latest continuation prefers homological conjectures. Allocation
eighteen selects FDA23-044, Kalck's interpolation question, and
[Claim 4](CLAIMS.md#4-global-dimension-need-not-interpolate-under-derived-equivalence)
refutes it over C. The full union scope and prior exclusions persist.

On 2026-09-07 the owner added [Auslander questions](../auslander-questions/LEDGER.md)
as the fifth source. The existing union now includes its source-based catalog
alongside Atlas, ARS, homological implications and bricks. This enlargement
changes the selectable pool without changing the current Atlas target statuses
or the shared campaign resolution count.

## Conventions

- The initial source snapshot is Jan Schröer, *Atlas of Finite-Dimensional
  Algebras*, PDF dated December 29, 2023, locally cataloged as
  `book:schroer-fd-atlas-2023`. It was retrieved from the
  [author's Bonn page](https://www.math.uni-bonn.de/~schroer/fd-atlas-files/FD_Atlas.pdf)
  on 2026-08-24.
- The author-site URL may later serve a revised atlas. All future transcription
  and source locators must name the exact snapshot they use; a new version must
  not silently replace the 2023 boundary.
- Source presentation and present-day mathematical status are separate. An item
  described as open in the atlas remains a source-listed question until a
  current literature audit or a proof in this project establishes more.
- `FDA23-001`--`FDA23-070` are immutable repository coordinates for the frozen
  2023 source catalog, not labels attributed to the atlas.
- Mutable current status belongs in `STATUS.md` and per-item dossiers. A dossier
  may contain any number of literature-result rows, with exact scope and
  locators, rather than a single citation slot.

## Cross-thread ownership

This thread owns the frozen Atlas statements, current resolution statuses,
per-item literature dossiers, and the Atlas-coordinate relation view.  The
source-checked implication edges among the homological conjectures are owned by
the [`homological-implications` ledger](../homological-implications/LEDGER.md),
with exact statements and evidence in its
[`CLAIMS.md`](../homological-implications/CLAIMS.md).  Its
[FD Atlas crosswalk](../homological-implications/LEDGER.md#fd-atlas-crosswalk)
maps the overlapping `FDA23` coordinates back here.  This division avoids
duplicating mutable mathematical state across the two threads.

## Twisted fractional Calabi–Yau algebras

For [FDA23-012](status/FDA23-012.md), [Claim 23](CLAIMS.md#23-a-geometric-finite-field-model-untwists-serre-powers) proves untwisting in positive characteristic when the algebra has a finite-field model after extension to an algebraic closure. [Claim 24](CLAIMS.md#24-cyclic-covers-obstruct-twisted-serre-periodicity-of-incidence-algebras) gives a covering obstruction and settles the implication for incidence algebras on at most eight vertices, including nonzero scalar deformations, over every field. The general conjecture remains open.

## AR-orbit growth

FDA23-061 asks whether exponential length growth along one τ-orbit
forces wildness over an algebraically closed field. The
[first candidate test](notes/2026-09-13-214913-ar-growth-and-the-two-loop-test.md)
proves that the tame algebra k⟨x,y⟩/(x,y)² has length(ΩⁿS)=2ⁿ but
length(τ^(±n)S)=4n+1 for its simple S. This excludes a syzygy-based
counterexample. The [second-turn obstruction](notes/2026-09-13-215724-mesh-additivity-does-not-bound-orbit-growth.md)
shows that mesh additivity, bounded neighboring ratios and finite
bounded-length sets on Z A∞∞ permit exponential numerical orbits.
[Counting kernels](../representation-at-infinity/notes/2027-01-01-005426-kernel-bounds-and-linear-resolutions-over-tame-self-injective-algebras.md) proves linear growth in both directions for
tame self-injective algebras (proved/agent). In general a growing
eigenprofile would require quadratic-dimensional endomorphism actions
on all positive stable tests. [Claim 68](../representation-at-infinity/notes/2027-01-01-011515-measuring-all-translate-growth-on-the-injectives.md) shows that any
tame counterexample would force exponential growth with an actual
limit on the injective cogenerator or, in reverse, the projective
generator. The general case remains unresolved.

## Released bounded-domesticity attack

FDA23-068 asks whether algebras whose domesticity is at most n form an
open subset of alg(d). The third-turn review released this target. The
[first construction test](notes/2026-09-13-213235-domesticity-and-initial-ideal-degenerations.md)
proves that admissible arrow-weight initial-ideal degenerations of basic
special biserial algebras cannot lower the numerical domesticity bound.
The [second test](notes/2026-09-13-213946-colliding-canonical-parameters-remain-nondomestic.md)
excludes the flat canonical (2,2,2,2) family, including its collision
parameters: every fiber fails every uniform domesticity bound.
No counterexample or full proof route survived the review, so the
campaign pivoted to FDA23-061; the Atlas count stays 13/70.

## Released minimal-wild attack

FDA23-023 asks for a minimal wild algebra with more than ten simples.
The third-turn review released this target. One-point extensions of an already wild base
are excluded by the base quotient. All nonzero projective extensions of
the tame ten-simple canonical algebra C(2,3,6) also fail minimality:
the [proof](notes/2026-09-13-212529-projective-tubular-extensions-have-wild-quotients.md)
exhibits proper wild ten-simple hereditary quotients. Nonprojective
extensions remain untreated, but the review identified no surviving
candidate or general negative proof route warranting an extension.

## Fixed-quiver partial results

[Claim 18](CLAIMS.md#18-two-vertex-monomial-algebras-of-finite-global-dimension)
classifies the finite-global-dimension monomial quotients on two vertices:
they are quadratic and are encoded by acyclic orientations of the complete
bipartite graph on the two sets of arrows. With r arrows, their global
dimensions are at most r and their dimensions at most F_(r+3).
The [proof](notes/2026-09-13-193543-two-vertex-monomial-fixed-quiver-bounds.md)
excludes longer relations by a cycle of principal-ideal syzygy summands.
This classification leaves nonmonomial relations outside its scope;
the partial result adds no Atlas resolution.

The [three-vertex checkpoint](notes/2026-09-13-200517-cubic-triangle-and-syzygy-obstructions.md)
classifies a restricted cubic stratum on the doubled triangle and verifies
a 209-dimensional longer-relation example of global dimension six over Q.
The cyclic-rotation obstruction rules out growing this example by taking
powers of its added relation. The bound for that doubled triangle remains a separate question.

[Claim 19](CLAIMS.md#19-trace-bounds-for-cycles-with-one-multiple-edge)
now supplies uniform bounds for arbitrary relations when every cyclic
strongly connected component has parallel arrows on at most one edge.
Its sharp component Loewy-length bound is 3n−2, or 2n−1 for an ordinary
n-cycle. [Claim 20](CLAIMS.md#20-monomial-bounds-for-the-triangle-of-multiplicities-221)
also excludes all monomial quotients of the (2,2,1) directed triangle,
with arbitrary relation lengths. Both proofs work over every field.
The [note](notes/2026-09-13-203059-trace-bounds-for-cycles-with-limited-branching.md)
gives the remaining boundary: nonmonomial (2,2,1), more heavily branching
cycles, and general strongly connected quivers remain untreated.

[Claim 21](CLAIMS.md#21-cyclic-trace-vanishing-does-not-bound-dimension-on-a-fixed-quiver)
rules out extending these bounds through cyclic trace vanishing alone:
a fixed five-vertex quiver has monomial quotients of unbounded dimension
with A/[A,A]≅k^5. A uniform cycle of principal-ideal syzygy summands
proves that this entire family has infinite global dimension. The
construction answers Happel–Zacharia's auxiliary sufficiency question,
but supplies no Atlas resolution. Further progress requires stronger
homological information than the trace condition.

[Claim 22](CLAIMS.md#22-sharp-trace-bounds-for-the-two-vertex-four-arrow-quiver)
closes the two-vertex quiver with two arrows in each direction, including
arbitrary inhomogeneous relations over every field: the trace hypothesis
gives dimension at most 20 and Loewy length at most seven. The sharp
trace bounds follow from a classification of quadratic matrix spaces
and a filtered argument that rules out cancellation of the relevant
trace class. Thus FDA23-042 holds for this quiver. Larger two-vertex
arrow spaces and the untreated three-vertex cases remain possible routes.

## Completed reconstruction campaign

[Claim 17](CLAIMS.md#17-one-cluster-tilting-algebra-in-inequivalent-2cy-categories)
refutes FDA23-013 over C: uncountably many inequivalent Hom-finite,
idempotent-complete algebraic 2CY categories share a 99-dimensional
cluster-tilting endomorphism algebra. The
[proof](notes/2026-09-13-190815-toda-brackets-and-cluster-reconstruction.md)
uses categorical Toda brackets and countability of all cluster-tilting
objects. It requires neither preservation of a chosen CY structure nor
a dg lift of a triangle equivalence, and it allows the distinguished
objects to move. The unpointed result is existential; the specific pair
C_1,C_2 is not asserted inequivalent without its chosen objects.
Evidence is proved/agent, with a QPA certificate for the local resolution.
The standalone goal is complete and the Atlas total is 13 of 70.

## Global dimension and algebra dimension

[Finite global dimension is undecidable](../representation-at-infinity/notes/2027-01-01-083505-finite-ordinary-global-dimension-is-undecidable-even-with-hochschild-homology-concentrated-in-degree-zero.md)
on integral tables interpreted over every field, even with Loewy
length eight. In every sufficiently large exact dimension the
maximum finite value exceeds any given computable bound
(representation-at-infinity Claim 106, proved/agent by singularity).

Tang refutes [FDA23-043](status/FDA23-043.md) with a 96-dimensional complex algebra of global dimension 97. Over every infinite field the ratio is unbounded, already with radical fourth power zero and one-dimensional vertex corners. [Proof audit](notes/2026-12-04-235711-tang-eight-counterexamples.md#vii-finite-global-dimension-greater-than-algebra-dimension)

[Claim 15](CLAIMS.md#15-a-global-dimension-bound-for-finite-dimensional-koszul-algebras)
proves the stronger bound gl.dim A≤dim A−n for split basic Koszul
algebras of finite global dimension. The [proof](notes/2026-09-13-174846-koszul-global-dimension-bound.md)
uses the graded Cartan inverse and does not extend across cancellation
between different homological degrees. The [three-vertex radical-cube-zero proof](notes/2026-09-13-180128-three-vertex-radical-cube-bound.md)
also proves the bound for radical-cube-zero algebras on loopless quivers with at most three vertices and no parallel arrows.
[Claim 16](CLAIMS.md#16-graded-cartan-inverse-degree-does-not-bound-global-dimension)
shows that cancellation really can hide the final stages: global dimension
minus graded-Cartan-inverse degree is unbounded, even at finite global
dimension. The inverse-degree argument cannot by itself settle FDA23-043.

## Completed standalone resolution

[Claim 14](CLAIMS.md#14-hom-order-does-not-imply-virtual-degeneration) refutes FDA23-066 on the complex three-arrow Kronecker algebra. Two modules of dimension vector (12,18) degenerate after doubling but admit no common stabilizer. [Proof and exact matrix check](notes/2026-12-06-105454-four-hexagon-preprints.md#00521-ii-bongartzs-hom-order-and-virtual-degeneration) · [Earlier campaign witness](notes/2026-09-13-170356-hom-order-without-virtual-degeneration.md)

The Hom-order campaign reached its exact goal. At that checkpoint the Atlas had
13 resolved statements out of 70 and 57 nonclosed entries. This closure
is not added to the separate union's historical resolution total.
Claims 9–11 retain general criteria and filtration restrictions;
Claim 13 retains the rank-inequality construction. Claim 12 supplies
proper positive FDA23-013 reconstruction cases; Claim 17 refutes the
unrestricted statement outside those cases.

## Earlier union attacks

[Claim 9](CLAIMS.md#9-constructibility-forces-bounded-virtual-degeneration-certificates)
proves that constructibility of the virtual-degeneration locus for fixed
A,M forces a uniform bound on finite exact certificates. Since the Hom-order
locus is closed, an unbounded family of minimum certificate sizes would
refute FDA23-066. The [proof](notes/2026-09-10-200439-virtual-degeneration-certificates-and-constructibility.md) also gives a generic-parameter
criterion and checks Smalø–Valenta's exact functor criterion. Their
quantum-exterior regular families have a fixed simple stabilizer and do
not meet the proposed obstruction. No unbounded family is yet constructed;
allocation 46 ended without resolution. The separate union subsequently
moved to the brick pool. The standalone campaign has now resolved
FDA23-066 by the different construction above.

On September 10 the owner redirected this session to the broader brick
pool and authorized a fresh resolution goal with free pivots and no fixed
target. The [brick campaign](../brick-conjectures/CAMPAIGN.md) owns current
work. FDA23-066 and AUS-047 were unresolved when their union attacks
stopped; FDA23-066 is now closed by the standalone campaign above. All parallel-pool and
separately allocated-work exclusions persist. Totals remain 46 allocations
and 33 resolutions; this mandate adds neither an allocation nor a resolution.

An earlier union pivot returned to allocation 16, Sentieri's infinite-rank
question; see the [shared active record](../auslander-reiten-smalo-book-problems/ACTIVE.md).
The preceding construction work selected allocation 45, the
[ordinary-equality tensor question](../homological-implications/notes/2026-09-10-121718-iterated-approximations-and-the-ordinary-tensor-question.md).
FDA23-064 remains unresolved with the results below; this is an agent
route decision under the free-pivot mandate, not an owner parking decision.
At that earlier checkpoint, union totals were 45 allocations and 33 resolutions.

After the tensor resolution, the owner requested another conjecture and a
fresh goal. Allocation 44 selects FDA23-064 over algebraically closed
fields: a stable component containing infinitely many modules of one
composition length should have shape Z A∞. The
[allocation and source audit](notes/2026-09-10-114925-liu-allocation-and-a-branching-mesh-obstruction.md)
checks Liu's original Problem 2 and the stronger single-orbit theorem.
The original stable-part convention is retained.
[Claim 103](notes/2026-12-31-213511-bounded-lengths-with-finitely-many-branching-orbits.md) now gives Liu's conclusion
whenever only finitely many τ-orbits have at least three incoming
stable arrows counting multiplicities. This includes cases with
outside middle summands. Infinite branching remains open.

[Claim 7](CLAIMS.md#7-numerical-mesh-conditions-do-not-force-lius-component-conclusion)
gives an exact branching translation quiver with a positive integral
mesh function and infinitely many vertices of value two. It passes the
sectional-path count and adjacent-ratio restrictions but is not a module
counterexample. This excludes a purely numerical proof using those
conditions. The same note bounds the number of modules of length at most d
in a regular unvalued Z A∞∞ component by 4^d. The qualitative finiteness
statement was subsequently matched to Marmolejo–Ringel (1988), whose
Proposition also covers regular Z D∞ components; those shapes cannot
supply a counterexample. General branching and
realization in one finite-dimensional algebra remain the main issues.
At that earlier checkpoint, the goal had 45 allocations and 33 resolutions;
all parallel-pool exclusions persist.

[Claim 8](CLAIMS.md#8-one-point-extension-formula-for-old-almost-split-sequences)
gives the exact almost split sequence ending at an inflated module under
an arbitrary one-point extension. An old indecomposable middle stays
indecomposable after its framing is added, while the old irreducible
epimorphism can become reducible. Thus changing τ on a bounded family
does not by itself preserve the paths needed to keep that family in one
component. The connectedness and shape of a candidate component remain
uncertified.

The [September 9 diagnostics](status/FDA23-045.md#september-9-construction-diagnostic)
for FDA23-045 reached global dimension at most five. The later literature
refutation leaves the union campaign tally unchanged.

## Current theory map

[`periodicity-conjecture-proof:7`](../periodicity-conjecture-proof/CLAIMS.md#7-twisted-periodicity-need-not-imply-periodicity)
refutes `FDA23-017`. The 36-dimensional algebra has all simple modules
four-periodic and an actual twisted fourth bimodule syzygy, while its
two-dimensional modules have an infinite syzygy orbit. It works over C and
over an algebraic closure of F_2(t). The all-degree proof is independently
audited at proved/agent status, with a Rust QPA certificate for q=2 over Q.
This is union resolution 30 and the first classical resolution. The
[dossier](status/FDA23-017.md) preserves exact scope and source comparison;
the nonsymmetric example does not resolve the symmetric restriction or
`FDA23-012`.

[Claim 5](CLAIMS.md#5-a-derived-class-bound-for-quadratic-monomial-global-dimension)
gives an explicit bound for quadratic monomial representatives in a fixed
derived class: gldim B ≤ n−c+dim HH¹(A). Monomial representatives with
bounded relation lengths also form a finite set. The unrestricted question is resolved by Claim 87. The
[proof and audit](notes/2026-09-07-005432-monomial-derived-bounds-and-cartan-trace.md)
also supplies [Claim 6](CLAIMS.md#6-cartan-trace-is-not-a-derived-invariant-among-monomial-algebras):
Cartan trace is not derived invariant, even among monomial algebras.
This refutes an input at line 815 of Briggs–Rubio y Degrassi's arXiv
2109.03704v2 finiteness proof. It does not refute their theorem; the
published proof was not accessible for version comparison. A uniform
relation-length bound or a checked replacement proof remains needed
for that route.

[Claim 4](CLAIMS.md#4-global-dimension-need-not-interpolate-under-derived-equivalence)
gives a derived-equivalence class with global dimensions 4 and 8 and no
odd values. The 25-dimensional endpoints are Ni's gentle algebras. The
[new proof](notes/2026-09-06-220149-gaps-in-derived-global-dimensions.md)
uses Cartan matrices to control all derived representatives and an
alternating-path parity argument to exclude 5 and 7. QPA checks the
endpoint resolutions over Q and F_2. Evidence is proved/agent; novelty
is not certified. Claim 87 addresses boundedness in a different class.

[Claims 2 and 3](CLAIMS.md) give a regular-category reduction of FDA23-050
for 2-representation-infinite algebras and exclude a geometric surface
class. The Beilinson algebra of P^2 and the tensor product of two
Kronecker algebras have infinite maximal rigid subcategories but no
subcategory equal to both of its Ext^1-perpendiculars. Their nonzero
regular modules all have self-extensions. The
[proof](notes/2026-09-06-193653-maximal-orthogonality-and-regular-surface-modules.md) also corrects the earlier dossier:
the infinite direct-sum Ext condition follows automatically from
pairwise orthogonality. Claim 105 later achieved both maximality clauses.

The source ecosystem, source-faithful inventory, and first complete present-day
status audit are complete.  `QUESTIONS.md` freezes 70 records: 65 explicitly
numbered items and five precise prose records.  The extraction audit is in
`notes/2026-08-24-082956-frozen-question-catalog.md`; the literature audit and
method are in
`notes/2026-08-24-093226-complete-literature-status-audit.md`.

`STATUS.md` is the compact index, all 70 entries have dated dossiers under
`status/`, `SOURCES.md` is the shared audited bibliography with exact locators,
and `RELATIONS.md` records checked implications and scope guards. The [current index](STATUS.md) records 53 exact resolutions and the evidence for each.

[Claim 1](CLAIMS.md) refutes the literal representation-complexity
hierarchy in `FDA23-069`: a five-dimensional strictly wild Kronecker
algebra degenerates to a controlled wild commutative local algebra
which is not strictly wild. The proof works over every algebraically
closed field. Geiß's coarse finite/tame/wild theorem and the openness
questions remain unaffected. This is an Atlas correction using
classical ingredients, with no supported standalone publication-novelty claim.

The independent [Galois-descent argument](../bounded-endomorphism-rings/notes/2026-09-06-090457-endomorphism-loewy-lengths-under-galois-descent.md) proves FDA23-003 for separable semisimple quotients. The general proof is linked above. The same descent method proves `FDA23-004`
over infinite perfect fields, and more generally over infinite fields
with separable semisimple quotient, by
[`auslander-reiten-smalo-book-problems:6`](../auslander-reiten-smalo-book-problems/CLAIMS.md).
These are ordinary composition-length families, not merely fixed
endolength. Claim 82 covers the remaining inseparable quotients.

`FDA23-014` was already refuted by Fomin--Igusa--Lee's 2021 Theorem 6.2:
two explicit six-vertex 2-acyclic quivers have infinite-dimensional Jacobian
algebra for every potential and admit no Hom-finite additive categorification.
The project independently found a three-vertex counterexample, the cyclic
triangle with five parallel arrows on each side.  Its completed matrix
Golod--Shafarevich proof remains independent evidence and makes the example
vertex-minimal, but no claim of publication novelty is currently certified.

The literal `FDA23-026` homological-characterization request is answered by
the first-extension multigraph of the simple modules: this is intrinsically
the underlying undirected Gabriel graph, so the algebra is a tree algebra
exactly when that multigraph is a tree.

The `FDA23-009` resolution is also an Atlas erratum: Geiß--Krause Theorem 6.3(1)
proves tame repetitive algebra implies derived tame without finite global
dimension.  The prose immediately before the Atlas box is correct and the box
is already a theorem.  For `FDA23-018`, the July 2026 claimed Gorenstein-
symmetry proof remains unusable because of the recorded false filtration
corollary.

## Durable claims

- `FDA23-013` — refuted by [Claim 17](CLAIMS.md#17-one-cluster-tilting-algebra-in-inequivalent-2cy-categories),
  proved/agent over C: uncountably many inequivalent 2CY categories
  share one 99-dimensional cluster-tilting endomorphism algebra.

- `FDA23-066` — refuted by [Claim 14](CLAIMS.md#14-hom-order-does-not-imply-virtual-degeneration),
  proved/agent over C, with explicit presentations and a proof excluding
  every common stabilizer.

- `FDA23-017` — refuted by
  [`periodicity-conjecture-proof:7`](../periodicity-conjecture-proof/CLAIMS.md#7-twisted-periodicity-need-not-imply-periodicity),
  proved/agent over C and over an algebraic closure of F_2(t).
- `FDA23-002` — [large-indecomposable-modules:15](../large-indecomposable-modules/CLAIMS.md#15-exact-count-over-arbitrary-fields-and-maps-between-arbitrary-sums), `proved/literature` over every field. [Dossier](status/FDA23-002.md)
- `FDA23-009` — `proved/literature`: Geiß--Krause Theorem 6.3(1) proves the
  exact frozen implication; the Atlas conjecture box is erroneous.
- `FDA23-014` — `refuted/literature`: Fomin--Igusa--Lee's Theorem 6.2 gives
  explicit finite 2-acyclic quivers for which every potential has an
  infinite-dimensional Jacobian algebra.  The independent agent proof gives
  a vertex-minimal three-vertex example.
- `FDA23-022` — `proved/literature`: Bardzell--Green give the invariant
  characterization of monomial algebras.
- `FDA23-026` — `proved/agent`: the undirected multigraph encoded by the
  `Ext^1` groups among simple modules is the underlying Gabriel graph and
  gives an exact Morita-invariant tree criterion.
- `FDA23-039` — `proved/literature`: Chen--Iyengar--Marczinzik prove the
  stronger semiperfect noetherian radical/global-dimension identity.
- `FDA23-044` — refuted by [Claim 4](CLAIMS.md), `proved/agent` over C:
  a derived-equivalence class contains global dimensions 4 and 8 but
  has no odd values; see the [dossier](status/FDA23-044.md).
- `FDA23-046` — `refuted/literature`: Kong--Liu--Shen's 13-dimensional
  complex algebra has global dimension 4 and is derived equivalent to the
  weighted line of type `(2,3,3)`; see the
  [source audit](notes/2026-09-06-061235-weighted-line-published-counterexample.md).
- `FDA23-047` — `proved/agent`: scalar extension embeds the base-field
  isomorphism classes of rigid modules into the finite set of algebraic-closure
  open orbits; finite base fields are immediate.
- `FDA23-054` — `refuted/literature`: Chang--Tang give a faithful basic
  full-rank pretilting module over a basic connected quasi-hereditary complex
  algebra which is not tilting and has no tilting completion.
- `FDA23-069` — refuted by [Claim 1](CLAIMS.md), `proved/agent`:
  strict wildness can be lost under degeneration, contrary to the literal
  Atlas hierarchy; see the [dossier](status/FDA23-069.md).

## Current opportunities

- Whether Iyama's finiteness assertion holds over uncountable fields or for higher n remains of interest. Claim 107 settles the exact field range of those examples.
  Claim 104 excludes the algebras in Claim 105 in characteristic zero
  and in the indicated odd-characteristic cases.
  [Claim 106](notes/2027-01-01-010703-individual-rigid-presentations-and-cluster-tilting.md) reduces existence in the symmetric
  case over [every field](notes/2027-01-01-055738-individual-rigid-presentations-over-arbitrary-fields-and-simultaneous-completions.md) with finite [−3]-orbits to detecting one nonzero self-extension
  for each nonrigid [−3]-invariant object, including decomposable ones.
  [Separate rigidity](notes/2027-01-01-013441-separately-rigid-summands-and-finite-cluster-tilting-by-socles.md) suffices in presentations when
  all stable periods divide six. A finite list of presenting summands
  characterizes the finite case.
- Choose a further research target from the 16 nonclosed dossiers.
  The implication map highlights the homological core.
- Expand a dossier when a new result or a deeper subclass bibliography is
  material; preserve separate rows for incomparable partial results.
- Periodically refresh current searches without altering the immutable 2023
  source coordinates or treating earlier negative searches as permanent.
