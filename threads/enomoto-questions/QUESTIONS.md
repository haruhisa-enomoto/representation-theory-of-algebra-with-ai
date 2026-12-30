# Enomoto questions

Date: 2026-09-12T22:25:09+09:00
Agent: /root

This catalog records the 57 mathematical items in the received collection and matches them to the owner’s [Questions webpage](https://haruhisa-enomoto.github.io/questions/), retrieved on 12 September 2026. `ENO-001`–`ENO-057` are repository coordinates, aligned with the attachment’s local Q1–Q57 numbering; they are not numbers on the webpage. Compound webpage prompts are separated, and its repeated gentle-algebra prompt occurs once.

Unless a row specifies otherwise, A is an Artin algebra and mod A means finite left modules. Subcategories are full, additive, isomorphism- and summand-closed. Self-orthogonality means Ext^i(T,T)=0 for all i>0, and |T| counts nonisomorphic indecomposable summands. An Ext-progenerator is a finite internal Ext-projective generator with kernels of its generating epimorphisms in the subcategory. `⊥₀` means Hom-orthogonality. Wide means closed under kernels, cokernels and extensions; ICE means closed under images, cokernels and extensions. For ENO-011–018 the owner clarified that A is representation-finite. The working reconstruction input is the ordinary valued translation graph with projective/injective marks. The attachment instead treats unrestricted representation type; its counterexamples do not settle these intended questions.

The webpage snapshot and exact source versions are described in [SOURCES.md](SOURCES.md). Current answers belong in [STATUS.md](STATUS.md). The webpage’s Lean and SageMath development wishes are outside the attachment’s 57 mathematical items and are not new assignments.

<a id="eno-001"></a>

## ENO-001: Boundedness

Must every self-orthogonal finite A-module T have |T|≤|A|?

Source: [webpage, Self-orthogonal modules and Wakamatsu tilting modules](https://haruhisa-enomoto.github.io/questions/#self-orthogonal-modules-and-wakamatsu-tilting-modules); attachment Q1, TeX lines 493–505. [Current answer](STATUS.md#eno-001).

<a id="eno-002"></a>

## ENO-002: Proj=Inj

If an extension- and summand-closed E⊆mod A has an Ext-progenerator P and Ext-injective cogenerator I, must |P|=|I|? Equivalently, must every Wakamatsu tilting T have |T|=|A|?

Source: [webpage, Self-orthogonal modules and Wakamatsu tilting modules](https://haruhisa-enomoto.github.io/questions/#self-orthogonal-modules-and-wakamatsu-tilting-modules); attachment Q2, TeX lines 506–521. [Current answer](STATUS.md#eno-002).

<a id="eno-003"></a>

## ENO-003: Maximal self-orthogonality

Is every Wakamatsu tilting module maximal self-orthogonal: does self-orthogonality of T⊕M imply M∈add T?

Source: [webpage, Self-orthogonal modules and Wakamatsu tilting modules](https://haruhisa-enomoto.github.io/questions/#self-orthogonal-modules-and-wakamatsu-tilting-modules); attachment Q3, TeX lines 522–535. [Current answer](STATUS.md#eno-003).

<a id="eno-004"></a>

## ENO-004: Finiteness of Ext-injectives

If an extension- and summand-closed E has an Ext-progenerator and enough Ext-injectives, must it have a finite Ext-injective cogenerator? What if E is functorially finite?

Source: [webpage, Self-orthogonal modules and Wakamatsu tilting modules](https://haruhisa-enomoto.github.io/questions/#self-orthogonal-modules-and-wakamatsu-tilting-modules); attachment Q4, TeX lines 536–550. [Current answer](STATUS.md#eno-004).

<a id="eno-005"></a>

## ENO-005: Equality in the preceding setting

Under the hypotheses of ENO-004, when an Ext-injective cogenerator I exists, must its summand count equal that of the Ext-progenerator P?

Source: [webpage, Self-orthogonal modules and Wakamatsu tilting modules](https://haruhisa-enomoto.github.io/questions/#self-orthogonal-modules-and-wakamatsu-tilting-modules); attachment Q5, TeX lines 551–565. [Current answer](STATUS.md#eno-005).

<a id="eno-006"></a>

## ENO-006: Self-orthogonality over Gorenstein algebras

Over an Iwanaga–Gorenstein Artin algebra, must every self-orthogonal finite module have finite projective dimension?

Source: [webpage, Self-orthogonal modules and Wakamatsu tilting modules](https://haruhisa-enomoto.github.io/questions/#self-orthogonal-modules-and-wakamatsu-tilting-modules); attachment Q6, TeX lines 566–579. [Current answer](STATUS.md#eno-006).

<a id="eno-007"></a>

## ENO-007: Wakamatsu tilting over Gorenstein algebras

Over an Iwanaga–Gorenstein Artin algebra, must every Wakamatsu tilting module be a tilting module of finite projective dimension?

Source: [webpage, Self-orthogonal modules and Wakamatsu tilting modules](https://haruhisa-enomoto.github.io/questions/#self-orthogonal-modules-and-wakamatsu-tilting-modules); attachment Q7, TeX lines 580–593. [Current answer](STATUS.md#eno-007).

<a id="eno-008"></a>

## ENO-008: Covariant finiteness

If T is an Ext-progenerator of T^⊥, must T^⊥ be covariantly finite in mod A? Here T^⊥ uses all positive Ext groups.

Source: [webpage, Self-orthogonal modules and Wakamatsu tilting modules](https://haruhisa-enomoto.github.io/questions/#self-orthogonal-modules-and-wakamatsu-tilting-modules); attachment Q8, TeX lines 594–716. [Current answer](STATUS.md#eno-008).

<a id="eno-009"></a>

## ENO-009: A partial order on Wakamatsu tilting modules

For which algebras is Ext^{>0}(T,U)=0 a partial order on basic Wakamatsu tilting modules? Is there a combinatorial criterion for Nakayama algebras?

Source: [webpage, Self-orthogonal modules and Wakamatsu tilting modules](https://haruhisa-enomoto.github.io/questions/#self-orthogonal-modules-and-wakamatsu-tilting-modules); attachment Q9, TeX lines 717–733. [Current answer](STATUS.md#eno-009).

<a id="eno-010"></a>

## ENO-010: Mutation

Is there a mutation theory computing all Wakamatsu tilting modules from A, allowing two summands to change along a Hasse arrow?

Source: [webpage, Self-orthogonal modules and Wakamatsu tilting modules](https://haruhisa-enomoto.github.io/questions/#self-orthogonal-modules-and-wakamatsu-tilting-modules); attachment Q10, TeX lines 734–748. [Current answer](STATUS.md#eno-010).

<a id="eno-011"></a>

## ENO-011: Extension-closed subcategories

For a representation-finite algebra A, can the AR quiver determine the extension- and summand-closed subcategories, viewed as subsets of its indecomposable vertices?

Source: [webpage, Combinatorics of Auslander–Reiten quivers](https://haruhisa-enomoto.github.io/questions/#combinatorics-of-auslander-reiten-quivers); attachment Q11, TeX lines 749–848. [Current answer](STATUS.md#eno-011).

<a id="eno-012"></a>

## ENO-012: Syzygies

For a representation-finite algebra A, can the AR quiver determine the syzygy of an indecomposable module, including summand multiplicities?

Source: [webpage, Combinatorics of Auslander–Reiten quivers](https://haruhisa-enomoto.github.io/questions/#combinatorics-of-auslander-reiten-quivers); attachment Q12, TeX lines 849–875. [Current answer](STATUS.md#eno-012).

<a id="eno-013"></a>

## ENO-013: Projective dimension

For a representation-finite algebra A, can the AR quiver determine each indecomposable module’s projective dimension?

Source: [webpage, Combinatorics of Auslander–Reiten quivers](https://haruhisa-enomoto.github.io/questions/#combinatorics-of-auslander-reiten-quivers); attachment Q13, TeX lines 876–975. [Current answer](STATUS.md#eno-013).

<a id="eno-014"></a>

## ENO-014: Injective dimension

For a representation-finite algebra A, can the AR quiver determine each indecomposable module’s injective dimension?

Source: [webpage, Combinatorics of Auslander–Reiten quivers](https://haruhisa-enomoto.github.io/questions/#combinatorics-of-auslander-reiten-quivers); attachment Q14, TeX lines 976–994. [Current answer](STATUS.md#eno-014).

<a id="eno-015"></a>

## ENO-015: Global dimension

For a representation-finite algebra A, can the AR quiver determine the global dimension of the algebra?

Source: [webpage, Combinatorics of Auslander–Reiten quivers](https://haruhisa-enomoto.github.io/questions/#combinatorics-of-auslander-reiten-quivers); attachment Q15, TeX lines 995–1137. [Current answer](STATUS.md#eno-015).

<a id="eno-016"></a>

## ENO-016: Factor modules

For a representation-finite algebra A and a given finite module M, can the AR quiver determine Fac M, the quotients of finite direct sums of M?

Source: [webpage, Combinatorics of Auslander–Reiten quivers](https://haruhisa-enomoto.github.io/questions/#combinatorics-of-auslander-reiten-quivers); attachment Q16, TeX lines 1138–1162. [Current answer](STATUS.md#eno-016).

<a id="eno-017"></a>

## ENO-017: Submodules

For a representation-finite algebra A and a given finite module M, can the AR quiver determine Sub M, the submodules of finite direct sums of M?

Source: [webpage, Combinatorics of Auslander–Reiten quivers](https://haruhisa-enomoto.github.io/questions/#combinatorics-of-auslander-reiten-quivers); attachment Q17, TeX lines 1163–1184. [Current answer](STATUS.md#eno-017).

<a id="eno-018"></a>

## ENO-018: Approximation kernels

For a representation-finite algebra A, can the AR quiver determine the kernel of a minimal right add M-approximation of an indecomposable X? The unrestricted counterexample applies to minimal right approximations but is representation-infinite. Minimality fixes the ambiguity from adding zero source summands.

Source: [webpage, Combinatorics of Auslander–Reiten quivers](https://haruhisa-enomoto.github.io/questions/#combinatorics-of-auslander-reiten-quivers); attachment Q18, TeX lines 1185–1206. [Current answer](STATUS.md#eno-018).

<a id="eno-019"></a>

## ENO-019: Realizing finite lattices

Which finite lattices occur as tors A for a τ-tilting finite Artin algebra A?

Source: [webpage, Torsion classes](https://haruhisa-enomoto.github.io/questions/#torsion-classes); attachment Q19, TeX lines 1207–1220. [Current answer](STATUS.md#eno-019).

<a id="eno-020"></a>

## ENO-020: Two proposed necessary conditions

Does congruence-uniformity together with regularity of the undirected Hasse graph characterize finite torsion lattices? Does semidistributivity together with that regularity suffice?

Source: [webpage, Torsion classes](https://haruhisa-enomoto.github.io/questions/#torsion-classes); attachment Q20, TeX lines 1221–1294. [Current answer](STATUS.md#eno-020).

<a id="eno-021"></a>

## ENO-021: Join-irreducibles and infinite bricks

Can join-irreducible torsion classes that need not be completely join-irreducible be described using appropriate infinitely generated bricks, perhaps pure-injective ones?

Source: [webpage, Torsion classes](https://haruhisa-enomoto.github.io/questions/#torsion-classes); attachment Q21, TeX lines 1295–1309. [Current answer](STATUS.md#eno-021).

<a id="eno-022"></a>

## ENO-022: Exact categories

Is there an analogue of τ-tilting theory classifying torsion classes of exact categories through projective objects?

Source: [webpage, Torsion classes](https://haruhisa-enomoto.github.io/questions/#torsion-classes); attachment Q22, TeX lines 1310–1323. [Current answer](STATUS.md#eno-022).

<a id="eno-023"></a>

## ENO-023: Recognizing functorial finiteness

Can functorially finite torsion classes be recognized from the abstract unlabelled poset tors A?

Source: [webpage, Torsion classes](https://haruhisa-enomoto.github.io/questions/#torsion-classes); attachment Q23, TeX lines 1324–1337. [Current answer](STATUS.md#eno-023).

<a id="eno-024"></a>

## ENO-024: Recognizing faithfulness

Can faithful torsion classes be recognized from the abstract unlabelled poset tors A?

Source: [webpage, Torsion classes](https://haruhisa-enomoto.github.io/questions/#torsion-classes); attachment Q24, TeX lines 1338–1407. [Current answer](STATUS.md#eno-024).

<a id="eno-025"></a>

## ENO-025: Recognizing faithful functorially finite classes

Can faithful functorially finite torsion classes be recognized from the abstract unlabelled poset tors A?

Source: [webpage, Torsion classes](https://haruhisa-enomoto.github.io/questions/#torsion-classes); attachment Q25, TeX lines 1408–1429. [Current answer](STATUS.md#eno-025).

<a id="eno-026"></a>

## ENO-026: The tilting complex

Does the abstract poset tors A determine the simplicial complex of classical tilting modules? The imported formulation takes faces to be basic partial tilting modules of projective dimension at most one.

Source: [webpage, Torsion classes](https://haruhisa-enomoto.github.io/questions/#torsion-classes); attachment Q26, TeX lines 1430–1480. [Current answer](STATUS.md#eno-026).

<a id="eno-027"></a>

## ENO-027: Hearts of intervals

Can one characterize subcategories C=T∩U^⊥₀ for torsion intervals U⊆T categorically, without supplying unknown endpoints U,T?

Source: [webpage, Torsion classes](https://haruhisa-enomoto.github.io/questions/#torsion-classes); attachment Q27, TeX lines 1481–1582. [Current answer](STATUS.md#eno-027).

<a id="eno-028"></a>

## ENO-028: Regularity in length categories

If an essentially small abelian length category has finitely many torsion classes, is its undirected torsion Hasse graph regular?

Source: [webpage, Torsion classes](https://haruhisa-enomoto.github.io/questions/#torsion-classes); attachment Q28, TeX lines 1583–1609. [Current answer](STATUS.md#eno-028).

<a id="eno-029"></a>

## ENO-029: Beyond module categories

Which results about torsion classes over Artin algebras extend to arbitrary abelian length categories?

Source: [webpage, Torsion classes](https://haruhisa-enomoto.github.io/questions/#torsion-classes); attachment Q29, TeX lines 1610–1623. [Current answer](STATUS.md#eno-029).

<a id="eno-030"></a>

## ENO-030: Finite length over non-artinian rings

What is the structure of torsion classes of finite-length modules over non-Artinian rings, for example commutative Cohen–Macaulay rings?

Source: [webpage, Torsion classes](https://haruhisa-enomoto.github.io/questions/#torsion-classes); attachment Q30, TeX lines 1624–1639. [Current answer](STATUS.md#eno-030).

<a id="eno-031"></a>

## ENO-031: Infinitely many projectives

Can mod A contain a wide subcategory with enough projectives and infinitely many nonisomorphic indecomposable internal projectives?

Source: [webpage, Wide subcategories](https://haruhisa-enomoto.github.io/questions/#wide-subcategories); attachment Q31, TeX lines 1640–1753. [Current answer](STATUS.md#eno-031).

<a id="eno-032"></a>

## ENO-032: A bound on semibricks

Does a common finite bound on the cardinalities of semibricks force τ-tilting finiteness?

Source: [webpage, Wide subcategories](https://haruhisa-enomoto.github.io/questions/#wide-subcategories); attachment Q32, TeX lines 1754–1767. [Current answer](STATUS.md#eno-032).

<a id="eno-033"></a>

## ENO-033: The strong Sperner property

For a τ-tilting finite algebra A, is wide A strongly Sperner (with the rank properties of a Peck poset)?

Source: [webpage, Wide subcategories](https://haruhisa-enomoto.github.io/questions/#wide-subcategories); attachment Q33, TeX lines 1768–1910. [Current answer](STATUS.md#eno-033).

<a id="eno-034"></a>

## ENO-034: Symmetric Boolean decompositions

For a τ-tilting finite algebra A, does wide A admit a symmetric Boolean decomposition?

Source: [webpage, Wide subcategories](https://haruhisa-enomoto.github.io/questions/#wide-subcategories); attachment Q34, TeX lines 1911–2099. [Current answer](STATUS.md#eno-034).

<a id="eno-035"></a>

## ENO-035: Other lattice properties

What other order properties do wide-subcategory lattices have, especially in the τ-tilting infinite case?

Source: [webpage, Wide subcategories](https://haruhisa-enomoto.github.io/questions/#wide-subcategories); attachment Q35, TeX lines 2100–2113. [Current answer](STATUS.md#eno-035).

<a id="eno-036"></a>

## ENO-036: Left finite wide subcategories

What order properties hold for the left finite wide subcategories, those whose generated torsion class is functorially finite?

Source: [webpage, Wide subcategories](https://haruhisa-enomoto.github.io/questions/#wide-subcategories); attachment Q36, TeX lines 2114–2127. [Current answer](STATUS.md#eno-036).

<a id="eno-037"></a>

## ENO-037: Realizing the dual lattice

For every Artin algebra A, is there an Artin algebra B with wide A≅(wide B)^op? Here wide denotes all wide subcategories; the existing τ-tilting finite research target is recorded separately.

Source: [webpage, Wide subcategories](https://haruhisa-enomoto.github.io/questions/#wide-subcategories); attachment Q37, TeX lines 2128–2183. [Current answer](STATUS.md#eno-037).

<a id="eno-038"></a>

## ENO-038: Gentle algebras

Is there a combinatorial or surface model for the lattice of all wide subcategories of a gentle algebra?

Source: [webpage, Wide subcategories](https://haruhisa-enomoto.github.io/questions/#wide-subcategories); attachment Q38, TeX lines 2184–2197. [Current answer](STATUS.md#eno-038).

<a id="eno-039"></a>

## ENO-039: The number of outgoing arrows

Can one characterize the number of outgoing Hasse arrows at an ICE-closed subcategory, with arrows oriented from larger to smaller subcategories?

Source: [webpage, ICE-closed subcategories](https://haruhisa-enomoto.github.io/questions/#ice-closed-subcategories); attachment Q39, TeX lines 2198–2331. [Current answer](STATUS.md#eno-039).

<a id="eno-040"></a>

## ENO-040: Cover relations

Can one characterize the minimal strict inclusions between ICE-closed subcategories?

Source: [webpage, ICE-closed subcategories](https://haruhisa-enomoto.github.io/questions/#ice-closed-subcategories); attachment Q40, TeX lines 2332–2502. [Current answer](STATUS.md#eno-040).

<a id="eno-041"></a>

## ENO-041: Arrows and Ext-projectives

For which classes of algebras does every ICE-closed subcategory have as many outgoing arrows as indecomposable Ext-projectives?

Source: [webpage, ICE-closed subcategories](https://haruhisa-enomoto.github.io/questions/#ice-closed-subcategories); attachment Q41, TeX lines 2503–2517. [Current answer](STATUS.md#eno-041).

<a id="eno-042"></a>

## ENO-042: Dynkin preprojective algebras

How many ICE-closed subcategories does each ordinary Dynkin preprojective algebra have? The imported theorem works over algebraically closed fields in types A,D,E.

Source: [webpage, ICE-closed subcategories](https://haruhisa-enomoto.github.io/questions/#ice-closed-subcategories); attachment Q42, TeX lines 2518–2587. [Current answer](STATUS.md#eno-042).

<a id="eno-043"></a>

## ENO-043: A Lie-theoretic interpretation

Is there a Lie-theoretic interpretation of the ICE-closed subcategories of ordinary Dynkin preprojective algebras?

Source: [webpage, ICE-closed subcategories](https://haruhisa-enomoto.github.io/questions/#ice-closed-subcategories); attachment Q43, TeX lines 2588–2661. [Current answer](STATUS.md#eno-043).

<a id="eno-044"></a>

## ENO-044: Infinitely many Ext-projectives

Can an extension- and summand-closed subcategory have enough Ext-projectives and infinitely many nonisomorphic indecomposable Ext-projectives?

Source: [webpage, Extension-closed subcategories](https://haruhisa-enomoto.github.io/questions/#extension-closed-subcategories); attachment Q44, TeX lines 2662–2684. [Current answer](STATUS.md#eno-044).

<a id="eno-045"></a>

## ENO-045: Finiteness of Ext-projectives

Does every functorially finite extension- and summand-closed subcategory of mod A have only finitely many indecomposable Ext-projectives?

Source: [webpage, Extension-closed subcategories](https://haruhisa-enomoto.github.io/questions/#extension-closed-subcategories); attachment Q45, TeX lines 2685–2802. [Current answer](STATUS.md#eno-045).

<a id="eno-046"></a>

## ENO-046: Finiteness of Ext-injectives

Does every functorially finite extension- and summand-closed subcategory of mod A have only finitely many indecomposable Ext-injectives?

Source: [webpage, Extension-closed subcategories](https://haruhisa-enomoto.github.io/questions/#extension-closed-subcategories); attachment Q46, TeX lines 2803–2882. [Current answer](STATUS.md#eno-046).

<a id="eno-047"></a>

## ENO-047: Equality of the two numbers

In such a functorially finite extension- and summand-closed subcategory, do the numbers of indecomposable Ext-projectives and Ext-injectives coincide?

Source: [webpage, Extension-closed subcategories](https://haruhisa-enomoto.github.io/questions/#extension-closed-subcategories); attachment Q47, TeX lines 2883–2897. [Current answer](STATUS.md#eno-047).

<a id="eno-048"></a>

## ENO-048: Further classifications

Which additional classes of subcategories of module categories admit useful classifications?

Source: [webpage, Extension-closed subcategories](https://haruhisa-enomoto.github.io/questions/#extension-closed-subcategories); attachment Q48, TeX lines 2898–2911. [Current answer](STATUS.md#eno-048).

<a id="eno-049"></a>

## ENO-049: Images and extensions

Can one classify image- and extension-closed subcategories over nonhereditary algebras?

Source: [webpage, Extension-closed subcategories](https://haruhisa-enomoto.github.io/questions/#extension-closed-subcategories); attachment Q49, TeX lines 2912–2925. [Current answer](STATUS.md#eno-049).

<a id="eno-050"></a>

## ENO-050: Classifying higher exact structures

Can all n-exact structures on a given additive category be classified, for every n≥1?

Source: [webpage, Higher homological algebra](https://haruhisa-enomoto.github.io/questions/#higher-homological-algebra); attachment Q50, TeX lines 2926–3031. [Current answer](STATUS.md#eno-050).

<a id="eno-051"></a>

## ENO-051: A maximum exact structure

Does every additive category admit a greatest n-exact structure for every n≥1?

Source: [webpage, Higher homological algebra](https://haruhisa-enomoto.github.io/questions/#higher-homological-algebra); attachment Q51, TeX lines 3032–3233. [Current answer](STATUS.md#eno-051).

<a id="eno-052"></a>

## ENO-052: Torsion classes in Dynkin type

Can one compute the Grothendieck monoid of every torsion class over a Dynkin path algebra?

Source: [webpage, Grothendieck monoid](https://haruhisa-enomoto.github.io/questions/#grothendieck-monoid); attachment Q52, TeX lines 3234–3259. [Current answer](STATUS.md#eno-052).

<a id="eno-053"></a>

## ENO-053: Torsion-free classes in Dynkin type

Can one compute the Grothendieck monoid of every torsion-free class over a Dynkin path algebra?

Source: [webpage, Grothendieck monoid](https://haruhisa-enomoto.github.io/questions/#grothendieck-monoid); attachment Q53, TeX lines 3260–3383. [Current answer](STATUS.md#eno-053).

<a id="eno-054"></a>

## ENO-054: Reducedness

Are the Grothendieck monoids in ENO-052–053 reduced, meaning that their only additive unit is zero?

Source: [webpage, Grothendieck monoid](https://haruhisa-enomoto.github.io/questions/#grothendieck-monoid); attachment Q54, TeX lines 3384–3412. [Current answer](STATUS.md#eno-054).

<a id="eno-055"></a>

## ENO-055: Extriangulated computations

How can Grothendieck monoids of extriangulated categories be computed, especially for extension-closed subcategories of triangulated categories?

Source: [webpage, Grothendieck monoid](https://haruhisa-enomoto.github.io/questions/#grothendieck-monoid); attachment Q55, TeX lines 3413–3426. [Current answer](STATUS.md#eno-055).

<a id="eno-056"></a>

## ENO-056: Invertible classes

Which objects of an extriangulated category represent invertible elements of its Grothendieck monoid?

Source: [webpage, Grothendieck monoid](https://haruhisa-enomoto.github.io/questions/#grothendieck-monoid); attachment Q56, TeX lines 3427–3461. [Current answer](STATUS.md#eno-056).

<a id="eno-057"></a>

## ENO-057: Realizing the group and reduced parts

Can the quotient of an extriangulated category’s Grothendieck monoid by its group of units be realized categorically by localization or a decomposition into exact and triangulated parts?

Source: [webpage, Grothendieck monoid](https://haruhisa-enomoto.github.io/questions/#grothendieck-monoid); attachment Q57, TeX lines 3462–3476. [Current answer](STATUS.md#eno-057).
