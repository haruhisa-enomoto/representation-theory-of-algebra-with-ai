# The two coefficient actions seen by the canonical scalar tests

Date: 2026-11-18T18:37:11+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Over a field k let a finite-dimensional algebra R act on E. Fix R-submodules P⊆E⊗M and Q⊆E⊗N for finite multiplicity spaces M,N. Put Z=(E⊗N)/Q. A scalar map between configurations acts on their multiplicity spaces and preserves the indicated submodule after tensoring with E. Assume the space of scalar maps between the two fixed tests vanishes. Finite detection means that a nonzero common orthogonal of arbitrary multiplicity gives one of finite multiplicity. These are the [scalar tests for the full conjecture](2026-11-18-122746-two-orthogonal-submodules-of-tensor-powers-test-full-asai.md).

**Theorem.** Finite detection holds if the joint action algebra R/ann(P⊕Z) has finite representation type over k. In particular it holds whenever P and Z are semisimple over k, with arbitrary test multiplicities, coefficient Loewy length and division endomorphism algebras. It also holds when the joint action is geometrically a string or Dynkin or Euclidean hereditary algebra.

There is a separate criterion using R₁=R/ann P and R₂=R/ann Z. Each geometric action algebra may independently be representation-finite, string, or Dynkin or Euclidean hereditary, provided R/(ann P+ann Z) is geometrically representation-finite. In particular two separately geometrically representation-finite actions suffice.

Over each field the full conjecture can moreover be tested using pairs for which the scalar restriction map

    β:Homₖ(M,N) → Hom_R(P,Z),       a ↦ (1_E⊗a)|P mod Q

is an isomorphism. This condition can be imposed on the canonical tests of every failing scalar pair on the same coefficient. For the fixed-field equivalence use the finite extensions of that field in the scalar test. The two source dimensions can still be equalized by direct sums.

## From the coefficient support to a flag

Let B⊆E be the sum of the images of P under all contractions by M*. Let L={e∈E | e⊗N⊆Q}, put T=E/L and let c:B→T be inclusion followed by projection. Both B and L are R-submodules. The algebra on B is R₁ because P⊆B⊗M and the contractions span B. The algebra on T is R₂ because T embeds into a finite power of Z by evaluating on a basis of N, while T⊗N surjects onto Z. Consequently the action algebra on B⊕T is R₀=R/ann(P⊕Z).

All operators in D=Homₖ(E/B,L), acting on E by quotient and inclusion, preserve P and Q. The sum R′ of the image of R and D is an algebra, since both B and L are invariant and D is closed under products. The [stabilizer enlargement theorem](2026-11-18-123326-the-full-coefficient-stabilizer-in-the-subspace-test.md#following-an-infinite-chain-in-the-larger-heart) says that a failing pair remains a failing pair for R′. All R′-witnesses are R-witnesses. The construction uses the support of P and the common kernel of the evaluations into Z for each individual pair. B and L can have any relative position.

For an R′-invariant K⊆E⊗V let H⊂V be the span of the multiplicity coordinates of its projection to (E/B)⊗V. The rank-one operators in D give

    L⊗H ⊆ K ⊆ (E⊗H)+(B⊗V).

These inclusions hold in arbitrary dimension. Conversely, for any inclusion H↪V the action of D kills the quotient of the upper space by the lower space. Every R₀-submodule of that quotient therefore lifts to an R′-submodule K. Splitting V=H⊕U identifies the quotient with

    (T⊗H) ⊕ (B⊗U).                                                     (1)

No splitting in the coefficient category is required. These formulas extend the [rectangular ideal and flag construction](2026-11-18-154542-removing-a-rectangular-coefficient-ideal-with-a-two-vertex-source.md#a-flag-that-preserves-the-two-hom-tests) to rectangles fixed by the tests themselves. Here the rectangle may have nonzero square.

Write i:P→B⊗M for inclusion and d:T⊗N→Z for the induced quotient. For the submodule K′ of (1), the incoming map test on (x,y):M→H⊕U is

    ((c⊗x)i, (1_B⊗y)i)(P) ⊆ K′.

The outgoing test on (a,b):H⊕U→N requires K′ to lie in the kernel of the sum of d(1_T⊗a) on the first component and d(c⊗b) on the second. Indeed the incoming image already belongs to B⊗V and the outgoing map kills L⊗H modulo Q. The two Hom conditions thus depend only on B,T,c,i,d and the R₀-action.

For clarity one can use an ordinary triangular algebra with upstream path algebra 1→2 and downstream R₀, in left-module notation. Its connecting bimodule on an upstream arrow f:H→V has tensor product

    ((T⊗H) ⊕ (B⊗V)) / im(b⊗h ↦ (c(b)⊗h,−b⊗f(h))).

For an injective f this is exactly the preceding quotient, as seen by splitting f. Give the incoming test the flag 0↪M and the outgoing test N↪N by the identity. Their ordinary attachments are the quotient by P and the quotient d, respectively. All maps in the incoming and outgoing tests automatically respect these two flags. Their cross maps are exactly ker β. Adjoin to the incoming test the triple on k→0 with identity attachment and to the outgoing test the old injective cogenerator on zero upstream spaces. The first additional Hom vanishing imposes injectivity of f, and the second imposes surjectivity of the attachment, also in infinite dimension. The enlarged pair is still cross-orthogonal since its outgoing flag is injective and its incoming attachments are onto. Thus on R′ both existence questions are exactly the ordinary witness questions on this triangular algebra.

If R₀ is representation-finite over k, both diagonals have finite representation type over k. The [native two-ideal theorem](2026-11-18-183517-finite-quotient-halves-over-the-original-field.md) proves Asai on the triangular algebra. Semisimplicity of P and Z over k kills rad R on both, so R₀ is then a quotient of the semisimple k-algebra R/rad R. The argument includes inseparable simples. When R₀ is geometrically string or tame hereditary the [triangular finite-half criterion](../CLAIMS.md#47-representation-dimension-at-most-three-and-two-representation-finite-quotients-imply-asai) gives the same conclusion. These arguments rule out every hypothetical original failure by its transfer to R′.

## Separate action algebras

Work geometrically and put Δ=R/(ann P+ann Z). A submodule K′ in (1) has projections X⊂T⊗H and Y⊂B⊗U. The induced quotients of X and Y by their intersections with K′ are canonically isomorphic: the two coordinates of each element of K′ identify their cosets. Calling the common quotient C, it is a Δ-module since both annihilators act trivially there. Conversely choose embeddings of X and Y into their prescribed modules and two quotient maps X→C←Y. The image of their fibre product is a submodule K′, and this recovers every K′. The embeddings and quotient maps are independent choices once the three modules are in frames.

Under geometric representation finiteness of Δ, spread a complete indecomposable list for C and its fixed inflations at both ends over one arithmetic localization. Such a list remains complete, for example by spreading its Auslander generator and its endomorphism algebra of global dimension at most two in the [finite-type chart argument](2026-11-18-113315-asai-in-representation-dimension-three-and-for-two-finite-quotients.md#spreading-a-generator-cogenerator). Keep the finitely many ranks defining the action quotients, B,T,c and the fixed attachments. Choose the multiplicities of the list forming C and use that same fixed sum at both ends.

On the R₂ side use the arithmetic charts of variable modules X with Hom spaces to the fixed list for C and to T. On the R₁ side use the corresponding charts for Y and B. For representation-finite algebras these are finite lists and their Hom matrices. For string algebras the charts with fixed modules give Hom bundles in all multiplicities; the Dynkin and Euclidean charts have the same property. [String words, band parameters and fixed modules](2026-11-18-132154-string-module-diagrams-and-triangular-bimodules-of-dimension-three.md) [Dynkin and Euclidean Hom charts](2026-11-18-120500-diagrams-of-tame-hereditary-modules-and-tensor-products.md)

The product over the base of the two open-over-base charts permits all four maps in the fibre-product construction by independent Hom bundles. Injectivity and surjectivity are open. The fibre product is a subbundle, since the difference of the two quotient maps is surjective, and its embedding into (1) has constant rank. Taking its inverse image gives K in local frames. These families cover every geometric submodule for R′ on one arithmetic localization, in arbitrary multiplicities. The two Hom vanishings are open there. A failure would give a finite witness on each good closed fibre and none on the geometric generic fibre, contradicting the open chart through a closed-fibre witness. [Finite-fibre argument](2026-11-18-113109-specializing-three-layer-algebras-by-their-quadratic-relations.md#a-specialization-criterion) Finite scalar descent gives the original-field assertion. If either of the two geometric action algebras is representation-finite, its quotient Δ has this property automatically.

## Every old cross map has a unique scalar lift on the canonical pair

Assume the scalar tests on a fixed coefficient have an arbitrary witness and no finite one. In the one-point extension use the corresponding bicompact pair. Every torsion module is source-generated and all old modules are torsion-free. Choose the sum of the lower canonical labels as incoming test, and the sum of the positive-source upper canonical labels as outgoing test. Each positive-source upper label is source-generated: its source-generated submodule is nonzero and the quotient is old, whereas every proper quotient of a relative torsion-free simple is torsion. Old upper labels receive no map from a source-generated module. The canonical sums generate the same torsion and torsion-free classes. Orthogonality to those finite classes uses only finite filtrations by quotients or submodules of their generators, also when the prospective witness is infinite. This gives the same two witness vanishings on source-generated modules. [Source generation and upper sections](2026-11-18-123026-sections-of-subspace-tests-and-multiplicity-one.md#relative-simples-and-ordinary-sections)

Write the new tests as A(M,P) and A(N,Q) for their source space and attachment kernel. The two labels, with the upper one shifted by one, are different simple objects in the tilted heart. Thus both ordinary Hom and ordinary Ext¹ from every incoming to every outgoing summand vanish. For the source projective Pₒ there is an ordinary exact sequence

    0 → (0,P) → Pₒ⊗M → A(M,P) → 0.

Applying Hom(−,A(N,Q)) identifies the map from Homₖ(M,N) to Hom_R(P,Z) with β, its kernel with the ordinary cross Hom, and its cokernel with the ordinary cross Ext¹. This proves the isomorphism. Passing to the simultaneous stabilizer preserves it, since β still takes values in the smaller intertwiner space. Taking copies on either side makes β a direct sum of copies of the original isomorphism. Conversely a pair with β an isomorphism meets the cross-orthogonality hypothesis of the scalar criterion. A failure there gives an ordinary failure as before.

For f∈M* let γ_f:P→B be its coefficient contraction, and for g∈N let η_g:T→Z be evaluation of d on g. Then β(g⊗f)=η_g c γ_f. Every R-map P→Z factors through a sum of at most min(dim M,dim N) copies of im c, by decomposing its unique scalar lift into rank-one maps. If im c is geometrically semisimple, all such maps have semisimple image. For split geometric simples S the identity then gives

    (dim M)(dim N) = Σ_S dim Hom_R(P,S) dim Hom_R(S,Z).

Indeed all maps factor uniquely from the semisimple top of P into the semisimple socle of Z after fixing those two subquotients. If im c is a single split simple S and m=dim M,n=dim N are positive, Hom_R(P,S) has dimension m and Hom_R(S,Z) has dimension n. The contractions followed by B→S form an m-dimensional subspace, since a kernel would give a nonzero rank-one cross map. The evaluations restricted to S form an n-dimensional subspace by the same argument. Their product already accounts for the entire displayed sum. These restrictions concern the actual canonical tests on an unrestricted coefficient.

## Canonical implications

The faithful joint action on the incoming kernel and outgoing old module suffices for an ordinary two-source test in every failing scalar pair. Native representation finiteness of that action gives finite detection, including all semisimple pairs of these old modules. On the canonical pair all old cross maps factor uniquely as scalar restrictions, a stronger condition available in the full every-field test.
