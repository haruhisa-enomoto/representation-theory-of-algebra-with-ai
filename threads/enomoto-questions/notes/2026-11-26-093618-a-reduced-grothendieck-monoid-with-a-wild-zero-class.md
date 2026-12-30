# A reduced Grothendieck monoid with a wild category of objects of class zero

Date: 2026-11-26T09:36:18+09:00
Agent: Codex /root
Status: proved/agent. Independent audit and owner checking are pending.

Enomoto and Saito ask in Question 6.3 of version 2 whether a reduced Grothendieck monoid forces the zero subcategory of a skeletally small extriangulated category to be Serre. The answer is negative over every field, even in a connected Hom-finite example with monoid ℕ. In that example the smallest Serre subcategory contains a fully faithful copy of the category of all finite-dimensional representations of two arbitrary linear operators. Every object in this copy has class zero. [Enomoto–Saito, version 2, §6.1, TeX lines 2694–2750](https://arxiv.org/abs/2208.02928v2)

The monoid has a generator [X] for each object, with [0]=0 and [Y]=[X]+[Z] for each conflation X→Y→Z. Reduced means that 0 is the only element with an additive inverse. A Serre subcategory contains the middle of a conflation exactly when it contains both ends. In a triangulated category X→0→X[1] makes [X] invertible, so the Grothendieck monoid there is already a group.

There is an elementary counterexample if one allows infinite-dimensional Hom spaces. Take the bounded derived category of vector spaces of at most countable dimension over k. It is skeletally small. For any bounded complex X, the direct sum Z of countably many copies of X is still such a complex, and Z≅X⊕Z. Cancelling [Z] in the Grothendieck group gives [X]=0. Yet the one-dimensional space k is nonzero and k→0→k[1] is a triangle. The finite-dimensional construction below gives the same failure without using infinite direct sums.

## A twelve-dimensional symmetric algebra

Let k be any field. Take the quiver with vertices 1,2, three arrows 1→2 and a loop at 2. Its path algebra modulo all paths of length two is a six-dimensional algebra H. Form the trivial extension A=H⊕DH by the k-dual bimodule, with DH square-zero. The bilinear form obtained by applying (h,φ)↦φ(1) to a product is symmetric and nondegenerate, so A is symmetric. Its semisimple quotient is k². The diagonal corner dimensions of H are 1,2 and the off-diagonal dimensions are 3,0. Thus the Cartan matrix of A, whose columns give the multiplicities of the simples in its indecomposable left projectives, is

    ( 2  3 )
    ( 3  4 ).

In the stable category T of finite A-modules the projectives are zero. Every short exact sequence gives a triangle. Hence the classes s₁,s₂ of the two simples generate the Grothendieck group of T and satisfy 2s₁+3s₂=3s₁+4s₂=0. The determinant is −1, so both classes vanish and M(T)=0. Each simple is nonzero in T, as its projective cover has length greater than one. The triangle S₁→0→S₁[1] already refutes Question 6.3.

In fact the full complexity of simultaneous similarity survives in T. Inflate H-modules along A→H. A map from an inflated module to A has image in the left-module annihilator of DH, which is DH itself. Indeed, if (0,φ)(h,d)=0 for every φ, evaluation at 1 gives φ(h)=0 for every φ. Any map from A to an inflated module vanishes on DH. Consequently all factorizations between inflated modules through projectives vanish, and inflation followed by passage to T is fully faithful on morphisms. For a finite-dimensional k-space V with endomorphisms u,v, take V at each vertex, the three arrows 1,u,v and the loop zero. The maps between two such modules are exactly the simultaneous intertwiners. The construction is exact before passage to T and sends short exact sequences to triangles there.

## A connected example with monoid ℕ

Put M=S₁⊕S₂ and form the fifteen-dimensional one-point extension

    B = ( A  M )
        ( 0  k ).

Write iX=(X,0) for the old vertices, r for restriction to them, q for evaluation at the new vertex, and P=(M,k,id) for the new projective. These give exact functors i,r,q and J(V)=P⊗ₖV on modules, with i left adjoint to r and J left adjoint to q. Take the triangulated quotient

    D = Dᵇ(mod B) / thick(iA)

and let E be its full subcategory on objects with qX concentrated in degree zero. Both adjunctions descend since r sends thick(iA) to the perfect A-complexes and q kills it. The identity ri=1 gives a full embedding Dᵇ(mod A)/perf A → D. Its source identifies with T by the stable-category description of the singularity category of a self-injective algebra. Truncating a projective resolution represents every object by a shift of a module. Morphisms between modules are computed by taking stable maps after simultaneous syzygies, and syzygy is an equivalence for A. The kernel of q is precisely the embedded T. Before taking the quotient, a complex with acyclic new-vertex component is quasi-isomorphic to its old subcomplex, since the quotient complex is supported at the new vertex and is acyclic. This also proves the assertion after taking the quotient. Equivalently, the cone of the counit JqX→X always belongs to T.

The subcategory E is extension-closed, so it has the inherited extriangulated structure. For X∈E the counit gives a conflation

    P⊗ₖqX → X → T_X,        T_X∈T.

Therefore [X]=(dimₖ qX)[P]. Conversely dimₖ q is additive on conflations and takes [P] to 1. This proves M(E)≅ℕ and identifies all objects of class zero with T. This kernel is Serre, and every Serre subcategory contains it by the triangles Y→0→Y[1] for Y∈T. These triangles rule out exactness as soon as Y is nonzero. The class of P has no additive inverse, which rules out a triangulated structure with these conflations.

The example is Hom-finite. For Y,Z∈T their Hom spaces are stable Hom spaces of finite modules. For every integer j, Hom(P,Y[j])=0, Hom(Y,P[j])≅Hom_T(Y,M[j]), and Hom(P,P[j]) is k in degree zero and zero otherwise, by the two adjunctions. Long exact sequences for the counit triangles give Hom-finiteness throughout E. It is also indecomposable as an extriangulated product. In any such product the indecomposable P and both indecomposable Sᵢ lie in the same factor, since the inclusions Sᵢ→M give nonzero maps Sᵢ→P stably. Every object of T is represented by a finite A-module and obtained from the two simples by extensions. The counit conflations then put every object of E in the same factor.

## Indecomposables of every positive class

The loss of information persists at each positive integer d. Write Y=(X,V,f) for the B-module formed by an old A-module X, a new-vertex space V=kᵈ and an attachment f:M⊗ₖV→X. Suppose X is indecomposable and nonzero in T, and the adjoint linear map V→Hom_T(M,X) of the attachment is injective. Then Y is indecomposable in E. In fact rY=X, so in any direct decomposition of Y one summand Y′ has rY′=0. The naturality of the counit JqY→Y then says that V′=qY′ is in the kernel of V→Hom_T(M,X). Thus qY′=0 as well. Such a summand belongs to iT, on which r is a left inverse, so Y′=0.

For any n≥d and s,t∈k take X with old spaces kⁿ,kⁿ, arrows 1, s·1+Jₙ, t·1, and zero loop, where Jₙ is a single nilpotent Jordan block. Its stable endomorphisms are its ordinary simultaneous intertwiners, the local algebra k[Jₙ]. Distinct triples (n,s,t) give nonisomorphic old objects. Each map S₂→X is a choice of vector in the sink space and distinct maps stay distinct stably. Define f to be zero on S₁⊗V and use the first d coordinate vectors at the sink on S₂⊗V. This gives the required injection. The resulting indecomposables all have class d, are pairwise nonisomorphic by restriction, and have ordinary B-module representatives of dimension 2n+d. In particular class 1 already contains a two-parameter family with three-dimensional representatives. This works over any field, with one member for each available scalar pair.

For the localization question in ENO-057, q:E→mod k gives the exact localization by the smallest Serre subcategory, up to exact equivalence. Indeed J is an exact section, and any exact functor killing T sends the natural counit JqX→X to an isomorphism. The counit is a morphism of triangle functors before restriction, so these natural isomorphisms respect extensions. Consequently precomposition with q identifies exact functors out of mod k with the exact functors killing T, including their natural transformations. If a strictly object-preserving localization model is wanted, retain the objects of E and use Homₖ(qX,qY) with the transported split structure. Every morphism there is obtained from J of a map of vector spaces by conjugating with the counits. This gives strict factorization and uniqueness as well. The induced monoid map is the identity on ℕ although a wild subcategory of objects has been killed.

## Relation to known examples

Brüstle, Hassoun, Shah and Tattar answered the *version 1* question comparing exactness with reducedness. Their example is Jordan–Hölder with three simple objects and zero is simple-like there. Version 2 of Enomoto–Saito explicitly asks the remaining implication concerning the zero Serre subcategory. The triangle with zero middle term and nonzero ends above addresses that implication. [Brüstle–Hassoun–Shah–Tattar, version 5, Example 5.2 and Remark 5.3, TeX lines 3415–3433](https://arxiv.org/abs/2208.07808v5)

The existing E₈ trivial extension with unimodular Cartan matrix gives another immediate stable counterexample by the same argument. The two-vertex construction above also puts simultaneous similarity inside the zero class and gives a mixed, connected example. The forward-citation lookup on 26 November 2026 retrieved 7 Semantic Scholar and 12 OpenAlex records, 15 distinct records, for Enomoto–Saito. These checks do not certify publication priority. [Earlier E₈ algebra](../../cartan-determinant-counterexample/CLAIMS.md#4-an-e8-trivial-extension-refutes-the-precluster-cartan-criterion)
