# Durable claims: LPAC problems in representation theory

### 1. A fixed simple module with an independent approximation property

Status: proved/agent

Statement: For the path algebra over any field k with two arrows 0→1 and three arrows
1→2, there is an explicit epimorphism \(f:U\to S_0\) from a countably
infinite-dimensional brick to the simple at vertex 0.
In the category of all representations put \(\mathcal C=\{X:\mathrm{Hom}(X,f)
\text{ is bijective}\}\). Under weak Vopěnka's principle this class is coreflective.
In the absence of uncountable measurable cardinals the maps from \(\mathcal C\)
to \(S_0\) have no weakly terminal set. Thus existence of a right approximation
of this fixed simple by this fixed class over F₂ is independent of ZFC relative to
consistency of ZFC with weak Vopěnka's principle.

Under inflation along any algebra surjection B → A, the same right-approximation criterion for the inflated simple and test map holds in Mod B.

Evidence:

- [Checked WVP upper bound](notes/2026-11-21-135213-check-of-hiratas-weak-vopenka-upper-bound.md).
- [Quiver construction and proof](notes/2026-11-21-092143-quiver-approximation-of-a-simple.md).
- [Transfer under quotient inflation](notes/2026-11-21-135422-right-approximations-under-quotient-inflation.md).
- [Extension to arbitrary fields](notes/2026-11-21-104308-field-independence-of-the-shift-construction.md).

Dependencies: none.

### 2. Coreflective enlargements that exclude the simple

Status: proved/agent

Statement: For the class C and simple S of claim 1, assume there is no
uncountable measurable cardinal. Every cellular cover r of S for which
Hom(X,r) is bijective for all X in C is invertible. Every full replete
coreflective subcategory of Mod A containing C therefore contains S, although
S lies outside C. Under weak Vopěnka's principle C is itself coreflective. Thus
even the assertion that C is the intersection of two coreflective subcategories
is independent relative to consistency of ZFC with weak Vopěnka's principle.

Evidence:

- [Checked WVP upper bound](notes/2026-11-21-135213-check-of-hiratas-weak-vopenka-upper-bound.md).

- [Kernel, quotient by a line, and ordinal obstruction](notes/2026-11-21-093420-coreflective-enlargements-of-the-quiver-class.md).
- [Field-independent dual-image argument](notes/2026-11-21-104308-field-independence-of-the-shift-construction.md).

Dependencies: lpac-implications:1.

### 3. Strong quotients with a common kernel in a preabelian category

Status: proved/agent

Statement: For every field k, there is a locally small, complete and
cocomplete k-linear preabelian category with a finitely generated strong
generator G whose endomorphism algebra is the path algebra of the one-arrow
quiver. G has a proper class of pairwise nonisomorphic brick strong quotients
with the same kernel inclusion. The category has no small dense subcategory
and is not locally presentable. The construction uses ZFC.

Evidence:

- [Construction, colimits and comparison with LPAC pp. 295–296](notes/2026-11-21-094517-ordinal-partial-linear-maps.md).

Dependencies: none.

### 4. Left approximation of a Kronecker projective

Status: proved/agent

Statement: For the three-arrow Kronecker algebra over any field, there is a uniformly definable full, isomorphism-closed subcategory C of all modules closed under products, kernels and directed unions. Under V=L with no uncountable strongly inaccessible cardinals, the indecomposable projective at the source has no left C-approximation. Under weak Vopěnka’s principle every such subcategory is reflective. Over F₂ the existence of a left C-approximation for this projective is independent of ZFC relative to consistency of ZFC with weak Vopěnka’s principle.

Evidence:

- [Ordinal labels, the linear construction, and the three-arrow realization](notes/2026-11-21-100450-left-approximation-over-the-three-arrow-kronecker-algebra.md).

Dependencies: none.

### 5. Exact strength of left approximation over the two-arrow Kronecker algebra

Status: proved/agent

Statement: For every fixed field k, let A be the path algebra of the two-arrow Kronecker quiver. In Mod A each of the following assertions is equivalent to weak Vopěnka’s principle: every full isomorphism-closed subcategory closed under products and kernels is reflective, and every such full subcategory closed under products and direct summands is covariantly finite. Both equivalences also hold in Mod k[t]. Under failure of the principle a common counterexample in Mod A and a module without a left approximation can be chosen among representations with invertible first arrow.

Evidence:

- [Transfer from graph orthogonality to k[t] and Kronecker representations](notes/2026-11-21-101125-reflectivity-over-the-two-arrow-kronecker-algebra.md).

Dependencies: none.

### 6. Orthogonal bricks and solution sets over the four-subspace quiver

Status: proved/agent

Statement: Let k be any fixed field and A the path algebra of the four-subspace quiver oriented toward its central sink. Each assertion is equivalent to Vopěnka’s principle: every class of pairwise Hom-orthogonal k-bricks in Mod A is a set up to isomorphism, and the central simple projective has a solution set of maps to every full isomorphism-closed additive subcategory closed under directed colimits. Under failure of the principle a counterexample subcategory is semisimple abelian and closed under all small colimits, kernels and summands in Mod A.

Evidence:

- [Graph embedding, closure of sums of bricks, and obstruction at the central simple](notes/2026-11-21-104931-orthogonal-bricks-and-solution-sets-for-the-four-subspace-quiver.md).

Dependencies: none.

### 7. Extension tests and splitting of reduced powers of a Kronecker module

Status: proved/agent

Statement: Over any field k let M be the two-arrow Kronecker representation on k[t] with arrows identity and multiplication by t. Let Qκ be its κ-th power modulo tuples of support smaller than κ. The class of direct summands of products of these Qκ for infinite regular κ is an injectivity class under weak Vopěnka’s principle. With no uncountable measurable cardinal it excludes M although M passes every extension test valid on the class. For each infinite κ the constant-tuple map M → Qκ splits exactly when κ supports a countably complete uniform ultrafilter. The first such κ, if any, is the first uncountable measurable cardinal.

Evidence:

- [Polynomial product calculation, diagonal splitting, and the full module extension tests](notes/2026-11-21-105542-reduced-powers-and-extension-tests-over-the-kronecker-algebra.md).

Dependencies: none.

### 8. Extension tests for a torsion class and unique extension for a semisimple subcategory

Status: proved/agent

Statement: Fix a field k. Without uncountable measurable cardinals the k[t]-modules without a nonzero free summand form a product-closed torsion class whose valid extension tests are exactly the split monomorphisms. Its image with arrows (1,t) gives a counterexample to module Problem 8(a) over the two-arrow Kronecker algebra. In V=L without uncountable measurable cardinals, a full semisimple abelian subcategory over the three-arrow Kronecker algebra is closed under ambient products, kernels and cokernels yet excludes a countably infinite-dimensional indecomposable passing all its unique-extension tests. Under weak Vopěnka’s principle both universal module assertions hold.

Evidence:

- [Torsion class, four-subspace bricks, kernels of products, and local retractions](notes/2026-11-21-110156-extension-and-unique-extension-tests-in-module-categories.md).

Dependencies: lpac-implications:4, lpac-implications:6, lpac-implications:7.

### 9. One finite-dimensional test for products of a finite-dimensional module

Status: proved/agent

Statement: For a finite-dimensional algebra A and a finite-dimensional module N, Prod(N) in Mod A is described by extension along a single map between finite-dimensional modules. It is described by unique extension along one such map, with target in add(N), if and only if add(N) is closed under kernels of its morphisms. In finite representation type every kernel-closed injectivity class in Mod A therefore admits a single finite-dimensional unique-extension test. These assertions use ZFC.

Evidence:

- [Finite presentation of the extension conditions, minimal approximations, and the Kronecker example](notes/2026-11-21-111635-one-finite-unique-extension-test.md).

Dependencies: none.

### 10. Epimorphic quotients in accessible additive categories

Status: proved/agent

Statement: In ZFC every accessible additive category is co-wellpowered for all epimorphisms. For the two-arrow Kronecker algebra over any field k, put κ = max(ℵ₀, |k|). In the full subcategory of modules embedding into products of the generic module, the sink simple has exactly two strong quotients and 2^κ ordinary epimorphic quotients, including 2^κ pairwise nonisomorphic indecomposable targets.

Evidence:

- [Presentability bound and the exact count for Kronecker modules](notes/2026-11-21-112151-epimorphic-quotients-in-accessible-additive-categories.md).

Dependencies: none.

### 11. Pure kernels in a reduced Kronecker tube

Status: proved/agent

Statement: Over any field let C consist of the locally nilpotent modules in one standard homogeneous Kronecker tube with no Prüfer summand. The least infinite regular rank at which module purity of an inclusion between objects of C guarantees a kernel in C is ℵ₁. For every uncountable regular λ there is a nonsplit λ-pure exact sequence 0 → L → E → M → 0 in C with all terms of dimension λ. The common kernel of all maps from E killing L into objects of C of dimension < λ exceeds L by exactly one regular simple.

Evidence:

- [Prüfer quotient, intrinsic purity and the calculation with Walker modules](notes/2026-11-21-113850-pure-kernels-in-a-reduced-kronecker-tube.md).

Dependencies: none.

### 12. Axiomatizable module classes closed under products and submodules

Status: proved/agent

Statement: For any ring A, let C be a full, isomorphism-closed subcategory of Mod A closed under submodules and all set-indexed products. In ZFC the following are equivalent for C: abstract infinitary axiomatizability with all homomorphisms, infinitary axiomatizability in the ordinary module language, local presentability, and existence of an uncountable regular κ such that each module whose submodules generated by fewer than κ elements lie in C also lies in C.

Evidence:

- [Theorem 1 and the change of signature](notes/2026-11-21-115216-axiomatizability-and-splitting-for-kronecker-modules.md#a-module-category-over-an-arbitrary-ring).

Dependencies: none.

### 13. Local splitting of a single Kronecker module

Status: proved/agent

Statement: For the two-arrow Kronecker algebra over any field k set M = (k[t], k[t]; 1,t) and let C consist of modules embedding into powers of M. For each uncountable regular κ the following are equivalent: κ is ω₁-strongly compact, C is locally κ-presentable, and M splits off every module X containing it in which M splits off each intermediate submodule of dimension < κ. If κ fails the cardinal condition, zero is the only κ-presentable object of C. Axiomatizability and local presentability of C are each equivalent to the existence of an ω₁-strongly compact cardinal.

Evidence:

- [Theorem 2, reduced powers and the independence statement](notes/2026-11-21-115216-axiomatizability-and-splitting-for-kronecker-modules.md#a-single-kronecker-module).

Dependencies: lpac-implications:7, lpac-implications:12.

### 14. A common vector space source and finite representation type

Status: proved/agent

Statement: For a finite-dimensional algebra A over any field k, finite representation type is equivalent to every large accessible full additive subcategory C of Mod A admitting a faithful accessible k-linear functor from Vectₖ with finite-dimensional value at k. In finite type every large summand-closed full additive subcategory contains all direct sums of copies of some finite-dimensional indecomposable. In infinite type the modules without nonzero finite-dimensional summands form a large definable subcategory containing no nonzero finite-dimensional module.

Evidence:

- [Finite-type criterion, construction from almost split maps, and Kronecker example](notes/2026-11-21-121548-vector-spaces-as-a-common-source-in-module-categories.md#a-characterization-of-finite-representation-type).

Dependencies: none.

### 15. Accessibility ranks from indecomposable multiplicities

Status: proved/agent

Statement: Let A be a representation-finite finite-dimensional algebra and C a full, isomorphism-closed additive subcategory of Mod A closed under summands. For each finite-dimensional indecomposable M let θₘ be the least cardinal ν with the sum of ν copies of M outside C, if it exists. For an infinite regular λ, C is λ-accessible exactly when it admits all λ-directed colimits, equivalently when every defined θₘ is less than λ. At those ranks C is closed under the ambient λ-directed colimits.

Evidence:

- [Multiplicity bounds, internal colimits and a semisimple example](notes/2026-11-21-121548-vector-spaces-as-a-common-source-in-module-categories.md#accessibility-ranks-in-finite-representation-type).

Dependencies: none.

### 16. Finitary sketches from a family of finite-dimensional modules

Status: proved/agent

Statement: Let B be any finite-dimensional algebra over a field k and T a set of finite-dimensional B-modules. The full subcategory of filtered colimits of finite sums from T admits a finitary sketch if T carries no nonprincipal countably complete ultrafilter. For finite T it admits a finitary first-order presentation. The sufficient bound uses only the size of T, independently of the field cardinality.

Evidence:

- [Flat functors, finite-dimensional Hom spaces and the index sort](notes/2026-11-21-123849-finitary-sketches-for-direct-sums-of-quiver-representations.md#an-upper-bound-for-any-finite-dimensional-algebra).

Dependencies: none.

### 17. Exact sketchability criteria for a three-vertex quiver

Status: proved/agent

Statement: Over k(1 ⇉ 2 ⇇ 3), let Rλ have spaces (k,k,0) and arrows (1,λ) from 1, and Yλ have spaces (k²,k,k), the two projections from 1 and arrows (1,λ) from 3. For S ⊆ k the full category of direct sums of P₁, P₂ and the Rλ, Yλ with λ in S is finitely accessible. Up to ordinary equivalence with all homomorphisms, it admits a first-order presentation exactly when S is finite and a finitary sketch exactly when S has no nonprincipal countably complete ultrafilter. For S = k the latter is equivalent to the absence of an uncountable measurable cardinal at most |k|.

Evidence:

- [Representations, exact criteria and the obstruction under change of signature](notes/2026-11-21-123849-finitary-sketches-for-direct-sums-of-quiver-representations.md#the-quiver-and-the-two-criteria).

Dependencies: lpac-implications:16.

### 18. Left approximations in the presence of a proper-class semibrick

Status: proved/agent

Statement: Let A be the four-subspace path algebra over ℂ, with all four arrows toward the center. Relative to consistency of a supercompact cardinal, even assuming arbitrarily large measurable cardinals and a proper class of pairwise Hom-orthogonal ℂ-bricks in Mod A, it is independent whether every full isomorphism-closed subcategory closed under products and direct summands is covariantly finite. A negative instance can also be kernel-closed. In the affirmative model, for any such semibrick there is a single set-indexed product of its members whose quotient by the corresponding direct sum maps nontrivially to every omitted brick.

Evidence:

- [Approximation equivalence, the two models, and the product of bricks](notes/2026-11-21-125233-left-approximations-in-the-presence-of-a-proper-class-semibrick.md#left-approximations-over-the-four-subspace-quiver).

Dependencies: lpac-implications:5, lpac-implications:6.

### 19. Natural retractions of reduced powers detect measurability

Status: proved/agent

Statement: Let R be a nonzero finite-dimensional algebra over a field k and let κ > |k| be uncountable. On R-modules X of k-dimension less than κ, put Qκ(X) = X^κ modulo tuples supported on fewer than κ coordinates. Natural R-linear maps Qκ(X) → X are uniquely finite sums of limits along distinct uniform κ-complete ultrafilters on κ with nonzero coefficients in Z(R). The diagonal has a natural retraction exactly when κ is measurable.

Evidence:

- [Classification and splitting criterion](notes/2026-11-21-125233-left-approximations-in-the-presence-of-a-proper-class-semibrick.md#measurability-and-natural-splittings-on-small-modules).

Dependencies: none.

### 20. Set-sized semibricks in every infinite dimension

Status: proved/literature

Statement: Let k be any field and A the path algebra of the four-subspace quiver with its central vertex a sink. For each infinite cardinal κ there exists in ZFC a family of 2^κ pairwise Hom-orthogonal k-bricks in Mod A, each of dimension κ at every vertex.

Evidence:

- [Göbel–May, Theorem 4.3 and its first closing remark, p. 41](https://doi.org/10.1016/0022-4049(90)90098-3).
- [Specialization, dimension count and relation to proper classes](notes/2026-11-21-131347-semibricks-of-prescribed-set-cardinality.md#a-semibrick-in-each-infinite-dimension).

Dependencies: none.

### 21. Covariant finiteness and representation type

Status: proved/agent

Statement: For every finite-dimensional algebra A over an algebraically closed field, every full isomorphism-closed subcategory of Mod A closed under products and direct summands is covariantly finite if and only if A has finite representation type or weak Vopěnka’s principle holds. Over any field, A has finite representation type if and only if every such subcategory consists of the summands of products of copies of a single finite-dimensional module.

Evidence:

- [Product preservation and descent of approximations](notes/2026-11-21-132353-covariant-finiteness-and-representation-type.md).

Dependencies: lpac-implications:5, large-indecomposable-modules:1.

### 22. Finite-dimensional coorthogonality tests give coreflections

Status: proved/agent

Statement: For a finite-dimensional algebra A over any field and a set of maps f between finite-dimensional A-modules, the full subcategory of all X in Mod A for which every Hom(X,f) is bijective is coreflective in ZFC.

Evidence:

- [Tensor tests, pure submodules and coreflectivity](notes/2026-11-21-135638-single-test-approximations-at-kronecker-simples.md).

Dependencies: none.

### 23. Right approximation of the Kronecker source simple by colimit-closed classes

Status: proved/agent

Statement: For the ordinary Kronecker algebra over any field, existence of a right approximation of its source simple by every full isomorphism-closed subcategory closed under small colimits is equivalent to full Vopěnka’s principle. The equivalence holds even if the subcategories must be semisimple abelian and closed under ambient kernels and summands. For any ring a single coorthogonality test with injective target and pure-injective kernel gives a coreflective class in ZFC.

Evidence:

- [Construction and the kernel criterion](notes/2026-11-21-140345-source-simple-of-the-ordinary-kronecker-algebra.md).

Dependencies: lpac-implications:6.

### 24. A simple projective and a product-closed Kronecker torsion class

Status: proved/agent

Statement: For the ordinary Kronecker algebra over any field, there is a fixed product-closed torsion class T for which existence of a left T-approximation of the sink simple, covariant finiteness of T, and existence of an uncountable measurable cardinal are equivalent. In ZFC the finite-dimensional members of T are exactly the representations with surjective first arrow. The class of all representations with surjective first arrow is covariantly finite in ZFC.

Evidence:

- [Construction, cardinal threshold and finite-dimensional members](notes/2026-11-21-144921-product-closed-kronecker-torsion-class.md).

Dependencies: lpac-implications:7, lpac-implications:8.

### 25. Single generation of torsion pairs over path algebras

Status: proved/agent

Statement: Let A = kQ for a finite acyclic quiver Q over any field. Every torsion class in Mod A is the torsion closure of one module if and only if A has finite representation type or full Vopěnka’s principle holds. The same equivalence holds with Gen(M) in place of torsion closure, or with every torsion-free class of the form M⊥₀.

If Q is connected Euclidean and k is algebraically closed, it suffices to test torsion classes whose finite-dimensional indecomposables are precisely the regular and preinjective ones. In ZFC these classes include singly generated examples for which the least dimension of a generator is arbitrarily large.

Evidence:

- [Statement, proof and literature](notes/2026-11-21-150155-single-generation-of-kronecker-torsion-pairs.md).
- [The classical fixed-ring question and the finite-type case](notes/2026-11-21-151209-literature-on-single-generation-of-torsion-classes.md).
- [The path-algebra corollary and the τ-tilting finite case](notes/2026-11-21-151624-single-generation-and-representation-type.md).
- [The regular and preinjective finite-dimensional part](notes/2026-11-21-165013-torsion-classes-at-a-brick-with-two-self-extensions.md#the-regular-and-preinjective-modules-of-a-euclidean-quiver).

Dependencies: none.

### 26. Stable brick families and single generation of torsion classes

Status: proved/agent

Statement: Let A be finite-dimensional over an algebraically closed field. If A has infinitely many nonisomorphic bricks of one dimension, then full Vopěnka’s principle is equivalent to every torsion class in Mod A being the torsion closure of one module. The same conclusion follows from two nonzero finite-dimensional modules X,Y with equal composition multiplicities and Hom_A(X,Y) = 0. In particular it holds for every τ-tilting infinite two-simple algebra.

Under these hypotheses there is one torsion class in mod A such that single generation of every extension of that class to Mod A is already equivalent to full Vopěnka’s principle.

Evidence:

- [Stable families, tensoring with arbitrary modules, and reduction to minimal quotients](notes/2026-11-21-152123-stable-families-and-single-generation-of-torsion-classes.md).
- [From two modules to a stable family](../brick-semibrick-bicompact/notes/2026-11-18-182758-stable-brick-families-from-equal-composition-classes-and-one-way-zero-hom.md).
- [The fixed finite-dimensional part from the generic fiber](notes/2026-11-21-165013-torsion-classes-at-a-brick-with-two-self-extensions.md#a-fixed-finite-dimensional-part-for-polynomial-families).

Dependencies: brick-conjectures:5; brick-semibrick-bicompact:1.

### 27. Ordered Hom vanishing detects torsion classes without a single generator

Status: proved/agent

Statement: Over any ring there is a torsion class without a single generator if and only if there is a sequence of nonzero modules indexed by all ordinals with Hom(Mα,Mβ) = 0 for α < β. Over a finite-dimensional algebra, for a prescribed torsion pair (t,f) in mod A there is such a torsion class restricting to t exactly when the sequence can be taken in t⊥₀ ∩ ⁰⊥f.

Evidence:

- [Proof, fixed torsion pair and fully faithful functors](notes/2026-11-21-154402-single-generation-ordered-hom-vanishing-and-nodes.md).

Dependencies: none.

### 28. Single generation at nodes and in radical square zero

Status: proved/agent

Statement: Let P(A) mean single generation of every torsion class in Mod A, for a finite-dimensional algebra over an algebraically closed field. At a vertex of a basic quiver presentation where every length-two path through the vertex vanishes, P(A) holds exactly when it holds for both quotients killing respectively the incoming and the outgoing arrows. For (rad A)² = 0, P(A) is equivalent to τ-tilting finiteness or full Vopěnka’s principle.

Evidence:

- [Node reduction and the path-algebra quotients](notes/2026-11-21-154402-single-generation-ordered-hom-vanishing-and-nodes.md#quotients-at-a-node).

Dependencies: lpac-implications:25, lpac-implications:27.

### 29. Countable silting generators and finite-rank endomorphisms

Status: proved/agent

Statement: Let A be finite-dimensional over an algebraically closed field. If A is τ-tilting infinite, there is a torsion class in Mod A generated by a countably dimensional silting module which no set of finite-dimensional modules generates as a torsion class. The algebra A is τ-tilting finite if and only if every nonzero A-module has a nonzero endomorphism of finite k-rank. It suffices to test nonzero countably generated modules H with Ext¹_A(H,H) = 0.

Evidence:

- [Left approximations, the silting generator and the rigid module](notes/2026-11-21-161359-countable-generators-and-finite-rank-endomorphisms.md).

Dependencies: none.

### 30. Single generation at a brick with two self-extensions

Status: proved/agent

Statement: Let A be finite-dimensional over an algebraically closed field and let B be a finite-dimensional brick with dimₖ Ext¹_A(B,B) ≥ 2 and Ext²_A(B,B) = 0. Put t = {M in mod A | Hom_A(M,B) = 0}. Full Vopěnka’s principle is equivalent to single generation of every torsion class in Mod A with finite part t. In ZFC, for every infinite cardinal κ, the strict interval of extensions of t contains a singly generated class which no set of modules of dimension at most κ generates. Every connected wild acyclic quiver admits such a brick.

Evidence:

- [Iterated self-extensions and the order embeddings of power sets](notes/2026-11-21-165013-torsion-classes-at-a-brick-with-two-self-extensions.md).

Dependencies: none.

### 31. Preservation of single generation by scalar extension

Status: proved/agent

Statement: For a field extension K/k and a k-algebra A, taking all modules over K ⊗ₖ A whose restrictions lie in a torsion class T gives an order embedding of torsion classes that preserves and reflects single generation.

Evidence:

- [Induction and restriction](notes/2026-11-21-165013-torsion-classes-at-a-brick-with-two-self-extensions.md#scalar-extension-and-the-general-conjecture).

Dependencies: none.

### 32. Single generation of torsion classes for every τ-tilting infinite algebra

Status: proved/agent. The main equivalence and the original path-union input have independent agent audits.

Statement: Let A be a finite-dimensional algebra over an algebraically closed field k (and, by [brick-semibrick-bicompact:103](../brick-semibrick-bicompact/CLAIMS.md), the main single-generation equivalence extends to every brick-infinite finite-dimensional algebra over **any** field k). Every torsion class in Mod A is singly generated (as Tors(M), or equivalently as Gen(M)) if and only if A is τ-tilting finite or full Vopěnka’s principle holds. Moreover, whenever A is τ-tilting infinite there exists a fixed torsion class t in mod A such that single generation of every torsion class T in Mod A with T ∩ mod A = t is equivalent to full Vopěnka’s principle; in ZFC the strict interval of extensions of t contains an order-embedded copy of the power set of every set (consisting of singly generated classes) and singly generated classes requiring arbitrarily large generators. If A is τ-tilting infinite and E-finite, then in ZFC there is a fully faithful additive embedding Mod K → Mod A from the two-arrow Kronecker algebra K; over every algebraically closed k an exact such embedding lands in t⊥₀ ∩ ⁰⊥f for every maximal non-functorially finite torsion class t in mod A.

Evidence:

- [Independent audit and direct proof at maximal non-functorially finite torsion classes](notes/2026-11-21-184155-independent-audit-of-single-generation.md).

- [Universal first-Ext explosion, Kronecker embedding, and four-prime transfer](notes/2026-11-21-181454-single-generation-for-all-tau-tilting-infinite-algebras.md).
- [Audit of the original minimum-rank and path-union argument](../brick-semibrick-bicompact/notes/2026-11-21-185247-audit-of-the-path-unions-used-for-single-generation.md).
- [E-finite path unions and minimum-rank reductions](../brick-semibrick-bicompact/notes/2026-11-18-191607-finite-powers-across-a-torsion-cut-and-scalar-endomorphisms-of-all-path-unions.md).
- [Large semibricks at maximal non-functorially finite torsion classes](../brick-semibrick-bicompact/notes/2026-11-18-123323-large-semibricks-at-maximal-nonfinite-torsion-classes.md).

Dependencies: lpac-implications:26, lpac-implications:27.

### 33. Single generation at the preinjective Kronecker torsion class

Status: proved/agent

Statement: Let K be the ordinary two-arrow Kronecker algebra over an algebraically closed field k, and let I be the non-functorially finite torsion class of finite direct sums of finite-dimensional preinjective modules. In ZFC, the torsion classes T in Mod K with T ∩ mod K = I form an interval of cardinality 2^|k| + 1 consisting of Tors(I ∪ {Rλ[∞] : λ ∈ S}) for S ⊆ P¹(k) and the largest class ⁰⊥R = Tors(I ∪ {G}), and every member is singly generated.

Evidence:

- [Classification of preinjective-free divisible Kronecker modules](notes/2026-11-21-181454-single-generation-for-all-tau-tilting-infinite-algebras.md#proof-of-theorem-2-the-preinjective-kronecker-torsion-class).

Dependencies: none.

### 34. Single cogeneration of torsion-free classes and ordinal chains in Tors(Mod A)

Status: proved/agent

Statement: Let A be a finite-dimensional algebra over an algebraically closed field k (and, by [brick-semibrick-bicompact:103](../brick-semibrick-bicompact/CLAIMS.md), the descending `Ord^op` chain inside one fiber and single-cogeneration equivalence extend to every brick-infinite finite-dimensional algebra over **any** field k). In ZFC, the following are equivalent: A is τ-tilting finite; every torsion-free class in Mod A is Cogen(N) for one module N; every torsion-free class in Mod A is Cotor(N) for one module N (equivalently every torsion class has the form ⁰⊥N); and (Tors(Mod A), ⊆) contains no order-embedded copy of Ord^op. Whenever A is τ-tilting infinite, Ord^op embeds into the fiber {T ∈ Tors(Mod A) : T ∩ mod A = t} for one fixed t in mod A in ZFC, with a torsion class in that fiber not of the form ⁰⊥N. By contrast, (Tors(Mod A), ⊆) contains no copy of Ord if and only if A is τ-tilting finite or full Vopěnka’s principle holds; in particular under full VP, Tors(Mod A) is not anti-isomorphic to Tors(Mod A^op) for any τ-tilting infinite A.

Evidence:

- [Ordinal graphs, torsion-free cogeneration and poset asymmetry](notes/2026-11-21-193704-duality-breaking-in-large-module-subcategories.md#1-single-cogeneration-of-torsion-free-classes-and-ordinal-chains-in-torsmod-a).

Dependencies: lpac-implications:27, lpac-implications:32.

### 35. Single generation of pretorsion classes vs. single cogeneration of pretorsion-free classes

Status: proved/agent

Statement: Let A be a finite-dimensional algebra over an algebraically closed field k. Every pretorsion class (full isomorphism-closed subcategory closed under arbitrary direct sums and quotients) in Mod A equals Gen(M) for one module M—equivalently is cone-reflective or accessible, or Pretors(Mod A) contains no copy of Ord—if and only if A has finite representation type or full Vopěnka’s principle holds. By contrast, in ZFC every pretorsion-free class (closed under arbitrary products and submodules) in Mod A equals Cogen(N) for one module N—equivalently PretorsFree(Mod A) contains no copy of Ord—if and only if A has finite representation type.

Evidence:

- [Nilpotent-ideal chains for Gen and Cogen](notes/2026-11-21-193704-duality-breaking-in-large-module-subcategories.md#2-pretorsion-vs-pretorsion-free-classes-and-representation-type).

Dependencies: large-indecomposable-modules:1.

### 36. Contravariant finiteness of coproduct- and summand-closed subcategories

Status: proved/agent

Statement: Let A be a finite-dimensional algebra over an algebraically closed field k. In ZFC, every full isomorphism-closed subcategory of Mod A closed under arbitrary set-indexed direct sums and direct summands is contravariantly finite (precovering) if and only if A has finite representation type. Whenever A is representation-infinite, there exist a fixed finite-dimensional module S₀ in mod A and a coproduct- and summand-closed full subcategory C of Mod A such that S₀ has no right C-approximation.

Evidence:

- [Ordinal-graph retraction obstruction](notes/2026-11-21-193704-duality-breaking-in-large-module-subcategories.md#3-contravariant-finiteness-of-coproduct--and-summand-closed-subcategories).

Dependencies: large-indecomposable-modules:1.

### 37. Colimit-closed subcategories over local Artinian rings

Status: proved/agent

Statement: Let A be a local Artinian ring. In ZFC, every full isomorphism-closed subcategory of Mod A closed under all small colimits is closed under all quotients (a pretorsion class) and is therefore coreflective in Mod A. If A is a local finite-dimensional algebra over an algebraically closed field k, then every colimit-closed full subcategory of Mod A is singly generated (Gen(M)), equivalently accessible or cone-reflective, if and only if A ≅ k[x]/(x^n) or full Vopěnka’s principle holds.

Evidence:

- [Socle-filtration quotient closure and local representation type](notes/2026-11-21-193704-duality-breaking-in-large-module-subcategories.md#4-colimit-closed-subcategories-over-local-artinian-rings).

Dependencies: lpac-implications:35.

### 38. Reduced-power diagonal splitting detects representation type and measurable cardinals

Status: proved/agent

Statement: Let A be a finite-dimensional algebra over an algebraically closed field k. If A has finite representation type, then in ZFC the diagonal embedding Δκ : B → B^κ / B^(<κ) splits for every B in Mod A and every infinite cardinal κ. If A is representation-infinite, there is a countably infinite-dimensional indecomposable module B in Mod A such that Δκ splits if and only if κ carries a countably complete uniform ultrafilter; in particular, Δκ splits for some infinite κ if and only if an uncountable measurable cardinal exists, with the least such κ equal to the first uncountable measurable cardinal. When k is countable algebraically closed, the assertion that every countably dimensional B in Mod A splits in B^κ / B^(<κ) for some infinite κ is equivalent to A having finite representation type or the existence of an uncountable measurable cardinal.

Evidence:

- [Pure-injectivity in finite type and transport of polynomial reduced powers](notes/2026-11-21-195137-reduced-power-splitting-and-local-whitehead.md#1-reduced-power-diagonal-splitting-and-representation-type).

Dependencies: lpac-implications:7, large-indecomposable-modules:1.

### 39. Whitehead splitting independence over k[x,y]/(x,y)²

Status: proved/agent

Statement: Let A = k[x, y]/(x, y)² over a field k, and let B = Φ(k[t]) be the countably infinite-dimensional indecomposable A-module k[t] ⊕ k[t] with x(u, v) = (0, u) and y(u, v) = (0, tu). Over ZFC, the assertion that Ext¹_A(X, B) = 0 implies Ext¹_A(X, B^(I)) = 0 for every X in Mod A and every set I is equivalent to every Whitehead k[t]-module being free. For k = ℂ and for k = 𝔽₂ this is independent of ZFC + GCH relative to consistency of ZFC; it holds in ZFC for X of at most countable k-dimension, and over 𝔽₂ independence already holds with dim_k X ≤ ℵ₁ and |I| = ℵ₁.

Evidence:

- [Projective presentation calculation over k[x,y]/(x,y)²](notes/2026-11-21-195137-reduced-power-splitting-and-local-whitehead.md#2-whitehead-splitting-independence-over-kxyxy²).

Dependencies: zfc-independence:5.

### 40. One epimorphism to a simple over every brick-infinite algebra

Status: proved/agent

Statement: For every brick-infinite finite-dimensional algebra A over any field k there are a simple S and one epimorphism f:U→S with ℵ₀ ≤ dim_k U ≤ |k|^ℵ₀ such that, in the absence of uncountable measurable cardinals, the maps from C(f)={X ∈ Mod A | Hom_A(X,f) is bijective} to S have no weakly terminal set. Under weak Vopěnka's principle C(f) is coreflective. For the ordinary Kronecker algebra S is the source simple, and over F₂ existence of a right C(f)-approximation of S for one fixed f is independent of ZFC relative to consistency of ZFC with weak Vopěnka's principle.

Evidence:

- [Transfer of the single test and control of arbitrary factorizations](notes/2026-12-31-192515-a-single-kronecker-test-and-coreflections-over-finite-dimensional-algebras.md#the-single-test).

Dependencies: lpac-implications:1, brick-semibrick-bicompact:103.

### 41. Coreflections of all colimit-closed full subcategories

Status: proved/agent

Statement: Over any ring a full replete colimit-closed subcategory of all modules is coreflective if its torsion closure is Gen(G) for one module. Over any finite-dimensional algebra A over any field, coreflectivity of every such subcategory is equivalent to τ-tilting finiteness of A or full Vopěnka's principle. It suffices to require right approximations of all simples by the semisimple abelian such subcategories closed under ambient kernels. In the absence of uncountable measurable cardinals, τ-tilting finiteness is equivalent to existence of a right C(f)-approximation of S for every simple S and every epimorphism f:U→S.

Evidence:

- [Maximal quotients and semisimple subcategories](notes/2026-12-31-192515-a-single-kronecker-test-and-coreflections-over-finite-dimensional-algebras.md#all-colimit-closed-subcategories).

Dependencies: lpac-implications:6, lpac-implications:32, lpac-implications:40, brick-semibrick-bicompact:103.
