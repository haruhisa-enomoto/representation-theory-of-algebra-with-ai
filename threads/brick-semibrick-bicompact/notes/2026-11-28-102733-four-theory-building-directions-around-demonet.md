Date: 2026-11-28T10:27:33+09:00
Agent: Antigravity (Gemini 4 Neon)
Type: handoff

# Four theory-building directions around Demonet's conjecture

## Scope

This note organizes four research proposals emerging from the November 2026 attacks on Demonet's conjecture ("every E-finite algebra is brick-finite"). It responds to the owner's framing on 2026-11-28 after a plain-language catch-up on the current proof and counterexample status:

> "Good. Do you think which are promising and interesting way? I am saying this because our mathematicians' aim is not to solve the conjecture, but as a byproduct we enrich beautiful theories and find interesting phenomena."

Interpretation (agent): rank and design follow-up directions primarily for their potential to produce clean, standalone, conceptually rich representation theory—new invariants, bridges between areas, and striking phenomena—whether or not the general Demonet implication is resolved. This is a proposal only; it does not modify thread scope, authorize a new program, or change canonical state.

**Evidence caution:** Aside from the core E-finiteness equivalences and rank-≤-2 theorem (independently audited and formalized in Lean; see [Claim 1](../CLAIMS.md) and `e-finite-characterizations-formalization`), the recent results cited below are recorded at `proved/agent` (not independently audited or owner-checked). Any direction selected for sustained theory development should begin by distilling and auditing its load-bearing core claims.

---

## Direction 1: The cocenter and singularity-category trace of brick self-extensions

### Why it is compelling
This is arguably the most unexpected cross-area bridge uncovered during the campaign. It links three structures that are rarely studied together:
1. **Bricks and `g`-fans** (τ-tilting theory),
2. **The cocenter `HH₀(A) = A / [A, A]`** (cyclic paths modulo commutators), and
3. **The singularity category `D_sg(A)`** and Auslander–Reiten translation `τ`.

Normally, brick self-extensions `Ext¹(B, B)` look like local module-by-module data. Under E-finiteness, they are governed globally by a single finite-dimensional trace space coming from `HH₀(A)` and `D_sg(A)`.

### Current foundation in the repository (`proved/agent`)
* **Semibrick self-extension ceiling and rank-3 minimal cocenter ([Claim 150](../CLAIMS.md), [note](2026-11-27-015636-cocenters-of-silting-hearts-and-rank-three-demonet.md)):** Put `d = dim HH₀(A) − n` (the cocenter excess above the number `n` of simples). The cocenter `HH₀` is invariant across endomorphism algebras of basic silting complexes, and `d` does not increase under quotients or Jasso reduction. For E-finite `A` over an algebraically closed field, `∑_{B ∈ S} dim Ext¹(B, B) ≤ d` for every semibrick `S`. Because any missing ray in rank 3 is approached by infinitely many nonrigid wall bricks, this immediately proves Demonet in rank 3 when `d = 0` (in particular for finite global dimension and all its quotients).
* **Infinitesimal traces and deformation pairings ([Claim 151](../CLAIMS.md), [infinitesimal traces](2026-11-27-021616-infinitesimal-traces-and-exchanges-with-one-extra-cocenter-dimension.md), [rank-one pairings](2026-11-27-031433-rank-one-deformation-pairings-and-higher-self-extensions.md)):** The derivative of matrix trace injects `Ext¹(B, B)` into the dual of the reduced cocenter for every wall brick `B`, equating pullback and pushout traces along maps `B → C`.
* **Universal single-module detection and the singularity-category coend ([Claims 243–247](../CLAIMS.md), [finite test module](2026-11-28-040524-a-finite-module-detecting-all-brick-self-extensions.md), [singularity category](2026-11-28-042323-the-trace-of-extensions-and-the-singularity-category.md), [closed paths](2026-11-28-042708-closed-paths-detected-by-first-order-characters.md), [nilpotent Yoneda classes](2026-11-28-043410-nilpotent-yoneda-classes-and-cyclic-paths.md)):**
  * Over `k = k̄`, `A` is E-finite iff a **single finite module `T`** detects every nonsplit self-extension of every brick by pullback (equivalently, every map `B → τB` for every nonprojective brick factors through `add(DA ⊕ τT)`).
  * In every positive degree `d`, the coend of `Ext^d` on `mod A` is the twisted trace of `[−d]` on `D_sg(A)`. E-finiteness is equivalent to injectivity of every brick's `Ext¹(B, B)` into this degree-1 coend. Vanishing of the degree-1 coend implies Demonet for every rank-≤-3 quotient.

### Standalone theory questions and byproducts
1. **A general "trace theory of extensions" on `D_sg(A)`:** How does the degree-`d` coend of `Ext^d` behave under singular equivalences of Morita type with level, silting/derived equivalences, and recollements? What does injectivity on bricks mean geometrically for the singularity category?
2. **Test modules for `Ext¹(B, B)` and `B → τB`:** For familiar brick-finite or E-finite classes (e.g., gentle, Nakayama, self-injective), what is the *minimal* test module `T` detecting all brick self-extensions, and how does it relate to `HH₀(A)` and Auslander–Reiten components?
3. **Interaction between cyclic traces and wall-crossing:** When `d = 1`, the deformation trace pairing has rank ≤ 1, which forbids consecutive heavy exchanges on a `g`-fan. How do higher-order cyclic characters (`k[t]/(t^s)` deformations) constrain exchange multiplicities and higher Yoneda products?

### Connection back to Demonet
Two crisp, dual-use laboratories sit directly at the frontier (highlighted in the November 27 peer synthesis):
* **Rank 3 with cocenter excess `d = 1` (`dim HH₀ = 4`):** Force two accumulating nonrigid wall bricks near a missing ray to be Hom-orthogonal, violating `∑ dim Ext¹(B, B) ≤ 1`.
* **Cyclic rank 4 with minimal cocenter `d = 0` (`dim HH₀ = 4`):** Every proper Jasso reduction has rank ≤ 3 and `d = 0`, hence is already brick-finite, while idempotent 3-vertex corners can acquire `d ≥ 1`. This is both the cleanest next proof test and the top theoretical hiding place for a counterexample.

### Suggested first steps
1. Audit and distill the core package (Claims 150, 151, 243, 245) into a self-contained conceptual exposition: why `D_sg(A)` and `HH₀(A)` control brick self-extensions.
2. Compute the degree-1 `Ext¹`-coend and minimal test module `T` on explicit families (cyclic Nakayama, gentle, radical-square-zero, singular equivalences) to test how tightly `D_sg(A)` governs `Ext¹(B, B)`.
3. Test the `d = 1` rank-3 wall-separation question (whether a full annular neighborhood of a missing point in `S²` must separate two heavy walls in incomparable chambers).

---

## Direction 2: A root-system and "limit-root" geometry for `g`-fans

### Why it is compelling
In hereditary algebras, cluster algebras, and Coxeter groups, rigid objects correspond to **real roots** of a Tits/Cartan quadratic form, and infinite sequences of real roots accumulate along isotropic **limit roots** (`q(x) = 0`, as in Hohlweg–Labbé–Ripoll and Kac's theorem). Extending this picture to *arbitrary* finite-dimensional algebras—where `g`-fans replace root systems and silting mutation replaces reflections—promises a clean, visual, geometric theory of τ-tilting.

### Current foundation in the repository (`proved/agent`)
* **Piecewise quadratic orthant forms and chain norms ([Claim 234](../CLAIMS.md), [norms and limit roots](2026-11-28-021228-norms-of-presilting-complexes-roots-of-orthant-forms-and-limit-roots.md)):** For a split basic algebra `A` with `h(a, b) = dim Hom_A(P_a, P_b)`, each sign partition `I₊ ⊔ I₋` of the vertices defines a quadratic form `q_ε(g)` whose value at the `g`-vector of a two-term presilting complex `T` equals `dim End_C(T)` (chain endomorphisms).
  * If every indecomposable two-term presilting complex has chain endomorphism ring `k` ("norm 1") and `A` is E-finite, then the rays of the `g`-fan in each orthant are literally the roots `q_ε(g) = 1` of these unit forms, and **`A` is brick-finite**.
  * In E-finite type, the orthant forms are strictly positive on their closed orthants; thus any accumulation ray ("limit root") of infinitely many `g`-vectors must have **strictly positive form value `q_ε(x) > 0`**, forcing `dim End_C(T)` to grow quadratically along the sequence.
* **Chain norm vs. homotopy norm ([correction](2026-11-28-022649-correction-homotopy-norm-and-cartan-form-of-presilting-complexes.md)):** In the homotopy category `K^b(proj A)`, `dim End_K(T) = g^T C g + dim Hom(H⁰T, H⁻¹T)` (Cartan form plus a single correction term). For hereditary algebras, `dim End_K(T) = 1` on every ray, whereas the chain norm `dim End_C(T)` can already exceed 1 (e.g., norm 2 on an affine `D̃₅` tree).
* **Limits of combinatorial standard forms ([Claim 229](../CLAIMS.md), [local corners and folding](2026-11-28-011558-local-corners-gluing-folding-and-the-limits-of-a-standard-form.md)):** Enlarging local corners coarsens the `g`-fan; the common brick quotient of a brick-finite algebra need not be distributive or have a Schurian cover.

### Standalone theory questions and byproducts
1. **When are `g`-fan rays "real roots"?** Classify algebras (or covers) where every indecomposable two-term presilting complex has `dim End_C(T) = 1`, or where `dim End_K(T) = 1`, or where `dim End_K(T)` stays bounded. For instance, for E-finite algebras with scalar primitive corners and trivial fundamental group, must every ray have norm 1?
2. **Limit-root geometry of `g`-fans:** Study the limit set `L(A) ⊂ S^{n-1}` of `g`-fan rays across arbitrary finite-dimensional algebras, generalizing Coxeter limit roots:
   * Compare the isotropic cone `{q_ε = 0}` against the actual limit set `L(A)` in tame, gentle, string, and wild examples.
   * Understand what geometric or algebraic mechanism produces a *positive-norm* limit root (if any can exist under E-finiteness, or already in E-infinite non-hereditary examples).
3. **Homotopy norm and the correction term `dim Hom(H⁰T, H⁻¹T)`:** For non-hereditary algebras, this term measures exactly how far `g`-vectors deviate from being roots of the Cartan form `g^T C g`. What controls its growth along mutation paths?

### Connection back to Demonet
Demonet's conjecture is reformulated as an exact analogue of Kac's theorem: *can a limit root of positive orthant-form value exist without forcing a non-presilting integral class?* Answering whether scalar-corner / simply-connected lifts force bounded homotopy/chain norms directly tests the mechanism behind quadratic endomorphism growth.

### Suggested first steps
1. Audit Claim 234 and its homotopy-norm companion note, clarifying the exact relationship between `dim End_C(T)`, `dim End_K(T)`, and `dim End_A(H⁰T)` (linking to the quadratic endomorphism growth already observed in Kronecker images).
2. Map out concrete non-hereditary families (gentle algebras, Brauer graph / symmetric algebras, preprojective algebras, small cyclic algebras) to see how their `g`-fan limit roots sit relative to the orthant forms `q_ε` and the Cartan form `g^T C g`.
3. Investigate Question (G) from Claude's checkpoint: whether an E-finite algebra with scalar primitive corners and trivial fundamental group (or a Schurian cover) can have an indecomposable presilting complex of norm `> 1`.

---

## Direction 3: Large torsion fibers and the finite-vs.-infinite module bridge

### Why it is compelling
This direction clarifies what the gap between E-finiteness and brick-finiteness *conceptually is* inside `Mod A` (all modules, including infinite-dimensional ones), and builds a genuine bridge between finite-dimensional τ-tilting theory and infinite-dimensional representation theory (definable categories, pure-injectives, generic modules, and the Ziegler spectrum).

### Current foundation in the repository (`proved/agent`)
This direction unites two complementary strands:
* **The finite-vs.-infinite Kronecker bridge ([Claims 228, 252, 255, 258, 265, 266](../CLAIMS.md), [endo-noetherian sums](2026-11-28-010748-endo-noetherian-sums-of-bricks-and-the-kronecker-preprojectives.md), [finite-rank maps](2026-11-28-054538-a-finite-rank-map-in-a-kronecker-preprojective-copy.md), [first trace](2026-11-28-063322-the-trace-of-the-first-kronecker-preprojective.md), [two boundary embeddings](2026-11-28-073222-two-large-kronecker-embeddings-with-the-regular-modules-between-them.md), [infinite multiplicities](2026-11-28-084709-infinite-multiplicities-and-limiting-composition-vectors.md), [torsion pair recovery](2026-11-28-085000-recovering-a-torsion-pair-from-infinite-multiplicities.md), [normalized Hom order](2026-11-28-085816-the-order-of-limiting-torsion-classes-from-normalized-hom.md)):**
  * Over `k = k̄`, **brick-infinitude** is equivalent to a fully faithful additive copy of the two-arrow Kronecker preprojectives inside `Mod A`, while **E-infinitude** is equivalent to such a copy inside `mod A` (or, over every field, an infinite family of bricks whose direct sum is endo-noetherian).
  * **One nonzero finite-rank forward map** (from `P₁` or later) in *any* large preprojective copy already forces a finite copy and hence E-infinitude. Under E-finiteness, the entire positive-index tail must sit inside a single torsion-pair core `D(t)`.
  * Normalized Hom limits `dim Hom(X, Z) / (dim X · dim Z)` recover the inclusion order on non-functorially-finite torsion classes, and infinite multiplicities of finite bricks inside a single core module recover both halves of its torsion pair.
* **Restriction fibers `Tors(Mod A) → tors(mod A)` ([`large-torsion-fibers`](../../large-torsion-fibers/LEDGER.md), Claims 1–8, independently audited at `proved/agent`):**
  * For every `t ∈ tors(mod A)`, the fiber `Fib(t) = { T ∈ Tors(Mod A) : T ∩ mod A = t }` is an interval `[U(t), V(t)]` controlled by a definable, extension-closed, preabelian **core `D(t) = U(t)^⊥ ∩ V(t)`** with no nonzero finite-dimensional modules.
  * Elementary duality acts cleanly on cores: `D(t)^d = D(t^*)`, matching their Ziegler open lattices and Krull–Gabriel dimensions.
  * Over every field, **`A` is E-finite iff no core `D(t)` contains a nonzero endofinite (or Σ-pure-injective) module**, and **Asai's bicompactness conjecture holds iff no nonempty `D(t)` is finitely coherently axiomatizable**.
  * Complete classification for Kronecker and Euclidean algebras (`|Fib(t)|` is `1`, `2^{|k|} + 1`, or maximally wild), plus a striking wild obstruction: over the 3-arrow Kronecker algebra `K_3`, the preinjective class `I` is join-irreducible non-cji, yet `D(I)` contains *no* endofinite or Σ-pure-injective module (and no generic brick), obstructing `ENO-021`.

### Standalone theory questions and byproducts
1. **Structure of fiber cores `D(t)` beyond Euclidean type:**
   * Can a non-functorially-finite `t` have a *finite* nontrivial fiber (`2 ≤ |Fib(t)| < ∞`)? Equivalently, can `D(t) = Add(G)` for a single rigid generic module `G`?
   * Classify `Fib(t)` and `D(t)` for **gentle / string algebras** (domestic vs. non-domestic) and determine `|Fib(I)|` for `K_3` (where `D(I)` has no endofinite modules at all).
   * Is `Fib(t)` being a set (no embedding of `Ord^{op}`) equivalent to `D(t)` being pure-semisimple, or can a core with no endofinite modules still have a small fiber?
2. **Replacing generic bricks in `ENO-021`:** Since `D(I)` over `K_3` rules out generic bricks and Σ-pure-injectives, what infinite-dimensional objects (superdecomposable pure-injectives? non-pure-injective almost-torsion bricks?) actually correspond to join-irreducible non-cji torsion classes in wild type?
3. **Asymptotic Hom geometry of `mod A`:** The normalized Hom functional `h(X, Z) = dim Hom(X, Z) / (dim X · dim Z)` induces a limiting preorder on sequences of finite modules that sees non-functorially-finite torsion classes. Developing this "limit-module / asymptotic Hom" calculus gives a new analytic lens on `tors(mod A)` independent of Demonet.

### Connection back to Demonet
Demonet asks whether a nonempty fiber core `D(t)` can exist across *all* `t` without *any* core containing an endofinite module—equivalently, whether every fully faithful `Mod A` copy of the Kronecker preprojectives can evade finite-rank forward maps. Note that `K_3`'s single-cut core `D(I)` already shows that *one* isolated core can lack endofinite modules; understanding why *all* cores cannot simultaneously behave like `D(I)` over `K_3` is the exact conceptual barrier.

### Suggested first steps
1. Pick up the concrete, high-payoff open questions in [`large-torsion-fibers/LEDGER.md`](../../large-torsion-fibers/LEDGER.md): classify `Fib(t)` for domestic/non-domestic string algebras and test whether `|Fib(t)| = 2` can occur.
2. Audit the core Kronecker-bridge theorem (Claims 228 and 252) and examine how `D(t)` for a *brick-infinite* algebra forces maps between distinct cores `D(t₁), D(t₂)` (using the `K_3` preinjective cut as the benchmark sanity check).

---

## Direction 4: Quiver Grassmannian geometry and curve loci of E-finite algebras

### Why it is compelling
This is a surprise geometric jewel. Quiver Grassmannians `Gr_e(M)`—their connectedness, rationality, Euler characteristics, and `𝔽_q`-point counts—are a thriving area in their own right. Discovering that **E-finiteness is literally universal connectedness of quiver Grassmannians** (with rational-chain and `𝔽_q`-point-count refinements), while brick-finiteness is a uniform bound on curve degrees, gives a clean, standalone geometric characterization of E-finite algebras that requires almost no τ-tilting background to state.

### Current foundation in the repository (`proved/agent`)
* **Connectedness and rational chains in quiver Grassmannians ([Claim 208](../CLAIMS.md), [shortest rational chains](2026-11-27-211746-shortest-rational-chains-in-quiver-grassmannians.md), [flag connectedness](2026-11-27-212950-ordered-separated-quivers-and-flag-connectedness.md)):** Over `k = k̄`, `A` is E-finite iff every nonempty submodule Grassmannian `Gr_e(M)` of every finite module `M` is connected. Moreover, any two points `U, V ∈ Gr_e(M)` can be joined by a chain of rational curves of total Plücker degree `dim U − dim(U ∩ V)` (the ambient minimum). **Brick-finiteness** is equivalent to a uniform upper bound on the *individual* curve degrees in these chains, with the optimal bound equal to the largest brick dimension.
* **Motives, stable rationality, and `𝔽_q`-point counts ([Claim 211](../CLAIMS.md), [point counts and classes](2026-11-27-220125-point-counts-and-classes-of-submodule-grassmannians.md)):** For split E-finite `A` over any field, every nonempty quiver Grassmannian has class `1 mod [𝔸¹]` in the Grothendieck ring of varieties; over `ℂ` every smooth nonempty one is stably rational; over `𝔽_q` every geometrically nonempty one has `#Gr_e(M)(𝔽_{q^n}) ≡ 1 mod q^n` for every `n`.
* **Plane curves and cyclic-quotient loci ([Claims 212, 250, 253](../CLAIMS.md), [plane curves](2026-11-28-053134-plane-curves-and-torsion-classes-of-cyclic-quotients.md), [pencils of epimorphisms](2026-11-28-061026-simple-quotients-and-pencils-of-epimorphisms.md)):** For a finite module `Y` and vectors `a, b, c ∈ Y`, look at the locus `S = { [u:v:w] ∈ ℙ² : Y/A(ua+vb+wc) ∉ T(Y/Aa) }`. E-finiteness is equivalent to closedness of every `S` (or finiteness of every affine slice `b − λa`); brick-finiteness is equivalent to a uniform bound on slice cardinalities (optimally the largest sum of dimensions in a semibrick). A brick of dimension `≥ r` realizes *every* smooth degree-`r` plane curve avoiding `[1:0:0]` as an entire locus `S`.
* **Recursive stability-cone geometry ([Claims 215–216](../CLAIMS.md)):** In E-finite type, every integrally stable brick has a unique maximum-weight proper submodule `U`, with `dim Hom(U, B) = dim Hom(B, B/U) = dim Ext¹(B/U, U) = 1`, giving a recursive tree of unique nonsplit extensions and matching stability-cone facets to rank-2 wide subcategories.

### Standalone theory questions and byproducts
1. **Geometry of `Gr_e(M)` for E-finite / τ-tilting finite algebras:**
   * Beyond `≡ 1 mod [𝔸¹]` and stable rationality of smooth `Gr_e(M)`: are smooth nonempty quiver Grassmannians of τ-tilting finite (or E-finite) algebras always *rational*, or even *cellular* / admitting affine pavings? What happens to their Euler characteristics and Betti numbers?
   * Which finite-dimensional algebras have *all* quiver Grassmannians irreducible, smooth, or of bounded rational-chain degree `≤ d`?
2. **Realizability of algebraic varieties inside module categories:** Since bricks of dimension `≥ r` already realize arbitrary smooth plane curves of degree `r` as cyclic-quotient torsion loci, what higher-dimensional varieties arise from `k`-pencils of cyclic quotients? (Compare Claim 212, where simple socle quotients of stable `K_3`-bricks realize every plane curve of degree `≥ 2` as a quiver Grassmannian.)
3. **Stability-cone combinatorics:** Explore the maximum-weight-submodule tree of bricks over τ-tilting finite algebras (Claims 215–216)—for instance, its relation to brick labelings, canonical join representations, and wide subcategories.

### Connection back to Demonet
This turns the pointwise-vs.-uniform gap into a crisp geometric question: *if every nonempty `Gr_e(M)` is rationally chain-connected (or every cyclic-quotient slice is finite), can the minimum degrees of individual rational curves—or the degrees of smooth plane curves realized as cyclic-quotient loci—grow without bound for a single algebra `A`?*

### Suggested first steps
1. Audit and simplify the proofs of Claims 208, 211, and 250 (universal connectedness of `Gr_e(M)`, the `mod [𝔸¹]` / `𝔽_q` congruence, and the cyclic-quotient plane-curve theorem)—these look strong enough to be a standalone paper or companion section on geometric characterizations of E-finiteness.
2. Test rationality, irreducibility, and affine pavings of `Gr_e(M)` across τ-tilting finite examples (starting with Dynkin, gentle, and Nakayama algebras) to see how far the `1 mod [𝔸¹]` phenomenon extends.
3. Study whether the minimum rational-chain degree in `Gr_e(M)` admits an intrinsic algebraic formula in terms of brick filtrations or `g`-fan walls.

---

## What to deprioritize under a theory-first goal

* **Expanding exhaustive small-dimension searches** (e.g., pushing the 4.1M rank-3 multiplicative-basis census in [`multiplicative-basis-hunt.md`](../../../results/brick-semibrick-bicompact/multiplicative-basis-hunt.md) from dimension 16 to 17, or grinding through 6-arrow vs. 7-arrow rank-3 relation subcases). Valuable as computational verification, but low conceptual payoff unless a counterexample actually appears.
* **3D scattering-diagram loop monodromy around missing points** (proved always trivial via finite-length truncations `𝔇_{≤ N}(A)` even for multi-point or Cantor missing sets).
* **Gluing rational-hole special fibers in rank 3** ([`demonet-counterexample`](../../demonet-counterexample/LEDGER.md), Claim 1): obstructed because rank-3 test fibers must share a common irrational missing ray.

---

## Summary comparison

| Direction | Flavor | Best standalone theory payoff | Sharpest Demonet lever |
|---|---|---|---|
| **1. Cocenter & `D_sg(A)` trace** | Homological / AR / `HH₀` | Trace theory of `Ext^*` on `D_sg(A)`; single finite test module for all brick self-extensions | Rank 3 with `d = 1`; cyclic rank 4 with `d = 0` |
| **2. Root systems & limit roots** | Combinatorial / geometric / `g`-fans | Orthant quadratic forms and limit-root geometry for arbitrary `g`-fans | Norm-1 / Schurian-cover question; ruling out positive-norm limit roots |
| **3. Large torsion fibers & Kronecker bridge** | Categorical / infinite-dimensional | Full theory of restriction fibers `Fib(t)`, cores `D(t)`, Ziegler duality, and `ENO-021` | Extracting one nonzero finite-rank map from a large Kronecker copy |
| **4. Quiver Grassmannians & curve loci** | Algebraic geometry of modules | E-finiteness = universal connectedness of `Gr_e(M)`; motives/`𝔽_q`-counts; plane-curve realization | Uniform bound on rational-chain or plane-curve degrees |
