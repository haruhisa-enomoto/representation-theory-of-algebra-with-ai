# Colliding canonical parameters remain nondomestic

Date: 2026-09-13T21:39:46+09:00
Agent: /root
Evidence: proved/agent

Let k be algebraically closed. Consider the quiver with source s, sink t,
four intermediate vertices u₁,…,u₄, and arrows a_i:s→u_i and b_i:u_i→t.
For λ∈k define A_λ by the relations

`b₃a₃ = b₁a₁ + b₂a₂`,

`b₄a₄ = b₁a₁ + λ b₂a₂`.

Compositions here are written as compositions of linear maps, rightmost
first. These algebras form a flat family of dimension 16. Every fiber is
nondomestic, including λ=0 and λ=1. Thus colliding these canonical
parameters cannot refute FDA23-068 for any domesticity bound.

For λ∉{0,1}, this is the standard canonical family of weights (2,2,2,2).
The distinct-parameter hypothesis in the canonical classification does
not cover the collision fibers. The argument below treats every λ
directly and does not claim a full tame/wild classification at collisions.

## Flatness

The quiver has no paths of length three. The two displayed relations are
independent for every λ because the coefficients of b₃a₃ and b₄a₄
form an identity matrix. A common basis consists of the six vertex
idempotents, eight arrows, and the paths b₁a₁,b₂a₂. All multiplication
constants in this basis are polynomial in λ. This gives a morphism
A¹→alg(16), with free rank-16 algebra over k[λ].

## Four factorizations of a matrix pencil

Fix integers l≥0 and h≥1. Put W=k^h⊕k^h, V=W^(l+1), and T=W^l.
Define X,Y:V→T by

`X(w₀,…,w_l)=(w₀,…,w_(l−1))`,

`Y(w₀,…,w_l)=(w₁,…,w_l)`.

For l=0 these are the zero maps W→0. Set F₁=X, F₂=Y,
F₃=X+Y, and F₄=X+λY. Each F_i is surjective with kernel isomorphic
to W. Explicit kernel identifications are

- ι₁(w)=(0,…,0,w);
- ι₂(w)=(w,0,…,0);
- ι₃(w)=((-1)^l w,…,−w,w);
- ι₄(w)=((-λ)^l w,…,−λw,w).

At l=0 all four identifications are the identity.

For z∈k let J_h(z) be one h×h Jordan block. Choose the following
h-dimensional subspaces of W:

`H₁=k^h⊕0`, `H₂=0⊕k^h`,

`H₃={(v,v):v∈k^h}`, `H₄(z)={(v,J_h(z)v):v∈k^h}`.

Put K_i=ι_i(H_i), using H₄(z) for i=4, and U_i=V/K_i.
Define a representation M(l,h,z) by the spaces V at s, T at t,
U_i at u_i, with a_i the quotient map V→U_i and b_i induced by F_i.
Both defining relations hold because b_i a_i=F_i.

## Endomorphisms and distinct parameters

A pair of maps S:V→V and R:T→T satisfying

`RX=XS` and `RY=YS`

must have S=diag(C,…,C) and R=diag(C,…,C) for one C∈End_k(W).
For l=0 this simply says S=C. For l≥1, compare the block rows of the
two equalities: RX=XS forces the first l rows of S to be [R | 0],
while RY=YS forces the last l rows to be [0 | R]. Their overlap
makes each block diagonal constant; the zero boundary columns make
all off-diagonals zero. This also proves the assertion for morphisms
between two members of the construction with fixed l,h.

Since each a_i is surjective, an endomorphism of M(l,h,z) is uniquely
determined by such S,R, and it exists precisely when C preserves the
four H_i. Preserving H₁,H₂ forces C=diag(D,E); preserving H₃ forces
D=E; preserving H₄(z) then says DJ_h(z)=J_h(z)D. Therefore

`End(M(l,h,z)) ≅ k[J_h(z)] ≅ k[ε]/(ε^h)`.

This ring is local, so M(l,h,z) is indecomposable. An isomorphism
M(l,h,z)≅M(l,h,z′) similarly requires an invertible D intertwining
J_h(z) and J_h(z′), which forces z=z′. Thus every fixed pair l,h
gives infinitely many nonisomorphic indecomposables.

## Arbitrarily many dimension vectors in one dimension

The dimension vector of this family is

`dim V=2h(l+1)`, `dim T=2hl`, `dim U_i=h(2l+1)`.

Its total dimension is 6h(2l+1). Given L≥1, let N be the least common
multiple of 1,3,…,2L−1. For each l=0,…,L−1 use h=N/(2l+1).
These give L distinct dimension vectors, each of total dimension 6N:

`(dim V,dim T,dim U₁,…,dim U₄)=(N+h,N−h,N,N,N,N)`.

Each of these vectors supports infinitely many isomorphism classes by
the preceding construction. On the other hand, a polynomial family
free of rank 6N over k[z] has a single dimension vector: each vertex
idempotent cuts out a finitely generated projective k[z]-module of
constant rank. A list of fewer than L polynomial families cannot cover
these L dimension vectors up to finitely many exceptions. Thus, whenever
μ_(A_λ)(6N) is finite, it is at least L. As L is arbitrary, no uniform
domesticity bound exists for any λ.

## Source and campaign boundary

The canonical presentation, including its restriction to pairwise distinct
nonzero parameters, is checked in Lenzing–de la Peña, *Extended canonical
algebras and Fuchsian singularities*,
[arXiv:math/0611532v1](https://arxiv.org/abs/math/0611532v1), source lines
472–518 in
`references/items/arxiv/math-0611532v1/source/arxiv-source.tex`.
The collision result and all module arguments above are agent proofs;
no classification theorem with failed parameter hypotheses is invoked.

This is the second substantive turn on FDA23-068. It excludes this
entire explicit one-parameter family, rather than checking a finite
sample of modules. There is still no candidate domestic special fiber
with accumulating fibers outside a fixed domesticity bound. The next
turn must conduct the three-turn review; this obstruction does not
reset or extend that window. FDA23-068 remains unresolved, and the
Atlas total remains 13/70.
