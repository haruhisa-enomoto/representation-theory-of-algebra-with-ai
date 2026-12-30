# Dual-number framings and their extension boundary

Date: 2026-09-10T00:55:36+09:00
Agent: /root

Status: proved/agent. These are structural results about the current
AUS-047 construction, not a bound on its almost split middle terms.

## A finite classification with a fixed additive old part

Let B be a finite-dimensional algebra over any field k, and let N be a
finite right B-module with End_B(N)≅D=k[ε]/(ε²). Write A=B[N]. Describe
an A-module by (V,Y,f), with V a finite k-space, Y a right B-module and
f:V→Hom_B(N,Y) a linear map. The following is a complete list of the
indecomposable A-modules whose restriction Y belongs to add N:

| New space V | Old part Y | Framing f |
|---|---|---|
| k | 0 | 0 |
| 0 | N | 0 |
| k | N | 1↦1_N |
| k | N | 1↦ε |
| D | N | identity D→End_B(N) |

In the last row D denotes its underlying two-dimensional k-space at the
new vertex. These five modules are pairwise nonisomorphic, including the
two with dimension one at the new vertex and old part N.

To prove completeness, first split off ker f at the new vertex; it gives
copies of the first module. For the remaining summand identify V with
its image in Hom_B(N,N^r)=D^r. Isomorphisms of the old part act through
GL_r(D), and a change of basis in V does not alter its image.

Identify D^r=k^r⊕εk^r. Let W⊆k^r be the image of V modulo εk^r, and
write V∩εk^r=εU for a subspace U⊆k^r. Choose a linear lift h:W→k^r
such that

    V={w+εh(w)+εu : w∈W, u∈U}.

Extend −h to an endomorphism T of k^r. The invertible matrix 1+εT
takes this subspace to W⊕εU. A basis adapted to W∩U, then to
complements in W and U, and finally to k^r, makes W and U coordinate
subspaces simultaneously. On each coordinate the framing subspace is
exactly one of 0, k·1, k·ε, D. This is a direct-sum decomposition of
the original A-module into modules from the table.

The first and third modules have endomorphism ring k. The other three
have endomorphism ring D: for the fourth, the condition on an
endomorphism (a,g), with a∈k and g=λ+με∈D, is gε=εa, hence a=λ;
for the fifth its new-vertex map is determined by postcomposition with
g. Thus all five endomorphism rings are local. The old parts and the
new-vertex dimensions separate all but the third and fourth modules.
Their framing lines are distinguished by whether they contain a unit
of D, a property preserved by multiplication by D×.

## Why this does not close the candidate

Use the old algebra B and the module N from the
[20-dimensional construction](2026-09-09-234340-twenty-dimensional-two-middle-candidate.md).
The subcategory just classified is not extension-closed. In fact there
are indecomposable old modules N_r, for every r≥1, filtered by r copies
of N, with N_1=N and N_r∉add N for r≥2.

Here is an explicit construction and proof over every field. Let J be
one nilpotent Jordan block on k^r, with Je_1=0 and Je_i=e_(i−1) for
i>1. At vertex a take two copies u(k^r) and s(k^r), and at vertex b
take w(k^r). The only nonzero arrow actions are

    u(z)x_(0,0)=s(z),
    w(z)x_(1,1)=s(z),
    w(z)x_(2,1)=s(Jz).

All products of two old arrows act as zero, so every defining relation
of B is satisfied. The Jordan flag span(e_1,...,e_j) gives the claimed
filtration, with successive factors N. Every endomorphism has the form

    u(z)↦u(Cz)+s(Dz),
    s(z)↦s(Cz),
    w(z)↦w(Cz),

where C commutes with J and D is arbitrary. The map from this
endomorphism ring to the centralizer of J, sending the displayed map
to C, is surjective with square-zero kernel. The centralizer is
k[J]≅k[t]/(t^r), a local ring. Its square-zero extension is local as
well, proving that N_r is indecomposable. For r≥2 the action of
x_(2,1) is nonzero, whereas it vanishes on every object of add N.
Thus N_r does not belong to add N. In particular N_2 gives a nonsplit
self-extension of N outside that additive subcategory.

The framings on these modules can also be described explicitly. Every
map N→N_r has the form

    u↦u(c)+s(d),   w↦w(c),   s↦s(c),

with c∈ker J and arbitrary d∈k^r. Consequently

    dim_k Hom_B(N,N_r)=r+1.

Under precomposition by ε, the parameter pair (c,d) goes to (0,c).
Therefore Hom_B(N,N_r)≅D⊕k^(r−1) as a right D-module, where ε acts
as zero on the k summands. This supplies an explicit family of old
parts outside the finite classification and describes all possible
framing maps to each one.

## Scope and canonical implications

Both results above are analytic proofs; they require no finite-field
calculation or new literature input. The finite classification concerns
module isomorphism classes, not the middle terms of almost split
sequences in the ambient category. Those middle terms need not have
old part in add N. Even closure under extensions already leaves the
classified family, as the N_r construction shows.

Thus this closes the fixed-additive-part classification and identifies
an explicit obstruction to extending it by closure. The candidate's
global assertion α(A)≤2, AUS-047 and the renewed campaign goal remain
unresolved. No allocation or resolution count changes.
