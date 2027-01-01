# What 2-cluster tilting would induce on the two hereditary factors

Date: 2027-01-01T06:21:38+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

## Statement

Use finite left modules over an algebraically closed field k.
Let H=kQ, K=kQ′ be path algebras of finite connected acyclic
representation-infinite quivers and let Λ=H⊗ₖK. Assume Q′
is bipartite with every arrow directed from a source to a
sink. View a Λ-module R as a representation of Q′ in mod H
with entries R_i. Suppose C is a 2-cluster tilting subcategory
of mod Λ, and put

    F_i = add{R_i : R∈C}.

Let K₀ˢ denote the split Grothendieck group, with one free
generator for each indecomposable isomorphism class.

**Theorem.** The following conditions are necessary.

1. Every F_i is functorially finite and contains all
   preprojectives and preinjectives of H. Every H-module
   has a right F_i-approximation which is epic with kernel
   in F_i and dually a monic left approximation with
   cokernel in F_i.
2. Vertex evaluation induces an **isomorphism**

       K₀ˢ(C) → ⊕_i K₀ˢ(F_i),             R ↦ ([R_i])_i.        (1)

   In the inverse matrix, each fixed row is sign-coherent
   on columns indexed by source vertices, and separately
   on columns indexed by sinks. Sign-coherent means that
   all its entries there are nonnegative or all nonpositive.
3. For each indecomposable H-module M let Ω_M be the vertices
   i for which M∈F_i. Define R^M by taking multiplicity
   spaces of M in R_i and using the arrow maps modulo the
   radical of mod H. Equivalently take Hom_H(M,R_i) modulo
   its radical. Then

       T_M=add{R^M : R∈C}

   is a **tilting family** on the full subquiver on Ω_M:
   it is rigid, of finite type, with exactly |Ω_M|
   indecomposables. Its dimension vectors form an integral
   basis there. For every nonprojective M,

       Hom_K(T_M,T_{τ_H M})=0,                                  (2)

   where all representations are extended by zero to Q′.

Thus regular restrictions of the objects of C must supply
whole finite tilting families on their supports, with
successive supports and choices correlated by (2). The
assertion is symmetric when Q is also bipartite. We do not
deduce existence or nonexistence of C from these conditions.

## Vertex approximations

Let P_i and I_i be the projective and injective of K at
vertex i. For any H-module M the functor R↦Hom_H(R_i,M)
is represented on mod Λ by M⊗I_i, and R↦Hom_H(M,R_i) by
M⊗P_i, with the corresponding variance. Take a right
C-approximation

    0 → C₁ → C₀ → M⊗I_i → 0.

It is epic since C contains the projectives, and its kernel
is in C by the first Ext test. Evaluation at i gives a right
F_i-approximation of M by the adjunction, since (I_i)_i=k.
The dual argument gives the left approximation. The tensor
formula for preprojectives and preinjectives and the
[coherence note](2027-01-01-025245-representation-dimension-from-one-sided-graded-coherence.md)
give their inclusion in every F_i. Indeed for each index
m≥0 the full sum of the K-preprojectives in that index is
nonzero at every vertex by invertibility of the twist on
dimension vectors. The same holds for the preinjectives.

If i is a source and M∈F_i, then I_i is the simple at i,
and at i the displayed sequence splits by the approximation
property. At all other vertices it is an isomorphism
between the two C terms. Thus [C₀]−[C₁] maps to the
basis vector for M at i for indecomposable M. For sinks
use the dual sequence with P_i. This proves surjectivity
of (1).

## Rigidity and arrow maps

For any R,S∈C consider the two maps

    δ_h : ⊕_i Extʰ_H(R_i,S_i) → ⊕_{a:i→j} Extʰ_H(R_i,S_j)

for h=0,1. They are the differences of the actions by
the arrows of R and S on either side. The first is onto
and the second is injective. Indeed resolve R by the
vertex and arrow terms

    0 → ⊕_{a:i→j} R_i⊗P_j → ⊕_i R_i⊗P_i → R → 0

and apply Hom_Λ(−,S), using the adjunction on Ext by
resolving each coefficient over H. The missing group
between the two maps is Ext¹_Λ(R,S)=0.

To prove injectivity in (1) suppose R,S∈C have the
same vertex modules up to isomorphism. Fix the modules
at the vertices. The space of all arrow tuples is
affine, and the product of the H-linear automorphism
groups at the vertices acts on it. At the tuple for
R the infinitesimal action is δ₀ for R,R. Its
surjectivity makes the orbit open, since the group
is smooth, being open in the product of the endomorphism
spaces. Likewise the orbit of S is open, hence it is
the same orbit. Thus R≅S. Applying this after collecting
positive and negative terms of any relation proves
the isomorphism.

## Signs

Use minimal right approximations in the source sequences
above. Both C terms then determine the signs of the
corresponding column without cancellation, as we now
show. Let X=M⊗I_i, Y=N⊗I_j for sources i,j and
M∈F_i,N∈F_j. Write f_X:C₁(X)→C₀(X), and similarly
for Y. Every map C₁(X)→C₀(Y) is a sum of a map
factoring across f_X and one factoring through f_Y.

Indeed compose it with C₀(Y)→Y. The resulting map
C₁(X)→Y extends to C₀(X), since it is just an H-map
at j and f_X is split monic there. Lift that extension
to C₀(Y) using the approximation. Subtracting the
restriction, the difference factors through f_Y as
claimed. Now f_X and f_Y are radical by minimality,
so C₁(X) and C₀(Y) have no common indecomposable. This
proves the source signs, and the sink assertion follows
dually.

## Multiplicity spaces and Auslander–Reiten translation

Taking multiplicities modulo the radical maps δ₀ onto
the analogous arrow differential of R^M and S^M over k.
Indeed all linear maps on a prescribed multiplicity
block lift to H-linear maps, and passage to that block
modulo the radical respects composition. Consequently
the latter differential is onto. Its cokernel computes
Ext¹_K(R^M,S^M), so T_M is rigid.

Every finite rigid sum of representations of a quiver
without relations has linearly independent dimension
vectors of its distinct indecomposable summands. This
follows by the same open-orbit proof as for (1), now
with vector spaces at the vertices. Thus T_M has at
most |Ω_M| indecomposables. By taking the M-block of
(1), their dimensions generate every standard basis
vector on Ω_M over the integers. This proves the
assertions on T_M, including the usual tilting count
for a hereditary algebra on that support.

For (2), use a nonzero almost split extension

    ε∈Ext¹_H(M,τ_H M).

Its pullbacks or pushouts along radical maps into M
or out of τ_H M are zero, respectively, by the almost
split properties. Given a morphism g:R^M→S^{τ_H M},
choose direct sum decompositions at the vertices and
insert g_i times ε as the M,τ_H M block of
Ext¹_H(R_i,S_i), zero elsewhere. Its image under
δ₁ is zero, because all radical terms vanish on ε
and the remaining blocks are the arrow equations for
g. Injectivity of δ₁ implies g=0. This proves (2).


## A consequence at a source

At every source i and R∈C the map

    R_i → ⊕_{a:i→j} R_j

is split monic on any direct summand M of R_i for
which M belongs to τ_H F_i, meaning M≅τ_H N for a
nonprojective indecomposable N∈F_i. More precisely the
inclusion followed by the displayed map admits a
retraction onto that copy of M. Thus every such M also
occurs in some F_j for a neighboring sink j.

Indeed take S∈C and use injectivity of δ₁ for S,R,
restricting its domain to vertex i. At a source this
gives injectivity of

    Ext¹_H(S_i,R_i) → ⊕_{a:i→j} Ext¹_H(S_i,R_j).

Take a summand N of S_i and use Auslander–Reiten
duality over H, where maps through injectives into
τ_H N are zero by the hereditary trichotomy. Thus every
map R_i→τ_H N extends along the displayed source map.
Apply this to the projection onto M. At sinks the dual
statement holds.
