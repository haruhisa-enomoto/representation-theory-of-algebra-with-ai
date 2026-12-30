# Two bricks detect E-infinitude by pullback of extensions

Date: 2026-11-28T00:09:55+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Let A be a basic finite-dimensional algebra over an algebraically closed field k of any characteristic. Modules are left modules. Write mod for finite-dimensional modules and Mod for all modules. The length of a module in mod A is the sum of the entries of its dimension vector. E-infinitude means that the two-term silting fan misses an integral point. The existence results transport by Morita equivalence.

## Recognition by a pair of modules

**Theorem.** A is E-infinite if and only if there are finite bricks U and Q such that Hom(Q,U)=0, dim Ext¹(Q,U)≥2 and some class ξ in Ext¹(Q,U) induces an injection

    Hom(U,Q) → Ext¹(U,U),       h ↦ h*ξ.

Here h* is pullback of short exact sequences. If ξ is represented by 0→U→B→Q→0 with ξ nonzero, the injection says that every map U→B is a scalar multiple of the inclusion. If Hom(U,Q)=0 the condition is automatic. The reverse Hom space can also be nonzero, as the example below shows.

There is a formulation entirely by composition of maps. Take a noninjective brick U, a brick Q with Hom(Q,U)=0, and C=τ⁻¹U. Write V_Y for Hom(C,Y) modulo maps factoring through projectives. Require dim V_Q≥2 and a hyperplane L⊂V_Q such that for every nonzero h:U→Q there is g:C→U with the class of hg outside L. Indeed Auslander–Reiten duality identifies Ext¹(Y,U) with the dual of V_Y. For ξ corresponding to a functional λ on V_Q, the functional for h*ξ is g↦λ(hg). Taking L=ker λ gives exactly the stated injection. The test quantifies over ordinary h, even those factoring through a projective, so it also forces the projectively factoring ideal from U to Q to be zero. [Chen, the natural Auslander–Reiten pairings](https://arxiv.org/abs/1312.6560v2).

For necessity, use the theorem of Mousavand and Paquette that an E-infinite algebra has infinitely many modules of one dimension vector stable at one integral King weight. Take the least total length d for which such a pair of vector and weight exists. Fix a vector and weight θ realizing d. Every stable B at these data is nonsimple. Choose a nonzero proper submodule U of greatest θ-weight and put Q=B/U. Both pieces are bricks. Indeed, if θ(U)=−δ and ℓ denotes length, U is stable for ℓ(U)θ+δℓ and Q for ℓ(Q)θ−δℓ. Any map Q→U would induce a noninvertible endomorphism of B, so Hom(Q,U)=0. [Mousavand and Paquette](https://arxiv.org/abs/2609.31417v1) and [the maximum-weight submodule theorem](2026-11-27-222404-unique-extensions-at-the-greatest-proper-weight-of-a-stable-brick.md).

Both Hom(U,B) and Hom(B,Q) have dimension one. To see the first assertion, independent maps U→B would give a projective line of injections, each with a stable quotient of vector [Q] at the displayed weight. There are only finitely many such isoclasses by the choice of d. The family gives a morphism from the line to stable moduli, hence is constant on isoclasses. A family of copies of the brick Q over this line has the form Q⊗L for a line bundle L. The relative Hom from Q is a line bundle by the constant rank of the module-map equations, and evaluation is fibrewise an isomorphism. Determinants at the vertices of 0→U⊗O(−1)→B⊗O→Q⊗L→0 give [U]=deg(L)[Q]. The vectors are nonzero with nonnegative entries, so deg(L)>0, whereas θ(U) and θ(Q) have opposite signs. The dual pencil of surjections B→Q proves the second assertion, or one can apply the same argument to its kernels. The injectivity and surjectivity of the respective nonzero maps follow from maximality of θ(U), as in the linked theorem.

Only finitely many pairs of isoclasses (U,Q) occur. There are finitely many submodule vectors, they determine both induced weights, and both lengths are smaller than d. If every such pair had dim Ext¹(Q,U)≤1, each would have at most one nonsplit middle isoclass. Every sequence just obtained is nonsplit because B is a brick. The infinitely many B therefore give a pair with two independent extensions. Any class obtained from this pair and cut has the required pullback injection by the long exact sequence starting with Hom(U,−).

## A fully faithful exact functor

Start with data in the theorem. Choose independent ξ₀,ξ₁ in Ext¹(Q,U), with ξ₀ satisfying the injection. If Hom(U,Q)=0 choose any nonzero ξ₀. For some nonzero p in k[t] the following construction gives a fully faithful k-linear exact functor

    Mod k[t,1/p] → Mod A.

Fix linear extension cocycles for ξ₀,ξ₁. For a vector space V with an operator T on which p(T) is invertible, use the extension X(V,T) of Q⊗V by U⊗V with cocycle ξ₀⊗1+ξ₁⊗T. Concretely, split the underlying vector space of the two endpoint modules, put their actions on the diagonal, and use the indicated cocycle in the upper right block. The cocycle identity makes this an A-action. A map intertwining operators acts on both diagonal pieces by that map. This is a tensor functor given by an A–k[t,1/p] bimodule free of right rank ℓ(U)+ℓ(Q), so it is exact in arbitrary dimensions.

Write Dᵢ(h)=h*ξᵢ. Applying Hom(U,−) to X(V,T) gives the connecting map

    D₀⊗1+D₁⊗T : Hom(U,Q)⊗V → Ext¹(U,U)⊗V.

Choose for p a nonzero full-column minor of D₀+tD₁ which is nonzero at zero, or take p=1 when the source vanishes. The corresponding minor gives a left inverse for the matrix over k[t,1/p]. The displayed connecting map is therefore injective for every V under consideration. It follows that U⊗V is the trace of U in X(V,T), that is, the sum of the images of all maps U→X(V,T). Indeed all such maps land in the indicated submodule and their images span it. The finite-dimensionality of U gives the stated Hom and Ext tensor formulas from a resolution by finite projectives.

Every A-map X(V,T)→X(W,S) now preserves this submodule. Its maps on the endpoints are 1_U⊗a and 1_Q⊗b for some k-linear a,b:V→W because U and Q are bricks. Such endpoint maps lift exactly when pushout of the first extension equals pullback of the second. The equation is

    ξ₀⊗a + ξ₁⊗aT = ξ₀⊗b + ξ₁⊗Sb.

These coefficients can be compared even for infinite V,W. There is a natural isomorphism Ext¹_A(Q⊗V,U⊗W) ≅ Ext¹_A(Q,U)⊗Hom_k(V,W). Tensor a resolution of Q by finite projectives with V over k and apply Hom_A(−,U⊗W). Each resulting term is the corresponding finite-dimensional Hom space tensored with Hom_k(V,W), and the differentials act in the first factor. The analogous degree-zero formula applies to both endpoints. Independence of ξ₀ and ξ₁ gives a=b and aT=Sa. The lift is unique because Hom_A(Q⊗V,U⊗W)=0. This proves full faithfulness.

The one-dimensional modules at distinct scalars outside the zeros of p give equal-vector Hom-orthogonal bricks. The equal-class Hom criterion implies that A is E-infinite, proving sufficiency. In the necessity construction take ξ₀ to be the class of a stable B. Stability is open on the pencil, by incidence of invariant subspaces. Enlarge p to remove the finitely many unstable parameters. This gives a common integral weight for all closed fibres, at the least length d. [The equal-class criterion](../CLAIMS.md#9-equal-class-zero-hom-pairs-give-stable-dependent-semibricks-and-the-three-tier-fixed-algebra-collapse).

The image of k(t) is an infinite-dimensional A-brick with endomorphism field exactly k(t) and endolength d for the pencil at least stable length. Full faithfulness is for all k-linear A-morphisms. It also computes endomorphisms and morphisms between the images of all the finite-length modules k[t]/(t−λ)ⁿ at the retained scalars. In particular their compatible nonsplit self-extensions persist to arbitrary order.

Writing m for the rank of the bimodule, its action gives a unital k-algebra map A→Mat_m(k[t,1/p]). It is a categorical ring epimorphism because restriction on module categories, composed with matrix Morita equivalence, is the fully faithful functor above. Localization to k(t) gives a ring epimorphism A→Mat_m(k(t)) as well. Conversely, the former epimorphism for any m≥1 gives an equal-vector orthogonal pair by restricting two distinct simple fibres. The latter yields a commutative generic brick by restriction of its simple module and hence E-infinitude by Claims 9 and 12. The rational target and the simultaneous integral model refine the simple Artinian and curve-field tests of Claims 10 and 12. The endolength here is the least varying stable length d. Its equality with the least dimension of a family of arbitrary bricks does not follow from this argument.

## Three independent extensions

If the pair in the theorem has dim Ext¹(Q,U)≥3, then A is strictly wild. Choose a third independent class ξ₂. Use the same construction with ξ₀⊗1+ξ₁⊗T₁+ξ₂⊗T₂ for arbitrary pairs of operators. Whenever D₀⊗1+D₁⊗T₁+D₂⊗T₂ is injective, the trace proof applies. Between any two such tuples, all morphisms of the corresponding A-modules are exactly the simultaneous intertwiners. This statement uses no commutation assumption on T₁,T₂.

Choose six distinct λᵢ with D₀+λᵢD₁ injective. Let the associated six eigenspaces of T₁ carry vector spaces V₀,…,V₅. On their direct sum take T₂ to have only the five blocks Vᵢ→V₀, chosen arbitrarily for 1≤i≤5. The connecting map is block triangular with injective diagonal, so the trace condition holds. Intertwiners of T₁ preserve the six spaces, and intertwining T₂ says exactly that the five arrow squares commute. This embeds representations of the five-subspace quiver exactly and fully. For a vector space V with arbitrary endomorphisms X,Y put V₀=V⊕V, take V for each of the other spaces, and map into the first summand, the second summand, the diagonal, and the graphs of X and Y. The first three arrows force the central morphism to be diag(h,h) and the last two force h to commute with the given operators. This is a fully faithful exact functor from modules over k⟨x,y⟩. The composite is given by a bimodule free of finite right rank, as is seen by taking these same block formulas on a free rank-one source over k⟨x,y⟩.

Conversely, a strictly wild algebra has pairs satisfying the pullback condition with arbitrarily large first extension dimension. In k⟨x,y⟩ take two n-dimensional simples with disjoint spectra for x. Each can be made with x diagonal with distinct eigenvalues and y a cyclic permutation of its eigenbasis, so x and y have no proper common nonzero invariant subspace. They have zero Hom in both directions. The extension space has dimension n². Its cocycles are two arbitrary n-by-n matrices, one for each generator. Its coboundaries form the image of one n-by-n matrix space, whose kernel is the zero Hom space. Any k-linear full exact embedding preserves Hom and injects on Ext¹, since a splitting lifts by fullness. Thus the images are a qualifying pair with dim Ext¹ at least n². In particular the two thresholds give a trichotomy for the same family of pairs. All their first extension dimensions are at most one in E-finite type. The maximum is two for E-infinite algebras which are not strictly wild. They are unbounded in strictly wild type.

## A pair with a nonzero map in the other direction

Take the arrow from vertex 1 to vertex 2, with a loop x at 2 and relation x⁴=0. Put L=k[x]/(x⁴), take U=(0,k) and let Q have target L/(x³) and two source basis vectors mapping to 1 and x. A multiplier carrying span(1,x) into itself has no x-term or x²-term, giving End(Q)=k. Hom(Q,U)=0 because the image of the first source vector generates the target as an L-module, while Hom(U,Q)=k is the target socle.

The extension exact sequence for a single arrow into an L-module gives dim Ext¹(Q,U)=2. The cokernel of Hom_L(L/(x³),k)→Hom_k(k²,k) has dimension one, and Ext¹_L(L/(x³),k)=k by the two-periodic resolution. A pencil of middle terms has target L and arrow images 1 and x+λx³. Quotienting by the target socle gives Q. The extension at λ=0 restricts nontrivially to the socle of Q because the inverse image of kx² in L/(x³) is the length-two module (x²) in L. Thus D₀ is an isomorphism and the second class, varying the arrow lift while leaving the target extension fixed, acts by zero on Hom(U,Q). It is nonzero because changing the lift of the second source vector gives the other basis class of the indicated cokernel. Here p=1. A source line generates target dimension at least three, and the full source generates L. Thus every fibre is stable at weight (2,−1). The full-embedding theorem therefore applies even though this algebra has no pair of distinct Hom-orthogonal bricks with two independent extensions in either direction. [Mixed Hom and Ext and the orthogonality obstruction](2026-11-27-151309-orthogonal-extensions-at-a-truncated-polynomial-vertex.md).

## Canonical implications

For comparison, the [large-module analysis of Bongartz's representation embeddings](../../large-indecomposable-modules/notes/2026-09-13-101834-bongartz-embeddings-on-arbitrary-modules.md) controls a nilpotent kernel on Hom spaces under the general hypothesis of representation-infinitude. Here the trace of U makes the functor fully faithful on the modules over an open affine line. In the length-four example, a full exact embedding of the whole two-arrow Kronecker module category would send its two simples to Hom-orthogonal bricks with at least two extensions, contrary to the calculation. [Bongartz, representation embeddings](https://arxiv.org/abs/1611.02017v5).

The two-brick criterion and its polynomial module embedding give Claim 222. Démonet over k is equivalent to the assertion that every brick-infinite algebra has such a pair and extension class. The construction supplies the pair starting from E-infinitude. The implication from brick-infinitude alone remains open.
