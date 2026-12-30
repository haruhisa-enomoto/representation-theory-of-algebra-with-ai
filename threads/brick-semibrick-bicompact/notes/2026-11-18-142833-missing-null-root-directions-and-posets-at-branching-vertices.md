# Missing null-root directions and posets at branching vertices

Date: 2026-11-18T14:28:33+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be a finite-dimensional basic algebra over an algebraically closed
field. In a [sign orthant with semisimple cross radical](2026-11-18-142409-stable-brick-brauer-thrall-for-three-simples-and-radical-cube-zero.md)
fix a list F_h of mutually extension-orthogonal indecomposables of the
Dynkin first-layer quiver. For its multiplicities m put g(m)=Σ_h m_h g_h,
where g_h is the signed ordinary projective multiplicity vector of F_h.
These vectors belong to a common closed orthant, and every g_h is nonzero.
The remaining matrices form the representation space of the graph with
one arrow per basis element of L_lh and are acted on by Aut(⊕F_h^{m_h}).

**Theorem.** If a connected extended Dynkin residual component supports
infinitely many indecomposable presilting lifts, then g(δ) is missing
from the original two-term silting fan, where δ is its primitive
positive null root. If g(δ) is covered, the dimensions of its
indecomposable presilting lifts have a finite bound obtainable from the
presilting object at g(δ). A Dynkin component has finite type outright.

For any induced star in a simple residual graph, the independent
changes of bases at its branches determine two finite posets of leaves.
There is an open orbit for every multiplicity on the star if and only if
the one-peak Tits form of their disjoint union is weakly positive. In
that case the star has finitely many indecomposable lifts, even without
restricting to its open orbits. Thus an unbounded list in an E-finite
cube-zero example needs a wild component other than a star. Its induced
stars all meet the poset criterion, in particular any selection of
four independent leaves at one vertex must have a nontrivial comparison
between two branches of the same orientation.

## Rational limits of indecomposable g-vectors

For any algebra, a limit of distinct normalized g-vectors of
indecomposable two-term presilting objects lies outside the silting fan.
Indeed a nonzero point of the fan belongs to the relative interior of
the cone of a nonzero basic presilting U. The open homogeneous
neighborhood N_U of that relative interior has the following property:
if a point of the relative interior of the cone of a basic presilting
V lies in N_U, then U belongs to add V. This follows from the defining
torsion inclusions for N_U and the two Bongartz completions. See [Asai,
version 2](https://arxiv.org/abs/1905.02180v2), source lines 2083–2094
and 2525–2550, and the local [quotient fan calculation](2026-11-11-114852-e-finite-socle-derivations-and-stability-wall-coverage.md).
For V indecomposable this requires U≅V. Hence N_U contains at most one
such ray. In particular any rational limit direction supplies a missing
integral vector and an ordinary common-weight stable family. This
argument uses the original algebra and does not require finite type of
its Jasso reduction.

For an indecomposable presilting lift, any representative of its
residual orbit is indecomposable as an ordinary representation of the
residual quiver. A quiver decomposition would lift blockwise to a
decomposition of the differential, with every nonzero block contributing
nonzero terms. There is at most one presilting isomorphism class at a
given ordinary g-vector because it is the open orbit in its affine
matrix space. On an acyclic extended Dynkin component the positive-root
theorem gives q(m)≤1 for the dimension vector of any indecomposable,
with q the ordinary Tits form. This is the needed direction of [Kac's
root theorem](https://doi.org/10.1007/BFb0063236);
the affine form is positive semidefinite with kernel ℝδ. In case of a
consistently oriented cycle the same bound follows from the classification
of a cycle by graded nilpotent Jordan chains and invertible Jordan blocks:
the dimensions of a chain differ by at most one around the cycle,
with at most one rise and one fall, while an invertible block has constant
dimensions. A loop or double edge has the same null-root interpretation.

At unbounded m every normalized subsequential limit therefore belongs
to ℝδ and is positive there. Thus the original rays converge to the
direction of g(δ), which is nonzero by the common orthant. The preceding
argument excludes coverage. For the bound when g(δ) is covered take
the object U for its relative interior and the finite strict linear
inequalities defining N_U. Fix one component vertex h and write
m=tδ+w with w_h=0. On this hyperplane q is positive definite, and
q(w)=q(m)≤1, so w lies in a fixed bounded ellipsoid. For each defining
form ℓ of N_U, orient it so that ℓ(g(δ))>0. Then

    ℓ(g(m)) ≥ t ℓ(g(δ)) − max_{w_h=0, q(w)≤1} |ℓ(g(w))|.

Above the maximum of the resulting finitely many thresholds m maps
into N_U, where only the indecomposable U itself could occur.
If U is indecomposable its g-vector has fixed norm, and the common
orthant bounds Σ m_h by that norm in ℓ¹. This proves the finite bound.

## The orders on the leaves

Restrict multiplicities to the center and the chosen leaves of the
induced star. At center dimension v let V=kᵛ. For each incoming leaf
there is a column map a_i:U_i→V and for each outgoing leaf a row
map b_j:V→W_j. A first-layer morphism between distinct labels can
change the arrows only between two columns or two rows. In either
case the coefficient is a scalar because the arrow lines are simple,
and the multiplicity matrix is arbitrary. The only common neighbor
is the center, so each nonzero operation is an independent elementary
addition on this restricted list. No morphism involving the center
acts on an arrow nontrivially. For columns put i<l when values of
column i can be added to column l. For rows use the analogous order
on the dual columns b_j*. Transitivity follows by composing the two
first-layer morphisms: their action on the same arrow line has
nonzero scalar product. Both directions at distinct labels are
impossible since each first-layer object is an indecomposable brick.
Consequently the effective action is exactly given by the two incidence
matrix groups and the independent center GL(V), with the latter
acting contragrediently on the dual columns.

Set S_i=Σ_{h≤i} im a_h ⊂ V and T_j=Σ_{h≤j} im b_h* ⊂ V*. These
record the column and dual-column data up to redundant generator
spaces. More explicitly, choose at each i a complement in U_i whose
columns give a basis of S_i modulo the sum of its strict predecessor
spaces. Changes of basis and additions from those predecessors set
all remaining columns to zero. Apply the same procedure to b_j*.
The surplus vectors split off as single-leaf objects. For the
minimal sizes, an isomorphism of the S_i and T_j at the center
lifts by these same column operations. Conversely any such flag
configuration is obtained by choosing generators in its successive
quotients. Direct sums of the subspace configurations lift to direct
sums of matrices. Passing from T_j to its annihilator in V produces
the ordinary subspace representation of the disjoint union P of the
column order and the reversed dual-column order.

At leaf multiplicities n_i the dimension of the group before taking
its kernel minus the dimension of all star arrows is

    v² + Σ_i n_i² + Σ_{i<j in P} n_i n_j − v Σ_i n_i.

Order reversal on the row part preserves the comparison term. Since
at least the common scalar stabilizes every nonzero object, open
orbits at all dimensions imply strict positivity of this form on
every nonzero nonnegative integral vector. This is the one-peak
Tits form obtained by adjoining a common greatest element to P.
[Simson, Theorem 3.1](https://www.sciencedirect.com/science/article/pii/002240499390138J)
gives finite type of the corresponding subspace representations, or
equivalently use [Göbel–Simson, Theorem 1.7](https://matwbn.icm.edu.pl/ksiazki/cm/cm75/cm7527.pdf)
on the one-peak poset and the column generator construction. There
are therefore finitely many indecomposable lifts. This also gives
an open orbit in each size, since an irreducible matrix space with
finitely many orbits has an open orbit. If the form fails positivity,
the same dimension count directly gives a missing integral g-vector.
Four incomparable leaves give value zero at v=2 with their four
multiplicities equal to one.
