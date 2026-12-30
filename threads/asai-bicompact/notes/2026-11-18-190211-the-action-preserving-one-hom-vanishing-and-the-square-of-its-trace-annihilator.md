# The action preserving one Hom vanishing and the square of its trace annihilator

Date: 2026-11-18T19:02:11+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Let R⊆Endₖ(E) be a finite-dimensional unital action and let P⊆E⊗M, Q⊆E⊗N be cross-orthogonal scalar tests with M,N nonzero. A witness in multiplicity V is an R-invariant K⊆E⊗V receiving no scalar map from (M,P) and having none to (N,Q). Neither V nor K needs to be finite-dimensional.

**Theorem.** The two tests admit a finite sequence of action enlargements on the original E which preserves actual witness existence in each finite and arbitrary multiplicity over k. Each larger action on one side is the full algebra preserving every configuration orthogonal on that side, and equals the stabilizer of one explicitly constructed finite subspace in a power of E of multiplicity at most dim E. Only finite linear Hom and kernel calculations on a Kronecker quiver are needed to determine it.

At termination write D for the trace annihilator of the resulting action R in Endₖ(E), U for the span in E* of the row spaces of its operators, and W for the span in E of their images. Unless there is a finite witness of multiplicity at most min(dim U,dim W), one must have

    spanₖ{xy : x,y∈D} = W⊗U   inside Endₖ(E).                            (1)

If the action is proper and local and dim E>1, then W=E and U=E*. Thus the trace annihilator of a stabilized local action in any failure must have products spanning the entire endomorphism space, in every characteristic.

## All configurations orthogonal to the outgoing test

Fix a basis of E and use the Kronecker quiver with dim E arrows from a leaf to a center. For a subspace K⊂E⊗V form the representation with leaf K, center V and arrows the coefficient projections. Its maps to the representation G=(Q,N) are exactly the outgoing scalars: the leaf map is forced by the central map and the inclusion of Q. In this proof ordered pairs in quiver notation place the leaf first.

Use the nondegenerate trace pairing on Endₖ(E)=E⊗E* and put D=R^⊥. Take the fixed quiver module F=(D,E*) with the coefficient projections. A map from (K,V) to F is specified by a central linear map V→E*, whose associated functional ℓ on E⊗V kills RK. Indeed the leaf condition tested against r∈R is precisely ℓ((r⊗1)z)=0 for z∈K. This works for the full algebraic dual in arbitrary dimension.

Starting at F, replace the current finite subrepresentation by the intersection of the kernels of all its maps to G. Stop when the subrepresentation is unchanged, and call the result F₀. Then Hom(F₀,G)=0, and all maps from any Y with Hom(Y,G)=0 into F factor through F₀: apply the defining intersection successively. Each proper step decreases the total dimension and can use a basis of a finite-dimensional Hom space. Write D₀ for the leaf of F₀ and U₀ for its center, with D₀⊂E⊗U₀.

We claim that R₊=D₀^⊥ in the trace pairing consists exactly of the operators preserving every outgoing-orthogonal R-submodule K in every E⊗V. For any such K, every functional ℓ killing K defines a map (K,V)→F since RK=K. The preceding factorization puts the image of its leaf map in D₀. Pairing with a∈D₀^⊥ shows ℓ((a⊗1)K)=0 for every such ℓ, and hence aK⊆K. Conversely let K₀=R D₀⊂E⊗U₀. It has zero outgoing Hom because Hom(F₀,G)=0 and it contains the leaf D₀. The evaluation functional on E⊗U₀ furnished by U₀↪E* vanishes on K₀ by the trace pairing against R. If a is not perpendicular to D₀, this functional is nonzero on aD₀. Thus a fails to preserve K₀. This proves both the universal description and the finite stabilizer formula, also when U₀=0. In particular R₊ is an algebra containing R.

The original P is itself outgoing-orthogonal and is therefore R₊-invariant. Replace Q by its largest R₊-submodule Q′={z∈Q:R₊z⊆Q}. On any R₊-invariant K the outgoing scalar space is unchanged: the image under a scalar map is R₊-invariant, so containment in Q is equivalent to containment in Q′. Every original witness is R₊-invariant, and every witness for the replacement works for the original tests. Cross-orthogonality holds for P,Q′.

There is a transpose construction using the two reversed tests with annihilator subspaces on E*. Apply the outgoing calculation there and transpose its action back to get R₋. It preserves every original incoming-orthogonal K and the original Q. Indeed outgoing maps from the annihilator configuration on V* to the reversed outgoing test are the original incoming maps after passage to V**. Vanishing is preserved because the incoming differential on V** is the double dual of the one on V, with finite-dimensional fixed spaces. Invariance of the annihilator gives invariance of K by evaluating back on V. [Duality of scalar tests in arbitrary multiplicities](2026-11-18-123026-sections-of-subspace-tests-and-multiplicity-one.md#duality-for-witnesses-of-arbitrary-dimension) The converse universal description follows already from the finite stabilizer witness above by transposition and annihilators. On enlarging to R₋ replace P by R₋P. This preserves incoming scalar maps on all R₋-invariant K, and preserves all witness multiplicities and cross-orthogonality. Repeat either operation whenever it strictly enlarges the action. There are at most (dim E)²−dim R strict enlargements; when an action stays the same both its fixed tests are already invariant.

## The finite witness supplied by a missing product

At simultaneous termination the outgoing calculation has D₀=D. Its center is precisely the span U of the coefficient projections of D into E*: it contains that span, and a nonzero complementary central summand would give a map to G with central space N≠0. The configuration (U,D), now written with multiplicity first, is thus outgoing-orthogonal. The trace annihilator D is stable under left and right multiplication by R, so it is an actual invariant subspace.

The transpose gives an incoming-orthogonal configuration of multiplicity W*, where W=Σ_(x∈D)x(E). Its subspace is R|_W={r|_W:r∈R}⊂E⊗W*. To see the identifications, the trace annihilator for the transposed action consists of the transposes of the elements of D, and its coefficient projections span W. The annihilator of its leaf in E⊗W* is the restriction to W of the annihilator in E⊗E*. The latter is R by the evaluation pairing with E*⊗E and the trace identity. Thus the two finite configurations are

    (U,D)   with zero outgoing Hom,       (W*,R|_W)   with zero incoming Hom.

For a scalar map between them of positive rank, write H for its image in W*. The configuration of its ordinary image is (H,(E⊗H)∩(R|_W)). It is a quotient of the first module, preserving outgoing vanishing, and a submodule of the second, preserving incoming vanishing. Its multiplicity is the rank of the scalar map.

Every element of the product span D² belongs to W⊗U, since each product has image in W and rows in U. If this inclusion is strict, choose a∈Endₖ(E) perpendicular to D² but not to W⊗U. By cyclicity of the trace, orthogonality to all products of D says Da⊂D^⊥=R. The nonzero scalar map U→W* given by λ↦(λa)|_W therefore sends D into R|_W. Its rank is at most min(dim U,dim W). The ordinary image is the promised finite witness, and the preceding enlargements return that same witness to the starting pair. This proves (1).

For the local assertion, a nonzero vector v killed by the row space U would give v⊗E*⊂R, by trace pairing with D. A nonzero functional vanishing on W similarly gives E⊗λ⊂R. Each inclusion supplies a rank-one idempotent by choosing a complementary vector or functional evaluating to one. For dim E>1 this is a nontrivial idempotent in the local algebra, an impossibility. Thus U=E* and W=E. More generally, in a basic geometric action the space of all v with v⊗E*⊂R is itself either zero or a simple R-module of dimension one: on that invariant space these rank-one maps span its full matrix algebra. The same holds for the transposed action. Consequently in a minimum-dimensional geometric failure the two spaces in (1) each have codimension at most one, by the [basic common-support reduction](2026-11-18-185802-only-simple-types-common-to-the-incoming-top-and-outgoing-socle-are-needed.md#consequences-on-the-shared-coefficient).
