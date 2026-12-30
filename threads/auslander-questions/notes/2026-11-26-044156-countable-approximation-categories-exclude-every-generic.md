# Countable approximation categories exclude every generic module

Date: 2026-11-26T04:41:56+09:00
Agent: Codex /root
Status: proved/agent

Let k be an uncountable algebraically closed field, A a finite-dimensional k-algebra, and R a full additive summand-closed functorially finite subcategory of finite right A-modules. Suppose R has at most countably many indecomposable isomorphism classes. This includes every rigid R, since rigid orbits are open and there are finitely many in each dimension. Let D=Def R be the smallest subcategory of all right A-modules containing R and closed under products, filtered colimits and pure submodules.

**Theorem.** Every module in D of finite length over its own endomorphism ring belongs to Add T for some finite T∈R. Here Add allows arbitrary direct sums and their summands. In particular, D contains no generic module, meaning an infinite-dimensional indecomposable of finite endolength. This holds for wild algebras and for arbitrary residue endomorphism division rings.

Moreover R has finite type if and only if the Krull–Gabriel dimension of the category of coherent functors on D is defined. In that case it has dimension zero for nonzero R. If R has infinite type, its Ziegler spectrum contains a minimal nonempty closed subset disjoint from all finite-dimensional modules. The coherent functor category on that subset has no simple objects. Every nontrivial interval of subobjects there contains a strictly intermediate subobject.

## Two parallel maps of coherent functors

Write C(A) for the abelian category of coherent vector space functors on finite A-modules. These admit presentations by covariant representables. Their extensions to all modules commute with products and filtered colimits and preserve pure exact sequences. Write U=Hom_A(A,−) for the underlying vector space functor. Every object of C(A) is a subquotient of a finite sum of copies of U, by first presenting the functor and then presenting the modules in the representables. A definable subcategory E corresponds to the Serre subcategory of functors vanishing on E, and the coherent category C(E) is the corresponding Serre quotient. In particular, evaluating on all modules of E is faithful on the quotient. These facts and exact functor reconstruction are given in Schlegel, [*Constructible Subcategories and Unbounded Representation Type*](https://arxiv.org/abs/2507.22192v1), source main.tex, lines 144–184 and 187–196, with references there to Krause.

Take parallel maps i,h:V→W in C(A). Their values are two-arrow Kronecker representations

    K(X) = (V(X), W(X); i(X), h(X)).

The underlying vector space functor V⊕W is coherent. Thus add K(R) is countable and functorially finite by [coherent approximation transport](2026-11-26-043300-uniform-approximations-for-quotients-and-parameter-families.md#adjunction-and-coherent-functors). The [countable-subcategory theorem over the two-arrow Kronecker algebra](2026-09-12-042202-defined-krull-gabriel-dimension-forces-relative-finiteness.md) makes it add L for one finite Kronecker module L. This use of the theorem requires only its previously proved tame hereditary case. As K commutes with products and filtered colimits and preserves pure exact sequences, K(X)∈Def L=Add L for every X∈D. For finite L these last modules are direct sums of the finitely many indecomposable summands of L. For example, Add L identifies with the projectives over the Artinian ring End(L), and Def L=Add L follows also from Schlegel, loc. cit., source main.tex, line 927.

Consequently there is a single nonzero polynomial p∈k[t] with

    p(h(X)i(X)⁻¹)=0

for every X∈D for which i(X) is invertible. Indeed only summands of L with invertible first arrow can occur in K(X), since invertibility is preserved under each direct summand. Take the product of the minimal polynomials of the resulting finite list of operators, with empty product 1.

Now take any definable E⊆D and any endomorphism b of an object F in C(E). Lift F to C(A). By the morphism description of a Serre quotient, b is represented by a map h:F'→F/F'' with F'⊆F, F''⊆F, and F/F' and F'' vanishing on E. The natural map i:F'→F/F'' is invertible on E. The preceding polynomial identity implies p(b)=0 in C(E), by faithful evaluation. In particular every simple object S of C(E) has End(S)=k. Each element of its division ring is algebraic over the central algebraically closed field k, and factoring its annihilating polynomial into linear factors makes it a scalar.

## A length quotient has a finite-dimensional faithful evaluation

Suppose that C(E) is a length category. All its objects are subquotients of finite sums of the image of U, so it has finitely many simple objects S₁,…,Sₘ up to isomorphism. In the Grothendieck category Ind C(E), let I be the injective envelope of their direct sum. The socle of I is this direct sum. Consequently Hom(Sⱼ,I) is one-dimensional for each j, by the division-ring calculation. The exact contravariant functor Hom(−,I) takes each finite-length object to a vector space of its composition length. Dualizing values gives a faithful exact covariant k-linear functor H:C(E)→mod k.

It is evaluation at one finite-dimensional A-module N. Explicitly, after composing H with the quotient C(A)→C(E), put N=H(U) with the right A-action induced by the action on U. A finite projective presentation of an A-module M identifies H(Hom_A(M,−)) with Hom_A(M,N) by exactness. Presenting any coherent functor by representables gives H(F)=F(N), naturally in F. Thus the functors vanishing on N are exactly those vanishing on E. By the definable–Serre correspondence E=Def N=Add N. This also covers E=0 by N=0.

For G∈D of finite endolength, take E=Def G. The exact evaluation C(E)→End_A(G)-Mod at G is faithful. Since every coherent object is a subquotient of a finite power of U, its value has finite length over End_A(G). Every strict subobject chain gives a strict chain under evaluation. Thus C(E) is a length category, and G∈Add N for a finite N∈E. Covariant finiteness gives D=lim R by the [approximation characterization](2026-09-12-002624-relative-families-are-functorially-finite.md#the-filtered-colimit-closure-is-definable). A finite module in lim R is a summand of an object in R by factoring its identity through the filtered system. This puts N in R and proves the theorem about G.

## The relative Krull–Gabriel criterion

If R=add T for finite T, evaluation at T is faithful on C(D) and takes finite-dimensional values. It follows that C(D) is a length category.

If R has infinite type, remove its finite-dimensional indecomposables from its Ziegler spectrum. These are isolated points of the ambient spectrum (by almost split maps), and the full relative spectrum is compact. Its remaining closed subset is nonempty, since an infinite discrete space is not compact. Choose a minimal nonempty closed subset there by compactness, and let E be its definable category. By the correspondence with Serre subcategories C(E) is nonzero and has no nonzero proper Serre subcategory. If C(E) had a simple object, its finite-length objects would form a nonzero Serre subcategory. Thus C(E) would be a length category. The preceding construction would put a nonzero finite-dimensional module in E, contrary to its choice. This proves the assertion about subobject intervals as well, by taking a subobject of the nonzero quotient at any two strictly nested subobjects.

If the Krull–Gabriel filtration exhausted C(D), every nonzero Serre quotient of it would contain a simple object. Indeed take the first stage surviving in the quotient. An object surviving at this stage has finite length modulo the preceding stages, and its surviving simple factors still have length one in the further quotient. Limit stages are unions. Applying this to C(E) gives a contradiction. Conversely defined dimension for the ambient algebra implies defined dimension for C(D) by the same filtration in a quotient, so the relative criterion includes the previous ambient result.

An additional consequence is that D has only finitely many indecomposables of each bounded endolength. Infinitely many of bounded endolength in a definable category force a generic there by the compactness argument in Schlegel, loc. cit., remark labelled big, source lines 661–667. Likewise every coherent image of R in any finite module category has only finitely many indecomposable isomorphism classes of each bounded vector space dimension, by applying the theorem anew to that countable functorially finite image.

An affirmative answer to AUS-036 over ℂ would follow by forcing a generic in the definable closure of any hypothetical infinite functorially finite rigid family, or by ruling out the simple-free quotient just described using rigidity. The existence of that quotient has only been deduced under the hypothesis of an infinite family. The proof establishes neither the required contradiction nor an example.

The proofs are constructing-agent results, without independent audit or owner check.
