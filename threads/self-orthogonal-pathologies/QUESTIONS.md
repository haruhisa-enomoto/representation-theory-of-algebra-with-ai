# Self-orthogonal pathologies: question catalog

Date: 2026-12-04T13:34:53+09:00
Agent: Antigravity (catalog, priorities, Sections VII–VIII); Codex (inline answer updates)

This catalog records 60 natural representation-theoretic questions (`SOP-001`–`SOP-060`) prompted by the `proved/agent` refutations of finite-pd Boundedness, the constructions of infinite self-orthogonal subcategories, and the December 3–4 resolutions and proof mechanisms. Current statuses are tracked in [STATUS.md](STATUS.md).

**Priority labels (agent-ranked at owner request, 2026-12-04):** Remaining open or partially resolved questions are labeled `High`, `Medium`, or `Low` to prioritize conceptual representation-theoretic impact and clean structural boundaries over incremental technical variations. Completely settled items are marked `Done` in [STATUS.md](STATUS.md).

Unless stated otherwise, `A` is a finite-dimensional algebra over a field `k`, `mod A` is the category of finitely generated right `A`-modules, `Mod A` is the category of all right `A`-modules, `n(A)` is the number of simple `A`-modules up to isomorphism, and `|M|` is the number of isomorphism classes of indecomposable direct summands of a finite-dimensional module or perfect complex `M`. A module `M` is **self-orthogonal** if `Ext_A^i(M, M) = 0` for all `i > 0`; a full additive summand-closed subcategory `𝒲 ⊆ mod A` is **self-orthogonal** if `Ext_A^i(X, Y) = 0` for all `X, Y ∈ 𝒲` and all `i > 0`. It is **oversized** if `|M| > n(A)` and **infinite** if it contains infinitely many isomorphism classes of indecomposables. Write `so(A) := sup { |M| : M ∈ mod A, Ext_A^{>0}(M, M) = 0 } ∈ ℕ ∪ {∞}` and `psilt(A) := sup { |P| : P ∈ K^b(proj A) presilting } ∈ ℕ ∪ {∞}`.

Baseline constructions live in their primary threads: [boundedness-counterexample](../boundedness-counterexample/LEDGER.md), [enomoto-questions](../enomoto-questions/LEDGER.md), [auslander-questions](../auslander-questions/LEDGER.md), and [resolving-pic](../resolving-pic/LEDGER.md).

---

## I. Homological, rank, Loewy-length, and field thresholds

<a id="sop-001"></a>

### SOP-001: The projective-dimension-three and global-dimension-three threshold

Priority: **High** — single sharpest remaining homological-dimension cliff (`pd = 3` occurs at `gl.dim = 4`; `gl.dim = 3` open).

Does Boundedness hold for self-orthogonal modules of projective dimension at most three (`pd M ≤ 3`), or over every algebra with `gl.dim A ≤ 3`? Likewise, can an algebra with `gl.dim A = 3` (or modules with `pd ≤ 3`) admit an infinite self-orthogonal subcategory?

**Boundedness fails at projective dimension three.** A single complex algebra of global dimension four has an infinite self-orthogonal family of bricks, each of projective dimension exactly three. [Simple tops and projective dimension three](notes/2026-12-04-053553-local-bricks-of-projective-dimension-three.md) The summand bound holds at projective dimension at most two. For the infinite brick family, sufficiently fine triangulations give ambient global dimension exactly four. [Fourth Ext and the triangulation](notes/2026-12-04-045055-fourth-extensions-in-the-weighted-trace-construction.md) The least possible ambient global dimension is therefore either three or four. Gluing the existing marked modules to a hereditary target needs at least one target simple per mark. In an ordinary four-level construction with semisimple regular Kronecker middle the marked sector has at most two compatible indecomposables. [The hereditary target](notes/2026-12-04-141253-the-extension-rank-obstruction-for-a-hereditary-target.md) · [The regular-middle obstruction](notes/2026-12-04-141253-semisimple-kronecker-restrictions-in-global-dimension-three.md) The six-simple examples have nonzero HH⁴, so their entire derived equivalence classes have global dimension at least four over an algebraically closed field. [Fourth Hochschild cohomology of the six-simple examples](notes/2026-12-04-063510-fourth-hochschild-cohomology-of-the-six-simple-algebras.md) [Global dimension at most four](notes/2026-12-04-023244-global-dimension-four-for-the-infinite-brick-family.md) [Projective dimension three](notes/2026-12-04-020743-infinite-self-orthogonal-families-of-projective-dimension-three.md) · [Bound in projective dimension two](../boundedness-counterexample/CLAIMS.md#85-independence-for-self-orthogonal-modules-of-projective-dimension-at-most-two) The entire four-vertex Kronecker-middle candidate satisfies the ambient bound four, including its nonsplit middle. A finite category of low-projective-dimension tests can also lower the ambient global dimension while preserving an infinite family of bounded injective dimension. [Source and sink extensions of Euclidean quivers](notes/2026-12-04-182437-self-orthogonal-modules-in-source-and-sink-extensions-of-euclidean-quivers.md) · [Lowering ambient global dimension](notes/2026-12-04-182437-lowering-global-dimension-by-modules-of-small-projective-dimension.md). For two-branch trace graphs built from ordinary indecomposable labels, the labels are rigid bricks and hereditary coefficients give a sharp rank bound in arbitrary shifts. [Rigidity of labels in trace diagrams](notes/2026-12-04-184929-rigidity-of-hereditary-labels-in-two-branch-trace-diagrams.md). In the six-simple examples all third syzygies have finite additive type. Fourth extensions reduce to first extensions over the Kronecker subquiver. Adjoining every pure target projective to the old generator still leaves global dimension at least four. [Fourth extensions over the hereditary subquiver](notes/2026-12-04-210903-fourth-extensions-and-third-syzygies-in-the-six-simple-trace-algebras.md). [Current status](STATUS.md#sop-001).

<a id="sop-002"></a>

### SOP-002: Full-rank self-orthogonal modules of projective dimension two

Let `M ∈ mod A` be a basic self-orthogonal module with `pd M ≤ 2` and `|M| = n(A)`. Must `M` be a tilting module (or at least faithful, or have the classes `[M_i]` form a `ℤ`-basis of `K₀(per A)`)?

**Yes over every field.** The module is classical tilting and therefore faithful, and its summand classes give an integral basis of K₀(per A). Every full-rank three-term presilting complex is also silting. [Tilting at full rank in projective dimension two](notes/2026-12-04-130806-tilting-at-full-rank-in-projective-dimension-two.md) · [Integral Euler tests](notes/2026-12-04-050330-integral-euler-tests-over-arbitrary-fields.md) · [Current status](STATUS.md#sop-002)

<a id="sop-003"></a>

### SOP-003: Three-term presilting complexes and global dimension two

Priority: **High** — flagship derived-category threshold at `gl.dim = 2`, sharpened by derived Voigt rigidity ([Claim 61](CLAIMS.md#61-cohomology-determines-rigid-complexes-through-projective-dimension-three)).

Can a three-term presilting complex `P ∈ K^b(proj A)` (satisfying `A ≥ P ≥ A[2]`) ever be oversized (`|P| > n(A)`)? More generally, can an algebra of global dimension two admit an oversized or infinite presilting family in `K^b(proj A)`?

Three consecutive weights of any silting complex bound the summand count by n(A), with silting at equality over every field. The same holds in four consecutive projective terms over τ-tilting finite algebras. [Three- and four-term windows](notes/2026-12-04-133940-summand-bounds-in-three-and-four-term-silting-intervals.md) An infinite mutually presilting family exists in four consecutive terms. [Projective dimension three](notes/2026-12-04-020743-infinite-self-orthogonal-families-of-projective-dimension-three.md) The marked local systems over the dimension-two algebra generate a thick subcategory of infinite Grothendieck rank in which every basic presilting object has at most one summand. [Presilting classification for the marked local systems](notes/2026-12-04-043530-presilting-in-the-thick-subcategory-of-the-marked-local-systems.md) In global dimension two, shifts of ordinary modules contribute at most ⌊(n(A)+2)²/8⌋ members to any presilting family. At most two different shifts, or at most four simple types, give the bound n(A). In the derived category of a representation-finite algebra with b indecomposable module types, any family rigid in shift one and supported cohomologically in [0,w] has at most (2w+1)b members. In global dimension two a rigid object is determined by its cohomology modules, and an infinite rigid family in a fixed cohomological interval forces infinitely many pairwise Ext¹-orthogonal indecomposable modules in one degree. [Rigid complexes and cohomology](notes/2026-12-04-084630-cohomology-determines-rigid-complexes-in-global-dimension-two.md) For the Beilinson algebra of the projective plane, every presilting complex in arbitrary amplitude has at most three summands over any field. [Anticanonical restriction and the Beilinson algebra](notes/2026-12-04-150905-presilting-complexes-over-the-beilinson-algebra.md) The classical Auslander algebra of every k[t]/(t^ℓ) also satisfies its sharp bound ℓ in arbitrary amplitude, with primitive classes. [Auslander algebras of truncated polynomial rings](notes/2026-12-04-153000-presilting-over-endomorphism-algebras-in-an-elliptic-curve-or-tube.md) All two-simple algebras of global dimension two satisfy the sharp arbitrary-amplitude bound over every field. [Two division vertices](notes/2026-12-04-155133-presilting-complexes-with-two-division-vertices.md) In arbitrary amplitude the number of indecomposable types occurring in the cohomologies bounds the size of a presilting family. In particular a representation-finite algebra of global dimension two cannot give an infinite example. [Laurent independence of cohomology](notes/2026-12-04-161753-laurent-independence-of-presilting-cohomology.md) Ordinary self-orthogonal families lifted from any corner also satisfy the ambient simple-count bound. [Corners in global dimension two](notes/2026-12-04-161753-self-orthogonal-modules-over-corners-in-global-dimension-two.md) The two end cohomologies of an indecomposable nonstalk presilting complex cannot share a summand. The sharp bound also holds when every family member is glued from translates of two fixed semiorthogonal ordinary self-orthogonal families. [The two end cohomologies](notes/2026-12-04-165216-the-end-cohomologies-of-presilting-complexes-in-global-dimension-two.md) · [Presilting complexes from two pretilting subcategories](notes/2026-12-04-165741-presilting-complexes-glued-from-two-pretilting-subcategories.md) An excess for a free acyclic dg quiver with degree-minus-one relation arrows would lift to global dimension two. [Silting reduction for relation arrows](notes/2026-12-04-165216-silting-reduction-for-quivers-with-degree-minus-one-relation-arrows.md) The global-dimension-two question for arbitrary complexes remains open. [Rigid families in a fixed cohomological interval](notes/2026-12-04-083724-rigid-families-in-derived-categories-of-representation-finite-algebras.md) A positive example would force either module excess in global dimension three or failure of module Boundedness invariance under derived equivalence in finite global dimension. [Self-orthogonal line diagrams and the finite-global-dimension implication](notes/2026-12-04-075734-self-orthogonal-line-diagrams-over-periodic-algebras.md) [Shifted modules in global dimension two](notes/2026-12-04-064523-presilting-families-of-shifted-modules-in-global-dimension-two.md) [Proof](notes/2026-12-04-002823-three-term-presilting-and-one-sided-approximations.md#three-consecutive-projective-terms) In finite representation type and finite global dimension an oversized object requires at least four cohomological degrees. A split radical-cube-zero module counterexample would already produce an oversized presilting complex in global dimension two. [Cohomological width and resolving approximations](notes/2026-12-04-174557-cohomological-width-and-contravariantly-finite-resolving-subcategories.md) · [From radical cube zero to global dimension two](notes/2026-12-04-174557-radical-cube-zero-excess-and-presilting-in-global-dimension-two.md). On rectangular grids each indecomposable presilting complex in arbitrary amplitude has a multiplicity-one boundary band whose word determines the scalar. [Rank-one boundary bands on rectangular grids](notes/2026-12-04-220601-rank-one-boundary-bands-for-presilting-complexes-on-rectangular-grids.md). [Current status](STATUS.md#sop-003).

<a id="sop-004"></a>

### SOP-004: Rank-two algebras

Priority: **High** — foundational minimal-rank regime (`n(A) = 2`, especially in finite global dimension, where `2-silt A` has two-sided structure while `n = 6` already fails at `gl.dim = 4`).

Can a finite-dimensional algebra with two simple modules (`n(A) = 2`) admit an oversized (`|M| ≥ 3`) or infinite self-orthogonal subcategory, either in finite global dimension or in general?

Context: In finite global dimension, `n(A) = 1` is impossible (local finite-pd self-orthogonal modules are free, [boundedness-counterexample-claude:1](../boundedness-counterexample-claude/CLAIMS.md)), while `n(A) = 2` is settled only in special classes such as `gl.dim A ≤ 2` ([boundedness-counterexample:14](../boundedness-counterexample/CLAIMS.md#14-boundedness-in-rank-at-most-two-and-global-dimension-at-most-two)) and finite-gl.dim monomial algebras ([claim 15](../boundedness-counterexample/CLAIMS.md#15-boundedness-and-terminal-syzygies-for-two-simple-monomial-algebras-of-finite-global-dimension)). Over each infinite field, six simples and global dimension four suffice for arbitrarily prescribed finite size, all bricks of one dimension vector. For split two-simple algebras with radical cube zero, finite global dimension is at most two. The finite-pd bound also holds in the loopless case with infinite global dimension. [Two simples and radical cube zero](notes/2026-12-04-074556-two-simple-algebras-with-radical-cube-zero.md) A two-simple split algebra of finite global dimension with a node satisfies the sharp bound; one with τ-tilting finite type is Nakayama. [Two-vertex node and τ-finite cases](notes/2026-12-04-135750-self-orthogonal-families-at-a-node.md) Over an algebraically closed field a finite-global-dimension counterexample must be derived simple: a full exceptional pair bounds even arbitrary presilting complexes by two. Two dual-number vertices with an arbitrary arrow bimodule give the sharp bound even under just Ext¹ and Ext² vanishing. [Two dual-number vertices](notes/2026-12-04-155133-two-dual-number-vertices-and-an-arbitrary-arrow-bimodule.md) No infinite family is possible in finite global dimension if both split vertex corners are representation finite. The Cartan determinant +1 forces quadratic endomorphism growth along any infinite compatible family. [Exceptional pairs](notes/2026-12-04-141253-presilting-complexes-for-bipartite-graded-quivers.md) · [Corner restrictions and the socle quotient obstruction](notes/2026-12-04-141253-two-simple-algebras-with-prescribed-tops-and-socles.md) · [Endomorphism growth](notes/2026-12-04-141253-quadratic-endomorphism-growth-in-rank-two.md) · [Vertex identifications](notes/2026-12-04-141253-positive-extensions-after-identifying-vertices.md) Every split two-simple special biserial algebra of finite global dimension has a monomial presentation. In radical cube zero, the bound also holds for every split loopless two-simple tame algebra, including in infinite projective dimension. [Kronecker components](notes/2026-12-04-165741-first-syzygies-for-special-biserial-algebras-with-radical-cube-zero.md) [Boundary relations and one-point extensions](notes/2026-12-04-165216-one-point-extensions-of-torsionless-finite-algebras-and-boundary-relations.md) Whether two simples suffice in general remains open. [Six-simple construction](notes/2026-12-04-052211-six-simple-algebras-with-arbitrarily-many-bricks.md) In the split loopless radical-cube-zero case an excess requires positive integral two-step Betti growth on both sides, as well as a member with mixed top and one with mixed socle. [Alternating syzygies on two vertices](notes/2026-12-04-204039-alternating-syzygies-and-integral-growth-in-two-simple-algebras.md). At two simples, a finite-global-dimension radical embedding into a split directed algebra forces quadratic monomial relations and global dimension at most three. Thus all module families satisfy the sharp bound. [Two simple types and a directed radical extension](notes/2026-12-04-213747-two-simple-algebras-with-a-radical-embedding-into-a-directed-algebra.md). [Current status](STATUS.md#sop-004).

<a id="sop-005"></a>

### SOP-005: Radical cube zero

Priority: **Medium** — clean Loewy-length boundary right above `(rad A)² = 0` (split self-injective case already settled).

Can a finite-dimensional algebra with `(rad A)³ = 0` admit an oversized or infinite all-degree self-orthogonal subcategory, either in finite global dimension or in general?

Over a split self-injective algebra of radical cube zero every self-orthogonal module is projective. At two simples the split finite-global-dimension case also satisfies the bound. [Two simples and radical cube zero](notes/2026-12-04-074556-two-simple-algebras-with-radical-cube-zero.md) For arbitrary split radical-cube-zero algebras it holds when the separated quiver is Dynkin, and it holds for all split radical-cube-zero special biserial algebras. [First syzygies in radical cube zero](notes/2026-12-04-165741-first-syzygies-for-special-biserial-algebras-with-radical-cube-zero.md) The finite-global-dimension and general cases at unrestricted rank remain open. [Proof and Zhang–Zhou's theorem](notes/2026-12-04-030705-self-orthogonality-at-radical-cube-zero.md)

Context: Over split algebras, `M(rad A)² = 0` bounds self-orthogonal modules and `(rad A)² = 0` bounds all presilting complexes ([boundedness-counterexample:86](../boundedness-counterexample/CLAIMS.md#86-bounds-for-two-radical-layers-and-radical-square-zero-complexes)). By contrast, commutative split local algebras with `J³ = 0` and `dim J² = 3` already admit infinite functorially finite `Ext¹`-rigid subcategories ([auslander-questions:81](../auslander-questions/CLAIMS.md#81-exact-subcategory-universality-the-degree-two-ext-wall-and-matrix-thresholds-for-word-reversal-commutative-local-algebras)), while the word-reversal embedding hits a degree-two Ext wall. Any split counterexample would also give perfect excess in global dimension two. [From radical cube zero to global dimension two](notes/2026-12-04-174557-radical-cube-zero-excess-and-presilting-in-global-dimension-two.md). [Current status](STATUS.md#sop-005).

<a id="sop-006"></a>

### SOP-006: Infinite self-orthogonal subcategories in positive characteristic

Over a field of positive characteristic, does there exist a finite-dimensional algebra admitting an infinite self-orthogonal subcategory, either in finite global dimension or in general?

Answer: Yes. For every prime p and every field k of positive transcendence degree over 𝔽ₚ, a single finite-dimensional k-algebra of global dimension at most 198 carries an infinite self-orthogonal subcategory. The finite-field construction also gives existence over every field of positive characteristic. [Claim 3](CLAIMS.md#3-infinite-all-degree-self-orthogonal-families-over-finite-fields) [Proof](notes/2026-12-03-144405-infinite-self-orthogonal-families-in-positive-characteristic.md) · [Current status](STATUS.md#sop-006).

<a id="sop-007"></a>

### SOP-007: Infinite self-orthogonal subcategories over finite fields

Over a finite field `𝔽_q`, does there exist a finite-dimensional algebra admitting an infinite self-orthogonal subcategory (in finite global dimension or in general)? Likewise, can an algebra over `𝔽_q` admit an infinite functorially finite `Ext¹`-rigid subcategory?

**Yes to both questions.** Over every finite field one finite-dimensional algebra of finite global dimension has infinitely many pairwise nonisomorphic indecomposable modules with all positive Ext groups zero between every ordered pair. A separate algebra of global dimension at most four has an infinite functorially finite Ext¹-rigid subcategory. [Finite-field construction](notes/2026-12-04-014920-infinite-self-orthogonal-families-over-finite-fields.md) · [Functorially finite example](notes/2026-12-04-003255-tubular-tensor-powers-over-finite-fields.md) · [Current status](STATUS.md#sop-007).

---

## II. Classes of algebras

Note that the interval algebras of [boundedness-counterexample:84](../boundedness-counterexample/CLAIMS.md#84-finite-pd-boundedness-fails-over-every-field) and [claim 106](../boundedness-counterexample/CLAIMS.md#106-an-infinite-self-orthogonal-subcategory-over-one-algebra-of-finite-global-dimension) have acyclic quivers (hence are triangular and quasi-hereditary) and carry positive gradings with semisimple degree-zero part. The questions below target the classical algebra classes that remain untouched.

<a id="sop-008"></a>

### SOP-008: Tame algebras

Priority: **High** — iconic representation-type boundary; special biserial/string/gentle/canonical/tubular progress makes general tame a natural flagship target.

Over an algebraically closed field, does every tame finite-dimensional algebra satisfy Boundedness and forbid infinite self-orthogonal subcategories? In particular, what holds for Brauer graph algebras, special biserial / string algebras, canonical algebras, and tubular algebras?

Self-injective special biserial algebras, including Brauer graph algebras, have only projective self-orthogonal modules. Gentle, canonical and tubular algebras also satisfy the summand bound and forbid infinite families. All special biserial and string algebras forbid infinite families, already under pairwise Ext¹ vanishing. The sharp bound holds for every string algebra and for special biserial algebras with at most one independent undirected cycle per component. Every tame algebra has a uniform finite bound on rigid family size, and every self-injective tame algebra satisfies the sharp bound. The sharp bound also holds for radical-cube-zero special biserial algebras and for presentations whose socle binomials all start at sources or all end at sinks. [First syzygies in radical cube zero](notes/2026-12-04-165741-first-syzygies-for-special-biserial-algebras-with-radical-cube-zero.md) · [Boundary relations and one-point extensions](notes/2026-12-04-165216-one-point-extensions-of-torsionless-finite-algebras-and-boundary-relations.md) The sharp bound for general special biserial and tame algebras remains open. [Tame algebras and radical layers](notes/2026-12-04-135431-rigid-families-over-tame-algebras-and-their-radical-layers.md) [Signed coverings of string algebras](notes/2026-12-04-131418-signed-coverings-and-the-summand-bound-for-string-algebras.md) [Tree and one-cycle quivers](notes/2026-12-04-083112-self-orthogonal-strings-on-trees-and-one-cycle-quivers.md) [Special biserial algebras](notes/2026-12-04-081940-rigid-families-in-quiver-diagrams.md#special-biserial-algebras) [Proofs and sources](notes/2026-12-04-034421-self-orthogonality-for-special-biserial-gentle-and-tubular-algebras.md) · The bound also holds whenever no band uses only arrows occurring in socle binomial relations. [Socle relations and domestic special biserial algebras](notes/2026-12-04-213747-socle-relations-and-domestic-special-biserial-algebras.md). All split domestic special biserial algebras satisfy the sharp bound, as do finite convex subcategories of repetitive finite-global-dimension gentle algebras. The general special biserial case reduces to triangular algebras. [The sharp bound for domestic special biserial algebras](notes/2026-12-04-220601-summand-boundedness-for-all-domestic-special-biserial-algebras.md) · [Brauer graph corners and convex repetitive subcategories](notes/2026-12-04-220601-triangular-special-biserial-corners-and-convex-repetitive-subcategories.md). [Current status](STATUS.md#sop-008).

<a id="sop-009"></a>

### SOP-009: Monomial algebras

Does every monomial finite-dimensional algebra (especially of finite global dimension) satisfy Boundedness and forbid infinite self-orthogonal subcategories?

**Yes over every field.** For every finite-dimensional monomial algebra A=kQ/I the maximum number of distinct indecomposable summands in a self-orthogonal module is exactly n(A). No infinite self-orthogonal family exists. In finite global dimension the ordinary dimension vectors are primitively independent. The proof realizes A as a corner of a finite-dimensional algebra of global dimension at most two and applies the finite-global-dimension result to graded interval covers. [Monomial algebras as corners in global dimension two](notes/2026-12-04-162956-all-monomial-algebras-are-corners-in-global-dimension-two.md) · [Current status](STATUS.md#sop-009).

<a id="sop-010"></a>

### SOP-010: Incidence algebras of finite posets

Does every incidence algebra of a finite poset satisfy Boundedness and forbid infinite self-orthogonal subcategories?

**No to both assertions** (`proved/agent`). There is one finite connected poset W whose incidence algebra over every characteristic-zero field has an infinite self-orthogonal subcategory. The direct sum of any |W|+1 distinct indecomposables in the constructed family violates Boundedness. [Proof](notes/2026-12-03-234201-self-orthogonal-modules-over-incidence-algebras.md) · [Current status](STATUS.md#sop-010).

<a id="sop-011"></a>

### SOP-011: `τ`-tilting finite and brick-finite algebras

Priority: **High** — central bridge to `τ`-tilting theory; already settled through `pd ≤ 3` by [Claim 89](CLAIMS.md#89-lowering-projective-dimension-by-a-torsion-class).

Does `τ`-tilting finiteness (or brick-finiteness / E-finiteness) imply finite-pd Boundedness, or forbid infinite self-orthogonal subcategories over algebras of finite global dimension?

**Yes through projective dimension three.** For a τ-tilting finite algebra over any field, the summand classes form an integral direct summand in this range. Thus ambient global dimension at most three excludes infinite families. The integral bound and the full-rank generation criterion also hold for four-term presilting complexes. Higher projective dimensions remain open. [Four-term presilting complexes](notes/2026-12-04-133940-summand-bounds-in-three-and-four-term-silting-intervals.md) [Tilting and the highest Ext group](notes/2026-12-04-055135-lowering-projective-dimension-by-a-torsion-class.md) Silting-discrete algebras satisfy finite-pd Boundedness ([boundedness-counterexample:3](../boundedness-counterexample/CLAIMS.md#3-oversized-presilting-objects-have-no-silting-sub-sum-and-a-non-admissible-thick-closure)), and `τ`-tilting finite algebras force every 3-term presilting complex to be partial silting ([claim 7](../boundedness-counterexample/CLAIMS.md#7-three-term-presilting-objects-complete-when-the-two-term-silting-objects-above-them-have-a-minimal-element)). At any node an entire family transfers to one branch deletion. This proves the sharp bound for all quotients in Ringel’s wild τ-tilting finite family in arbitrarily high global dimension. Even from representation-finite type, the first top-Ext tilt can have infinitely many bricks; its embedded Kronecker category gives the exact second top-Ext test. [Node theorem](notes/2026-12-04-135750-self-orthogonal-families-at-a-node.md) · [The first top-Ext tilt](notes/2026-12-04-135750-finite-rank-endomorphisms-and-loss-of-brick-finiteness-after-tilting.md) Finite-pd self-orthogonal modules lift uniquely across finite free central Artinian deformations. [Central lifting](../boundedness-counterexample/notes/2026-12-04-135750-unique-lifting-of-finite-pd-self-orthogonal-modules-over-central-deformations.md) Also End(R⊕R/rad R) has little finitistic dimension at most two for any self-injective R, including wild commutative local bases giving τ-tilting finite examples. [Endomorphism algebra](notes/2026-12-04-135750-endomorphisms-of-the-regular-module-and-the-simples.md) Every known finite-gl.dim counterexample is `τ`-tilting infinite. [Current status](STATUS.md#sop-011).

<a id="sop-012"></a>

### SOP-012: Koszul algebras

Can a Koszul algebra (especially of finite global dimension) admit an oversized or infinite self-orthogonal subcategory?

**Yes** (`proved/agent`). Over every characteristic-zero field a connected split basic Koszul algebra with 2,556 simple types and global dimension at most 34 has an infinite family of mutually self-orthogonal indecomposables. Each has a linear graded projective resolution, and the Ext vanishing holds after forgetting the grading. An infinite family also exists in positive characteristic over fields of positive transcendence degree. Finite oversized families exist over every field. [Proof](notes/2026-12-03-191955-self-orthogonal-families-of-linear-modules-over-koszul-algebras.md) · [Current status](STATUS.md#sop-012).

<a id="sop-013"></a>

### SOP-013: Higher Auslander algebras

Does every `d`-Auslander algebra (`gl.dim A = dom.dim A = d ≥ 3`, e.g. endomorphism algebras of `d`-cluster tilting modules) satisfy Boundedness and forbid infinite self-orthogonal subcategories?

**No to both assertions** (`proved/agent`). A type A higher Auslander algebra with global and dominant dimensions both d has an infinite self-orthogonal subcategory over every characteristic-zero field. Finite sums from the family exceed the number of simple modules. [Proof](notes/2026-12-04-000321-boolean-lattices-and-type-a-higher-auslander-algebras.md) · [Current status](STATUS.md#sop-013).

<a id="sop-014"></a>

### SOP-014: Fractionally Calabi–Yau algebras

Does every finite-global-dimension algebra whose bounded derived category `D^b(mod A)` is fractionally Calabi–Yau (`S^a ≅ [b]` for some `a ≥ 1`, `b ∈ ℤ`) satisfy Boundedness and forbid infinite self-orthogonal subcategories?

**No to both assertions** (`proved/agent`). The incidence algebra of one Boolean lattice has Serre functor satisfying S³ ≅ [d] and has an infinite self-orthogonal subcategory over every characteristic-zero field. Finite sums from the family exceed the number of simple modules. [Proof](notes/2026-12-04-000321-boolean-lattices-and-type-a-higher-auslander-algebras.md) · [Current status](STATUS.md#sop-014).

<a id="sop-015"></a>

### SOP-015: Group algebras, Hopf algebras, and commutative Artinian algebras

Priority: **Medium** — finite group algebras, cocommutative char-`p` Hopf, and complete intersections are settled; non-cocommutative Hopf is a clean target while commutative Artinian overlaps with commutative ARC.

Can a finite group algebra `kG` (in characteristic `p`), a finite-dimensional Hopf algebra, or a commutative Artinian algebra admit an oversized or infinite self-orthogonal subcategory?

Finite group algebras and, more generally, finite-dimensional cocommutative Hopf algebras in characteristic p have only projective self-orthogonal modules. The same holds for commutative Artinian complete intersections. The unrestricted Hopf and commutative Artinian cases remain open. [Proof and sources](notes/2026-12-04-012635-self-orthogonality-for-group-algebras-and-translation-orbits.md#group-algebras-and-complete-intersections) · [Current status](STATUS.md#sop-015).

---

## III. Approximations, maximality, and exact-category invariants

<a id="sop-016"></a>

### SOP-016: Functorially finite infinite self-orthogonal subcategories

Can an infinite all-degree self-orthogonal subcategory `𝒲 ⊆ mod A` be functorially finite—or even contravariantly or covariantly finite—either in general or in finite global dimension? What about the intermediate `Ext¹ = Ext² = 0` functorially finite case?

**No for all-degree vanishing over any finite-dimensional algebra.** With either right or left approximations and Ext vanishing in degrees 1 through t, only finitely many indecomposable members have Loewy length at most t. Taking t equal to the Loewy length of A gives finite type. **Yes for Ext¹=Ext²=0.** An infinite functorially finite family exists in finite global dimension over every finite field and over the algebraic numbers. [Approximation theorem](notes/2026-12-04-044323-one-sided-approximations-and-loewy-length.md) · [Tubular tensor cube](notes/2026-12-04-003255-tubular-tensor-powers-over-finite-fields.md) · [Current status](STATUS.md#sop-016).

<a id="sop-017"></a>

### SOP-017: Finite maximal oversized self-orthogonal modules

Priority: **High** — the ordinary-module question is settled. Maximality in the whole perfect category remains open.

Over an algebra of finite global dimension, can a *maximal* finite self-orthogonal module `M ∈ mod A` (or a *maximal* finite presilting complex `P ∈ K^b(proj A)`) have `|M| > n(A)`? Equivalently, once a self-orthogonal module in finite global dimension has more than `n(A)` summands, must it always sit inside an infinite self-orthogonal subcategory?

**Yes for modules over every field.** There are connected algebras with 64 simple types and global dimension at most 17 on which a finite maximal self-orthogonal module has arbitrarily large excess as the algebra varies. Such a module admits no enlargement to an infinite self-orthogonal family of modules. Starting with a finite part of an infinite seed nevertheless yields an infinite extension by perfect complexes. [Extension in the perfect category](notes/2026-12-04-143005-perfect-extensions-of-finite-maximal-ordinary-modules.md) A two-source enlargement gives the same prescribed excess at 66 simples with maximality among all pretilting complexes, using vanishing in every nonzero shift. Maximality under just positive vanishing is open. [Finite maximal pretilting complexes](notes/2026-12-04-182528-finite-maximal-oversized-pretilting-complexes.md). [Finite maximal self-orthogonal modules](notes/2026-12-04-141436-finite-maximal-oversized-self-orthogonal-modules.md)

The original question generalizes [CAMPAIGN-MAXIMAL-COMPLETION.md](../boundedness-counterexample/CAMPAIGN-MAXIMAL-COMPLETION.md) to the structural question of whether finite maximal oversized cliques exist at all in finite global dimension. An oversized module of the same excess can exclude every nonzero shift of an ordinary module from its presilting partners; more generally both of its complete perpendiculars can have arbitrarily large minimum width. [Width of both complete perpendiculars](notes/2026-12-04-192033-wide-complete-perpendiculars-of-oversized-self-orthogonal-modules.md). [Current status](STATUS.md#sop-017).

<a id="sop-018"></a>

### SOP-018: Finite maximal undersized self-orthogonal modules in finite global dimension

Over an algebra of finite global dimension, can a *maximal* finite self-orthogonal module `M ∈ mod A` (or a *maximal* finite presilting complex `P ∈ K^b(proj A)`) have `|M| < n(A)`?

Yes to both. Liu and Zhou prove that a single indecomposable module over a three-simple algebra of global dimension two is maximal among all perfect presilting complexes. The example descends to every field. The difference between the simple count and the summand count can be arbitrarily large for connected algebras of global dimension two, the least possible global dimension. [Liu–Zhou, Proposition 1.4 and Remark 1.5 (arXiv v2)](https://arxiv.org/pdf/2302.12502v2#page=5) · [Claim 26](CLAIMS.md#26-undersized-maximal-presilting-modules-in-global-dimension-two) · [Current status](STATUS.md#sop-018).

<a id="sop-019"></a>

### SOP-019: Maximum overlap with tilting and silting objects

Priority: **Low** — technical combinatorial barrier compared to the core structural questions.

Can an oversized presilting complex `P ∈ K^b(proj A)` (or an oversized finite-pd self-orthogonal module `M`) share `n(A) - 2` indecomposable summands with a silting/tilting object—in particular, can an oversized finite-pd self-orthogonal module contain `n(A) - 2` indecomposable projectives?

Context: By [boundedness-counterexample:6](../boundedness-counterexample/CLAIMS.md#6-oversized-presilting-objects-have-no-almost-complete-silting-summand-rank-two-reduces-to-non-completable-objects), no `n(A) - 1` summands of an oversized presilting object can be partial silting, so `n(A) - 2` is the sharp upper bound. By Iyama–Yang silting reduction, containing `n(A) - 2` projectives reduces to an oversized presilting object over a two-simple derived quotient dg algebra. [Current status](STATUS.md#sop-019).

<a id="sop-020"></a>

### SOP-020: `ENO-004` in finite global dimension

Over an algebra `A` of finite global dimension, can an extension- and summand-closed (or resolving) subcategory `ℰ ⊆ mod A` with a finite Ext-progenerator and enough Ext-injectives have infinitely many isomorphism classes of indecomposable Ext-injectives?

Context: General `ENO-004` is refuted over symmetric and 1-Gorenstein algebras ([enomoto-questions:38](../enomoto-questions/CLAIMS.md#38-infinitely-many-mutually-orthogonal-self-orthogonal-modules-over-one-algebra)), where `Ext^{>0}(W, A) = 0` holds automatically for `A ∈ W`. In finite global dimension, `Ext^{>0}(W, A) = 0` forces `W ⊆ proj A`, so the symmetric mechanism cannot transfer directly. [Current status](STATUS.md#sop-020).

<a id="sop-021"></a>

### SOP-021: `Proj = Inj` (`ENO-002`) in finite global dimension

Over an algebra `A` of finite global dimension, can an extension- and summand-closed subcategory `ℰ ⊆ mod A` with enough Ext-projectives, enough Ext-injectives, a finite Ext-progenerator `P`, and a finite Ext-injective cogenerator `I` satisfy `|P| ≠ |I|`?

Context: General `ENO-002` fails in infinite global dimension ([enomoto-questions:38](../enomoto-questions/CLAIMS.md#38-infinitely-many-mutually-orthogonal-self-orthogonal-modules-over-one-algebra) gives `|P| = 50`, `|I| = 50 + r`; [auslander-questions:81](../auslander-questions/CLAIMS.md#81-exact-subcategory-universality-the-degree-two-ext-wall-and-matrix-thresholds-for-word-reversal-commutative-local-algebras) embeds it into commutative local `J³ = 0`). The hereditary exact arrow category of [boundedness-counterexample:91](../boundedness-counterexample/CLAIMS.md#91-hereditary-exact-categories-with-infinite-derived-generation-dimension) over a finite-gl.dim algebra has `|P| = |I| = 2|M|`. [Current status](STATUS.md#sop-021).

<a id="sop-022"></a>

### SOP-022: Oversized finite-pd Wakamatsu tilting modules

Priority: **Low** — WTC itself is already refuted over every field (including finite fields, by undersized `pd = 0` projective-injective witnesses via `hexagon:2612.03817v1` / `PALOMAR-2026-12-24-000158`); this asks for the opposite (oversized finite-pd) direction.

Over a finite-dimensional algebra of infinite global dimension, can an oversized (`|T| > n(A)`) self-orthogonal module of finite projective dimension be Wakamatsu tilting?

Context: In finite global dimension, every Wakamatsu tilting module is tilting and hence has `|T| = n(A)`. General WTC is already refuted over `𝔽₂(q, H₁, H₂)` (audited, [consequences note](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md)) and over fields with an infinite-order element by an **undersized** (`|W| < n(Γ)`) `pd = 0` projective-injective Wakamatsu tilting module; finite-field WTC remains open. We also have oversized faithfully balanced finite-pd modules in finite global dimension ([boundedness-counterexample:88](../boundedness-counterexample/CLAIMS.md#88-excess-at-arbitrarily-high-dominant-dimension)) and oversized infinite-pd Wakamatsu tilting modules ([enomoto-questions:38](../enomoto-questions/CLAIMS.md#38-infinitely-many-mutually-orthogonal-self-orthogonal-modules-over-one-algebra)), leaving oversized finite-pd Wakamatsu tilting modules open. [Current status](STATUS.md#sop-022).

---

## IV. Internal anatomy and endomorphism algebras in finite global dimension

<a id="sop-023"></a>

### SOP-023: Self-orthogonal families of bricks in finite global dimension

Over an algebra of finite global dimension, can an oversized or infinite self-orthogonal family consist entirely of bricks (`End_A(W_i) = k`, allowing nonzero cross-Homs in both directions)?

**Yes, including an infinite family on one algebra.** Over ℂ a finite-dimensional algebra of global dimension at most four has infinitely many pairwise nonisomorphic bricks with one-dimensional Hom in both directions and zero positive Ext between every pair. Their finite sums give unbounded excess. [Infinite brick family](notes/2026-12-04-022507-infinite-self-orthogonal-families-of-bricks.md) · [Six-simple construction](notes/2026-12-04-052211-six-simple-algebras-with-arbitrarily-many-bricks.md) · [Current status](STATUS.md#sop-023).

<a id="sop-024"></a>

### SOP-024: Local or uniserial summands without a positive grading

Priority: **Low** — headline local-summand case is settled (`gl.dim = 4`, `pd = 3`, 6 simples) and infinite-pd uniserials are settled; remaining finite-pd uniserial case is narrow.

Without assuming a positive grading with semisimple degree-zero part, can an oversized finite-pd self-orthogonal module have all indecomposable summands local (simple top) or uniserial?

**Yes for local summands.** For every r≥2 over an infinite field, a six-simple algebra of global dimension four has r mutually self-orthogonal bricks of projective dimension three, all with the same simple top. These examples have nonsimple socles. The finite-pd uniserial question remains open. If infinite projective dimension is allowed, five simples suffice for arbitrarily many mutually self-orthogonal uniserials of length four in characteristic zero. [Length-four uniserial families](notes/2026-12-04-074147-uniserial-families-from-two-polygons.md) In split finite global dimension a counterexample needs an oriented cycle and a summand of length at least three. [Short uniserials and acyclic quivers](notes/2026-12-04-054541-short-uniserial-summands-and-acyclic-quivers.md) [Simple tops and projective dimension three](notes/2026-12-04-053553-local-bricks-of-projective-dimension-three.md) Over an algebraically closed field, a positive grading with semisimple degree-zero part forces the summand bound for simple tops. [Graded bound](../boundedness-counterexample/CLAIMS.md#100-boundedness-for-semibricks-and-local-summands-over-graded-algebras) · [Current status](STATUS.md#sop-024).

<a id="sop-025"></a>

### SOP-025: Oversized indecomposable families of a single dimension vector

Over an algebra of finite global dimension, can there exist more than `n(A)` pairwise nonisomorphic *indecomposable* mutually self-orthogonal modules sharing a single dimension vector?

**Yes** (`proved/agent`). For every characteristic-zero field and every integer L ≥ 1 there is a connected algebra A of finite global dimension with infinitely many distinct vectors each shared by more than L·n(A) mutually self-orthogonal indecomposable module types. For each common vector v, all Hom spaces between the selected modules of vector v have dimension χ(v,v). Over any infinite field, six simples suffice for any prescribed finite number of bricks of one vector. [Six-simple construction](notes/2026-12-04-052211-six-simple-algebras-with-arbitrarily-many-bricks.md) [Proof](notes/2026-12-03-153508-indecomposable-self-orthogonal-modules-of-one-dimension-vector.md) · [Current status](STATUS.md#sop-025).

<a id="sop-026"></a>

### SOP-026: Dimension growth of infinite self-orthogonal families in finite global dimension

For an infinite self-orthogonal family `{X_n}` over an algebra of finite global dimension, can `dim_k X_n` grow polynomially—or linearly—in `n`, or must the dimensions grow exponentially?

**Yes to both.** A single finite-dimensional complex algebra of global dimension at most six has pairwise nonisomorphic, mutually self-orthogonal indecomposables of projective dimension three and dimension exactly cn for every n ≥ 1, for a fixed positive integer c. [Projective dimension three](notes/2026-12-04-020743-infinite-self-orthogonal-families-of-projective-dimension-three.md) · [Linear construction](notes/2026-12-04-005911-linear-growth-from-truncated-lie-cochains.md) · Earlier quadratic family · [Current status](STATUS.md#sop-026).

<a id="sop-027"></a>

### SOP-027: Endomorphism algebras of oversized finite-pd modules

Priority: **Low** — Iwanaga–Gorensteinness, finite `findim`, and the brick/double-centralizer obstructions ([Claim 106](CLAIMS.md#106-finite-finitistic-dimension-for-oversized-endomorphism-algebras), [Claim 108](CLAIMS.md#108-socle-images-for-self-injective-endomorphism-algebras)) already capture the main conceptual picture; remaining strict-excess self-injectivity is technical.

For an oversized self-orthogonal module `M` over a finite-global-dimension algebra `A`, can `End_A(M)` be self-injective, symmetric, or Iwanaga–Gorenstein? Can `End_A(M)` have finite finitistic dimension?

**Yes for Iwanaga–Gorensteinness and finite finitistic dimension.** Over one complex algebra of finite global dimension, self-orthogonal modules have arbitrarily many distinct summands and endomorphism algebras of left and right self-injective dimension seven. Any example with self-injective endomorphisms must have its Serre translate outside the thick subcategory generated by the module. Over an algebraically closed field a weakly symmetric endomorphism algebra is impossible when all summands are bricks. For any self-injective example the socle maps of the endomorphism algebra produce a semibrick of size |M|, and the double centralizer map must fail. The general symmetric and self-injective existence questions remain open. [Socle images and the double centralizer](notes/2026-12-04-071011-socle-images-for-self-injective-endomorphism-algebras.md) [Serre duality and the heart obstruction](notes/2026-12-04-042515-pretilting-complexes-in-no-heart.md) [Iwanaga–Gorenstein construction](notes/2026-12-04-031710-iwanaga-gorenstein-endomorphism-algebras-of-oversized-modules.md) · [Current status](STATUS.md#sop-027).

---

## V. Derived categories, geometry, and large modules

<a id="sop-028"></a>

### SOP-028: Geometric realization in `D^b(coh X)`

Does there exist a smooth projective variety `X` whose bounded derived category `D^b(coh X)` admits an oversized presilting object (`|P| > rank K₀(X)`), an infinite presilting family, or a nonzero presilting object inside a geometric phantom?

**Yes.** A single smooth projective rational variety over ℚ with a full exceptional collection has infinitely many pairwise nonisomorphic indecomposable vector bundles with all mutual positive Ext zero. Its K₀ is free of finite rank, so the finite direct sums have unbounded excess. Over every field, smooth projective rational varieties realize arbitrarily large summand-to-rank ratios as the variety varies. The bundles have positive rank. There is also a smooth projective complex variety with infinitely many indecomposable presilting complexes of zero integral class. A smooth projective complex variety has an admissible phantom containing a nonzero presilting object with scalar endomorphisms. [Geometric phantom construction](notes/2026-12-04-032119-a-presilting-object-in-a-geometric-phantom.md) [Claim 153](CLAIMS.md#153-self-orthogonal-vector-bundles-on-smooth-projective-rational-varieties) · [Class-zero complexes on a variety](notes/2026-12-03-205530-indecomposable-presilting-complexes-of-class-zero.md#geometric-consequence) · [Current status](STATUS.md#sop-028).

<a id="sop-029"></a>

### SOP-029: Indecomposable class-zero presilting complexes

Over a finite-global-dimension algebra `A`, does `K^b(proj A)` admit a nonzero *indecomposable* presilting object `P` with `[P] = 0` in `K₀(per A)`?

**Yes, over every field.** A connected algebra of finite global dimension can have arbitrarily many such complexes, each with endomorphism ring k and nonzero self-Hom in degree −1. All positive Hom groups between the examples vanish. In characteristic zero one algebra of global dimension at most 138 admits an infinite family. One algebra also suffices for an infinite family over every field of positive transcendence degree over 𝔽ₚ. [Claim 76](CLAIMS.md#76-indecomposable-presilting-complexes-of-class-zero) · [Necessity of negative self-Hom](../boundedness-counterexample/CLAIMS.md#5-phantom-presilting-objects-necessarily-have-negative-self-hom) · [Current status](STATUS.md#sop-029).

<a id="sop-030"></a>

### SOP-030: Iyama–Yang Conjecture 6.2

For a finite-dimensional algebra `A` (nontrivial only when `gl.dim A = ∞`), if `per A ⊆ C ⊆ D^b(mod A)` is a thick subcategory with finitely generated Grothendieck group `K₀(C)`, must `rank K₀(C) ≤ n(A)`? In particular, can the infinite-gl.dim families of [enomoto-questions:19](../enomoto-questions/CLAIMS.md#19-an-infinite-all-degree-self-orthogonal-family-over-one-ordinary-algebra) or [claim 38](../enomoto-questions/CLAIMS.md#38-infinitely-many-mutually-orthogonal-self-orthogonal-modules-over-one-algebra) produce a counterexample?

Answer: No, even with the free abelian Grothendieck group in Iyama–Yang's formulation. Over every field the local algebra k[x,y]/(x²,y(y−x)) realizes each finite free rank ≥ 2 in a thick subcategory containing its perfects. In characteristic zero the symmetric 50-simple family in the question also supplies examples, taking the opposite algebra for right modules. For any r ≥ 1, let T be the sum of the regular module and r distinct nonprojective family members. Its positive self-Ext vanishes, so T is silting in thick(T). That subcategory contains per A and has free Grothendieck group of rank 50+r by the silting basis theorem. [Iyama–Yang, Conjecture 6.2 and Theorem 6.3](https://arxiv.org/html/1408.2678v5#S6) · [Local example](../homological-implications/CLAIMS.md#95-arbitrary-free-grothendieck-ranks-over-a-commutative-four-dimensional-algebra) · [50-simple family](../enomoto-questions/CLAIMS.md#38-infinitely-many-mutually-orthogonal-self-orthogonal-modules-over-one-algebra) · [Current status](STATUS.md#sop-030).

<a id="sop-031"></a>

### SOP-031: Homological ring epimorphisms and wide subcategories in finite global dimension

Over an algebra `A` of finite global dimension, can there exist a homological ring epimorphism `A → R` to a finite-dimensional algebra `R` with `n(R) > n(A)`, or a homological wide subcategory of `mod A` with more than `n(A)` (or infinitely many) relative simples?

Answer: A finite-dimensional target of a homological k-algebra epimorphism satisfies `gl.dim R ≤ gl.dim A` and `n(R) ≤ n(A)`. Restriction preserves all Ext groups and induces a split injection on integral K₀. A homological wide subcategory can have infinitely many relative simples even over the two-arrow Kronecker algebra. Its equal-dimension semistable category contains a stable object for each monic irreducible polynomial over the ground field. [Proof of both assertions](notes/2026-12-03-151240-self-orthogonal-families-at-one-stability-phase.md#the-rank-bound-and-homological-wide-subcategories) · [Current status](STATUS.md#sop-031).

<a id="sop-032"></a>

### SOP-032: Structure of big tilting completions in `Mod A`

Priority: **High** — structure of infinite-dimensional tilting completions (`Mod A`) and directly linked to `SOP-017` and `SOP-040`.

For an oversized finite-pd module `M` (or an infinite self-orthogonal subcategory `𝒲`) over a finite-global-dimension algebra `A`, what is the structure of the associated big tilting module `T ∈ Mod A` for the finite-type tilting class `M^⊥` (resp. `𝒲^⊥`)? Must `T` have genuinely infinite-dimensional indecomposable summands (such as generic, endofinite, or superdecomposable pure-injective summands), or can `T` decompose as a direct sum of finite-dimensional modules?

Every such tilting class has a countable-dimensional generator. A sum of finite-dimensional modules would give a classical tilting module containing the family, so no pathological completion is pure projective. Every representative has a countably infinite-dimensional direct summand. Every pure-injective member of the kernel splits into indecomposables and has only finitely many finite-dimensional indecomposable summand types. Thus an infinite family has no pure-injective representative. In the finite oversized case a pure-injective representative would have a countably infinite-dimensional indecomposable summand. [Finite summands and filtration depth](notes/2026-12-04-153516-finite-summands-of-pure-injective-tilting-kernels.md) Over every field a connected ten-simple example of global dimension four forces both a countably infinite-dimensional indecomposable and a countably infinite-dimensional module with no indecomposable summands in every representative. In particular none of its representatives admits a decomposition into indecomposables. [Prüfer and Leavitt summands](notes/2026-12-04-150227-pruefer-and-leavitt-summands-in-every-tilting-completion.md) The general indecomposable-summand question remains open. [Pure-injective summands and finite hulls](notes/2026-12-04-142452-pure-injective-summands-of-tilting-completions.md) · [Countable tilting modules and pure projectivity](notes/2026-12-04-130212-countable-big-tilting-completions-and-pure-projectivity.md) · A first-Ext semibrick presentation forces an infinite-dimensional indecomposable in every nonclassical representative. Every finite first-Ext list over a hereditary algebra has such a presentation. [Semibricks and indecomposable tilting summands](notes/2026-12-04-210903-relative-injective-envelopes-of-semibricks-and-indecomposable-tilting-summands.md) · [Finite first-extension tests over hereditary algebras](notes/2026-12-04-210903-semibrick-presentations-of-finite-first-extension-tests-over-hereditary-algebras.md). One finite bimodule sends the mapping-torus bricks to the Kronecker preprojectives; its right adjoint pulls back their right class to the Lukas class, but a nonzero reverse second extension prevents the direct kernel transfer. [The Kronecker preprojectives from the mapping-torus bricks](notes/2026-12-04-220601-a-finite-bimodule-from-self-orthogonal-bricks-to-kronecker-preprojectives.md). [Current status](STATUS.md#sop-032)

<a id="sop-033"></a>

### SOP-033: Hom-finiteness of `per A / thick(M)` and the Telescope Conjecture in finite global dimension

For an oversized self-orthogonal module `M` over a finite-global-dimension algebra `A`, can the Verdier quotient `per A / thick(M)` ever be Hom-finite? More generally, can oversized or infinite self-orthogonal families over finite-global-dimension algebras yield a non-compactly-generated smashing subcategory of `D(Mod A)` (refuting the Telescope Conjecture in finite global dimension)?

**Yes to both questions.** The quotient is always Hom-finite. For oversized M, the images of A and DA have nonzero Hom in infinitely many negative degrees. The earlier obstructions to bounded t-structures, bounded co-t-structures and silting objects still apply. [Claim 102](CLAIMS.md#102-hom-finiteness-of-perfect-quotients-by-presilting-objects) · [Structure of the quotient](../boundedness-counterexample/notes/2026-12-02-234030-exact-arrow-categories-and-periodic-filtrations.md#a-quotient-without-silting-objects)

In every positive characteristic a finite incidence algebra of global dimension two has a smashing subcategory that its perfect objects do not generate. On a connected algebra of finite global dimension one can realize such a subcategory properly inside Loc(M) for an oversized M. The localizing closure of a self-orthogonal family of finite modules in finite global dimension is itself generated by the family, and needs infinitely many compact generators if the family has infinitely many indecomposable types. [Claim 103](CLAIMS.md#103-a-telescope-counterexample-in-global-dimension-two) · [Current status](STATUS.md#sop-033)

---

## VI. Foundational principles, dichotomies, and invariants

<a id="sop-034"></a>

### SOP-034: The self-orthogonal dichotomy (no finite intermediate excess)

Priority: **High** — flagship "Brauer–Thrall for self-orthogonality" conjecture.

For a finite-dimensional algebra `A` (especially of finite global dimension), must `so(A)`—and likewise `psilt(A)`—satisfy the sharp dichotomy `so(A) ≤ n(A)` or `so(A) = ∞`? Equivalently, does there exist a single algebra `A` with `n(A) < so(A) < ∞` (or `n(A) < psilt(A) < ∞`)?

**The ordinary dichotomy fails.** For each h≥1 one connected algebra over any prescribed field has exactly 66 simple types and global maximum so(A)=66+h. The maximum counts all finite modules, including those of infinite projective dimension. These algebras have infinite global dimension. Finite intermediate excess for ordinary modules in finite global dimension, and for perfect presilting complexes in any global dimension, remains open. [An exact finite maximum on 66 simples](notes/2026-12-04-171807-an-exact-finite-self-orthogonal-maximum-with-arbitrary-excess.md) In the perfect category torsionless-finite algebras have a uniform bound 2b−n, with b torsionless indecomposable types and n simple types. [Arbitrary-amplitude presilting over torsionless-finite algebras](notes/2026-12-04-174557-arbitrary-amplitude-presilting-over-torsionless-finite-algebras.md). Two Dynkin derived blocks give another finite arbitrary-amplitude bound; over two marked projective lines the same holds for arbitrary shifts of the point crossings. [Presilting in two-block dg gluings](notes/2026-12-04-182437-presilting-summand-bounds-for-dg-gluings-and-marked-projective-lines.md). In finite global dimension an eight-simple example has a class generated and cogenerated at its endpoints whose maximum lies between r and 4r+3. The corresponding double-centralizer condition characterizes when the two tests are compatible, and one can make the finite marked family faithfully balanced. [A finite bound for the marked intermediate images](notes/2026-12-04-184929-a-uniform-bound-for-intermediate-images-of-six-simple-bricks.md) · [Double centralizers and compatible endpoint tests](notes/2026-12-04-184929-double-centralizers-and-compatible-endpoint-tests.md) · [Intermediate images and faithfully balanced modules](notes/2026-12-04-184929-self-orthogonal-intermediate-images-and-faithfully-balanced-modules.md). The marked endomorphism algebra can be tame with radical square zero, even at arbitrarily large excess and global dimension four. Exactness of all intermediate images is detected by finitely many Hom tests over the endpoint Kronecker quiver. [Tame endomorphism algebras and relative rigidity](notes/2026-12-04-192033-tame-endomorphism-algebras-of-oversized-families-and-relative-euclidean-rigidity.md) · [Exactness tests on the endpoint Kronecker quiver](notes/2026-12-04-192033-kronecker-tests-for-exactness-of-intermediate-images.md). Full-coefficient intermediate-image rigid families have a uniform bound if their evaluations lie in a generator-cogenerator of endomorphism global dimension at most three. In the perfect category, any finite-support coherent crossing between two domestic weighted lines in characteristic zero gives a uniform bound. [Coefficient approximations for endpoint matrices](notes/2026-12-04-194051-coefficient-approximations-and-rigid-endpoint-matrices.md) · [Submodules of triple marks and the regular module](notes/2026-12-04-194051-submodules-of-the-triple-marks-and-the-regular-module.md) · [Finite-support gluings of domestic weighted lines](notes/2026-12-04-194051-presilting-bounds-for-finite-support-gluings-of-domestic-weighted-lines.md). Tilting the coefficient generator produces a faithfully balanced oversized family whose endomorphism algebra is quadratic monomial and torsionless-finite. [Tilting the coefficient generator](notes/2026-12-04-201239-tilting-the-coefficient-generator-for-the-triple-mark-families.md). [Current status](STATUS.md#sop-034)

The five-simple lens algebras still give an open smaller candidate. Their inflated sector has exact maximum m and their finite-projective-dimension sector has exact maximum five in algebraically closed characteristic zero. [The five-simple lens examples](notes/2026-12-04-150942-self-orthogonal-modules-in-the-five-simple-lens-algebras.md)

<a id="sop-035"></a>

### SOP-035: Unbounded excess versus infinite self-orthogonal subcategories

Priority: **High** — Brauer–Thrall II counterpart to `SOP-034`; untouched beyond external tensor products.

If `so(A) = ∞` over a fixed finite-dimensional algebra `A` (in general or in finite global dimension), must `mod A` contain an *infinite* self-orthogonal subcategory, rather than merely finite self-orthogonal modules of arbitrarily large `|M|` that are mutually incompatible?

**No in general.** One finite-dimensional complex algebra has arbitrarily large finite self-orthogonal families and no infinite one. The construction isolates labels (a,b) whose compatibility is equality of a²+b², and transfers the finite tests to the whole module category. The final algebra has infinite global dimension. In finite global dimension the same failure occurs under finitely many derived tests on ordinary modules; the question for the whole module category remains open. [Unbounded finite families with no infinite family](notes/2026-12-04-172332-unbounded-finite-self-orthogonal-families-with-no-infinite-family.md) · [A directed algebra with finite tests](notes/2026-12-04-172550-finite-directed-tests-with-unbounded-compatible-antichains.md) Resolving the annihilated loop by adjoining its simple to the regular module restores all old self-orthogonal families. [A finite-global-dimension node](notes/2026-12-04-174557-finite-global-dimension-nodes-and-resolving-the-tester-loop.md). Compatible tests by a partial tilting module of pd at most one and a partial cotilting module of id at most one can be imposed while retaining finite global dimension. The directed counterexample uses higher tests. [Partial tilting and cotilting tests in finite global dimension](notes/2026-12-04-182437-realizing-partial-tilting-and-cotilting-tests-in-finite-global-dimension.md). [Current status](STATUS.md#sop-035)

<a id="sop-036"></a>

### SOP-036: Derived invariance of module Boundedness and heart dependence

Priority: **High** — infinite-gl.dim derived non-invariance is already proved ([Claim 146](CLAIMS.md#146-derived-equivalence-can-change-module-boundedness-and-existence-of-an-infinite-family)); settling derived invariance *within finite global dimension* is fundamental.

Among finite-dimensional algebras (especially of finite global dimension), is `so(A) ≤ n(A)`—or the existence of an infinite self-orthogonal subcategory in `mod A`—invariant under derived equivalence `D^b(mod A) ≃ D^b(mod B)`? In particular: can `A` with `so(A) = n(A)` (e.g. `gl.dim A = 2`) be derived equivalent to `B` with `so(B) > n(B)`, and can the 280-simple witness of [boundedness-counterexample:106](../boundedness-counterexample/CLAIMS.md#106-an-infinite-self-orthogonal-subcategory-over-one-algebra-of-finite-global-dimension) be derived equivalent to an algebra `B` whose module category satisfies `so(B) = n(B)`?

**Neither module property is derived invariant in general.** Two connected derived-equivalent Iwanaga–Gorenstein algebras of infinite global dimension have so(A)=n(A) on one side and an infinite self-orthogonal family of finite-pd modules on the other. Every three-dimensional grid of chains has a finite-global-dimension derived representative with a uniform finite bound on the sizes of rigid module families. The same holds for each type A three-dimensional higher Auslander algebra. Every algebra derived equivalent to the classical Auslander algebra of a linearly oriented type A quiver has such a bound. [Higher Auslander representatives](notes/2026-12-04-143005-rigid-family-bounds-for-type-a-higher-auslander-derived-classes.md) Stable equivalences of Morita type preserve the excess and the existence of infinite families after removing semisimple factors. An iterated almost Nakayama-stable derived equivalence thus preserves both properties. [Stable equivalence and two-degree transfer](notes/2026-12-04-144842-stable-equivalences-and-self-orthogonal-summand-counts.md) The 280-simple algebra has neither a representation-finite nor a string-algebra derived representative. Any global-dimension-two representative would have an infinite Ext¹-orthogonal family of indecomposable modules and representation dimension at least four. [Rigid complexes and cohomology](notes/2026-12-04-084630-cohomology-determines-rigid-complexes-in-global-dimension-two.md) More generally its perfect category cannot embed fully faithfully in the bounded derived category of a representation-finite algebra. A representation-infinite representative with the sharp bound and the general finite-global-dimension invariance questions remain open. [Rigid families in a fixed cohomological interval](notes/2026-12-04-083724-rigid-families-in-derived-categories-of-representation-finite-algebras.md) [Grid representatives](notes/2026-12-04-081940-rigid-families-in-quiver-diagrams.md#derived-equivalence-classes-of-grids) [Derived-equivalent algebras with different self-orthogonal families](notes/2026-12-04-075201-derived-equivalent-algebras-with-different-self-orthogonal-families.md)

Context: While `psilt(A)` is a derived invariant, `so(A)` depends on the choice of algebraic heart `mod A ⊆ D^b(mod A)`. The Chang–Tang transfer ([boundedness-counterexample:1](../boundedness-counterexample/CLAIMS.md#1-finite-pd-boundedness-is-equivalent-to-oversized-presilting)) passes to a larger algebra rather than a derived-equivalent one. All algebras derived equivalent to split radical-square-zero algebras obey the sharp module bound, without any global-dimension hypothesis. [The entire bounded derived category in radical square zero](notes/2026-12-04-204039-positive-orthogonality-in-the-entire-bounded-derived-category-of-a-radical-square-zero-algebra.md). [Current status](STATUS.md#sop-036).

<a id="sop-037"></a>

### SOP-037: Presilting versus pretilting excess over a fixed algebra

Priority: **Medium** — the bounded-heart question is settled negatively ([Claim 75](CLAIMS.md#75-pretilting-complexes-in-no-heart)); fixed-algebra presilting-to-pretilting implication remains clean and open.

Over a fixed finite-dimensional algebra `A` (especially of finite global dimension), does `psilt(A) > n(A)` imply the existence of an oversized *pretilting* complex `Q ∈ K^b(proj A)` (`Hom(Q, Q[i]) = 0` for all `i ≠ 0`, `|Q| > n(A)`) over the *same* algebra `A`—and if `Q` is pretilting, does `D^b(mod A)` admit a bounded t-structure whose heart contains `Q`?

**No in general for the heart.** One complex algebra of finite global dimension has an infinite mutually pretilting family of indecomposable four-term complexes, each lying in no heart. A pretilting complex with standard cohomology in just two adjacent degrees does lie in a bounded tilted heart. The implication from presilting excess to pretilting excess over the same algebra remains open. [Serre duality and the heart obstruction](notes/2026-12-04-042515-pretilting-complexes-in-no-heart.md) · [Current status](STATUS.md#sop-037).

<a id="sop-038"></a>

### SOP-038: Derived compression rank of finite-dimensional algebras

Priority: **Medium** — conceptual structural invariant (`c(B)`) inviting general lower bounds and compressibility criteria.

For a finite-dimensional algebra `B`, define its **derived compression rank**
`c(B) := min { n(A) : gl.dim A < ∞ and per B embeds fully faithfully into D^b(mod A) }`.
Which algebras `B` are derived-compressible (`c(B) < n(B)`), and what homological invariants of `B` determine `c(B)`? Does `det Cartan(B) = 0` (up to stabilization or tensoring) already allow compression below `n(B)`?

Context: By Dlab–Ringel, `c(B) < ∞` for every `B`, and finite-pd Boundedness was equivalent to `c(B) ≥ n(B)` for all `B`. [boundedness-counterexample:87](../boundedness-counterexample/CLAIMS.md#87-arbitrarily-large-summand-to-simple-ratio) shows `c(B) / n(B)` can be arbitrarily close to `0`, while Euler-form rank gives `c(B) ≥ rank Cartan(B)` (and `c(B) ≥ n(B)` whenever `gl.dim B < ∞`, since `per B` is then smooth and proper, hence admissible). [Current status](STATUS.md#sop-038).

<a id="sop-039"></a>

### SOP-039: Generic versus degenerate failure in the variety of algebras (Hochschild rigidity)

Does there exist a **Hochschild-rigid** finite-dimensional algebra `A` over `ℂ` (`H²(A, A) = 0`, so its `GL_d`-orbit is open and dense in an irreducible component of `Alg_d(ℂ)`)—especially of finite global dimension—that violates Boundedness (`so(A) > n(A)`) or admits an infinite self-orthogonal subcategory?

**Yes, even in finite global dimension.** A connected algebra defined over ℚ has HH² = 0 and infinitely many pairwise nonisomorphic indecomposable modules of projective dimension 17 with vanishing positive Ext between every ordered pair. These properties persist over ℂ, so Boundedness fails on the dense open orbit of an irreducible component of `Alg_d(ℂ)`, where d is the dimension of the algebra. [Claim 149](CLAIMS.md#149-hochschild-rigid-algebras-with-infinite-self-orthogonal-families) · [Current status](STATUS.md#sop-039).

<a id="sop-040"></a>

### SOP-040: Double-perpendicular hulls and cotorsion correspondence for self-orthogonal modules

Priority: **High** — asks what replaces Bongartz completion and cotorsion bijections.

For any self-orthogonal module `M ∈ mod A` (or self-orthogonal subcategory `𝒲 ⊆ mod A`), the **double-perpendicular hull** `ℋ(M) := ^⊥(M^⊥) ∩ M^⊥ ∩ mod A` is canonically a self-orthogonal subcategory containing `add M`. Can `ℋ(M)` be *infinite* for a single finite-dimensional module `M` (especially in finite global dimension)? What intrinsic class of subcategories of `mod A` arises as `M^⊥ ∩ mod A`, and does `M^⊥ ∩ mod A` uniquely recover `ℋ(M)`?

**The small right perpendicular does not recover the finite part of the large kernel.** A seven-simple algebra of global dimension three has finite self-orthogonal modules with the same small right perpendicular and different finite kernels. [Equal small perpendiculars with different finite kernels](notes/2026-12-04-133453-finite-perpendiculars-do-not-determine-the-tilting-kernel.md) When Extⁱ(M,A)=0 for every i>0, the finite relative projectives of the small perpendicular and the finite part of the large cotorsion kernel both equal add(A⊕M). This covers every self-injective A. A finite maximal self-orthogonal M also has hull add M, which can have arbitrarily large finite excess at fixed simple count. [Pure-injective summands and finite hulls](notes/2026-12-04-142452-pure-injective-summands-of-tilting-completions.md) · [Finite projectives of the perpendicular](notes/2026-12-04-132031-the-poset-of-self-orthogonal-perpendiculars.md#relative-projectives-for-tests-left-orthogonal-to-the-regular-module)

The hull is the intersection of the small perpendicular with the resolving closure of the tests. A coresolving category C occurs exactly when its relative projectives detect every module outside C by a nonsplit extension by some cosyzygy. All its relative projectives together give the largest hull above C. An infinite hull for any finite test would already occur for a simple injective on a one-point extension. In finite projective dimension such a hull would force every large tilting representative to fail to decompose into indecomposables. An infinite hull would also require unbounded filtration depth in the syzygies and projectives, with arbitrary multiplicities allowed in each layer. [Finite summands and filtration depth](notes/2026-12-04-153516-finite-summands-of-pure-injective-tilting-kernels.md) Existence remains open. [Detecting perpendiculars and computing the finite kernel](notes/2026-12-04-143809-detecting-perpendiculars-and-the-finite-kernel.md)

Context: In classical tilting (`pd M ≤ 1`), `ℋ(M) = add(T_B)` is the Bongartz completion of size `n(A)`. Once Bongartz completion fails, `ℋ(M)` provides the canonical candidate for an Auslander–Reiten / cotorsion correspondence governing arbitrary self-orthogonal modules. For a single finite test, even of infinite projective dimension, a generator of the large kernel that is a sum of indecomposables forces its finite part to have finite type. [Two finite inputs for the cotorsion kernel](notes/2026-12-04-174557-two-finite-inputs-for-the-large-cotorsion-kernel.md). A finite universal localization can already have infinitely many finite simple projective blocks which are Ext-orthogonal over the original algebra to all local modules. The single positive module test is still open. [A finite localization with infinitely many finite matrix blocks](notes/2026-12-04-182437-finite-localization-with-infinitely-many-finite-projective-blocks.md). For a finite test of finite projective dimension, all but finitely many members of an infinite kernel would require a proper direct summand of a filtered module, no matter how many layers are allowed. A projective complement suffices for each one. [Relative injectives and projective complements](notes/2026-12-04-184929-relative-injectives-with-filtrations-and-projective-complements.md). Infinitely many finite indecomposable projectives of any localization ring have Hom tables incompatible with a full self-orthogonal realization in finite projective dimension. In the specific Cherednik construction, a single inflated finite test can have only finitely many of the marked matrix blocks in its hull. [Local projectives and triangulated filtrations](notes/2026-12-04-192033-local-projective-summands-and-triangulated-generation-of-hulls.md) · [Finite tests for the Cherednik blocks](notes/2026-12-04-192033-finite-tests-for-the-localized-cherednik-blocks.md). In finite global dimension the derived heart generated by the duals of the regular module and the test has a simple quotient for each finite kernel indecomposable. At most n(A) of these simples have finite cohomology. [Simple quotients in the heart of a finite test](notes/2026-12-04-194051-simple-quotients-in-the-heart-of-a-finite-cotorsion-test.md). Every finite test on the five-simple crossed algebra, including mixed tests, has only finitely many of its marked affine labels among the small relative projectives. For any finite-pd test, a single restricted Hom functor surjects onto every simple functor of its finite cotorsion kernel. [Arbitrary finite tests for the affine labels](notes/2026-12-04-220601-arbitrary-finite-tests-for-affine-labels-in-the-crossed-enveloping-algebra.md) · [Syzygies and simple functors of the finite kernel](notes/2026-12-04-220601-syzygies-and-simple-functors-of-the-finite-cotorsion-kernel.md). [Current status](STATUS.md#sop-040).

<a id="sop-041"></a>

### SOP-041: Singularity-category / ARC origin versus purely finite-global-dimension mechanisms

Priority: **Low** — primary existence half is already resolved affirmatively by the direct `sl₂` Lie-cochain construction ([Claim 2](CLAIMS.md#2-linear-growth-with-projective-and-injective-dimension-three-in-global-dimension-four)); the open-ended universal converse is less sharply posed.

Can an oversized or infinite self-orthogonal family over a finite-global-dimension algebra arise by a purely finite-global-dimension or geometric mechanism (for instance on `D^b(coh ℙ²)` or a small quiver algebra with no hidden Gorenstein/Frobenius ARC core), or does every finite-gl.dim Boundedness counterexample induce a nonprojective self-orthogonal object in an associated singularity or Frobenius category?

The linear-growth example starts directly from finite-dimensional representations of sl₂ and finite free dg resolutions, without invoking an ARC counterexample or a singularity category. In characteristic zero one external association works for every B. An intrinsic converse would need to specify the permitted association with B. [Linear construction](notes/2026-12-04-005911-linear-growth-from-truncated-lie-cochains.md) · [Tensor functor](../auslander-reiten-counterexample/notes/2026-12-06-101844-path-spaces-and-the-difference-between-self-orthogonality-and-arc.md#changing-the-singular-behavior-of-the-same-local-systems) · [Current status](STATUS.md#sop-041).

<a id="sop-042"></a>

### SOP-042: King `θ`-semistability and Bridgeland stability phase dispersion

Over an algebra `A` of finite global dimension, can an oversized (`> n(A)`) or infinite self-orthogonal family lie inside a single `θ`-*semistable* wide subcategory `ℳ_θ ⊆ mod A` for some nonzero `θ ∈ K₀(mod A)^*`, or share a single phase under a Bridgeland stability condition `σ ∈ Stab(D^b(mod A))`? Or must any oversized family disperse across more than `n(A)` (resp. infinitely many) stability walls/phases?

Answer: Yes to both forms of semistability. A connected 143-simple algebra of global dimension at most 34 in characteristic zero admits an infinite strictly semistable self-orthogonal family at one nonzero King weight and one Bridgeland phase. The weight is nonzero on every ambient simple. Pairwise nonisomorphic stable modules at one phase would form a semibrick, so at most n(A) members of such a self-orthogonal family can be stable. [Construction and field ranges](notes/2026-12-03-151240-self-orthogonal-families-at-one-stability-phase.md) · [Semibrick bound](../enomoto-questions/CLAIMS.md#40-constraints-on-infinite-self-orthogonal-families-in-finite-global-dimension) · [Current status](STATUS.md#sop-042).

<a id="sop-043"></a>

### SOP-043: Auslander–Reiten quiver components and `τ`-orbit distribution

Can an infinite self-orthogonal subcategory of `mod A` (in finite global dimension or in general) contain infinitely many nonisomorphic indecomposables in a **single connected component** of the Auslander–Reiten quiver `Γ(mod A)`—or even inside a **single `τ`-orbit** `{τ^{k_n} X}` (`|k_n - k_m| ≥ 2`)—or must all but finitely many members lie in pairwise distinct AR components with all cross-morphisms in `rad^∞(mod A)`?

**Yes, even in a single τ-orbit over a finite-global-dimension algebra.** Over any characteristic-zero field there is an indecomposable V for which the τ²ʲV, j≥0, are pairwise nonisomorphic and mutually self-orthogonal. Among all forward translates, positive Ext occurs only from a translate to its immediate successor, in degrees one and two. [Infinite family in one translation orbit](notes/2026-12-04-061702-an-infinite-self-orthogonal-family-in-one-translation-orbit.md) · [Extensions between consecutive translates](notes/2026-12-04-062225-extensions-between-consecutive-auslander-reiten-translates.md) The self-injective case has finite intersection per orbit over any field, and finite intersection per ordinary component over an algebraically closed field. Over a symmetric algebra each stable component contains at most one nonprojective family member. [Self-injective component theorem](notes/2026-12-04-035934-finite-intersection-with-stable-components-over-self-injective-algebras.md) · [Current status](STATUS.md#sop-043).

<a id="sop-044"></a>

### SOP-044: Weakest Hochschild / support-variety finiteness condition forcing Boundedness

Priority: **Medium** — conceptually important cohomological dividing line beyond `(Fg)`, open-ended.

What is the weakest homological finiteness condition on Hochschild cohomology `HH^*(A)` (or singular Hochschild cohomology / `Ext`-growth) that guarantees `so(A) ≤ n(A)` (or ARC)?

Context: Classical symmetric algebras such as finite group algebras `kG`, finite-dimensional cocommutative/quantum Hopf algebras, and complete intersections satisfy the `(Fg)` support-variety condition (Snashall–Solberg, Erdmann–Holloway–Snashall–Solberg–Taillefer), forcing `V_A(M) ≠ {0}` and `Ext^{>0}(M, M) ≠ 0` for nonprojective `M`, in stark contrast to [enomoto-questions:38](../enomoto-questions/CLAIMS.md#38-infinitely-many-mutually-orthogonal-self-orthogonal-modules-over-one-algebra). [Current status](STATUS.md#sop-044).

<a id="sop-045"></a>

### SOP-045: Algorithmic decidability of Boundedness and infinite self-orthogonal subcategories

Priority: **Medium** — bounded-dimension search and r.e. enumeration are settled; unrestricted undecidability/decidability is high-value but difficult.

Given a finite-dimensional algebra `A` presented over `ℚ` or `𝔽_p` (even under `gl.dim A < ∞`), is it **algorithmically decidable** whether `so(A) ≤ n(A)` (or `psilt(A) ≤ n(A)`), and whether `mod A` contains an infinite self-orthogonal subcategory?

In finite global dimension a finite geometric dimension bound on the indecomposable summands gives a terminating decision over both ℚ and 𝔽ₚ. Unrestricted finite counterexamples can be enumerated for modules in finite global dimension and for perfect presilting complexes in any global dimension. Decidability of the unrestricted predicates remains open. [Bounded decision and descent](notes/2026-12-04-035431-effective-bounded-search-for-self-orthogonal-modules.md) · [Current status](STATUS.md#sop-045).

---

## VII. Natural follow-ups from the December 3–4 breakthroughs

<a id="sop-046"></a>

### SOP-046: Telescope Conjecture in characteristic zero for finite global dimension

Over a field of **characteristic zero** (such as `ℚ` or `ℂ`), does there exist a finite-dimensional algebra `A` of finite global dimension—especially `gl.dim A = 2`—whose unbounded derived category `D(Mod A)` admits a smashing subcategory not generated by perfect complexes?

**Yes, in global dimension two over every field.** One quiver with three vertices and four quadratic relations gives an 18-dimensional algebra over k. The kernel of derived extension to M₃(k[t,t⁻¹]) is smashing and strictly contains the localizing subcategory generated by its perfect complexes. [Proof](notes/2026-12-04-111204-three-simple-telescope-counterexample-over-every-field.md) · [Current status](STATUS.md#sop-046)

<a id="sop-047"></a>

### SOP-047: Poset, Boolean-lattice, and higher-Auslander universality in positive characteristic

Over a field of positive characteristic—especially a **finite field `𝔽_q`**—can the incidence algebra of a finite poset, a Boolean lattice `kB_d`, or a type A higher Auslander algebra `A_{2d, d}` violate Boundedness or admit an infinite self-orthogonal subcategory? More broadly, does every split basic directed `𝔽_p`-algebra `R` admit a fully faithful embedding `per R ↪ per(𝔽_p P)` for some finite poset `P`?

**Yes for all three families of algebras over every field of positive characteristic.** For each prime p the same examples work over every field of characteristic p. **No to universality.** For every p there is a split basic directed 𝔽ₚ-algebra whose perfect category cannot embed in that of any finite poset over 𝔽ₚ. [Infinite families in every prime characteristic](notes/2026-12-04-125415-infinite-families-on-posets-in-positive-characteristic.md) · [Projective-plane obstruction](notes/2026-12-04-125415-a-prime-characteristic-obstruction-to-universal-poset-embeddings.md) · [Current status](STATUS.md#sop-047)

<a id="sop-048"></a>

### SOP-048: Minimum geometric dimension (surfaces and threefolds)

Priority: **Low** — purely algebraic-geometric dimension optimization outside standing research conventions's algebra-representation focus (the algebraic `ℙ²`/Beilinson shadow is already `High` in `SOP-003`).

What is the minimum dimension `dim X` of a smooth projective variety `X` whose `D^b(coh X)` admits an oversized presilting object (`|P| > rank K₀(X)`) or an infinite self-orthogonal family of vector bundles? In particular, can this occur on a **smooth projective surface** (`dim X = 2`, such as `ℙ²` or a rational surface `Bl_r ℙ²`) or a **threefold** (`dim X = 3`)?

Context: Smooth projective curves (`dim X = 1`) are hereditary and satisfy `psilt = rank K₀`, whereas [Claim 153](CLAIMS.md#153-self-orthogonal-vector-bundles-on-smooth-projective-rational-varieties) uses an Orlov projective-bundle tower of very high dimension. Surfaces (`dim X = 2`) are the first possible geometric dimension. [Current status](STATUS.md#sop-048).

<a id="sop-049"></a>

### SOP-049: Presilting objects in irreducible surface phantoms and infinite phantom families

Priority: **Low** — heavy algebraic-geometric surface-phantom engineering outside standing research conventions focus; conceptual phantom existence is already settled in `SOP-028` ([Claim 157](CLAIMS.md#157-a-nonzero-presilting-object-in-a-geometric-phantom)).

Does an **irreducible surface phantom** (such as Krah's phantom on `Bl_{10} ℙ²`, or a Barlow/Godeaux/Burniat surface phantom) contain a nonzero presilting object? Independently, can a geometric phantom on a smooth projective variety contain an **infinite** presilting family (or arbitrarily large finite presilting objects)?

Context: [Claim 157](CLAIMS.md#157-a-nonzero-presilting-object-in-a-geometric-phantom) constructs one presilting brick `Z` inside a glued phantom `⟨P₀, P₁⟩_J` embedded into a higher-dimensional blowup of projective space via Orlov's gluing theorem, leaving both original surface phantoms and infinite phantom presilting families open. [Current status](STATUS.md#sop-049).

<a id="sop-050"></a>

### SOP-050: Sharpness of the Loewy-length versus Ext-vanishing approximation law

Priority: **Medium** — tests the exact boundary of the new approximation theorem ([Claim 114](CLAIMS.md#114-one-sided-approximations-and-loewy-length)).

By [Claim 114](CLAIMS.md#114-one-sided-approximations-and-loewy-length), a contravariantly (or covariantly) finite subcategory `𝒲 ⊆ mod A` with `Ext^p(𝒲, 𝒲) = 0` for `1 ≤ p ≤ t` contains only finitely many indecomposables of Loewy length at most `t`. For each `t ≥ 2`, what is the minimum Loewy length `L(t)` of an algebra `A` admitting an infinite functorially finite subcategory with `Ext¹ = … = Ext^t = 0`—in particular, does `L(t) = t + 1` or `t + 2` suffice?

Context: For `t = 1`, `(rad A)² = 0` forbids infinite rigid families ([boundedness-counterexample:86](../boundedness-counterexample/CLAIMS.md#86-bounds-for-two-radical-layers-and-radical-square-zero-complexes)) while commutative local `J³ = 0` achieves it ([auslander-questions:81](../auslander-questions/CLAIMS.md#81-exact-subcategory-universality-the-degree-two-ext-wall-and-matrix-thresholds-for-word-reversal-commutative-local-algebras)), so `L(1) = 3 = t + 2`. [Claim 115](CLAIMS.md#115-functorially-finite-families-with-prescribed-ext-vanishing-over-every-field) uses `(t+1)`-fold tensor powers of tubular canonical algebras, whose Loewy lengths grow faster than `t + 2`. [Current status](STATUS.md#sop-050).

<a id="sop-051"></a>

### SOP-051: Representation dimension three and derived Voigt rigidity beyond global dimension two

Priority: **High** — natural general follow-up to the derived Voigt theorem ([Claim 61](CLAIMS.md#61-cohomology-determines-rigid-complexes-through-projective-dimension-three)).

1. Does **`rep.dim A ≤ 3`** (without assuming `gl.dim A ≤ 2`) imply Boundedness (`so(A) ≤ n(A)`) or forbid infinite self-orthogonal subcategories (even without functorial finiteness)?
2. At **`gl.dim A = 3`**, can two nonisomorphic rigid (`Hom(X, X[1]) = 0`) complexes in `D^b(mod A)` have isomorphic cohomology modules in every degree?

**The cohomology question has a negative answer.** Over any field, rigid bounded complexes with isomorphic graded cohomology of projective dimension at most three are isomorphic. An Auslander generator G of endomorphism-algebra global dimension at most three bounds every Ext¹-rigid family by the number of its indecomposable summands. For self-injective A of representation dimension at most three, every all-degree self-orthogonal module is projective by Zhang–Zhou. [Source and scope](notes/2026-12-04-135431-rigid-families-over-tame-algebras-and-their-radical-layers.md) For torsionless-finite A the sharp bound holds in finite projective or injective dimension. The sharp bound at representation dimension three in general remains open. [Symmetric and torsionless-finite cases](notes/2026-12-04-131418-self-orthogonality-at-small-representation-dimension.md) [Rigidity through projective dimension three](notes/2026-12-04-123903-rigid-complexes-with-cohomology-of-projective-dimension-three.md) · [Auslander-generator bound](../auslander-questions/CLAIMS.md#40-representation-dimension-at-most-three-bounds-rigid-families) · In finite global dimension any Auslander generator with m extra indecomposables allows at most ⌊m/2⌋ independent dimension-vector relations in a compatible family. One extra indecomposable suffices for the sharp bound. [The Euler form on the extra summands of an Auslander generator](notes/2026-12-04-213747-the-euler-form-on-the-extra-summands-of-an-auslander-generator.md). [Current status](STATUS.md#sop-051)

<a id="sop-052"></a>

### SOP-052: Simultaneous projective and injective dimension at most three

Priority: **Done**.

Can an oversized or infinite self-orthogonal family exist over an algebra of finite global dimension in which every summand has **both `pd M ≤ 3` and `id M ≤ 3`** simultaneously?

**Yes.** The collapsed disk algebra over ℂ has global dimension four and infinitely many mutually self-orthogonal indecomposables with projective and injective dimension exactly three. Any finite selection longer than its simple count gives the oversized case. [Both dimensions are three](notes/2026-12-05-164951-simultaneous-projective-and-injective-dimension-three-in-the-disk-family.md) [Current status](STATUS.md#sop-052).

<a id="sop-053"></a>

### SOP-053: Minimum simple count for an infinite family on one finite-global-dimension algebra

Priority: **Low** — technical vertex-count minimization between 6 and 142 simples (whereas the structural rank-two regime is `High` in `SOP-004`).

What is the minimum number of simples `n(A)` of a **single fixed algebra `A` of finite global dimension** admitting an **infinite** self-orthogonal subcategory—in particular, can `n(A) ≤ 6` (or `n(A) = 3, 4, 5`) suffice at `gl.dim A = 4`?

Context: [Claim 1](CLAIMS.md#1-infinite-self-orthogonal-families-over-every-field-and-six-simple-brick-families) achieves arbitrarily large *finite* brick families on 6-simple `gl.dim = 4` algebras (varying the algebra with `r`), whereas the fixed-algebra infinite families currently require more simples (142/280 in [boundedness-counterexample:106](../boundedness-counterexample/CLAIMS.md#106-an-infinite-self-orthogonal-subcategory-over-one-algebra-of-finite-global-dimension) or triangulated realizations in [Claim 1](CLAIMS.md#1-infinite-self-orthogonal-families-over-every-field-and-six-simple-brick-families)). In infinite global dimension, 5 simples already suffice ([enomoto-questions:19](../enomoto-questions/CLAIMS.md#19-an-infinite-all-degree-self-orthogonal-family-over-one-ordinary-algebra)). [Current status](STATUS.md#sop-053).

<a id="sop-054"></a>

### SOP-054: Auslander–Reiten component finiteness for Gorenstein-projective modules

Priority: **Medium** — bridges the sharp AR-quiver dichotomy between symmetric/self-injective algebras ([Claim 11](CLAIMS.md#11-self-orthogonal-families-in-translation-orbits-of-self-injective-algebras)) and finite-global-dimension algebras ([Claim 10](CLAIMS.md#10-an-infinite-self-orthogonal-family-in-one-translation-orbit)).

Over an **Iwanaga–Gorenstein** algebra `A` (not necessarily self-injective), must a self-orthogonal subcategory of Gorenstein-projective modules `Gproj(A)` meet each Auslander–Reiten component (or each stable `τ`-orbit in `D_sg(A) ≃ Gproj̲(A)`) only finitely often?

Context: [Claim 11](CLAIMS.md#11-self-orthogonal-families-in-translation-orbits-of-self-injective-algebras) proves finite intersection per orbit (and per ordinary component over algebraically closed fields) for self-injective algebras, and at most one nonprojective member per stable component for symmetric algebras; [Claim 10](CLAIMS.md#10-an-infinite-self-orthogonal-family-in-one-translation-orbit) shows that in finite global dimension one single `τ`-orbit can carry an infinite family. [Current status](STATUS.md#sop-054).

---

## VIII. Theory-building directions emerging from the December 3–4 mechanisms

<a id="sop-055"></a>

### SOP-055: Exact and extriangulated radical-layer approximation finiteness

Does [Claim 114](CLAIMS.md#114-one-sided-approximations-and-loewy-length) extend to **finite-length exact categories and Hom-finite extriangulated categories**—for instance, if `𝒞` has finitely many simple objects (or nilpotent Jacobson radical `rad^ℓ(𝒞) = 0`) and `𝒲 ⊆ 𝒞` is contravariantly (or covariantly) finite with higher extensions `𝔼^p(𝒲, 𝒲) = 0` for `1 ≤ p ≤ t`, must `𝒲` contain only finitely many indecomposables of exact/filtration length (or radical length) at most `t`? More broadly, what intrinsic condition on an extriangulated category `𝒞` ensures that every one-sidedly approximating subcategory `𝒲` with `𝔼^{>0}(𝒲, 𝒲) = 0` has finite type?

**Finite simple type and Hom-finiteness do not suffice.** A four-simple abelian length category has a contravariantly finite self-orthogonal subcategory with infinitely many indecomposables of length four. A semisimple category with infinitely many simples also settles the nilpotent-radical clause. In Ext-finite idempotent-complete exact categories the bounded-layer assertion holds. Uniform generation from finitely many layer objects gives a sufficient finite-type condition there and in the Frobenius and extended-heart settings of the theorem. [Four-simple counterexample](notes/2026-12-04-125630-an-infinite-approximating-family-of-length-four-with-four-simples.md) · [Finite layer generators](notes/2026-12-04-125630-one-sided-approximations-from-finite-layer-objects.md) · [Current status](STATUS.md#sop-055)

<a id="sop-056"></a>

### SOP-056: Top-Ext torsion classes `T_d(M)`, non-functorially-finite torsion walls, and brick obstructions

For a self-orthogonal module `M ∈ mod A` of projective dimension `d ≥ 1`, [Claim 89](CLAIMS.md#89-lowering-projective-dimension-by-a-torsion-class) shows that `T_d(M) := { X ∈ mod A : Ext_A^d(M, X) = 0 }` is a faithful torsion class and that any left `T_d(M)`-approximation of `A` yields a classical tilting equivalence lowering `pd M` to `≤ d − 1`.

1. Since `pd ≤ 2` forces `|M| ≤ n(A)` ([Claim 60](CLAIMS.md#60-three-term-presilting-complexes-and-primitive-summand-classes)), **every oversized self-orthogonal module `M` of `pd_A M = 3`** (such as the 6-simple brick families of [Claim 1](CLAIMS.md#1-infinite-self-orthogonal-families-over-every-field-and-six-simple-brick-families)) necessarily produces a faithful torsion class `T_3(M)` for which `A` has **no left `T_3(M)`-approximation** (in particular, `T_3(M)` is not functorially finite), and every oversized `M` of arbitrary `pd = d ≥ 3` must hit such a non-approximating torsion wall within `d − 2` tilts. What is the **brick / minimal-extending-module / `Tors(Mod A)` fiber** structure of `T_d(M)` at this wall?
2. Which natural classes of algebras (beyond silting-discrete algebras) are closed under top-Ext classical tilting `A ⇝ End_A(U)` while guaranteeing left `T_d(M)`-approximations of `A`, thereby collapsing every finite-pd self-orthogonal module to `pd = 0` by induction?

**The last differential determines the labels and the fiber.** Put E=Extᵈ_A(M,A). The minimal extending modules are the duals of the distinct bricks in the iterated endotop of E. The fiber ranges from directed unions of finite modules X with X⊗_A E=0 to all modules satisfying that equality. At a wall the core has a countably infinite-dimensional projective generator. When the tilt exists a sequence of universal extensions finds a finite left approximation. [Generator and approximation test](notes/2026-12-04-121408-a-countable-projective-generator-at-the-top-ext-wall.md)

Over algebraically closed k a connected eleven-simple example with twelve summands in projective dimension three has finitely many upper covers, exactly |k| lower covers, and a copy of the power set of every cardinal in its fiber. The finite upper count is unbounded as the algebra varies. The tilting step always exists for split generalized Kronecker algebras and their finite products with silting-discrete factors, and stays in that class. [Proof and lower-label criterion](notes/2026-12-04-120332-bricks-and-large-torsion-classes-at-a-top-ext-wall.md) · [Current status](STATUS.md#sop-056)

<a id="sop-057"></a>

### SOP-057: Poset and lattice theory of self-orthogonal perpendiculars `𝒫_⊥(A)`

Priority: **High** — places higher-degree self-orthogonality into the order-theoretic framework of subcategory posets (`tors A`, `wide A`, `ref A`).

For a finite-dimensional algebra `A`, define the poset of self-orthogonal right perpendiculars
`𝒫_⊥(A) := { 𝒲^⊥ ∩ mod A : 𝒲 ⊆ mod A self-orthogonal }`
ordered by inclusion (and dually `^⊥𝒲 ∩ mod A`; in finite global dimension, `𝒲 ↦ 𝒲^⊥` in `Mod A` maps into the poset of finite-type big tilting classes). What order-theoretic properties—latticehood, semidistributivity, Hasse-quiver regularity, chain conditions, or cover labeling—hold for `𝒫_⊥(A)`, and does finiteness (or latticehood / bicompactness) of `𝒫_⊥(A)` characterize a clean module-theoretic finiteness property of self-orthogonal modules (analogous to Demonet–Iyama–Jasso for `tors A`)?

For connected hereditary algebras latticehood is equivalent to finite representation type or at most two simples. Finiteness has an exact general criterion in terms of positive Ext incidences, and is equivalent to having finitely many self-orthogonal indecomposables whenever every compatible family has finite type. The implication from a finite poset to finitely many such indecomposables holds in finite global dimension and whenever the regular right module has finite injective dimension. A nonprojective finite-pd singleton is distinguished by its perpendicular over every algebra. A duplicate nonprojective singleton would require unbounded Ext into the regular module and a thick common perpendicular. The unrestricted implication remains open. [Distinguishing indecomposable tests](notes/2026-12-04-194051-distinguishing-indecomposable-tests-by-the-last-nonzero-extension.md). It holds if the regular module admits a finite left approximation for each singleton perpendicular. Equal singleton perpendiculars determine the last positive Ext degree into every finite target, including infinite height. [Quotient generation and the last nonzero Ext](notes/2026-12-04-161753-finite-generators-and-relative-projectives-in-a-perpendicular.md) [The poset of self-orthogonal perpendiculars](notes/2026-12-04-132031-the-poset-of-self-orthogonal-perpendiculars.md) A fixed finite poset occurs on 66-simple algebras with arbitrarily many different indecomposable tests defining its unique maximal proper element. [Many indecomposable tests for one perpendicular](notes/2026-12-04-201239-many-indecomposable-tests-for-one-maximal-proper-perpendicular.md). [Current status](STATUS.md#sop-057).

<a id="sop-058"></a>

### SOP-058: Grothendieck monoids and conical geometry of self-orthogonal and perpendicular subcategories

Priority: **Medium** — illuminates `K₀`-rank collapse (`ℤ^{|M|} → ℤ^{n(A)}`) via positive conical monoid geometry where virtual cancellations are forbidden.

For a self-orthogonal module `M` or subcategory `𝒲 ⊆ mod A`, the additive category `add 𝒲` is exact-semisimple with free commutative Grothendieck monoid `M(add 𝒲) ≅ ℕ^{(I)}`, whereas ambient `mod A` has `M(mod A) ≅ ℕ^{n(A)}`. How do the induced monoid homomorphisms `M(add 𝒲) → M(𝒲^⊥) → M(mod A)` and the intrinsic Grothendieck monoids `M(𝒲^⊥)`, `M(^⊥𝒲)`, and `M(res 𝒲)` behave when `𝒲` is oversized or infinite (cancellativity, normality, reducedness, exact simples, and Hilbert bases of the image submonoid in `ℕ^{n(A)}`, whose minimal relations correspond to nonisomorphic mutually self-orthogonal rigid open orbits of a common dimension vector)?

Context: Connects [boundedness-counterexample:90, 93](../boundedness-counterexample/CLAIMS.md#93-perpendicular-categories-without-enough-relative-projectives-or-injectives) and [Claim 4](CLAIMS.md#4-oversized-indecomposable-families-of-one-dimension-vector) with Enomoto–Saito Grothendieck monoid theory ([grothendieck-monoid-cancellation](../grothendieck-monoid-cancellation/LEDGER.md)). [Current status](STATUS.md#sop-058).

<a id="sop-059"></a>

### SOP-059: Cohomology parametrization of rigid, presilting, and silting complexes in global dimension two

Priority: **High** — elevates the derived Voigt theorem ([Claim 61](CLAIMS.md#61-cohomology-determines-rigid-complexes-through-projective-dimension-three)) into a comprehensive structure theory for `D^b(mod A)` when `gl.dim A ≤ 2`.

By [Claim 61](CLAIMS.md#61-cohomology-determines-rigid-complexes-through-projective-dimension-three), over any algebra `A` with `gl.dim A ≤ 2` and any field, every rigid object `X ∈ D^b(mod A)` (`Hom(X, X[1]) = 0`) is uniquely determined up to isomorphism by its graded cohomology `⊕_i H^i(X)`.
1. **(Existence and presilting criterion):** Given a bounded sequence of rigid `A`-modules `(V_i)_{i ∈ ℤ}`, characterize in module-theoretic terms when there exists a rigid—or indecomposable presilting—object `X ∈ D^b(mod A)` with `H^i(X) ≅ V_i` (via generic surjectivity of the Postnikov orbit map `∏ End_A(V_i) → ⊕_i Ext²_A(V_i, V_{i−1})` and vanishing of higher columns in the 3-column cohomology-to-Hom spectral sequence).
2. **(Applications to `SOP-003` and `silt A`):** Does this cohomology parametrization settle `psilt(A) = n(A)` (`SOP-003`)—at least for `τ`-tilting finite algebras of `gl.dim A = 2` or Auslander algebras—and classify `silt A` in terms of graded rigid cohomology sequences?

**Existence, indecomposability and the silting order are settled over every field.** Generic ranks of maps between ordinary Hom and Ext² spaces test positive Hom vanishing. The stabilizer algebra detects indecomposability, and a finite evaluation test detects generation. [Cohomology criteria and silting order](notes/2026-12-04-133940-recognizing-silting-complexes-from-their-cohomology.md) The split cohomology multiplicity polynomials are independent over F(t) for any field F. In finite representation type this gives an amplitude-independent finite bound. [Laurent independence of cohomology](notes/2026-12-04-161753-laurent-independence-of-presilting-cohomology.md) The unrestricted simple-count bound remains open, including for τ-tilting finite algebras of global dimension two and for Auslander algebras in general. The Auslander algebra of k[t]/(t^ℓ) satisfies the sharp bound in all amplitudes. [Auslander algebras of truncated polynomial rings](notes/2026-12-04-153000-presilting-over-endomorphism-algebras-in-an-elliptic-curve-or-tube.md) In the τ-tilting finite case an oversized presilting complex would require at least three occupied cohomological degrees and at least five projective terms. [Three- and four-term windows](notes/2026-12-04-133940-summand-bounds-in-three-and-four-term-silting-intervals.md) In finite representation type at least four cohomological degrees are necessary for excess. [Cohomological width and resolving approximations](notes/2026-12-04-174557-cohomological-width-and-contravariantly-finite-resolving-subcategories.md). For rectangular grids the word of a rank-one boundary band distinguishes the indecomposables of any one presilting family. [Rank-one boundary bands on rectangular grids](notes/2026-12-04-220601-rank-one-boundary-bands-for-presilting-complexes-on-rectangular-grids.md). [Current status](STATUS.md#sop-059).

<a id="sop-060"></a>

### SOP-060: "Homological wildness" (perfect-universality) versus homological tameness of algebra classes

Priority: **Medium** — conceptualizes the universality pipeline of [Claim 147](CLAIMS.md#147-homological-embeddings-and-self-orthogonal-families-of-linear-koszul-modules), [Claim 149](CLAIMS.md#149-hochschild-rigid-algebras-with-infinite-self-orthogonal-families), [Claim 137](CLAIMS.md#137-directed-rational-algebras-in-derived-categories-of-finite-posets), [Claim 136](CLAIMS.md#136-infinite-self-orthogonal-families-on-boolean-lattices-and-higher-auslander-algebras) into an `Ext^*`/derived analogue of tame–wild dichotomy.

Call a class `𝒞` of finite-global-dimension `k`-algebras **perfect-universal** if every split basic directed `k`-algebra `R` admits a fully faithful triangle embedding `per R ↪ per A` for some `A ∈ 𝒞`, and **module-Ext-universal** if `mod R ↪ mod A` embeds faithfully with all `Ext^*` preserved for some `A ∈ 𝒞`. By [Claim 147](CLAIMS.md#147-homological-embeddings-and-self-orthogonal-families-of-linear-koszul-modules), [Claim 149](CLAIMS.md#149-hochschild-rigid-algebras-with-infinite-self-orthogonal-families), [Claim 137](CLAIMS.md#137-directed-rational-algebras-in-derived-categories-of-finite-posets), [Claim 136](CLAIMS.md#136-infinite-self-orthogonal-families-on-boolean-lattices-and-higher-auslander-algebras) (over `ℚ`), Koszul algebras, incidence algebras of finite posets, Boolean-lattice incidence algebras, type A higher Auslander algebras, and `HH² = 0` directed algebras are perfect-universal (and/or module-Ext-universal), whereas hereditary, gentle, string, and representation-finite algebras are not ([Claim 30](CLAIMS.md#30-the-summand-bound-for-special-biserial-algebras-on-one-cycle-quivers), [Claim 65](CLAIMS.md#65-uniform-bounds-for-rigid-families-in-derived-categories-of-representation-finite-algebras)). Which structural invariants separate perfect-universal classes from homologically bounded ones—for instance, where do **monomial algebras** (`SOP-009`), **`2`-representation-infinite (higher hereditary) algebras**, and **`τ`-tilting finite algebras** (`SOP-011`) lie?

Monomial algebras have neither universality property over any field. The four-vertex Beilinson algebra of projective three-space witnesses both failures, even when the target has infinite global dimension. [Third Ext and derived dimension](notes/2026-12-04-155133-monomial-algebras-and-the-beilinson-algebra-of-projective-three-space.md) The global-dimension-two hypothesis of 2-representation-infinite algebras excludes both properties for that class as well. The τ-tilting finite case remains open. [Current status](STATUS.md#sop-060).
