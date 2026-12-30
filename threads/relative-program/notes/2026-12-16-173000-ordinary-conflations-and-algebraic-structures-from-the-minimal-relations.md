# Which finite additive categories and AR pairs carry the counting theorem?

Date: 2026-12-16T17:30:00+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. The ordinary and the algebraic answer

Let C be any idempotent complete, Hom-finite k-linear additive
category of finite type, over a field k. Assume its indecomposable
residue division rings D_x are separable over k. Use k-linear
extriangulated structures. A **conflation** here means the pair
of ordinary maps, with its extension class forgotten.

For each indecomposable y take the minimal radical sink g : M → y.
Thus g is right minimal and its image on representables is the
radical. The dual map at a is called its source. These exist by
finite type. Use two lists.

* For M ≠ 0 take the minimal weak kernel f : a → M of g, using
  a projective cover in mod C. Accept a → y if a is
  indecomposable, f is its minimal radical source and g is its
  minimal weak cokernel. These **nonempty** pairs automatically
  form a partial matching. The start determines the end by
  the dual test.
* Separately match any vertices a with zero source to vertices
  y with zero sink, without repetitions on either side, requiring
  D_a ≅ D_y over k. Include an invertible rank-one D_y–D_a
  bimodule up to isomorphism for each such **empty** pair.
  Equivalently remember a division-ring isomorphism up to inner
  automorphism. A vertex can be used in both roles.

**Theorem.** Choose **any subset** of the accepted nonempty pairs
and any such empty matching.

1. These are exactly the possible AR pair data on C. Every choice
   is realized by a full extension-closed subcategory of a k-linear
   dg-enhanced triangulated category. The unmatched ends are the
   projectives P and the unmatched starts the injectives I.
2. For all extriangulated inputs the two sets P,I determine the
   deflations and inflations, respectively. The paired labels
   determine all conflations, including their actual maps in C.
   Thus **every** input has an algebraic model on C giving
   exactly the same ordinary conflations. In particular this
   applies to both closure systems, all their hulls, and the
   entire equidistribution bijection.
3. Among structures with a k-linear dg realization these data
   determine the extriangulated structure up to an equivalence
   inducing the identity on C. More generally every prescribed
   k-linear additive equivalence respecting the paired labels
   and the bimodules at empty pairs lifts to an extriangulated
   equivalence between such inputs. No comparison on extension
   classes is prescribed in advance.

The matching at empty pairs can be specified by the inverse
of the bimodule E(y,a). It matters for part 3. The empty
matching on labels matters already for part 2, for example
on a semisimple category. Equivalence in part 3 does not say
that the dg realizations themselves are quasi-equivalent.

There is a useful asymmetry. The paired meshes force **all**
the minimal relations of C except those from I to P. Our dg
category keeps those relations as well. They account for the
gap between this theorem and a presentation by just the
[deformed mesh](2026-12-16-161242-higher-terms-in-mesh-relations-preserve-every-cohomology-layer.md). No monicity assumption on
projective sinks occurs.

### Related results and scope

Use [Ogawa, Exact dg structures are classified intrinsically by bi-Serre subcategories](https://arxiv.org/abs/2609.25583v1),
lines 964–986, 2390–2412,
and [Chen, Exact dg categories II](https://arxiv.org/abs/2406.11226v1),
lines 1513–1559, 1975–1990 and 2134–2142.
They classify exact structures **on a fixed connective dg
category** and realize them by quotient, respectively. The
construction here starts with the ordinary additive category.
We build the dg category from its minimal relations, check the
bi-Serre condition on the chosen simples and show how to lift a
prescribed equivalence. For the earlier ordinary setting compare
[Enomoto's exact-structure classification](https://arxiv.org/abs/1705.02163v4),
lines 628–645 and 803–823.

For related finite realization questions see
[the fully paired theorem](2026-12-16-161818-a-triangulation-from-a-deformed-mesh-and-lifting-a-prescribed-equivalence.md),
[the cone test](2026-12-16-165629-which-negative-hom-spaces-are-forced-by-an-extriangulated-mesh.md), and the
[finite-type extension calculation](../../extriangulated-triangulated-embedding/notes/2026-11-22-004732-exotic-frobenius-obstructions-and-finite-type-structure.md)
§1 (Antigravity, proved/agent). The first two use just the mesh
relations. The third computes a transpose of a syzygy from an
ordinary defect. We use simple resolutions over a dg category
instead. The theorem here gives no algebraicity assertion for
a **specified** unenhanced extension structure. In particular
this qualification is essential in the triangulated case.

## 2. Necessity and which maps occur

Any given extriangulated structure has AR extriangles and
enough projective and injective objects by
[the finite-type argument](2026-12-16-105839-a-categorical-proof-by-passing-to-the-costable-category.md#1-three-facts-about-the-boundary).
At a nonempty AR extriangle a → M → y the two maps are a minimal
source and sink and are weak kernel and cokernel. These are minimal
as weak kernel and cokernel since the endpoints are indecomposable
and the maps nonzero. At an empty pair the radical out of a and
into y vanishes. The zero-middle extriangle represents both Hom
functors at the ends,

    E(y,−) ≅ C(a,−),             E(−,a) ≅ C(−,y),

so the indicated bimodule is invertible. This proves necessity.

A map is a deflation precisely if applying C(P,−) makes it
surjective. Indeed use a projective deflation and cancellation.
Dually characterize inflations by I. Suppose a given g : M → Y
is a deflation in two structures with the same paired labels.
The two weak kernels f : A → M have the same minimal part.
We must account for possible zero summands in their domains.

Split off from g the zero part of its domain, leaving a right
minimal map g₀. This splits off identity conflations Z → Z → 0.
For example project the first map to the zero part Z of g.
It is split onto by the weak kernel property. By changing the
decompositions one splits off the indicated identity pair, with
split extension component by exactness. In the remaining conflation
f₀ is radical. Otherwise splitting an invertible entry of f₀
would exhibit a nonzero zero summand of g₀. Let

    F = coker C(−,g),          ΔF = coker C(f₀,−).

By [defect duality](2026-12-16-105839-a-categorical-proof-by-passing-to-the-costable-category.md#1-three-facts-about-the-boundary) Δ
is a contravariant exact equivalence of the defect categories,
taking the simple at y to the opposite simple at the paired
start a. The categories are the full Serre subcategories of
functors vanishing on P and I respectively. Consequently the
multiplicities in the **top** of ΔF are fixed, from the socle
of F. Since f₀ is radical, these are exactly the multiplicities
in its domain. This determines the extra zero summands as well.
Weak kernels with the same domain are equivalent by an
automorphism there, by uniqueness of projective covers with the
zero summands restored. Thus both structures give exactly the
same ordinary pairs. This argument uses no separability.

## 3. What the minimal relations look like

Lift the vertex rings and arrows V(x,z) = rad(x,z)/rad²(x,z)
by separability, as in
[the presentation argument](2026-12-16-161818-a-triangulation-from-a-deformed-mesh-and-lifting-a-prescribed-equivalence.md#4-from-an-actual-category-to-a-presentation).
Write T for the completed tensor category on the lifted species,
J for its arrow ideal, L for the kernel of evaluation in C.
Then J^m ⊆ L ⊆ J² for some m. Lift the minimal relation bimodules

    W = L / (JL + LJ)

to ordinary polynomials in L, bimodule linearly. Such lifts exist
by truncating after length m and then splitting by separability.
All products here can be read as paths in traversal order,
regardless of the convention for composing maps.

We spell out two standard presentation facts. Split a relation
ending at y by its last arrow, taking a right basis of V(z,y)
over D_z for each middle z. The preceding coefficients give
the entries of a column into M_y. This identifies W(−,y) with
the top of the kernel of C(−,M_y) → rad(−,y), as a collection
of right vertex spaces. Indeed arbitrary entries in the kernel
lift to a relation. Those with all coefficients in L are the
relations with a relation already in the prefix. Factoring the
column through radical maps at its input accounts for the products
on the other side. This proves the assertion. Splitting by
**first** arrow gives the opposite assertion.

Consequently if a → y is an accepted nonempty pair, the only
relation space ending at y or starting at a is W(a,y), of rank
one on both sides. The quadratic leading tensor is perfect,
pairing all arrows out of a with all arrows into y through each
middle label. In detail, split any generator of W(a,y) by last
arrow. Its coefficient column is a minimal weak kernel since
it generates the indicated kernel and a is indecomposable. Up
to automorphism of a it is the source at a. Its entries at z
thus give a left D_z-basis of V(a,z). This is precisely the
required pairing, compare [the species convention](2026-12-16-130743-simultaneous-reflection-of-defects-over-the-residue-division-rings.md#2-reflection-with-bimodules).
At a chosen empty pair there are no ordinary paths of positive
length out of a or into y, and no such relation. These arguments
also give a direct test for a nonempty pair by relation spaces
and their quadratic terms.

## 4. One dg category for the choices

Take A to be the completed dg path category on the lifted ordinary
arrows of degree zero and one degree −1 generating bimodule for
each W(x,z). Its differential is the chosen polynomial lift.
Include also the generators of the chosen empty pairs in degree
−1, with zero differential. Complete in path length degree by
degree. Use additive closure when applying results on dg categories.
Then

    H⁰A ≃ C.

Indeed all boundaries evaluate to zero. Conversely the lifted
relations generate L modulo multiplication of L on either side
by J. Substitute repeatedly in the remainder. After n steps
each remainder has at least n ordinary outer arrows and an
inner relation. The resulting sum using one dashed generator
per term converges and has the original relation as differential.
This argument applies to all formal series.

Write Q_x for a right dg representable, s_y the simple at y,
and s^a the covariant simple at a. The result is independent of the polynomials up to dg isomorphism
fixing the ordinary generators. In fact write each new lift in the
old relations as above, and send the corresponding new dashed
generator to that primitive. Choose this bimodule linearly by
separability. The resulting map is invertible on generators modulo
paths of length two, since the coefficients there in degree −1
are precisely the basis change on W. Keep the empty generators
fixed. Invert the map by successive path lengths.

Every vertex simple is perfect
with a resolution consisting of the free vertex term, the last
arrows shifted by one and the last degree −1 generators shifted
by two. Indeed the augmentation kernel of Q_y splits as a
graded free module by last generator. Its differential has just
the additional components from splitting the prescribed relations
by last arrow. There are finitely many generators so this also
holds on series. The opposite assertion uses first generators.

At a chosen pair a → y we have the stronger calculation

    RHom_A(s_y,A)[2] ≅ s^a.                                           (1)

Here the right side uses the opposite representable convention.
Choose a basis of the one dashed generator at that end, and
write its differential as g f with g the sink row of ordinary
arrows and f the column of coefficients grouped as above. The
resolution of s_y is the three-term totalization

    Q_a → Q_M → Q_y

with that generator, up to the totalization sign, as nullhomotopy. Its shifted dual is the
resolution by first generators at a. To see this even in the
presence of higher terms, use the entries of f as the first
ordinary generators out of a. They give a free decomposition
of the corresponding summand of the augmentation kernel as
graded **left** modules, because the leading basis change is
invertible and higher terms raise length. Invert by successive
lengths. There is only the one dashed generator out of a and
its differential in this decomposition has coefficients g.
Thus the shifted dual is exact except at the opposite simple.
This also proves (1) for the empty pair with M = 0. Rank one
on both sides is what allows the same generator to be used.

The Serre subcategory of finite H⁰A-modules generated by all
chosen s_y therefore lies in Ogawa's category of defects.
Indeed each object belongs to the triangulated hull by the
finite resolutions and extension closure, has cohomology only
in degree zero and has dg dual concentrated in degree two by
(1) and induction on length. The shifted dual gives an exact
anti-equivalence onto the Serre category on the chosen s^a,
by the opposite calculation and perfect biduality. These are
precisely the two Serre conditions.

Apply Ogawa and Chen as cited in §1. The chosen exact dg
structure gives the desired extension-closed category inside

    tr(A) / thick(s_y : y chosen as end),                            (2)

where tr denotes the triangulated hull. Indeed the objects
killed are generated by the totalizations of conflations, here
exactly the chosen finite defects. One gets the same Hom spaces
by taking the quotient inside per A. The displayed resolutions
with (1) are the AR extriangles by the source and sink properties,
and the chosen simple defects exhaust all the nonprojective
labels. At empty pairs the degree −1 generator yields the
isomorphism Q_a[1] ≅ Q_y, realizing exactly the specified
bimodule. This proves existence.

## 5. Lifting a prescribed equivalence

Let the additive identification with a full extension-closed
subcategory of a k-linear dg-enhanced triangulated category
be given, with the same paired labels and the specified
identification of the bimodules at empty pairs up to isomorphism.
Pass to perfect modules over a small dg category on representatives
Z_x of the images. Write U for the uncompleted version of A.
The comparison of [the fully paired case](2026-12-16-161818-a-triangulation-from-a-deformed-mesh-and-lifting-a-prescribed-equivalence.md#5-lifting-to-an-enhancement-before-completion)
works with the following details.

Strictify the vertex ring actions on the modules Z_x. The action
splits Z_x off the induced free D_x-object in the derived category
by the separability element. Lift the resulting idempotent by
free adjunction in the derived category with D_x-action and split
it there. Indeed maps from the free object are detected after
forgetting the action by the adjunction, so the lifted projection
is still idempotent. Take homotopically projective representatives.
Choose closed representatives of all ordinary arrows and nullhomotopies
of all the lifted polynomial relations, bimodule linearly by
separability. For an empty generator use the corresponding
isomorphism Z_a[1] → Z_y. This is an action of U on Z.

The right simple resolutions for all **chosen** ends go to zero
by derived tensor with Z. For a nonempty pair the sink row g
in the target has a triangle with first object Z_a by the
prescribed pairing. The nullhomotopy gives a map from Z_a to
the fibre of g with projection the image of f. This map must
be invertible. Indeed a radical endomorphism followed by the
radical fibre projection would have all entries in radical
square inside C, whereas f has an irreducible entry. This is
the irreducible-component argument
of Codex (proved/agent). For an empty pair use the chosen
isomorphism. The additional relations are needed to define
the action but there is **no** requirement to kill the simples
at unmatched ends.

Now extend from U to A by derived tensor. This preserves the
modules Z and their given maps in degree zero. To justify the
completion step use [the unit argument](2026-12-16-161818-a-triangulation-from-a-deformed-mesh-and-lifting-a-prescribed-equivalence.md#6-why-the-action-extends-through-completion).
On each vertex simple on either side, extension from U gives the
corresponding simple by the same first or last generator resolution,
including all the added relations. The unit is therefore invertible
on any module whose cohomology carries an H⁰U-action through C.
For the heart use its finite radical filtration with possibly
infinite direct sums of simples as layers. For bounded-above
objects use truncation below, since both dg categories are
nonpositive. Finally use the homotopy colimit of upper truncations.
The hypothesis holds on Z evaluated at each test object, by the
action of C on cohomology. Thus the extended bimodule still gives
the prescribed equivalence on H⁰ and kills all chosen simples.

We obtain an exact functor from (2) to the target inducing the
specified additive identification. The induced map of E groups
is injective. An extension mapping to zero has a split deflation
in the target and hence also in C. It is onto as well. For fixed
Y use in (2) a conflation Q → P → Y with P projective. The image
is still a triangle with P projective for the given target
structure. The two extension groups E(Y,X) are the same cokernel
of C(P,X) → C(Q,X) under the comparison. This proves the required
extriangulated equivalence. Applying this twice with the same
presentation proves part 3. No finiteness of higher Hom spaces
in the target has been used.

## 6. Consequences

For a fixed matching of the empty pairs, one dg category A works
for **all** subsets of the nonempty pairs and all submatchings
of the specified empty pairs. Use nested Serre subcategories of
the same heart and nested Verdier quotients. Thus the Boolean
choice in the counting problem has a simultaneous model with
one generating relation for every minimal relation of C. At
unmatched ends the extra relations are exactly those from the
unmatched starts, that is, from injectives to projectives.
Equivalently they measure the Ext² block in
[the monicity criterion](2026-12-16-122807-closure-rejective-subcategories-and-the-degrees-of-approximations.md#2-the-obstruction-to-a-monic-approximation).

In particular the full nonpositive Hom groups in (2) are H^{≤0}A
by Chen's embedding theorem. They are the **same** for all
subsets in this simultaneous construction. Its positive Hom
groups are the intrinsic Yoneda groups by Chen's higher-extension
comparison, so these choices provide full bivariant systems
with the mixed square by associativity. The maps to any given
dg realization in §5 also compare the negative groups in both
variables, using the lifted equivalence on the nonnegative part
when those degrees are intrinsic. No terminal property among
all systems is implied, as [the three-object obstruction](2026-12-16-171811-three-object-obstruction-to-universal-bivariant-extensions.md)
shows.

If all projective sinks are monic, the only negative generators
are those of the meshes. Under the extra vanishing in the
[cone test](2026-12-16-165629-which-negative-hom-spaces-are-forced-by-an-extriangulated-mesh.md) the comparison even identifies the
connective dg categories. Without this test an arbitrary
realization can have other negative cohomology.

## Canonical implications

Over a field with separable residues, the additive category and
the local pairing tests suffice to recover exactly the possible
ordinary conflations. They classify the k-linearly dg-realizable
structures with the data at empty pairs. This explains the
sufficiency of local AR data in the counting problem without
assuming that every given extriangulated structure is algebraic.
