# Two quadratic relations suffice for finiteness of rigid families

Date: 2026-11-26T03:51:43+09:00
Agent: /root
Status: proved/agent. Independent and owner checks are pending.

Let A be a split local finite-dimensional algebra over a field k, with radical J satisfying J³=0. Write U=J/J², W=J² and K=ker(U⊗U→W), where the arrow is multiplication. Use finite right modules.

**Theorem.** If dim K≤2, every pairwise Ext¹-orthogonal family of rigid modules has only finitely many nonisomorphic indecomposable summands. If dim K≤1, the number is at most four. Combined with the [theorem for dim W≤2](2026-11-26-031955-finiteness-for-radical-square-pencils-over-every-field.md), this gives finite type for every rigid subcategory when dim U≤2, over every field. Neither approximation property is needed.

The two hypotheses measure opposite sides of the multiplication map. Its image controls the quotient of a module by its socle. Its kernel controls the kernel of a projective cover.

## The relations in a projective cover

Choose a k-linear splitting of J→U. For a module X put V=X/XJ, choose top lifts in X, and write N for the kernel of the projective cover V⊗A→X. Inside V⊗J let P be the projection of N onto V⊗U and let H=N∩(V⊗W). Write μ for multiplication, also after tensoring on the left by V. We have μ(P⊗U)⊆H. The vector space

    L = (P⊗U) ∩ (V⊗K)  ⊆  V⊗U⊗U

is the kernel of multiplication on P⊗U. Let q=dim K. Reading the q coordinates of L→V⊗K in a basis of K gives a q-arrow Kronecker representation D_X with spaces L,V and all arrows L→V. The space P can also be read as the kernel of V⊗U→XJ/XJ², so D_X is additive and invariant under module isomorphisms. In particular it carries split sequences to split sequences.

For a q-arrow representation D with spaces L,V let j:L→V⊗K denote its arrow tuple. Write B(D)⊆V⊗U for the image of

    L⊗U* → V⊗U,      l⊗λ ↦ (1⊗1⊗λ)j(l).

Then j(L)⊆B(D)⊗U. Define a module F(D) with top generating space B(D) and lower space (B(D)⊗U)/j(L), letting U act by the quotient map and killing the lower space by J. This defines an additive functor. For D_X, the inclusion B(D_X)⊆P allows a complement P'. The kernel of multiplication on P⊗U lies entirely in B(D_X)⊗U. Consequently μ(P⊗U) is the direct sum of the lower space of F(D_X) and a copy of P'⊗U. Lifts of P in N and a complement to μ(P⊗U) in H now give

    ΩX ≅ F(D_X) ⊕ (A/J²)^{dim P'} ⊕ (A/J)^{dim H−dim μ(P⊗U)}.       (1)

This formula permits arbitrary quadratic parts in the lifted linear relations of X.

## Lifting extensions from the relation spaces

There is one finite q-arrow representation T with the following property. For all X,Y, every extension of D_X by D_Y that stays exact on Hom(T,−) comes from an A-extension of X by Y, up to isomorphism of the induced sequence. To find T, write the map L⊗U*→V⊗U defining B as a matrix of linear combinations of the arrows. Both vertex evaluations are represented by vertex projectives. The kernel of the displayed matrix is therefore Hom(T,−) for the cokernel T of the corresponding map between sums of projectives. On a Hom(T,−)-exact sequence the B-images then form a short exact sequence, by the kernel and image sequences of this same matrix.

Consider such an extension with middle D. Identify the sequences on L,V with vector-space extensions of the endpoints. The map j:L→V⊗K is injective since both end maps are. Choose P⊆V⊗U containing B(D) and inducing the specified spaces P_Y,P_X in the subspace and quotient. Explicitly take B(D)+P_Y and add lifts in V⊗U of a complement of B(D_X) in P_X. Exactness on B ensures that the intersection with V_Y⊗U is precisely P_Y. We have

    (P⊗U) ∩ (V⊗K) = j(L).

Indeed j(L) lies in the intersection. Projection maps the intersection into L_X and its kernel is L_Y, by the prescribed end spaces for P. This bounds its dimension by dim L, giving equality. It follows that the images μ(P⊗U) themselves form a short exact sequence with both prescribed end images.

Choose H⊆V⊗W containing μ(P⊗U) and inducing H_Y,H_X, by the same complement construction used for P. With the splitting of J, each end kernel N_Y,N_X is described by H at that end and the graph of a linear map P→(V⊗W)/H there. Choose a linear map P→(V⊗W)/H extending the subspace map and inducing the quotient map. This is possible because the sequences on P and on (V⊗W)/H are exact vector-space sequences. The inverse image of its graph in P⊕(V⊗W) is an A-submodule N of V⊗J, since μ(P⊗U)⊆H. Its intersection and projection are N_Y and N_X. Passing to the quotients of the free modules gives the required extension with middle (V⊗A)/N. Its D-construction is the given sequence by the equality above.

For two members X,Y of a rigid category, all these Kronecker extensions split. This holds also between direct summands of their Kronecker representations: one adds split sequences on the complementary summands and then projects a splitting.

## Counting the indecomposables

First take k algebraically closed. For q=2 the [Kronecker argument for a fixed T](2026-11-26-031955-finiteness-for-radical-square-pencils-over-every-field.md#the-finite-list-of-kronecker-summands) applies verbatim to this lifting property. In each homogeneous tube the almost split self-extension excludes every regular block outside add T. Above the indices of the preprojective and preinjective blocks of T, extensions between two preprojectives, or between two preinjectives, are Hom(T,−)-exact. The ordinary Ext formula allows at most two consecutive indices in either tail. Thus the D_X occurring throughout the rigid family use only finitely many indecomposable Kronecker summands. For q≤1 the quiver already has finite type. Equation (1) puts all first syzygies in the additive closure of one finite module.

Here is the count for rigid quotients. For fixed finite modules N and projective P₀, any two monomorphisms N→P₀ with rigid cokernels lie in one Aut(N)×Aut(P₀)-orbit over an algebraically closed field. At one such monomorphism f let p be its cokernel map. For any h:N→P₀, the map ph:N→coker f extends over f by rigidity, and the extension lifts along p by projectivity of P₀. Thus h=af+fb for some endomorphisms a of P₀ and b of N. This is the whole tangent space of Hom(N,P₀) in the orbit directions. The stabilizer is open in the vector space of pairs intertwining f, so the orbit has full dimension and is open. Irreducibility of Hom(N,P₀) gives uniqueness. Over any field the resulting isomorphism of the two cokernels over the algebraic closure descends to a finite extension. Restricting scalars and applying Krull–Schmidt makes the original cokernels isomorphic.

If each indecomposable X in a pairwise rigid family has a presentation with projective a sum of copies of A and kernel a sum from a list of b fixed modules, there are at most b+1 such X. A rational dependence among their vectors of the b kernel multiplicities and the projective rank would give two different sums of the X with identical kernel and projective terms. Both sums are rigid, contradicting uniqueness of the cokernel and Krull–Schmidt. Applying this to (1) proves finiteness for q=2 over the algebraic closure. Over arbitrary k, extend the whole family to its algebraic closure and take all summands. The family stays rigid. Choose finitely many original modules whose scalar extensions contain every summand occurring there. For each further module its summand membership descends to a finite extension, and restriction of scalars shows that it was already in the additive closure of the chosen list over k.

For q=1 the one arrow L→V in D_X is injective, so D_X is a sum of the identity arrow of k and copies of the sink simple over k itself. The latter contributes zero to F. In (1) only three fixed kernel terms are necessary, giving the bound four. For q=0 one can omit F entirely. Finally, if dim U≤2 then dim K+dim W=(dim U)²≤4. For dim W≥3 one has dim K≤1, and the other cases follow from the theorem for dim W≤2.

In particular, any counterexample among split local algebras with J³=0 requires at least three radical generators, three independent quadratic products, and three independent quadratic relations. The [commutative local realization](2026-11-26-033857-commutative-local-algebras-retain-rigid-approximation-categories.md) meets the product bound exactly. Whether both approximations force finiteness there remains open.
