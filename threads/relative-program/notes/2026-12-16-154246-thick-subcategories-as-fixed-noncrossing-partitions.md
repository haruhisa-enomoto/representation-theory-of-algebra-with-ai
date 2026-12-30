# Thick subcategories as fixed noncrossing partitions of the reversible slice

Date: 2026-12-16T15:42:46+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. Classification on the same two layers

Use any C of [the sign-change theorem](2026-12-16-153921-the-reversible-roots-and-the-largest-triangulated-subcategory.md).
Let T be its largest summand-closed triangulated subcategory,
with inverse shift Ω. Let W be the wide hereditary category of
representations admitting arbitrarily many steps of the partial
reflection, and D = Dᵇ(W). Use B for the derived autoequivalence
of D and for its normalized action on the root space. Write c
for the Coxeter element of W, in the exceptional order of its
simples. On roots, B is an Euler isometry normalizing the
reflection group and commuting with c. In particular B need
not be an element of the group.

**Theorem.** There are order isomorphisms

    thick(T)  ≅  {A thick in D : BA = A}
              ≅  {w in NC(W,c) : B w B⁻¹ = w}.                     (1)

Here NC(W,c) uses the Weyl group of W. For U in thick(T), take

    A_U = thick{B^j v_x : x in ind U, j ∈ ℤ}.                        (2)

In the other direction, given the partition w, keep exactly
the labels x in T such that

    v_x ∈ im(1−w),       equivalently       s_{v_x} ≤ w               (3)

in absolute order. The v_x are the original sink simples.
Left and right perpendiculars within T correspond to

    w ↦ w⁻¹ c,                   w ↦ c w⁻¹,                           (4)

respectively. All meets and joins in (1) are computed in the
ambient noncrossing interval. The number of positive roots of
the reflection subgroup at w is

    Σ_{x in ind U} (1 + LL C(−,x)).                                  (5)

Thus the poset of summand-closed full triangulated subcategories
with the inherited extriangles depends, **as actual subsets of V**,
only on the valued AR data with translation.

In particular take C itself triangulated, with finitely many
indecomposable isoclasses and Hom-finite R-linear underlying
additive category as before. Then W is the **whole** separated
slice. Use its two copies of every vertex and B(p,q) = (q,Mq−τp)
in (1). In the notation of [the configuration theorem](2026-12-16-141706-the-size-and-periodicity-of-negative-calabi-yau-configurations.md),
on a shift orbit of components the summands in (5) are L+1.
Even the identification of the whole slice and the classification
(1) require neither a given Serre functor nor linearity of the
suspension. No algebraic enhancement or splitting field is needed.

### Relation to the literature

[Claudia Köhler](https://arxiv.org/abs/1010.0146v1) classified
thick subcategories of connected finite algebraic standard
triangulated categories over an algebraically closed field via
the Dynkin derived orbit description. See
lines 80–109, 181–188, 478–500, 788–802 and 870–887
for hypotheses, the fixed point criterion and the special types.
Here the diagram is instead obtained from two copies of the
given AR quiver, followed in the extriangulated case by reversible
reflection. It need not be the single Dynkin diagram of an orbit
presentation. We prove (1) by detecting all perpendiculars with
a calculation of radical layers.

For admissibility and perpendiculars in locally finite categories
see [Krause](https://arxiv.org/abs/1101.3233v2),
lines 528–560 and 1402–1425.
We give the finite-type argument. For the hereditary correspondence
we use [Hubery–Krause](https://arxiv.org/abs/1310.1907v2) in the
[precise conventions used for equidistribution](2026-12-16-132814-a-noncrossing-partition-recovers-a-category-of-defects.md#3-one-noncrossing-partition-or-just-a-subgroup).

## 2. A test for all perpendiculars

Write Hom* for maps in all shifts. All perpendiculars in a
triangulated category use all shifts. If S is a shift-stable
set of labels of T, put

    A(S) = thick{B^j v_y : y in S, j ∈ ℤ}   in D.

The key observation, for x in T, is

    v_x ∈ {}^⊥A(S)    ⇔    C(x,y) = 0 for all y in S,                  (6)

where {}^⊥A denotes the **left perpendicular** of A. Indeed v_x
is projective in the original hereditary slice. Test maps from
it into all B^j v_y and their shifts. By
[(1) and (4) of the sign-change theorem](2026-12-16-153921-the-reversible-roots-and-the-largest-triangulated-subcategory.md#3-what-a-zero-middle-extriangle-does-to-hom-layers),
the sink spaces at x in this list, up to shifts, are exactly
the radical layers of C(x,y), including zeros, as y ranges over
S. That theorem identifies the actual representations as well
as their classes. Inclusion of D in the derived slice is fully
faithful. For the right perpendicular the test is C(y,x) = 0:
move B to the other side, and use the same calculation.

For a B-invariant thick subcategory A put

    S(A) = {x in ind T : v_x ∈ A}.

It is Ω-stable by the first return and finiteness. Every
indecomposable of D, up to shift, is B^j v_x for some x, and
every object is a sum of indecomposables. Hence

    A(S(A)) = A.                                                      (7)

This also applies to both perpendiculars of A, since B is an
autoequivalence. Consequently (6) computes both perpendiculars,
as sets of labels, even before we know if S(A) is thick.

## 3. Double perpendiculars

In T the inclusion of any thick subcategory U has both adjoints.
Indeed the restricted functors T(−,x)|_U are finitely presented
and cohomological. For finite presentation, use the sum of the
finitely many indecomposables of U and finite length of values,
first for generators and then for relations. A presentation

    U(−,a) → U(−,b) → F → 0

of a cohomological functor gives a representing object. Complete
a → b to a triangle a → b → d → Σa. Then F embeds in U(−,d).
The defining element of F(b) lifts to F(d) by exactness, giving
a retraction to F. Idempotents split. The dual construction gives
the other adjoint. Thus U is each of its double perpendiculars.
For example the triangle on the universal arrow x → Lx to U
has remaining term in the left perpendicular of U. If x is right
orthogonal to that perpendicular the triangle splits off x from
Lx.

The same argument applies to a thick subcategory of D. In this
case there are finitely many indecomposables **up to shift**,
and a restricted representable has finite support by heredity
and finite type. Present it using these finitely many arguments.
The kernels also have finite support, so the foregoing proof works.

For a B-invariant A, formula (7) applies to A and its perpendiculars.
By (6), taking a left and then a right perpendicular shows that
S(A) is its own double perpendicular inside T. More explicitly,
for an Ω-stable label set S let lS,rS be the labels orthogonal
to S on the left and right in T. We have

    S({}^⊥A) = l S(A),       S(A^⊥) = r S(A),
    S(A) = r l S(A).

Thus S(A) is thick. If U is thick in T then by (6)

    l S(A(ind U)) = l(ind U).

Both S(A(ind U)) and ind U are fixed by rl. This proves the
first isomorphism of (1) and compatibility with perpendiculars.

## 4. The finite noncrossing interval

For any thick A in D, its intersection with W is wide and its
objects generate A, by heredity. Conversely a wide subcategory
gives the thick category of the complexes with cohomology in it.
These operations are inverse. The wide subcategories here all
have finite type, are hereditary and have enough projectives by
the argument of [§6](2026-12-16-153921-the-reversible-roots-and-the-largest-triangulated-subcategory.md#6-all-reversible-indecomposables).
Thus their simple objects in exceptional order give the entire
noncrossing interval by the hereditary correspondence cited in §1.

Use the normalized Euler matrix E of W, with Q = E + Eᵗ positive
definite. Work in the real root space. For the classes of the
simples of A ∩ W in exceptional order form the column matrix X.
Normalize each column to have Euler square one. With F = Xᵗ E X
the triangular reflection formula gives

    1−w = X F⁻¹ Xᵗ Q,              im(1−w) = im X.                   (8)

In particular **the span determines w** since the first formula
is independent of a change of basis of this span. For a line
given by an exceptional indecomposable, membership of the line
in the span means membership of the object in A. In fact the
rank-one part of the hereditary correspondence identifies the
latter test with s ≤ w for the associated reflection. We check
that this is equivalent to its root lying in im(1−w).

For an orthogonal map g and reflection s with root α in
im(1−g), the fixed space of sg contains the fixed space of g
and has dimension one larger. To see the increase solve
(1−g)x = α. Equality of lengths of x and gx gives s x = gx.
The increase is at most one by rank. Every nonidentity element
of the Weyl group has a root in its moved space, since its fixed
space is covered by the reflecting hyperplanes and hence
contained in one. A point outside them lies in an open chamber
and has trivial stabilizer. Induction now writes g as a product
of rank(1−g) reflections, the opposite bound being immediate.
This gives s ≤ w for α in the moved space. Conversely a
shortest product beginning in s has as many factors as the
dimension of the moved space. The roots of these factors span
it, since all differences under the product are combinations
of those roots. Thus it contains α. This proves (3).

The isometry B on the normalized space of W is the restriction
of the partial shift to the span of (2) of the sign-change
theorem. It permutes the real root lines: every indecomposable
is sent to a shift of one, and every root line occurs, also by
the rank-one part of the finite interval theorem with endpoint c.
Hence B normalizes the group, preserves E and commutes with
c = −E⁻¹ Eᵗ. Taking spans in (8) proves that BA corresponds to
B w B⁻¹, giving the second isomorphism of (1).

The left perpendicular has Euler span ker(Xᵗ Eᵗ) by admissibility
and generation by the two complementary categories. Direct
multiplication in (8) gives

    im(1−w⁻¹ c) = ker(Xᵗ Eᵗ)

as in [the triangular calculation](2026-12-16-141706-the-size-and-periodicity-of-negative-calabi-yau-configurations.md#4-triangularity-and-detection).
The right perpendicular gives the inverse operation. This proves
(4). The fixed thick categories are closed under intersections
and thick generation, hence their lattice uses the ambient
operations. Finally the rank-one elements below w correspond
exactly to the indecomposables of A ∩ W. These are exactly the
positive segments of (2) starting at labels in ind U, by
invariance and (7). This proves (5).

## 5. Consequences for the additive category

The normalized root list, B and the Euler form on that list are
computed from the valued AR quiver with translation. They recover
the group acting on the span, since each root reflection is used.
The nonsingular Euler form there gives c by the formula of §4.
There is no need to first find a hereditary quiver for W or the
suspension on T. In particular the sets in (3) are canonical in
the original labels.

For triangulated C all labels are paired, so (5) of the
sign-change theorem is an autoequivalence on the entire slice,
and the formula in §1 follows. For a nonisolated vertex x the
translation is itself determined by the additive category. Take
the minimal right almost split map ending at x, and its minimal
weak kernel. Its domain is τx: the first map of the AR triangle
is nonzero, with indecomposable domain, so any endomorphism
fixing it is a unit by radical nilpotence. For an isolated
vertex the minimal sink is zero. The translation there is just
the inverse suspension and need not be determined additively.

Thus an additive equivalence between two such triangulated
categories **preserves their thick subcategories as sets** on
the nonisolated components, even if no triangle equivalence is
given. On isolated vertices one must also preserve the partition
into suspension orbits. Indeed thick subcategories there are
exactly unions of orbits. The decomposition separates because
there are no maps between distinct additive components, and a
nonisolated component is shift-stable. For the last assertion,
a shifted AR connecting map is nonzero from Ωx to τx, and the
nonzero middle joins τx to x. This also describes precisely the
additional data needed on semisimple components.

## Canonical implications

On the same slice as in equidistribution, taking subcategories invariant
under the change of cut classifies thick subcategories of the
triangulated part. The correspondence identifies perpendiculars,
counts the original labels by (5) and is intrinsic to the valued
data. In the triangulated case only the shift orbits of isolated
vertices need to be supplied beyond the additive category.
