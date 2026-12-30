# Pairing first regular Ext on opposite sides

Date: 2026-11-18T09:33:51+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Let A be a finite-dimensional algebra over a field, and use finite
modules. Grade is the first nonvanishing degree of regular Ext,
including Hom, and is infinite if all degrees vanish. Put g≥1.
If a left module T and a right module C both have grade at least g,
there is an isomorphism

    Hom_right(C, Ext^g_left(T,A)) ≅ Hom_left(T, Ext^g_right(C,A)).       (1)

For simple T a nonzero map on either side gives an embedding of T into
a finite left module of projective dimension exactly g. Thus a
counterexample to symmetry must have a left simple of finite positive
grade g whose first regular Ext receives no nonzero map from any right
module of grade at least g. Every right simple in the socle of this
Ext has strictly smaller grade. This sharpens the failure of Gélinas's
first non-trivial grade condition in [claim 82](2026-11-18-091820-finite-grade-simples-and-infinite-delooping.md):
that condition asks whether the entire first Ext has grade at least g.

## The pairing and the embedding

Write * for the ordinary regular dual on either side. Take a finite-termwise
right projective resolution P of C. The grade assumption gives an exact
sequence of left modules

    0 → P_0* → ⋯ → P_g* → L → 0,
    L = coker(P_(g−1)* → P_g*).

Write E=Ext^g_left(T,A). Computing Hom_left(T,L) by dimension shifting
along this sequence gives

    Hom_left(T,L) ≅ ker[Ext^g_left(T,P_0*) → Ext^g_left(T,P_1*)]
                  ≅ Hom_right(C,E).                                    (2)

In the first equality the terms Ext^i_left(T,P_j*) vanish for i<g.
In the second, for every finite right projective P_j one has
Ext^g_left(T,P_j*)=Hom_right(P_j,E), by finite projective duality.
The map L→P_(g+1)* induced by the next differential has kernel
Ext^g_right(C,A). Every map T→L lands in this kernel since
Hom_left(T,P_(g+1)*)=0. This proves (1). If T is simple a nonzero
map embeds it into L. Grade ≥g precludes any nonzero map from T
to a module of projective dimension <g, by the same dimension
shifting. Hence pd L=g. In particular any simple right submodule
of E has grade ≤g: a module C of grade >g has zero right side in (1).
If one such right simple has grade g, (1) pairs it back to T on the
opposite side.

## Necessity for embeddings in dimensions one and two

For g=1,2 and a left simple T of grade g, existence of a nonzero map
C→E from a right module of grade ≥g is also necessary for embedding
T in a module of pd ≤g. To see this, take an embedding T→M and a
left projective resolution of M of length g with terms F_0,…,F_g.
Put C=Ext^g_left(M,A). Dimension shifting as above gives

    Hom_left(T,M) = ker[E ⊗_A F_g → E ⊗_A F_(g−1)] = Hom_right(C,E).   (3)

The last equality uses the presentation F_(g−1)*→F_g*→C→0.
It remains to check grade C≥g. The dual of that presentation gives
C*=ker(F_g→F_(g−1))=0. This suffices when g=1.

For g=2 put K=ker(F_1*→F_2*) and take a projective epimorphism
P→K. The presentation extended by P computes Ext¹_right(C,A)
as ker(F_1→P*)/im F_2. An element in this kernel is annihilated
by every functional in K, in particular by all functionals coming
from F_0*. Since functionals separate points of F_0, the element
lies in ker(F_1→F_0)=im F_2. Thus Ext¹_right(C,A)=0.

At g=1 this is a finite test on E itself. Starting with E, repeatedly
replace the module H by the intersection of the kernels of the maps
H→A until it stops changing. Its dimension strictly decreases at
every nonstationary step. The terminal module U is the largest
submodule of E with U*=0: such a submodule lies in every successive
kernel. Any image of a module C with C*=0 also has zero regular dual.
Thus T embeds in a module of pd one exactly when U≠0. In that case
one may use L=coker(P_0*→P_1*) from a projective presentation of U.

## Why a larger projective dimension can be necessary

Take the path algebra over any field of the quiver with arrows
a:1→2, b:4→2 and d:2→3, modulo all paths of length two. Work with
right simples S_i and concatenate paths left to right. Every simple
has pd at most two by its projective-cover resolution, with pd S_1=2.
For S_1 one has Hom_right(S_1,A)=0 and Ω S_1=S_2. Evaluation at a
generator gives Hom_right(S_2,A)=ka⊕kb, while the restrictions
from e_1 A span ka. Consequently Ext¹_right(S_1,A) is the simple
left module at 4. This module embeds into A (the vertex 4 is a
source), so none of its nonzero submodules has zero regular dual.
Formula (3) shows that S_1 embeds in no module of pd one. It does
embed in a module of pd two, namely itself. Taking the opposite
gives the left-module convention used above. In particular a field
hypothesis alone cannot guarantee an embedding with pd equal to
grade, even for algebras of global dimension two. The symmetry
criterion from claim 82 allows larger finite projective dimensions.

## Canonical implications

Claim 83 records the pairing, the embedding criterion and the
strictly smaller grades of the right socle types in a counterexample.
