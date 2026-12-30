# Index of earlier approaches to resolving counting

Date: 2026-12-27T11:02:48+09:00
Agent: Codex /root, preserving the previous ledger by its contributors
Status: Historical route index. Evidence and attribution reside in the linked notes.

This is the mathematical map from the ledger at `7af6468ef`, before the
[characteristic-zero proof](2026-12-27-104752-resolving-projective-injective-counting-in-characteristic-zero.md).
It preserves the links between earlier investigations. Claims of
openness and suggested tests in it describe that earlier state.
See the [current ledger](../LEDGER.md) and [catalog](../CLAIMS.md)
for current statements and scope. In particular the simultaneous
counterexample normalizations over ℂ now have empty hypotheses.

## Map at the earlier checkpoint

**Target.** Every contravariantly finite resolving X in mod A has as many
indecomposable relative injectives as relative projectives, namely s(A).
Contravariant finiteness already implies functorial finiteness, and a finite
relative injective cogenerator exists by the recorded agent argument.

Over ℂ an [equivalent parity test](2026-12-26-111259-a-parity-test-with-one-epimorphism.md)
uses a basic algebra with odd Cartan determinant and one short exact
sequence G→F→A/rad A. Require Ext¹(F,G), Ext²(F,G), Ext¹(M,G) and
Ext¹(F,M) to vanish. A module M with all composition multiplicities
even and dim End(M) odd would refute counting. Every failure yields
such data. The [simple approximation test](2026-12-26-110518-simple-approximations-and-deleting-core-simples.md)
also constructs the complete pair from the first two vanishings alone.
In a split family [membership of specified modules on both sides](2026-12-26-154008-openness-of-pair-membership.md)
in some such pair is open even in mixed characteristic. In particular
core membership requires simultaneous self-orthogonality in all positive
degrees after specialization to every sufficiently large characteristic.
Deleting simple core summands preserves the discrepancy.
For C=add Filt Z resolving, [iterated universal extensions](2026-12-26-170128-universal-extensions-and-length-escape.md)
by Z with minimalization terminate on every simple exactly when
C is contravariantly finite. Otherwise the nonterminal terms for
some simple have indecomposable summands of unbounded length.
Deleting [arbitrary simples in the right class](2026-12-26-124637-deletion-with-proper-exact-structure.md) preserves its
discrepancy with a smaller exact structure on the corner image. The
additional injectives are counted by one minimal left approximation.
After [one change of projective generator](2026-12-26-152328-deletion-down-to-a-single-syzygy.md),
this leaves only the endomorphism algebra of M=Ωτ_C⁻¹F, where F sums
the minimal simple precovers and translation skips relative injectives.
M generates each minimal first syzygy by an epimorphism.
Over an algebraically closed field M is the [minimal ordinary generator](2026-12-26-162325-the-minimal-ordinary-generator-of-the-syzygies.md)
up to additive closure. With [all ordinary short exact relations](2026-12-26-162320-ordinary-relations-on-first-syzygies.md)
the rank on those syzygies is |basic M|+(|T|−s(A))/2.
Over R=End_A(M)ᵒᵖ the [inverse image of C under tensor with M](2026-12-26-162548-resolving-over-the-syzygy-generator.md)
is resolving. It retains the discrepancy when contravariantly finite,
in particular when radical maps on add T vanish on tops. One new vertex
suffices to arrange this last condition with a common simple top for
the core, though the old projectives then occur in the new M.
A [subspace construction](2026-12-26-172400-subspace-descent-to-a-subquotient.md) descends to a strictly smaller
subquotient of A if some object of C generates every kernel of
a minimal simple precover but fails to generate the core.
There are also [weaker tests on tops](2026-12-26-172443-two-tests-for-subspace-descent.md).
Alternatively every split discrepancy occurs with [coincident radicals and socles](2026-12-26-172400-equal-radicals-and-socles.md)
on the two sides of the core, adding two to each count.
Over any field [restricting the common top](2026-12-26-185802-common-top-restriction.md) of the core to any
subbimodule preserves the discrepancy in a new resolving realization.
The [kernel calculation](2026-12-26-185802-kernels-of-common-top-restrictions.md) records what can be lost at a second
step. In [two Kronecker tubes](2026-12-26-185802-infinite-restrictions-in-two-kronecker-tubes.md) iteration can continue forever
without removing any original ambient projective or injective.
On the [tops of the minimal simple precovers](2026-12-26-122454-radical-maps-on-tops-of-precovers.md)
a positive discrepancy requires a radical map between indecomposable
summands acting nontrivially. Over a field a [semibrick of nonprojective
summands](2026-12-26-122454-semibricks-of-nonprojective-simple-approximations.md) gives equality.
Over an algebraically closed field a positive discrepancy forces
[nonterminating descent from some first syzygy](2026-12-26-124637-one-map-descent-for-syzygies.md)
for every choice of complementary top maps.
Taking the [first right perpendicular of a rigid object](2026-12-26-110250-rigid-perpendicular-and-boundary-matchings.md)
adds equally to both counts. Minimizing the number of noncommon
projectives and injectives gives matchings with syzygy and cosyzygy
summands. Iteration gives [disjoint infinite paths of pairwise rigid
modules](2026-12-26-122535-disjoint-paths-of-pairwise-rigid-modules.md) if the counts differ, in each half of the pair
over a field.
At a [minimum of the number of noncommon types](2026-12-26-185802-a-dichotomy-at-the-minimum-noncommon-count.md), if no such
minimum has a projective-to-injective map outside the ideal through
common objects, both boundaries have infinite resolutions or
coresolutions by the common objects and Extⁿ(T,A)=0 for n>0.

Over a field the discrepancy of a dualizing exact category with finite
projective generator is determined by its additive quotient by maps
through any fixed object. It survives [finite changes to the list of
objects](2026-12-26-115644-discrepancy-under-finite-additive-changes.md)
and passage to [all first syzygies with the projectives](2026-12-26-115644-stable-quotients-and-first-syzygies.md)
with sequences preserved by Hom(−,A). After projective deletion this
lowers the Loewy length bound on the individual modules. The new exact
category need not be resolving over the shortened algebra.
A [grade-two test](2026-12-26-185802-a-grade-two-deletion-test.md) characterizes fully faithful restriction
to a corner with ordinary resolving image. It gives an
[intrinsic boundary](2026-12-26-185802-intrinsic-boundaries-of-dualizing-categories.md) in the largest exact structure with
a finite projective generator, using categorical almost split pairs.
Over an algebraically closed field [separating top and socle](2026-12-26-122454-separation-of-top-and-socle.md)
retains the discrepancy in an extension-closed functorially finite
category over a triangular algebra with two shorter diagonal algebras.
Over ℂ [one fixed three-vertex algebra](2026-12-26-152302-a-fixed-three-vertex-localization.md)
of global dimension at most two suffices as an ambient algebra. Every
discrepancy occurs in a functorially finite open extension-closed
subcategory resolving inside a finite-dimensional universal localization.
It can miss the ambient projectives. Over the three-arrow Kronecker
quiver the same reduction uses extensions preserved by Hom from one brick.

Over an algebraically closed field every discrepancy occurs by
[restricting to projectives over a Morita-equivalent subalgebra](2026-12-26-113923-restriction-to-projectives-over-a-morita-equivalent-subalgebra.md).
Take R⊂D with D/R projective on the left, L the composite of
coinduction and restriction, and K the kernel of its counit.
Require KL to take values in projectives. The discrepancy over D is
twice the difference of the traces of L on projective and ordinary
Grothendieck groups. A [comparison with two adjoints](2026-12-26-113919-a-dense-exact-functor-with-two-adjoints.md)
gives equality if K already takes values in projectives.
The [two corner descriptions](2026-12-26-134205-two-corners-of-the-restriction-construction.md) give exact adjoints between a coresolving and a resolving category.
They identify the quotients by projective-injectives, whose respective
numbers of removed types are the two original counts.

Over a field every discrepancy also occurs with a [core Λf⊕D(fΛ)](2026-12-26-143623-a-cotorsion-triple-and-two-complementary-cores.md)
consisting of disjoint projective and injective lists for a single
idempotent f. Its complement gives another such core of opposite
discrepancy over the same algebra. The construction uses the square-zero
extension of A×B by T⊕DT, with B=End_A(T)ᵒᵖ, and also supplies a
cotorsion triple whose middle class contains both lists.

The [finite certificate theorem](2026-10-21-031616-finite-completeness-certificates.md)
encodes a complete resolving pair using finitely many module diagrams,
filtration witnesses and degree-one Ext tests (claim 29). It gives
field-extension and finite étale ascent. Combined with specialization,
Galois cycle counts and a checked Chebotarev theorem, it proves that
[PIC over all perfect fields is equivalent to PIC over finite fields](2026-10-21-032103-separable-finite-field-reduction.md)
(claim 30), also separately in each positive characteristic.
More generally the reduction applies when both A and End(T) have
separable semisimple quotients. Split specialization preserves both
counts individually; the nonsplit reduction preserves only a nonzero
defect. For split finite-field pairs, a [defining-characteristic limit of rank generating functions](2026-12-23-025819-defining-characteristic-limits-of-two-image-ranks.md)
recovers the two counts as orders of vanishing at 1 on the same
matrix spaces after two nilpotent lifts. The joint limit depends
only on the top of the core as a bimodule. Its incidence formula
alone does not compare the orders.
A [trace of adjoint incidences](2026-12-26-164012-finite-multiplicity-incidence-for-adjoints.md) gives the same two
orders already at large finite multiplicity. Each marginal minus
2 vanishes identically on setting any one simple variable to 1.
A [Witt-coordinate specialization](2026-10-21-033449-perfect-residue-finite-ring-reduction.md)
now also reduces PIC over Artin bases with perfect residue fields,
including mixed characteristic, to PIC over finite rings. For a local
base of residue characteristic p, the finite-ring witness retains the
algebra's characteristic p^n. Finite-field and finite-ring counting
itself, and the imperfect-residue case, remain unresolved.

Resolving PIC also holds when C has the
[Jordan–Hölder property](2026-10-21-035159-jordan-holder-counting-and-minimum-quotients.md)
for its inherited exact structure, without any finite homological
dimension assumption (claim 31). Its exact-simple count then equals
both boundary counts. In general the exact-simple count is at least
the larger boundary count. Jordan–Hölder is not automatic. Independence
of the selected minimum projective-quotient classes is
[false even in finite Frobenius type](2026-10-21-040701-dependent-unique-minimum-quotients.md):
four uniquely determined classes span rank three inside K_0≅Z^4.
The example satisfies PIC and leaves the universal rank bound open.

Every contravariantly finite resolving C over an Artin algebra has
[ordinary resolutions of length at most ℓ−1](2026-10-21-043127-loewy-ordinary-resolution-generators.md),
where J^ℓ=0, by the finite object E=T⊕⊕ C_(A/J^s) (claim 32).
Special C-approximations transport ambient ordinary resolutions without
increasing their length. The new
[bounded exact-complex presentation](2026-10-21-043127-bounded-complex-presentation-and-full-euler-criterion.md)
therefore describes K_0(C) using one finite endomorphism algebra in
the full Artin scope. Finite projective dimension of its quotient
simples at nonprojective vertices suffices for PIC; finite syzygy type
is no longer needed. Under the ordinary bound this condition is
[equivalent to finite proper E-resolutions for every C-object](2026-10-21-045940-quotient-simples-and-uniform-proper-resolutions.md),
and objectwise finiteness already gives a uniform proper bound.
The condition remains an additional input.
Properness for Hom(E,−) need not survive transport, even in type A₃.
It does survive under the
[finite ambient closure condition](2026-10-21-043127-approximation-closed-ambient-generators.md)
T⊕C_M∈add M with End(M) of finite global dimension, which is sufficient
for PIC. Existence of such M or of a suitable selective repair is open.
Finite global dimension of End(M) alone is insufficient:
the [canonical E=T⊕C_M can have a quotient simple of infinite projective dimension](2026-10-21-043801-canonical-generator-periodic-obstruction.md),
over the morphism algebra of k[t]/(t³), over every field. Two proper
relative syzygies alternate indefinitely. The monomorphism category
itself is Frobenius and satisfies PIC.
The approximated Loewy generator succeeds for monomorphisms over the
dual numbers, but its [first layer acquires new maps modulo the core](2026-10-21-043449-relative-adr-layer-obstruction.md).
The fixed recipe is now [refuted even for C=mod A](2026-10-21-045736-fixed-adr-generator-counterexample.md):
adjoining the injectives to the ordinary ADR object can create a quotient
simple of infinite projective dimension. This does not refute PIC or
existence of a finite repair. The ambient closure condition itself needs
[only one step](2026-10-21-045736-one-step-approximation-closure-and-new-vertices.md);
the obstruction is retaining finite endomorphism global dimension.
Simultaneous existence holds when C is of finite type.
A [checked literature comparison and explicit Gabriel–Roiter obstruction](2026-10-21-052145-internal-proper-generators-and-relative-gr-obstruction.md)
show that the ambient enlargement theorems do not yet give an internal
construction. Replacing subobjects by admissible subobjects in the usual
rejection procedure can stall, even modulo the core.

The weaker [finite-pd Euler criterion](2026-10-21-045736-finite-pd-euler-defects-and-singular-simples.md)
asks for |E|−s(A) independent projective Euler vectors of quotient modules
of finite projective dimension (claim 33). It gives the one-sided bound
|T|≤s(A); with full ambient composition span it gives equality for the
pair, and its universal validity would imply PIC by opposition. In the
periodic monomorphism example, six pd≤2 defects supply the required
relations although all six quotient simples have infinite projective
dimension. Composition-factor vectors lose one of these directions.
Conversely, a fixed ordinary generator can have
[no nonzero triple defects despite finite quotient-simple dimensions](2026-10-21-045625-long-exact-relations-without-triple-defects.md).
Thus the general presentation still needs longer exact complexes;
restriction to pd≤2 defects is a separate condition.
Even unrestricted finite-pd quotient modules can [all vanish for a fixed
ordinary generator](2026-10-21-052145-perfect-euler-relations-without-finite-pd-modules.md), already for C=mod(k[t]/(t^n)).
Adjoining [all its syzygies and cosyzygies](2026-10-21-052145-ordinary-ext-annihilation-and-syzygy-window-boundary.md)
still need not supply the numerical rank. Ordinary resolution bounds
already annihilate high proper-extension products in ambient Ext, but
this does not remedy the rank defect. A perfect complex with singular
homology supplies the missing relation in the explicit n=4 example.
Finite enlargement can repair these examples; termination in general,
including relations for newly added summands, remains open.

Resolving PIC holds for [nonnegatively graded algebras whose degree-zero algebra has finite global dimension](2026-11-18-095438-positive-grading-and-hom-rank.md) over [an arbitrary field](2026-11-18-095705-graded-counting-over-arbitrary-fields.md), including nonsplit pairs. A graded Hom formula gives the upper bound, and Cartan ranks of finite cyclic covers give the lower bound. This includes all admissible homogeneous bound quivers, with no syzygy-type assumption.

Over ℂ every complete special-fiber pair [lifts through arbitrary finite free formal algebra deformations with the same counting defect](2026-11-18-105144-deformation-invariance-of-the-counting-defect.md). This allows the simple count to change. PIC on the geometric generic algebra therefore implies PIC on the special algebra, including degenerations of symmetric algebras. The comparison uses counterpart equivalences on lattices and both decomposition maps.

A [direct construction of lattice pairs](2026-12-14-132127-split-semisimple-orders-and-the-lattice-core-kernel.md)
over orders with split semisimple generic fiber computes the kernel of
the signed core map on exact Grothendieck groups. With spanning tests
and nonsingular ambient Cartan matrix this kernel has rank
(|T|−s(A))/2, while the corresponding kernel on the other side is zero.
The required complete pair on the special fiber is still missing.

The algebra and its core endomorphism algebra admit [simultaneous
deformation on a common smooth cover](2026-11-18-111240-simultaneous-deformations-of-a-minimal-counterexample.md).
If complex PIC fails, a counter-pair of minimal total basic dimension
and then maximal total simple count has both laws in open neighborhoods
of basic connected algebras with constant simple counts and persistent
defects. A deformation that splits a block or changes the simple count
on either side excludes such an extremal pair.

For every complex pair with core T, [induction to a square-zero extension
that degenerates from a matrix algebra](2026-11-18-110101-induced-cores-on-matrix-degenerations.md)
preserves both counts and gives a Wakamatsu tilting module. The
extension satisfies PIC, but the induced module [can have no complete
realization](2026-11-18-111537-torsion-obstruction-to-induced-core-goodness.md):
for a four-dimensional radical-square-zero algebra with T=DA the two
decomposition cokernels have different torsion. The obstruction persists
even when the two summand counts already agree.


Existence of a pair with at least b core summands is [Zariski open on fixed-simple algebra-law spaces](2026-11-18-104142-open-locus-of-positive-counting-defects.md). Thus a positive defect forces a dense open family of failures on every component through its point, and it suffices to establish the upper bound on a dense test set in each component. Finite witness sizes exist uniformly at fixed basic dimension, without an effective bound.

For ungraded Artin algebras, the [filtered Hom-rank bound](2026-11-18-100324-filtered-euler-tests-and-simple-obstruction.md) requires only eventual vanishing of cross-Ext over the radical-associated graded algebra for finite spanning families. With nonsingular Cartan matrix it gives equality. Two simple modules in opposite classes of a complete pair can acquire nonzero graded Ext in every degree from two onward, so the natural simple approximation and coapproximation tests need a further argument.

A [central free resolution with nonzero terms in every degree](2026-11-18-100743-central-resolutions-and-azumaya-blocks.md) in C and radical differentials forces bounded ambient injective dimension throughout V and gives PIC. The resulting classification over an Azumaya algebra on an Artin local base allows only the projectives and the full module category.

[Deleting a source](2026-11-18-101734-deleting-a-source-and-approximating-its-radical.md) splits off one exact Grothendieck generator. Approximation finiteness descends precisely when the radical of the source projective has a right approximation in the old supported subcategory. Thus one-point extension by a projective preserves PIC. Over ℂ a minimal counterexample must also have Loewy length at least four by the graded theorem.

After h source deletions, the restricted category E [contains a functorially finite subcategory containing its h-th syzygies](2026-11-18-102614-approximation-after-successive-source-deletions.md). This proves PIC for arbitrary towers of one-point extensions of locally syzygy-periodic self-injective algebras and of finite-dimensional local Hopf algebras with bijective antipode.

Resolving PIC holds whenever C has [finitely many indecomposable torsionless objects](2026-11-18-094652-torsionless-finite-resolving-categories.md), hence over every torsionless-finite Artin algebra and every finite truncated path algebra kQ/J^L. The key is that the kernel of an epimorphism from a torsionless object in C to another object of C is again torsionless in C. A [separate syzygy argument](2026-11-18-094502-syzygy-relations-and-truncated-path-algebras.md) gives an explicit wide tail for truncated path algebras when each cyclic component has period coprime to L, and a rational projective basis over Artin algebras satisfying the polynomial criterion.

Over a field, a [power of stable syzygy factoring through finitely many vector space categories](2026-12-27-082224-a-finite-semisimple-factor-of-syzygy.md) suffices for counting.
If the power has finite additive image up to summands, the
[index at −1](2026-12-27-082224-the-index-of-syzygy-and-its-adjoint.md) measures the discrepancy. Over algebraically
closed fields, [polynomial growth](2026-12-27-082224-polynomial-growth-and-bimodule-traces.md) then gives equality.
Even at exponential growth, [twisting Hochschild chains](2026-12-27-085757-two-traces-by-twisting-hochschild-chains.md)
suffices if the finite stable endomorphism algebra is split with a
nonnegative grading whose degree zero has finite global dimension.
The same trace theorem works for the subalgebra in claim 96. The
functor need not respect the grading.
Other tests for these traces use [group gradings](2026-12-27-093606-finite-sections-and-noncommuting-twists.md), [multiplicative bases](2026-12-27-093606-a-common-multiplicative-basis-and-the-two-traces.md)
or [eventual linearity of resolutions](2026-12-27-093606-eventual-linearity-of-the-two-radical-filtrations.md). A trace difference over ℂ forces
a [simple module for the tensor algebra](2026-12-27-093606-simple-tensor-algebra-actions-with-small-top-or-socle.md) with unequal numbers of
constituents in its top and socle over the base, one of them simple.
Without any finiteness of the list of syzygy types, **bounded dimensions
of the syzygies of a special precover of A/rad A suffice** over perfect
fields and more generally under the two separability hypotheses of
claim 136. The proof uses [a stable index over finite fields](2026-12-27-082224-bounded-syzygies-over-finite-fields.md)
and [specialization of boundedness](2026-12-27-082224-specializing-bounded-syzygies.md). It yields a
[test on the socle of a single object of V](2026-12-27-082224-a-large-socle-criterion.md) or dually on
the top in C.
For every choice of relative projectives a single radical map
between them gives a [test by ranks of precomposition](2026-12-27-084542-growth-inequalities-in-every-proper-structure.md).
A discrepancy requires simultaneous inequalities for one vector of
weights on the projective types, at the exponential growth rate of
a precover resolution in that exact structure.

Resolving PIC holds for every radical-square-zero Artin algebra.
The stronger [basis theorem](2026-10-21-023154-wide-syzygy-tail-basis.md)
gives rank K_0(C)=s(A) whenever every C-object eventually has a syzygy
in a wide subcategory W⊆C closed under ambient projective covers
(claim 26). The basis uses W-simples and the ambient projectives
outside W; no approximation finiteness is needed for the rank theorem.
It includes the condition that every C-object has some semisimple
syzygy, without a uniform bound, as well as the previous composition-factor
condition. The semisimple condition must include direct sums.
Existence of a suitable W is not automatic, even for a finite-type
Frobenius resolving category: [monomorphisms over the dual numbers](2026-10-21-025129-periodic-cover-obstruction-to-wide-tails.md)
give a counterexample to that reduction while satisfying PIC.
In finite syzygy type, [regular Ext controls Betti growth of the core](2026-11-18-103534-syzygy-multiplicities-and-regular-ext.md). Arbitrarily long late gaps in Extⁿ(T,A) then force T to be classical tilting. This gives PIC, for example, under finite left regular injective dimension. A failure in finite syzygy type requires bounded gaps between nonzero regular Ext groups.

Finite syzygy type still gives a [finite additive presentation](2026-10-21-025129-finite-syzygy-additive-presentation.md)
of K_0(C) (claim 27), but its exact triples need not form an exact
category. In this case three-term complexes suffice, and its relation
subgroup is described by
[Euler vectors over a finite endomorphism algebra](2026-10-21-040329-finite-syzygy-euler-relations-and-resolution-criterion.md).
The quotient-simple finite-projective-dimension condition
[can fail over the Kronecker algebra](2026-10-21-040329-kronecker-relative-resolution-obstruction.md),
even with the certificate generator and core included. One extra object
repairs that example, whereas adjoining all internal AR kernels grows
indefinitely. The general relation-lattice rank remains undetermined.
Iyama's usual radical-image enlargement
[stays inside C exactly in the submodule-closed case](2026-10-21-040916-iyama-radical-image-boundary.md),
where a complete pair's core is already classical one-cotilting.
Finite global dimension of the whole endomorphism algebra is too strong:
it can be impossible for every permitted enlargement even when the
quotient-simple condition holds.

The [universal AR-tail theorem](2026-10-21-015526-universal-functor-tails-and-finite-singularity-corners.md)
places every finitely presented functor's projective resolution terms
from degree three in add Hom_E(−,I), and dually its injective terms in
add D Hom_E(P,−). These tails give fully faithful realizations in finite
boundary-algebra singularity categories (claim 19). Their images need
not be dense, and the boundary-simple images need not be independent;
this does not yet compare the two counts.
Over Γ=End_E(P⊕I)^op, with a basic choice of generator, the
[embeddings have exact retractions](2026-10-21-023331-split-finite-corner-singularity-groups.md).
Their K_0 groups are integral direct summands of Γ's Cartan cokernels.
The whole singularity and cosingularity categories are strongly generated
by the respective boundary simples, with Γ's Loewy length bounding
the number of layers. This does not force those groups to vanish.
The [finite-corner Ext comparison](2026-10-21-021314-finite-corner-regular-ext-and-ar-errors.md)
retains regular-module Ext and confines its correction terms to finite
unmatched AR boundary sets. Their count difference is exactly |P|−|I|;
no equality of these remaining counts follows yet.
[Ordinary deletion of the other boundary vertices](2026-10-21-063112-unmatched-boundary-quotients-and-trace-corrections.md)
can lose cross-boundary Ext and introduce higher Tor at matched vertices,
even when the quotient algebras are hereditary or semisimple. The derived
corrections must therefore be retained.
The retractions are [Verdier localizations with explicit kernels](2026-10-21-025129-localization-kernels-and-one-sided-nakayama.md).
If add P⊆add I, every Hom_E(I,X) is reflexive and semi-Gorenstein-projective
over Γ=End_E(I)^op. A nonprojective injective J gives an explicit
failure of total reflexivity at Hom_E(I,ΩJ), and two projective
approximation steps end in a nonzero module killed by derived Nakayama
(claim 28). Weak Gorensteinness of Γ would force equality, but cannot
be automatic for all allowed corners: split exact categories proj B
already allow arbitrary B. The specific finite module test remains open.

The [AR attack](2026-10-20-230055-ar-boundaries-and-symmetric-counting.md)
proves resolving PIC for symmetric finite-dimensional algebras: a resolving
category with full AR theory is Frobenius with projective-injectives proj A.
More generally the implication holds over self-injective algebras when the
Nakayama equivalence preserves the resolving category (claim 17). The
standard symmetric rank-defect construction has no right AR sequence at a
specified cosyzygy, so it does not refute the AR-only question.
The general self-injective case is equivalently zero-heart for t-structures
on the stable category with contravariantly finite coaisle.
The [finite-heart theorem](2026-10-21-004417-finite-heart-and-counting-defect.md)
identifies this heart as a finite module category with exactly |T|−s(A)
simple classes. The [rigid-heart criterion](2026-10-21-021058-rigid-hearts-and-connected-nakayama-automorphisms.md)
forces it to vanish whenever Nakayama fixes every rigid module. This
proves PIC for Frobenius algebras over any field whose Nakayama
automorphism lies in the identity component after algebraic closure.
For split basic A the heart inclusion has an [exact lift to modules](2026-12-26-134205-an-exact-module-lift-of-the-finite-heart.md)
with values in C whose Nakayama images lie in V.
It yields a fully faithful bounded derived realization if the stable
core has no negative self-Hom. Adjoint existence remains open.
[Some positive power of Nakayama always preserves the entire C](2026-10-21-022920-automorphism-orbits-of-complete-pairs.md),
over any field. This does not give stability under Nakayama itself:
on a connected self-injective block, a Nakayama-invariant approximable
resolving category is [either proj A or mod A](2026-10-21-031616-nakayama-orbit-closure-criteria.md).
For a proper nontrivial C, its finite orbit's intersection and join are
approximable only at those respective extremes. A uniform filtration
bound characterizes approximation of the join; it is not automatic.
An [abstract dg example](2026-10-21-023154-finite-serre-orbits-and-strong-generation-obstruction.md)
has a finite orbit of functorially finite coaisles with nonzero finite
hearts. That example lacks the strong generation of stable module
categories; no argument using that additional feature closes the gap.
Any nonzero case has a positive even simple count and
must be unbounded on both sides. In fact, for G the sum of the ambient
simples, [every heart-simple multiplicity in H^n(G) tends to infinity](2026-10-21-013939-heart-growth-and-loewy-generation.md)
as |n|→∞, over every field; uniform Loewy generation supplies no
contradicting bound. The new ordinary resolutions also
[retain a projective-factor correction](2026-10-21-043127-ordinary-resolutions-and-stable-heart-correction.md):
already a length-one projective-cover sequence fails to be exact after
degree-zero heart cohomology if the stable core is nonzero. Every exact functor from the stable
category of a self-injective Artin algebra to a category with a bounded
t-structure is zero, ruling out a nonzero
[bounded heart realization with either adjoint](2026-10-21-005957-bounded-targets-and-heart-realizations.md).
More strongly, [thick(J) for any nonzero presilting stable object](2026-10-21-025129-core-dg-augmentation-and-approximation-obstructions.md)
is neither contra- nor covariantly finite. When J is a complete pair's
nonzero stable core, both one-sided approximations already fail at each
finite extension generator. The natural dg augmentation exists, but its
global functors and every finite core correction retain unbounded tails.
The natural
[heart-corner restriction retains all original exact projectives](2026-10-21-005957-heart-corners-retain-projectives.md)
and fails to be resolving.

The [good-mutation theorem](2026-10-21-012105-good-mutation-and-deletion-limit.md)
preserves goodness under a monomorphic minimal exchange of one core
summand (claim 24). Over a self-injective algebra, retaining the ambient
projectives lets this iterate into a strict infinite chain with constant
core count. Its union deletes the summand but loses finite extension
generation and contravariant finiteness. Parity also excludes any other
finite complete pair with that deleted core. Over a field the exchange is
a [one-simple HRS tilt](2026-10-21-012105-mutation-hearts-and-grothendieck-lattices.md).
Every finite stage and the union have the same exact K_0. For fixed
self-injective A, PIC is equivalent to finiteness of the set of basic good
Wakamatsu modules; a counterexample would generate infinitely many.
AR conflations at a fixed object survive in the union exactly when
[the finite-stage conflations eventually stabilize](2026-10-21-012535-ar-conflations-at-the-mutation-union.md).
No general stabilization or interior AR failure is established; the union
does not yet supply a counterexample to counting under AR conflations.
The [perpendicular reduction](2026-10-21-014024-perpendicular-reduction-and-mutation-growth.md)
also shows that each nonprojective core summand J would force
Gproj End_A(P⊕J)^op to fail contravariant finiteness, where P is the
basic projective generator (claim 25). The orbit has increasing
finite-stage injective dimensions and, over a field, module dimensions
tending to infinity; its stable endomorphism ring can remain fixed.
The [finite kernel test](2026-10-21-015753-finite-boundary-tests-and-perpendicular-correction.md)
identifies this missing approximation property with weak kernels in the
two-sided perpendicular category and with approximations of |P⊕J|
explicit A-module kernels. Each test is also equivalent to a
[right almost-split map at the corresponding projective boundary](2026-10-21-021726-ar-boundary-kernel-and-heart-brick.md)
of that perpendicular category. The original C's AR conflations do not
automatically give these maps. Special C/V approximations preserve the
opposite Ext obstruction; right add(P⊕J) corrections merely shift it.
No finite subset of the natural Ext constraints defines the perpendicular
intersection, even inside C.
The [two-corner construction](2026-10-21-072632-two-corner-transversal-pairs.md)
and its [relative coinduction counterpart](2026-10-21-082422-relative-coinduction-and-periodic-transport.md) supply three
finite complete pairs over End_A(T)^op when A is self-injective (claim 42).
The two enlarged cores contain all ambient injectives or all projectives,
respectively; their other intersections recover those boundary classes.
The [quotient by the common projective-injectives](2026-10-21-082422-core-quotient-adjoints-and-ar-rotation.md) now has
actual finite coreflection and reflection, and ambient AR translation
relates the enlarged pairs. The induced [functor-category restrictions](2026-10-21-082422-stable-functor-localizations-and-common-serre-kernel.md)
are Serre localizations, but their common kernel retains i−p independent
simple functors when the defect is nonzero. These functors have
[projective and injective dimension two](2026-10-21-083339-common-kernel-simples-and-admissible-derived-span.md);
their semisimple derived span has both adjoints but is killed by both
singularity invariants. The quotient adjoints also invert explicit radical
AR maps. Thus tail control does not recover those counting directions,
and deleting the span has not produced a finite complete module pair.
The additive quotient does not inherit an exact structure or a triangulated
recollement from this argument. Approximation finiteness of V∩νV and C∩ν^(-1)C remains open.
The [new left class has an exact localization](2026-10-21-075058-transversal-pair-exact-localization-and-positive-index.md)
onto proj(B/BfB), with kernel the old right class. Its Grothendieck group
splits integrally, and the quotient gives a nonnegative index on objects.
The extra projective and core types have the same unit indices; this
isolates their contribution without forcing the quotient to vanish.

The [equivalence note](2026-10-08-195746-good-wakamatsu-equivalences.md)
identifies this with |T|_A = s(A) for every **good Wakamatsu tilting module**,
equivalently with that equality for the cores of all complete hereditary
cotorsion pairs. The bridge proves that a finite module is good precisely
when its additive closure is such a core. Bounded extension generation
transfers approximation finiteness to the endomorphism-algebra side.

The [Krause–Solberg extension theorem](2026-10-21-053353-krause-solberg-large-pairs-and-finite-tests.md)
identifies the large pair with (Ind C,Ind V), where Ind denotes
filtered-colimit closure. Its core is Add T, and each large class is
generated by finite filtrations in Add of one finite module (claim 34).
The [uniform form](2026-10-21-055121-uniform-loewy-filtrations-for-large-pairs.md)
bounds the number of factors by Loewy length and requires only a
common-core complement.
The earlier agent construction of the extension and core is retained.
Finite degree-one Ext tests detect membership in these large classes.
Their Becker co/contraderived categories are equivalent to K(Add T),
whose compact K_0 has rank |T|. The
[nested comparisons](2026-10-21-053644-nested-comparisons-and-unbounded-euler-obstruction.md)
K(Proj A)→K(Add T)→K(Inj A) preserve compacts exactly under the stated
finite projective/injective dimension conditions. Their composite is
independent of the intermediate pair, but its cancellation can involve
unbounded Tor and Ext. Enlarging to all bounded-below finite complexes
kills K_0 altogether. In the self-injective case, coproduct continuity
of the lower right adjoint is already equivalent-strength to PIC on
a locally finite family of shifts of T, whose terms have filtration
length one. A weaker numerical comparison remains open;
finite C-coresolutions alone need not rationally span compact K_0.

Universally, either one-sided summand bound suffices: the good dual bimodule
over End_A(T)^op exchanges the two counts. This is an equivalence-strength
reduction, not a proof of the count. The working module name is **good
Wakamatsu tilting rank conjecture**.

At the finite derived level, [quotienting by K^b(add T)](2026-10-21-054033-derived-core-quotient-and-singularity-localizations.md)
gives a stable semiorthogonal decomposition with components
D^b(C)/K^b(add T) and D^b(V)/K^b(add T) (claim 36).
The associated singularity and cosingularity localization sequences
hold before idempotent completion. A [finite ambient algebra acts on the
quotient](2026-10-21-060823-finite-ambient-action-in-core-quotient.md),
and its two components have strong-generation bounds given by the Loewy length of A.
The ambient functors are now [explicit Verdier localizations](2026-10-21-063219-finite-kernel-localizations-and-bounded-targets.md)
whose kernels each have one bounded finite projective-complex generator.
The [degree-two attachment test](2026-10-21-064655-finite-kernel-degree-two-attachments.md)
shows that separating its killed-simple part from the lifted V-generator
by right orthogonality is equivalent to the chosen ambient generator M
lying in C. A bounded orthogonal replacement can fail even when its
endomorphism algebra has global dimension two. Taking thick closure
still leaves the Euler relation lattice undetermined. Even with ambient
global dimension three, [attachment Euler entries can vanish or be negative](2026-10-21-070234-global-dimension-three-attachment-cancellation.md),
so degree-two detection does not yield entrywise sign control.
Every exact functor from either component, or the whole core quotient,
to a category with a bounded t-structure is zero. Thus a section or either
adjoint of a component localization forces that component to vanish and
implies PIC; either adjoint to the full core quotient forces the whole
quotient to vanish. Retaining the ambient comparison in a bounded lift
upstairs already forces finite C-resolution dimension.
Even a connected, locally finite quotient with full AR/Serre theory
[need not have the earlier adjoints](2026-10-21-060823-core-quotient-adjoints-and-ar-projection-boundary.md);
its components can have unequal ranks and projection can remove an
entire AR middle term. The [finite-cohomology Euler classes in a derived
idempotent quotient](2026-10-21-063112-derived-quotient-euler-and-corner-cartan-defect.md)
have exactly the deleted corner's integral Cartan cokernel (claim 38).
They therefore retain the missing rank rather than remove it. Immediate
K_0 identities add no count bound, and the higher-K boundary can have
arbitrary free rank while PIC holds.

The [Hom-pairing theorem](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md)
proves that K_0(C) and K_0(V) are free abelian, both of rank
(s(A)+|T|)/2, for every finite complete hereditary pair over an Artin
algebra (claim 22). The Hom pairing is rationally perfect and is
integrally perfect when A and End_A(T)^op are split over the field.
Thus the universal equality rank K_0(C)=s(A), and even the universal
lower bound, are equivalent to resolving PIC. Neither is proved in
general. Both joint core maps in the earlier presentations are injective;
the integral Cartan-difference cokernel identification and counting
parity remain valid.
The [Cartan-kernel refinement](2026-10-21-013939-cartan-kernel-sequences.md)
identifies |T|−s(A) with twice the nullity of Cartan(B) when Cartan(A)
is nonsingular. The remaining right and weighted left kernels are disjoint
and perfectly paired; goodness has not been shown to exclude them.
An exact fully faithful enlargement preserving the old projectives and
injectives [cannot always make their Cartans nonsingular](2026-10-21-045736-exact-relations-obstruct-boundary-cartan-completion.md):
exact K_0 relations among the old boundary objects persist. Merely
adjoining common projective-injectives therefore cannot supply this reduction.
Over an algebraically closed field,
[K_0(C) is the group completion of the connected-component monoid](2026-10-21-021726-geometric-components-and-hom-positivity.md)
of its module varieties. Their open loci need not be connected, even
for projective categories over radical-square-zero algebras.
The [simple-approximation and derived boundaries](2026-10-21-012105-simple-approximations-and-derived-boundaries.md)
show why two immediate rank arguments fail: minimal simple-precover
classes need not span K_0(C), even in hereditary finite type, while a right
adjoint to D^b(C)→D^b(mod A) already forces finite C-resolutions of all modules.
An [invariant involution](2026-10-21-004119-equivariant-ascent-and-parity.md)
gives a fixed-point refinement modulo four over algebraically closed fields
of characteristic different from two; free actions on both boundary sets
give |T|≡s(A) modulo four.

For split basic A, [exact functorial special approximations](2026-12-12-065537-exact-approximation-functors-and-morita-type.md)
exist in both orientations, with prescribed approximations on simples.
When B=End_A(T)^op is also split, the Wakamatsu equivalence of trivial
extensions is of graded Morita type (claim 5). The exact preenvelope
functor gives a [bimodule trace formula](2026-12-12-065537-trace-pairing-of-bimodules.md)
for half the counting defect. The two traces agree on external products,
but both relevant classes can survive modulo those products even when
PIC holds.
Over ℂ the [reduced Hochschild and cyclic homology](2026-12-26-164012-reduced-hochschild-and-cyclic-comparison.md)
of A and B agree compatibly with Connes’ sequence. The omitted
degree-zero summands have dimensions exactly the two simple counts.

Over algebraically closed fields and finite fields of order greater than two,
a positive defect forces [cycles of maps](2026-12-16-013136-cycles-of-images-and-approximations.md)
on every finite list in C containing the core. Each image on the cycle
requires a new summand in its minimal C-precover. Over the finite fields
one can follow disjoint paths to unbounded dimension, even choosing
independently at each object whether to use submodules or quotients.
Over any Artin algebra, [kernels of simple quotients](2026-12-16-024251-simple-quotients-and-bounded-growth.md)
alone force outside successors. The increase in length is bounded
additively in terms of the minimal special precovers of the simples
and their kernels. Claim 74 gives necessary cone inequalities over
finite and algebraically closed fields.
For any Artin algebra, a positive defect also forces infinitely many
indecomposables X in C with Ext¹(X,M)=0 for each fixed rigid M in C,
in particular for M=A. A [finite enlargement using relative extensions](2026-12-16-065356-extensions-and-support-of-hom-relations.md)
allows a succession of such restrictions with relative tests even
when the targets have self-extensions (claim 79).
In particular infinitely many indecomposables in C must be
[images of matrices in the infinite radical](2026-12-16-093323-syzygy-images-in-the-radical-of-the-core.md)
from syzygies of simple precovers to T. They embed in sums of
rad T (claim 80). The note also bounds the length of any C-object
without core summands linearly by the length of Ext¹ from the
sum of the simple precovers.
For any H in C containing the projectives up to additive closure,
[the Hom relations persist](2026-12-16-101142-persistent-hom-relations-on-relative-syzygies.md)
on kernels of right add H-approximations in C, under every finite
enlargement there of a suitable starting list (claim 81). Such
kernels X have all nonzero classes of Ext¹(H,X) detected by pushout
along maps to H. Taking H=A also allows the matrix target to be A
after including the syzygies of T on the source side.
For H in C containing the core up to additive closure, one can
[impose detection by H and membership in the torsion class generated by H](2026-12-23-011429-torsion-and-extension-detection-on-hom-relations.md)
simultaneously over any Artin algebra (claim 82). Further relative
extension tests are available. It [suffices that H generate T](2026-12-23-021803-generation-and-the-two-hom-restrictions.md)
if one adds the kernel of the H-approximation of T to the torsion
generators and requires all maps to T to factor through add H.
Taking H=T forces Ext¹(T,X)=0.
Taking H=T⊕G with G the sum of the simple precovers leaves detection
of Ext¹(G,X) by maps X→G alone. Self-extensions of G can still intervene.
Over a finite ring one can also require
[detection of every nonzero extension by a simple](2026-12-20-055029-simple-extension-detection-on-quotients.md)
by pullback from V on lists generated by T (claim 83).
Over algebraically closed fields or finite fields of order greater
than two with both algebras split, an excess of core summands forces infinitely many
indecomposables over the counterpart algebra with socle supported on
[simples in neither counterpart class](2026-12-16-033917-simples-of-the-counterpart-pair.md),
and likewise with top so supported. Finite type for either class of
modules suffices for the upper bound.

Over ℂ every complete pair gives an [exact model of the same two-term
derived window](2026-12-14-135621-two-term-models-and-middle-core-multiplicities.md) after quotient by the disks on the core.
One almost-split map at each core summand determines a half-exact
functor measuring its multiplicity in the minimal middle object of a
module. The joint kernel on maps is nilpotent. The same two-term tests
compute which disks occur on lifting a triangle.
A [single complex of projective bimodules](2026-12-14-135837-simultaneous-projective-bimodule-resolutions.md)
gives the minimal two-sided core resolutions of the simples for A and
for right B, with transposed multiplicity tables in every degree.
On the incoming images, the difference of the two sums of diagonal
composition multiplicities must alternate strictly on both infinite
tails if the counts are unequal.

Testing short exact sequences with Hom(C,−) and Hom(−,V) gives a
[hereditary exact structure](2026-12-14-142210-hereditary-exact-structure-and-two-additive-quotients.md) with a Grothendieck basis indexed
by the indecomposables in C or V. Its stable category and the quotient
by both classes have derived equivalent finitely presented functor
categories of global dimensions at most two and three respectively.
A [pairing on all modules](2026-12-16-040926-pairing-and-exact-functor-embeddings.md)
realizes this exact category inside the finitely presented functors
over mod B, by extensions and summands of representables on Z and
dual representables on Y. Exchanging the pairs dualizes the pairing.
Its evaluations at simples give the middle multiplicities.

The [bimodule trace pairing](2026-12-12-065537-trace-pairing-of-bimodules.md)
vanishes on summands of bimodules with a [filtration on just one
side](2026-12-26-131624-two-traces-under-a-one-sided-filtration.md) by external factors whose modules on that side
belong to the corresponding resolving class.

Over ℂ the same defect is measured by
[ordinary matrix traces on the core and the injectives](2026-12-14-113207-trace-spaces-on-the-core-and-the-injectives.md).
For the exact special preenvelope E, take the functions on E(A) given
by e ↦ tr(m ↦ f(e ⊗ m)) for A-maps f:E M→M. Subtracting the dimension for M=DA
from that for M=T gives (|T|−s(A))/2.
When C_A is nonsingular the core already detects the
span over all modules. Detection by DA in this case would suffice
for complex PIC by claim 60.

For the [cokernel H of the exact preenvelope](2026-12-14-191645-two-hochschild-traces-of-approximation-cokernels.md), the dimension of H/[A,H] is the dimension of the core character space minus the rank c of the dimension vectors of the core summands. Subtract the trace of H on G₀ and add the same difference for the dual pair. The sum is (s(A)+|T|)/2−c. A universal nonpositive difference on nonsingular-Cartan bases would settle complex PIC.

With G the exact special precover kernel, a [class of maps G DA→H](2026-12-16-061331-a-trace-map-across-the-two-approximations.md) modulo commutators with the right actions gives a map from central vectors in G DA to H/[A,H]. For nonsingular C_A its rank is (|T|−s(A))/2. Every additive vector-space test exact on C or on V kills the class in the resulting commutator quotient. Separation for this class remains open.

For nonsingular C_A the same image consists of
[square-zero traces from projective presentations](2026-12-26-110414-square-zero-traces-from-projective-presentations.md).
All ordinary H-characters kill these traces. With singular Cartan
they can be nonzero even when the counts agree.

The [full character dimension minus the G₀ trace of E](2026-12-14-194529-the-full-character-space-and-an-invariant-of-a-resolving-class.md) is invariant under marked deformations and the nilpotent lifts in either orientation. Adding its value for the dual pair gives (|T|−s(A))/2, and either universal sign would suffice. For arbitrary exact functors both strict signs occur even on local graded algebras.

The [ring of splittings](2026-12-14-114848-the-ring-of-splittings-and-coherent-grothendieck-groups.md)
S=T_A(E(A))/(η(1)−1) for that preenvelope is coherent on both sides.
Its finitely generated projectives have Grothendieck group K₀(C).
The groups of finitely presented left and right modules have ranks
s(A) and |T|. Thus counting is equivalent to equality of these last
two ranks for the rings arising here.
The preenvelope can be chosen so [every finitely presented module has a cofinite projective submodule](2026-12-14-200132-cofinite-projective-submodules-on-both-sides.md) on either side. Modulo finite-dimensional modules, all short exact sequences split on both sides. The difference of the two quotient Grothendieck ranks, right minus left, can be made (|T|−s(A))/2.
[Imposing both splittings](2026-12-14-121036-two-splittings-and-the-hereditary-algebra-of-the-core.md)
gives a hereditary algebra with a projective bimodule resolution
of length one. Its projective Grothendieck group is free of rank |T|
by evaluation on lifts of the core summands.

The [exact precover functor and its left adjoint](2026-12-12-075846-adjoint-approximations-and-finite-hom-matrices.md)
both take values in C. Every finite list closes under both in one
step after including the projectives and core. On any such closed
list the ordinary Hom matrix has corank at least half the absolute
counting defect. A nonsingular list suffices without any global
dimension requirement. Existence in general is open.
Over ℂ a [bounded constructible family closed under the two functors and indecomposable images](2026-12-27-093606-finite-and-constructible-image-factorizations-of-hom.md)
would suffice by Euler integration.

For fewer core summands than simples, the [stable reflection](2026-12-20-104312-stable-reflection-and-torsionless-right-relations.md)
requires closure only under the left adjoint. Over finite split algebras
the right Hom relations persist on torsionless members of C, even when
the chosen embeddings into projectives have arbitrary cokernels.
For the same inequality, [left relations over every Artin base](2026-12-23-022100-left-relations-from-the-first-perpendicular.md)
persist on X with Ext¹(X,C)=0 and on their syzygies. On the latter
one can impose membership in the torsion class generated by ΩG,
where G is the sum of the simple precovers. These syzygies have
all maps to C factoring through projectives.
One can [use any finite family of relative projectives](2026-12-23-050229-left-hom-relations-with-relative-projectives.md)
in C containing A. Each additional type increases the exact rank by one.
For the resulting left relations over a finite ring, the simple-extension
tests can use pullback from the kernels of the relative approximations
in C (claim 87).
With the same count inequality over finite rings there are also
[right relations vanishing on the whole first perpendicular](2026-12-27-102910-right-relations-from-the-first-perpendicular.md).
Every simple inclusion into a support object avoids factoring
through C. The [extra cokernel after taking a quotient](2026-12-27-102910-bounded-extra-summands-after-a-quotient.md)
has bounded length when the submodule removed has bounded length.
Over a finite field one can [arrange torsionless support](2026-12-27-102910-right-relations-with-torsionless-support.md)
in an endomorphism algebra and
[equal socles after restriction](2026-12-27-103126-killing-the-socles-of-the-approximations.md) for each minimal
first perpendicular precover and its kernel. Starting with just
the projectives can still leave the quotient by maps through simples.
For more core summands than simples, [left relations](2026-12-20-104312-left-relations-and-minimal-preenvelopes.md)
already hold on finite lists containing the core and closed under
minimal V-preenvelopes. They satisfy a split equation on the preenvelopes
and allow successive extension tests with targets in V.
Over a finite field the [trace of inverse translates](2026-12-20-135720-hom-relations-on-images-over-a-trace-ideal.md)
of the simple precover kernels in A gives an ideal I in the radical.
The relations can be supported on images of maps between sums of IT,
retaining the preenvelope equation. These images need not belong to C.

For an [extension by a nilpotent ideal](2026-12-12-075846-lifting-over-nilpotent-ideals.md),
the pair lifts with its defect if tensoring with each power layer is
exact on C with values in V and has zero first Tor there. The
extension may be nonsplit. Over a field this includes layers built
by extensions of Y ⊗ₖ D Z with Y,Z in V.

Over ℂ a hypothetical unequal pair can be
[normalized by two such extensions](2026-12-14-110311-cartans-of-an-unequal-pair-and-a-graded-exponent.md).
With the smaller count p on the ambient side and the larger i on the
core side, the ambient Cartan can be made symmetric positive definite
with any prescribed symmetric residues modulo a fixed integer. The
graded Morita-type equivalence then gives a finite-global-dimension
generator endomorphism algebra with graded Cartan determinant
(−t)^((i−p)/2). Vanishing of this exponent remains open.
Closing both graded lists under [quotients by low degrees](2026-12-26-110638-quotients-at-a-grading-cut.md)
is possible with finitely many labels up to translation. Retaining
finite global dimension in such lists would force exponent zero.
On [images of induced projective maps](2026-12-27-093606-the-transported-quotient-on-images-of-projective-maps.md) the transported cut is the stable
left adjoint of claim 84. A [tilting complex](2026-12-27-093606-tilting-and-the-reflection-on-a-finite-list.md) brings the finite global
dimension test back to an ordinary list containing the projectives.
For a suitable initial list the [transported half-line](2026-12-26-135456-the-half-line-and-its-exceptional-simples.md)
has singularity category D_sg(C) and only two finite sets of possible
exceptional simples, one for each variance.
A [graded rank obstruction](2026-12-26-111027-rank-test-for-added-stalks.md)
excludes adding simple stalks to the regular module over periodic
trivial extensions when the base Cartan has equal left and right
kernels.
A [geometric sum in the bar differential](2026-12-26-163952-geometric-sums-for-twisted-spherical-modules.md)
and [a deformation of the pushforward](2026-12-26-163946-deforming-the-derivative-of-the-folded-construction.md)
also exclude every individual mark of the 204-dimensional folded
example from any complete hereditary core, even though each mark
is self-orthogonal in every characteristic.
An [enlarged crossed extension](2026-12-26-172400-ramification-in-deformations-of-two-marks.md) has two marks which retain
mutual self-orthogonality under arbitrary complete discrete valuation
ring deformations.
Their [periodic resolutions](2026-12-26-172400-a-periodic-resolution-of-the-two-marks.md) give a [fiber inequality](2026-12-26-172401-a-fiber-inequality-for-the-smallest-resolving-closure.md) excluding
the smallest resolving closure of either or both.
In a larger pair with either mark in the core, [positive Tor is regular](2026-12-26-184340-regularity-of-positive-tor-for-the-folded-pushforward.md)
and this [bounds all projective multiplicities](2026-12-27-082344-bounded-resolutions-for-the-ramified-marks.md), so
counting holds and the two marks cannot both occur. For individual
membership [the auxiliary cokernel](2026-12-26-185606-the-cokernel-required-on-the-auxiliary-side.md) must have a preinjective contribution
of at least four in a truncated dimension count. A different
[construction with growing multiplicities](2026-12-26-185644-growing-crossed-marks.md) works over every
field. On both versions a [two-Tor criterion](2026-12-27-082224-two-tor-groups-for-the-growing-marks.md) controls
[the high syzygies](2026-12-27-082224-syzygy-tails-for-the-growing-marks.md). Any contravariantly finite resolving
subcategory with eventual vanishing to both marks has
[only modules of finite projective dimension](2026-12-27-082224-exclusion-for-both-growing-examples.md).
A [congruence for the counterpart Cartan](2026-12-26-134205-congruences-for-the-two-cartans.md) over any coefficient field with equal left and right kernels on
the ambient side gives i≥p. For other choices satisfying the
[two vector identities and projective support conditions](2026-12-26-134205-tensoring-the-stalk-example-with-a-second-algebra.md),
the second factor must have Cartan congruent to a sum of nilpotent
blocks of size two and a nonprojective right module admitting an
infinite projective coresolution.
On this generator, [maxima over submodules of representables](2026-12-23-073215-additive-maxima-on-a-transported-generator.md)
recover strictly positive additive weights from the projectives and
the transported simples alone. The maximum map has local degree zero
there when nonprojective labels occur, leaving the sign undecided.
The [winding formula for the exponent](2026-12-14-152412-the-graded-cartan-exponent-and-a-circle-of-bar-comparisons.md) forces bounded-energy bar tensors in every sufficiently large length, in weights and corners closed by one radical letter to weight zero. This applies also to even nonzero exponents.
In limits of position averages of the corresponding eigenvectors, the
[degree of k consecutive letters](2026-12-16-044126-logarithmic-variance-of-internal-degrees.md)
has mean zero and variance O(log(1+k)).
On the open boundaries, the exponent up to alternating sign is the
[Bott index of two almost commuting matrices](2026-12-26-135456-a-bott-index-of-the-bar-boundaries.md).
The uniform approximation by conjugation does not settle the index
at the endpoint.
A nonzero exponent also requires a [periodic cyclic class with nonzero
shift](2026-12-26-122454-periodic-support-of-a-graded-cartan-exponent.md) in the associated path category, witnessed by a
cycle in the finite Cartan and inverse supports.
Such a class [returns under iteration of each positive power](2026-12-26-124637-all-power-periodicity-of-a-cartan-current.md)
and has idempotent image in every commutative monoid.
A [boundary formula via one-sided shifts](2026-12-14-162048-one-sided-shifts-and-hochschild-traces.md) shows the exponent vanishes if a lift of the shifts has semisimple right top. A lift without this condition always exists.

Over a field, Chen–Wei's Wakamatsu equivalence produces triangle-equivalent
stable categories of the symmetric trivial extensions of A and End_A(T)^op.
Thus the stable-equivalence simple-count conjecture implies resolving PIC.
A counterexample here would refute that stable conjecture among symmetric
trivial extensions. The general stable problem remains owned by
[stable-simple-rank](../../stable-simple-rank/LEDGER.md); it is distinct from
the homological Auslander–Reiten self-extension conjecture.

The [fixed-extension reduction](2026-10-20-232729-fixed-frobenius-extension-counting.md)
reduces full Artin-algebra counting to goodness ascent under one specified
rank-four Frobenius extension: tensor with
Λ_R=RQ/(paths of length two), where Q is the oriented two-cycle.
Its repetitive Grothendieck module gains a free summand of rank s(A).
Consequently, goodness of T⊗_RΛ_R would force |T|=s(A), without a
splitness assumption (claim 16). Ascent remains unproved. The earlier
[tensor-power theorem](2026-10-11-171536-tensor-power-rank-and-approximation-obstruction.md)
recovers the split-algebra count asymptotically and remains independently
valid. Natural external tensor categories can lose approximation finiteness;
a different complete pair with the required core may be necessary.
For a [pair and its counterpart](2026-12-26-131624-a-pair-and-its-counterpart-on-an-external-product.md), a lift containing the
external products on each side has at least pi+(i−p)²/2 core types.
The two inclusions can already conflict for the dual numbers.
For the fixed rank-four extension the missing pair is in finite two-periodic complexes, with core
the contractible complexes on add T. The
[finite right-class density criterion](2026-10-21-053644-finite-right-class-density-and-periodic-telescope.md)
identifies the restriction gap (claim 35): a large pair with that core
suffices if its right class consists of filtered colimits of its finite
objects, equivalently if it is generated by finite filtrations in Add
of one finite module, allowing summands. For a right class closed under
filtered colimits these are equivalent to finite completeness.
For [split square-zero extensions](2026-12-26-140452-restriction-for-square-zero-extensions.md) with Tor₁ᴬ(I,C)=0,
restriction into V gives a complete right class exactly when iteration
of I⊗_A− after minimal special V-preenvelope cokernels terminates on
the simples. The discrepancy is then unchanged. In particular the
degreewise V right class on two-periodic complexes works exactly when
C has finite exact global dimension, and dually for the degreewise C
left class.
For [nonnegative gradings over a field](2026-12-26-143623-graded-restriction-to-the-right-class.md)
the corresponding recursion uses the products in the positive ideal.
If [all but one positive layer](2026-12-26-143623-constraints-on-positive-layers.md)
send C into V, only the exceptional layer matters. In this case a
filtered split semisimple deformation requires finite exact global
dimension of C for the restriction construction to work.
Both the acyclic-cycle lift and the [degreewise lift](2026-10-21-055013-disk-generated-periodic-pair-and-shift-obstruction.md)
can fail density, at opposite dual-number endpoints, although each has
the required large core. Explicit finite stalk maps cannot factor
through the corresponding finite right-class objects. At each endpoint
the other lift succeeds. Rotation-stable intermediate pairs retain the
core, but finite density for a suitable choice remains open. The
[derived interval description](2026-10-21-060823-periodic-derived-interval-and-endpoint-rigidity.md)
classifies candidate finite coresolving classes by thick subcategories
of D_2(V). Finite completeness forces a reflective component whose
complement has finite add T-term representatives orthogonal to acyclics.
The [adaptive outer criterion](2026-10-21-080457-adaptive-outer-periodic-representability.md) makes this a necessary
and sufficient test for the specified interval class: the finitely many
outer Hom functors from simple-envelope complexes must be represented
on the component by finite add T-term complexes orthogonal to acyclics
(claim 37). It gives actual chain maps and finite special approximations;
the constructed pair's large extension is Ind of its finite right class.
The [canonical simple-envelope candidate](2026-10-21-063112-periodic-derived-converse-and-simple-envelope-candidate.md)
is the special case where these outer functors vanish. Its right class
consists of degreewise-V complexes made acyclic by Hom_A(M,−), for a
specified finite M∈C. Minimal choices select the successful opposite
extremes in the dual-number examples. The [candidate succeeds on an earlier four-cycle pair](2026-10-21-064917-four-cycle-canonical-success-and-idempotent-transport.md)
that defeated the earlier criterion: it is a proper intermediate class,
with an explicit finite filtration generator and actual large right-class
density. An exact idempotent restriction identifies it with the inverse
image of projectives. The general exact-adjoint pushout theorem gives a
reusable finite transport construction over Artin algebras (claim 39).
The [relative Tor extension](2026-10-21-070234-tor-relative-corner-transport-and-defect-preserving-enlargement.md)
needs induction to be Tor-acyclic only on the transported left class.
Its integral Grothendieck sequence proves preservation of the counting
defect. In particular every finite M∈C gives an actual complete pair over
End_A(T⊕M)^op with simple count |T|+q and core count s(A)+q, where
q=|T⊕M|−|T|. This is an auxiliary pair, not the required periodic pair.
The [transported core modulo its induced part](2026-10-21-072632-transported-core-quotient-and-second-corner.md)
is equivalent to the projectives over the deleted-corner quotient.
Its additional indecomposables are minimal special precovers of the
killed simples. Taking the core endomorphism algebra preserves that
quotient up to Morita equivalence. Repeating transport through this
second corner works exactly when induction was already exact on all
modules. The [relative Ext theorem and periodic closure](2026-10-21-082422-relative-coinduction-and-periodic-transport.md)
give the dual finite construction and transport an existing compatible
periodic lift with its required core. They do not provide the source
lift. Over a self-injective base, requiring both relative compatibilities
at the same enlarged core corner permits no new summand outside add T.
For exact corner enlargements, the [known Nakayama conditions descend](2026-10-21-070234-exact-corner-defects-and-nakayama-descent.md)
to the original pair or algebra, so those target conditions do not
supply a new reduction through that construction.
At (C,V)=(mod A,proj A), the [canonical candidate succeeds for every
self-injective Artin algebra](2026-10-21-070745-selfinjective-canonical-endpoint-and-syzygy-tensor-detection.md),
including actual large right-class density. It selects all periodic
modules on the semisimple blocks and projective periodic modules on
the other blocks. The reusable tensor theorem (claim 40) says that
Ω²((A/rad A)_A) detects contractibility of arbitrary periodic projective
complexes when its top is sincere. This hypothesis also holds for every
nonsemisimple local Artin algebra, without self-injectivity.
The [injective endpoint over an arbitrary Artin algebra](2026-10-21-073830-core-summand-periodic-lifts-with-bounded-projective-dimension.md#5-the-canonical-injective-endpoint-for-arbitrary-artin-algebras)
likewise has canonical right class inj G, with actual large class Inj G,
whenever every simple right A-module has injective dimension at least two.
A [core-summand criterion](2026-10-21-073830-core-summand-periodic-lifts-with-bounded-projective-dimension.md)
now constructs finite periodic ascent and actual large density for a
general pair when Hom_A(T_e,V) has uniformly bounded projective dimension
d over End_A(T_e)^op and, after finitely many unrestricted core-envelope
steps, the simple test module has d+2 consecutive steps through add T_e
(claim 41). The bound is tested on one finite extension generator of V.
The [minimal-core window criterion](2026-10-21-075058-minimal-core-windows-and-eventual-support.md)
removes all nonminimal choices and reduces each support to its least
projective-dimension bound; finite-type support sequences are eventually
periodic. Universal availability is nevertheless
[false for the dual four-cycle pair](2026-10-21-075058-four-cycle-canonical-failure-and-finite-support-gluing.md):
every core-envelope stage forces all projectives, while V contains
nonprojectives of infinite projective dimension. Every finite bound and
late start fails. For this pair the canonical candidate is Ψ(V), which
is not finitely complete and whose large class fails finite density.
A residual Euler class of a stalk module obstructs its finite core
representative and every finite alternation of the two available corner
reflections. Any successful reflective component with finite core
representatives must retain all Euler directions modulo the core lattice.
A [coinduced periodic pair](2026-10-21-080457-coinduced-periodic-rescue-and-large-density.md) now gives a strict intermediate
class for this same base pair, with finite completeness and actual large
density. It retains nonacyclic stalks whose Euler classes obstructed the
canonical choice, so the adaptive criterion applies beyond the old
vanishing condition. A [finite recognition theorem](2026-10-21-083339-finite-recognition-of-projective-corner-pairs.md)
now tests when a prescribed resolving class is the inverse image of a
corner's projectives. Only projectivity of the left restriction bimodule
is needed. It gives the count directly and an actual finite periodic
lift, without a general lower right-interval claim. Existence of a suitable
corner for every pair is open. Duality alone is not a universal choice rule:
a disconnected product can defeat both global canonical orientations.
Replacing the relative second kernel by an ordinary syzygy detector
would force bounded projective dimension of the whole counterpart class
and return to tilting. Existence of a suitable reflective component for
general cores remains open. Neither
[representability of the individual Hom tests nor periodic strong generation](2026-10-21-064655-periodic-tests-and-generation-obstruction.md)
is automatic: both fail even at the successful dual-number endpoint.
The [ordinary-acyclic replacement theorem](2026-10-21-082422-ordinary-acyclic-core-replacements-and-spanning.md) identifies
the kernel of ordinary-derived localization with finite core complexes
whose cycles lie in C (claim 43). Let P denote all finite core complexes
orthogonal to Ac_2(V). A successful interval class requires P^⊥=0,
and this is now proved whenever T contains the ambient projective
generator, including every self-injective base pair. Nevertheless
approximation by all of P can fail on the retained four-cycle stalk.
The unresolved step is a smaller admissible decomposition with the
required representing objects. Even when the ordinary acyclic kernel
[has both adjoints](2026-10-21-083339-admissible-ordinary-kernel-and-outer-obstruction.md),
its complement can fail the outer representability test: this occurs over
the dual numbers with a Hom-finite, classically generated quotient.
The finite criterion does not assume density of an independently prescribed
set-generated large pair.
Over connected nonsemisimple symmetric algebras, rotation stability
forces an extreme finite pair; the two base endpoints require opposite
choices.
More generally, approximation finiteness of the degreewise lift forces
classes of the original resolving category to generate G_0(A); for
proj A this requires a unimodular Cartan matrix
([integral obstruction](2026-10-20-234252-degreewise-periodic-lift-obstruction.md)).
Bounded grading-support control of the repetitive equivalence does not
alone replace ascent: finite-window Grothendieck groups can be annihilated
by enlarging the window by one slice at each end
([window obstruction](2026-10-20-235857-finite-window-grothendieck-obstruction.md)).

Goodness does ascend along
[every finite acyclic quiver](2026-10-21-002715-acyclic-quiver-goodness-ascent.md),
using monic diagrams with incoming cokernels in C (claim 23).
This construction preserves finite-module completeness, but multiplies
the count discrepancy by the number of vertices. Its nonsingular auxiliary
Cartans do not recover the rank information missing from the graded invariant.
Finite group actions also preserve complete pairs when the pair is invariant
and the group order is invertible (claim 23). They do not bridge the cyclic
gap: finite orbits of acyclic quivers remain acyclic, while
[bounded folding can lose right approximations](2026-10-21-004119-finite-orbits-and-bounded-folding.md)
already over the dual numbers. Wreath squaring would reduce a nonzero even
discrepancy to an odd one after iteration, but its required goodness remains
unproved.
Over any field, every complete hereditary pair has a finite orbit under
the whole algebra automorphism group; over an algebraically closed
field its stabilizer contains the identity component. This gives a
power preserving the pair, not invariance under a specified finite group.

The [finite approximation criterion](2026-10-21-000133-finite-hom-criterion-for-periodic-ascent.md)
constructs the missing pair under finitely many explicit Hom/Ext vanishings,
allowing a choice between folded finite C-resolutions and two-term envelope
approximations for the simples (claim 21). Minimality alone does not give
the elementary Hom vanishings: a Nakayama algebra with Kupisch series (4,3)
refutes that step, while reversing the two-term approximation proves ascent
in the same example. A
[four-cycle witness](2026-10-21-002432-fixed-pair-periodic-criterion-obstruction.md)
shows that every permitted partition and choice of data can fail for one
fixed complete pair, while another pair with the same core succeeds.
Allowing both differentials yields a necessary integer matrix equation,
but that equation is solvable for the witness and does not exclude a lift.
The [idempotent construction above](2026-10-21-064917-four-cycle-canonical-success-and-idempotent-transport.md)
now supplies a finite-dense lift for that same pair, beyond this older
fixed-pair criterion; no differential lift of the displayed Euler data
is needed.

The [converse-boundary note](2026-10-08-205240-stable-counting-converse-boundary.md)
identifies PIC with s(A)=s(B) whenever a covariantly finite coresolving
subcategory of mod A is exact-equivalent to a contravariantly finite
resolving subcategory of mod B. Wei's published partial converse gives an
equivalent formulation for triangle repetitive equivalences restricting to
such subcategories. Arbitrary stable equivalences have not been reduced to
that class. The missing step is a compatible realization, or a transfer of
nonzero stable-count defects to nonzero PIC defects.

The [outgoing-implications note](2026-10-08-200944-outgoing-implications.md)
proves, conditional on resolving PIC for A:

- Self-orthogonal U satisfies |U|≤s(A) if either res U or ^perp U is
  contravariantly finite. This gives ARC for M with Ext^{>0}(M,M⊕A)=0
  when ^perp(A⊕M) is contravariantly finite, and the corresponding
  Tachikawa II restriction on self-injective algebras. The res M branch
  is now unconditional, as described below.
- Contravariantly finite resolving X with comparable projective and
  injective classes is Frobenius. In particular, contravariant finiteness
  of ^perp A forces A to be left weakly Gorenstein, and hence satisfies
  the left Nunke assertion.
- Good Wakamatsu modules admit no proper inclusions of additive closures
  among themselves. Maximal self-orthogonality also follows against M when
  the resolving closure or left perpendicular of T⊕M is contravariantly
  finite and T⊕M is self-orthogonal.

Here res U is the smallest resolving subcategory containing U. These are
proved/agent implication theorems with explicit approximation hypotheses;
no converse, strictness or novelty claim is made.

The [Ext-detection theorem](2026-10-11-161559-resolving-closure-ext-detection.md)
proves generalized ARC unconditionally when res M is contravariantly finite:
Ext^{>r}(M,M⊕A)=0 implies pd M≤r. For a nonprojective self-orthogonal
generator T, res T is the finite T-coresolution category and is not
contravariantly finite; its syzygies exhibit unbounded finite intrinsic
injective dimensions. This does not exclude goodness through a larger C:
any such C must contain a finite extension generator G with Ext^i(T,G)
nonzero in arbitrarily high degrees, despite Ext^{>0}(G,T)=0. See claims 14–15.

The [dualizing exact-category note](2026-10-08-201702-dualizing-exact-equivalences.md)
establishes that both owner-proposed exact formulations are equivalent to
resolving PIC universally over finite-dimensional algebras over a fixed field.
A Hom-finite idempotent-complete exact category with a projective generator P
is dualizing if and only if its Morita image in mod End(P)^op is
contravariantly finite, equivalently functorially finite. Its finite injective
cogenerator then exists by the earlier construction. In particular, the
intrinsic dualizing condition recovers the needed approximation hypothesis;
Hom-finiteness alone does not.

With a progenerator and enough injectives, dualizingness is equivalently
existence of right almost-split morphisms at all indecomposable projectives;
with both finite generators the dual boundary test uses injectives (claim 8).
AR conflations alone are strictly weaker even with P and I:
over R=k[x,y]/(x²,y²), add Filt{R,R/(x)} is Frobenius with full AR theory
and P=I=R, but is not dualizing and lacks both boundary almost-split maps
at R (claim 18).

In the dualizing case, all terms from degree two onward in minimal sink
resolutions of projectives are relative injective, and dually all higher
source terms of injectives are projective (claim 19). These tails need not
terminate; they do not yet yield a finite rank comparison.
The [boundary-radical criterion](2026-10-20-232959-boundary-radical-and-defects.md)
locates infinite representation type in rad^infinity(P,I), a submodule of
the finite-length module Hom(P,I) (claim 20). The same note spells out
the exact defect equivalence between the Serre kernels of evaluation at
P and at I. Its two finite module quotients have the desired counts,
but the ambient Grothendieck group can have infinite rank, so their
equivalence does not justify subtracting ranks.

The [intrinsic-generation and symmetry note](2026-10-08-202914-intrinsic-generation-and-symmetry.md)
strengthens this characterization: dualizingness is also equivalent to uniform
finite extension generation inside the exact category. Hence approximation
finiteness is invariant under exact equivalences of resolving categories.

The [enough-injectives criterion](2026-10-08-211549-enough-injectives-and-weak-kernels.md)
strengthens the coherence characterization: with P fixed, dualizingness is
equivalent to enough injectives plus weak kernels. Weak cokernels and a
finite injective cogenerator then follow. Weak kernels approximate second
syzygies, and enough injectives let approximations descend twice to the
original modules. This also gives an equivalent exact-category PIC formulation.
Coherence alone is insufficient: finite-dimensional nilpotent k[t]-modules
form a Hom-finite abelian category which is not dualizing.
Even coherence plus P is insufficient: the
[ordinary Kronecker preprojective category](2026-10-08-211003-coherent-progenerator-kronecker.md)
has a finite exact projective generator and actual kernels and cokernels,
but is not dualizing and has no nonzero relative injectives. It is resolving
and covariantly finite, but not contravariantly finite.

The same setting yields a second central question: finiteness of pd_E I
should be equivalent to finiteness of id_E P. This is equivalent to Wakamatsu
tilting for good modules and implies ordinary Gorenstein symmetry. Counting
and dimension symmetry each imply the common Frobenius assertion that
comparable projective and injective classes coincide. This assertion is
equivalent both to good Wakamatsu generators being projective and to good
Wakamatsu projectives being generators. It already implies the restricted
ARC/Tachikawa and weak Gorenstein consequences above. No implication between
full counting and full dimension symmetry has been established.

The [bridge note](2026-10-08-212724-counting-dimension-bridges.md)
gives two partial connections. Counting for A makes every good Wakamatsu
A-module with a tilting completion tilting. The
[Frobenius reduction](2026-10-08-220048-tilting-completions-and-frobenius-reduction.md)
strengthens the universal version: the Frobenius assertion alone is equivalent
to tilting for all completable good modules, and to the pd≤1 dimension-symmetry
case. Full dimension symmetry is equivalent to the Frobenius assertion plus
existence of completions for finite-pd good modules. Covariant finiteness
of T^perp or a finite cover supplies a completion. Conversely, universal
dimension symmetry implies counting for every good module over an algebra with either
regular injective dimension finite, and makes all good modules over
Iwanaga–Gorenstein algebras tilting. The full two-way comparison remains open.

The [finite-pd subcategory theorem](2026-10-08-214618-finite-projective-dimension-subcategories.md)
gives further equivalent formulations of dimension symmetry. If pd_E I is
finite, finiteness of id_E P is equivalent to finite intrinsic finitistic
dimension, to dualizingness or weak kernels for the finite-pd subcategory
E_fin, and to E_fin=res_E I. For dualizing E it is also equivalent to
approximation finiteness of E_fin inside E. In the positive case all the
finite dimensions have the common bound pd_E I=id_E P. A counterexample
has an explicit sequence of finite-pd cosyzygies with unbounded dimensions;
E_fin retains P and I but loses weak kernels. These are equivalent-strength
reformulations of the existing conjecture, not additional independent nodes.

The same Frobenius-reduction note identifies C intersect P^{<infinity}(A)
with ^perp T intersect P^{<infinity}(A) for any resolving C with exact
injective cogenerator T; no tilting or approximation hypothesis is needed
for that identity. It also proves that C intersect S^perp remains dualizing
with generators S,T when C comes from a complete pair and S is classical
tilting in ^perp T. This transports T to a good module over End_A(S)^op.
Thus changing the complete pair with the same core cannot alter the finite-pd
subcategory or its approximation failure. More generally,
[finite-resolution rigidity](2026-10-21-080457-same-core-finite-resolution-rigidity.md) gives
hat(C)∩^perp T=C over every Artin algebra, where hat(C) denotes finite
ordinary C-resolution dimension (claim 13). A strict enlargement preserving
the core therefore requires objects of infinite C-resolution dimension;
equal finite-resolution closures force identical pairs. In claim 42 the
counterpart classes Y,Z are consequently thick under short exact sequences.
Finite homological corrections cannot produce a new realization of that core.

The [reverse-direction boundary](2026-10-08-221017-dimension-to-counting-boundary.md)
shows that this classical tilting restriction preserves both finiteness of
pd and the numerical counting defect. It cannot convert an infinite-pd
counting defect to the finite-pd case covered by dimension symmetry.
Under dimension symmetry, any counting counterexample has infinite pd and
id on both bimodule sides, and both regular injective dimensions of each
endomorphism algebra are infinite. A different defect-transfer argument
is still needed; no logical independence of the conjectures is proved.

The [classical-connections note](2026-10-08-222339-related-classical-conjectures.md)
adds a good quasi-generator formulation equivalent to dimension symmetry:
a proper add T-coresolution of A of length n forces pd_A T≤n for good T.
Its n=0 case is the common Frobenius assertion. Over an algebraically closed
field, Koenig–Liu's simple-minded-system cardinality question restricted
to symmetric trivial extensions implies resolving PIC. The completion
factor in dimension symmetry can also be phrased as silting completion,
using the existing agent theorem from homological-implications. Ordinary
Gorenstein symmetry supplies a known AR-triangle symmetry consequence;
the common Frobenius assertion supplies Tachikawa I when ^perp A is
contravariantly finite. The res(DA) branch is now unconditional by claim 14.
These links do not establish a full implication between counting and symmetry.
