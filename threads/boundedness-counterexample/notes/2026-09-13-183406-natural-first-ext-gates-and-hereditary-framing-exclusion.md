# Natural first-Ext maps exclude the matched framing construction

Date: 2026-09-13T18:34:06+09:00
Agent: /root
Status: proved/agent

## Correction to the active construction

The Hom and Ext calculations in
[the matched-data note](2026-09-13-180530-wild-framing-top-ext-obstruction-and-matched-data.md)
remain correct. Its proposed self-orthogonal realization, however, is
impossible. The missing natural-map isomorphism is obstructed, not an
unresolved matter of choosing a sufficiently good bimodule.

For its particular framing maps, every lift has self-Ext¹ dimension
at least 30. More generally, over a hereditary framing algebra with
at most two simples, at most two equal-class, Hom-orthogonal,
individually self-orthogonal modules over a global-dimension-two old
corner can be made mutually self-orthogonal by triangular lifting.
The framing modules need not have equal classes for this latter bound.

These are construction obstructions, not a proof of universal Boundedness.

## A first-Ext bound without dimension hypotheses

Let C,H be arbitrary finite-dimensional k-algebras, L a finite
C–H-bimodule, and Γ=[[C,L],[0,H]]. Write right Γ-modules as

    U_i=(V_i,M_i,f_i:V_i⊗_C L→M_i).

Let F_j=Hom_H(L,M_j), let g_j:V_j→F_j be adjoint to f_j, and
let Q_j=im g_j. Then

    dim Ext¹_Γ(U_i,U_j)
      ≥ dim ker(Ext¹_C(V_i,V_j)→Ext¹_C(V_i,Q_j))
      ≥ dim Ext¹_C(V_i,V_j)−dim Ext¹_C(V_i,Q_j).       (1)

In particular, self-orthogonality of the lifts requires the displayed
map of first-Ext groups to be injective for every ordered pair.
No finite-pd, heredity, or self-orthogonality assumption on M_i is
needed for (1).

To prove it, take a C-extension 0→V_j→E→V_i→0 whose pushout
along V_j→Q_j splits. Equivalently, there is a C-map E→Q_j
extending V_j→Q_j. Composing with Q_j→F_j and adjoining the map
E→V_i→Hom_H(L,M_i) gives an adjoint framing map on

    (E,M_j⊕M_i).

This is a Γ-extension of U_i by U_j whose H-component splits and
whose restriction to C is the prescribed class. Therefore the image
of the linear restriction map Ext¹_Γ(U_i,U_j)→Ext¹_C(V_i,V_j)
contains the kernel in (1). Taking dimensions proves both inequalities.

For the six wild framing modules from the matched-data note,

    dim Ext¹_C(V_i,V_j)=37,
    dim Ext¹_C(V_i,R_j)=6+δ_ij.

The prescribed top framing has Q_j=R_j. Formula (1) gives

    dim Ext¹_Γ(U_i,U_j)≥31−δ_ij.                    (2)

Thus no change of L, no off-diagonal coupling and no choice of the
old corner can make those particular lifts self-orthogonal. The
previous explicit rejected lift attains this lower bound exactly.

## The hereditary derived constraint

Now suppose C is hereditary, H has global dimension at most two,
the M_i are individually self-orthogonal, and the U_i are mutually
self-orthogonal. For each j put

    F_j^q=Ext_H^q(L,M_j),  q=0,1,2,
    e_ij^q=dim Ext_H^q(M_i,M_j).

The standard derived induction triangle gives

    RHom_Γ(U_i,U_j) → RHom_H(M_i,M_j)⊕RHom_C(V_i,V_j)
      → RHom_C(V_i,RHom_H(L,M_j)) → .               (3)

The C-component of its middle map is induced by the derived adjoint
V_j→RHom_H(L,M_j). This adjoint is the ordinary map to F_j^0
followed by the canonical inclusion F_j^0→RHom_H(L,M_j).

Since C is hereditary, a bounded complex of C-modules is isomorphic
to the sum of its cohomology modules in their cohomological degrees.
One can prove this by splitting successive truncation triangles:
their obstructions lie in Ext^r_C with r≥2. Here this gives

    RHom_H(L,M_j) ≅ F_j^0 ⊕ F_j^1[−1] ⊕ F_j^2[−2].

Under any such splitting the adjoint has no component in either
positive-cohomology term, because Hom_D(C)(V_j,F_j^q[−q])=0
for q>0. Consequently the C-component of (3), in degree one, has
zero projection onto Hom_C(V_i,F_j^1). This naturality fact is what
the earlier dimension-only check did not establish.

Positive self-orthogonality of the U_i makes the middle map in (3)
an isomorphism on every positive cohomology group. Comparing degrees
one, two and three therefore yields

    h_ij:=dim Hom_C(V_i,F_j^1) ≤ e_ij^1,             (4)
    e_ij^2=dim Ext¹_C(V_i,F_j^1)+dim Hom_C(V_i,F_j^2), (5)
    Ext¹_C(V_i,F_j^2)=0.                            (6)

The inequality in (4) follows because only the H-component of degree
one can reach that summand. In particular h_jj=0.

Put z_j=[F_j^1]−[F_j^2] in K_0(C)⊗R. Equations (4)–(6) give

    χ_C([V_i],z_j)=h_ij−e_ij^2 ≤ e_ij^1−e_ij^2,
    χ_C([V_j],z_j)=0.                              (7)

The second equality uses individual self-orthogonality of M_j.

If all [V_i] are equal, the left side of (7) is zero for every i,j.
Hence a necessary condition is

    dim Ext²_H(M_i,M_j)≤dim Ext¹_H(M_i,M_j).          (8)

Both the old matrix J−I+P and the replacement matrix J−I violate
(8) for their corresponding first-Ext matrices. Thus arbitrary
framing maps are excluded for these inputs, even without prescribing
their adjoint images Q_j.

## At most two lifts over a rank-two hereditary framing algebra

Assume additionally that the nonzero M_i have the same class v and
are pairwise Hom-orthogonal. Since they are individually self-orthogonal,

    q=χ_H(v,v)=dim End_H(M_i)>0.

For i≠j, Euler characteristic gives e_ij^2−e_ij^1=q. Thus (7)
provides linear functionals ℓ_i=χ_C([V_i],−) satisfying

    ℓ_j(z_j)=0,      ℓ_i(z_j)≤−q for i≠j.           (9)

Suppose m≥2. The functional ℓ=−Σ_iℓ_i is strictly positive on
every z_j. In the affine hyperplane ℓ=1, each normalized vector
z_j/ℓ(z_j) is a distinct exposed vertex of their convex hull:
ℓ_j vanishes there and is strictly negative at all the other
normalized vectors. These vectors lie in a space of affine dimension
at most n(C)−1. When n(C)≤2, that space is a point or a line and
has at most n(C) vertices in a finite convex hull. Therefore

    m≤n(C)  when n(C)≤2.                            (10)

This argument does not assume the virtual classes z_j are positive
dimension vectors; the functional ℓ itself supplies the required
pointed section. Nor does it assume equal framing classes. If the
[V_i] are equal, (9) already contradicts m≥2 for any n(C).

## Consequences for further constructions

The previous common-tail and projective-head data cannot yield the
desired six lifts. Finding a module N with the stated Ext dimensions
would not repair the first-Ext failure (2). The numerical data are
retained as a checked example of why matching triangle dimensions
does not imply that its natural maps can be isomorphisms.

Changing only the dimension vectors over a two-simple hereditary
framing algebra also cannot work for these old restrictions, by (10).
A new framing construction must change the old restrictions or use
a different framing category, and it must pass (1) before higher-Ext
cancellation is investigated. A nonhereditary algebra is not by itself
an escape: keeping V_i,Q_i with the same obstructed first-Ext dimensions
still invokes (1).
