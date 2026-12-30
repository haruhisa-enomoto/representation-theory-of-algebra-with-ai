# Thread: Cartan determinant counterexample

Status: active
Active mode: full-resolution counterexample campaign; theoretical chains of constructions, with unrestricted size
Last updated: 2026-12-29T11:21:24+09:00 by Codex
Claim catalog: [`CLAIMS.md`](CLAIMS.md)
Active state: [`ACTIVE.md`](ACTIVE.md)
Campaign contract: [`CAMPAIGN.md`](CAMPAIGN.md)
Theory program: [`THEORY-PROGRAM.md`](THEORY-PROGRAM.md)
Hunter guide: [`HUNT.md`](HUNT.md)

The conjecture remains open. A counterexample would be an ordinary
algebra A finite over a commutative Artinian ring with finite global dimension
and det C(A)=−1. Finite global dimension makes the Cartan matrix
unimodular, so −1 is the only possible counterexample sign.

## Owner direction

Owner direction (2026-12-29, extending the base): “You can assume over any comm artinian base ring case if it is suitable”

Interpretation (agent): the [shared mandate](../cartan-determinant-proof/CAMPAIGN.md)
allows a mixed-characteristic example. Its Cartan entries are ordinary
composition multiplicities.

Owner direction (2026-12-20, directing the shared campaign): “Note that you should not pursue "this algebra this case is excluded", where any of such observations never close the goal. In every 30 minutes from now on, re-consider and assess method and explore repo's other threads and literature searches for fresh air.”

Owner direction (2026-12-20, superseding the cadence above): “Okay from now on review time is 1 hour, instead of 30 minutes”

Interpretation (agent): focus construction work on producing a witness.
The [shared mandate](../cartan-determinant-proof/CAMPAIGN.md) records the
renewal of the goal and the working rhythm for this run.

Owner direction (2026-12-12, allowing either outcome): “Settle Cartan determinant conjecture. You can assume any field assumption like proof for k=F_2 or counterexample for k=C(t) etc.”

Interpretation (agent): this thread covers the construction side of the
[shared target](../cartan-determinant-proof/CAMPAIGN.md).
The earlier choice of direction has been broadened.

Owner direction (2026-10-24, pivoting from the proof campaign after discussing
the ARC and FDC refutations): “Okay then I want you to pursue counterexample route. Let's do lots of engineering like OpenAI ARC or FDC refutations so that we can construct counterexample in nice way. Set goal by yourself and then proceed in the opposite direction!”

Interpretation (agent): resume this full-resolution campaign and replace the
foreground proof goal by an explicit counterexample goal. Field, rank,
dimension, and presentation remain freely variable. Construction engineering,
including exact computational pilots, is the foreground strategy. The goal
requires finite global dimension and determinant `-1`; negative matrices,
singular negative algebras, and auxiliary refutations do not complete it.
Independent audits remain deferred under standing research conventions.

Owner direction (2026-10-24, after the initial small construction pilots):
“So instead of continuing smaller rank smaller dimension searching, I want you to do for these theoretical constructions.”

Interpretation (agent): prioritize composable theoretical constructions of
algebras, modules, endomorphism algebras, dg categories, and bimodules. Track
the determinant and homological obligations through the entire chain.
There is no size objective or constraint. Small candidate-and-check searches
are no longer the foreground strategy; computations should answer a specific
question within a theoretical mechanism. The full clarification and subsequent
size remark are quoted in `CAMPAIGN.md`. Completed pilots are preserved as
evidence, without extending their nearby search families.

Owner direction (2026-10-24, clarifying method freedom within the CDC counterexample campaign):
“DG is just one example of tool, e.g. you are free like using dg, a_infinity, derived, singular, infinity-cat, etc, any method. Do not stick to dg only because I included the word "dg". You can freely choose you any methods in any math area.”

Interpretation (agent): no mathematical framework or area is preferred or required. Choose and change methods according to their concrete value toward the CDC counterexample. The listed tools are examples, not an exhaustive menu. The target and its certification standard remain unchanged.

## Conventions

Rows of C(A) index simple left modules, columns their indecomposable
projective covers, and entries are composition multiplicities. Use the
same ordering on both axes. The conjecture includes nonsplit algebras.
The radical-layer and binary search results below assume split basic A.
Here J is the Jacobson radical.

## Current theory map

**Constructions with a prescribed determinant.** Claims 83–86 give
sufficient conditions using additive functors on projectives, generators
with simple tops, or a rank test on paths. The [construction map](ACTIVE.md)
lists the data still needed. None of these criteria has yet produced a
counterexample.

**Low rank.** For split basic algebras with two simples, global dimension at most four and
determinant −1 would force global dimension exactly four and even Loewy
length at least six. In the split basic case with at most four simples, J⁴=0 and global dimension
at most three imply determinant one. Both are agent proofs over any
field. With three simples and two diagonal entries one the split conjecture holds in every global dimension. More generally, omitting one vertex to obtain a loopless radical-square-zero corner gives a positive grading on any split basic algebra of finite global dimension. Allowing arbitrary loops, a simple first syzygy of either crossing module still suffices for positive determinant. The derived quotient is then free on the paths returning for the first time to the supporting vertex. The sign also holds when every old closed path is a power of one loop. More generally, a quadratic monomial corner with one omitted vertex suffices if its graph of consecutive forbidden arrow pairs has just one directed simple cycle. Separately, the corrected binary enumeration excludes global
dimension at most five through algebra dimension 35 for split-basic
two-simple algebras of negative determinant over GF(2).
With at most five simples, a Cartan matrix with only zero and one entries
satisfies the conjecture over every field, including nonsplit algebras.
Over every field, a three-simple algebra of global dimension at most three satisfies the conjecture whenever a diagonal Cartan entry equals one. For two simples, one uniserial diagonal corner suffices for positive determinant in the split basic case, or with separable residues when the complementary residue is central. If only the uniserial residue is central the present proof requires a semisimple complementary quotient. With both corners uniserial the split basic presentations have global dimension at most three. Over any field both diagonal Cartan entries of a split basic two-simple counterexample must be at least five. The arbitrary-rank binary question reduces to rational algebras with a common number-field residue. [Claims 3, 12, 17, 25, 28–29, 32, 34–35, 37–38, 76–78 and 80](CLAIMS.md)

**Corners and endomorphisms.** Every finite-global-dimension corner of
an Artin algebra of global dimension at most two has positive determinant.
Deleting a single vertex from a basic finite-global-dimension algebra preserves
the sign whenever the remaining corner has finite global dimension.
For any number of omitted simples, the sign is preserved if Ext between them vanishes from degree three onward. This also covers all adjunctions by complete Auslander–Reiten sequences. In split algebras a single interval [δ,3δ−1] for the positive Ext degrees, with δ≥2, also preserves the sign. With two vertices deleted, opposite signs require cross-Ext in both
directions, with the largest and smallest degrees differing by at least
two in one direction. Over a hereditary host, any negative finite-global-dimension endomorphism algebra
would have to avoid the presilting theorem. Over a tame hereditary host
the exclusion covers every module, and over its trivial extension every generator. Every two-term silting endomorphism algebra over a host of global dimension at most two has determinant one. If the projectives generate a subcategory of finite representation type under kernels and direct summands, all symmetry multiplicity spaces have Cartan determinant one at finite global dimension. At global dimension three, simultaneous mutation of any set of projectives preserves the sign at finite global dimension when the split host has hereditary quotient on the mutated vertices. [Claims 6, 14–15, 19, 22–23, 26, 30, 33, 39–41, 58–59, 61 and 73](CLAIMS.md)

For a finite-global-dimension corner in global dimension at most three,
the sign is preserved whenever the complementary quotient has global
dimension at most two and separable semisimple quotient. A
[relative Ext criterion](CLAIMS.md#87-relative-ext-degrees-at-a-corner)
extends this to global dimension five if the second Tor of the quotient
with itself over the ambient algebra vanishes.

**Ordinary realization and descent.** A proper connective source with
split-basic degree-zero algebra has an ordinary realization preserving
its signed Euler determinant. Smoothness of the source is precisely the
remaining finite-global-dimension condition for this construction.
Quadratic descent offers another possibility: a free semilinear exchange
of vertices can give two determinant factors, both negative, in a split
cover of positive sign. With two fixed scalar vertices and one quadratic residue, two-dimensional return columns suffice for positive sign under the vanishing-arm hypothesis of [Claim 81](CLAIMS.md). An 887-dimensional three-simple ordinary algebra over every finite field of odd characteristic has determinant −1, zero radical image in its cocenter, vanishing self-Ext¹ of all three simples, and infinite global dimension. For arbitrary fixed matrix flags and rational pure crossing modules over the four-vertex return algebra, finite global dimension forces difference determinant +1. For a list of indecomposables over a real closed field, acyclicity of the directed graph of maps with unlisted indecomposable images forces determinant one, including with quaternionic residues. Over 𝔽_q the sign is positive at finite global dimension under the same criterion for q≥4. Image-closed negative examples exist over 𝔽₂ and 𝔽₃. Every component through their multiplication laws is singular throughout. In the star table with n leaves and central diagonal n, any finite-global-dimension law with a section of the complementary quotient requires an asymmetric pattern of vanishing products through the scalar label. With four leaves it requires at least five such products. The full sign for the flag construction reduces to ordinary endomorphism algebras on the fixed lines. A single-line M realization already contains the entire split Cartan problem over fields with five distinct nonzero squares. On the 887-dimensional table a finite-global-dimension law with even a semilinear exchange would require a nonzero diagonal radical in the quotient by the exchanged pair. With the dual-numbers Auslander quotient only one arm profile survives; a nonsplit realization over every infinite field admitting quadratic separable descent and every finite field of size at least five attains it with no geometric linear exchange. Even when every nonnegative grading gives the crossings degree zero, its second Hochschild group after derived deletion has dimension at least 272 instead of the required four. For a strict linear exchange of two scalar vertices with nonzero radical-square-zero crossing, that quotient cannot be hereditary at any size, or a two-simple Nakayama algebra of finite global dimension, in any characteristic. A 33-dimensional four-simple quadratic form also has determinant −1 and vanishing radical traces and simple self-extensions, but every law on its split table admitting the exchange has infinite global dimension. Both six-vertex targets from the original
descent construction are excluded. A different six-vertex family has realizations of global dimension eight over every field and negative numerical orbit determinant. For any split quasi-hereditary algebra a linear or semilinear label symmetry interchanging two pairs has positive determinant on the orbit sums, regardless of the number of fixed vertices. Two actual heredity orders related by the numerical symmetry suffice. Over a perfect field, forms of geometrically piecewise hereditary algebras have positive determinant, including forms of wild canonical type. Over every field, forms of algebras geometrically derived equivalent to weighted projective planes have determinant one, for all weights including tubular planes in wild characteristic. Over every field, successive degree-zero subalgebras of geometric nonnegative gradings give determinant one whenever they end at acyclic support. This includes field forms of ordinary stable endomorphism algebras at simple elliptic hypersurfaces. Among forms of any one geometric algebra admitting a finite-global-dimension form, the absolute determinant detects finite global dimension. The geometric simple Betti numbers then grow at most polynomially. In characteristic p, any example over a perfect field specializes, with the same determinant and global dimension, to 𝔽ₚ(t). In characteristic zero, ℂ(t) suffices for all ground fields containing ℚ̄. CDC fails there exactly when bounded-dimensional counterexamples occur over 𝔽̄ₚ(t) in infinitely many prime characteristics. For bounded algebra dimension the exceptional characteristics admitting a negative example are governed by Frobenius conjugacy classes up to finitely many primes. Over algebraic extensions of finite fields only the two-primary level of the field matters. A flat lift over a complete discrete valuation ring preserves the ordinary Cartan sign, so a liftable counterexample in positive characteristic would yield one over ℚ. A central uniserial corner opposite a transitive oriented cycle with one arrow per step cannot change a negative ground sign to a positive geometric sign over any field. For the remaining disconnected four-site candidate, no geometric linear automorphism fixing the retained label can move any other label. More generally any split finite-global-dimension algebra with a monomial quotient after deleting vertices has no quotient k[x]/(x⁴) of the deleted corner. For cyclic label groups a negative over ℂ(t) persists at some completion. With a noncyclic label group there are 64-simple ordinary algebras over ℚ and over rational function fields in every characteristic of determinant −1 at the ground field and +1 at every completion. The known realizations have infinite global dimension. Of two 48-vertex replacements, one has a six-step periodic simple in a retract for every multiplication with the required symmetry, and the other forces infinite global dimension for every multiplication. In any characteristic a sign lost on separable splitting already flips across a quadratic extension of an intermediate field. Away from characteristic two a negative fixed sign for a linear Morita involution on a smooth geometric algebra yields a split counterexample. A semilinear Galois exchange need not lift linearly. A derived free product with
identical legs also has a tensor-power obstruction to a negative sign. For ordinary algebras glued over a common retract with zero mixed products, each determinant factor reduces to the corresponding factors of the retract and the individual branches.
For strongly connected algebras with purely inseparable residue fields, a characteristic larger than every normalized Cartan entry forces a common residue of exponent at most one over the central residue field. A suitable lifted derivation gives a split algebra preserving all simple Betti numbers.
For two-stage sources with simple Tor through degree four and all derived powers of the degree-one bimodule concentrated in degree zero, finite global dimension of the ordinary degree-zero algebra forces equality of its determinant with the signed Euler determinant. [Claims 5, 8, 11, 24, 27, 31, 36, 42–57, 60, 64–72 and 74–75](CLAIMS.md)

**Literature boundary.** Chen–Guo settle the representation-finite Artin
case without a field restriction. Tang's results on corners and
endomorphism algebras exclude all partial generators of
representation-finite Artin hosts whose endomorphism algebras have finite
global dimension. [Representation-finite theorem](../cartan-determinant-proof/CLAIMS.md#1-representation-finite-artin-algebras-have-cartan-determinant-one)
· [Corner theorem and attribution](CLAIMS.md#6-finite-global-dimension-corners-of-artin-algebras-of-global-dimension-at-most-two)

## Current opportunities

The [construction map](ACTIVE.md) records the open tests for filtered
deformations, nonrigid modules over wild hosts, and properness of derived
constructions. The [rank-two theory program](THEORY-PROGRAM.md) and
[hunter guide](HUNT.md) support bounded exclusions.

## Corrections

The [nonsplit two-simple correction](notes/2026-12-03-023952-the-complementary-quotient-in-the-nonsplit-two-simple-results.md) identifies the complementary semisimplicity assumption in the uniserial and small square-zero corner results.

The [corrected sixth right-leaf row](notes/2026-11-19-202438-corrected-euler-determinants-for-the-ordered-five-site-profiles.md) changes the old 55-, 130-, 300- and 195-component Euler evaluations. The [revised 165- and 195-component witnesses](notes/2026-11-19-202438-the-sixth-leaf-euler-row-and-a-corrected-negative-unit.md) realize −1 with 21 and 33 private sink exits respectively. The old cyclic ranks, Tor bounds and the separate −567 quotient calculation retain their stated scope.

For filtered presentations, higher relation valuations require a
filtration-adapted minimal section. The earlier P25 pruning totals and
the first P9666 orbit shortcut were withdrawn. The binary frontier uses
the corrected computation.
[Filtered-minimality correction](notes/2026-07-29-172959-filtered-minimality-correction.md)
