# A smooth Newton polytope for every finite torsion lattice of a length category

Date: 2026-12-31T21:51:28+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent. No independent audit or owner check.

Here is the finite case of [ENO-029](../QUESTIONS.md#eno-029).
Let A be any essentially small abelian length category with
m < ∞ torsion classes. The simple types are in bijection with
the atoms of the torsion lattice, by taking the classes filtered
by each simple. Write n for their number and Γ = K₀(A) for the
composition lattice. The zero category gives a point, so assume
n ≥ 1. There are finitely many bricks by
[Claim 41](2026-12-23-120251-neighborhoods-of-bricks-and-inclusion-of-wide-and-ie-classes.md).
For one B of each brick type put

    P = Σ_B conv { [L] | L ⊆ B }    in Γ ⊗ ℝ.

**Theorem.** P is a full-dimensional smooth lattice polytope.
Its nonempty faces ordered by inclusion are the wide torsion
intervals ordered by containment. The dimension for [t,u] is
the number of simple types of u ∩ t^⊥. The vertices are

    p(t) = Σ_B [r_t B]

with r_t the torsion radical. Orienting edges by increasing
coordinate sum gives the Hasse diagram directed by inclusion.
On a cover t < u with brick label B the primitive direction is
[B]. In particular the primitive directions out of each vertex
form an integral basis.

Each brick satisfies

    [B:S] ≤ R = (1 + 3mn)^m     for every simple S,    ℓ(B) ≤ nR.

There is no linearity hypothesis. In the basic finite-dimensional
algebra case the bounds for the common annihilator quotient in
[Claim 63](2026-12-31-213950-uniform-size-bounds-from-a-finite-torsion-lattice.md)
hold with D = m R², improving m R^(n+1).

## Sources and strategy

We use Sentieri, [arXiv:2607.15991v1](https://arxiv.org/abs/2607.15991v1),
source wide_subcategories_finite_bricks.tex, lines 244–273,
321–375, 539–580, 614–629 and 718–732. The brick labelling of
covers and the wide interval of a cover are recalled there from
the literature. The exchange theorem there (thm:full-mutation-labels)
applies to each cover because every torsion pair in brick-finite
type is widely generated and widely cogenerated. The point we
need is the short exact sequence for each matched label, including
a possible change of sign. We give the details of the resulting
integral change of basis below.

For context compare the heart fan of Broomhead, Pauksztello,
Ploog and Woolf, [arXiv:2310.02844v2](https://arxiv.org/abs/2310.02844v2),
fan.tex, lines 1160–1191 and 1645–1669, and the finite-algebra
precedents in the [convex body construction](../../brick-semibrick-bicompact/notes/2026-11-28-121645-a-convex-body-for-torsion-classes-and-wide-intervals.md).
The proof here uses exchange and the [interval criterion](2026-12-31-215128-which-torsion-intervals-are-recovered-from-subobject-polytopes.md)
directly in the composition lattice. For the size estimate we
adapt [the planar bound for g-matrices](2026-12-31-213950-uniform-size-bounds-from-a-finite-torsion-lattice.md#bounding-both-bases)
without using an algebra or projectives.

## Integral bases from label exchange

At a torsion class u sign each incident label by taking its
composition class for a lower neighbour and its negative for
an upper neighbour. At the top these are precisely the classes
of the simples. For a cover t < u labelled B the category
u ∩ t^⊥ is Filt(B), and B changes sign. Consider all the
other labels at u.

* A lower label U different from B is outside Filt(B), since
  distinct lower labels are Hom-orthogonal and nonzero objects
  of Filt(B) have a subobject B. Its matched lower label T at
  t occurs in 0 → M → T → U → 0 with M ∈ Filt(B).
* For an upper label V there is a map V → M with M ∈ Filt(B).
  Either it is epic with kernel K the matched upper label at t,
  or it is monic with cokernel C the matched lower label at t.
  Thus the new signed class in either case is −[V] + [M].

The matching is a bijection. Writing y for the signed basis at u,
and using b for the index of B, the list at t is

    y'_b = −y_b,        y'_j = y_j + a_j y_b      (j ≠ b),       (1)

where a_j ≥ 0 is the multiplicity of B in M. This is unimodular.
Descending from the top gives an integral basis at every vertex.

## Strict separation

Let C_u in the dual space consist of weights nonnegative on all
signed labels at u. By (1), on the hyperplane θ(y_b) = 0 the two
cones for the cover agree, in a common facet with their interiors
on opposite sides. Every facet is paired in this way.

Off the finitely many label hyperplanes the number of interiors
containing a point is constant. Indeed two such points can be
joined by a polygonal path crossing hyperplanes transversely
one at a time and avoiding intersections of distinct hyperplanes,
by perturbing intermediate vertices. At each crossing, facets
through the crossing point come in the opposite pairs just
described, including when several pairs lie on the same
hyperplane. Each pair contributes zero change to the count.
For n = 1 the statement is immediate. A weight strictly positive
on every simple lies only in the top cone, since any other
class has an upper neighbour. Thus the constant is one.

Every brick B labels a cover. For completeness set j = tors(B).
Every nonzero map from an object of j to B is epic, by filtering
the source by quotients of finite sums of B and taking the first
nonzero restriction. It induces a nonzero map from a filtration
factor to B, which is epic since B is a brick. Hence every
proper torsion subclass of j is contained in t = j ∩ {}^⊥B.
This gives a cover t < j, and B ∈ j ∩ t^⊥ forces B to be its
label. Indeed a brick filtered by one brick D must be D, since
otherwise a quotient and a subobject D give a nonzero noninvertible
endomorphism.

Now choose an integral weight in the interior of C_u off the
hyperplanes. For any such generic weight θ let s consist of
objects having strictly positive value on all nonzero quotients.
Its perpendicular consists of objects with nonpositive value
on all subobjects, by the [maximizer argument](2026-12-31-215128-which-torsion-intervals-are-recovered-from-subobject-polytopes.md#the-faces-of-a-fixed-weight).
All lower labels at s lie in s and all upper labels in s^⊥,
and no brick has zero value. Thus θ is interior to C_s, whence
s = u by the count. All nonzero objects of u^⊥ have strictly
negative value by brick filtrations. This proves (1) of the
[interval criterion](2026-12-31-215128-which-torsion-intervals-are-recovered-from-subobject-polytopes.md#the-criterion) for every singleton
torsion interval. In particular every wide interval is recovered.

## Faces, edges and normal cones

The simple segments ensure full dimension. The interval criterion,
applied to the finite family of all bricks, identifies the faces,
vertices and their incidences as asserted. For the dimension, every
maximizer L at a brick X contains r_t X, and L/r_t X lies in
W = u ∩ t^⊥. Indeed it is a quotient of L ∈ u and a subobject
of X/r_t X ∈ t^⊥. Thus all face directions lie in the span of
the classes of W. Conversely for any simple B of W both 0 and
[B] maximize at B. Vary just this summand. These directions
are independent by the interval criterion.

The vertices on a face are the classes in its interval. Hence
an edge corresponds to a cover and every cover gives an edge
by the dimension formula. For a cover t < u with label B, the
successive radical quotients r_u X/r_t X lie in Filt(B), and
for X = B the quotient is B itself. Thus p(u) − p(t) is a
positive multiple of [B], which is primitive by the basis
property. This proves the orientation and smoothness. It also
identifies C_u with the maximizing normal cone at p(u), since
a functional maximizes there exactly when it is nonpositive on
all outgoing edges. In particular the cones form a complete
smooth fan.

## Uniform size

Write v_i for the dual rays to a signed basis y_i. Across (1)
the changed ray satisfies

    v_b + v'_b = Σ_{j ≠ b} a_j v_j.

Fix j ≠ b and project the cones containing the common face
spanned by all v_i with i outside {b,j}, modulo its span. This
is a complete smooth two-dimensional fan. In fact the face
spans a direct summand of the lattice, and projected generators
of each incident chamber form a basis. Completeness and the fan
intersection property follow by adding small multiples of lifts
to a relative interior point of the face. A sufficiently small
perturbation only meets cones containing the face, and a vector
in a projected cone lifts in this way into that cone by absorbing
the component in the face span. There are at most m chambers.

For consecutive primitive rays x,y,z of this planar fan write
x + z = a(y)y. All such coefficients are nonnegative by (1)
and projection, including a_j for this wall. Their sum is
3 times the number of rays minus 12. Here is an elementary
verification. Inserting p + q between consecutive rays p,q
preserves smoothness and the sum of 3 − a(y) over all rays,
since the new coefficient is one and the neighbours each gain
one. One can insert any prescribed primitive ray by such steps.
For a ray sp + tq interior to the sector, s,t positive coprime
integers, each step is subtraction of the smaller coefficient
from the larger or terminates at equality. Refine to contain
both signs of each of two basis vectors. The refined fan can
also be obtained from these four axes by insertions. Indeed
any nontrivial smooth subdivision of a basis quadrant p,q
contains p + q, since otherwise p + q would be a positive
integral combination of consecutive rays and coordinate sum
two would force the original p,q. Recurse on both sides.
The four-axis sum is 12, proving the identity.

In particular a_j ≤ 3m. Starting at the top, at most m − 1
exchanges suffice, each increasing the maximum absolute entry
of a basis by a factor at most 1 + 3mn. For n = 1 there is
only a sign change. This bounds all composition multiplicities
of bricks by R since every brick is a label.

Finally, over a basic finite-dimensional k-algebra, Claim 63
bounds v_i(B) = dim_{End(B)} B e_i by R. Put d_i = dim_k End(S_i).
The summand per brick in its common annihilator argument has
dimension d_i [B:S_i] v_j(B) = d_j [B:S_j] v_i(B). This is now
at most R² min(d_i,d_j). There are at most m bricks, giving
D = m R² in all the stated quotient bounds. The larger bound
used in [the arithmetic certificate](2026-12-31-213950-a-finite-certificate-for-realizing-a-torsion-lattice.md)
therefore remains valid.
