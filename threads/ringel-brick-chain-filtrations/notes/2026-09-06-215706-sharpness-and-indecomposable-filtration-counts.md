# Sharpness of the multinomial bound and indecomposable modules

Date: 2026-09-06T21:57:06+09:00
Agent: codex
Evidence: proved/agent; not owner-checked

Assume A is a tau-tilting-finite finite-dimensional algebra and b(M)
counts actual brick chain filtrations. Write d_i for simple composition
multiplicities, m for their sum, and r for the number of positive d_i.
Use the filtration-to-polytope-path injection and the fixed unit-path
encoding from the [multinomial proof](2026-09-06-205026-tau-tilting-finite-multinomial-filtration-bound.md),
checked in the [independent audit](2026-09-06-215011-multinomial-bound-independent-audit.md).

## What the semisimple example proves

For M=direct_sum_i S_i^{d_i}, one has b(M)=r!, not in general
m!/product_i(d_i!). Every homogeneous semisimple factor consists of
copies of one simple. A simple cannot label two distinct factors,
because their forward Hom would be nonzero. Thus each isotypic component
occurs in one step and only its order can vary. In particular m! is
optimal as a bound depending only on length, by taking all d_i=1.
This does not establish optimality for every prescribed multiplicity
vector, or for indecomposable modules.

## Two supported simple types

Over any field, if r<=2 then b(M)<=2 (and b(M)=1 if r=1).
Indeed P(M) has dimension at most two. A segment has just one edge
path from its minimum to maximum. In a polygon a simple edge path
between two vertices follows one of the two boundary arcs. An
increasing path is simple, so there are at most two. Apply the
filtration-to-edge-path injection. Coordinates outside the support
are zero and do not affect this argument.

The nonsplit length-two indecomposable for the quiver 1->2 has two
filtrations: itself and its composition series. Thus 2 is attained
by an indecomposable. It is also attained with multiplicities (2,1):
take the uniserial length-three projective M over the cyclic Nakayama
algebra k(1->2->1)/J^3, with composition factors S,T,S from bottom
to top. Its two filtrations are

```text
0 < soc(M) < M,       0 < rad(M) < M.
```

In each case the length-two factor is a brick and the forward Hom
vanishes. M is not a brick (it has a nonzero noninvertible endomorphism
from top to socle); since (2,1) is primitive, it is not homogeneous.
The full composition series repeats S, so is not a brick chain
filtration. These exhaust its flags. Here the multinomial bound is 3,
whereas the optimal bound for this support is 2.

## Indecomposables cannot attain m! in length at least three

Assume now k is algebraically closed. If M is indecomposable and m>=3,
then b(M)<m!.

If a composition multiplicity exceeds one, this follows immediately
from the multinomial bound. Otherwise pass to a basic algebra by
Morita equivalence. M is a thin representation. As explained in the
[multiplicity-free note](2026-09-05-113811-multiplicity-free-order-cones-and-brick-coarsenings.md),
its submodules correspond to the order ideals of an m-element poset P.
Indecomposability makes P connected: disconnected components of the
nonzero-arrow graph would split the representation.

The submodule polytope has exactly the characteristic vectors of order
ideals as vertices. Indeed each is a vertex already of the ambient
cube. Unit-coordinate paths from 0 to (1,...,1) correspond to permutations
of P, and their visited polytope vertices are precisely their ideal
prefixes.

There are at least two permutations having no nonempty proper ideal
prefix. If P is not a chain, take two different reverse linear
extensions. Their prefixes are upper ideals. A subset which is both
an upper and a lower ideal is a union of connected components, so
connectedness excludes every nonempty proper prefix. If P is a chain,
take two different permutations beginning with its maximum; these
exist because m>=3, and no proper prefix containing that maximum
is a lower ideal.

In the multinomial encoding, the vertices visited by the encoded unit
path recover the original edge path. Consequently at most one of
these two permutations is in the image: both would recover the same
single-edge path from 0 to [M], if that edge exists. The encoding
therefore misses a permutation and b(M)<=m!-1.

This is a strictness result, not an optimal bound for every length.

## The exact maximum in length three

The preceding result gives b(M)<=5 for indecomposables of length three
over algebraically closed fields and tau-tilting-finite algebras.
Equality occurs for the representation with one-dimensional vertex
spaces and identity arrows of the Dynkin quiver 1<-2->3. It is a brick.
Its five filtrations consist of its one-step filtration, the two
two-step filtrations beginning with S_1 or S_3, and the two composition
series which add S_1 and S_3 in either order before S_2.
Thus the indecomposable maxima in lengths 1,2,3 are respectively 1,2,5.

No optimal formula in arbitrary length or arbitrary prescribed
multiplicities is established here. No computation or manuscript edit
was performed.
