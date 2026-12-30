# Independent counts of projectives and injectives in a connected exact category

Date: 2026-12-05T16:22:00+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

Over ℚ and over ℂ there is one connected three-simple algebra of global dimension two with the following property. For any two finite or countably infinite cardinals a,b, it has a connected, full, extension- and summand-closed subcategory with enough relative projectives and relative injectives, in which their numbers of indecomposable types are **96+a and 96+b**, respectively. They have no nonzero common object. Thus finite counts differing by only one, either count infinite, and both infinite all occur in the same ambient algebra.

## The common source of the additional types

Use the [48-projective construction](2026-12-05-145423-one-auslander-reiten-witness-gives-infinitely-many-relative-injectives.md). Its one split algebra B is a tensor product of a six-simple Auslander–Reiten example and the eight-simple centered-interval algebra. For each subset S of the natural numbers it has a resolving subcategory E_S in finite left B-modules. Its 48 indecomposable projective types are the summands of the regular module J=B. They are also relatively injective. There are precisely |S| further indecomposable relative injectives and enough of both kinds. The empty choice gives the category of projectives. The opposite of E_T is realized as the vector-space duals D E_T in finite left Bᵒᵖ-modules. It has 48+|T| projective types and 48 injective types. J′=D B is relatively projective there, and its additive closure consists of all the relative injectives.

## Two arrows through the regular modules

Between B and Bᵒᵖ put a single triangular block with bimodule J′⊗ₖk²⊗ₖD J. It induces the functor F from B-modules to Bᵒᵖ-modules given, on the subcategories in question, by

    F X = J′ ⊗ₖ k² ⊗ₖ D Hom_B(X,J).
    G Y = J  ⊗ₖ D(k²) ⊗ₖ Hom_(Bᵒᵖ)(J′,Y).

The equality D J⊗_B X = D Hom_B(X,J) follows from tensor–Hom duality for finite modules. The second functor G is right adjoint to F, including on the ambient module categories. Both restrict to the subcategories and preserve their conflations, because J is relatively injective and J′ relatively projective. The triangular algebra Λ is independent of S and T. Use precisely the diagrams (X,Y,f:F X→Y) with X in E_S and Y in D E_T. Exact sequences are pointwise. The restrictions on the endpoints give a full, extension- and summand-closed subcategory of mod Λ.

Projectivity and injectivity are visible at the two endpoints. For a relative projective P in E_S and P′ in D E_T, the projective diagrams are

    (P,FP,id),   (0,P′).

For relative injectives I and I′, the injective diagrams are

    (I,0),       (GI′,I′,ε),

where ε:FGI′→I′ is the counit. Each type has the endomorphism ring of its displayed input. Hom out of the two projective diagrams, or into the two injective diagrams, just evaluates at the corresponding endpoint and applies the old Hom. To obtain an admissible surjection to (X,Y,f), combine admissible surjections P→X and P′→Y into the map (P,FP⊕P′)→(X,Y) with second component (f F(P→X),P′→Y). Its kernel at the second endpoint is an extension of FP by the old kernel at Y. The adjoint description of the diagrams and the dual argument give admissible embeddings. Splitting a surjection onto a relative projective, or an embedding of a relative injective, proves the lists exhaustive.

Every nonzero indecomposable P in the first list has a nonzero map P→J, so FP contains at least two copies of J′. Every indecomposable I′ in the last list receives a nonzero map from J′, so GI′ contains at least two copies of J. Hence the mixed diagrams cannot coincide: the second entry of a mixed projective is decomposable and the second entry of a mixed injective is indecomposable. The nonzero entries exclude the other possible coincidences. Counting gives 96+|T| projectives and 96+|S| injectives.

The category is connected in the ordinary sense that its indecomposables form a connected graph when a nonzero map in either direction gives an edge. For every first-end P, every indecomposable summand J′ⱼ of J′ maps nontrivially from (0,J′ⱼ) to (P,FP). Every other second-end projective P′ maps to some J′ⱼ, since add J′ gives enough injectives there. Thus the listed projectives all belong to a single component. Every nonzero indecomposable receives a nonzero map from one of them, by its admissible projective surjection. This establishes connectedness also when both input categories are as small as possible.

## One three-simple ambient algebra

Use the [three-vertex multiplication-table algebra](2026-12-05-134519-a-finite-chain-of-multiplication-tables-preserves-truncated-extensions.md) of Λ. Its diagrams whose two unit maps are invertible identify with ordinary Λ-modules, preserve all short exact sequences and are closed under extensions and summands. Hence all the subcategories just described have the claimed properties inside this one connected finite-dimensional algebra of global dimension exactly two. Writing d=dim B, the two diagonal blocks and the single crossing give dim Λ=2d+2d².

There is also a numerical alternative obtained in exactly the same way. Use the [12-simple algebra of dimension 692](2026-12-05-095147-rational-paths-and-unbounded-common-vector-multiplicities-in-dimension-692.md) in the tensor product with the six-simple seed of dimension 520. Here B has 72 simple types and dimension 359,840. The resulting fixed three-simple ambient algebra has dimension **776,911,112,643** and global dimension **two**. All pairs **(144+a,144+b)** occur there with the same connectedness and disjointness. For the initial question about a finite unequal pair alone, the [six and seven example](2026-12-05-141905-relative-projectives-inside-the-injectives-and-the-auslander-reiten-condition.md) uses ambient dimension 1,563.

