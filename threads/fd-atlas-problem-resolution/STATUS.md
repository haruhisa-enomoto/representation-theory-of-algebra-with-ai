# Current status of the frozen FD Atlas questions

Status updated: 2026-12-23T16:53:39+09:00 (024)<br>
Agent: /root<br>
Frozen source: [`QUESTIONS.md`](QUESTIONS.md), `FDA23-001`--`FDA23-070`

This is the compact, present-facing index.  A label of **resolved** means that
the exact frozen statement, with matching hypotheses, is proved or refuted by
checked evidence.  **Partial** includes proper subclasses, one implication,
conditional results, or an equivalent-strength reduction.  **No general
resolution located** reports the result of the recorded search; it is not a
mathematical proof of openness.  **Open-ended** is used for classification or
construction programs that do not have a single yes/no terminal statement.

Every row links to a dated per-item dossier.  The dossiers record an arbitrary
number of scoped results, the searches used, and the exact unresolved boundary;
the shared audit bibliography is [`SOURCES.md`](SOURCES.md), and checked
cross-item implications are in [`RELATIONS.md`](RELATIONS.md).

| ID | Compact present status | Strongest checked point |
|---|---|---|
| [`FDA23-001`](status/FDA23-001.md) | Open-ended | BTII Claims 18–19 give uniform bounds over arbitrary fields, a bounded search for all indecomposables in finite type and a single bounded witness in infinite type. |
| [`FDA23-002`](status/FDA23-002.md) | **Resolved: proved/literature** | In infinite type over any field k, each infinite dimension κ has exactly `\|k\|^κ` indecomposable classes on either side. [Audit](../large-indecomposable-modules/notes/2026-12-21-092918-arbitrary-field-brauer-thrall-iii.md) |
| [`FDA23-003`](status/FDA23-003.md) | **Resolved: proved/literature** | In infinite type one can prescribe any common nilpotent Jordan block size N, forcing regular endomorphism Loewy length at least N. [Audit](../large-indecomposable-modules/notes/2026-12-21-092918-arbitrary-field-brauer-thrall-iii.md#finite-dimensional-consequences) |
| [`FDA23-004`](status/FDA23-004.md) | **Resolved: proved/literature** | Over every infinite field, in infinite type there are as many classes as field elements at every positive multiple of one composition vector, with the corresponding multiples of one endolength. [Audit](../large-indecomposable-modules/notes/2026-12-21-092918-arbitrary-field-brauer-thrall-iii.md#finite-dimensional-consequences) |
| [`FDA23-005`](status/FDA23-005.md) | No general resolution located | No proof or counterexample to linear growth versus polynomial growth was located. |
| [`FDA23-006`](status/FDA23-006.md) | Full-scope positive preprint claim | [Zhang–Xu, Theorem 3](notes/2026-11-20-232300-homogeneous-implies-tame-source-match.md) matches the converse; full proof not independently audited. |
| [`FDA23-007`](status/FDA23-007.md) | **Resolved: proved/literature** | An infinite family of fixed endolength in infinite type and the criterion of CB92 give the generic-module equivalence. [Audit](../large-indecomposable-modules/notes/2026-12-21-092918-arbitrary-field-brauer-thrall-iii.md#finite-dimensional-consequences) |
| [`FDA23-008`](status/FDA23-008.md) | **Resolved: refuted, literature counterexample** | Generic tameness implies nonwildness over every fixed ground field. Over a nontrivial finite separable L/k, both the three-arrow Kronecker algebra over L and the local square-zero algebra with three loops over L are nonwild over k but have infinitely many generics of endolength two. |
| [`FDA23-009`](status/FDA23-009.md) | **Resolved: proved/literature; Atlas bug** | Geiß--Krause Theorem 6.3(1) proves the boxed implication without a finite-global-dimension hypothesis; the preceding Atlas sentence is correct. |
| [`FDA23-010`](status/FDA23-010.md) | **Resolved: refuted by agent proof** | [Claim 25](CLAIMS.md#25-a-wild-algebra-over-its-ground-field-can-fail-controlled-wildness) gives a ten-dimensional algebra over a separably closed imperfect field that is wild but neither controlled wild nor controlled endo wild. |
| [`FDA23-011`](status/FDA23-011.md) | **Resolved: proved/literature** | Over every field k, a finite-dimensional k-algebra is endo-wild exactly when it is strictly wild over k. Realizing the opposite of the ten-dimensional trivial extension of the three-arrow Kronecker algebra as one endomorphism algebra suffices. |
| [`FDA23-012`](status/FDA23-012.md) | Partial | [Claims 23–24](CLAIMS.md#23-a-geometric-finite-field-model-untwists-serre-powers) prove untwisting for geometric finite-field models and, in any characteristic, for incidence algebras on at most eight vertices including nonzero scalar deformations. |
| [`FDA23-013`](status/FDA23-013.md) | **Resolved: refuted by agent proof** | Claim 17 gives uncountably many inequivalent complex 2CY categories with the same 99-dimensional cluster-tilting endomorphism algebra. |
| [`FDA23-014`](status/FDA23-014.md) | **Resolved: refuted/literature** | Fomin--Igusa--Lee's Theorem 6.2 gives two explicit 2-acyclic quivers for which every potential has infinite-dimensional Jacobian algebra; the project also has an independent three-vertex counterexample. |
| [`FDA23-015`](status/FDA23-015.md) | Claimed full positive resolution; unverified here | OpenAI family 203, September 24, 2026, claims bounded-defect Morita finiteness over every algebraically closed field of positive characteristic. Statement matched October 12; proof not audited here. This is a proof claim, not a refutation. |
| [`FDA23-016`](status/FDA23-016.md) | Open-ended | Derived equivalence classification of blocks is an ongoing program with major subclass theorems. |
| [`FDA23-017`](status/FDA23-017.md) | **Resolved: refuted by agent proof** | `periodicity-conjecture-proof:7` gives a 36-dimensional twisted periodic algebra with nonperiodic two-dimensional modules, over C and over an algebraic closure of F_2(t). |
| [`FDA23-018`](status/FDA23-018.md) | **Resolved: refuted/literature** | Over every field R can have finite left and infinite right regular injective dimension. [Gorenstein symmetry, claim 255](../gorenstein-symmetry-counterexample/CLAIMS.md#255-gorenstein-symmetry-fails-over-every-field) |
| [`FDA23-019`](status/FDA23-019.md) | **Resolved: refuted** | Γ has pd I^j=0 for all j, but infinite self-injective dimension. [Audit](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md). |
| [`FDA23-020`](status/FDA23-020.md) | **Resolved: refuted** | All terms of Γ’s regular injective resolution are projective, but Γ is not Iwanaga–Gorenstein. [Audit](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md). |
| [`FDA23-021`](status/FDA23-021.md) | **Resolved: recursive classification** | Claim 94 constructs one-symbol extensions and gives irredundant parameter sets by finite ranks in every dimension. Claims 39–44 include more explicit subclass lists. |
| [`FDA23-022`](status/FDA23-022.md) | **Resolved: proved/literature** | Bardzell--Green give the intrinsic characterization of monomial algebras. |
| [`FDA23-023`](status/FDA23-023.md) | **Resolved: proved/literature in the fixed-field Atlas scope** | For any nontrivial cyclic Galois extension L/k of degree d and even n≥4 there is a hereditary minimal k-wild algebra of dimension d(2n+1) with n simples. A quadratic extension gives twelve simples in dimension 50. The algebraically closed case remains open. |
| [`FDA23-024`](status/FDA23-024.md) | **Resolved: proved/agent** | [Claims 99–100](status/FDA23-024.md) give a matrix list over every field and irredundant geometric parameters over algebraically closed fields. The tests are unbounded. The split radical-square-zero list is finite with 5,409 basic classes. |
| [`FDA23-025`](status/FDA23-025.md) | **Resolved: proved/agent** | Finite classification by acyclic quiver, optionally prescribing radical layers. Girth greater than m+8 suffices for relations generated in lengths at most m and is sharp for every m≥2. |
| [`FDA23-026`](status/FDA23-026.md) | **Resolved: proved/agent** | A basic algebra is a tree algebra exactly when the undirected `Ext^1` multigraph of its simple modules is a tree. |
| [`FDA23-027`](status/FDA23-027.md) | **Resolved: constructive** | Claims 90–91 compute every simple dimension and all first extensions from the partitions and p. Bounded tails give bounded linear systems and explicit periods. |
| [`FDA23-028`](status/FDA23-028.md) | Partial / open | Centralizer matrix algebras are a fresh 2026 positive class; no general proof or counterexample is certified. |
| [`FDA23-029`](status/FDA23-029.md) | **Resolved: refuted** | A finite-dimensional complex algebra has infinite little finitistic dimension; Γ gives another example over k. [Audit](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md). |
| [`FDA23-030`](status/FDA23-030.md) | **Resolved: refuted** | A finite-dimensional complex algebra has little and big finitistic dimensions infinity on the left and zero on the right. [Audit](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md). |
| [`FDA23-031`](status/FDA23-031.md) | **Resolved: refuted** | Γ has infinite dominant dimension and is not self-injective. [Audit](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md). |
| [`FDA23-032`](status/FDA23-032.md) | **Resolved: refuted** | Γ has infinite dominant dimension and infinite self-injective dimension. [Audit](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md). |
| [`FDA23-033`](status/FDA23-033.md) | **Resolved: refuted** | A nonprojective indecomposable injective is omitted from Γ’s regular injective resolution. [Audit](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md). |
| [`FDA23-034`](status/FDA23-034.md) | **Resolved: refuted** | A nonzero simple S has Ext^j(S,Γ)=0 for every j≥0. [Audit](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md). |
| [`FDA23-035`](status/FDA23-035.md) | **Resolved: refuted** | The same nonzero simple S has vanishing regular Ext in every nonnegative degree. [Audit](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md). |
| [`FDA23-036`](status/FDA23-036.md) | **Resolved: refuted/literature** | An F₂-algebra of finite global dimension has a loop at a simple with endomorphism field F₈. [Claim 86](notes/2026-12-13-081238-tang-no-loop-audit.md) |
| [`FDA23-037`](status/FDA23-037.md) | **Resolved: refuted/literature** | The same three-dimensional simple has finite projective dimension. The loop splits into arrows between distinct simples over F₈. [Claim 86](notes/2026-12-13-081238-tang-no-loop-audit.md) |
| [`FDA23-038`](status/FDA23-038.md) | **Resolved: refuted/literature** | Finite projective dimension over F₂ by [Claim 86](notes/2026-12-13-081238-tang-no-loop-audit.md). Over every characteristic-zero field the elementary witness has last self-extension in degree eight. [extension-conjecture-proof:100](../extension-conjecture-proof/CLAIMS.md#100-a-loop-with-last-self-extension-in-degree-eight) |
| [`FDA23-039`](status/FDA23-039.md) | **Resolved: proved/literature** | Chen--Iyengar--Marczinzik prove `inj.dim_A J(A) = gl.dim A` for every semiperfect noetherian ring. |
| [`FDA23-040`](status/FDA23-040.md) | Open-ended / partial | Many quiver classes and prescribed dimensions are known, but no complete answer for all finite quivers was located. |
| [`FDA23-041`](status/FDA23-041.md) | Partial | [Claim 77](status/FDA23-041.md) bounds all monomial quotients of global dimension at most three for every fixed quiver; a uniform lower bound on Euler entries is equivalent to bounded dimension. The unrestricted implication remains open. |
| [`FDA23-042`](status/FDA23-042.md) | **Resolved: refuted/literature** | On the fixed loopless three-vertex quiver with five arrows in every ordered direction between distinct vertices, admissible monomial quotients of finite global dimension have unbounded dimension over every field. |
| [`FDA23-043`](status/FDA23-043.md) | **Resolved: refuted/literature** | Tang gives a 96-dimensional complex algebra of global dimension 97 and a family with unbounded ratio. [Proof audit](notes/2026-12-04-235711-tang-eight-counterexamples.md#vii-finite-global-dimension-greater-than-algebra-dimension) |
| [`FDA23-044`](status/FDA23-044.md) | **Resolved: refuted by agent proof** | A complex derived class contains global dimensions 4 and 8 but admits only values in {4,6,8}; Claim 4 excludes all odd values. |
| [`FDA23-045`](status/FDA23-045.md) | **Resolved: refuted/literature** | Over each field there is one derived class containing an algebra Γ of finite global dimension d and representatives of every global dimension ≥ d. [Proof audit](notes/2026-12-15-210348-tang-unbounded-global-dimension.md) |
| [`FDA23-046`](status/FDA23-046.md) | **Resolved: refuted/literature** | Kong--Liu--Shen give a 13-dimensional complex algebra of global dimension 4 derived equivalent to a weighted line of type `(2,3,3)`. |
| [`FDA23-047`](status/FDA23-047.md) | **Resolved: proved/agent** | Base change to an algebraic closure gives finitely many rigid open orbits, and scalar extension is injective on module isomorphism classes over infinite fields; finite fields are immediate. |
| [`FDA23-048`](status/FDA23-048.md) | **Resolved: refuted** | The basic form of A⊕M over the symmetric example is self-orthogonal and has more summand types than A. [Audit](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md). |
| [`FDA23-049`](status/FDA23-049.md) | **Resolved: refuted, literature counterexample** | Every positive excess occurs over ℂ on a finite-global-dimension algebra, with a faithful projective direct summand. The all-field interval construction has separate agent evidence. |
| [`FDA23-050`](status/FDA23-050.md) | Partial | Claims 2–3 reduce maximality in 2-representation-infinite type to the regular category and exclude a smooth-surface class. Claim 79 excludes each localized sl₂ module on the three- and four-vertex algebras. The two maximality clauses remain open in general. |
| [`FDA23-051`](status/FDA23-051.md) | **Resolved: refuted** | The symmetric algebra A has a finite nonprojective self-orthogonal module M. [Audit](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md). |
| [`FDA23-052`](status/FDA23-052.md) | **Resolved: refuted** | A⊕M is a self-orthogonal generator-cogenerator and is not projective. [Audit](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md). |
| [`FDA23-053`](status/FDA23-053.md) | **Resolved: refuted** | A⊕M is a self-orthogonal generator and is not projective. [Audit](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md). |
| [`FDA23-054`](status/FDA23-054.md) | **Resolved: refuted/literature** | Chang--Tang give a faithful basic full-rank pretilting module over a basic connected quasi-hereditary complex algebra which is not tilting and has no tilting completion. |
| [`FDA23-055`](status/FDA23-055.md) | **Resolved: refuted** | The audited GNC failure and the established projective-complement equivalence give infinitely many complements. [Audit](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md). |
| [`FDA23-056`](status/FDA23-056.md) | **Resolved: refuted** | The projective almost-complete subclass already has infinitely many complements. [Audit](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md). |
| [`FDA23-057`](status/FDA23-057.md) | **Resolved: refuted** | For A = Rᵒᵖ from FDA23-018 the left module DA is injective with finite projective dimension, while A has no finite injective coresolution. |
| [`FDA23-058`](status/FDA23-058.md) | **Resolved: refuted** | The basic projective-injective sum W is Wakamatsu tilting of projective dimension zero and is not tilting. [Audit](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md). |
| [`FDA23-059`](status/FDA23-059.md) | **Resolved: proved/agent** | A single component forces finite type by FDA23-060. [ARS Claim 14](../auslander-reiten-smalo-book-problems/notes/2026-12-23-121533-endolengths-in-infinitely-many-ar-components.md) |
| [`FDA23-060`](status/FDA23-060.md) | **Resolved: proved/agent** | In infinite type, infinitely many endolengths each occur in infinitely many components. [ARS Claim 14](../auslander-reiten-smalo-book-problems/notes/2026-12-23-121533-endolengths-in-infinitely-many-ar-components.md) |
| [`FDA23-061`](status/FDA23-061.md) | No general resolution located; active campaign | The first test proves linear AR-orbit growth despite exponential syzygy growth for the simple of the tame two-loop radical-square-zero algebra. |
| [`FDA23-062`](status/FDA23-062.md) | Partial | [Claim 34](notes/2026-11-20-235700-twisted-triangle-ar-components.md) proves exactly five exceptional components for both twisted three-corner families; [Claim 35](notes/2026-11-21-002800-one-domestic-quotient-and-singular-triangle.md) gives a unique minimal infinite quotient in general and a ten-block reduction for the singular triangle. |
| [`FDA23-063`](status/FDA23-063.md) | No general resolution located | No classification of all non-tube regular components of tame algebras was located. |
| [`FDA23-064`](status/FDA23-064.md) | Partial; allocation 44 active | Liu proves the same-τ-orbit case. A regular unvalued Z A∞∞ component has at most 4^d modules of length ≤d; Claim 7 obstructs a purely numerical mesh proof. The general assertion remains unresolved. |
| [`FDA23-065`](status/FDA23-065.md) | Partial | Malicki--de la Peña--Skowroński prove both clauses for cycle-finite Artin algebras. |
| [`FDA23-066`](status/FDA23-066.md) | **Resolved: refuted, literature counterexample** | Over the complex three-arrow Kronecker algebra, two modules of dimension vector (12,18) satisfy both Hom inequalities and degenerate after doubling. No common finite summand gives a degeneration. |
| [`FDA23-067`](status/FDA23-067.md) | Partial / open | Geiss proves deformation-closedness in the reverse direction used by the Atlas; openness of the full tame locus was not located. |
| [`FDA23-068`](status/FDA23-068.md) | Partial | [Claim 32](notes/2026-11-20-232000-open-neighborhood-of-the-three-corner-algebra.md) proves local openness for a connected class in all dimensions; its only infinite bounded-domestic cases occur in dimensions 8–10. General openness remains unresolved. |
| [`FDA23-069`](status/FDA23-069.md) | **Resolved: refuted, literature counterexample** | The m-arrow Kronecker algebra, m≥3, degenerates to a local radical-square-zero algebra over every algebraically closed field. The general fibre is strictly wild and the special fibre is controlled wild and fails strict wildness. |
| [`FDA23-070`](status/FDA23-070.md) | **Resolved: characterization** | Claims 92–93 give finite path rank tests for both conventions. The three-leaf outward star separates the two classes. |

There are **53 resolved statements out of 70**. The other 17 entries remain nonclosed.
The latter include FDA23-015's full-scope positive proof claim, discovered
October 12 but not independently audited or promoted to certified closure here.
Agent proofs are distinguished from owner-checked and literature evidence
in the linked records.

## Audit interpretation

The review is complete through the timestamp above, but it is not logically
final: a negative search is never proof of openness, and new papers can change
the mutable status files without altering the frozen catalog.  Exact-resolution
labels require a checked source match; current subclass and equivalent-strength
results remain explicitly partial.
