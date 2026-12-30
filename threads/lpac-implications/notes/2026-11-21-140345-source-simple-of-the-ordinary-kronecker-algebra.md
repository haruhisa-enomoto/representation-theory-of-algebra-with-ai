# Right approximations of the Kronecker source simple

Date: 2026-11-21T14:03:45+09:00
Agent: Codex
Status: proved/agent for the results below. The independence question for one fixed epimorphism onto the source simple remains open in this investigation.

Let K = k(1 ⇉ 2) over a field and S = (k,0). For f:U → S let C(f) consist of all X such that Hom(X,f) is bijective.

## Pure-injective kernels

**Proposition (ZFC).** For any ring, any test f:U → S with S injective and ker f pure-injective has a coreflective coorthogonality class C(f) in all modules. In particular every module has a right C(f)-approximation with unique factorization. This applies to the Kronecker source simple, since Hom(X,S) is the vector-space dual of X at vertex 1 and is exact.

Indeed let Y ⊆ X be pure with X in C(f). Every map Y → S extends to X by injectivity, then lifts to U since X passes the test. Its restriction gives the required lift on Y. For uniqueness, any map Y → ker f extends to X by pure-injectivity and all maps X → ker f vanish. Thus Y passes. The class is closed under colimits since a represented contravariant Hom takes colimits to limits. For any infinite μ at least the cardinality of the ring, each module is a μ⁺-directed union of its pure submodules of size ≤ μ, obtained by adjoining solutions of finite linear equations. For an object in C(f) all these submodules belong to C(f) and are μ⁺-presentable, by their size and ambient colimit closure. Therefore C(f) is locally presentable and its colimit-preserving inclusion has a right adjoint.

There are natural infinite-dimensional tests beyond the finite-dimensional case. Let E have countable basis e₀,e₁,… and let t be the backward shift on E killing e₀. Let U=(E,E;1,t) be the Prüfer representation and take f given by the zeroth coordinate at vertex 1. Then f itself is the C(f)-coreflection of S. Indeed an endomorphism of U is a power series in t: its value on eₙ is a₀eₙ + ⋯ + aₙe₀, as follows successively from commuting with t. Postcomposition with f reads off the arbitrary sequence (aₙ), hence End(U) → E* is bijective. Thus U belongs to C(f), and the universal property at S is its defining test. This example uses an indecomposable with nonscalar endomorphisms.

## Colimit-closed subcategories at the same simple

**Theorem.** With the usual class conventions, each of the following assertions over any fixed k is equivalent to full Vopěnka's principle (VP).

1. Every full isomorphism-closed subcategory of Mod K closed under small colimits admits a right approximation of S.
2. The same assertion restricted to full semisimple abelian subcategories closed under small colimits, ambient kernels and summands.

Under VP, each colimit-closed full subcategory is coreflective by LPAC Theorem 6.28. Under failure of VP, take the proper-class semibrick of the four-subspace algebra A from [Problem 6](2026-11-21-104931-orthogonal-bricks-and-solution-sets-for-the-four-subspace-quiver.md). Use the fully faithful k-linear functor Mod A → Mod K of Göbel and Simson, Theorem 1.2(a), for one fixed member of their system. Full faithfulness carries the family to pairwise Hom-orthogonal k-bricks in Mod K. At most one isomorphism type in this family has zero source, since the only brick supported at the sink is the sink simple. Omit that type. Every remaining B admits a nonzero map B → S, by taking a nonzero linear functional on its source. [Göbel–Simson](https://doi.org/10.1007/BF02808185)

Let D consist of all set-indexed direct sums of these bricks up to isomorphism. Every map from one brick into such a sum has coordinates only at its own type, all scalar. Evaluating at one nonzero vector shows that only finitely many are nonzero. Thus morphisms between sums are linear maps between multiplicity spaces at each type. Tensoring a multiplicity space with a brick over k preserves kernels and cokernels, and direct sums are exact. This proves the claimed closure and semisimplicity. For any candidate D₀ → S only a set of brick types occurs in D₀. Choose an omitted brick B. Then Hom(B,D₀)=0 while Hom(B,S)≠0. The same argument excludes any set of candidates.

Wilson's model of WVP + ¬VP shows why this construction alone cannot resolve the one-test question. In that model D fails to approximate S, whereas every set-test coorthogonality class is coreflective by [Hirata's WVP theorem](2026-11-21-135213-check-of-hiratas-weak-vopenka-upper-bound.md). Hence D cannot have such a test description there. The Göbel–Simson functor used above controls morphisms between its images. Taking all right approximations in Mod K allows intermediate objects outside those images. In addition an exact fully faithful embedding of the entire three-vertex module category cannot take its marked source simple to S: every brick in the two-vertex subquiver off that source has zero Hom to the marked simple, whereas there is only one Kronecker brick with zero Hom to S. Already the two other vertex simples give a contradiction.

## Canonical implications

For the ordinary Kronecker algebra, right approximation of the source simple by every colimit-closed full subcategory has strength VP. For a coorthogonality test onto this simple any independence witness must have a kernel which is not pure-injective. This leaves a genuine extra condition on the test in Problem 1.
