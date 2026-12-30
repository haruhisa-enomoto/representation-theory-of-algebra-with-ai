# One translation orbit with infinitely many test categories

Date: 2026-12-20T16:47:08+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Over an algebraically closed field k take the algebra A on
two vertices a,v with two arrows a→v and one loop at v, all
paths of length two zero. Start with the modules X_λ, λ∈k,
having one-dimensional spaces, arrows 1,λ and loop zero.
Write h₀ for the limit as λ escapes finite sets, t for
projectivized AR translation and h_j=tʲ h₀.

**Theorem.** Each h_j is an extreme boundary point, and D_{h_j}
has one simple L_j with endomorphism field K=k(z). Start with

    (a₀,c₀,b₀)=(1,0,1),
    b_{j+1}=2a_j+c_j−b_j,
    a_{j+1}=2b_{j+1}−a_j,          c_{j+1}=b_{j+1}−c_j.

This invertible recurrence may be used for all integer j.
Put r_j=b_j c_j and M_j=(K⊗_k K)^{r_j} as a K-bimodule.
The whole category is equivalent to finite-dimensional right
K-spaces V with a K-linear map

    d:V→V⊗_K M_j,                    (d⊗1)d=0,                        (1)

and maps intertwining d. The self-extension bimodules are

    Extⁿ(L_j,L_j) ≅ M_j^{⊗_K n}          for n≥1.

In particular the rank of Ext¹ over the commutative ring
K⊗_k K is r_j. The ranks for j≥0 start 0, 1, 2, 20 and
increase strictly, with r_j asymptotic to a positive constant
times ρ^(2j) as j→+∞, where ρ is the spectral radius for
the separated quiver below. Thus these categories are
pairwise inequivalent for j≥0, even as additive categories.
The full subcategories of tests descending
through projectives are all equivalent to vect K.

## 1. Separating the quiver

Separate v to obtain the hereditary quiver

    a ⇉ b ← c.

Denote its path algebra by B. It is wild by its adjacency
spectral radius √5. Use [the node formula](./2026-12-20-164554-what-gluing-a-node-does-to-the-category-at-a-point.md)
with B and A. The modules Y_λ before gluing have vector
(1,0,1) in order a,c,b. They are regular, being indecomposables
of square zero. The initial limit g₀ exists on B by the
two-arrow Kronecker calculation and zero extension from
a,b. Indeed the latter is a full exact embedding. At g₀ the
test category is vect K by [the tube calculation](./2026-12-20-150302-one-euclidean-profile-and-two-ends-of-a-tube.md)
and [the full embedding theorem](./2026-12-20-152504-full-exact-embeddings-and-the-size-of-endomorphism-rings.md). The functor
can be taken as evaluation on (1,z) over K, so that vertex
dimensions over K are (1,0,1). More generally a coherent
test has K-dimension equal to its eventual k-dimension on Y_λ:
its presentation uses only finitely many matrices with polynomial
entries in the parameter, whose ranks agree with their generic
values off a finite set.

Put g_j=t_Bʲ g₀. Over a hereditary algebra the entire D_g
is seen by tests descending through projectives at every
boundary profile, and dually through injectives. Indeed a
nonprojective indecomposable has no nonzero maps into a
projective by heredity, and dually for noninjectives. Thus
maps through projectives or through injectives have negligible
normalized dimension for any approximants to such a profile,
since the finitely many exceptional summands have negligible
mass. Apply [the descent criterion](./2026-12-20-164156-which-tests-descend-through-an-additive-quotient.md) and
[transport by the stable-to-costable equivalence](./2026-12-20-164049-boundary-transport-through-additive-quotients.md).
It follows that D_{g_j}≃vect K for all j, with sizes transported
by the inverse dimension change. The dimension vector of
τ_Bʲ Y_λ is precisely the displayed recurrence by the Coxeter
matrix. The sizes of vertex tests at g_j are their vector
coordinates divided by a_j+c_j+b_j. The simple has size
1/(a_j+c_j+b_j) by transport from g₀, so the K-dimensions
of the vertex tests at c,b are c_j,b_j respectively.

Gluing g_j gives h_j by the conjugacy for the stable equivalence.
In particular the given family really defines h₀. The categories
descending through projectives are equivalent to those on B
by the same transport theorem.

## 2. The extensions

Apply the node formula with D=vect K, P=K^{c_j} and Q=K^{b_j}.
Writing M=M_j, choose bases of P,Q. There is a natural
identification

    Hom_K(Q,V)⊗_k Hom_K(V,P) ≅ Hom_K(V,V⊗_K M),

using V as a right space. Indeed each pair of a column and
row gives one V⊗_k Hom_K(V,K) component. Equations (1) and
(2) in the node formula are exactly the square-zero condition
and compatibility of maps here. All objects have a two-step
filtration by objects with zero action. This gives the claimed
unique simple and its endomorphism field. Each h_j is extreme
in C(A): any convex decomposition would descend to sizes on
this finite-length category, which has only one normalized
nonnegative size.

Here are details for the higher extensions. Allow arbitrary
right K-spaces in (1) temporarily. Every finite set of vectors
lies in a finite-dimensional subobject: for each vector include
the finitely many coefficients of its image under d using
a left K-basis of M. Those coefficients are killed by d by
the equation in (1). The forgetful functor to K-spaces is
exact and has right adjoint

    I(W)=W ⊕ (W⊗_K M),

where d is zero on W and takes the second summand identically
to the W⊗_K M part of the output. A map into I(W) has arbitrary
first coordinate f and forced second coordinate (f⊗1)d.
Thus I(W) is injective and for W with zero action its cokernel
over W is W⊗_K M with zero action. Iteration from W=K resolves
the simple. The differentials on Hom from the simple are zero,
giving the asserted tensor powers, with their natural K-actions.

This computes Yoneda groups also among the finite-dimensional
objects. An extension between finite ends admits a finite
subextension with the same ends. Choose a finite subobject
mapping onto the right end and proceed to the left by taking
finite lifts of kernels and including the left end. Any specified
finite subcomplex can be included by first adding its terms
and their images in this procedure. For a finite zigzag
witnessing an equality, perform this construction in the order
of the arrows of the zigzag, including the images of the
finite subextensions already chosen at incoming arrows. The
finite original end diagrams are retained. This proves both
surjectivity and injectivity of the comparison. The computation
also identifies the degree-one bimodule with that of the
node formula.

## 3. Growth and inequivalence

At j=1 the vector is (1,1,1). If a_j≥b_j≥c_j>0 then
b_{j+1}≥b_j+c_j, a_{j+1}≥b_{j+1} and
b_{j+1}≥c_{j+1}≥c_j. This proves strict increase of the product
from then on. The leading asymptotic is the positive Coxeter
eigenvector estimate on the starting regular vector, as in
[the wild quiver calculation](./2026-12-20-145636-north-south-dynamics-for-wild-quivers.md).

For k-linear equivalences it suffices to read the rank of
the Ext¹ bimodule over K⊗_k K, an integral domain by localization
of k[x,y]. Even without k-linearity, when r_j>0 one recovers
k inside End(L_j) as precisely those scalars acting equally on
both sides of Ext¹. Indeed f⊗1=1⊗f in K⊗_k K forces f∈k,
by applying k-linear functionals. An additive equivalence is
exact here and preserves this intrinsic subfield and the rank
over the resulting tensor ring. At r_j=0 the category is
semisimple. This proves inequivalence along the forward orbit.
