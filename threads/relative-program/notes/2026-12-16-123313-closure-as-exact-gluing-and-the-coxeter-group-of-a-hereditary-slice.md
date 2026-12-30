# Closure as exact gluing and the Coxeter group of a hereditary slice

Date: 2026-12-16T12:33:13+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. Overview

Use the integral graded mesh and field k of the
[dg corner theorem](2026-12-16-121503-full-subcategories-of-graded-dg-mesh-categories.md). Use contravariant dg modules and
cohomological indexing. Our categories will be finite windows in
the height lift. The package is as follows.

* The matrix of occurrences is the Euler form on simple dg modules.
  A pair a → y says that the Serre dual of the simple at y is
  the simple at a shifted by two.
* On deleting the kept positions, the dg quotient must be ordinary
  up to quasi-isomorphism. Subject to this condition, left closure
  is t-exactness of **coinduction** from the full subcategory on
  those positions. Right closure is t-exactness of **induction**.
  The statements concern the usual hearts in every finite window.
* For a hull, induction and coinduction give the two collections of
  objects obtained by projecting the retained simples off the omitted
  simples in opposite directions. The new AR pairs are precisely
  Serre pairings between those two collections. For split finite
  extriangulated input, induction recovers the actual associated
  graded of each induced defect, including through a flag of hulls.
* At a cut, the next occurrences of the common colours generate a
  hereditary derived category. Its symmetrized Euler form is twice
  the Gram form of the Coxeter representation on those colours.
  Moving past an occurrence with both neighbors in its translation
  chain gives a derived reflection functor. It is the equivalence
  of two descriptions of a **single orthogonal subcategory**.

Thus the relevant Coxeter groups are read from categories of
representations of ordinary quivers. The lift organizes the simples
into ordered Serre pairs and supplies the hereditary subcategories.

## 2. Finite windows, simples and Serre pairs

An occurrence is a vertex with an integral height. An ordinary arrow
of degree d increases height by d, and the dashed arrows use the pair
degrees. Order by height, breaking ties in a fixed order. Use any
finite interval in this total order, imposing only the generators
with both endpoints present. A differential of such a generator
stays in the interval. Denote this finite directed dg category by A.
In particular a pair a → y is written with the actual occurrences
at its ends. Let D(A) here mean the derived category of dg modules
with finite-dimensional total cohomology. Its standard heart consists
of finite-dimensional modules over M = H⁰A. Write S_x for the simple
at x, P_x = A(−,x). Write Homⁱ for morphisms into the i-th shift and
D for vector-space duality when applied to a vector space.

The simples generate this category by truncation and composition
series. They have finite semi-free resolutions, as one can see from
the last-generator decomposition. Indeed the kernel of P_y → S_y
consists of nonempty paths ending at y. It is graded free with one
generator for each incoming arrow, ordinary or dashed. Differentiating
a dashed last arrow uses only ordinary last arrows. The cone of this
kernel into P_y is the desired resolution. For a module H of the
heart, derived Hom from S_y is therefore computed in degrees 0,1,2
by

    H(y) → ⨁_{b:x→y} H(x) → H(a),                                    (1)

in bases of the ordinary arrows. The last term is absent if there
is no pair. The first map uses the arrows b, the next their duals
under the mesh at y. This includes the empty-middle case, where
the term in degree two is still present. The only nonzero Hom
between simples, apart from identities, are

    Hom¹(S_y,S_x) = V(x,y)^*,          Hom²(S_y,S_a) = k               (2)

for the arrows and pairs, respectively. Thus each simple is
exceptional. With the order of arguments indicated,

    χ(S_y,S_x) = K_xy

for the occurrence matrix. In particular, for the ordinary grading,
the objects S_{(x,h)}[−h] together form a tilting collection on any
finite interval. All their morphisms in nonzero cohomological
degrees vanish by (2), since each nonzero group occurs in degree
equal to the height difference. In their endomorphism algebra the
radical has cube zero.

The product of composable classes of degree one in (2) is contraction
against the mesh tensor, up to the common cone sign. To see this,
lift a functional on the arrows into y to the map from the resolution
of S_y to that of S_x shifted by one. On the summands for incoming
ordinary arrows it uses the given functional into P_x. On the
summand P_a for the dashed arrow it uses the corresponding dual
ordinary arrow from a to x as multiplicity coordinates among the
incoming arrows to x. This makes the differentials commute, with
the shift sign, precisely by the formula for the differential of
the dashed arrow. Now apply the second functional. Thus the product
pairing through each x is perfect.

Consequently for a pair a → y the composition to Hom²(S_y,S_a)
gives

    D Hom(S_y,H) ≅ Hom(H,S_a[2])                                    (3)

naturally on the entire derived category. Indeed the pairing is
perfect on all shifts of simples by (2) and the preceding calculation.
Use the long exact sequences and generation. We refer to (3) as a
Serre pair. Conversely such a formula forces the pair by taking H
to be S_y. No assertion about a single Serre shift on all objects
is made.

## 3. The two complementary embeddings

Fix a set B of retained occurrences in the interval, with complement
U. Put

    A_B = A|_B,             A_U = A/[B].

The first is a full dg subcategory. The second kills the identities
of B and is the principal mesh on U. Let r be restriction to A_B and
j_! ⊣ r ⊣ j_* the derived induction and coinduction. We record
the needed gluing assertions explicitly.

1. Both adjoints are fully faithful. The kernel of r is generated
   by the S_u for u in U. It identifies with D(A_U) by inflation
   along the quotient.
2. The image of j_! is the left orthogonal of that kernel, and
   the image of j_* its right orthogonal. Orthogonality uses all
   shifts.
3. For y in B the complex (j_! S_y^B)(u) at u in U consists of
   paths u → y with all internal vertices in U, splitting dashed
   arrows only through U. The value at a retained position is just
   the simple S_y^B of the corner. Coinduction has the dual formula
   with reversed paths.

Here is a proof. The full subcategory is itself free on paths with
no internal B-visit, with the differential inherited from A.
For x fixed, A(x,−)|_B is semi-free as a covariant A_B-module. Use
the first arrival in B as generator, including the trivial path
when x belongs to B. In the differential, a new earlier B-visit
uses a strictly earlier generator, while splitting only inside U
is the internal differential of the generator complex at that
arrival. This gives a finite filtration with free subquotients
tensored with complexes of vector spaces. Dually use the last
visit for A(−,x)|_B. Thus induction and coinduction can be computed
by ordinary tensor and Hom with these modules. The descriptions
show boundedness and finiteness, and the units or counits on the
corner are isomorphisms. Tensoring with the simple kills all
nonidentity paths in the corner, giving assertion 3.

For clarity, the usual induction formula at x is tensor over A_B
with A(x,−)|_B, and coinduction is Hom out of A(−,x)|_B. The
derived adjunctions follow by using semi-free resolutions, or
dually by vector-space duality. The preceding filtrations show
that these formulas preserve quasi-isomorphisms. All dg categories
here are finite directed, so resolutions can also be built by
taking free modules successively on values at the last remaining
vertex, cancelling that value and continuing towards the first.

In P_x, the paths visiting B form the image of the multiplication
map from j_! r P_x, and the map is injective with precisely this
image. Factor a path at its first B-visit, and balance subsequent
B-visits over A_B. The quotient is the inflated representable of
A_U, or zero for x in B. Applying Hom into any inflated object
annihilates the first term. This proves full faithfulness of
inflation on representables, hence in general. The image is the
kernel of r by the simple generators and truncation. Finally the
adjunction triangles give the two orthogonal descriptions.

## 4. A derived criterion for the two closure systems

Return to B a set of labels in the original matrix, taking its
occurrences in each finite interval. Consider these conditions
on **every** interval.

    (a)  A_U has zero negative cohomology.
    (b)  j_! is t-exact.
    (c)  j_* is t-exact.

**Gluing criterion.** B is left closed iff (a),(c) hold. It is
right closed iff (a),(b) hold.

Indeed the Euler characteristic of the quotient path complexes
is K_UU⁻¹, by signed word counting. The Euler characteristics of
the two one-endpoint path complexes in §3 are the entries of

    R = −K_UU⁻¹ K_UB,             L = −K_BU K_UU⁻¹

for induction and coinduction respectively. For instance for
induction count paths by their last generator. These matrices on
intervals just extract the coefficients of the formal ones. Thus
(a),(b) force the right signs and (a),(c) the left signs.

Conversely take the right signs. The quotient has the desired
vanishing by [the inverse lemma](2026-12-16-121503-full-subcategories-of-graded-dg-mesh-categories.md#2-when-the-inverse-is-nonnegative).
For an induction complex at u ending at y retain only y and the
U-positions from u up to y. The inverse on these indices is
nonnegative by the same two signs, the last column being given by
R away from its diagonal. So the same lemma applies. Thus j_!
takes every simple of the heart to the heart, hence is t-exact by
finite length and boundedness. The argument for (c) is dual.

Condition (a) also means that the ordinary bounded derived category
of the heart supported on U embeds fully faithfully by inflation
into D(A). In fact if (a) holds the projection A_U → H⁰A_U is
a quasi-isomorphism, and §3 applies. Conversely, if inflation of the
ordinary derived category is fully faithful, use §3 and compare each
representable of A_U with its zeroth cohomology. The natural map
induces isomorphisms on Hom into all shifted simples, since each
zeroth cohomology is projective in the supported heart. Its cone
is therefore zero by generation. This proves (a).

For a hull the two adjoints give exact embeddings of hearts and
their images are wide, by full faithfulness, t-exactness and
orthogonality. Arguing in successive finite intervals also gives
the corresponding functors on the lift for objects with finite
support whenever their images have finite support.

## 5. Induced simples, Serre pairs and actual defects

Let B be closed both ways. By the dg corner theorem A_B is
quasi-isomorphic to the graded mesh of the Schur complement in
this interval. Indeed lift the map there by internal degree and
restrict to the interval. All words stay between their endpoints.
A quasi-isomorphism here induces an equivalence of derived categories
by extension and restriction, as one sees first on representables
and then by generation. Restriction along it is t-exact. For each
retained y write

    L_y = j_! S_y^B,             R_y = j_* S_y^B.

By the triangles in §3 these are the two projections of S_y off
the omitted subcategory. In exceptional-sequence language they
are mutations through that subcategory, with shifts fixed by
r L_y = S_y^B = r R_y. A new pair a → y occurs precisely when

    D Hom(L_y,H) ≅ Hom(H,R_a[2])                                    (4)

naturally in H. Indeed (3) for the corner gives (4) by the two
adjunctions, and (4) gives (3) in the corner by restriction.
The two objects are exceptional since the embeddings are fully
faithful and the corner simples are exceptional. The coefficients
of the two eliminating vectors for this pair give all their
dimensions by §§3–4. In particular their supports lie within the
pair interval.

**Back in the category of the problem.** Take the split finite
extriangulated input of [the filtered arrow theorem](2026-12-16-113351-radical-filtrations-on-irreducibles-and-reflection-functors-on-defects.md).
Let F be the ambient contravariant defect of the mesh in the hull
ending at y, put its top at height h and its j-th radical layer at
height h−j. Then as an actual representation of the height lift,

    L_y ≅ gr F.                                                      (5)

To see this use the surjection from the universal mesh M(K)
to the associated graded of the original category. The layers
of F are generated by their value at y and restrict to the simple
on B. The induction counit therefore maps L_y onto them. Their
dimensions agree by the [defect formula](2026-12-16-110522-the-new-meshes-are-radical-layers-of-induced-defects.md) and §4 here.
Taking an interval containing the pair suffices, since all paths
to those layers and all their supports are inside that interval.
Dually R_a is the vector-space dual of the associated graded of
the covariant defect, with that defect read forward from a.

The same statement holds at **every depth**. At each restriction
use j_! in reverse, at each boundary deletion inflate back from the
principal mesh. For a deeper simple, the result is the associated
graded of its original embedded defect. More generally, start at a
later stage with a defect H and its filtration obtained by restricting
the original radical filtration of its embedded image F. Then
gr F is obtained from this filtered H by these same operations.
To prove it, start with gr F and go forward by restriction. At
a deletion the values on the deleted vertices vanish by
[the flag theorem, §3](2026-12-16-113956-the-entire-recursion-inside-one-filtered-category-of-defects.md#3-why-the-equations-survive-every-deletion),
so the module descends. At any intermediate stage the module is
generated at the final surviving vertices. Indeed it was originally
generated there by the top support assertion of that theorem,
and full restriction and passage to a quotient with zero deleted
values preserve this generation. Returning across each restriction
the induction counit is consequently onto. It is an isomorphism
by the layer extension formula there, since the induced dimensions
are obtained linearly from those on the surviving labels by
t-exactness. This works in any interval containing the support.
For a general H place the original tops at any common height.

In particular the graded embedding of the deeper simples is fully
faithful on derived categories at each finite window. This refers
to the derived categories of the dg mesh models. We do not infer
an embedding on all higher extensions for the original ungraded
abelian defect categories.

## 6. A hereditary category across a cut

In the height lift call a colour active if its chain of occurrences
has a position on each side of a given cut. These are the common
letters of the parabolic transfer. For each active colour take its
first occurrence at or after the cut. The set Z so obtained is
finite since the degrees of pairs are bounded. Work in an interval
containing all these positions.

Killing all other positions gives just a path category. There are
no pairs inside Z. Two active chains joined in the Coxeter graph
have an arrow between their next occurrences, with precisely the
prescribed multiplicity, by rotation across the cut. Conversely
every arrow occurs this way. Indeed the two chains alternate
where both straddle the cut, by the
[local rule and its construction](2026-12-16-104941-what-the-reflections-remember-about-restriction.md#2-local-data-for-reflections).
Thus by §3 the triangulated subcategory generated by the S_z for
z in Z is the derived category of a hereditary quiver, oriented
from later to earlier for our representations. On their classes
the symmetrization of (2) has diagonal 2 and off-diagonal entry
minus the arrow multiplicity. This is twice the Coxeter form on
the active colours.

Move the cut past x with both predecessor and successor, and put
y = σx. The old Z includes x, the new one replaces it by y.
Write Z₀ for the unchanged positions. In the old quiver x is a
sink. Its neighbors in Z₀ are exactly the ones joined to y in the
new quiver, where y is a source. The arrow spaces are dual by the
mesh. In the principal dg category on

    Z₀ ∪ {x,y}

the only pair is x → y. There is a single triangulated subcategory

    S_y^⊥ = {}^⊥S_x,                                                   (6)

where the right side denotes the **left** orthogonal of S_x.
Equality is (3). Restriction from (6) to the old slice is an
equivalence, since (6) is the image of coinduction when omitting
y by §3. Restriction to the new slice is also an equivalence, by
induction when omitting x.

Under these two equivalences the derived reflection has a concrete
formula. Keep the unchanged objects and replace the sink space by
the homotopy fiber of

    ⨁_{x→z, z∈Z₀} H(z) → H(x).                                     (7)

The new arrows are the components of its map to the direct sum
in dual bases. Indeed (1) for a dg module uses in addition the
homotopy for the composite supplied by the dashed arrow. The
condition Hom^*(S_y,H) = 0 says exactly that H(y) maps by a
quasi-isomorphism to that fiber. One can also obtain this directly
from coinduction. As a module on the old slice, the paths ending at
y are the cone of the map from P_x to the sum of the incoming
representables with the dual arrow coordinates. Apply derived Hom
into H.

For an ordinary representation with (7) onto, the fiber is the
kernel. This is the usual
[Bernstein–Gelfand–Ponomarev reflection](https://doi.org/10.1070/RM1973v028n02ABEH001526).
On Grothendieck groups the fiber formula always gives the simple
reflection: the new coordinate is the sum of the neighboring
coordinates with multiplicities minus the old one. A first or
last occurrence starts or ends a colour instead. There we have
only the corresponding change of support, with no assertion of
equivalence of quivers of different ranks.

For ordinary AR degrees one and two, the spaces of (5) on Z are
exactly the two-layer representations of
[the filtered arrow theorem, §4](2026-12-16-113351-radical-filtrations-on-irreducibles-and-reflection-functors-on-defects.md#4-two-adjacent-layers-give-a-reflection-functor).
At an omitted mesh, the exact sequence there is (7) with its
kernel, so that actual representation passes through (6). This
also works for every crossing defect of
[the Bruhat chain theorem](2026-12-16-120751-the-coxeter-length-difference-counts-moving-defects.md), at every earlier omitted
mesh, by the strictness formula of
[the flag theorem, §2](2026-12-16-113956-the-entire-recursion-inside-one-filtered-category-of-defects.md#2-a-strictness-argument).
At an earlier deletion both positions of the crossed colour have
zero space when the deleted label is the one being processed.
This follows from zero values on that label for both embedded
defects and the paired endpoint identity. The same is true at
intermediate surviving labels of a final simple mesh. One may
reorient at those zeros as in the two-layer proof. Births and
deaths at an omitted occurrence use the same exact sequence with
the missing space zero. In particular all these two-layer roots
are realized by exceptional quiver representations. Start with
the simple at the first cut of the elementary step. Each kernel
reflection with surjective map preserves the endomorphism ring
by its inverse cokernel construction, including insertion or
removal of a zero coordinate. Reorientation at a zero does also.
The norm is one by the root calculation, so the hereditary Euler
formula gives vanishing self-extensions.

## 7. Precedents and scope

The dg mesh construction in ordinary degree is familiar in this
project. Compare the quiver definition of
[Mochizuki](https://arxiv.org/abs/2602.01761v2)
(versioned source lines 1019–1032).
Only the definition is used here. No standardness assertion about
an enhancement of C is needed. The
earlier internally graded calculation
of Codex, proved/agent, already uses signed path counting and
simple resolutions for ordinary dg meshes. The
[periodic localization argument](../../multiplicative-basis-conceptual-proof/notes/2026-09-07-095230-periodic-localization-of-mesh-corrections.md)
of Codex, proved/agent, is a precursor for the word rotation in
§5 of the dg corner theorem. There the extra constraint of
homogeneous internal degree excludes the longer periodic words.
For a related Hilbert series phenomenon in partial preprojective
algebras see [Etingof–Eu](https://arxiv.org/abs/math/0512287v1)
(source lines 416–420).
Their white vertices are the places with the relation omitted.
We use no assertion that all those quivers satisfy our strict
mesh inequalities.

## Canonical implications

The two signs of closure are the two t-exact gluing conditions
with an ordinary quotient. The Euler and Serre structures of the
same dg category recover the local root datum. Crossing a cut is
a reflection through (6), and induction realizes the embedded
graded defects even through the recursive flags.
