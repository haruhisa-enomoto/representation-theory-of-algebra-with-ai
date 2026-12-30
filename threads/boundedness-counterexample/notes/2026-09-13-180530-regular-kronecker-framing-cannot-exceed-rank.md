# Regular Kronecker framing cannot exceed the rank

Date: 2026-09-13T18:05:30+09:00
Agent: /root
Status: proved/agent

Let C be the two-arrow Kronecker algebra over any field k, let H be
any finite-dimensional k-algebra, and let L be any finite C–H-bimodule.
Put Γ=[[C,L],[0,H]]. Consider right modules

    U_i=(V_i,M_i,f_i:V_i⊗_C L→M_i),  1≤i≤m,

where the M_i are nonzero and Hom_H(M_i,M_j)=0 for i≠j. Suppose each
V_i is an indecomposable split regular Kronecker module R_(λ_i,l_i),
where λ_i∈P¹(k) and l_i≥1. If every U_i has finite projective dimension
and their direct sum is self-orthogonal, then

    m≤n(Γ)=n(H)+2.

Neither the V_i nor the bimodule L is assumed projective. No bound on
the lengths l_i is imposed. The result covers all indecomposable regular
Kronecker modules when k is algebraically closed, but it does not cover
arbitrary decomposable regular V_i.

## The Hom kernel

Adjunction turns f_j into a C-map V_j→Hom_H(L,M_j); write W_j for
its kernel. A Γ-map U_i→U_j whose H-component is zero is exactly a
C-map V_i→W_j. Off the diagonal every Γ-map has this form by the
assumed H-Hom vanishing. On the diagonal let d_i be the dimension of
the image of End_Γ(U_i)→End_H(M_i). The identity belongs to this
image and M_i≠0, so d_i≥1. Consequently

    dim Hom_Γ(U_i,U_j)=d_i δ_ij+dim Hom_C(V_i,W_j).    (1)

For a finite parameter λ, write R_(λ,l) as (k^l,k^l;I,J_l(λ)).
Every map between two such regular modules has equal vertex matrices;
its image is an invariant subspace of the target Jordan block. Thus
maps into W_j factor through its largest regular submodule, which is
R_(λ_j,k_j) for some 0≤k_j≤l_j. This is the largest J-invariant
subspace contained in the relevant vertex subspace of W_j. It follows
from the Jordan-block intertwining equations that

    dim Hom_C(V_i,W_j) = min(l_i,k_j) if λ_i=λ_j,
                        0 otherwise.                (2)

The same proof with the two arrows exchanged handles λ=∞. All these
calculations are valid over an arbitrary field for split Jordan blocks.

## A positive determinant

Group equal parameters. Each resulting diagonal block of (1) is D+K,
where D is positive diagonal and K_ij=min(l_i,k_j), with k_j≤l_j.
Every principal minor of K is nonnegative. Indeed, order its selected
indices by increasing l_i and subtract each preceding row from the
next, starting at the bottom. Entries below the diagonal become zero:
for j<i, k_j≤l_j≤l_(i−1). The resulting diagonal entries are

    k_1, max(0,k_2−l_1), ..., max(0,k_s−l_(s−1)).

Their product is the principal minor. Expanding det(D+K) by the
diagonal entries of D expresses it as a sum of nonnegative principal
minors multiplied by positive products of d_i. The empty minor supplies
the strictly positive term ∏d_i. Therefore det(D+K)>0, and the whole
Hom matrix is nonsingular over Q.

Self-orthogonality identifies this matrix with the Euler matrix of
the U_i. Their finite projective resolutions factor that matrix
through the n(Γ) indecomposable-projective classes, so its rank is at
most n(Γ). Its rank is m, proving the bound.

## Canonical implications

Nonprojective regular framing over the two-arrow Kronecker algebra
does not evade Boundedness for these Hom-orthogonal old restrictions.
This is separate from claim 107, which assumes projective framing.
It does not settle nonprojective framing over arbitrary hereditary
algebras. The three-arrow example in the
[wild-framing note](2026-09-13-180530-wild-framing-top-ext-obstruction-and-matched-data.md)
has Hom kernel J−I, so the determinant argument really fails there.
