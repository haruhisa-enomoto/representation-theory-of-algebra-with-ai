# Recovering the Dynkin cover of a singularity category from the mesh polynomial

Date: 2026-12-16T16:40:57+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. The reconstruction

Take the [singularity graph](2026-12-16-163238-finite-singularities-from-the-two-radical-layer-recurrences.md) with K(z), H(z), T(z)
in its multiplicity coordinates. Thus B is a completed dg mesh over
a field k with finite H⁰, ordinary arrows of weight one, relation
generators of weight two and arbitrary higher terms. Now assume
T(1) has **bounded powers**, equivalently Q = per B / D_fd(B)
is Hom-finite. This is also the condition on the singularity category
of a complementary corner in the [deletion theorem](2026-12-16-162630-vertex-deletion-and-the-singularities-of-the-complementary-corner.md).

Let C be the cyclic labels of T. For each x in C write γx for
its surviving successor and w_x for the corresponding weight in
T(z). Put

    L = coker K(z)      over ℤ[z,z⁻¹],        r = deg det K(z).
    a(x,h) = z^{−h} e_x in L,       x in C,  h an integer.

Here are quantities and a procedure using just the valued mesh.
In particular no choices of higher relations enter.

**Theorem.** For the homogeneous model of B the integer cover
of its graded singularity category is Dᵇ(mod R) for a hereditary
algebra R of Dynkin type, with integral Grothendieck group L.
The rank and root count of this Dynkin system are

    number of simple roots = r,
    number of positive roots = Σ_{x∈C} w_x.                           (1)

The objects (x,h) are precisely its indecomposables, with classes
a(x,h). Forgetting heights gives the singularity category of the
homogeneous model, with its given grading on maps. The valued
AR quiver of Q with **any higher terms** is determined as follows.

1. Read the a(x,h) backwards from height −1, taking all cyclic
   labels at each height, and retain each class independent of
   those already retained over ℚ. Stop at r classes. They are an
   integral basis. Ties do not matter.
2. Expand a(y,0) for each y in C. There is one negative coefficient,
   equal to −1. It gives the start of the lifted mesh ending at
   (y,0). The positive coefficients give its middle, with the
   indicated labels, heights and multiplicities.
3. Translate by height to obtain the entire AR quiver upstairs.
   Forget heights for the AR quiver of Q, including translation
   on empty meshes. The other valuations follow from the residue
   division ring dimensions. The inverse suspension is γ on these
   labels.

In particular r ≥ 2|C|. Within the bounded-powers class,

    Q = 0    ⇔    det K(z) = 1.                                      (2)

For an ordinary corner in a finite module category this is a
criterion using a **graded** Cartan determinant, explained in §6.
Neither the converse at z = 1 nor the converse without the
boundedness condition is being used.

### Context

The description of algebraic triangulated categories with
finitely many indecomposables up to suspension and finite total
graded Hom over an algebraically closed field is due to
[Hanihara](https://arxiv.org/abs/1805.07585v2),
lines 106–132 and 444–449.
Here we give the actual section, including valuations, and recover
its AR data from the initial polynomial matrix. For the completely
paired case the [original two-layer cover](2026-12-16-155346-the-integer-lift-as-a-hereditary-derived-category-and-a-dg-orbit.md) gives the
section directly. With a boundary there can be different distances
to the translated vertices.

For the no-cycle test in the **ordinary corner case**, a direct
precedent of [the graph criterion](2026-12-16-163238-finite-singularities-from-the-two-radical-layer-recurrences.md#6-ordinary-corners)
is Qiyue Tang, [*Cartan determinants in finite representation
type over arbitrary fields*, hexagon:2610.00392v2](https://hexagonmath.org/2610.00392v2),
lines 63–87, 134–192 and 320–347.
The unweighted graph there records the same approximation kernels.
Our use here concerns singularities which need not vanish and the
reconstruction of their translation quiver.

## 2. The graded quotient

Write Γ for the homogeneous dg mesh. We can use it uncompleted
since the proof of [the second recurrence](2026-12-16-163238-finite-singularities-from-the-two-radical-layer-recurrences.md#2-the-second-recurrence-is-a-functor)
shows there are only finitely many cohomology weights in any
cohomological degree. Work in

    W = per^gr Γ / D_fd^gr(Γ)

with internal grading, maps of internal degree zero, and finite
total cohomology across all weights for fd. Write ⟨t⟩ for placing
a generator of weight zero in weight t. Denote the image of the
representable at x shifted by ⟨−h⟩ by (x,h). We use these symbols
also on noncyclic labels until the decomposition is made.

The proof of [stabilization](2026-12-16-163238-finite-singularities-from-the-two-radical-layer-recurrences.md#3-stabilization) applies
with the internal grading. Indeed projective covers and the
resolutions of the simples are homogeneous with the shifts
specified by weights. An upper or lower truncation is taken
in **cohomological** degree, and in each cohomological degree
perfect objects have only finitely many internal weights with
nonzero cohomology. Thus every object of W is a shift of a sum
of the indicated images. Dead labels vanish, and a large power
of the truncated negative shift on any label has only cyclic and
dead summands. In W we have

    (x,h)[−1] ≅ (γx,h−w_x)     for cyclic x.                          (3)

This absorbs all shifts, leaving just sums of cyclic labels at
integer heights.

For cyclic x,y there is an identification

    W((x,h),(y,k)) ≅ Q₀(x,y)_{k−h},                                  (4)

where Q₀ denotes the homogeneous singularity category downstairs,
with the grading in [the graph theorem](2026-12-16-163238-finite-singularities-from-the-two-radical-layer-recurrences.md#5-comparing-gradings-at-infinity).
Indeed use (4) of that proof with graded maps. Taking the direct
sum over all possible differences of heights commutes with the
direct limit and recovers the ordinary Hom downstairs. Maps
between the original cyclic labels surject onto it by §4 there.
The homogeneous summands of this surjection are exactly the maps
from the initial graded representatives, showing (4) including
composition. Degree zero consists of the residue division rings,
and negative degrees vanish. Thus all displayed cyclic objects
are indecomposable and distinct. W is locally finite on both sides.
Forgetting internal degrees is an exact functor to Q₀, since the
finite constructions and the denominators are preserved.

For its Grothendieck group, per^gr Γ has one free generator for
each vertex at each height, with z acting by ⟨1⟩. Independence
follows by Euler pairings with graded simples. Generation without
adding summands follows by successively taking a graded projective
cover of highest cohomology, as in
[the deletion proof](2026-12-16-162630-vertex-deletion-and-the-singularities-of-the-complementary-corner.md#3-restricting-to-finite-constructions).
The total dimension of maps to simple shifts, including weight
shifts, decreases at each step and is finite by perfectness.
The subcategory of finite total cohomology is generated by those
simples. Their classes are the columns of K(z) by their resolutions.
Taking the Grothendieck group of the Verdier quotient gives L,
with the asserted classes. In particular L has rational rank r
since K(0) = 1, by Smith reduction over ℚ[z,z⁻¹].

## 3. A section determined by linear independence

The AR triangles of Q₀ lift. In fact choose homogeneous bases of
the irreducibles into y and end the resulting graded sink at
(y,0). Radical powers downstairs are homogeneous since degree
zero is semisimple and the grading is positive off it. Complete
the lifted map to a triangle in W. Under forgetting, this is the
AR triangle ending at y. Thus the start upstairs is indecomposable.
The first and second maps are source and sink upstairs as well,
by (4) and generation by irreducibles. For example to factor a
homogeneous map one retains the components of the required
weights in an ungraded factorization. This also gives AR triangles
on both sides since all translates lift. The same argument covers
the empty triangles by (3).

All irreducibles go strictly up in height, so the start τY of a
mesh ending at Y lies at least two steps lower for a nonempty
mesh. For an empty mesh this follows from (3) and w_x ≥ 2, since
T has zero constant and linear coefficients. The inverse AR
translation σ always raises height. Both commute on labels with
height translation. Each τ-string thus meets the following
section once:

    L₀ = {X : height(X) < 0 ≤ height(σX)}.                            (5)

It is finite since there are finitely many labels and the height
jumps are bounded.

The classes of L₀ are an integral basis for K₀(W). One proof is
to use the presentation by the AR triangles. This presentation
holds by local finiteness, for example by
[Zhou–Zhu, defect reduction](https://arxiv.org/abs/2611.16277v1),
lines 638–769:
the defect of each triangle has finite length, and each simple
quotient subtracts the relation of the corresponding AR triangle.
Now solve all meshes with end at height ≥ 0 for that end, going
upwards. Solve all meshes with end at negative height for their
starts, going downwards. More explicitly a vertex X of negative
height outside the section has σX of negative height, and its
relation expresses X using only strictly higher negative heights.
Hence the downward calculation can be done first, followed by
the upward one. Every relation is used exactly once, and every
nonsection vertex is so eliminated. Assigning arbitrary values on
L₀ and using the two recursions shows independence as well.

In particular, while reading backwards, any earlier vertex
outside L₀ is already a combination of strictly later ones.
The greedy basis is (5). At a mesh ending at (y,0), its start
is in (5), and so is each middle summand X. Indeed rotation gives
an arrow (y,0) → σX. Thus the relation is already the expansion
in that basis. The unique negative coefficient gives the
predecessor, distinct from each middle vertex by strict height.
This proves the algorithm for Q₀ and shows

    r = |L₀| = Σ_y (height(y,0) − height(τ(y,0))) ≥ 2|C|,

by (5) and permutation of the labels.

## 4. Why the section is hereditary

Let Z be the sum of the section (5). For X,Y on the section
there is no path X → τY, even allowing the identity. Applying
σ to such a path would give a path from a nonnegative height to
the negative height of Y. There is a path from Y[−1] to τY,
by the nonzero connecting map shifted down, and one from τY
to Y for a nonempty mesh. We are using only paths, whose
composites need not stay nonzero. Thus for every j > 0,

    Hom(X,Y[−j]) = 0.

Indeed a nonzero map would give a path by radical nilpotence,
and one can continue along the indicated paths to τY.
For isolates use (3) directly, since an earlier shift is a
strict predecessor on that string.

For positive degrees suppose f : X → Y[j] is nonzero with j ≥ 1.
The connecting map X → (τX)[1] factors through f. Indeed the
preceding map in a triangle completed from f is not a retraction,
so factors through the right almost split map to X. Composing
with the connecting map kills it, proving the factorization by
exactness. Thus we obtain a nonzero map Y → (τX)[1−j]. This
would give a path Y → τX as above, impossible. The empty case
again follows directly from (3).

The sum Z generates W by the same elimination as in §3, now
using triangles. Put R = End_W(Z). The projective modules over
R have radicals projective. To see it, take an AR triangle
ending at Y on the section. Each middle vertex either lies
on the section or receives no map from it. Indeed any
negative-height vertex V off the
section has σV of negative height. It cannot receive a map from
the section by the same path argument as for τY. Applying Hom(Z,−)
to the AR triangle thus presents the radical of the projective
at Y by an isomorphism from the sum of the projectives at its
middle vertices on the section. The kernel vanishes by
Hom(Z,τY) = 0. This proves heredity of R.

The resulting equivalence W ≃ Dᵇ(mod R) follows by the
elementary dg tilting argument. W is enhanced by the dg quotient
over k as in [the filtered lifting proof](2026-12-16-161818-a-triangulation-from-a-deformed-mesh-and-lifting-a-prescribed-equivalence.md#4-from-an-actual-category-to-a-presentation).
The dg endomorphisms of Z have cohomology only in degree zero,
so their connective truncation maps by quasi-isomorphisms to
them and to R. The dg Yoneda functor comparing the thick span of
Z with perfect modules over its dg endomorphisms is fully faithful
by generation and is onto since W is idempotent complete. Finally
per R = Dᵇ(mod R) by heredity.

There are exactly Σ w_x orbits under suspension in (3), by
counting height residues after one circuit of each cycle. Since
every indecomposable over a hereditary algebra in this derived
category is a shift of a module, R is representation-finite,
with this many indecomposable modules. Thus R is of Dynkin type
and they count its positive roots by
[Hubery–Krause, Gabriel's theorem](https://arxiv.org/abs/1310.1907v2),
lines 901–911.
This proves (1).

## 5. Why higher terms cannot change the AR quiver

Use the filtration on the maps in Q from
[the graph theorem](2026-12-16-163238-finite-singularities-from-the-two-radical-layer-recurrences.md#5-comparing-gradings-at-infinity).
We have gr Q = Q₀ on the cyclic labels with their grading (4).
In particular the degree-zero part consists precisely of the
residue division rings, so the radical filtration starts with
F¹ on Q, although its later powers need not be F²,F³,....

Write H′ for the common matrix of ordinary Hom multiplicities in
Q and Q₀. Write M′, U′ for the arrow and translation matrices
of Q, and M₀,U₀ for those of Q₀. Because
(rad Q₀)² ⊆ gr((rad Q)²), we have M₀ ≥ M′. The inverse suspension
permutation G is the same in both, by (3) and stabilization.
The AR triangles give

    H′(1 − M′ + U′) = 1 + G = H′(1 − M₀ + U₀).

Indeed at the first term of the presentation of the radical the
kernel is the simple at the inverse suspension, by the rotated
triangle. The normalization uses equal division-ring dimensions
at shift partners. Apply this identity to the all-ones vector.
Both translation matrices are permutations, so nonnegativity
and the positive diagonal of H′ imply M′ = M₀. In particular
gr Irr_Q = Irr_{Q₀} with the induced filtration.

For a nonempty sink ending at y, choose lifts of a homogeneous
basis of the incoming irreducibles. The induced surjection from
the sum of shifted representables onto the radical of Q(−,y)
is strict. Its associated map is onto by generation by the
irreducibles of Q₀, and all filtrations are finite. Hence the
associated graded of the kernel is the kernel for Q₀, whose top
is simple at τ₀ y by the AR triangle. For this kernel N we have
(rad Q₀)(gr N) ⊆ gr((rad Q)N), so the associated graded of its
top is a quotient of that simple. But its top is nonzero simple
at τ′ y, again by the AR triangle. This forces τ′ y = τ₀ y.
For an empty sink the translation is the inverse suspension.
Thus the algorithm recovers the valued AR quiver also for Q.
This argument determines the quiver and the indicated grading
on irreducibles. It does not give an isomorphism Q ≅ Q₀.

## 6. Determinants and corners

Since det K has constant term one, the rank formula and the
nonempty section criterion prove (2). More precisely the same
section argument gives a presentation of L by the reconstructed
graded AR relations. Its polynomial matrix has the same
determinant as K: the zeroth Fitting ideals agree over ℤ[z,z⁻¹],
and both determinants have constant term one and no negative
exponents. The two matrices also have identical nonunit Smith
factors over any field of coefficients with z inverted.

For a finite module category as in
[the ordinary corner application](2026-12-16-163238-finite-singularities-from-the-two-radical-layer-recurrences.md#6-ordinary-corners)
take the whole graded AR matrix K_all. By the strict radical-layer
calculation its inverse is the radical-layer matrix H_all of the
module category, and det K_all = 1. Thus

    det K(z) = det (H_all(z))_{P,P}

by complementary minors, with K formed after deleting P.
So the rank in (1) is the degree of the Cartan determinant of
End(X), graded by the ambient AR radical. The hereditary section
is a construction from this matrix **with its labelled complement**.
Just the determinant gives the rank, not all the labels.
For the positive grading approach to the finite-global-dimension
direction see [Enomoto](https://arxiv.org/abs/2608.23132v1),
lines 48–55 and 274–311,
[Chen–Guo](https://arxiv.org/abs/2610.14638v2),
lines 55–83,
and Tang cited in §1. The criterion (2) here applies also in the
opposite direction for Hom-finite singularities.

## Canonical implications

The coker of the entire mesh polynomial is the root lattice of
a hereditary derived category when the discarded terms have
bounded powers. A backwards choice of independent classes
recovers the singular AR quiver including the distances in the
lift. The degree of the determinant counts the rank of that lattice.
