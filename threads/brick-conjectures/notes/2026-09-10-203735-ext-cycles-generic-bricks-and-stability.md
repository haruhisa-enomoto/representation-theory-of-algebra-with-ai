# Ext cycles, generic bricks and the limit of stability transport

Date: 2026-09-10T20:37:35+09:00
Agent: /root
Status: proved/agent

## Scope

Let A be a finite-dimensional algebra over a field k. Let
S={B_v:v in V} be a finite semibrick with End_A(B_v)=k. Modules are
left modules. Partition V into disjoint sets I,J and select a connected
bipartite multigraph Q with every arrow directed from I to J. For each
ordered pair select linearly independent classes in Ext¹_A(B_i,B_j),
one for each arrow i→j. Put r=|Q_1|−|Q_0|+1 and assume r≥1.

There is an algebraic family M_λ, λ∈(k*)^r, with the following properties:

- Every M_λ is a brick, and Hom_A(M_λ,M_μ)=0 for λ≠μ.
- Its dimension vector is Σ_v dimvec B_v.
- dim_k Ext¹_A(M_λ,M_λ)≥r.
- There is an infinite-dimensional A-module G with
  End_A(G)=k(t_1,...,t_r), of dimension Σ_v dim_k B_v over that field.
  In particular G is a generic brick.

When k is infinite the finite family already proves brick infinitude,
second brick BT for this A, and infinitely many nonrigid bricks. The
generic construction works over every field. This is a sufficient
configuration criterion, not a proof of a general pool conjecture.

## The extension functor, including infinite multiplicities

Choose cocycle representatives z_a:A→Hom_k(B_i,B_j) for the selected
Ext classes. For any representation V of Q by k-vector spaces, put

F(V)=(⊕_(j∈J) B_j⊗_k V_j) ⊕ (⊕_(i∈I) B_i⊗_k V_i).

Use the diagonal A-actions and off-diagonal blocks z_a⊗V_a. There are
only two layers, so products of two off-diagonal blocks vanish and the
cocycle identity proves associativity. This defines an exact functor.
It is the same extension construction used in the earlier
[rigidity note](2026-09-06-182809-rigid-brick-finiteness-and-extension-configurations.md),
but arbitrary vector-space multiplicities are needed for G.

Here is a direct fullness check in that scope. Any A-map F(V)→F(W)
preserves the sink layer because Hom_A(B_j,B_i)=0. Its diagonal blocks
are id_(B_v)⊗f_v: distinct labels are Hom-orthogonal and each label has
endomorphism ring k. This remains true for infinite multiplicities:
the B_v are finite-dimensional and finitely presented, and a basis
of a multiplicity space identifies its tensor product with a direct
sum of copies of B_v.

The remaining block equations, for each pair i,j, say

Σ_(a:i→j) z_a ⊗ (f_j V_a−W_a f_i) = a coboundary.

All cochain spaces involving A,B_i,B_j are finite-dimensional.
Their linear maps can therefore be tensored with Hom_k(V_i,W_j),
even when V_i,W_j are infinite-dimensional. Projecting to the Ext
quotient and using independence of the selected classes forces every
arrow equation f_j V_a=W_a f_i. The remaining off-diagonal block is
then an A-map between sums of distinct source and sink labels and is
zero. Thus F is fully faithful on arbitrary vector-space representations.
It is exact since its underlying vector-space construction is exact.

Fullness also makes its map on Ext¹ injective. If the image of an
extension splits, its splitting lifts. More generally an equivalence
between two image extensions lifts to an equivalence before applying F.
The map respects Baer sums by exactness.

## Finite-dimensional family

Choose a spanning tree T of the underlying multigraph. Put k at every
vertex, the scalar 1 on each tree arrow, and independent nonzero scalars
λ_1,...,λ_r on the remaining arrows. Call the representation V_λ.

A morphism V_λ→V_μ is a scalar at each vertex. The tree equations
make all scalars equal. A non-tree equation then makes this common
scalar zero if the corresponding parameters differ. Consequently
End_Q(V_λ)=k and Hom_Q(V_λ,V_μ)=0 for λ≠μ. Full faithfulness gives
the same assertions for M_λ=F(V_λ).

Self-extensions of V_λ can be written with k² at each vertex and
arrow matrices

    [ a_e  c_e ]
    [  0   a_e ].

Every assignment c_e is allowed, since Q has no relations. Changing
splittings at vertices changes c_e by a_e(b_source−b_target), up to
the immaterial common sign convention. As all a_e are nonzero and
Q is connected, this change-of-splitting map has rank |Q_0|−1.
Thus Ext¹_Q(V_λ,V_λ) has dimension r. Its image under F is injective,
proving the asserted lower bound for the ambient self-Ext group.

The matrices defining F(V_λ) are polynomial in λ. Thus this is an
algebraic family, not just a collection of abstract extension classes.

## Generic brick

Put K=k(t_1,...,t_r) at every vertex, viewed as a k-vector space.
Tree arrows act by the identity; the other arrows act by multiplication
by t_1,...,t_r. Denote the resulting representation by V_K.

A k-linear endomorphism is, by the tree equations, one common k-linear
operator f:K→K. It must commute with multiplication by every t_i.
It therefore commutes with every polynomial in the t_i and with the
inverse of every nonzero polynomial, because those multiplication
operators are invertible. Hence f is K-linear and is multiplication
by f(1). Conversely every multiplication operator is an endomorphism.
Thus End_Q(V_K)=K as an endomorphism ring over k, not merely after
restricting to K-linear maps. Full faithfulness gives End_A(F(V_K))=K.

The resulting G=F(V_K) has K-dimension Σ_v dim_k B_v and infinite
k-dimension. Its endomorphism ring is a division ring, so it is
indecomposable and has the indicated finite endolength. This verifies
every part of the generic-brick assertion.

## Consequence for the rigidity attack

Over an algebraically closed field, if A has only finitely many nonrigid
bricks, every finite bipartite cut of the Ext¹ multigraph of any semibrick
must be a forest. A cut retains only arrows from a chosen set of labels
to a disjoint chosen set; it does not erase the orientation of all arrows
in the original graph. Parallel arrows already form a multigraph cycle.
This strengthens the earlier two-arrow obstruction by also excluding
alternating cycles of every even length. Together with the earlier
four-leaf construction, the degrees in such a cut are at most three.

A directed cycle in the original Ext quiver does not automatically give
one of these bipartite cycles. Infinite forests and infinite Ext-orthogonal
semibricks remain possible; the latter have already been constructed in
this project. The criterion supplies no global rigidity resolution.

## Explicit limit of stability transport

Over C, let A be the path algebra of the three-arrow Kronecker quiver,
with arrows a,b,c from vertex 1 to vertex 2. For λ∈C*, define a module
of dimension vector (4,4) by

    a = I_4,
    b = diag(0,1,2,3),
    c = diag(0,1,4,9) + E_31 + E_32 + E_41 + λ E_42.

Here E_ij is the matrix with a single 1 in row i, column j; indices
start at 1. A morphism between two such modules has the same matrix
at both vertices because a=I_4. The equation for b makes it diagonal.
The three fixed off-diagonal entries of c equate all four diagonal
entries, and the fourth makes that scalar zero if the parameters differ.
Thus these modules are pairwise Hom-orthogonal bricks.

Every one has a submodule with spaces C e_3 at both vertices, of
dimension vector (1,1). Any weight θ=(θ_1,θ_2) vanishing on (4,4)
also vanishes on (1,1). The strict inequality required for stability
therefore fails. No member of this family is θ-stable for any weight.
This holds even for real weights.

The same matrices with λ=t on K^4, K=C(t), give a generic brick:
commutation with b makes any C-linear endomorphism block diagonal
on the four K-coordinates; the three fixed entries equate those
operators, and the fourth forces commutation with multiplication by t.
Its endomorphism ring is K and its endolength is eight.

This example is an obstruction to transporting stability along the
extension construction. It is not a counterexample to CKW or stable
second brick BT. The same algebra has the θ-stable family of dimension
(1,1) with arrow values (1,u,0), for θ=(1,−1), u∈C. Every such module
has only the sink simple as a nonzero proper submodule. Thus the
existential conclusion of both stability conjectures holds here.

## Canonical implications

Extend Brick Claim 7 with the bipartite-cycle construction, its generic
brick and its forest restriction. The earlier four-leaf result is retained.
The new [campaign](../CAMPAIGN.md) continues without a fixed target.
No pool problem is resolved, no numbered allocation is added, and the
separately allocated campaigns remain excluded.

The constructions are symbolic proofs. No algebra computation or new
data/ artifact is used. The extension functor is classical; publication
novelty of these deductions is not claimed.
