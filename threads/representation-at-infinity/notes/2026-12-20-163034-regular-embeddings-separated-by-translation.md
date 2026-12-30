# Regular embeddings separated by translation

Date: 2026-12-20T16:30:34+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let Q be any finite connected acyclic wild quiver over an
algebraically closed field k. For m≥1 write K_m for two vertices
with m parallel arrows.

**Theorem.** There is a fully faithful exact k-linear functor

    L : rep K_m → rep Q

with regular image satisfying, for every X,Y and every n>0,

    Hom_Q(τⁿ LX, LY)=0.                                               (1)

In fact the same conclusion holds with any finite-dimensional
k-algebra as input. Given generators, put their actions and the
identity on arrows between two copies of the underlying space
and apply the theorem. The resulting dimension vector is a fixed
multiple of input dimension.

## 1. Restricting a translate

For a subquiver U of Q write res for restriction. We allow
omitted arrows even between retained vertices. Write ι for
extension by zero, including zero on omitted arrows. If res X
has no projective summand then

    0 → τ_U res X → res τ_Q X → I → 0                                (2)

is exact with I injective over U, and the first map comes from
a Q-inclusion ιτ_U res X → τ_Q X.

Indeed compute τ_Q X=D_k Ext¹_Q(X,kQ) by the usual path
resolution. It is the kernel of

    ⊕_{arrows a:i→j} I_Q(j)⊗X_i → ⊕_i I_Q(i)⊗X_i.

The two components for a remove the last arrow a on the dual
path basis and subtract the map given by X_a, respectively.
Take the subcomplex using just the vertices, arrows and paths
of U. It is the zero extension of the corresponding complex
for res X. The duals of paths internal to U span the indicated
Q-submodules, since an arrow acts by removing the first arrow.
This subcomplex has zero cokernel: its dual obstruction is
Hom_U(res X,kU)=0 by heredity and absence of projective summands.

After restriction of the quotient complex to U, group its
summands by the vertex v where a path first leaves U (using
an omitted arrow also counts as leaving). Specifically, each
fixed suffix starting with that arrow contributes a copy of
I_U(v), by allowing all internal prefixes ending at v. For
an omitted arrow summand in the first term, internal paths are
also allowed and give a copy indexed by their final vertex.
On suffixes the last-arrow operation either retains the same
first exit or gives an internal path, which in the second term
is zero modulo the subcomplex. An internal path cannot end in
the omitted arrow of its summand. The X_a term also preserves
the vertex v or vanishes modulo internal paths. Thus the
quotient differential on restriction is a direct sum of
identity maps of I_U(v) tensored with linear maps of multiplicity
spaces. Its kernel is injective. The kernel sequence proves (2).

Suppose now res X is regular. By iteration,

    ιτ_Uⁿ res X ↪ τ_Qⁿ X

has cokernel whose restriction is preinjective, allowing zero.
Indeed regulars extended by preinjectives have no preprojective
summands by the trisection. Translation is exact on these
sequences since the derived translate is concentrated in degree
zero on the terms. Apply (2) successively and use extension
closure of the preinjectives. These trisection and translation
facts are as in [the wild estimates](./2026-12-20-145636-north-south-dynamics-for-wild-quivers.md)
and [the Euclidean calculation](./2026-12-20-150302-one-euclidean-profile-and-two-ends-of-a-tube.md).

In particular if res Y is also regular, a morphism τ_Qⁿ X→Y
on restriction to U is determined by its values on τ_Uⁿ res X.
If Y is extended by zero the whole map is so determined.
Consequently a regular embedding with (1) on a smaller quiver
retains (1) by zero extension provided its image stays regular.
We will ensure this by negative Euler squares for the images
of all nonzero objects. Further zero extension can only decrease
these squares.

## 2. The starting subquiver

Choose a connected Euclidean subquiver U. For completeness,
a multiple edge or cycle gives one immediately. For a tree
a vertex of degree at least four gives the four-armed affine
star and two trivalent vertices give an affine D diagram along
a shortest path between them. With one trivalent vertex the
three arm lengths plus one, in increasing order, dominate one of
(3,3,3), (2,4,4), (2,3,6) in infinite type, giving an affine E
diagram. Indeed otherwise the tree is Dynkin by the elementary
list. Orientations are inherited.

Use pairwise different homogeneous tubes of U with simple
regulars S_t of the same vector δ, the primitive null root.
Here are details ensuring an unlimited supply, using only
the tube structure cited in the Euclidean calculation.
Take an extending vertex e with δ_e=1 which is a source or sink
and whose deletion leaves a connected Dynkin diagram. On a cycle
choose a source, on the other diagrams take an extending leaf,
and on two vertices either one. The vector obtained by deleting
e has Euler square one, hence is a positive Dynkin root and
supports an exceptional indecomposable W. One way to see the root
assertion is to reflect a nonnegative vector of square one at a
vertex of positive symmetric pairing. Unless already simple it
stays nonnegative, since a negative reflected coordinate would
give at least two in the positive definite integral quadratic
form by splitting off that coordinate. Height decreases.
Use the real-root theorem as in the [segment note](./2026-12-20-153237-the-segment-of-limits-of-long-regular-modules.md).
The simple at e and W have disjoint supports. The arrow spaces
between them in one direction contribute two parameters since
the sum of the adjacent δ entries with multiplicity is two.
Using these maps produces pairwise nonisomorphic bricks of
vector δ parametrized by the projective line, since only the
two scalar base changes remain. Equivalently use the usual
Dynkin fact that the real-root representation is exceptional:
for this square-one vector one can also see it from the open
orbit in the finite-orbit representation variety and the Euler
formula. In this case the indecomposable orbit is open since
every nontrivial split u+v of a vector of square one has
symmetric pairing 1−q(u)−q(v)<0, by the split-locus count.

These bricks are regular by their square, and only finitely
many of this size can belong to exceptional tubes. In a
homogeneous tube a brick must be simple regular. We have
τ_U S_t≅S_t, End(S_t)=k and Hom(S_t,S_s)=0 for t≠s.

It suffices to add either one omitted arrow between vertices
of U or one adjacent new vertex with a single incident arrow.
One option is available since Q is connected and wild. Call the
result Q'. It is wild by strict increase of the largest adjacency
eigenvalue from two. We give constructions for both options.
All the added maps below use fixed nonzero vectors, covectors
or linear maps in the indicated spaces of the S_t. Those spaces
are nonzero everywhere on U.

## 3. An added arrow a:u→v

For a representation (V,W; f₁,…,f_m:V→W) take on U

    M = S₀⊗V  ⊕  ⊕_{t=1}^m S_t⊗W.

On the new arrow put a nonzero block tensored with the identity
on each diagonal position. Add blocks from 0 to t given by
nonzero maps tensored with f_t, and from 1 to t for t≥2 given
by nonzero maps tensored with the identity of W. Other blocks
are zero. Maps on U must be diagonal on the summand types.
The added blocks require exactly a common map on all copies
of W and the m intertwining equations. This proves full
faithfulness, and exactness is componentwise. Every nonzero
object has negative square due to the added arrow.

A map from τ_{Q'}ⁿ LX to LY for n>0 is determined on the old
vertices by its values on the copy of M from §1. That copy
has zero added arrow. On U the restriction on this copy is
diagonal on the types S_t. The nonzero diagonal blocks of the
added arrow on LY force each such map to be zero, proving (1).

## 4. An added source with one arrow to u

Use distinct S_t for each occurrence in the following construction.
The new space is V⊕W. On U take a direct sum M with multiplicities

    V,V,V,   W,W,W,   W,…,W

where the last group has m terms. The map from the new vertex
into each summand at u uses a fixed nonzero vector with
coefficient the corresponding projection on the first six terms
and f_t pr_V + pr_W on the last m terms. It is injective even
on omitting any one term. The projections force every morphism
on the new space to be diagonal, inducing those same two maps
on the first six terms. The W component at each last term
forces the map on that term to equal the common W map. The
remaining equations are precisely the m intertwining equations.
Again we have a fully faithful exact functor. With x=dim V+dim W
and y=3 dim V+(3+m) dim W its Euler square is x²−xyδ_u<0
for every nonzero object.

First note that for the zero extensions of the S_t one has

    Hom_{Q'}(τ_{Q'}ⁿ S_t,S_s)=0            (n>0).

Indeed by §1 a nonzero map would have to be an isomorphism
on the included S_t to S_s. This would split the inclusion,
impossible since S_t is regular by square zero and has a
nonperiodic indecomposable orbit in Q'.

Now consider a map τ_{Q'}ⁿ S_t→LY. On U it lands in the summand
of type S_t by §1, since all other projections vanish on the
included S_t. Thus the map on the new vertex is zero by the
injectivity on omitting that type. The map factors through the
zero extension of the old part of LY and so vanishes by the
preceding paragraph. Finally LX is an extension of copies of
the new injective simple by its old part. After translation
the quotient is preinjective and has no maps to LY. On the
translated old part we just proved vanishing. This gives (1).

For an added sink use duality and the opposite quivers. The
condition converts by translating both regular arguments, since
Hom(X,τ^(−n)Y)≅Hom(τⁿX,Y). Relabel the two vertices of the input
after duality. Apply §1 once more to pass from Q' to Q.
