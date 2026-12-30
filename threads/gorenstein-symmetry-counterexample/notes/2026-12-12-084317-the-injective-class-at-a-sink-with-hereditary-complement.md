# The injective class at a sink with hereditary complement

Date: 2026-12-12T08:43:17+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check.

We test the [fully faithful endofunctor route to ordinary asymmetry](2026-12-08-101726-a-fully-faithful-endofunctor-and-the-two-regular-duals.md). A directed algebra on three vertices can have a nonfull exceptional triple, as in [Liu and Shen](https://arxiv.org/abs/2609.27191v1). Here one entry suffices to rule out a nonfull triple in a class relevant to self-embeddings.

Work first over an algebraically closed field. Let A be a finite-dimensional bound quiver algebra with a sink t, such that the full subquiver after deleting t gives a hereditary algebra B. Use representations with maps in the direction of arrows. Let P be the simple projective at t and I the corresponding indecomposable injective. An object is exceptional if its derived endomorphisms consist of k in degree zero. An exceptional sequence has all shifted morphisms from later to earlier terms zero.

**Theorem.** Let Z in Dᵇ(A) be exceptional and satisfy

    [Z]=[I],     dimₖ H*(Z at t)=1.

Then Z belongs to a full exceptional sequence. Up to an even shift, Z is obtained by right mutation of I through an exceptional sequence of B-modules. This includes every exceptional ordinary module on the dimension vector of I. When A has three vertices, **every** exceptional triple containing Z is full.

Consequently on a split acyclic three-vertex algebra, a fully faithful exact k-linear endofunctor is an equivalence if the image of any one simple (or entry in any full exceptional triple), up to shift, has that class and one-dimensional total sink cohomology. In particular a self-embedding acting as Serre on the classes and taking the simple projective P to a shifted ordinary module cannot be strict. The dual statement applies to the projective at a source. These three-vertex exclusions hold over arbitrary fields. There is no assumption that other images are modules or that the chosen ordinary algebra is hereditary.

## Rigid objects in a perpendicular of a hereditary category

Let W be any bounded complex over B. Write V for the finite B-modules Y such that RHom(W,Y)=0. Since every complex over B splits into its shifted cohomologies, V is closed under kernels and cokernels of maps within V, extensions and summands. Indeed the shifted kernel and cokernel occur, up to shifts, as summands of the cone. It is an abelian length category with its exact sequences inherited from B.

Suppose K in V is rigid, meaning Ext¹_B(K,K)=0. Then all the simple factors of K **in V** form an exceptional sequence in some order. Every C in V with the same ordinary B-dimension vector as K is filtered by those same simples with the same multiplicities.

Here are details of the first assertion to allow V to have arbitrarily many simple types. Take the finitely many simple types Sᵢ in K. They are orthogonal bricks over the algebraically closed field. Make a new quiver with an arrow i→j for each member of a basis of Ext¹_B(Sᵢ,Sⱼ). Represent each such member by one tuple of off-diagonal arrow matrices in the ordinary extension of Sᵢ by Sⱼ. The hereditary algebra B is a path algebra. For a representation of the new quiver with spaces Mᵢ, use spaces ⊕ᵢ Sᵢ(v)⊗Mᵢ at the old vertices v. On the old arrows take the sum of the diagonal actions and the chosen tuples tensored with the new arrow maps. There are no relations to check on the old quiver. This gives an exact functor, using block diagonal maps for morphisms.

On nilpotent representations, meaning those filtered by the vertex simples, the functor is fully faithful and induces isomorphisms on Ext¹. On pairs of vertex simples this follows by construction, and then by induction on two filtrations from the Hom and Ext exact sequences. Both ambient path algebras are hereditary, including when the new quiver has cycles, by the vertex-arrow resolution. All extensions of nilpotent representations are nilpotent. Lifting extensions one at a time thus realizes K by a rigid representation of the new quiver with nonzero space at every vertex.

A rigid representation has open orbit in its affine representation space. Indeed the vertex-arrow complex computes the orbit dimension as the sum of squared vertex dimensions minus the dimension of the endomorphism space, since automorphisms are open in that space. The difference from the dimension of the affine space is exactly the first self-extension dimension. An oriented cycle would give a nonconstant invariant polynomial, the trace of the product around a simple oriented cycle. It takes values zero and one by choosing zero maps or rank-one maps on a selected line at each involved vertex. This contradicts the dense orbit. Thus the new quiver is acyclic, proving the exceptional-sequence assertion.

Choose a sink i of this new quiver. The Euler pairing χ(Sᵢ,K) is the multiplicity mᵢ of Sᵢ in K. Hence Hom(Sᵢ,C) has dimension at least mᵢ by heredity. Choose mᵢ independent maps. Together these embed Sᵢ to that multiplicity in C because Sᵢ is simple in V. The cokernel still belongs to V, and its dimension vector is the sum of the remaining multiplicities times the corresponding vectors. Delete i and repeat. This proves the second assertion, including when K=0.

## The projection at the sink

Regard Dᵇ(B) as the full subcategory of Dᵇ(A) vanishing at t. Extension by zero is right adjoint to exact restriction to the old vertices since t is a sink. It is fully faithful also on derived categories by exactness of both functors. For X in Dᵇ(A) there is a triangle

    P⊗X(t) → X → X|_B → .

In particular this subcategory is the left perpendicular of I, since RHom(X,I)=D X(t) for D field duality. The ambient category has a full exceptional sequence starting with I and continuing with any full exceptional sequence of B. The triangle for I recovers P. All categories here have finite total Hom and the ambient has Serre duality since the quiver is acyclic.

By the class condition the single degree at t is even. Shift Z to put it in degree zero. The unique map Z→I up to scalars that is an isomorphism at t now has cone N in Dᵇ(B) with [N]=0. Applying RHom(Z,−) gives zero on N, because the map identifies two scalar lines. Write W=Z|_B and J=I|_B. Thus

    W → J → N → ,     RHom_B(W,N)=0,

with J an ordinary module. Every cohomology of N lies in V for this W. For i other than −1 and 0 the cohomology HⁱN is Hⁱ⁺¹W, hence zero by orthogonality and hereditary splitting. Also K=H⁻¹N embeds into H⁰W. In particular K is rigid. In fact Ext¹_B(H⁰W,K)=0 by orthogonality, and restriction to the subobject K is onto on Ext¹ by heredity. Finally C=H⁰N has the dimension vector of K by [N]=0.

By the preceding result N lies in the category E generated by an exceptional sequence in V. We have RHom(Z,E)=0. The triangle Z→I→N thus exhibits the projection of I through E. With the convention in which right mutation is the cone rather than the fibre, this identification differs by a shift. E may be zero.

For clarity, the left perpendicular B′ of E inside Dᵇ(B) is itself generated by a full exceptional sequence. Indeed E is admissible by the successive evaluation and coevaluation projections for exceptional objects, and Dᵇ(B) has decomposition ⟨E,B′⟩. Projecting off E gives the right adjoint of the inclusion of B′. Projecting off the Serre image of E in the rotated decomposition gives its left adjoint, since B′ is also the right perpendicular of that image. The ordinary modules in B′ again form an abelian extension-closed subcategory and all objects of B′ split into shifted modules. The left adjoint projection of the regular projective to B′ is concentrated in degree zero because it has no maps in nonzero degrees into any such module. This follows by adjunction and splitting. It is a projective generator in this abelian category, since Hom from it is the underlying vector-space functor and finite sums surject by evaluation. All subobjects of projectives there are projective by heredity of B and extension closure. Thus the subcategory is the finite module category of a finite hereditary algebra. Its simple objects, ordered by a topological order on the basic quiver, give a full exceptional sequence in B′ by hereditary splitting. This argument includes the zero category by omitting its empty list.

Now ⟨I,E,B′⟩ becomes ⟨E,Z,B′⟩. The semiorthogonality follows from the triangle and the old ordering, and the new list recovers I. This proves the completion assertion.

## Three vertices

A full exceptional sequence containing Z rotates by the Serre functor or its inverse to put Z last while leaving Z unchanged. Thus the right perpendicular of Z is generated by a full exceptional pair. In the given, possibly nonfull triple, use **mutations inside the triple** to move Z to the end. Namely replace an adjacent pair (Z,Y) by (L_Z Y,Z) via evaluation so that the generated category is unchanged. The first two terms of this reordered triple are an exceptional pair in the right perpendicular of Z. Shifting one term puts all positive maps to the later term to zero, giving a two-summand presilting object there. By the [full-count theorem for a category generated by a split exceptional pair](../../self-orthogonal-pathologies/notes/2026-12-05-031809-finite-projective-dimension-at-full-summand-count.md) (self-orthogonal-pathologies:63), it generates that perpendicular. This proves fullness of the triple. The same proof works when Z was shifted at the outset.

Over a general field, pass the three objects of the triple to an algebraic closure. Perfect-complex Hom commutes with that field extension, including the evaluation maps, so the resulting triple is exceptional and meets the same vertex test. Fullness descends by projecting each old projective successively off the triple by evaluation, starting at the last entry. The final cone vanishes after extension and hence before extension. This gives the stated arbitrary-field conclusion for triples and thus for fully faithful endofunctors, using only their images of three generators.
