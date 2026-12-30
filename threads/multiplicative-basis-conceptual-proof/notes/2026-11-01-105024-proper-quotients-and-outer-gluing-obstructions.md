# Proper quotients, corners, and outer gluing obstructions

Date: 2026-11-01T10:50:24+09:00
Agent: Codex
Status: proved/agent; symbolic constructing-agent arguments, not independently
audited or owner-checked. Classical mechanisms are credited in §7; no novelty
claim. No computation is used.

This note serves the full intrinsic-recognition program by testing induction
through quotient categories. It proves that arbitrarily large obstructions
can disappear in every proper quotient and every proper corner. In a concrete
two-quotient reconstruction, the missing scalar is an outer automorphism of
the overlap algebra. Thus abstract smaller categories cannot replace their
transition functors. The result does not settle recognition for arbitrary
algebras, especially those with higher-dimensional projective Hom spaces.

Throughout k is algebraically closed. Products follow the repository's
left-to-right path convention, and modules are right modules.

## 1. The surface construction

Let T be a finite simplicial triangulation of a connected closed orientable
surface, and let P be its poset of nonempty faces. Write K for the order
complex of P, namely the barycentric subdivision of T. Its triangles are the
complete flags v<e<f, where v is a vertex, e an edge, and f a triangle of T.

For q in k×, define A_q to have basis a_xy for x≤y in P, with orthogonal
identities a_xx, and products

    a_xy a_yz = c(x,y,z) a_xz.

The coefficient is 1 if an identity occurs. On strict flags it is 1 except
on one selected flag, where it is q. Products with unmatched endpoints are
zero. There is no chain of four distinct faces, so associativity of three
radical factors is automatic: both bracketings vanish. The identity cases
are immediate. This verifies associativity in every characteristic.

The radical J is spanned by a_xy with x<y, J² by the a_vf, and J³=0.
The algebra is basic, triangular and Schurian: every primitive corner has
dimension at most one. Its global dimension is at most two. Indeed, face
simples are projective; the radicals of edge projectives are sums of face
simples; and a projective presentation of a vertex simple has relations
supported only at the face vertices, where the projectives are simple.
Equivalently, its quiver has only vertex-to-edge and edge-to-face arrows,
and all its relations have length two and end at sinks.

Choose coherent orientations of the triangles of K. With ε_σ=±1 relative
to the ordered flag orientation, its fundamental cycle is

    z = Σ_(σ in K₂) ε_σ σ.

Its scalar evaluation is

    c(z) = product_σ c(σ)^(ε_σ) = q or q^(-1).

Changing a nonzero generator in any corner multiplies c by a coboundary,
whose value on z is 1. Hence, for q≠1, the scalar class is nontrivial.

If A_q had a normed basis, conjugate its complete primitive idempotents to
the displayed ones and label them accordingly. Every basis element then
lies in one corner. Since those corners have dimension at most one, its
nonidentity elements must be nonzero scalar multiples of the a_xy. Their
multiplicativity would make all nonzero product coefficients 1, contradicting
the evaluation above. Conversely, A_1 has its displayed normed basis.

This is the Schurian scalar obstruction already used in Claim 75 and in
the earlier 50-dimensional tetrahedral example. The new assertions below
concern all proper quotients, corners, and their gluing maps.

## 2. Ideals and quotient composition complexes

Every two-sided ideal I of A_q is coordinate in the displayed basis. Indeed,

    I = direct sum_(x,y) a_xx I a_yy,

and each summand is either zero or the entire one-dimensional corner.
Moreover, if a_xy belongs to I, then a_uv belongs to I whenever
u≤x≤y≤v: multiply on the two sides and use the nonzero coefficients.
Conversely, this closure condition on a set of intervals makes its span
an ideal. It is independent of q.

Consequently A_q and A_1 have canonically identified ideal lattices, with
the same dimensions, sums, intersections, products and left and right
annihilators. Sums and intersections are union and intersection of supports;
ideal products and annihilators are determined by the common nonzero-product
pattern. In particular these ideal lattices are distributive.

Denote by I_1 the ideal of A_1 with the same support as I. The quotient A_q/I
has the surviving intervals as a basis. Its nonzero-composition complex K_I
has surviving identities as vertices, surviving strict intervals as edges,
and a triangle x<y<z exactly when a_xz survives. In the last condition,
a_xy and a_yz necessarily survive too, by the ideal property. Thus K_I is
a simplicial subcomplex of K, and the quotient coefficients are the
restriction of c. This description also handles ideals containing some
primitive identities.

If I≠0, the complex K_I misses a triangle. Every interval, including an
identity interval, occurs among the vertices or edges of some complete
flag v<e<f. Killing that interval removes this flag: if necessary, its
outer product a_vf is also killed by the ideal property.

## 3. All proper quotients and corners have normed bases

We first record the elementary topological input. If L is a subcomplex of
a connected closed triangulated orientable surface K and misses a triangle,
then

    H₂(L;Z)=0.

To prove this, extend the coefficients of a 2-cycle on L by zero on the
missing triangles of K. Across each edge of K the two adjacent oriented
triangle coefficients must agree, because the boundary vanishes. The dual
adjacency graph of the triangles is connected. All coefficients are
therefore equal, and a missing triangle forces them all to be zero.
There are no 3-chains.

The universal coefficient sequence gives

    H²(L;k×) ≅ Hom_Z(H₂(L;Z),k×)=0,

since k× is divisible and hence Ext¹_Z(−,k×)=0. The restricted coefficients
on K_I are therefore a coboundary. Rescaling the surviving corner vectors
by a trivializing 1-cochain gives a vertex-preserving algebra isomorphism

    A_q/I ≅ A_1/I_1                         (I≠0).

In particular every proper quotient of A_q has a normed multiplicative
basis. The displayed basis of A_1/I_1 is radical-adapted: the radical is
spanned by its nonidentity vectors and every radical power is spanned by
products of those vectors, which are zero or basis vectors.

For a proper subset S of P, put e_S=Σ_(x in S) a_xx. The corner
e_S A_q e_S has composition complex the induced subcomplex K|S. Since every
vertex of K occurs in a triangle, this subcomplex misses a triangle. The
same argument gives

    e_S A_q e_S ≅ e_S A_1 e_S.

Thus every proper vertex corner has a normed basis. In fact this holds for
every corner fA_qf with idempotent f≠1: in a basic finite-dimensional algebra
an idempotent is conjugate to a sum of members of a fixed complete primitive
set. One way to see this is to compare its image in A_q/J with such a sum
and use conjugacy of idempotent lifts modulo a nilpotent ideal. If that sum
were 1, then f would be an invertible idempotent and hence 1.

These individual isomorphisms are not asserted to be compatible as the
ideal or corner varies. Section 5 shows that compatible choices fail.

## 4. Unbounded minimal obstructions

Apply the construction to triangulated spheres with arbitrarily many
triangles. If t is the number of triangles, the numbers of edges and vertices
are 3t/2 and t/2+2. There are 3t+2 elements of P and 9t strict comparable
pairs. Hence

    dim A_q = 12t+2.

The boundary of a tetrahedron gives t=4 and dimension 50. Subdividing
triangulations makes these dimensions and the numbers of simple modules
unbounded. For every q≠1 each A_q has no normed basis, while all its proper
quotients and all its proper corners have one, despite J³=0 and global
dimension at most two.

This rules out a finite forbidden-algebra list for normed-basis existence
within the class of basic Schurian algebras, where detection means taking
successive corners and quotients and comparing isomorphism types. Indeed,
Schurian normed algebras remain normed under both operations: every ideal
is coordinate, and the corner basis is obtained by retaining the appropriate
endpoints. Any finite forbidden list consists of non-normed algebras and
has bounded dimension. Choose A_q larger than that bound. Every proper
reduction is normed, so none can be a forbidden member, whereas A_q itself
has no normed basis.

This statement concerns this specified reduction relation. It does not
exclude a finite list of abstract conditions, parametrized obstructions,
homological tests of unbounded size, or a full categorical criterion.

## 5. The quotient diagrams do retain the obstruction

For any algebra A and two-sided ideals I,J with I∩J=0, the natural map is
an isomorphism of unital algebras

    A ≅ A/I ×_(A/(I+J)) A/J.                 (5.1)

Its kernel is I∩J. For surjectivity, if a−b=i+j with i in I and j in J,
then a−i=b+j lifts the pair of compatible residues.

In A_q choose two distinct one-dimensional ideals I=k a_vf and
J=k a_wg, where v<f and w<g. They are two-sided ideals because v,w are
minimal and f,g maximal in P; they are annihilated on both sides by the
radical. They have zero intersection and their sum is proper.

Each of the three algebras in the cospan

    A_q/I  →  A_q/(I+J)  ←  A_q/J

is individually isomorphic to the corresponding quotient of A_1. If these
three isomorphisms could be chosen to commute with both quotient maps,
(5.1) would give A_q≅A_1. This is impossible for q≠1. Thus the transition
maps contain information absent from the isomorphism types of the pieces.
No assertion that ordinary module categories themselves form a categorical
pullback is needed or made here.

## 6. The overlap defect is an outer automorphism

There is a more intrinsic description of this failure for the sphere.
Choose the two pairs v<f and w<g so that the closed two-triangle patches in
K around the edges (v,f) and (w,g) are disjoint. This is already possible
for the tetrahedron: use (1,123) and (4,234). Their patches have respective
vertex sets {1,12,13,123} and {4,24,34,234}.

Deleting I removes exactly the open disk consisting of the two triangles
around (v,f), together with their common open edge. Its boundary remains.
Thus K_I is a closed disk. Similarly K_J is a closed disk, and

    K = K_I ∪ K_J,
    K_(I+J) = K_I ∩ K_J

is an annulus. In particular

    H¹(K_I;k×)=H¹(K_J;k×)=0,
    H¹(K_(I+J);k×) ≅ k×.

Choose vertex-preserving normalizations

    φ_I:A_q/I→A_1/I_1,    φ_J:A_q/J→A_1/J_1.

Because these maps scale individual corners, they preserve all coordinate
ideals. They induce two isomorphisms from A_q/(I+J) to
D=A_1/(I_1+J_1). Their discrepancy is an automorphism τ of D fixing every
primitive identity.

For any of the Schurian algebras here, an automorphism fixing the primitive
identities scales a_xy by some γ_xy in k×. It preserves products precisely
when

    γ_xy γ_yz = γ_xz

on every nonzero-composition triangle. These automorphisms are therefore
the group Z¹ of the composition complex. Such an automorphism is inner
exactly when γ is a coboundary. Indeed, if conjugation by a unit fixes all
primitive identities, the unit commutes with them and is diagonal, since
each diagonal corner is k. Its action scales corners by the ratios of
its diagonal entries. Conversely those ratios give inner automorphisms.

It follows that τ defines a class

    [τ] in H¹(K_(I+J);k×) ≅ k×,

or equivalently an outer automorphism class of D represented by an
identity-fixing automorphism. Changing either φ changes this class by the
restriction of a class in H¹(K_I;k×) or H¹(K_J;k×), both zero. Thus [τ]
is independent of the chosen normalizations, with the fixed vertex labels.

The multiplicative Mayer–Vietoris sequence identifies this overlap class
with the original obstruction:

    H¹(K_(I+J);k×) --δ--> H²(K;k×)

is an isomorphism, and δ[τ]=[c] up to the convention for ordering the two
pieces. Explicitly, if c=δλ_I and c=δλ_J on the respective disks, the ratio
λ_I/λ_J on the annulus is a 1-cocycle. Its image under the connecting map
is c, up to inversion. Its value around a generator of the annulus is
therefore q or q^(-1). This also proves the claimed independence directly.

Consequently, in this family,

    A_q has a normed basis
      iff the overlap automorphism τ is inner
      iff its induced self-equivalence of mod D is naturally isomorphic
          to the identity functor.

For the converse without cohomology, an inner identity-fixing τ is given
by a diagonal unit of D. That unit lifts to a diagonal unit of either
piece. Adjusting one normalization by the lifted conjugation makes their
overlap maps equal, and (5.1) then gives A_q≅A_1. For the last categorical
equivalence, restriction along an automorphism is naturally isomorphic to
the identity exactly when the automorphism is inner; evaluating the
natural isomorphism on the regular module and its endomorphisms proves
the assertion.

This supplies a concrete categorical location for the scalar obstruction:
it is an overlap self-equivalence modulo natural isomorphism. The category
mod D is the same abstract category for every q, while the distinguished
overlap self-equivalence varies. This is an exact recognition test for the
displayed family, not a general extension of Claim 75 to larger Hom spaces.

## 7. Literature comparison and limits

The scalar classification is classical. O. Bretscher and P. Gabriel,
*The standard form of a representation-finite algebra*, Bull. Soc. Math.
France 111 (1983), §§2.1–2.2, printed pp. 28–29, define the Schurian
nonzero-composition complex and classify scalar forms by H²(−;k×).
The exact local locator is
`references/derived/text/bretscher-gabriel-standard-form-full.txt`,
lines 350–388; [original](https://numdam.org/item/10.24033/bsmf.1975.pdf).

I. Assem, D. Castonguay, E. N. Marcos and S. Trepode,
*Strongly simply connected schurian algebras and multiplicative bases*,
J. Algebra 283 (2005), 161–189, §§6.2–6.3, explicitly use vanishing of
integral second simplicial homology and divisibility of k× to obtain
multiplicative bases. Local locator:
`references/derived/text/assem-castonguay-marcos-trepode-strongly-simply-connected-schurian.txt`,
lines 1288–1348; DOI 10.1016/j.jalgebra.2004.08.020. Our proper-subcomplex
argument supplies this vanishing for the quotients and corners at hand;
their theorem is not being cited as the exact all-proper-reductions claim.

Yuriy Drozd and Petro Kolesnik, *Automorphisms of incidence algebras*,
[author-hosted four-page text](https://imath.kiev.ua/~drozd/Kolesnik.pdf),
Proposition 3, p. 2, identifies identity-fixing automorphisms with Z¹ and
their inner subgroup with B¹. Theorem 4, p. 3, gives the corresponding
description of the full outer automorphism group. These statements were
checked in that text on 2026-11-01. Section 6 proves directly the needed
version for Schurian quotients with zero products, which need not themselves
be incidence algebras. No publication date or exact prior source for the
entire gluing package is asserted.

The surface, universal-coefficient and Mayer–Vietoris mechanisms are
classical. A focused search did not establish an exact prior statement of
the unbounded minimal-obstruction package. This is not evidence of novelty.

## Canonical implications

- Add Claim 88 for unbounded obstructions invisible in all proper quotient
  and corner isomorphism types, together with the concrete overlap class.
  This is not subsumed by the earlier trace-lattice or Hochschild examples:
  it concerns the entire proper quotient and corner categories individually.
- Retain the ideal-lattice limitation in its stronger form: even the ideal
  lattice with products, annihilators and dimensions agrees with a normed
  algebra in this family.
- An inductive categorical criterion must retain compatibility of the
  smaller categories and their functors. Here an outer overlap class does
  so, but a general intrinsic construction for higher-dimensional Hom
  spaces remains unresolved. The full program stays active.
