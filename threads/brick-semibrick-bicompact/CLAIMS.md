# Durable claims: Brick-finiteness implication network

See the [ledger](LEDGER.md) for the open implications. Here A is finite-dimensional
over a field k, n counts its simple classes and Σ(A) is the support of its two-term
silting fan. E-finiteness means integral coverage. A missing weight lies outside
Σ(A). Démonet asks whether E-finiteness implies brick-finiteness. We count modules
up to isomorphism and write [X] for the composition class of a finite module.
Endolength means length over the endomorphism ring. A generic brick is an
infinite-dimensional brick of finite endolength. Unless explicitly enlarged,
module categories and semibricks use finite-dimensional modules.

Agent proofs await owner review. Independent audits are indicated where
recorded. Dated notes use the numbering at the time of writing. Git revisions
`d36538a08`, `b1e8ae1ca` and `b4bdf4491` preserve the catalogs before the
December 12, 17 and 29 curations respectively.

**The implication is open.** Start with [the fixed-algebra equivalences](#9-the-fixed-algebra-equivalences-and-equal-class-extraction),
[the uniformity problem](#pointwise-and-uniform-tests-for-finiteness) and
[the minimum model](#strict-separation-in-a-minimum-rank-model).
The [route map](ACTIVE.md) distinguishes the available estimates from the
bounds that would suffice.

| Claims | Subject |
| --- | --- |
| 1–8 | [Fan coverage and mutation](#fan-coverage-and-mutation) |
| 9–20 | [Equivalent conditions for a fixed algebra](#equivalent-conditions-for-a-fixed-algebra) |
| 21–28 | [Stable families, growth and field dependence](#stable-families-growth-and-field-dependence) |
| 29–40 | [Semibricks, wide subcategories and self-extensions](#semibricks-wide-subcategories-and-self-extensions) |
| 41–48 | [Pointwise and uniform tests for finiteness](#pointwise-and-uniform-tests-for-finiteness) |
| 49–63 | [Positive cases and reductions of the algebra](#positive-cases-and-reductions-of-the-algebra) |
| 64–68 | [Homological restrictions on a counterexample](#homological-restrictions-on-a-counterexample) |
| 69–71 | [Torsion pairs and their intervals](#torsion-pairs-and-their-intervals) |
| 72–80 | [Torsion geometry, generic bricks and arbitrary modules](#torsion-geometry-generic-bricks-and-arbitrary-modules) |
| 81–82 | [Embeddings and matrix representations](#embeddings-and-matrix-representations) |
| 83–93 | [Numerical tests and families of presentations](#numerical-tests-and-families-of-presentations) |
| 94–99 | [Torsion pairs and asymptotic dimensions](#torsion-pairs-and-asymptotic-dimensions) |
| 100–108 | [Infinite semibricks and directed unions](#infinite-semibricks-and-directed-unions) |
| 109–123 | [Wide intervals and torsion lattices](#wide-intervals-and-torsion-lattices) |
| 124–136 | [Definable categories and large hearts](#definable-categories-and-large-hearts) |
| 137–145 | [Finite quotients and wide subcategories](#finite-quotients-and-wide-subcategories) |
| 146–149 | [Strict separation in a minimum-rank model](#strict-separation-in-a-minimum-rank-model) |
| 150–162 | [The simple target and the tilted heart](#the-simple-target-and-the-tilted-heart) |
| 163–169 | [Estimates and transfer at finite stages](#estimates-and-transfer-at-finite-stages) |
| 170–179 | [Labels and opposite extensions](#labels-and-opposite-extensions) |
| 180–189 | [Extremal weights and the single negative vertex](#extremal-weights-and-the-single-negative-vertex) |

## Fan coverage and mutation

### 1. Rank two and purely transcendental extension

Status: proved/agent. Independently audited.

Statement: Over every field an E-finite algebra with n≤2 is brick-finite. For
n=2 and x=dim Hom(P₂,P₁) between the indecomposable projectives, at most
2^(x+1)−2 indecomposable two-term presiltings have class a[P₁]−b[P₂] with a,b>0.
The reverse quadrant uses the reversed Hom. E-finiteness in any rank is
invariant under extension to k(t). In E-finite type this extension identifies
the two-term presilting and silting classes and preserves the fan.

Evidence:

- [Arbitrary-field rank-two bisection, purely transcendental rigidity, and bilateral wall-bending obstructions](notes/2026-11-22-090115-arbitrary-field-rank-two-bisection-and-bilateral-wall-bending.md)
- [Proof audit of the arbitrary-field equivalences and the rank-three reductions](notes/2026-11-22-091644-audit-of-the-arbitrary-field-equivalences-and-rank-three-reductions.md)
- [Démonet's conjecture in rank two by bisection of generic extensions](notes/2026-11-10-232840-demonet-rank-two-by-bisection-of-generic-extensions.md)
- [Independent audit of the rank-two bisection proof](notes/2026-11-10-234323-independent-audit-of-rank-two-bisection.md)

Dependencies: Claim 2

### 2. Bisection of rigid extensions

Status: proved/agent. Independently audited.

Statement: Over algebraically closed k let E,L be two-term presilting complexes
with Hom(E,L[1])=0 in the homotopy category and e=dim Hom(L,E[1]). Suppose every
Lᵇ admits a rigid extension by Eᵃ for every a,b≥0, as happens in E-finite type.
The rigid middle term is unique up to isomorphism for each pair (a,b). Together
they use at most 2^e−1 indecomposable types beyond the summands of E,L. For e>0
the rigid extension Z of L by E gives pairs (E,Z),(Z,L) satisfying the same
hypotheses with reverse dimensions at most e−1.

Evidence:

- [Démonet's conjecture in rank two by bisection of generic extensions](notes/2026-11-10-232840-demonet-rank-two-by-bisection-of-generic-extensions.md)
- [Independent audit of the rank-two bisection proof](notes/2026-11-10-234323-independent-audit-of-rank-two-bisection.md)

Dependencies: none

### 3. Local finiteness from Jasso reductions

Status: proved/agent. The accumulation and rank-three assertions were independently audited.

Statement: Over every field, if all nonzero two-term presiltings have
brick-finite Jasso reductions, Σ(A) away from zero is open and locally finite.
The missing unit directions form a compact set, empty exactly in brick-finite
type. In E-finite type every neighborhood of each missing direction then meets
infinitely many exchange walls with at least three middle summands counted with
multiplicity. The reduction hypothesis holds for E-finite A in rank three.

Evidence:

- [Two-simple torsion brick-finiteness, closed interval coverage, and E-finite instability](notes/2026-11-11-101620-two-simple-torsion-finiteness-and-closed-interval-coverage.md)
- [Finite stars and planar incidence in rank three](notes/2026-11-10-234944-rank-three-finite-stars-and-planar-incidence.md)
- [Arbitrary-field rank-two bisection, purely transcendental rigidity, and bilateral wall-bending obstructions](notes/2026-11-22-090115-arbitrary-field-rank-two-bisection-and-bilateral-wall-bending.md)
- [Proof audit of the arbitrary-field equivalences and the rank-three reductions](notes/2026-11-22-091644-audit-of-the-arbitrary-field-equivalences-and-rank-three-reductions.md)

Dependencies: Claim 1, Claim 11

### 4. Missing directions in rank three

Status: proved/agent

Statement: For E-finite A of rank three over algebraically closed k the missing
unit directions form a zero-dimensional compact set. Each has ℚ-linearly
independent coordinates and admits no nonzero semistable module. Chambers
approaching it have spherical diameter tending to zero. In every neighborhood
the projective dimension vectors of facet bricks are Zariski dense in the
projective plane over ℚ.

Evidence:

- [Zariski density of the wall dimensions near a missing weight in rank three](notes/2026-12-07-013612-zariski-density-of-wall-dimensions-at-missing-rank-three-weights.md)
- [No finite union of rational dimension planes at a missing rank-three weight](notes/2026-12-07-013612-finitely-many-rational-dimension-planes-cannot-carry-a-rank-three-end.md)
- [Rational planes and total irrationality of missing weights in rank three](notes/2026-12-07-010434-every-rational-plane-is-finitely-covered-in-rank-three.md)
- [Rational planes and zero-dimensional missing directions](notes/2026-11-10-235550-rational-planes-and-zero-dimensional-missing-directions.md)
- [E-finite descent, two-sided-socle rigidity derivations, and stability-wall coverage](notes/2026-11-11-114852-e-finite-socle-derivations-and-stability-wall-coverage.md)
- [Wall coverage and generic brick instability in rank three](notes/2026-11-11-180839-cohomological-wall-sublinearity-unconditional-rank-three-wall-coverage-and-generic-brick-instability.md)

Dependencies: Claim 3, Claim 6

### 5. Integral completeness is finite with finitely many nonconvex wall directions

Status: proved/agent

Statement: Over algebraically closed k, Démonet holds if the walls with at least
three indecomposable middle summands in their exchange triangles, counted with
multiplicity, span only finitely many hyperplanes. This includes pairwise
g-convex algebras. For n≤3, finiteness of the bricks B with Ext¹(B,B)≠0 already
implies brick-finiteness.

Evidence:

- [Pairwise g-convexity turns integral completeness into finiteness](notes/2026-09-23-183733-pairwise-g-convexity-and-integral-completeness.md)
- [Finitely many nonconvex wall directions suffice](notes/2026-09-23-184522-finitely-many-nonconvex-wall-directions.md)
- [E-tame rank-three rigidity and fixed-dimension brick families](notes/2026-09-24-045613-e-tame-rank-three-rigidity-and-brick-families.md)
- [Audit of the Mousavand–Paquette stable-family theorem](../brick-conjectures/notes/2026-09-28-111235-mousavand-paquette-e-infinite-stable-brick-audit.md)

Dependencies: none

### 6. Finite coverage of every rational plane

Status: proved/agent

Statement: For E-finite A over any field put E(g,h)=dim Hom(U_g,U_h[1]) in the
homotopy category for the two-term presiltings representing integral weights
g,h. For independent g,h at most 2^max(E(g,h),E(h,g)) chambers cover their
positive span. Every rational plane has a finite chamber cover. For any lattice
basis, A is brick-finite exactly when E(g,g+d) and E(g+d,g) are bounded
uniformly over all integral g and basis elements d.

Evidence:

- [Bilateral descent of first shifted Hom under the mediant](notes/2026-12-07-013612-bilateral-mediant-descent-covers-every-rational-plane-in-every-rank.md)
- [Bilateral E over a fixed lattice increment](notes/2026-12-07-020806-brick-finiteness-and-one-step-changes-of-a-projective-weight.md)

Dependencies: none

### 7. Mixed Hom spaces and exchange size

Status: proved/agent

Statement: Over algebraically closed k in E-finite type, form the bipartite
graph of nonzero ordinary Hom spaces from the underlying modules of shifted
simples to the unshifted simples of a two-term heart. It has maximum degree four
and no four-cycle. Every mutation has at most six distinct indecomposable middle
summands. Six is attained even in representation-finite type with dim HH₀(A)=n.

Evidence:

- [Mixed Hom graphs of two-term hearts](notes/2026-12-07-050200-mixed-hom-graphs-in-two-term-hearts.md)

Dependencies: none

### 8. Cocenters and the rank-three bound

Status: proved/agent

Statement: Over algebraically closed k the excess dim HH₀(A)−n, where
HH₀(A)=A/[A,A], cannot increase under quotients or Jasso reduction. For E-finite
A it bounds the sum of dim Ext¹(B,B) over any semibrick. In rank three every
neighborhood of a missing direction then contains infinitely many rays whose
two-point reductions have a loop and cocenter dimension at least four. Hence
Démonet holds for split rank-three algebras over every field with dim HH₀(A)≤4.

Evidence:

- [Nonrigid bricks near a rank-three missing ray and a cocenter criterion](notes/2026-11-27-015636-cocenters-of-silting-hearts-and-rank-three-demonet.md)
- [Rank-three Démonet with small cocenters on the ray reductions](notes/2026-12-07-062716-rank-three-small-cocenters-of-ray-reductions.md)
- [Rank-three Démonet at cocenter excess one](notes/2026-12-07-055745-rank-three-demonet-with-four-dimensional-cocenter.md)

Dependencies: Claim 1, Claim 3, Claim 4, Claim 5, Claim 10, Claim 16

## Equivalent conditions for a fixed algebra

### 9. The fixed-algebra equivalences and equal-class extraction

Status: proved/agent. Independently audited.

Statement: Over every field each of the following characterizes E-finiteness.

- Every semibrick is finite.
- The ordinary simples form the unique n-element semibrick.
- Every wide subcategory is functorially finite.
- Every wide inclusion induces an injection on K₀.
- Hom(X,Y)≠0 whenever [X]=[Y]≠0.
- There is no generic brick, equivalently no generic grain.

Over infinite k, finiteness of bricks of each composition class is another
equivalent condition. A pair with [X]=[Y]≠0 and Hom(X,Y)=0 yields at most n+1
mutually Hom-orthogonal bricks with minimally dependent classes, stable at a
common missing integral weight. Each is a subquotient of an input summand.

Evidence:

- [Short proofs of the brick-finiteness equivalences](notes/2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md)
- [Independent audit of the short brick-finiteness equivalence proofs](notes/2026-11-22-080054-audit-of-short-proofs-of-brick-finiteness-equivalences.md)
- [Unified proof of the brick-finiteness equivalence collapse](notes/2026-11-22-071911-unified-proof-of-the-brick-finiteness-equivalence-collapse.md)
- [Proof audit of the three-tier brick-finiteness equivalence](notes/2026-11-22-072854-audit-of-the-unified-brick-finiteness-equivalence.md)
- [Stable brick families from equal composition classes and one-way zero Hom](notes/2026-11-18-182758-stable-brick-families-from-equal-composition-classes-and-one-way-zero-hom.md)

Dependencies: Claim 12, Claim 22, Claim 29

### 10. Endolength and scalar extension

Status: proved/agent. Independently audited.

Statement: Over any field E-finiteness is equivalent to finitely many bricks of
each endolength. For E-finite A, if dᵢ are the k-dimensions of the simple
endomorphism rings, then gcd(dᵢ) divides dim End(B) and dim End(B) divides
lcm(dᵢ) for every finite brick B. E-finiteness and brick-finiteness descend
along all field extensions L/k and ascend if each simple endomorphism center
stays local after tensoring with L. Separable ascent can fail. For split
E-finite A, extension identifies bricks, semibricks, wide subcategories and
two-term presiltings and preserves the fan.

Evidence:

- [Endolength, localizations, thick subcategories and base change](notes/2026-11-22-081058-endolength-localizations-thick-subcategories-and-base-change.md)
- [Proof audit of the arbitrary-field equivalences and the rank-three reductions](notes/2026-11-22-091644-audit-of-the-arbitrary-field-equivalences-and-rank-three-reductions.md)

Dependencies: Claim 9, Claim 22

### 11. Orthogonality and descent to smaller categories

Status: proved/agent. Independently audited.

Statement: Over any field E-finiteness is equivalent to numerical disjointness
of every torsion pair (its two classes share only the zero composition class),
and to absence of two Hom-orthogonal bricks of the same class. In E-infinite
type there are arbitrarily large finite semibricks of one class stable at one
integral weight. E-finiteness is self-dual, descends along fully faithful exact
embeddings of finite module categories and to idempotent corners, and is
invariant under central radical quotients and tensoring with split local
algebras.

Evidence:

- [Equal-class orthogonal bricks, numerical disjointness, and arbitrary-field functoriality of E-finiteness](notes/2026-11-22-082412-equal-class-orthogonal-bricks-numerical-disjointness-and-functoriality.md)
- [Proof audit of the arbitrary-field equivalences and the rank-three reductions](notes/2026-11-22-091644-audit-of-the-arbitrary-field-equivalences-and-rank-three-reductions.md)

Dependencies: Claim 9, Claim 22

### 12. Brick continuity and commutative generic bricks

Status: proved/agent. The qualitative curve criterion has an independent proof.

Statement: Over algebraically closed k, infinitely many bricks of one dimension
exist exactly when there is a generic brick with commutative endomorphism ring,
equivalently one with a curve function field as endomorphism ring. The least
such dimension is the least endolength among commutative examples. A generic
brick of endolength r with endomorphism ring of dimension s² over its center
gives infinitely many bricks of dimension rs. Strict wildness is equivalent to a
generic brick with opposite endomorphism ring the free skew field on two
generators.

Evidence:

- [Commutative generic bricks and exact endolength](../brick-conjectures/notes/2026-09-10-210944-commutative-generic-bricks-and-exact-endolength.md)
- [Minimal brick families and generic summands](../brick-conjectures/notes/2026-09-10-205952-minimal-brick-families-and-generic-summands.md)
- [Matrix specializations of generic bricks](notes/2026-11-18-075148-matrix-specializations-of-generic-bricks.md)
- [Audit of the characterizations of E-finite algebras](notes/2026-11-22-135751-audit-of-e-finiteness-characterizations.md)

Dependencies: none

### 13. Infinite grains and dense chains

Status: proved/agent

Statement: Over algebraically closed k, among grains (indecomposable
pure-injectives N with Ext¹(cogen N,N)=0), existence of a generic one is
equivalent to existence of an infinite-dimensional Σ-pure-injective grain, or of
an infinite-dimensional grain without a dense chain of pp-definable subgroups.
In E-finite type every infinite-dimensional grain has k-dimension at least
dimₖ(k^ℕ).

Evidence:

- [Endofinite cogen-rigidity produces an integral missing weight](notes/2026-09-23-203811-endofinite-cogen-rigidity-produces-an-integral-missing-weight.md)
- [Scattered pp subgroups in a grain force generic extraction](notes/2026-09-23-205335-scattered-pp-subgroups-in-a-grain-force-generic-extraction.md)
- [E-tame generic grains yield bounded-dimension brick families](notes/2026-09-23-210846-e-tame-generic-grains-yield-bounded-dimension-brick-families.md)
- [Generic grains without a tameness hypothesis](notes/2026-09-24-053738-free-division-rings-produce-generic-grains.md)
- [Tame nonrigid presentation classes produce generic grains](notes/2026-09-23-214309-tame-nonrigid-presentation-classes-produce-generic-grains.md)
- [Countable pure-injectives and the grain extraction test](notes/2026-09-24-040506-countable-pure-injectives-and-the-grain-extraction-test.md)

Dependencies: Claim 9, Claim 12, brick-conjectures:5

### 14. Universal localizations

Status: proved/agent. The arbitrary-field equivalence was independently audited.

Statement: Over any field E-finiteness is equivalent to finite dimensionality of
every universal localization, even testing only single maps of finite
projectives. Over algebraically closed k in E-finite type, every such
localization at a set of maps is determined by at most n members of that set and
Morita equivalent to an E-finite Jasso reduction. Epiclasses correspond to wide
subcategories and coincide with the epiclasses of finite-dimensional ring
epimorphisms A→S with Tor₁ᴬ(S,S)=0.

Evidence:

- [Endolength, localizations, thick subcategories and base change](notes/2026-11-22-081058-endolength-localizations-thick-subcategories-and-base-change.md)
- [Proof audit of the arbitrary-field equivalences and the rank-three reductions](notes/2026-11-22-091644-audit-of-the-arbitrary-field-equivalences-and-rank-three-reductions.md)
- [E-finiteness controls two-term thick subcategories and localizations](notes/2026-09-24-074857-e-finiteness-controls-two-term-thick-subcategories-and-localizations.md)
- [Finite detection for every universal localization](notes/2026-09-23-225422-all-wide-approximation-makes-universal-localizations-finite.md)
- [Stability over division rings and presilting localization](notes/2026-11-18-082135-stability-over-division-rings-and-presilting-localization.md)

Dependencies: Claim 9, Claim 15

### 15. Height of the two-term thick subcategories

Status: proved/agent. The arbitrary-field equivalence was independently audited.

Statement: Over any field E-finiteness is equivalent to presilting generation of
every thick subcategory in the two-term projective category, with
two-out-of-three taken inside that category. Over algebraically closed k in
E-finite type, each basic presilting in such a subcategory extends there to a
basic presilting generator. Its summand count equals the dimension of the
rational span of the classes there, strictly increasing under proper inclusion.
Chains have at most n strict steps.

Evidence:

- [Endolength, localizations, thick subcategories and base change](notes/2026-11-22-081058-endolength-localizations-thick-subcategories-and-base-change.md)
- [Proof audit of the arbitrary-field equivalences and the rank-three reductions](notes/2026-11-22-091644-audit-of-the-arbitrary-field-equivalences-and-rank-three-reductions.md)
- [E-finiteness controls two-term thick subcategories and localizations](notes/2026-09-24-074857-e-finiteness-controls-two-term-thick-subcategories-and-localizations.md)

Dependencies: Claim 5

### 16. Single bricks and wall labels

Status: proved/agent. Independently audited.

Statement: Over any field E-finiteness is equivalent to bijectivity of the
Demonet–Iyama–Jasso map from indecomposable τ-rigid modules to bricks, to every
brick labeling a fan facet, to injectivity of the stability wall on bricks, and
to functorial finiteness of Filt(B) for every brick B. Over infinite k it is
also equivalent to injectivity on bricks of the set of submodule composition
classes.

Evidence:

- [The DIJ bijection and single-brick criteria](notes/2026-11-22-125001-single-brick-dij-bijection-grothendieck-cancellativity-and-algebra-operations.md)
- [Audit of the characterizations of E-finite algebras](notes/2026-11-22-135751-audit-of-e-finiteness-characterizations.md)

Dependencies: Claim 9, Claim 10, Claim 11, Claim 24

### 17. King moduli and open orbits

Status: proved/agent. Independently audited.

Statement: Over algebraically closed k, E-finiteness is equivalent separately to
every brick having open orbit in its module variety, every space of maps of two
finite projectives having a dense orbit under change of bases, and every King
semistable moduli space at fixed vector and integral weight having at most one
geometric point. Over arbitrary k the fan is the inverse image of the geometric
fan under projective base change. E-finiteness tests zero-dimensional or empty
geometric moduli at weights coming from k, for every geometric dimension vector.

Evidence:

- [King moduli, presentation spaces and representation varieties](notes/2026-11-22-125002-king-moduli-prehomogeneous-presentations-and-representation-variety-characterizations.md)
- [Audit of the characterizations of E-finite algebras](notes/2026-11-22-135751-audit-of-e-finiteness-characterizations.md)

Dependencies: Claim 9, Claim 10, Claim 11, Claim 18, Claim 22, Claim 24

### 18. Semi-invariants under direct powers

Status: proved/agent. Independently audited.

Statement: For basic A over algebraically closed k and any fixed m≥2,
E-finiteness is equivalent to injectivity in every vector d of restriction of
semi-invariants on reduced module varieties along M↦Mᵐ from dimension md to d.
In E-finite type the image consists of the sum of weight spaces of weights
divisible by m.

Evidence:

- [Doubling modules detects E-finiteness](notes/2026-11-22-122424-doubling-modules-and-toric-quotients-of-module-varieties.md)
- [Audit of the characterizations of E-finite algebras](notes/2026-11-22-135751-audit-of-e-finiteness-characterizations.md)

Dependencies: Claim 9

### 19. Open membership loci

Status: proved/agent. Independently audited.

Statement: Over algebraically closed k, E-finiteness is equivalent to openness
in each fixed-vector reduced module variety of every wide subcategory, or of
every torsion class, or of every torsion-free class. Each test suffices on
subcategories generated by a single brick at its own vector. If Filt(S) for a
finite semibrick S fails openness at a d-dimensional object, every finite
semibrick containing S extends to an infinite semibrick with all new members of
dimension at most d.

Evidence:

- [Open wide loci and bounded semibrick extraction](../brick-conjectures/notes/2026-09-29-013801-open-wide-loci-and-bounded-semibrick-extraction.md)
- [Open membership loci for wide, torsion and torsion-free subcategories](notes/2026-11-22-152632-audit-of-open-wide-torsion-and-torsion-free-loci.md)

Dependencies: Claim 9

### 20. Ring epimorphism criteria

Status: proved/agent. Independently audited. The audit supplies the PI converse.

Statement: Over any field E-finiteness is equivalent to finite dimensionality
over k of all targets of ring epimorphisms from A in each of the following
classes separately. The tests are simple Artinian, residually
finite-dimensional, semiprimary, left Noetherian, right Noetherian and semiprime
PI targets.

Evidence:

- [Endolength, localizations, thick subcategories and base change](notes/2026-11-22-081058-endolength-localizations-thick-subcategories-and-base-change.md)
- [Proof audit of the arbitrary-field equivalences and the rank-three reductions](notes/2026-11-22-091644-audit-of-the-arbitrary-field-equivalences-and-rank-three-reductions.md)
- [Ring epimorphisms, large modules and the Ziegler spectrum](notes/2026-11-22-125003-ring-epimorphism-collapse-large-modules-t-structures-and-ziegler-spectrum.md)
- [Audit of the characterizations of E-finite algebras](notes/2026-11-22-135751-audit-of-e-finiteness-characterizations.md)

Dependencies: Claim 9, Claim 10, Claim 13

## Stable families, growth and field dependence

### 21. Ordinary length in the second tau-Brauer-Thrall conjecture over finite fields

Status: refuted (agent proof)

Statement: Over every finite field the assertion that every τ-tilting infinite
algebra has infinitely many bricks of some one ordinary composition length is
false (Schroll–Treffinger, arXiv:2004.14221v3, Conjecture 2). Even an infinite
stable semibrick and a missing integral weight can coexist with finiteness in
every length.

Evidence:

- [The finite-field Kronecker counterexample to the second τ-Brauer–Thrall conjecture](notes/2026-11-18-113734-finite-field-kronecker-and-the-second-tau-brauer-thrall-conjecture.md)

Dependencies: none

### 22. Stable families at fixed endolength

Status: proved/agent. The arbitrary-field family criterion was independently audited.

Statement: For a finite-dimensional algebra A over any field k, the two-term
silting fan misses an integral g-vector if and only if one integral projective
weight has infinitely many pairwise nonisomorphic finite-dimensional stable
A-modules, equivalently infinitely many of one endolength. Over every infinite k
the modules can also have one common class in K₀(mod A). Given a missing
g=[P₀]−[P₁], one may use a weight in ℤg + ℤ[A] and common endolength
at most dimₖ P₀, even ordinary dimension at most dimₖ P₀ over infinite k.
Over an algebraically closed field, writing
g=p−q for its disjoint positive and negative parts, a common-vector family of
class b can also be chosen stable for q(b)p−p(b)q, with both coefficients
strictly positive.

Evidence:

- [Missing integral g-vectors and stable bricks over arbitrary fields](notes/2026-11-18-113801-missing-g-vectors-and-stable-bricks-over-arbitrary-fields.md)
- [Signed stability from missing projective classes and critical partitions](notes/2026-11-18-132206-signed-stability-from-missing-projective-classes-and-critical-partitions.md)
- [Audit of the field scopes](notes/2026-11-22-072854-audit-of-the-unified-brick-finiteness-equivalence.md)

Dependencies: none

### 23. Stability at the prescribed rational weight

Status: proved/agent

Statement: Over every field k a rational weight h is missing
iff its semistable category has infinitely many simple types,
iff there are infinitely many h-stable types of one endolength.
For infinite k one can take |k| types of one ordinary class.

Evidence:

- [Stable families at the prescribed missing weight](notes/2026-11-28-133104-stable-families-at-the-prescribed-missing-weight.md)
- [Bounded degrees and descent to any field](notes/2026-12-22-113255-families-at-the-specified-rational-weight-over-any-field.md)

Dependencies: none

### 24. Polynomial growth and the geometric generic test

Status: proved/agent. Independently audited.

Statement: Over any field E-finiteness is equivalent to polynomial growth in m
of the cumulative number of bricks of length ≤m, or of semibricks of total
length ≤m. For n≥2 the brick count in E-finite type is at most
2(n−1)(m+1)^(n(n−1)). Over a finite field E-infinitude gives at least
exponential growth. In bounded dimension over algebraically closed fields
Démonet is equivalent to finding a missing integral weight at each geometric
generic point of the brick-infinite components of the labelled algebra schemes.
Each such weight works throughout its component.

Evidence:

- [Generic algebras and uniform missing weights](notes/2026-11-22-100531-generic-algebras-and-uniform-missing-weights.md)
- [Audit of the characterizations of E-finite algebras](notes/2026-11-22-135751-audit-of-e-finiteness-characterizations.md)
- [Polynomial semibrick counts and stability walls, Theorem 5](notes/2026-11-22-104407-bipartite-top-module-dynkin-obstruction-corner-invariants-and-stability-wall-rigidity.md)

Dependencies: Claim 9, Claim 10, Claim 11, Claim 22, brick-conjectures:6

### 25. Presentation orbits over a fixed finite field

Status: proved/agent

Statement: Over a fixed finite field, A is E-finite exactly when there is c>0
such that for every pair of finite projectives P,Q without a common
indecomposable summand, some Aut(P)×Aut(Q) orbit contains at least a fraction
c of Hom(P,Q). In E-infinite type the largest fraction tends to zero along
positive multiples of one integral weight with disjoint projective terms.

Evidence:

- [Joint coranks on stable modules and concentration of presentation orbits over one finite field](notes/2026-12-07-043205-large-orbits-and-joint-stable-coranks-over-one-finite-field.md)

Dependencies: Claim 17

### 26. Submodule vectors and extension of scalars

Status: proved/agent

Statement: For split A, E-finiteness is equivalent to preservation of the sets
of submodule dimension vectors of all finite modules under field extension after
arbitrary scalar extension. Testing k(t)⊂k(h) with t=h²+h suffices. When k is
not algebraically closed, testing k⊂k̄ suffices, and another equivalent
condition is End(B)=k for every finite brick.

Evidence:

- [Descent of submodule dimension vectors and a quadratic function-field test](notes/2026-11-27-220125-descent-of-submodule-dimension-vectors-over-arbitrary-fields.md)

Dependencies: Claim 10, Claim 11, Claim 22

### 27. Submodule Grassmannians

Status: proved/agent

Statement: For split E-finite A every nonempty submodule Grassmannian has class
1 modulo the affine line in the Grothendieck ring of varieties. Over ℂ every
smooth nonempty one is stably rational. Over 𝔽_q each geometrically nonempty one
has point count 1 modulo qʳ over 𝔽_(qʳ) for every r≥1.

Evidence:

- [Point counts and classes of submodule Grassmannians](notes/2026-11-27-220125-point-counts-and-classes-of-submodule-grassmannians.md)

Dependencies: Claim 11, Claim 26

### 28. Brick length gaps and transfer in bounded dimension

Status: proved/agent

Statement: For basic A of dimension d over algebraically closed k, n≥2, a brick
of length greater than L≥1 implies a wall brick of length in (L,dL^(n−1)] for
integral L. There is an algorithm on d halting exactly if Démonet holds through
dimension d for basic complex algebras. On halting it bounds the first length
with infinitely many bricks for every brick-infinite basic algebra in this range
over algebraically closed fields outside finitely many output characteristics.

Evidence:

- [Polynomial gaps in brick lengths and finite tests for rank-three counterexamples](notes/2026-11-23-121006-polynomial-brick-length-gaps-and-finite-counterexample-tests.md)
- [Démonet in large characteristic and Donovan’s bound for blocks](notes/2026-11-28-204615-demonet-in-large-characteristic-and-donovans-bound-for-blocks.md)

Dependencies: brick-conjectures:6

## Semibricks, wide subcategories and self-extensions

### 29. Fixed dimensions and infinite semibricks

Status: proved/literature

Statement: Over an algebraically closed field, if a finite-dimensional algebra
has infinitely many bricks of one dimension, then it has an infinite semibrick
of bricks of that same dimension. Consequently the second brick-Brauer–Thrall
conjecture implies Enomoto's conjecture. In particular, Enomoto's conjecture
holds for every finite-dimensional biserial algebra, for every algebra whose
Auslander–Reiten quiver has a generalized standard component, and for every
strongly simply connected algebra.

Evidence:

- [Enomoto's conjecture for biserial algebras and a minimal-counterexample reduction](notes/2026-08-10-123425-enomoto-biserial-and-minimal-reduction.md)
- [Enomoto's conjecture for strongly simply connected algebras](notes/2026-08-11-134020-enomoto-strongly-simply-connected.md)

Dependencies: none

### 30. Defined Krull–Gabriel dimension and radical square zero

Status: proved/agent

Statement: Over an algebraically closed field, every brick-infinite
finite-dimensional algebra whose Krull–Gabriel dimension is defined has an
infinite semibrick of one dimension. The same conclusion holds for every
brick-infinite algebra with radical square zero.

Evidence:

- [Krull--Gabriel dimension and the generic bicompact boundary](notes/2026-08-11-134954-krull-gabriel-and-generic-bicompact-boundary.md)
- [Enomoto for all radical-square-zero algebras](notes/2026-08-11-121435-enomoto-radical-square-zero.md)

Dependencies: Claim 29

### 31. Minimal counterexamples to Enomoto

Status: proved/agent

Statement: Over algebraically closed k, if a brick-infinite algebra has only
finite semibricks, one can choose such an algebra minimal under quotients. It is
E-finite and brick-discrete, is not strictly wild, and has only finitely many
unfaithful bricks, τ-rigid bricks and bricks of projective or injective
dimension ≤1. Its Auslander–Reiten quiver has no generalized standard component.

Evidence:

- [Enomoto's conjecture for biserial algebras and a minimal-counterexample reduction](notes/2026-08-10-123425-enomoto-biserial-and-minimal-reduction.md)

Dependencies: Claim 9, Claim 29, Claim 65

### 32. Cotilting can destroy wide approximation

Status: proved/agent

Statement: Over every algebraically closed field, a representation-finite
algebra admits a faithful classical cotilting HRS heart of injective dimension
one containing a three-arrow Kronecker Serre subcategory. Thus the property that
every wide subcategory is functorially finite need not survive faithful
classical (co)tilting equivalences of (co)homological dimension one.

Evidence:

- [The all-wide-ff property does not survive an HRS tilt](notes/2026-09-08-092648-all-wide-ff-fails-under-hrs-tilt.md)
- [Classical cotilting does not preserve the all-wide-ff property](notes/2026-09-08-103557-classical-cotilting-does-not-preserve-all-wide-ff.md)

Dependencies: none

### 33. Self-injective socle reduction

Status: proved/agent

Statement: For self-injective A over algebraically closed k, passing to the
quotient by the socle of the left regular module preserves and reflects
brick-infinitude and existence of an infinite semibrick separately. In
particular, brick-infinite self-injective radical-cube-zero algebras admit
infinite semibricks.

Evidence:

- [Self-injective socle reduction for both campaign targets](notes/2026-08-11-124445-selfinjective-socle-reduction.md)

Dependencies: Claim 30

### 34. Extension configurations that force infinitely many nonrigid bricks

Status: proved/agent

Statement: Over algebraically closed k choose a finite bipartite subquiver of
the Ext¹-quiver of a semibrick, with all arrows going from one part to the
other. For any affine subgraph with null root δ there is an infinite semibrick
of nonrigid modules of class Σ δᵢ[Bᵢ], where Bᵢ are the vertex bricks, and a
generic brick with endomorphism field k(t) of endolength Σ δᵢ dim Bᵢ. Thus
cofinite ordinary rigidity forces every such bipartite graph to be a union of
Dynkin diagrams.

Evidence:

- [Ordinary rigid-brick finiteness: extension configurations and the remaining gap](../brick-conjectures/notes/2026-09-06-182809-rigid-brick-finiteness-and-extension-configurations.md)
- [Ext cycles, generic bricks and the limit of stability transport](../brick-conjectures/notes/2026-09-10-203735-ext-cycles-generic-bricks-and-stability.md)
- [Affine extension configurations and generic boundary corners](../brick-conjectures/notes/2026-09-23-013040-affine-configurations-and-generic-boundary-corners.md)

Dependencies: none

### 35. One test module for all brick self-extensions

Status: proved/agent

Statement: Over algebraically closed k, A is E-finite exactly when there is a
finite module T such that for every finite brick B and every nonzero class in
Ext¹(B,B), some map T→B pulls it back to a nonzero class in Ext¹(T,B).

Evidence:

- [A finite module detecting the self-extensions of every brick](notes/2026-11-28-040524-a-finite-module-detecting-all-brick-self-extensions.md)

Dependencies: none

### 36. Extension dimensions at a submodule of a brick

Status: proved/agent

Statement: Suppose k is algebraically closed and the simples form the unique
n-element semibrick. For 0<N<B with B a brick and Q=B/N, dim Ext¹(Q,N)−dim
End(Q)−dim End(N)+1 equals the dimension of the locus of submodules isomorphic
to N with quotient isomorphic to Q. It lies between 0 and dim Hom(N,Q), and is
zero for the radical, socle and full isotypic socle cuts. Any brick-infinite
example reduces to one with brick-finite proper quotients and corners in which
almost all bricks are faithful and their top and socle supports partition the
simple types.

Evidence:

- [Finite-size semibricks and the brick-discrete boundary](../brick-conjectures/notes/2026-09-10-212235-finite-size-semibricks-and-the-brick-discrete-boundary.md)
- [Corners and top–socle support in the finite-size question](../brick-conjectures/notes/2026-09-10-215114-corners-and-top-socle-supports.md)
- [Canonical extension fibres and semibrick uniqueness](../brick-conjectures/notes/2026-09-28-215823-canonical-extension-fibres-and-semibrick-uniqueness.md)
- [Arbitrary extension cuts and moving submodules](../brick-conjectures/notes/2026-09-29-071927-arbitrary-extension-cuts-and-moving-submodules.md)
- [Automorphism invariance and socle bypasses](notes/2026-10-25-123852-automorphism-invariance-and-socle-bypasses.md)

Dependencies: Claim 9, Claim 11

### 37. Proportional action ranks above brick-finite quotients

Status: proved/agent

Statement: If A/I is brick-finite then dim M≤c(A,I) dim N for each brick M with
0≠N⊆M and I(M/N)=0. Over algebraically closed k the constant can be chosen
uniformly for dim A≤D. If every proper quotient is brick-finite in this field
scope, every faithful brick or faithful indecomposable τ-rigid M has rank(a|M)≥c
dim M for all 0≠a∈A and contains Aᵐ and surjects onto (DA)ᵐ with m=⌊c dim M⌋,
for some c>0 depending only on D. Here DA is the field dual.

Evidence:

- [Brick-finite quotients bound brick dimensions and action ranks](../brick-conjectures/notes/2026-09-28-222528-brick-finite-quotients-bound-brick-dimensions-and-action-ranks.md)
- [Proportional action ranks for indecomposable tau-rigid modules](notes/2026-10-26-055506-proportional-action-ranks-for-indecomposable-tau-rigid-modules.md)

Dependencies: brick-conjectures:6

### 38. Maximum-weight submodules

Status: proved/agent

Statement: Over algebraically closed k take a brick B stable for an integral
weight and U maximizing that weight among its nonzero proper submodules. U and
Q=B/U are each stable for some weight. In E-finite type U is unique of its
vector, Hom(Q,U)=0 and Hom(U,B), Hom(B,Q), Ext¹(Q,U) are all one-dimensional. At
each fixed Horton–Strahler order, lengths of roots of the resulting binary
decomposition trees are bounded for fixed A.

Evidence:

- [Cutting a stable brick at its greatest proper submodule weight](notes/2026-11-27-222404-unique-extensions-at-the-greatest-proper-weight-of-a-stable-brick.md)
- [Bounded side factors in extensions at maximum-weight submodules](notes/2026-11-27-225347-bounded-leaves-and-branching-in-unique-extension-trees.md)

Dependencies: Claim 9, Claim 22

### 39. Wide subcategories on a stability wall

Status: proved/agent

Statement: For E-finite A over algebraically closed k, the number of distinct
stable factors of a brick at a relative-interior weight of a face of its
stability cone equals the ambient codimension of the face. Facets of the cone
correspond to rank-two wide subcategories containing the brick as a nonsimple
object. In rank three a sincere brick lies nonsimply in exactly two such
subcategories.

Evidence:

- [Composition factors on the faces of a brick stability wall](notes/2026-11-27-221900-factors-on-the-faces-of-a-brick-stability-wall.md)

Dependencies: none

### 40. Wide subcategories with finite brick complements

Status: proved/agent

Statement: Let A be a nonzero finite-dimensional algebra over any field, with n
simple-module classes. A wide subcategory W is functorially finite, equivalent
to mod B for a finite-dimensional algebra B, and has at most n simple objects
whenever either Hom-perpendicular of W contains only finitely many bricks. If at
most m ambient bricks lie outside W, then W is left and right finite, T(W) is
reached from mod A by at most m downward support tau-tilting mutations, and
there are at most 1+n+...+n^m such wide subcategories. For any semibrick S with
|S|>n, each of its two Hom-perpendiculars contains infinitely many bricks. If
all but finitely many bricks of A form a semibrick, then A is brick-finite.

Evidence:

- [Wide subcategories with finite brick complements](../brick-conjectures/notes/2026-09-10-221911-wide-subcategories-with-finite-brick-complements.md)

Dependencies: none

## Pointwise and uniform tests for finiteness

### 41. Accumulation of stable slopes

Status: proved/agent

Statement: Over any field fix a real functional r strictly positive on simples.
For any real θ the distinct slopes θ(M)/r(M) of slope-stable modules accumulate
at t exactly when θ−tr lies outside Σ(A). They then approach t from both sides.
For fixed rational r, finiteness of the slope count for each rational θ
characterizes E-finiteness. A uniform bound on these counts characterizes
brick-finiteness.

Evidence:

- [Stable slopes on a line through a missing weight](notes/2026-11-26-211514-bilateral-accumulation-of-stable-slopes-at-every-missing-real-weight.md)

Dependencies: Claim 6

### 42. The minimum tensor nilpotence index

Status: proved/agent

Statement: For basic A over any field let g be an integral projective weight.
Among maps of finite projective bimodules of class N Σᵢⱼ(gᵢ−gⱼ)[Aeᵢ⊗ₖeⱼA] with N
a positive integer, the least tensor nilpotence index of the cokernel over A
equals the number of semistable slopes g[X]/dimₖ X, allowing infinity. Here
g[X]=Σᵢ gᵢ dimₖ eᵢX. Finiteness for each g is E-finiteness and uniform
boundedness is brick-finiteness.

Evidence:

- [Every tensor-nilpotent presentation of a difference weight bounds the number of slopes](notes/2026-12-07-050200-tensor-nilpotence-bounds-all-slopes.md)
- [Difference weights on the enveloping algebra](notes/2026-12-07-040347-difference-weights-of-the-enveloping-algebra.md)

Dependencies: Claim 41

### 43. Quantitative equal-class Hom tests

Status: proved/agent

Statement: Over any field A is brick-finite exactly when some c>0 gives a map
X→Y of rank at least c dim X whenever [X]=[Y]≠0. Over algebraically closed k
this is also equivalent to a positive lower bound on dim End(X)/ℓ(X)² over X≠0,
where ℓ is composition length. For brick-finite A in this field scope and equal
nonzero classes there are maps X↠Bʳ↪Y with B a brick and r≥c_D ℓ(X) uniformly
for dim A≤D.

Evidence:

- [The maximum rank on pairs of equal composition class](notes/2026-12-07-033452-maximum-rank-on-equal-class-pairs.md)
- [Uniform Hom bounds characterize brick-finiteness](notes/2026-11-18-122129-uniform-hom-bounds-characterize-brick-finiteness.md)
- [Common brick multiplicities and extensions with projectives](notes/2026-11-18-124136-common-brick-multiplicities-and-extensions-with-projectives.md)

Dependencies: none

### 44. Finite-rank endomorphisms of endofinite modules

Status: proved/agent

Statement: Over any field, a finite-dimensional algebra A is E-finite exactly
when each nonzero endofinite A-module admits a nonzero endomorphism of finite
k-rank. It is brick-finite exactly when one uniform bound on that rank suffices
for every such module. For nonzero brick-finite A the optimal bound is the
largest k-dimension of a finite brick.

Evidence:

- [Finite-rank endomorphisms, stable slopes and two-vertex contours](notes/2026-11-26-233316-finite-rank-tests-stable-slopes-and-bricks-on-higher-bicycles.md)

Dependencies: none

### 45. The size of finite Hom tests

Status: proved/agent

Statement: Over algebraically closed k let u(b) be the supremum over finite
collections C of finite targets of the least dimension of a Y with Hom(M,Y)≠0
exactly when Hom(M,X)≠0 for some X in C, for every M of dimension ≤b.
E-finiteness is equivalent to u(b)<∞ for each b. Brick-finiteness is equivalent
to boundedness of u. In E-finite type nb suffices even for arbitrary collections
and over any field.

Evidence:

- [Uniform size of finite Hom tests and numerical torsion classes](notes/2026-11-27-010057-uniform-size-of-finite-hom-tests-and-the-bounded-core-obstruction.md)

Dependencies: Claim 9, Claim 12

### 46. Torsion class membership and brick Hom dimensions

Status: proved/agent

Statement: Over any field the VC dimension of membership in torsion classes
equals the supremum of finite semibrick sizes, hence n in E-finite type and
infinity otherwise. Brick-finiteness is equivalent both to finite Littlestone
dimension of membership and to finite rational rank of the matrix (dim Hom(B,C))
indexed by finite bricks. An E-finite brick-infinite algebra has an infinite
ordered sequence of bricks with nonzero Hom in exactly one direction between
distinct terms, consistently with the order.

Evidence:

- [Shattering and linear order in torsion-class membership](notes/2026-11-27-214956-shattering-and-order-in-torsion-class-membership.md)

Dependencies: Claim 9, Claim 11

### 48. Heights of missing weights over finite fields

Status: proved/agent

Statement: Fix the algebra dimension and n≥2. Démonet in this range over all
algebraically closed fields is equivalent to h=o((q/log q)^(1/(n+2))) as q
grows, uniformly over geometrically brick-infinite split basic laws over 𝔽_q.
Here h is the least sup norm of an integral weight missing after algebraic
closure, or infinity if none exists.

Evidence:

- [Arithmetic sizes of finite-field reductions](notes/2026-11-27-103813-arithmetic-sizes-of-finite-field-reductions.md)

Dependencies: Claim 9, Claim 24

## Positive cases and reductions of the algebra

### 49. Normal nilpotents preserve the fan

Status: proved/agent

Statement: For basic A over any field let z be nilpotent with Az=zA and
commuting with a complete set of primitive idempotents. A and A/(z) have
identical fans in the common projective basis, and inflation identifies stable
modules at each real weight. For split basic bound quivers the same holds for
the ideal generated by subspaces Lᵢ⊆eᵢ(rad A)eᵢ with aLᵢ=Lⱼa for every
generating arrow a from i to j.

Evidence:

- [Pairwise normal spaces annihilate stable representations](notes/2026-11-27-050519-simultaneous-radical-subspaces-preserving-the-silting-fan.md)
- [Normal nilpotent elements in tensor algebras with one index-two edge](notes/2026-11-27-042622-normal-nilpotent-quotients-and-acyclic-tensor-algebras-with-frobenius-vertices.md)

Dependencies: none

### 50. Piecewise hereditary algebras and forms

Status: proved/agent

Statement: Over algebraically closed k a piecewise hereditary algebra with
infinitely many indecomposables of vector d has infinitely many bricks of one
vector b≤d stable at one integral weight. In basic representation-infinite type
one can achieve total dimension ≤max(30,4 dimₖ A). Over any field, if every
geometric block is piecewise hereditary and the geometric algebra is
representation-infinite, A has a missing integral weight.

Evidence:

- [Missing integral weights for forms of piecewise hereditary algebras](notes/2026-11-26-211257-missing-weights-for-forms-of-piecewise-hereditary-algebras.md)
- [Stable brick Brauer–Thrall II for piecewise hereditary algebras](notes/2026-11-18-161635-stable-brick-brauer-thrall-for-piecewise-hereditary-algebras.md)

Dependencies: none

### 51. Hereditary derived endomorphism algebras

Status: proved/agent

Statement: Over algebraically closed k let T be in the bounded derived category
of a finite acyclic quiver or weighted projective line, with
Hom(T,T[1])=Hom(T,T[2])=0. Representation-infinite End(T) has common-weight
stable families with the bounds of Claim 50. This holds also for endomorphism
algebras of silting complexes over Hom- and Ext-finite hereditary abelian
categories.

Evidence:

- [Stable brick families for endomorphism algebras in hereditary derived categories](notes/2026-11-18-162130-stable-brick-families-for-endomorphism-algebras-in-hereditary-derived-categories.md)

Dependencies: Claim 50

### 52. Wide subcategories in hereditary derived hearts

Status: proved/agent

Statement: Over algebraically closed k, in an algebraic heart of a hereditary
derived category with tilting object, the extension closure of a finite
semibrick is functorially finite exactly when its Ext¹-quiver is acyclic.
Endomorphism algebras of hereditary silting complexes are closed up to Morita
equivalence under full exact extension-closed embeddings of finite module
categories.

Evidence:

- [Completing the simples of a wide subcategory in a hereditary derived category](notes/2026-11-18-162340-completing-the-simples-of-a-wide-subcategory-in-a-hereditary-derived-category.md)
- [Brick families in wide subcategories of piecewise hereditary algebras](notes/2026-11-18-162244-brick-families-in-wide-subcategories-of-piecewise-hereditary-algebras.md)

Dependencies: Claim 51

### 53. Acyclic tensor algebras

Status: proved/agent

Statement: For an acyclic tensor algebra with vertex algebras Rᵢ all local
Nakayama or all split local Frobenius, and arrow bimodules Mₐ projective on each
side, E-finiteness and brick-finiteness are both equivalent to positive
definiteness of Σᵢ(dim Rᵢ)rᵢ²−Σₐ:ᵢ→ⱼ(dim Mₐ)rᵢrⱼ over any field. For split
commutative local vertices and the same projectivity hypotheses Démonet holds in
every rank, and the quadratic test applies on connected components of rank at
least three.

Evidence:

- [A quadratic criterion for tensor algebras over local Nakayama algebras](notes/2026-11-27-040024-quadratic-classification-for-acyclic-tensor-algebras-over-local-nakayama-algebras.md)
- [Normal nilpotent elements in tensor algebras with one index-two edge](notes/2026-11-27-042622-normal-nilpotent-quotients-and-acyclic-tensor-algebras-with-frobenius-vertices.md)

Dependencies: Claim 9, Claim 10, Claim 49

### 54. Triangular algebras through rank six

Status: proved/agent (computer-assisted)

Statement: Over every field Démonet holds for all split algebras with acyclic
quiver on at most six vertices and arbitrary admissible relations. In arbitrary
rank it suffices that for every sign partition of the projectives, each
connected component of the bipartite graph of nonzero maps from negative to
positive projectives has at most six vertices and its full corner is triangular.

Evidence:

- [Démonet’s conjecture for triangular algebras with at most six simple modules](notes/2026-11-27-144323-demonet-for-triangular-algebras-on-six-vertices.md)
- [Triangular algebras on six vertices](../../results/brick-semibrick-bicompact/triangular-rank-six-mutation-census.md)
- [Characteristic-independent certificates for triangular algebras on six vertices](../../results/brick-semibrick-bicompact/triangular-rank-six-integral-certificates.md)

Dependencies: Claim 9, Claim 10

### 55. Sparse or long defining relations

Status: proved/agent

Statement: For a split bound quiver over any field with arrow ideal J and
admissible relation ideal I, Démonet holds if I⊆J¹¹. For acyclic quivers it
holds if I⊆J⁷ or if I has at most two uniform generators. For connected acyclic
quivers with a single undirected cycle, arbitrary quadratic relations suffice.

Evidence:

- [Short relations in a counterexample to Démonet](notes/2026-11-27-072754-uniform-relation-length-bounds-and-small-brick-families-on-cycles.md)
- [Two uniform relations on an acyclic quiver](notes/2026-11-27-224001-two-uniform-relations-on-an-acyclic-quiver.md)
- [Unicyclic arrow cuts and the number of minimal zero words](notes/2026-11-27-225705-unicyclic-arrow-cuts-and-the-number-of-minimal-zero-words.md)

Dependencies: none

### 56. Lifting from a radical truncation

Status: proved/agent

Statement: Let A be basic over ℂ and B=A/(rad A)^m for m≥1. A two-term
simple-minded collection of B and its chamber lift to A if for every unshifted
member X and shifted member Y[1] the Loewy lengths of X and Y sum to at most m.
If B is brick-finite and every B-brick has Loewy length ≤m/2, inflation
identifies all bricks and the fans coincide.

Evidence:

- [Lifting a silting fan from a radical truncation](notes/2026-11-29-145344-lifting-a-silting-fan-from-a-radical-truncation.md)

Dependencies: Claim 1

### 57. Lifting under group gradings

Status: proved/agent

Statement: For split basic E-finite A over any field and any group grading with
homogeneous radical and vertex idempotents in the identity degree, each brick
and each indecomposable two-term presilting lifts uniquely up to isomorphism and
degree shift. The translates of a lifted two-term silting complex give a
two-term silting complex on every finite Galois cover.

Evidence:

- [Lifting bricks and two-term silting complexes through arbitrary group gradings](notes/2026-11-27-225347-bricks-and-two-term-silting-on-arbitrary-galois-covers.md)

Dependencies: Claim 10, Claim 26, Claim 38

### 58. Tree lifts for monomial algebras

Status: proved/agent

Statement: For a monomial algebra over algebraically closed k each
indecomposable module with open orbit is the push-down of a module with open
orbit on a finite subtree of the universal cover. In brick-discrete type this
applies to every brick.

Evidence:

- [Open-orbit modules over monomial algebras are tree modules](notes/2026-11-22-104124-tree-bricks-over-brick-discrete-monomial-algebras.md)

Dependencies: none

### 60. Loopless monomial algebras on three vertices

Status: proved/agent (computer-assisted, using the certified finite monomial classification)

Statement: For split loopless monomial B on at most three vertices over any
field, set J=rad B. For every ideal I⊆J¹⁴, E-finiteness of B/I, brick-finiteness
of B/I and brick-finiteness of B/J¹⁴ and of B are equivalent. The exponent 14 is
optimal. In the finite case every brick of B/I has length at most 20.

Evidence:

- [Radical degree 14 detects brick-finiteness for loopless three-vertex monomial algebras](../../results/brick-semibrick-bicompact/rank-three-loopless-relation-depth.md)
- [A finite cover for rank-three loopless monomial algebras](../../results/brick-semibrick-bicompact/rank-three-loopless-monomial-cover.md)

Dependencies: Claim 1, Claim 10

### 61. The doubled line over the complex numbers

Status: proved/agent (using exact characteristic-zero certificates)

Statement: A complex loopless three-vertex counterexample to Démonet must have
quiver x⇄y⇄z with one arrow each way on each edge. Both length-two paths between
the leaves must be nonzero, and the full path spaces from x to z and from z to x
modulo relations must have total dimension at least five.

Evidence:

- [Two-arrow paths and the radical layers of bricks](notes/2026-11-27-180146-two-arrow-paths-and-the-radical-layers-of-bricks.md)
- [The doubled line with a fifth arrow and commutative middle corner](notes/2026-11-27-181712-the-fifth-arrow-on-a-doubled-line.md)
- [Démonet's conjecture for the doubled line with one vanishing turn](notes/2026-11-29-121523-demonet-for-the-doubled-line-with-one-vanishing-turn.md)
- [Démonet for total leaf path dimension at most four](notes/2026-11-29-140346-demonet-for-total-leaf-path-dimension-at-most-four.md)

Dependencies: Claim 60

### 62. Small commutative endomorphism algebras

Status: proved/agent

Statement: Over algebraically closed k, Démonet holds if endomorphism rings of
indecomposable τ-rigid modules are commutative of uniformly bounded embedding
dimension. It suffices that the rings be generated as modules by uniformly
bounded numbers of elements over commutative subalgebras of uniformly bounded
embedding dimension.

Evidence:

- [Commuting generators of the endomorphism rings of large tau-rigid modules](notes/2026-11-27-181712-commuting-generators-of-tau-rigid-endomorphism-rings.md)

Dependencies: none

### 63. Reduction to wild algebras of finitistic dimension zero

Status: proved/agent

Statement: Every connected basic complex algebra has the same labelled fan and
the same bricks with their dimension vectors as a connected wild algebra B of
wild rank two with both big finitistic dimensions zero. On either side
Ext²(M,B)≠0 for every nonprojective finite B-module M. For the universal
implication over ℂ one can restrict further to Schur-tame B in this class.

Evidence:

- [Comparing Démonet with Gorenstein symmetry and the Cartan determinant conjecture](notes/2026-11-28-201347-two-constructions-comparing-demonet-and-homological-conjectures.md)

Dependencies: none

## Homological restrictions on a counterexample

### 64. Positive Euler minima and quadratic endomorphism growth occur under brick infinitude

Status: proved/agent

Statement: Over every algebraically closed field there is a minimal
brick-infinite algebra with positive-definite Cartan form and minimum normalized
Euler value (dim End(X)−dim Ext¹(X,X))/(dim X)² equal to 1/28 on nonzero modules
of projective dimension at most one. It admits faithful τ-rigid modules of
dimension 5r−1 with endomorphism dimension r²−r+1 for every r≥1. The
corresponding DIJ bricks Bᵣ are faithful and rigid. For t≥3, τ⁻¹B_(t−2) has
dimension 4t−1 and endomorphism dimension 2t²+1.

Evidence:

- [A minimal brick-infinite algebra with positive Euler minimum](notes/2026-09-05-113455-positive-euler-minimum-and-quadratic-translates.md)
- [Morphism pencils need no endpoint rigidity](notes/2026-09-05-115621-morphism-pencils-and-yoneda-injectivity.md)
- [Elementary projective cuts retain more information than maximal cuts](notes/2026-10-26-043149-elementary-projective-cuts-and-the-omega3-pencil.md)

Dependencies: none

### 65. Euler and translate Hom bounds

Status: proved/agent

Statement: Over algebraically closed k, E-finiteness implies dim End(X)−dim
Ext¹(X,X)≥c_D(dim X)² if pd X≤1 or id X≤1. For basic E-finite algebras over
every field, dim End(X)+dim Hom(X,τX) and dim End(X)+dim Hom(τ⁻¹X,X) are each at
least a_D(dim X)² on every finite module. The constants are positive and uniform
for dim A≤D.

Evidence:

- [A quadratic Euler gap for every module of projective dimension one](notes/2026-09-05-105120-euler-gap-for-projective-dimension-one.md)
- [A finite cone determines the minimum normalized Euler value](notes/2026-09-05-110833-injective-presentation-cone-and-euler-minimum.md)
- [Bounded stable witnesses from intrinsic wide generators](notes/2026-09-29-002322-bounded-stable-witnesses-from-intrinsic-wide-generators.md)
- [The codimension of a presentation orbit bounds its rank loss](notes/2026-11-27-050519-quadratic-translate-hom-and-rank-loss-of-projective-presentations.md)
- [Endomorphisms and the ranks of the maps in a projective presentation](notes/2026-11-27-040024-rank-loss-in-projective-presentations-of-modules-with-small-endomorphism-spaces.md)

Dependencies: none

### 66. Intrinsic Tits positivity

Status: proved/agent

Statement: For basic E-finite A over any field let Cᵢⱼ=dimₖ Hom(Sⱼ,Sᵢ)−dimₖ
Ext¹(Sⱼ,Sᵢ)+dimₖ Ext²(Sⱼ,Sᵢ) for the ordinary simples. Then xᵀCx>0 on all
nonzero nonnegative real vectors. In global dimension ≤2 this gives dim
Ext²(B,B)≥c(dim B)²−dim B for all finite bricks and some c>0 depending only on
A. Over algebraically closed k the last subtraction can be replaced by −1.

Evidence:

- [The intrinsic Tits obstruction without separability](notes/2026-12-07-061202-the-intrinsic-tits-form-over-imperfect-fields.md)
- [The invariant Tits obstruction for an arbitrary field](notes/2026-12-07-055850-the-invariant-tits-form-over-nonsplit-fields.md)
- [Global dimension two and examples testing internal Tits forms](notes/2026-12-07-055644-second-self-extensions-in-global-dimension-two-and-internal-tits-tests.md)

Dependencies: Claim 42

### 67. Opposite Cartan inequalities

Status: proved/agent

Statement: For a basic E-finite brick-infinite algebra over any field with all
proper quotients brick-finite, put Cⱼᵢ=dimₖ eⱼAeᵢ. At every missing real
projective weight θ one has Cᵀθ<0 and Cθ>0 coordinatewise and θᵀCθ>0. Thus
Cu=Cᵀv is impossible for nonzero nonnegative u,v.

Evidence:

- [Arbitrary-field quotient-minimal duality, local 1-tilting collapse, and the maximal-path sign law](notes/2026-11-25-233009-arbitrary-field-quotient-minimal-duality-and-maximal-path-signs.md)

Dependencies: Claim 1, Claim 11

### 68. Exact abelian subcategories and generation

Status: proved/agent

Statement: Over any field E-finiteness is equivalent to the ascending chain
condition, or separately the descending chain condition, on replete full
additive subcategories closed under ambient kernels and cokernels. In a
counterexample over algebraically closed k of least rank n and then least
dimension, every proper such subcategory is brick-finite. Every infinite set of
bricks contains an infinite set of faithful bricks any n of which generate mod A
by finite sums, kernels and cokernels.

Evidence:

- [Exact abelian subcategories and generating sets of bricks](notes/2026-11-27-152729-exact-abelian-subcategories-and-generating-sets-of-bricks.md)

Dependencies: Claim 9, Claim 11

## Torsion pairs and their intervals

For a torsion pair (t,f), a positive label is a nonzero object of t whose
proper submodules all belong to f. A negative label is a nonzero object of f
whose proper quotients all belong to t. These are the t- and f-relative
simples, respectively. A strict separator θ is positive on nonzero objects of
t and negative on nonzero objects of f. Perpendiculars use ordinary Hom.

### 69. Opposite chains at a rank-three torsion pair

Status: proved/agent

Statement: Over algebraically closed k let A be E-finite of rank three and
(t,f) a torsion pair that is not functorially finite. Join opposite labels
when they are Hom-orthogonal. After removing ordinary simples and isolated
vertices, the graph has exactly two components. In each, negative labels form
a chain under embeddings and positive labels a chain under surjections. Every
sufficiently long label is filtered by the ends of some edge. At a missing
weight the closures of the length-normalized composition vectors on the two
numerical sides intersect in a closed segment without rational points,
possibly a singleton.

Evidence:

- [Embeddings and surjections across a three-simple nonfinite torsion pair](notes/2026-11-18-184140-embeddings-and-surjections-across-a-three-simple-nonfinite-torsion-pair.md)
- [Cofinal relative simples and an arc of stability walls at a missing ray](notes/2026-11-18-184318-cofinal-relative-simples-and-an-arc-of-stability-walls-at-a-missing-ray.md)
- [Limiting composition vectors at a three-simple torsion pair](notes/2026-11-18-184731-limiting-composition-vectors-at-a-three-simple-torsion-pair.md)
- [No rational asymptotically semistable composition vector at a missing rank-three weight](notes/2026-11-27-191448-no-rational-composition-limits-at-missing-three-vertex-weights.md)
- [Two components of the orthogonality graph at a rank-three cut](notes/2026-12-12-175112-two-components-of-the-orthogonality-graph-at-a-rank-three-cut.md)
- [The order on relative simples and filtrations at the two components](notes/2026-12-12-180544-the-order-on-relative-simples-and-filtrations-at-the-two-components.md)

Dependencies: Claim 4

### 70. Natural operators on a torsion interval

Status: proved/agent

Statement: For basic A over algebraically closed k take chambers C,D with
torsion classes T_C⊆T_D. Let S be the algebra of natural endomorphisms of the
forgetful functor on T_D∩T_C^⊥. For integral interior weights g in C, h in D,
the shifted Hom dimension E(g,h) of Claim 6 equals −gᵀLh, where Lᵢⱼ=dim eᵢSeⱼ.
For E-finite A, dim S tends to infinity when the chambers approach a missing θ
with ℚ-independent coordinates from opposite sides along a fixed strictly
positive rational direction. For faithful classical intervals, moving one
endpoint across a cover changes L by a matrix of rank at most one. The mixed
change across two endpoint covers is an integral multiple of the outer product
of their wall classes. Both signs occur even when restriction identifies the
composition lattices.

Evidence:

- [Both signs of the mixed change at full rank](notes/2026-12-16-101921-both-signs-of-the-mixed-change-at-full-rank.md)
- [One endpoint change and the kernel and cokernel of restriction](notes/2026-12-16-100649-changing-one-endpoint-of-an-interval-by-a-single-wall.md)
- [Mixed differences on an arbitrary interval and its algebra of natural operators](notes/2026-12-07-052430-the-algebra-of-natural-operators-on-an-interval-of-torsion-classes.md)

Dependencies: Claim 6

### 71. The equal-class test in a lower torsion interval

Status: proved/agent

Statement: Over algebraically closed k let K={}^⊥N in mod B for a finite
module N. Then Hom(X,Y)≠0 for every X∈K and arbitrary finite Y with [X]=[Y]≠0
iff every torsion class generated by a finite object of K is functorially
finite. In this case K∩{}^⊥Y is functorially finite for every finite Y,
including zero.

A counterexample yields such a pair (B,K) with infinitely many bricks in K.
In every such pair of minimum rank, each brick in K has only finitely many
Hom-orthogonal partners in K. There exists a torsion class t⊂K that is not
functorially finite. At any such t, every nonzero weight θ nonnegative on t
and nonpositive on f=t^⊥ is a strict separator. Labels of both signs occur
in arbitrarily large lengths.

Evidence:

- [The equal-class test in a lower torsion interval](notes/2026-12-16-032436-the-equal-class-test-in-a-lower-torsion-interval.md)
- [The perpendicular construction](notes/2026-11-18-185049-opposite-relative-simples-in-a-brick-infinite-perpendicular-with-finite-orthogonal-sets.md)
- [Strict separation at minimum rank](notes/2026-11-18-185913-removing-exterior-semistable-simples-by-tilting-and-deleting-a-heart-simple.md)

Dependencies: Claim 9

## Torsion geometry, generic bricks and arbitrary modules

### 72. Missing real weights and large heart simples

Status: proved/agent

Statement: Over any field let t consist of finite modules with all quotient
weights nonnegative at θ. In the large HRS heart for (Gen t,t^⊥), θ is missing
exactly when some simple object is G[1] with G infinite-dimensional. At integral
θ every such G is a generic brick.

Evidence:

- [Generic almost torsion bricks at missing rational weights](notes/2026-11-25-224528-generic-almost-torsion-bricks-at-missing-rational-weights.md)

Dependencies: none

### 73. Real TF equivalence classes

Status: proved/agent

Statement: Over any field identify weights when both weak numerical torsion and
torsion-free classes agree. Each class is open in its simplicial polyhedral
closure. Rational weights in the closure span a face generated by part of a
basis of the lattice dual to composition classes. A class containing a rational
weight is the relative interior of its unimodular closure.

Evidence:

- [The shape of real TF equivalence classes](notes/2026-11-28-124002-the-shape-of-real-tf-equivalence-classes.md)

Dependencies: none

### 74. Rational cones and endofinite grains

Status: proved/agent

Statement: For basic A over ℂ the closures through rational weights in Claim 73 form a
smooth fan. Its primitive rays other than shifted projectives correspond
bijectively to indecomposable endofinite right grains. A finite collection of
these grains spans a cone exactly when Ext¹(U,Y)=0 for every ordered pair X,Y
from it and every finite submodule U of X. One can adjoin shifted projectives
outside their supports.

Evidence:

- [The rational TF fan and its endofinite rays](notes/2026-11-28-124419-the-rational-tf-fan-and-its-endofinite-rays.md)
- [Endofinite grains and compatibility in the rational TF fan](notes/2026-11-28-125310-endofinite-grains-and-compatibility-in-the-rational-tf-fan.md)

Dependencies: Claim 13, Claim 73

### 75. A convex body for torsion classes

Status: proved/agent

Statement: For basic A over ℂ take a positive summable Minkowski sum of the
distinct submodule polytopes with summable weighted diameters. The resulting
body is a polytope exactly in brick-finite type. For E-finite A its extreme
points correspond to the torsion classes in mod A and its nonempty faces to
their wide intervals. Face dimension counts the simples of the associated wide
category.

Evidence:

- [A convex body for torsion classes and wide intervals](notes/2026-11-28-121645-a-convex-body-for-torsion-classes-and-wide-intervals.md)

Dependencies: Claim 1, Claim 46

### 76. Morphisms of independent fibres and finite-rank endomorphisms

Status: proved/agent

Statement: Let k be algebraically closed, K the function field of an irreducible
k-variety, X a finite-dimensional module over A⊗K and G its restriction to A.
The general pair of fibres has zero Hom exactly when G has no nonzero
finite-rank endomorphism. All finite-rank endomorphisms, and all morphisms
between general pairs, factor through sums of one finite A-module. If A is
brick-discrete and the general Hom is nonzero, a fixed finite brick realizes the
least positive rank on general pairs as both a quotient of the source and a
submodule of the target.

Evidence:

- [Off-diagonal maps in an algebraic family and finite-rank endomorphisms](notes/2026-11-26-233316-independent-fibres-and-finite-rank-endomorphisms.md)

Dependencies: large-indecomposable-modules:13

### 77. Descent over division rings

Status: proved/agent

Statement: Over ℂ fix any division ring D strictly containing ℂ centrally. In
the category of A–D-bimodules of finite right D-rank with agreeing complex
actions, descent of every brick by scalar extension from A is equivalent to
E-finiteness. So is injectivity of restriction of torsion classes to scalar
extensions. In E-finite type this restriction is a lattice isomorphism and both
semibricks and wide subcategories correspond.

Evidence:

- [Descent of bricks and torsion pairs over division rings](notes/2026-11-28-163320-descent-of-bricks-and-torsion-pairs-over-division-rings.md)

Dependencies: Claim 9, Claim 10, Claim 79, large-torsion-fibers:1–3

### 78. Extension pencils of two bricks

Status: proved/agent

Statement: Over algebraically closed k, E-infinitude is equivalent to existence
of finite bricks U,Q with Hom(Q,U)=0, dim Ext¹(Q,U)≥2 and ξ∈Ext¹(Q,U) inducing
an injection Hom(U,Q)→Ext¹(U,U) by pullback. In E-infinite type there is a fully
faithful exact tensor embedding Mod k[t,1/p]→Mod A for some nonzero polynomial p
with closed simple fibers stable at a common integral weight and of the least
varying stable length.

Evidence:

- [Two bricks detect E-infinitude by pullback of extensions](notes/2026-11-28-000955-two-bricks-detect-e-infinitude-by-pullback-of-extensions.md)

Dependencies: Claim 9, Claim 12, Claim 38

### 79. Sums of bricks and finite Kronecker preprojectives

Status: proved/agent

Statement: Over every field E-infinitude is equivalent to existence of
infinitely many pairwise nonisomorphic finite bricks whose direct sum is
endo-noetherian. Each of endo-artinian and Σ-pure-injective gives the same
criterion. Over algebraically closed k an equivalent condition is a fully
faithful k-linear additive copy of the two-arrow Kronecker preprojectives in mod
A.

Evidence:

- [Endo-noetherian sums of bricks and the Kronecker preprojectives](notes/2026-11-28-010748-endo-noetherian-sums-of-bricks-and-the-kronecker-preprojectives.md)
- [Stable preprojective images and descent of Kronecker functors](notes/2026-11-28-081902-stable-preprojective-images-and-descent-of-kronecker-functors.md)

Dependencies: Claim 9, Claim 78

### 80. Endomorphism realization and the rank of a rational function field

Status: proved/agent

Statement: Over algebraically closed k, brick-infinitude is equivalent to realization of every k-algebra as an endomorphism algebra, and to realization of
k(t) alone. In brick-infinite type k(t) occurs at countably infinite rank over
k(t). It occurs at finite rank exactly in E-infinite type. Every brick-infinite
A admits a fully faithful k-linear functor on all two-arrow Kronecker modules
sending short exact sequences to pure exact sequences in Mod A.

Evidence:

- [Simson’s endomorphism realization problem and the rank of a rational function field](notes/2026-11-28-204344-simsons-endomorphism-realization-problem-and-the-rank-of-a-rational-function-field.md)
- [Division rings at prescribed infinite rank and modules with the same dual](notes/2026-11-28-211629-division-rings-at-prescribed-infinite-rank-and-modules-with-the-same-dual.md)

Dependencies: Claim 10, Claim 72, Claim 78, lpac-implications:32

## Embeddings and matrix representations

### 81. Opposite embeddings into the wild Kronecker category

Status: proved/agent

Statement: Over any field write Kₘ for the m-arrow Kronecker algebra. For m≥3
there are fully faithful exact functors F₊,F₋ from Mod K₂ to Mod Kₘ taking exact
sequences to pure ones. For each vertex-simple image under F₊, the finite
submodules are precisely preprojective sums and finite quotients are all sums
without preprojectives. For F₋ the two lists are sums without preinjectives and
preinjective sums. Every finite-rank map from an F₋ image to an F₊ image
vanishes.

Evidence:

- [Two large Kronecker embeddings with the finite regular modules between them](notes/2026-11-28-073222-two-large-kronecker-embeddings-with-the-regular-modules-between-them.md)
- [A full Kronecker embedding in unions of preprojectives](notes/2026-11-28-070259-a-full-kronecker-embedding-in-unions-of-preprojectives.md)

Dependencies: none

### 82. Hereditary Hom perpendiculars

Status: proved/agent

Statement: For an acyclic complex quiver fix finite E,D. On the rational cone of
dimension vectors attainable up to scaling by X with Hom(E,X)=Hom(X,D)=0, strict
positivity of the Tits form away from zero is equivalent to finitely many
indecomposables satisfying these tests. Otherwise a shortest feasible nonzero
vector of nonpositive Tits value has a general brick and a general pair with
zero mutual Hom. A negative value is equivalent to a fully faithful exact copy
of finite-dimensional modules over the free algebra on two generators.

Evidence:

- [Brick families in hereditary Hom perpendiculars and relations on arms](notes/2026-11-28-155405-brick-families-in-hereditary-hom-perpendiculars-and-relations-on-arms.md)

Dependencies: none

## Numerical tests and families of presentations

For a two-term map d:P⁻→P⁰ of projectives write g_d=[P⁰]−[P⁻].
For a weight g put H_g(Z)=max{g[U] : U⊆Z}. For the numerical
pairing the Hom spaces between complexes are taken up to homotopy.

### 83. Fixed tests for asymptotic rigidity

Status: proved/agent

Statement: Over any field let A be E-finite. For arbitrary two-term
projective presentations d of size s counting projective copies,
dim Hom(d,d[1])/s² tends to zero exactly when for every fixed module Z
the difference between hom(coker d,Z) and the maximum g_d-weight of
a submodule of Z is o(s). Then the difference is uniformly o(s dim Z)
over moving tests. Equivalently after scalar extension to an algebraic
closure, a perturbation of rank o(s) makes d presilting.

Evidence:

- [Moving Hom with nonzero semistable modules](notes/2026-12-21-233452-hom-at-a-weakly-separated-torsion-pair.md)
- [Testing rigidity in the limit by fixed modules](notes/2026-12-21-233610-testing-rigidity-in-the-limit-by-fixed-modules.md)

Dependencies: Claim 95

### 84. The real E-pairing

Status: proved/agent

Statement: For E-finite A over any field, degree-one Hom dimension
on pairs of two-term presilting complexes extends uniquely to a
continuous separately positively homogeneous function E(x,y) on
real weights. It is separately subadditive. It vanishes exactly when
the strict numerical torsion class at y lies in the weak one at x.
Mutual vanishing on a family means containment in one TF closure.
Mixed normalized dimensions converge to E for arbitrary presentations
approaching the fixed-test limits of Claim 83.

Evidence:

- [A continuous E-pairing on real weights](notes/2026-12-21-233710-a-continuous-e-pairing-on-real-weights.md)

Dependencies: Claim 73, Claim 83

### 85. Density of the silting fan implies E-tameness

Status: proved/agent

Statement: For any finite-dimensional algebra over an infinite
field let E(g,h) be the minimum degree-one Hom dimension on
independent two-term presentations. E(mg,nh)/(mn) is an integer
for every m,n≥1, eventually constant as both grow. The limits
extend continuously and separately sublinearly to real weights.
On pairs of tame integral weights this function is E. If E(g,g)>0
then E(mg,ng)≥mn for all m,n. Every integral class in the closure
of the silting support is tame. In particular g-tame implies E-tame.
Over finite fields these assertions concern geometric minima.

Evidence:

- [Integrality, repetition and cancellation](notes/2026-12-22-001014-integrality-of-the-stable-e-pairing-and-descent-of-tameness.md)

Dependencies: none

### 86. The interval of orbit codimensions

Status: proved/agent

Statement: Over algebraically closed k and for arbitrary A,
take nets of two-term maps d on disjoint projective terms with
g_d/t→x and hom(coker d,Z)/t→H_x(Z) for every fixed Z as t→∞.
The limits of orbit codimension divided by t² form a compact interval
with left endpoint the stabilized pairing of Claim 85 at (x,x).
At integral x it is {0} for rigid x,
contains [0,1] for tame nonrigid x, and is contained in [1,∞) for
wild x. E-tameness is equivalent to the presence of zero in every
interval, E-finiteness to all intervals being {0}, using either
integral or real x.

Evidence:

- [Orbit codimensions at a canonical profile](notes/2026-12-22-001449-orbit-codimensions-at-a-canonical-profile.md)

Dependencies: Claim 83, Claim 85

### 87. Removing all finite semistable quotients

Status: proved/agent

Statement: Over any field take a missing integral weight and G as in
Claim 72. For any Serre subcategory C of the finite semistable
category, the intersection of the kernels of all maps from G to C
is an infinite endofinite brick Hom-orthogonal in both directions
to C. Restriction induces an isomorphism of its endomorphism ring
with End G. This includes C equal to the entire semistable category.

Evidence:

- [Removing semistable quotients of a generic brick](notes/2026-12-29-121842-removing-semistable-quotients-of-a-generic-brick-and-open-orbits-at-a-mark.md)

Dependencies: Claim 72, Claim 101

### 88. All stable determinants on the given projective terms

Status: proved/agent

Statement: Over algebraically closed k assume no Hom-orthogonal
pair of bricks has equal dimension vectors. On the original
terms of any minimal two-term presilting with all signed
coordinates nonzero, the evaluation determinants on its stable
types are irreducible and pairwise nonassociate. Each type has
a differential of deficiency one exclusively there. These
determinants give all irreducible semi-invariant factors.
The result also applies to sufficiently late basic faces
in the minimum model.

Evidence:

- [Cyclic endomorphisms and separation](notes/2026-12-29-175143-separating-stable-determinants-on-the-original-terms.md)

Dependencies: Claim 9, Claim 71

### 89. Elliptic realization and the tensor minimum at multiplicity one

Status: proved/agent

Statement: For complex basic E-finite A, integral g and integral r
strictly positive on simples, a faithful exact functor to bundles
on one smooth elliptic curve has rank r[X] and degree g[X] and
preserves all Harder–Narasimhan filtrations for g/r. Stable
modules of reduced slope a/b go to sums of distinct stable
bundles of rank b, disjoint for different stable types at that
slope. If all slopes of X are below those of Y, both hom(X,Y)
and ext¹(Y,X) are bounded by r[X]g[Y]−r[Y]g[X].

The class with coefficients g_i r_j−r_i g_j on the projective
bimodules Ae_i⊗ₖe_jA admits a two-term presentation whose cokernel has
tensor nilpotence index equal to the number of stable slopes.
This attains the minimum over all positive multiples. For the
family given by degree-zero twists the same index works jointly
off a finite set. Every b-torsion twist for a stable denominator
b gives a non-nilpotent cokernel.

Evidence:

- [The duplicated algebra and simultaneous realization](notes/2026-12-29-150402-simultaneous-realization-of-all-slopes-for-an-e-finite-algebra.md)
- [The trace pairing and the two adjunctions](notes/2026-12-29-150402-slope-separation-extension-tests-and-a-trace-from-the-radical-cocenter.md)
- [The family of presentations and the graph test](notes/2026-12-29-150402-a-difference-presentation-of-multiplicity-one-and-the-exceptional-twists.md)

Dependencies: Claim 9, Claim 41, Claim 42

### 90. Restriction from the general linear groups of a semibrick

Status: proved/agent

Statement: Over ℂ a finite-dimensional algebra B is E-finite iff
for every finite semibrick X_i the map B^×→∏ GL(X_i) gives fully
faithful restriction of rational representations. In that case
for any integral weight making the X_i stable of weight zero,
the determinant of any B^×-invariant subspace in a representation
of the product has nonpositive degree. Equality holds precisely
for subspaces invariant under the whole product. In particular
for a brick X the commutant on every X^{⊗m} of the diagonal
unit action is spanned by place permutations.

Evidence:

- [The independently varying diagonal tori and their generated group](notes/2026-12-29-152307-invariant-subspaces-in-all-tensor-constructions-on-a-semibrick.md)

Dependencies: Claim 9, Claim 89

### 91. Symmetric powers of finite ring epimorphisms

Status: proved/agent

Statement: If B→S is a ring epimorphism of finite-dimensional
complex algebras with B E-finite, restriction of rational
representations of S^× to B^× is fully faithful. The same
determinant inequality and equality test as in Claim 90 hold
at any integral weight making the simple S-modules stable of
weight zero over B. All the induced maps of invariant algebras
(B^{⊗m})^{𝔖_m}→(S^{⊗m})^{𝔖_m} are ring epimorphisms.

Evidence:

- [The first unipotent layer, fixed vectors and symmetric powers](notes/2026-12-29-152307-unit-groups-and-symmetric-powers-of-finite-dimensional-ring-epimorphisms.md)

Dependencies: Claim 90

### 92. Ideal flags and the size of a brick

Status: proved/agent

Statement: For a finite-dimensional algebra B over algebraically
closed k and a finite B-module X, take the largest minimizers of
dim(IX)−s dim I over subspaces I⊆B as real s increases. They form
a flag of two-sided ideals. Some positive multiple of X has a
filtration by the B/I in flag order, with multiplicities given by
the same multiple of the lengths of the intervals of optimality
inside [0,∞) for proper flag terms. If X is a brick of dimension
greater than dim B, two such terms J⊊I with positive multiplicities
satisfy dim End_B(I/J)>dim(B/I)+dim(B/J). There is also a bilinear
Hom bound for modules generated by any one finite module.

Evidence:

- [Ideal filtrations and a Hom bound for any generator](notes/2026-12-29-114928-ideal-filtrations-and-a-hom-bound-for-any-generator.md)

Dependencies: none

### 93. Open orbits at an arbitrary submodule

Status: proved/agent

Statement: Over algebraically closed k let J⊂E be finite modules
over a finite-dimensional algebra Γ. Use Γ-submodules K⊂E⊗V with
morphisms induced by linear maps on V. Require K not to contain
J⊗v for any nonzero v, and (1⊗λ)K not to lie in J for any nonzero
functional λ. If no such configuration has V infinite over k and
finite over its division endomorphism ring, then Aut_Γ(P) has an
open orbit on complements of Hom(P,J) in Hom(P,E) for every finite
projective P. For any algebra C of operators on E containing the
action of Γ, every primitive idempotent e of the stabilizer algebra
of J in C remains primitive in C, and eJ is comparable with every
eCe-submodule of eE.

Evidence:

- [Open orbits at a mark and application to a socle cut](notes/2026-12-29-121842-removing-semistable-quotients-of-a-generic-brick-and-open-orbits-at-a-mark.md)
- [Radical actions and primitive idempotents](notes/2026-12-29-121842-transverse-graphs-and-radical-actions-on-marked-coefficients.md)
- [Coefficient flags and orbit formulas for these configurations](notes/2026-12-29-121842-coefficient-flags-and-open-orbits-of-submodule-configurations.md)

Dependencies: Claim 87

## Torsion pairs and asymptotic dimensions

Use the [label conventions](#torsion-pairs-and-their-intervals).
For a finite module X the incoming profile on a finite test Z is
hom(Z,X)/dim X and the outgoing profile is hom(X,Z)/dim X.

### 94. Length cutoffs and the first omitted labels

Status: proved/agent

Statement: Let A be E-finite and (t,f) strictly separated. Retain all labels
through composition length d≥1. The facets of the cone of weak sign
inequalities are given by positives maximal under surjections and negatives
maximal under embeddings among the retained labels. Their classes generate the
integral lattice and there are at most 2n−2 when both signs occur. The
shortest omitted labels are nonsplit extensions of a retained positive by a
retained negative.

Over any field, in a counterexample of minimum rank then minimum dimension at
any non-functorially finite torsion pair, all these maxima lift uniquely to
the algebra of natural operators on V∩L^⊥. Here L is the torsion class
generated by the retained positives and V^⊥ the torsion-free class generated
by the retained negatives. The simples of the operator algebra restrict to
retained labels forming an integral basis.

Evidence:

- [Sign cones for a length cutoff and the first surviving modules](notes/2026-12-12-181957-sign-cones-for-a-length-cutoff-and-the-first-surviving-modules.md)
- [Integral filtrations at a cutoff and changes of a quadrilateral](notes/2026-12-12-182730-integral-filtrations-at-a-cutoff-and-changes-of-a-quadrilateral.md)
- [Lifting the maximal labels of a length cutoff to the interval algebra](notes/2026-12-12-203404-lifting-the-maximal-labels-of-a-length-cutoff-to-the-interval-algebra.md)

Dependencies: Claim 9, Claim 70

### 95. Filtrations at every strictly separated pair

Status: proved/agent

Statement: Over any field let A be E-finite with a real weight strictly
separating t from f=t^⊥. The absolute weight of relative simples tends
to zero as their dimensions grow. At each cutoff r>0 adjoin the negative
labels of absolute weight ≤r to t by torsion generation, and dually the
positive ones to f by torsion-free generation. Both enlarged classes V,G
are functorially finite. Their intersection is filtered by two semibricks
of retained labels. For X∈V,Y∈G the dimension of Hom divided by the
product of dimensions is at most the reciprocal minimum dimension in
these lists. Over algebraically closed k, normalized Ext¹ tends uniformly
to zero on the intersection as r decreases to zero.

Evidence:

- [Finite generation from differences of label weights](notes/2026-12-21-232232-filtrations-and-moving-hom-at-any-strictly-separated-pair.md)

Dependencies: Claim 8, Claim 9, Claim 10

### 96. Maximal profiles at a torsion pair

Status: proved/agent

Statement: For E-finite A over any field take the pointwise closure of
profiles hom(−,X)/dim X. Vanishing on t and outgoing vanishing on f=t^⊥
define the face C_t, nonempty exactly when t is not functorially finite.
Under strict real separation it is exposed by the total support
deficit and equals the intersection over r>0 of the closures of
profiles from V∩G of Claim 95. Every convergent tuple of the two
cutoff lists as r tends to zero contains every maximal extreme point.

Evidence:

- [The face of profiles at a torsion pair](notes/2026-12-21-232436-the-face-of-profiles-at-a-torsion-pair.md)

Dependencies: Claim 95, representation-at-infinity:8, representation-at-infinity:1

### 97. Two moving Hom tests and the zero locus of endomorphism density

Status: proved/agent

Statement: In the profile space of Claim 96 for E-finite A put
b_h={X:h(X)=0} and a_h={}^⊥{Y:hᵒ(Y)=0} using outgoing tests hᵒ.
Along any approximations of g,h by X,Y, normalized hom(X,Y)
tends to zero iff a_g⊆b_h. Otherwise one fixed finite brick occurs
with at least linear multiplicity as quotient of X and submodule
of Y. The zero set of least limiting endomorphism density is
closed and equals the union of the pair faces C_t of Claim 96.

Evidence:

- [Order test, linear multiplicities and exact representatives](notes/2026-12-22-061715-subquadratic-endomorphisms-and-uniform-moving-hom-at-every-pair.md)

Dependencies: Claim 9, Claim 10, Claim 96, representation-at-infinity:8

### 98. Subquadratic moving first extensions for all pairs over all fields

Status: proved/agent

Statement: For E-finite A over any field and any torsion class t,
dim Ext¹(X,Y)/(dim X dim Y) tends uniformly to zero as both
profiles approach C_t. Along every family with subquadratic
endomorphisms the self-extensions are also subquadratic.
In particular this holds for every growing family of bricks.

Evidence:

- [Simultaneous induction for both signs and the diagonal](notes/2026-12-22-063341-subquadratic-moving-first-extensions-over-every-field.md)

Dependencies: Claim 97

### 99. Growth along minimal chains of relative simples

Status: proved/agent

Statement: For E-finite A over any field and a non-functorially finite
torsion pair, order its negative labels by embedding. There are between
one and n−1 inclusion-minimal downward closures of infinite chains.
In each such set D, for every fixed E∈D, dim Hom(E,U)/dim U has
strictly positive lower limit as U∈D grows. Dually for positive labels.

Evidence:

- [Branching at every non-functorially finite torsion class](notes/2026-12-22-003426-branching-of-relative-simples-at-every-infinite-torsion-cut.md)

Dependencies: Claim 9, Claim 10, Claim 95, Claim 96

## Infinite semibricks and directed unions

An infinite brick has infinite dimension over k. A semibrick
of infinite bricks can have any number of members. The core at t consists of
arbitrary modules Y with Hom(t,Y)=Hom(Y,t^⊥)=0 on finite tests.
An almost torsion module at t is a module whose shift by one is
simple in the large HRS heart.

### 100. Infinite semibricks in every nonzero core over any field

Status: proved/agent

Statement: Let A be E-finite over any field, and let d be the least
common multiple of its simple endomorphism dimensions. At any torsion
pair as in Claim 99 the core contains a semibrick of |k|^ℵ₀ countably
infinite-dimensional unions of the same finite negative labels, with
endomorphism dimensions dividing d. The labels may be prescribed
to lie in and be cofinal in any chosen minimal set of Claim 99.
For any two of these unions, equal or distinct, pure and ordinary
Ext¹ both have dimension |k|^ℵ₀.

Evidence:

- [Alternating chains and infinite semibricks](notes/2026-12-22-004535-alternating-chains-and-infinite-semibricks-over-arbitrary-fields.md)

Dependencies: Claim 6, Claim 10, Claim 99

### 101. Simple objects in large tilted hearts characterize E-finiteness

Status: proved/agent

Statement: Over any field write κ=|k|^ℵ₀. A is E-finite iff no large HRS
heart induced by a torsion pair in mod A has exactly one simple type
outside its finitely presented objects. Under E-finiteness every
non-functorially finite pair has exactly κ such types H[1], all H
countably infinite-dimensional. At most n(n−1)/2 families as in
Claim 100, now consisting of almost torsion modules, suffice so that
for each such H a whole family has dim PExt¹_A(G,H)=κ for every member G.
Functorially finite pairs give none.

Evidence:

- [Infinite simple objects at every non-functorially finite pair](notes/2026-12-22-005414-infinite-simple-objects-at-every-non-functorially-finite-pair.md)
- [Simple lifting at a rational TF ray](notes/2026-11-28-130836-simple-objects-above-a-rational-tf-cone.md)

Dependencies: Claim 10, Claim 72, Claim 73, Claim 99, Claim 100

### 102. Wide subcategories from transfinite filtrations

Status: proved/agent

Statement: For a semibrick Σ of possibly infinite A-modules, its
transfinite filtration category C is wide iff every nonzero map from
a member of Σ to an object of C is monic. These C correspond bijectively
to coproduct-closed wide subcategories with a set of simple types in
which every nonzero object contains a simple. For such C the pure
filtration category P is closed under all C-subquotients. Both are
Grothendieck with simples Σ. For at most countably dimensional bricks,
P is hereditary and both have internal Loewy length bounded by ω₁.

Evidence:

- [A criterion, a two-brick failure and the pure subcategory](notes/2026-12-22-010304-transfinite-filtrations-by-possibly-infinite-bricks.md)

Dependencies: none

### 103. Maximum semibricks in every infinite dimension over arbitrary fields

Status: proved/agent

Statement: For any brick-infinite finite-dimensional algebra
over any field k one torsion core contains a countably
infinite-dimensional brick B with finite extension field L
as endomorphism ring. In every infinite dimension μ it
contains |k|^μ mutually orthogonal bricks purely filtered by
B, with isomorphic duals and prescribed endomorphism division
L-algebra of L-dimension ≤μ. There is a full exact embedding
of Mod L⟨x,y⟩ preserving colimits and making all sequences pure.
Claims about orders and single generation from Claim 117 hold
over that fiber with B in place of G.

Evidence:

- [All-field dichotomy, the repeated factor and arbitrary operators](notes/2026-12-22-041845-maximum-semibricks-in-every-infinite-dimension-over-arbitrary-fields.md)

Dependencies: Claim 9, Claim 100, Claim 117

### 104. A curve of semibricks and a Prüfer criterion over arbitrary fields

Status: proved/agent

Statement: Over any field E-infinitude is equivalent to each
of the following conditions. Some finite brick B admits
arbitrarily long uniserial objects in Filt B. Some such
category has unbounded Loewy lengths. There is an
indecomposable Prüfer module with finite brick kernel.
There is a ring epimorphism to an Azumaya algebra on a normal
affine integral curve. One may take the closed simples stable
for one weight with mutually Hom-orthogonal towers, each with
a Prüfer and an adic limit. The generic center in the descent
construction satisfies LZ=L(z) even for inseparable constants.

Evidence:

- [Spreading a generic epimorphism and the radical test](notes/2026-12-22-042620-a-curve-of-full-exact-embeddings-and-pruefer-modules-of-finite-bricks.md)
- [Generic descent and the central simple algebra](notes/2026-11-28-082502-restricting-generic-bricks-and-their-endomorphism-centres.md)

Dependencies: Claim 9, Claim 79

### 105. Every brick-infinite algebra has an infinite brick which is a union of finite bricks

Status: proved/agent

Statement: Over every field and at every torsion class t
maximal among those not functorially finite, the maximal
directed unions of negative labels, up to isomorphism, form
a nonempty semibrick of infinite modules with finite left
annihilator t, the same finite submodule list and dimension
at most max(|k|,ℵ₀). Such a t exists at every brick-infinite
algebra. For any list of relative negatives every directed
union embeds in a maximal one, always a brick.

Evidence:

- [Pointed unions, maximality and growth of multiplicities](notes/2026-12-22-163709-infinite-bricks-as-maximal-directed-unions-of-finite-bricks.md)
- [Sentieri, Corollary 3.10, on existence and irreducibility](https://arxiv.org/abs/2011.09253v1)

Dependencies: Claim 112

### 106. A generic brick or independent embeddings at a maximal class

Status: proved/agent

Statement: For t as in Claim 105 the core has a nonzero
endofinite module iff some negative E admits a common
extension for every two embeddings into negatives. Then
there is a unique maximal union and it is a generic brick.
Otherwise every negative embeds in arbitrarily high powers
of a sufficiently long negative with cokernel in t.

Evidence:

- [Common extensions and the endolength argument](notes/2026-12-22-163800-the-common-extension-test-for-a-generic-brick-at-a-maximal-torsion-class.md)

Dependencies: Claim 105

### 107. The generic brick at a maximal torsion class lives over a curve

Status: proved/agent

Statement: In the first case of Claim 106 the endomorphism
division ring of the generic brick is finite over its
center, a finitely generated field of transcendence degree
one over the ground field. This holds over every field.

Evidence:

- [Negative submodules, growth of multipliers and the division algebra](notes/2026-12-22-172437-the-generic-brick-at-a-maximal-torsion-class-lives-over-a-curve.md)

Dependencies: Claim 105, Claim 106

### 108. All directed unions of monobricks and their endpoint quotients

Status: proved/agent

Statement: Over any field E-finiteness is equivalent to every
directed union of a monobrick being a brick, equivalently
co-Hopfian. Sequences suffice. In E-finite type each infinite
union of negative labels at t is countably dimensional,
between corresponding lower and upper infinite simples for
a unique maximal interval through t. For this family the
endpoint quotient lies in the finite wide category with
uniformly bounded size for the interval. Its wide subobjects
in t classify the unions up to the upper simple's automorphisms.
For split A the subobjects form a finite distributive lattice
with maps between unions given by inclusion up to scalars.

Evidence:

- [Classification of the unions and the split case](notes/2026-12-22-182841-all-directed-unions-of-a-monobrick-and-the-submodules-between-two-endpoints.md)

Dependencies: Claim 10, Claim 101, Claim 113, Claim 124, Claim 129

## Wide intervals and torsion lattices

Write tors A for torsion classes of finite modules and Tors A for
torsion classes of arbitrary modules. For an interval [u,s] the common core
is defined by Hom(s,Y)=Hom(Y,u^⊥)=0 on finite tests.

### 109. Interpolation by a functorially finite torsion class

Status: proved/agent

Statement: For E-finite A over any field, the maximal intervals
avoiding all functorially finite torsion classes are precisely the
wide coatoms of corank at least two. An interval [a,b] avoids those
classes iff there exists 0≠M with Hom(b,M)=Hom(M,a^⊥)=0 for the
finite tests, equivalently iff there is a semibrick of |k|^ℵ₀
infinite modules simultaneously almost torsion throughout [a,b].
Equivalently finite modules exist with all these Hom dimensions
sublinear along a sequence of growing dimensions.

Evidence:

- [Finite estimates forcing wideness and the interpolation theorem](notes/2026-12-22-025235-interpolation-of-torsion-classes-by-functorially-finite-ones.md)

Dependencies: Claim 9, Claim 10, Claim 124

### 110. Two-sided tests and Hom across maximal intervals

Status: proved/agent

Statement: For each maximal interval I=[u,s] of Claim 109, let
D(I) be its common core. Every nonzero M∈D(I) of dimension μ
has Hom(X,M) of dimension μ for finite X outside s, and DY⊗_A M
of dimension μ for finite Y outside u^⊥. Each negative label of
s embeds with multiplicity μ and each positive label of u occurs
as a quotient with multiplicity μ. From any such M to any
nonzero member of D([v,r]) there is a nonzero finite-rank map
iff u⊄r. The intersection pattern of the maximal intervals is
the semibrick complex on simultaneous representatives.

Evidence:

- [Arbitrary multiplicities and the finite-rank test](notes/2026-12-22-025519-two-sided-tests-and-orthogonality-in-common-cores.md)

Dependencies: Claim 109, Claim 124

### 111. Hasse components of the full torsion lattice

Status: proved/agent

Statement: For E-finite A the Hasse components are indexed by the
faces F, including the empty face, of the semibrick complex of
Claim 110 on one simultaneous representative per maximal interval.
The component is the ordered set of functorially finite torsion
classes in their finite common Hom-perpendicular W_F. Its closure
is the intersection J_F of the intervals in F, with both endpoints
in the component. Closure inclusion reverses the face order.
The link of F is the corresponding complex for W_F with identical
common cores. Finite components are exactly the maximal faces.

Evidence:

- [Components, cover paths and links of infinite semibricks](notes/2026-12-22-033932-hasse-components-of-all-torsion-classes-and-links-of-infinite-semibricks.md)

Dependencies: Claim 6, Claim 9, Claim 109, Claim 110, Claim 124

### 112. Directed sets of relative simples and ordinary join-irreducibility

Status: proved/agent

Statement: In any essentially small abelian length category,
a nonzero torsion class t is join-irreducible iff its minimal
nonzero torsion subobjects are directed under simultaneous
epimorphisms. Their lower sets for the quotient order are
a complete lattice quotient of [0,t]. In the absence of an
infinite antichain the maximal directed lower sets give a
finite canonical join among irredundant representations.

Evidence:

- [Lattice quotient, directed sets and maximal labels](notes/2026-12-22-035109-directed-sets-of-relative-simples-and-ordinary-join-irreducibility.md)

Dependencies: none

### 113. Canonical joins and meets by semibricks with infinite members

Status: proved/agent

Statement: For E-finite A, take the finite bricks and one
simultaneous infinite almost torsion brick for each maximal
interval of Claim 109. Finite quotients and left finite Hom
annihilators label exactly the ordinary join- and meet-
irreducibles respectively. Semibricks on these labels give
both canonical complexes for refinement among irredundant
representations and parametrize all torsion classes, with
order given by finite-rank maps. The permutation matching
the two labels of each semibrick acts by extended kappa in
each component. E-finiteness is equivalent to finite join
breadth, then equal to rank, or absence of infinite
irredundant joins.

Evidence:

- [Infinite labels and both notions of canonical join](notes/2026-12-22-035200-ordinary-join-irreducibles-and-canonical-semibricks-including-infinite-labels.md)

Dependencies: Claim 9, Claim 109, Claim 110, Claim 111, Claim 112

### 114. The kappa order as a lattice of wide subcategories of all modules

Status: proved/agent

Statement: The kappa order from Claim 113 on all torsion
classes is a complete atomistic lattice of height n, realized
under inclusion by coproduct-closed wide subcategories of all
modules, preserving intersections. Each is the product of an
Ind-extension with ordinary transfinite filtration categories
of infinite bricks. Each lower interval is the corresponding
lattice for its finite part times a finite Boolean lattice.
Gradedness is equivalent to brick-finiteness.

Evidence:

- [Inclusion, products, lattice operations and chain lengths](notes/2026-12-22-035506-the-kappa-order-as-a-lattice-of-wide-subcategories-of-all-modules.md)

Dependencies: Claim 9, Claim 102, Claim 111, Claim 113, Claim 124

### 115. Ordinary irreducibles via joint Hom tests on almost torsion semibricks

Status: proved/agent

Statement: For any finite-dimensional algebra over any field
a torsion class is meet-irreducible iff on its nonempty
almost torsion semibrick any two nonempty Hom tests from
finite sources hold at a common member. Then every countable
list works. Every individual finite annihilator there is
meet-irreducible even without this hypothesis. This classifies
ordinary join-irreducibles by semibricks on the opposite
side, up to equality of finite tests. For countably generated
classes one brick suffices, infinite in the non-complete case.

Evidence:

- [Joint Hom tests, countable realization and a boundedness criterion](notes/2026-12-22-040104-ordinary-irreducibles-via-joint-hom-tests-on-almost-torsion-semibricks.md)

Dependencies: Claim 112

### 116. Torsion lattices inside restriction fibers and their assembly

Status: proved/agent

Statement: Over any finite-dimensional algebra the interval
from Gen t to the torsion class generated together with a set
of infinite almost torsion modules at t is the torsion lattice
of their transfinite filtration category. In E-finite type take
at each maximal interval I=[u,s] simultaneous
almost torsion families Ext¹-orthogonal in both directions
to s∩u^⊥. The resulting intervals form a sublattice closed
under all joins, with order given by traces and comparisons
on shared factors. Every wide category in Claim 114 occurs
as the category of a wide interval of large torsion classes.

Evidence:

- [Local interval, comparison, intersections and wide intervals](notes/2026-12-22-040808-large-torsion-classes-generated-by-infinite-simples-over-the-finite-lattice.md)

Dependencies: Claim 102, Claim 110, Claim 111, Claim 113, Claim 114, large-torsion-fibers:1

### 117. Completely irreducible large torsion classes inside a single brick

Status: proved/agent

Statement: For any one infinite almost torsion G in E-finite
type every set-sized poset embeds into the completely join-
irreducibles strictly between Gen j(G) and the lower cover
of Tors G. At any infinite dimension μ at least the size of
the poset there are |k|^μ mutually Hom-orthogonal realizations
by bricks with the same dual and finite tests in both directions.
The interval also contains a descending ordinal class chain in
ZFC. Single generation throughout is equivalent to full
Vopěnka's principle. The same assertions hold relative to the
original restriction fiber.

Evidence:

- [Lowering operators, orthogonal embeddings and two kinds of irreducibles](notes/2026-12-22-040929-arbitrary-orders-of-completely-irreducible-large-torsion-classes-inside-one-brick.md)

Dependencies: Claim 116, Claim 125, lpac-implications:27, lpac-implications:20

### 118. Collapsing every cover in a torsion interval

Status: proved/agent

Statement: For E-finite A and every torsion interval [a,b],
the least ordinary congruence contracting all its covers
gives the lower sets of a finite poset of height at most two.
Its two levels are the infinite labels lost from a and gained
at b, ordered by existence of nonzero finite-rank maps from
the incoming brick to the outgoing brick. For complete
congruences the corresponding quotient is always a singleton.

Evidence:

- [The quotient map and its fibers](notes/2026-12-22-045642-the-lattice-quotient-collapsing-every-cover-in-a-torsion-interval.md)

Dependencies: Claim 109, Claim 111, Claim 112, Claim 113

### 119. Automatic continuity of all finite quotients of the torsion lattice

Status: proved/agent

Statement: Over every field E-finiteness is equivalent separately
to all ordinary congruences of tors A being complete, closed or
arrow-determined, and to continuity of every finite lattice
quotient. In this case all quotients are profinite. Otherwise
for κ=max(|k|,ℵ₀) there are 2^{2^κ} different incomplete
congruences with the same finite quotient type contracting
the very same covers. Strict forcing increases endolength
over every field.

Evidence:

- [Size over the center, profinite separation and the ultrafilters](notes/2026-12-22-045906-automatic-continuity-of-torsion-lattice-quotients-over-every-field.md)
- [Finite completion of torsion observations](../ringel-brick-chain-filtrations/notes/2026-10-03-020536-core-finite-completion-proof.md)

Dependencies: Claim 104, ringel-brick-chain-filtrations:26

### 120. Pair filtrations and forcing in all intervals

Status: proved/agent

Statement: For any A over any field and interval J=[a,b] of
tors A, forcing in J is the transitive closure of the steps
B→C where B,D are orthogonal bricks in b∩a^⊥ and C is a
brick filtered by them with B occurring. Every brick of
b∩a^⊥ is built by such pairs starting from the labels common
to every maximal chain. In particular every nonsimple
brick of A is filtered by two smaller orthogonal bricks.

Evidence:

- [Lifting covers at a common endpoint and marking edges](notes/2026-12-22-050922-pair-filtrations-and-forcing-in-every-torsion-interval.md)

Dependencies: Claim 119

### 121. E-infinitude inside two-simple categories

Status: proved/agent

Statement: Over every field A is E-infinite iff two rank-two
wide subcategories are strictly nested, iff some such wide
has infinitely many bricks, iff mod A admits a full exact
embedding of mod R for a two-simple brick-infinite finite
dimensional algebra R, iff a continuous finite quotient of
tors A fails polygonality. For the least endolength d
with infinitely many bricks, one rank-two wide contains
infinitely many of these and one may take its subcategory
of intrinsic Loewy length at most d as the image.

Evidence:

- [The pair criterion and the rank-two algebra](notes/2026-12-22-051045-e-infinitude-in-a-wide-subcategory-on-two-simples.md)

Dependencies: Claim 1, Claim 9, Claim 10, Claim 119, Claim 120

### 122. Nonzero Hom detected by two semibricks per brick

Status: proved/agent

Statement: Over any field let R(B) be the positive simple
list of the torsion class generated by proper quotients
of B and L(B) its submodule dual. Nonzero Hom between
finite bricks is equivalent to a path of epimorphisms to
members of R followed by monomorphisms from members of L
at the respective vertices. Every minimum-rank nonzero
image can be used at the junction. The lists are finite
in E-finite type. In general one cannot always require
each step to lie in a rank-two wide category.

Evidence:

- [The path criterion and a correction to an auxiliary assertion on lattice surjections](notes/2026-12-22-154709-nonzero-hom-by-two-semibricks-of-proper-sections.md)
- [A rank-three obstruction with an infinite semibrick](notes/2026-12-22-154740-a-nonzero-map-of-bricks-without-a-rank-two-factorization-by-quotients-and-subobjects.md)

Dependencies: Claim 9, Claim 112

### 123. Mutual Hom-perpendicular pairs inside any image-closed subcategory

Status: proved/agent

Statement: For an arbitrary full image-closed subcategory
of finite modules the lattice of mutual Hom-perpendicular
pairs is weakly atomic, well-separated and completely
semidistributive. Its completely irreducible labels are
the bricks. It is the inverse limit of its complete
quotients keeping these labels up to a length bound.
The path criterion of Claim 122 works internally.
For E-finite ambient algebra the lattice is profinite,
with compact points parametrized by semibricks.

Evidence:

- [The Hom lattice, length bounds and paths](notes/2026-12-22-160208-mutual-hom-perpendiculars-in-image-closed-subcategories.md)

Dependencies: Claim 9, Claim 112, Claim 122

## Definable categories and large hearts

Use the maximal intervals I=[u,s] avoiding functorially finite
classes from Claim 109. Put W_I=s∩u^⊥. The finite left annihilator of
an arbitrary module M is the class of finite X with Hom(X,M)=0.

### 124. Global classification by maximal proper wide intervals

Status: proved/agent

Statement: For E-finite A, finite annihilators s of infinite almost
torsion modules correspond bijectively to maximal proper wide intervals
I=[u,s] of wide corank ≥2. Each occurs precisely on I. For each upper
brick G at s there is a fixed quotient D_G∈Ind W_I. At t∈I the
preimages H_t(G) of the Gen t radicals in D_G list the types at s_H=s
without repetitions. Hom among all versions is given by inclusions of
these radicals. For Y∈Ind W_I the space Ext¹(Y,H_t(G)) identifies with
Hom(Y,G/H_t(G)). Summed over all infinite almost torsion source types
at t with other annihilators, its k-dimension is at most countable.

Evidence:

- [The transport formula and ordinary first extensions](notes/2026-12-22-020426-transport-of-infinite-bricks-across-a-maximal-wide-interval.md)

Dependencies: Claim 101

### 125. The center field of an infinite semibrick

Status: proved/agent

Statement: For E-finite A and one family of Claim 124 at t∈I, the
center of its pure transfinite filtration category is a finite field
extension L/k, isomorphic to the endomorphism ring of each simple of
minimum endomorphism dimension. It is independent up to isomorphism
of t∈I. Its degree divides d of Claim 100. For such a minimizing K
there are arbitrarily large finite L-stable submodules X⊆K with
every A-map X→K commuting with L.

Evidence:

- [Finite tests with division rings and the central action](notes/2026-12-22-021141-the-field-of-an-infinite-semibrick-and-the-center-of-its-pure-filtrations.md)

Dependencies: Claim 100, Claim 102, Claim 124

### 126. A hereditary category independent of the pair in a wide interval

Status: proved/agent

Statement: For E-finite A let B(t) consist of the modules whose shifts
in H_t have only shifted subquotients, with all induced sequences pure
and all simple subquotients infinite. It is hereditary Grothendieck
with Ext¹ equal to pure Ext¹, and splits as the product of its factors
B_s(t) for one annihilator s. The factor has center L of Claim 125.
Its nonzero objects have the same finite submodule types. Over I=[u,s]
these factors are equivalent by universal extensions by Ind W_I going
up to s and torsion radicals coming down, with the same full image
closed under subobjects and quotients in the localization at I.

Evidence:

- [The maximal category with purity on subquotients](notes/2026-12-22-021523-the-largest-subcategory-with-pure-heart-subquotients.md)
- [Transport by universal extensions and radicals](notes/2026-12-22-021703-pure-transport-and-universal-extensions-by-a-wide-subcategory.md)

Dependencies: Claim 102, Claim 124, Claim 125

### 127. Definable subcategories at every torsion pair

Status: proved/agent

Statement: For any A and wide interval J=[a,b] through t put
ℰ(J)={Y∈Mod A: Hom(b,Y)=Ext¹(a^⊥,Y)=0} with finite tests.
These are all definable subcategories of ℰ([t,t]), anti-isomorphic
to wide intervals through the restriction of t to A/tA. The opposite
coherent test category is the corresponding small tilted heart
quotient over A/tA.
E-finiteness is equivalent to finiteness of every such lattice,
also to ACC or DCC on each. Brick-finiteness is equivalent to every
nonzero member at every t having a nonzero finite direct summand.

Evidence:

- [The two tests, Serre quotients and finiteness criteria](notes/2026-12-22-065108-relative-injectives-and-all-definable-subcategories-through-a-torsion-pair.md)

Dependencies: Claim 9, Claim 109

### 128. Annihilator of an infinite label and the corank of its interval

Status: proved/agent

Statement: For E-finite A and I=[u,s] maximal avoiding functorially
finite classes, every infinite almost torsion module with finite
left Hom annihilator s at t∈I has the same annihilator ideal J_I,
as does every sufficiently large negative at s or positive at u.
The quotients retaining I are exactly A/J with J⊆J_I. They retain
both lists, the corank and the ordered group at the simple Serre
quotient. Only ordinary simples can be lost from the wide simple
list. Unbounded multiplicity of a wide simple at s is equivalent
to its occurrence as a quotient of arbitrarily large negatives.

Evidence:

- [Annihilator ideals and multiplicities of wide simples](notes/2026-12-22-073844-annihilator-ideals-of-infinite-labels-and-corank-under-algebra-quotients.md)

Dependencies: Claim 109, Claim 110, Claim 111, Claim 126

### 129. A least definable category for both lists of finite modules

Status: proved/agent

Statement: For E-finite A over any field and I=[u,s] of Claim 128
there is a common least nonzero definable category 𝓜_I in each
of two classes in the common core. The first requires all finite
submodules to embed in negatives at s, the second all finite
quotients to be quotients of positives at u. Nonvanishing there
of a coherent test is equivalent to having an element at a negative
surviving all embeddings into negatives, or dually at a positive.
It forces at least linear growth on both lists of long labels.
All nonzero finitely presented objects of the ind-category of
tests have the same superdecomposable injective envelope, also
for the opposite category of tests.

Evidence:

- [The least category and surviving elements](notes/2026-12-22-080217-the-least-definable-category-with-the-finite-submodules-of-an-infinite-brick.md)
- [A countable collection of spaces of maps and the envelopes](notes/2026-12-22-081210-one-envelope-for-all-coherent-tests-of-the-least-definable-category.md)

Dependencies: Claim 110, Claim 126, Claim 127, Claim 128

### 130. The least definable category with prescribed finite submodules

Status: proved/agent

Statement: For an artin algebra the fiber of sub on definable categories
over an additive submodule-closed C in finite modules is an interval.
Its least member G(C) is generated by the critical modules. Both the
critical modules and the split injectives are invariant throughout the
fiber. A coherent test vanishes on G(C) iff its values on C can be
killed by finite embeddings there. For C minimal infinite in Ringel's
sense, G(C) is the unique minimal nonzero definable category within
Def C having no nonzero finite member. At the infinite labels of
Claim 129 one has G(Sub N)=𝓜_I.

Evidence:

- [The fiber, critical points and the finite embedding test](notes/2026-12-22-082857-least-definable-categories-with-prescribed-finite-submodules.md)

Dependencies: Claim 129

### 131. Arbitrary module categories and maximum semibricks with one envelope

Status: proved/agent

Statement: For the category 𝓜_I of Claim 129, let L be the center
field of Claim 125 and δ the least dimension of a nonzero member.
Then δ is ℵ₀ or max(ℵ₀,|k|). Fix μ≥δ and κ=|k|^μ. For every
μ-generated L-algebra its module category admits κ mutually
Hom-orthogonal fully faithful colimit-preserving exact embeddings
in Mod A with values in 𝓜_I and all sequences pure. There are
κ Hom-orthogonal modules of dimension μ between the same two
L-bricks by pure inclusions, with independently prescribed
nonzero endomorphism L-algebras of dimension ≤μ and pure and
ordinary first-extension dimensions κ at every ordered pair.
They have the same dual, the same superdecomposable pure-injective
envelope and isomorphic quotients by the lower brick. In particular
the dimensions of bricks in 𝓜_I are exactly the cardinals ≥δ and
the maximum size of a semibrick in each is attained.

Evidence:

- [Action matrices, independent extension parameters and common inclusions](notes/2026-12-22-150144-universal-module-categories-and-maximum-semibricks-in-one-minimal-definable-category.md)
- [Göbel–Simson, Corollary 1.3](https://link.springer.com/article/10.1007/BF02808185)
- [Realization with disjoint copies of the same negative](notes/2026-12-22-144504-the-least-dimension-and-universal-pure-embeddings-at-an-infinite-label.md)
- [A polynomial family in the other case](notes/2026-12-22-144243-rational-function-fields-and-the-least-dimension-in-a-minimal-definable-category.md)
- [The finite central action and two rings used for the embedding](notes/2026-12-22-145932-the-center-of-the-simple-corner-and-two-sources-of-pure-submodules.md)

Dependencies: Claim 117, Claim 125, Claim 129

### 132. Brick Brauer–Thrall criteria by products and two socles

Status: proved/agent

Statement: For any finite-dimensional algebra over any field, test
countable products of simple shifts at all finite-module torsion
pairs. Brick-finiteness is equivalent to essentiality of their
socles, also to transfinite filtrability by simples. E-finiteness
is equivalent to strict growth at the second socle whenever the
first is proper, also to failure of transfinite filtrability for
the countable power of every infinite simple shift. In E-infinite
type a product of distinct finite types can leave just a sum of
generic bricks shifted after the first layer.

Evidence:

- [The two criteria and the product on a curve](notes/2026-12-22-085231-brick-brauer-thrall-tests-by-the-first-two-socles-of-products.md)

Dependencies: Claim 9, Claim 101, Claim 102, Claim 104, Claim 124

### 133. Finite algebras acting on both lists at an infinite label

Status: proved/agent

Statement: At every I=[u,s] maximal avoiding functorially finite
classes for E-finite A over any field, start at B=A/J_I. In the
algebra of germs on the positive labels of u and negative labels
of s the finite stages C with C/B∈u and D(C/B)∈s^⊥ enlarge strictly
and are closed under sums. Each acts faithfully on every sufficiently
long member of either list. Its simples restrict to the two lists
or to simples of W=s∩u^⊥.

Evidence:

- [The label tests and the finite enlargement argument](notes/2026-12-22-090839-finite-algebras-acting-on-both-lists-at-a-maximal-interval.md)

Dependencies: Claim 9, Claim 109, Claim 128, Claim 150

### 134. A ring epimorphism with a least nonzero ideal of finite codimension

Status: proved/agent

Statement: In Claim 133 the minimum dimension of stage simples
outside W tends to infinity along any strictly increasing sequence.
Its union F equals the union of all stages, is countably dimensional
and receives a ring epimorphism from A. On restriction F-modules
have no maps from u or to s^⊥. F has a least nonzero ideal K,
idempotent of finite codimension, annihilating the finite modules.
Every infinite simple is faithful. The opposite construction gives
Fᵒᵖ. For W=0 the ring is simple.

Evidence:

- [Excluding bounded labels and identifying the ideals](notes/2026-12-22-090950-the-operator-algebra-at-an-infinite-label-and-its-finite-quotient.md)

Dependencies: Claim 133, Claim 150

### 135. The Gabriel filtration of every large tilted heart

Status: proved/agent

Statement: For E-finite A any large HRS heart induced from a
finite-module torsion pair or any finite-type localization
of it is either the module category
of a finite-dimensional algebra or has |k|^ℵ₀ simple types after
every countable number of Gabriel steps, starting at zero. In
the latter case it has no Gabriel dimension and the first
stationary step is ω₁ for countable or algebraically closed k,
at most max(ℵ₀,|k|)⁺ in general. The second case holds for
the categories in Claim 126 and for every heart at a pair that
is not functorially finite.

Evidence:

- [Cardinalities and the stationary ordinal](notes/2026-12-22-101134-the-first-stationary-step-of-the-gabriel-filtration.md)

Dependencies: Claim 101, Claim 126

### 136. Small atoms and chain conditions characterize E-finiteness

Status: proved/agent

Statement: A is E-finite iff every atom of every small tilt
is represented by a simple, equivalently every noetherian
object in every such tilt has finite length. In that case in
every Serre subquotient all artinian objects also have finite
length, each atom has a largest monoform brick and each object
has a finite essential socle or contains arbitrarily many
copies of a common nonzero object which can vary with the bound.

Evidence:

- [The small heart and all Serre subquotients](notes/2026-12-22-110410-small-atoms-essential-socles-and-chain-conditions-on-tilted-hearts.md)
- [Equivalences and the converse by a noetherian heart](notes/2026-12-22-110545-one-generic-atom-built-from-finite-bricks-and-a-wide-subcategory.md)

Dependencies: Claim 9, Claim 101

## Finite quotients and wide subcategories

### 137. Opposite flags

Status: proved/agent

Statement: In the exact category D(A) of pairs (X,Yᵒᵖ) with [X]=[Y],
the simples are precisely diagonal bricks iff A is E-finite.
Then every pair has opposite flags with matching brick factors.
Every cut stays inside any wide containing both entries. For
distributive entries the cuts form a distributive lattice and all
composition series have the same brick multiset.

Evidence:

- [Opposite flags and the order on occurrences](notes/2026-12-22-060022-opposite-filtrations-and-simple-pairs.md)

Dependencies: Claim 9

### 138. The commutative monoid of semibricks with multiplicities

Status: proved/agent

Statement: For any essentially small abelian length category impose
direct sum additivity and L=H(L,d)+2 im d for d²=0 on object
classes. The resulting monoid P has unique normal forms given by
finite semibricks with multiplicities. Its faces are the wides, with
cancellative quotients their composition monoids. P(A) maps by the
diagonal to M(D(A)), surjectively iff A is E-finite, then
isomorphically. In that case addition takes wide join and adds
ordinary composition classes.

Evidence:

- [Confluent reductions, faces and cancellation](notes/2026-12-22-060107-a-commutative-monoid-of-semibricks-with-multiplicities.md)

Dependencies: Claim 9, Claim 137

### 139. Wide subcategories under a finite bound on the simple types

Status: proved/agent

Statement: In an abelian length category take a finite list D of
bricks containing the simples and closed under brick subquotients.
Suppose each semibrick in D has independent classes. The wides
with simples in D form a finite lattice graded by rank. Above W
the wides in which W is sincere form a polytope face lattice or
a singleton. Each cover either refines in this lattice or adjoins
one orthogonal brick to the simple list.

Evidence:

- [The local equal-class argument and the two types of covers](notes/2026-12-22-123830-finite-lattices-of-wide-subcategories-under-a-section-bound.md)

Dependencies: Claim 9, Claim 10

### 140. CL-shellability and the spheres indexed by sincere semibricks

Status: proved/agent

Statement: The lattice of Claim 139 is CL-shellable, in particular
for every length cutoff for E-finite A over any field and for
the entire wide lattice of any brick-finite algebra. For W<V
of rank difference d the open interval is homotopy equivalent
to a wedge of (d−2)-spheres, one per allowed semibrick containing
the W-simples and sincere in V. These index the descending chains.
The homotopy description holds also for the full E-finite poset.

Evidence:

- [Ordering refinements by height and adjunctions by length](notes/2026-12-22-123937-a-recursive-atom-ordering-for-wide-subcategories-and-sincere-semibricks.md)

Dependencies: Claim 9, Claim 10, Claim 139

### 141. A convex ear decomposition for every wide interval poset

Status: proved/agent

Statement: In Claim 139 the order complex of every open interval
(W,V) of rank difference at least two has a convex ear decomposition.
The pieces are the chains with each fixed set of adjoined bricks,
including subchains. Each embeds in the subdivided boundary of an
iterated pyramid over a refinement polytope. The pieces persist
through the length cutoffs in E-finite type. In particular each
finite interval complex in this construction is doubly Cohen–Macaulay.

Evidence:

- [The product, boundary test and order of the pieces](notes/2026-12-22-124758-a-convex-ear-decomposition-of-wide-interval-posets-by-semibricks.md)

Dependencies: Claim 139, Claim 140

### 142. Finite quotients by nested semibricks

Status: proved/agent

Statement: For E-finite A over any field, finite lattice quotients
q of tors A are indexed by finite forcing lower sets D of retained
bricks. The binuclear intervals contained in q([a,b]) correspond
to S⊆T for semibricks T in D∩b∩a^⊥. Here T labels the lower
covers of the top relative to q([a,b]) and S those within the
interval. All are images of numerical wide intervals, with S
exactly the retained stable types.

Evidence:

- [The finite model and its face counts](notes/2026-12-22-140536-finite-quotients-and-their-faces-labelled-by-nested-semibricks.md)

Dependencies: Claim 119, Claim 120

### 143. Indecomposable polytopes of bricks and a characterization of E-finiteness

Status: proved/agent

Statement: Over every field E-finiteness is equivalent to realizing
each continuous finite quotient of tors A as the graph of a lattice
polytope in K₀(mod A) with edge directions the brick classes oriented
upwards. Then every finite quotient is realized by summing canonical
Minkowski indecomposable polytopes of its retained bricks, which
give an integral basis of virtual deformations modulo translation.
The nonempty faces are the binuclear intervals of Claim 142 ordered
by containment, with dimension |S|.

Evidence:

- [Triangular coordinates by minimum jump per label](notes/2026-12-22-140202-edge-lengths-from-brick-labels-and-a-triangular-construction-of-polytopes.md)
- [Construction by semibrick filtrations and the converse](notes/2026-12-22-140719-one-indecomposable-lattice-polytope-per-brick-for-all-finite-torsion-quotients.md)

Dependencies: Claim 9, Claim 10, Claim 104, Claim 119, Claim 142

### 144. Compactness for simultaneous membership in IE-closed subcategories

Status: proved/agent

Statement: For E-finite A of positive rank n and any family of
IE-closed subcategories H_i=b_i∩a_i^⊥, suppose intersections of
at most max(n,2n−2) members contain infinitely many brick types.
Equivalently, there is one sequence of growing bricks in each H_i
eventually, or one I=[u,s] of Claim 109 with a_i⊆s and u⊆b_i
for all i and either every b_i⊈s or every u⊈a_i. The sequence
can then use monomorphisms or backward epimorphisms respectively.
Existence of an eventual sequence given infinite brick lists in
every finite intersection characterizes E-finiteness, even on
families of wide subcategories.

Evidence:

- [Compactness, the finite bound and converses](notes/2026-12-22-142114-a-compactness-and-brauer-thrall-theorem-for-arbitrary-families-of-ie-closed-subcategories.md)

Dependencies: Claim 9, Claim 109, Claim 113

### 145. A Brauer–Thrall criterion for every IE-closed subcategory

Status: proved/agent

Statement: Let H be any IE-closed subcategory for E-finite A
over any field. Infinitely many brick types in H are equivalent
to an infinite brick in the filtered-colimit closure of H or of
DH, and to a nonzero member of Def H without nonzero finite-rank
endomorphisms. Otherwise the maximum finite brick dimension in H
bounds the least positive endomorphism rank throughout Def H.
The minimal categories of Claim 129 in Def H and in Def(Br H)
are the same, indexed by the intervals satisfying Claim 144 for H.

Evidence:

- [Two directions, the rank bound and the full Hom lists](notes/2026-12-22-142114-a-compactness-and-brauer-thrall-theorem-for-arbitrary-families-of-ie-closed-subcategories.md)

Dependencies: Claim 110, Claim 129, Claim 144

## Strict separation in a minimum-rank model

Over a fixed algebraically closed field, take a pair (B,K) satisfying the
test in [Claim 71](#71-the-equal-class-test-in-a-lower-torsion-interval)
with infinitely many bricks in K. Minimize rank n, then the dimension of
basic B. Use left modules and k-duality D. Choose t, f and θ as in Claim 71
and put p(X)=|θ[X]|. Global E-finiteness of B is unknown.

### 146. Ordinary filtrations at a weight cutoff

Status: proved/agent

Statement: The values p(X) tend to zero on labels of growing length. Retain
labels with p≤r for sufficiently small r>0. The positives with no proper
retained positive label quotient and negatives with no proper retained
negative sublabel are the exact simples of an image- and extension-closed
category V∩L^⊥ with functorially finite endpoints L⊂t⊂V. They filter this
category, which contains exactly the retained labels among labels. Their n to
2n−2 classes generate the integral lattice.

This also holds at any non-functorially finite torsion pair for rank-three
E-finite A. The count returns to three infinitely often. It stays three
eventually iff one sign eventually forms a single chain, equivalently iff the
length procedure of Claim 94 eventually has three maxima using positive
rationally independent simple lengths. Then both procedures advance the same
three chains.

Evidence:

- [Both signs and long labels](notes/2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md#inputs-on-the-labels)
- [Ordinary filtrations of the entire tail at a weight cutoff](notes/2026-12-16-095556-ordinary-filtrations-of-the-entire-tail-at-a-weight-cutoff.md)
- [Two unit coefficients in every weight quadrilateral](notes/2026-12-16-144908-two-unit-coefficients-in-every-weight-quadrilateral.md)
- [A fixed plane through each run of weight quadrilaterals](notes/2026-12-16-145820-a-fixed-plane-through-each-run-of-weight-quadrilaterals.md)
- [Three chains and synchronization of length and weight cutoffs](notes/2026-12-16-152006-three-chains-and-synchronization-of-length-and-weight-cutoffs.md)
- [Every rank-three length procedure returns to a triangle](notes/2026-12-12-185456-every-rank-three-length-procedure-returns-to-a-triangle.md)

Dependencies: Claim 4, Claim 69, Claim 71, Claim 94

### 147. The interval limit and the dichotomy for its simples

Status: proved/agent

Statement: Take nested cofinal faithful classical intervals Lᵢ⊂t⊂Vᵢ with Lᵢ
increasing to t and Vᵢ^⊥ increasing to f. For the natural operator algebras Sᵢ
on Vᵢ∩Lᵢ^⊥ put R=colim Sᵢ under restriction. Then B⊆R, R is
infinite-dimensional and the map on projective K₀ is an isomorphism. R is the
algebra of natural endomorphisms of the forgetful functor on 𝒳=t^⊥∩{}^⊥f in
B-Mod.

Either the least dimension of an Sᵢ-simple tends to infinity (escape), or all
simples remain simple under restriction on a tail (stabilization). In the
latter case the semisimple quotients on that tail agree with R/rad R. All
relative simples for the induced torsion pairs on that tail lift uniquely to R
with all maps between them.

Evidence:

- [Escape or stabilization of all interval simples at a strict cut](notes/2026-12-12-205617-escape-or-stabilization-of-all-interval-simples-at-a-strict-cut.md)
- [Positive quadratic values tending to zero on the interval images](notes/2026-12-12-210451-positive-quadratic-values-tending-to-zero-on-the-interval-images.md)
- [Recovering the interval limit from all modules at the cut](notes/2026-12-16-104326-recovering-the-interval-limit-from-all-modules-at-the-cut.md)

Dependencies: Claim 70, Claim 71

### 148. The ring epimorphism to the interval limit under escape

Status: proved/agent

Statement: Escape in Claim 147 is equivalent to existence of a nonzero L in the
filtered colimit closure of t with pd_B L≤1 and Ext¹_B(L,t)=0. Under escape, L
can be chosen countably dimensional and B→R is initial among ring maps
inverting the differential of its length-one projective resolution. This
injective ring epimorphism satisfies Tor₁ᴮ(R,R)=0 and identifies R-Mod with 𝒳
by restriction. R has no nonzero finite-dimensional modules. On either side of
any nonzero quotient Q of R one has dim Hom_Q(M,Y)=dim Y for nonzero finitely
presented M and arbitrary Y.

Evidence:

- [Correction to the short-extension argument for torsion intervals](notes/2026-12-12-202328-correction-to-the-short-extension-argument-for-torsion-intervals.md)
- [A locally finite ring epimorphism from a minimum-rank torsion-class model](notes/2026-12-07-065515-a-locally-finite-ring-epimorphism-from-a-minimum-rank-torsion-class-model.md)
- [No finite modules in the epimorphic extension of the minimal model](notes/2026-12-07-070703-no-finite-modules-in-the-epimorphic-extension-of-the-minimal-model.md)
- [The state simplex and finitely presented modules at a strict cut](notes/2026-12-12-064243-the-state-simplex-and-finitely-presented-modules-at-a-strict-cut.md)
- [A torsion module and propagation of escape](notes/2026-12-16-061809-a-torsion-module-giving-an-exact-functor-and-propagation-of-escape.md)
- [Inverting one countable presentation and taking the trace in the large heart](notes/2026-12-16-071710-inverting-one-countable-presentation-and-taking-the-trace-in-the-large-heart.md)

Dependencies: Claim 70, Claim 71, Claim 147

### 149. Stabilization and projectively trivial maps

Status: proved/agent

Statement: Let h=f[1]∗t be the tilted heart in the bounded derived category of
finite B-modules and H=Ind h the large heart. Let 𝒫 be the ideal of maps in h
lifting through every epimorphism onto their target. In H the sum of the
images of 𝒫 into B[1] is R/B with quotient R[1]. Stabilization is equivalent
to nilpotence of 𝒫 and to 𝒫(−,X)=0 for some nonzero X∈h. For X=T∈t or X=U[1]
with U∈f, this vanishing means that T or U respectively admits an R-action.
Under escape 𝒫 is nonzero and idempotent. Every proper subideal of 𝒫 is
nilpotent in either case.

Evidence:

- [Projectively trivial maps in the finite tilted heart and the interval limit](notes/2026-12-13-024816-projectively-trivial-maps-in-the-finite-tilted-heart-and-the-interval-limit.md)
- [An adjoint pair and idempotence of the lifting ideal](notes/2026-12-16-005006-an-adjoint-pair-and-idempotence-of-the-lifting-ideal.md)
- [Long products and proper subideals of the lifting ideal](notes/2026-12-16-113416-long-products-and-proper-subideals-of-the-lifting-ideal.md)

Dependencies: Claim 71, Claim 147

## The simple target and the tilted heart

Continue with the minimum-rank model of the preceding section. The conclusions below
apply in both cases of Claim 147 unless a case is specified. A stage of F is a
finite-dimensional subalgebra S containing B with S/B∈t on the left and
D(S/B)∈f for the dual of the right module.

### 150. A simple epimorphic target from operators on long labels

Status: proved/agent

Statement: There is an injective ring epimorphism B→F to an
infinite-dimensional simple locally finite algebra inducing an isomorphism on
projective K₀. Every left F-module restricts into 𝒳. On either side every
nonzero finitely presented F-module M is a generator with a nonzero finitely
generated projective summand and dim Hom_F(M,Y)=dim Y for every Y.

F is an increasing union of stages of rank n. Their simples restrict to labels
and their minimum dimension tends to infinity. Every sufficiently long label
lifts uniquely and faithfully at each fixed stage. The canonical map R→F over
B has finite image under stabilization and induces R/rad R≅F under escape.

Evidence:

- [An injective epimorphism to a simple algebra from operators on long labels](notes/2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
- [Long labels generate each stage lattice and repair the rank comparison](notes/2026-12-13-050212-long-labels-generate-each-stage-lattice-and-repair-the-rank-comparison.md)
- [The state simplex and finitely presented modules at a strict cut](notes/2026-12-12-064243-the-state-simplex-and-finitely-presented-modules-at-a-strict-cut.md)

Dependencies: Claim 70, Claim 71, Claim 147

### 151. Simple objects of the large tilted heart

Status: proved/agent

Statement: Shifting by one identifies simple left F-modules with simple
objects of H. The shifted F-modules are closed under subobjects and quotients
in H. For 0≠X∈h the module H⁻¹(F⊗ᴸ_B X) is nonzero finitely presented with a
nonzero projective summand. For every F-module Y one has dim Hom_H(X,Y[1])=dim
Y. For all sufficiently long labels W of either sign one has dim
Hom_D(B)(X,W[1])≥c_X dim W for some c_X>0, with D(B) the derived category.

Evidence:

- [Subobjects, quotients and two lengths in the tilted heart](notes/2026-12-12-235028-subobjects-quotients-and-two-lengths-in-the-tilted-heart.md)
- [All simples of the tilted heart from the algebra of operators on long labels](notes/2026-12-12-220841-all-simples-of-the-tilted-heart-from-the-algebra-of-operators-on-long-labels.md)

Dependencies: Claim 149, Claim 150

### 152. Continuum many pairs of flat simple modules

Status: proved/agent

Statement: There are flat simple left and right F-modules G_s,H_s indexed by
infinite binary sequences, with H_s⊗_B G_t≅H_s⊗_F G_t of k-dimension one for
s=t and zero otherwise. On restriction the G_s are increasing unions of
negative wall labels. Given any sequence of positive labels in K of unbounded
lengths, the H_s can simultaneously be taken as increasing unions of duals
from subsequences of that sequence.

Evidence:

- [Maps across lower walls, free paths and approximation by earlier bricks](notes/2026-12-12-170058-maps-across-lower-walls-free-paths-and-approximation-by-earlier-bricks.md)
- [Paired flat simple modules and prescribed composites](notes/2026-12-12-161135-paired-flat-simple-modules-and-prescribed-composites-at-a-strict-cut.md)
- [Construction without the escape hypothesis](notes/2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md#consequences)
- [Wall labels and continuum many mutually orthogonal tensor pairings](notes/2026-12-16-024343-wall-labels-and-continuum-many-mutually-orthogonal-tensor-pairings.md)

Dependencies: Claim 150

### 153. Linear growth of first extensions in both directions

Status: proved/agent

Statement: For either prescribed sign there are arbitrarily long negative
labels V such that dim Hom_B(V,W), dim Ext¹_B(V,W) and dim Ext¹_B(W,V) are all
at least c_V dim W for every sufficiently long label W of that sign, with
c_V>0. The same holds for arbitrarily long positive V with Hom reversed. One
may require V to admit any one prescribed stage. If Tor₁ᴮ(F,F)=0 then F has
projective dimension at least two over B on each side.

Evidence:

- [Linear growth of first extensions in both directions on labels](notes/2026-12-16-162934-linear-growth-of-first-extensions-in-both-directions-on-labels.md)

Dependencies: Claim 150, Claim 151

### 154. States and least matrix ranks on the simple target

Status: proved/agent

Statement: In the coordinates of B the normalized state space of the ordered
projective K₀ of F is the simplex J obtained by intersecting the closures of
the dimension-normalized composition vectors of nonzero objects of t and f.
Its linear span meets ℚⁿ only at zero. The positive cone consists of zero and
weights strictly positive on J. Each μ∈J has a least normalized Sylvester
matrix rank on F inducing μ. On each matrix this rank is affine in μ and is
the limit over the stages of the sum of the ranks on their simples, weighted
by μ on the corresponding induced projective covers.

Evidence:

- [An injective epimorphism to a simple algebra from operators on long labels](notes/2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
- [Long labels generate each stage lattice and repair the rank comparison](notes/2026-12-13-050212-long-labels-generate-each-stage-lattice-and-repair-the-rank-comparison.md)
- [Ranks on the simple target and limits along negative labels](notes/2026-12-13-002435-ranks-on-the-simple-target-and-limits-along-negative-labels.md)

Dependencies: Claim 150

### 155. Exact functors on the finite tilted heart

Status: proved/agent

Statement: In B-Mod the modules Z with pd_B Z≤1, Ext¹_B(Z,t)=0 and
Hom_B(Z,f)=0 form a minimal nonzero definable category 𝒟. The assignment
Z↦(X↦H⁰(DX⊗ᴸ_B Z)) identifies 𝒟 with the category of contravariant exact
k-linear functors on h to vector spaces, with inverse evaluation at DB. The
nonzero members of 𝒟 have the same finite submodules and finite quotients up
to isomorphism. Derived factorization through any one of them gives exactly 𝒫
on h. Induction sends 𝒟 to flat F-modules of projective dimension at most one.
Under escape every countably generated flat F-module arises this way from a
countably dimensional member.

Evidence:

- [The minimal definable category of exact functors at the cut](notes/2026-12-16-113110-the-minimal-definable-category-of-exact-functors-at-the-cut.md)
- [Flat modules from exact functors and a self-orthogonal pair](notes/2026-12-16-205705-flat-modules-from-exact-functors-and-a-self-orthogonal-pair.md)

Dependencies: Claim 148, Claim 149, Claim 150

### 156. A common injective envelope and the maximal left ring of quotients

Status: proved/agent

Statement: The heart h has no nonzero proper Serre subcategory. All its
nonzero objects have isomorphic injective envelopes I in H, with I≅I⊕I. For
Δ=End_H I the ring (Δ/rad Δ)ᵒᵖ is the maximal left ring of quotients of F. It
is simple and its regular module is isomorphic to its square. Set
Z=Hom_H(DB,I). An envelope inclusion DB→I generates a copy of F in F⊗_B Z.
Modulo the singular submodule this gives the injective envelope of the left
regular F-module. The induced map from Z onto this envelope has kernel (rad
Δ)Z.

Evidence:

- [Every injective gives the same ideal](notes/2026-12-16-060701-every-injective-gives-the-same-ideal-in-the-finite-tilted-heart.md)
- [The maximal left ring of quotients and a common injective envelope](notes/2026-12-16-225929-the-maximal-left-ring-of-quotients-and-a-common-injective-envelope.md)

Dependencies: Claim 149, Claim 150, Claim 151, Claim 152, Claim 154, Claim 155

### 157. Stability in the completion at an extreme state

Status: proved/agent

Statement: Complete F of Claim 150 in the least rank for an extreme state
of Claim 154. The completion C is simple von Neumann regular with center k
and centralizer of B equal to k. Each finitely generated right C-submodule
X of C^m stable under B satisfies θ[X]≤0 using rank dimensions. Equality
holds precisely for X=L⊗ₖ C with L a subspace of k^m.

Evidence:

- [Stability in the completion at an extreme state](notes/2026-12-20-044825-stability-in-the-completion-at-an-extreme-state.md)

Dependencies: Claim 150, Claim 151, Claim 154

### 158. Uniform subquadratic first extensions

Status: proved/agent

Statement: Along finite stages exhausting F in Claim 150,
(dim Hom_B(X,Y)+dim Ext¹_B(X,Y))/(dim X dim Y) tends uniformly to zero
on nonzero finite modules X,Y of the stage. In particular this holds for
labels of arbitrary signs as both lengths grow. For any unital map from
F⊗ₖFᵒᵖ into a von Neumann regular ring with a faithful normalized Sylvester
matrix rank, every derivation of B into that bimodule is inner with a
unique implementer.

Evidence:

- [Uniform subquadratic first extensions on the tail](notes/2026-12-20-045701-uniform-subquadratic-first-extensions-on-the-tail.md)

Dependencies: Claim 146, Claim 150, Claim 154

### 159. Uniform annihilation of double derivations on one side

Status: proved/agent

Statement: For each sufficiently late finite stage A⊂F of Claim 150
a single essential right ideal of F kills the image of HH¹(B,A⊗ₖF)
in HH¹(B,F⊗ₖF) by right multiplication on the first tensor factor.
The opposite assertion holds as well. If a derivation F→F⊗ₖF with
values on B in A⊗ₖA is outer, the sum in F/A of the images of positive
labels admitting A is infinite dimensional on both sides, using the
opposite cut for the right modules.

Evidence:

- [Uniform implementers and unbounded traces](notes/2026-12-20-064539-uniform-implementers-of-double-derivations-and-two-unbounded-traces.md)

Dependencies: Claim 150, Claim 151, Claim 176

### 160. Polynomial representations on the union of stages

Status: proved/agent

Statement: For B⊂F of Claim 150 over ℂ, restriction is fully
faithful for locally rational representations of F^× whose
slopes at the finite stages tend uniformly to zero. This
includes all modules for the span of simultaneous tensor
powers of a unit and its inverse in independent positions.
For the mth symmetric invariant algebras the resulting ring
epimorphism induces a split injection on projective K₀, from
rank binom(n+m−1,m) to the number of n-colored partitions of
m, where n is the rank of basic B.

Evidence:

- [The derivative on finite subspaces and the integral character computation](notes/2026-12-29-153620-polynomial-representations-on-the-union-and-growth-of-projective-ranks.md)

Dependencies: Claim 150, Claim 177

### 161. Finite presentations over the enveloping algebra of F

Status: proved/agent

Statement: In Claim 150 every finitely presented module over
Fᵉ=F⊗ₖFᵒᵖ satisfies exactly one of two conditions. It is finitely
generated on each side separately, or it generates Fᵉ-Mod.
An F-bimodule finitely presented on one side is finitely
generated on the other. The centralizer of the image of any
unital k-algebra map F→Mat_m(F) is finite-dimensional over k.

Evidence:

- [Bimodule dichotomy and the degree-two restriction kernel](notes/2026-12-29-201012-restriction-in-degree-two-and-finitely-presented-bimodules.md)

Dependencies: Claim 150

### 162. Endomorphisms of the simple target

Status: proved/agent

Statement: A unital k-algebra endomorphism of F is an automorphism
iff its action on projective K₀ has finite order, equivalently
iff it fixes a nonzero strict separator.

Evidence:

- [Sign tests and the finite-order criterion](notes/2026-12-29-201012-endomorphisms-of-the-simple-target-and-projective-classes.md)

Dependencies: Claim 150, Claim 154

## Estimates and transfer at finite stages

Continue with the minimum model and the stages of Claim 150.
A late stage means any stage containing a sufficiently large fixed one.
Use p(X)=|θ[X]| for objects on either side.

### 163. Two slope cutoffs on the simple target

Status: proved/agent

Statement: In Claim 150 let A(r)/B be the sum in F/B of the finite
subbimodules whose nonzero left and right quotients have slope >r for θ
and −θ respectively, using ordinary dimension. These finite stages exhaust
F as r decreases to zero. For C_A=(dim e_i A e_j) in B coordinates,
r dim A(r)→0 and 0<θᵀ C_{A(r)} θ=o(r). Thus (θᵀ C_{A(r)} θ) dim A(r)→0.

Evidence:

- [Two-sided slope cutoffs in the simple target](notes/2026-12-20-050612-two-sided-slope-cutoffs-in-the-simple-target.md)

Dependencies: Claim 71, Claim 150, Claim 154

### 164. Quantitative transfer near the separator

Status: proved/agent

Statement: In Claim 163 put A=A(3r). For integral g and s>0 with
‖g/s−θ‖∞≤r the induced presilting has endomorphism dimension o(r)s²,
uniformly as r↓0. This bounds the sum of squared multiplicities of
the indecomposable summands over B. There are no integral g with
‖g−sθ‖∞=O(1/s) along any sequence s→∞. If the common limiting regular
weight vector of F is nonzero, both positive and negative θ-slopes
of stable modules have absolute values (1+o(1))r at every scale r↓0.

Evidence:

- [Quantitative transfer in a neighborhood defined by all labels](notes/2026-12-20-052134-quantitative-transfer-on-a-neighborhood-defined-by-all-labels.md)
- [Endpoint identities and slope gaps](notes/2026-12-20-052942-the-two-endpoint-modules-at-a-maximal-stage.md)

Dependencies: Claim 150, Claim 163

### 165. A total slope cutoff and intervals of greater width

Status: proved/agent

Statement: In the minimum model over ℂ let D_r/B be the largest
subbimodule of F/B with the two strict signs and minimum total
bimodule slope greater than r, for left θ and right −θ on dual
classes. These finite stages exhaust F, r dim D_r tends to zero
and θᵀ C_{D_r} θ=o(r). Over D_r each classical full interval
of slopes straddling zero of width greater than r has D_r itself
as operator algebra. Restriction is fully faithful on intervals
of width at most r.

Evidence:

- [Balanced products and the total slope filtration](notes/2026-12-29-161257-filtration-by-total-bimodule-slope-and-transfer-at-shifted-weights.md)

Dependencies: Claim 70, Claim 150, Claim 163

### 166. A uniform estimate for every fixed test

Status: proved/agent

Statement: In the minimum model fix a nonzero object M in
h=f[1]∗t. For ordinary modules Y put q(Y)=p(tY)+p(fY), using
the torsion decomposition. There is a constant C_M with
dim Y ≤ C_M(q(Y)+min(hom_D(M,Y[1]),hom_D(Y,M))) for every Y,
where hom_D denotes dimension in the bounded derived category.
As q(X)/dim X and q(Y)/dim Y both tend to zero, the sum
hom_B(X,Y)+ext¹_B(X,Y) is o(dim X dim Y).

Evidence:

- [Growth for fixed tests and for two varying arguments](notes/2026-12-29-135725-linear-growth-for-fixed-tests-in-the-tilted-heart.md)

Dependencies: Claim 150, Claim 153, Claim 158

### 167. Induction and a tilting module over the endomorphism ring

Status: proved/agent

Statement: In Claim 150 fix a sufficiently long negative label U.
For every sufficiently late stage A let H be A⊗_B U or its torsion-free
quotient and Γ=End_A H. Then A∈add H, the action A→End_Γ H is an
isomorphism and H is projective over Γ. The evaluation Γ⊗ₖU→H at the
unit is injective. Its cokernel together with H is a classical tilting
module of projective dimension at most one over Γ.

Evidence:

- [Induction of a fixed negative label](notes/2026-12-20-055917-induction-of-a-fixed-negative-label-at-every-late-stage.md)

Dependencies: Claim 150, Claim 170

### 168. The common modules of the two tilting hearts at every late stage

Status: proved/agent

Statement: At any sufficiently late stage S of Claim 150 put
J=ker(S⊗_B −), G=ker Hom_B(S,−), V={}^⊥G. Then J^⊥∩V is exactly
the category of ordinary modules filtered by restrictions of simple
S-modules. The multiplicities are unique. Let U_r and T_s denote
the negative and positive S-simples respectively. Each U_r has a
unique simple socle L_r in J^⊥∗J[−1] and each T_s a unique simple
top R_s in G[1]∗V. The L_r are pairwise distinct, as are the R_s.
The two matrices ([U_r:L_i])_{ir} and ([T_s:R_j])_{js} in the
respective hearts have inverses I−N and I−M with N,M nonnegative
integral nilpotent matrices.

Evidence:

- [Filtrations at every stage and the two inverses](notes/2026-12-29-124702-filtrations-at-every-stage-and-inverse-matrices-of-the-two-tilting-faces.md)
- [Exact approximations between the two tilting faces](notes/2026-12-29-124702-exact-approximations-between-the-two-tilting-faces.md)

Dependencies: Claim 150

### 169. Exact retraction and the two signs in the common category

Status: proved/agent

Statement: In Claim 168 write ℰ=J^⊥∩V. The intersections of ℰ with
t and f are filtered by the positive and negative labels admitting
S, respectively. Each filtration multiplicity on the S-simples is
the dimension of an exact functor on ℰ represented by a perfect
complex over B. Their sum is faithful on maps with source in t or
target in f. The kernel on all maps is a square-zero ideal.
If a B-map from a negative label to a positive label in ℰ fails
S-linearity, its cone is simple in the exact category G[1]∗J.
There is a faithful k-linear retraction from ℰ onto the additive
subcategory of stage simples with its split exact structure.
It preserves and reflects exact sequences and detects inflations
and deflations.

Evidence:

- [One sign at a time](notes/2026-12-29-130818-filtrations-by-labels-of-just-one-sign-at-every-stage.md)
- [The individual coordinates](notes/2026-12-29-130818-perfect-complexes-realizing-the-individual-stage-multiplicities.md)
- [Maps failing linearity](notes/2026-12-29-130818-opposite-label-maps-which-fail-linearity-over-a-stage.md)
- [The retraction and the section on functors](notes/2026-12-29-131434-a-faithful-exact-retraction-onto-the-additive-category-of-stage-simples.md)

Dependencies: Claim 150, Claim 168

## Labels and opposite extensions

Use the minimum model unless the algebra is specified otherwise.
For the two-sided statements a positive label has all proper submodules
in f and a negative label has all proper quotients in t.

### 170. Joint evaluation in ordinary modules and in the tilt

Status: proved/agent

Statement: Over an E-finite algebra over an algebraically closed field,
if U is a brick and every nonzero map U→Y is monic, the full evaluation
U⊗Hom(U,Y)→Y is monic. The dual assertion holds for epimorphisms.
In the minimum model of Claim 71 evaluation is monic from sufficiently
long negative labels to objects of f, and in the finite tilted heart from
sufficiently long positive labels to objects of t. The dual maps are
epic. For long negative labels U,V one has
dim Hom(U,V)≤min{dim V/dim U, p(U)/p(V)}, with p(X)=|θ[X]|.

Evidence:

- [Joint injectivity from variation of an extension](notes/2026-12-20-050045-joint-injectivity-from-variation-of-an-extension.md)
- [Joint evaluation in the tilted heart](notes/2026-12-20-050322-joint-evaluation-in-the-tilted-heart.md)

Dependencies: Claim 9, Claim 71, Claim 150

### 171. Independent entries of a trace pairing

Status: proved/agent

Statement: For bricks B,C over an E-finite algebra over an algebraically
closed field, or in K of Claim 71, the pairing of Hom(B,C) and Ext¹(C,B)
given by infinitesimal trace of the product has bases in which its
nonzero entries are linearly independent and occupy a Ferrers diagram.

Evidence:

- [Independent entries in the trace pairing of two bricks](notes/2026-12-20-050812-independent-entries-in-the-trace-pairing-of-two-bricks.md)

Dependencies: Claim 9, Claim 71

### 172. Large spaces with zero mixed products

Status: proved/agent

Statement: In the minimum model of Claim 71 there is an infinite
sequence of labels of alternating signs, of increasing dimension and
decreasing absolute weight. For every opposite pair U negative and
V positive both Yoneda products between Hom(U,V) and Ext¹(V,U) vanish.
The two dimensions are each at least a fixed positive multiple of the
later dimension, with the constant depending only on the earlier label.

Evidence:

- [Opposite labels with large spaces and zero mixed products](notes/2026-12-20-053415-opposite-labels-with-large-spaces-and-zero-mixed-products.md)

Dependencies: Claim 71, Claim 146, Claim 151

### 173. First syzygies from both evaluations

Status: proved/agent

Statement: For sufficiently late U earlier than V in Claim 172 write
d=dim Hom(U,V), e=dim Ext¹(V,U), W=V/U^d by evaluation, and Z for
the universal extension of V^e by U. Put A=End W and D=End Z.
Both have dimension 1+de. There exist bimodules ₍D₎P₍A₎ and ₍A₎Q₍D₎
free of ranks e,d respectively on both sides, with P⊗_A Q and Q⊗_D P
isomorphic as bimodules to the kernels of multiplication of D and
A respectively.

Evidence:

- [Two evaluations and the bimodule of first syzygies](notes/2026-12-20-052854-two-evaluations-and-the-bimodule-of-first-syzygies.md)

Dependencies: Claim 170, Claim 172

### 174. Finite subspace type of the visible bricks

Status: proved/agent

Statement: For a fixed sufficiently long negative label U in Claim 150,
put Q(M)=M/Tr_U M. Finite t-bricks embedding in some Q(M) for M
an F-module form a finite poset of finite subspace type under
existence of a nonzero map. Its width is at most three. Nonzero
Hom spaces are one-dimensional and nonzero maps compose
nontrivially. This list contains all t-subbricks of Q(V) for
sufficiently long positive labels V. For every shortest positive
label T recurring this way the unique nonsplit extension of T by
U is a negative label.

For growing V after U as in Claim 172, W=Q(V) eventually cannot
be a sum of bricks. Both hom(T,W) and hom(W,T) grow at least
linearly in dim V for every T in the poset. The ideal of End W
killing all Hom(T,W) has uniformly bounded nilpotence index.

Evidence:

- [Bricks after removing a full negative trace](notes/2026-12-29-120841-bricks-after-removing-a-full-negative-trace.md)
- [Shortest positive submodules of two successive trace quotients](notes/2026-12-29-120841-the-shortest-positive-submodules-of-two-successive-trace-quotients.md)
- [The action on the first extension space](notes/2026-12-29-181642-the-full-trace-quotient-and-its-rank-one-maps.md)
- [Lifting subspace systems by extensions](notes/2026-12-29-181642-finite-subspace-type-of-the-poset-of-visible-bricks.md)
- [The nilpotence bound](notes/2026-12-29-181642-equal-class-tests-on-grassmannians-of-the-trace-quotient.md)
- [Functorial filtrations by a fixed list of labels](notes/2026-12-29-181642-functorial-filtrations-of-the-trace-quotients.md)

Dependencies: Claim 71, Claim 150, Claim 151, Claim 170, Claim 171, Claim 172

### 175. Invariant complements on boundedly many copies

Status: proved/agent

Statement: With U,V,W as in Claim 174, write H=Hom(U,V),
E=Ext¹(V,U) and L=Ext¹(W,U)*. The group of units of End W has an
open orbit at E*⊂L with scalar stabilizer. In every amplification
any two subspaces of equal dimension are related by a nonzero
matrix over End W taking the first into the second. On a bounded
positive number of copies of 0→H*→L*→E→0 there is an invariant
complement to the first term. Stages losing U yield nested
invariant subspaces of L* projecting injectively to E.

Evidence:

- [The open orbit and its rank-one maps](notes/2026-12-29-181642-the-full-trace-quotient-and-its-rank-one-maps.md)
- [The equal-class test for arbitrary subspaces](notes/2026-12-29-181642-equal-class-tests-on-grassmannians-of-the-trace-quotient.md)
- [The graph obtained from the syzygy bimodule](notes/2026-12-29-181642-invariant-complements-with-bounded-multiplicity.md)
- [Subspaces attached to the stages](notes/2026-12-29-181642-the-stage-filtration-of-a-trace-quotient.md)

Dependencies: Claim 173, Claim 174, Claim 176

### 176. Killing first extensions from every module at late stages

Status: proved/agent

Statement: In the minimum model take N∈f and a stage S with
Hom_B(S,N)=0. Put D_S=t Ext¹_B(S,N), using the torsion radical.
There is an extension 0→N→L_S→D_S→0 with L_S∈f giving
Hom_B(Y,D_S)≅Ext¹_B(Y,N) by pullback for S-modules Y∈t
and for all modules over sufficiently late stages.

Every negative label N embeds properly into a negative label
so as to kill Ext¹_B(Y,N) by pushout for all Y over sufficiently
late stages. For sufficiently long N, choose a shortest negative label
Z admitting an embedding of N that kills first extensions from
all sufficiently long positive labels. If Z embeds in an F-module
M, then Z/N is the sum of images of positive labels in M/N. For positive labels V
with p(V)≤p(Z) one has Hom_B(V,Z/N)≅Ext¹_B(V,N). Dually for
positive labels.

Evidence:

- [One enlargement killing first extensions](notes/2026-12-20-060845-killing-all-opposite-first-extensions-by-one-enlargement-of-a-label.md)
- [Trace of all positive labels and bounds using essential kernels](notes/2026-12-20-062652-the-trace-of-all-positive-labels-and-two-lengths-from-the-radical.md)
- [Quantitative test for the shortest label in the zero-product case](notes/2026-12-20-055727-the-shortest-negative-label-receiving-the-universal-extension.md)
- [Coinduction for an arbitrary torsion-free module](notes/2026-12-29-201012-killing-extensions-from-all-modules-of-late-stages.md)
- [Universal subobjects of the finite heart](notes/2026-12-29-201012-universal-subobjects-from-the-torsion-class-at-a-stage.md)

Dependencies: Claim 150, Claim 151, Claim 170, Claim 171

### 177. Full multiplicities and induction at a loss

Status: proved/agent

Statement: On every elementary exhaustion in Claim 150 with supplier
pairs T positive and U negative, the sum of |U|p(T)+|T|p(U) is finite,
where |X| is ordinary dimension and p(X)=|θ[X]|. At a sufficiently late
step S↪W↠S′, for a lost negative label N the torsion-free quotient
of W⊗_S N is an extension of T^e by N. Here e is the positive rank of
Hom_S(N,τ_S T)→Hom_S(N,U) given by the supplier map.

Evidence:

- [Full multiplicities in the stage weight bounds](notes/2026-12-20-051413-full-multiplicities-in-the-stage-weight-bounds.md)
- [The induction of a lost label as a pullback](notes/2026-12-20-053849-the-induction-of-a-lost-label-as-a-pullback.md)
- [The dimension identity at the minimum lost weight](notes/2026-12-20-065142-a-dimension-identity-at-the-minimum-lost-weight.md)

Dependencies: Claim 150, Claim 170, Claim 171

### 178. Representing first extensions at the specified stage

Status: proved/agent

Statement: Suppose N is a negative label minimizing absolute
weight among all labels lost at a sufficiently late stage S.
Let 0→N→X→P→0 be its unique sequence with surviving labels.
There is a sequence 0→N→L→K→0 with L∈f and K∈t admitting S.
It contains the first sequence with S-inclusions on X,P.
Every nonzero t-submodule of K contains P. Pullback identifies
Hom_S(V,K) with Ext¹_B(V,N) for every surviving positive label V.

Evidence:

- [Coinduction and restriction of extensions](notes/2026-12-29-184821-representing-extensions-at-the-stage-of-minimum-loss.md)

Dependencies: Claim 150

### 179. Tensor rank and maps between quotients at an elementary loss

Status: proved/agent

Statement: Write B for a sufficiently late stage over the original B₀.
At an elementary step B↪W↠S with suppliers T,U take N,X,P as in
Claim 178. Let e be the tensor rank of the deviation of X→P
in Hom_W(T,P)⊗Hom_W(X,U). One can use L=Uᵉ with K a W-module.
For H the torsion-free quotient of W⊗_B N, the composite
of restriction and boundary Hom_W(H,K)→Ext¹_B(N,N) has kernel
isomorphic to Mat_e(k)/k·1 as a vector space.
For e≥2 the lines give an infinite semibrick over W whose
members all restrict to X⊕P over B.

For an s-plane Λ≠0 in the span of the e component maps X→U,
put Q_Λ=Uˢ/N using a basis restricted to N. These modules
are indecomposable in t. With G=Hom_W(U,K)≅Ext¹_B(U,N) one has
hom_{B₀}(Q_Λ,Q_Λ′)=s dim G + 1_{Λ′⊆Λ}. When e≥2, G≠0 and
G consists precisely of the nonmonomorphisms U→K over B.

Evidence:

- [The kernel and simultaneous images](notes/2026-12-29-184821-two-matrices-and-the-kernel-at-an-elementary-loss.md)
- [The second exact sequence and its projections](notes/2026-12-29-184821-subspace-quotients-of-the-minimum-loss-and-all-their-maps.md)
- [The radical and a deformation argument](notes/2026-12-29-184821-the-space-of-maps-from-the-negative-supplier.md)
- [First coinduction at this step](notes/2026-12-29-201012-full-first-coinduction-at-an-elementary-loss.md)

Dependencies: Claim 170, Claim 171, Claim 177, Claim 178

## Extremal weights and the single negative vertex

In the minimum model all sufficiently close integral directions g
are covered. Write σ_g for the minimal two-term presilting of class g
and M_g for its cokernel. Compatibility of two such complexes means
vanishing of both degree-one Hom spaces.

### 180. Unbounded vertices with two separated sets of labels

Status: proved/agent

Statement: In the minimum model and for any positive integral length d,
the set z[t]≥0, z[f]≤d[f] has vertices of arbitrarily large norm
with both signs active. At each such vertex the active labels span,
are semistable of slopes 0 and 1, and have no maps between the two
lists in either direction. All active lengths tend to infinity.
For a residual set of positive lengths the same holds, with the
stable factors of the two lists giving two semibricks of total
size n whose classes span complementary spaces. Some map from a
stable factor at 0 to one at 1 is then necessary at large vertices.

Evidence:

- [Attainment on rational lines, compact faces and the stable factors](notes/2026-12-29-161257-unbounded-vertices-with-two-separated-sets-of-labels.md)

Dependencies: Claim 6, Claim 71, Claim 150, Claim 151

### 181. An exposed face and one-sided lists of rank n−1

Status: proved/agent

Statement: In the minimum model the cone of weak separators
is exposed in each one-sided cone by any point of the state
simplex. For every positive length d and every real weight z,
outside the sum of the weak separator cone and the real span
of d, finitely many labels locally determine the infimum of z/d
on nonzero objects of t and its supremum on nonzero objects of f.
Each extreme separator is approached on either side by
primitive presilting rays with n−1 independent active classes
of that sign. At such a positive-side ray the negative labels
of positive value with no positive proper submodule match
into the stable simples in f by monomorphisms or epimorphisms.

Evidence:

- [The estimate and the extreme rays](notes/2026-12-29-164622-attainment-at-real-weights-and-extreme-rays-with-one-sided-lists.md)

Dependencies: Claim 71, Claim 150, Claim 151, Claim 154, Claim 180

### 182. Three bricks at a one-sided extreme ray

Status: proved/agent

Statement: For the rays a from Claim 181 there are three
distinguished bricks U,X,N with a-values 1,1,−1 in the strict,
intermediate and weak endpoint hearts, using N[1] in the last.
X=fU is a common epimorphism source for all positive-a
objects of f having no positive-a proper submodule.
The first crossing from θ+s a at large s toward θ is at
s=−θ[X] with X as sole stable object. Passing to the faithful
quotient on the long labels of the intermediate heart gives
a model with one negative simple and local integral coverage.

Evidence:

- [The three hearts, the distinguished bricks and the corner](notes/2026-12-29-171105-three-bricks-and-a-single-epimorphism-source-at-an-extreme-ray.md)
- [The faithful quotient and the uniform test](notes/2026-12-29-171105-a-faithful-heart-with-one-negative-simple-at-an-extreme-ray.md)

Dependencies: Claim 71, Claim 150, Claim 181

### 183. Independent support and the obstruction for one label

Status: proved/agent

Statement: A sufficiently long negative antichain is the list of
maximal active negatives for a nonzero support nonpositive on f
iff it generates no other negative label by torsion closure. A
sufficiently long unsupported singleton has a self-extension and
a shortest successor in its torsion class with a uniserial layer
and a brick quotient. There are dual tests for positives using
𝒦. Two mutually orthogonal supported lists can be changed, one
at a time, by a finite walk to all compatible maxima on that side.

Evidence:

- [Support on each side and the first change](notes/2026-12-29-173736-independent-support-and-a-finite-walk-to-the-compatible-maxima.md)
- [The shortest successor at an unsupported label](notes/2026-12-29-173736-a-uniserial-layer-and-a-self-extension-at-an-unsupported-label.md)

Dependencies: Claim 71, Claim 150, Claim 170, Claim 181

### 184. A smallest rank n enlargement and its effect on a ray

Status: proved/agent

Statement: For every finite B⊆A⊂F with D(A/B)∈f there is a
smallest finite C⊇A in F of rank n with D(C/B)∈f. Here C/A has
both stage signs over A. For the one-sided A at the upper chamber
of a sufficiently late positive extreme ray, all active positives
and all stable simples admit A. The ray splits into 1+rank A−n
distinct indecomposable types over A. If rank A>n it still
splits over C and at least one stable of each sign is lost.

Evidence:

- [Relative universal localization](notes/2026-12-29-184821-the-least-enlargement-of-rank-n-on-one-side.md)
- [The action on the stable and active lists](notes/2026-12-29-184821-the-action-of-the-one-sided-algebra-at-a-positive-ray.md)

Dependencies: Claim 150, Claim 181, Claim 182

### 185. Integral linearity at every vertex, including the differentials

Status: proved/agent

Statement: In Claim 150 let σ_g be the minimal two-term projective
presentation of integral class g near the direction of θ. At every
primitive vertex idempotent e the maps eσ_g, as actual arrows
of eBe-modules, have finitely many summand types with multiplicities
integral linear in g. The same holds for eM_g and e(τM_g).
More generally for a finite L–B-bimodule P the assertion for P⊗_B σ_g
holds if some nonzero b∈B acts by an element of the torsion radical
of Hom_L(P,P) for the left B-action by precomposition.

Evidence:

- [A single test on a bimodule](notes/2026-12-29-173736-linear-multiplicities-of-the-differentials-at-every-vertex.md)

Dependencies: Claim 150

### 186. A dichotomy for adjoining operators on one side

Status: proved/agent

Statement: For σ_g as above with cokernel M_g let B→D be a finite algebra map with
cokernel in t on the left. A B-algebra map D→F exists iff
F→F⊗_B D is invertible, iff D acts over B on labels of unbounded
size, iff the multiplicities of D⊗_B M_g fail to be integral
linear on every neighborhood of θ. Equivalently use actual
arrows D⊗_B σ_g. If e contains the negative vertices, then
eσ_g has linear multiplicities on some neighborhood precisely
when the algebra {x∈F : eB x ⊆ eB} is strictly smaller than
End_{eBe}(eB)ᵒᵖ.

Evidence:

- [Which finite algebras receive the whole tail of labels](notes/2026-12-29-173736-which-finite-algebras-receive-the-whole-tail-of-labels.md)

Dependencies: Claim 150, Claim 185

### 187. A rank-one choice at every socle line

Status: proved/agent

Statement: In the dual of the model with one positive simple
of the cited reduction use e for the negative vertex and A for the basic
version of the algebra preserving eB in Claim 186. The induced
minimal presentations have nonzero E for some pairs in every
neighborhood. On a single neighborhood every strict intermediate
algebra A⊊C⊆End_{eAe}(eA)ᵒᵖ makes them all compatible.
Every one-dimensional enlargement has quotient S_i⊗S_j*
with both i,j positive, and E is an explicit quotient of the
corresponding matrix space. At each two-sided socle line
one can adjoin just one operator of rank one on eA to get
such an enlargement.

Evidence:

- [A model with one positive simple](notes/2026-12-16-002128-a-single-positive-simple-detecting-all-crossing-maps.md)
- [The operator, the resolutions and uniformity](notes/2026-12-29-175143-the-effect-of-one-rank-one-operator-on-the-negative-row.md)

Dependencies: Claim 150, Claim 185, Claim 186

### 188. A minimum model maximal at its only negative row

Status: proved/agent

Statement: In the opposite orientation one can arrange a unique
negative vertex e, B={x∈F:eBx⊆eB}, and all positive vertices
occurring with linear multiplicity in the tops of long transported
labels of both signs. For the basic negative-row algebra A before
deleting omitted vertices, each operator in End_{eAe}(eA)ᵒᵖ
outside A maps such X into Hom_{eAe}(eA,eX) modulo X with rank
at least c dim X uniformly. Varying all the tops with radical
fixed gives an open orbit with scalar stabilizer.

Evidence:

- [The action on the top and the full coinduction](notes/2026-12-29-184821-relative-projectives-and-the-action-on-the-top-of-a-label.md)
- [All operator defects and the omitted vertices](notes/2026-12-29-184821-all-operator-defects-on-the-negative-row-and-the-omitted-tops.md)
- [The corner with all positive tops present](notes/2026-12-29-184821-a-minimum-model-maximal-at-its-only-negative-row.md)

Dependencies: Claim 184, Claim 186, Claim 187

### 189. A single varying subspace controls compatibility

Status: proved/agent

Statement: In the maximal negative row model A let i be the target
of a rank-one operator as in Claim 187. Put I=rad A+A(1−e_i)A.
For integral g near θ in direction write M_g for the presilting
cokernel and K_g=IM_g. The K_g have finitely many types of
indecomposable summands with linear multiplicities in g. The top quotient S_i^{g_i}
gives a subspace U_g≅k^{g_i} of V_g=Ext¹_A(S_i,K_g) with open
orbit under Aut_A K_g. For every pair g,h the natural map

    Hom_A(K_g,K_h) → Homₖ(U_g,V_h/U_h)

has kernel Hom_A(M_g,M_h) and cokernel Ext¹_A(M_g,M_h).

Evidence:

- [Restriction to one positive vertex](notes/2026-12-29-201012-a-single-varying-subspace-and-the-extension-obstruction.md)
- [Fixed radicals and the simultaneous comparison](notes/2026-12-29-201012-fixed-radicals-and-the-extension-obstruction.md)
- [The projective quotient](notes/2026-12-29-201012-positive-projective-quotients-for-a-maximal-negative-row.md)
- [Balanced evaluation at the corner](notes/2026-12-29-201012-balanced-evaluation-at-the-maximal-negative-row.md)

Dependencies: Claim 187, Claim 188
