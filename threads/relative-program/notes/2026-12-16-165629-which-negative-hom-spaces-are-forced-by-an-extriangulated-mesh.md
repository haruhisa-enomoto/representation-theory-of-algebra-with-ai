# Which negative Hom spaces are forced by an extriangulated mesh?

Date: 2026-12-16T16:56:29+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. A test at the projectives

Let C be a full extension-closed idempotent complete additive
subcategory of a k-linear dg-enhanced triangulated category D,
over a field k, with the extriangulated structure from triangles.
Assume C has finite type and that D(X,Y[j]) is finite dimensional
for all X,Y in C and every j. Assume all residue division rings
of indecomposables in C are separable over k. Use the connective
dg category G on representatives of ind C, truncating the dg Hom
complexes at cycles in degree zero.

Write P for the projectives of C. For p in ind P take its
minimal sink and complete it in D,

    M_p → p → b_p → M_p[1].

**Cone test.** The following are equivalent.

1. For every p in ind P,

       D(C,b_p[i]) = 0       for i < 0.                                (1)

2. G has a presentation, up to dg quasi-equivalence, by a
   completed dg mesh of the full AR species of C, with ordinary
   generators of weight one and relation generators of weight two,
   and possibly higher terms in the mesh differentials. The
   identification respects the labels and the full mesh data.

In (2) include a closed generator a → y of degree −1 with
bimodule D(a,y[−1]) for an AR triangle a → 0 → y → a[1].
For a nonempty mesh use the perfect tensor provided by the AR
maps. In fact under (1), **every** k-linear additive equivalence
from the ordinary category of such a completed mesh to C lifts
if it matches P, the pairs and the indicated bimodules of empty
meshes. It may be prescribed on all ordinary maps. This gives
the same statement for equivalences between two categories as
in (1), supplying a zigzag of dg quasi-equivalences on their
connective models.

In particular let Λ be proper nonpositive with cohomology
confined to [1−d,0], d ≥ 1, and use the finite window

    C = C_d(Λ) = D_fd(Λ)^{[1−d,0]}

assuming finite type and the same separability. Then (1) holds.
Every such equivalence of windows, matching projectives and
full pair data as above, comes from a zigzag of quasi-isomorphisms
of the **basic projective dg algebras**. These replace the free
module by one representative of each indecomposable summand.
The induced equivalence between the derived categories restricts
to the prescribed functor up to natural isomorphism. In particular
there is no need to assume the chosen equivalence respects
extriangles in advance.

The test isolates the effect of the embedding in D. Already for
C consisting of the sums of one projective p, the additive
category and the absence of AR pairs would say nothing about
arbitrary negative maps p → p[i] in D. Here (1) requires them
all to vanish when End(p) is a division ring.

### Inputs and comparisons

For finite windows the simple resolutions are those of
[Mochizuki](https://arxiv.org/abs/2602.01761v2),
lines 407–434 and 752–802.
The proof uses the comparison by simple modules
§4, and the irreducible-component argument
§§1–2, of Codex (proved/agent). We apply the latter **before**
truncating the three terms, and then keep just a bound on the
discarded columns. This lets the same proof treat arbitrary
higher relations and embedding categories as above.
For the triangulated case without projectives see
[the triangulation and lifting theorem](2026-12-16-161818-a-triangulation-from-a-deformed-mesh-and-lifting-a-prescribed-equivalence.md).

## 2. The ordinary presentation

There are AR extriangles by [finite type](2026-12-16-105839-a-categorical-proof-by-passing-to-the-costable-category.md#1-three-facts-about-the-boundary).
Condition (1) in degree −1 makes every projective sink monic
in C by the long exact Hom sequence. The dual boundary condition
follows by [the Ext² calculation](2026-12-16-122807-closure-rejective-subcategories-and-the-degrees-of-approximations.md#2-the-obstruction-to-a-monic-approximation).
Thus C is an additive τ-category. Its radical grading is the
ordinary mesh by [Iyama, *τ-Categories I*, §9.2](https://doi.org/10.1007/s10468-005-0968-5),
lines 1742–1800.
Retain all the empty pairs supplied by C, although they add
nothing to the ordinary relations. Their endpoints have division
endomorphism rings since there are no radical maps out of a or
into y. The isomorphism y ≅ a[1] thus gives precisely a rank-one
invertible bimodule D(a,y[−1]).

By [lifting the vertex rings, arrows and relations](2026-12-16-161818-a-triangulation-from-a-deformed-mesh-and-lifting-a-prescribed-equivalence.md#4-from-an-actual-category-to-a-presentation)
we have a completed dg mesh A and an ordinary equivalence
add H⁰A ≃ C. That construction uses just the mesh presentation
of the associated grading, separability and
[flatness](2026-12-16-161242-higher-terms-in-mesh-relations-preserve-every-cohomology-layer.md). For the rest of the proof take any
such A and any equivalence matching the required data.

## 3. The lift and the three columns

As in [§§5–6 of the filtered lifting proof](2026-12-16-161818-a-triangulation-from-a-deformed-mesh-and-lifting-a-prescribed-equivalence.md#5-lifting-to-an-enhancement-before-completion),
first make the differentials polynomial. A sufficiently high
tail of each relation has a primitive of the same minimum
weight, since H⁰A is finite dimensional and leading boundaries
lift. Changing just the dashed generators by these primitives
gives the isomorphism, preserving the ordinary equivalence.
Call the uncompleted path category with the finite differentials
U. Use a dg module model of D on the indicated objects. Strictify
the vertex actions on their representatives Z_x as in §5 there.
Choose closed ordinary arrow lifts and nullhomotopies of the
specified differential expressions, bimodule linearly by
separability. At empty meshes use the given bimodule isomorphisms
in cohomology. This defines a left U-action.

Extend by derived tensor to A. The resulting bimodule Z′, taken
semi-free, still represents exactly those objects with the given
arrow maps. Indeed on evaluation at the original representatives,
each cohomology is finite dimensional with action through H⁰A.
Thus the unit of completion is an isomorphism by
[the completion argument](2026-12-16-161818-a-triangulation-from-a-deformed-mesh-and-lifting-a-prescribed-equivalence.md#6-why-the-action-extends-through-completion).
It suffices to use the full dg category of the original
representatives as the right side throughout, by dg Yoneda.
Write G′ for the connective dg endomorphism category of Z′.
It is quasi-equivalent to G by including the two families into
their common full connective dg category, since they represent
isomorphic objects. We have an action map

    A → G′

inducing the prescribed ordinary equivalence. To see how it acts
on a simple resolution we can restrict the action to U. Indeed
the A-resolution is extension of the U-resolution by last
generators, and the unit of completion on the family is an
isomorphism of U-modules in the derived category. Thus the
**untruncated** total objects in the following calculation can
equally well be computed with the original lifts.

Fix a nonprojective y, with AR start a. Apply the last-generator
resolution of the right simple at y to the family Z. The
resulting total object has terms

    Z_y,            Z_{M_y}[1],             Z_a[2]                    (2)

with the multiplicity spaces of the species understood. For
example choosing bases on the incoming arrows identifies the
middle sum with that of the sink M_y. The ordinary part into
Z_y is a minimal sink g by the prescribed equivalence. The
preceding map f is obtained by splitting the relation by its
last arrow. For a nonempty mesh it is nonzero modulo radical
square by the perfect tensor. The homotopy of gf is the lift of
the dashed arrow, using a generator of its rank-one module.

The fibre of g in D is isomorphic to Z_a, with projection to
Z_{M_y} radical, since g can be used as the sink of an AR
triangle in C. The chosen homotopy defines a map from Z_a to
that fibre whose projection is f. It is an isomorphism. Otherwise
it would be radical and f would lie in radical square. For an
empty mesh it is an isomorphism directly by the choice of
homotopy. Thus (2) is zero in the untruncated category.

Extend instead the A-resolution along A → G′. Evaluate it at
any z. This gives the total complex with the three columns

    τ^{≤0} Hom^•(Z′_z,Z′_y),
    (τ^{≤0} Hom^•(Z′_z,Z′_{M_y}))[1],
    (τ^{≤0} Hom^•(Z′_z,Z′_a))[2].                                    (3)

They form a subcomplex of the corresponding untruncated total
since the extra homotopy entry has degree −1. That larger total
is acyclic by (2). The quotient has cohomology in degrees ≥ −1
since each discarded column starts in degree ≥ 1 before shifting.
Consequently (3) has no negative cohomology. It is nonpositive
and its degree zero cohomology is the cokernel of the sink on
ordinary representables, exactly the simple at y. The comparison
is the augmentation. This argument includes M_y = 0.

## 4. Two columns and simple detection

At p in P use only the first two columns. The untruncated
total now computes the maps from Z′_z into b_p. The quotient
by the two truncated columns has cohomology in degrees ≥ 0,
so the truncated complex has precisely the same **negative**
cohomology as the untruncated one. Its degree zero cohomology
is again the simple. Hence the extended complex resolves the
simple exactly under (1).

Conversely if a presentation as in assertion 2 is given, the
simple at p already has the two-term resolution by representables
from its sink. A dg quasi-equivalence transports this triangle
to the one on the actual connective representables, preserving
the simple since cohomology modules correspond. The map in
the triangle is the actual sink up to isomorphism, determined
in H⁰. The same two-column comparison forces (1).

Under (1) all the simple augmentations for A → G′ after derived
extension are quasi-isomorphisms. This implies the action map
is a quasi-isomorphism on each pair. Indeed its cone K as a
left A-module is bounded above, and each right simple tensors
to zero with K by the augmentations. If highest nonzero
cohomology existed, its semisimple top would survive tensoring
with the sum of the simples in that degree. This uses
connectivity and nilpotence of the radical of H⁰A. This proves
the cone test and the lifting assertion.

## 5. Windows

The projectives are the sums of summands of Λ. For any
indecomposable one, write s_p for the ordinary simple top
of H⁰p. The fibre of p → s_p belongs to C and gives its sink.
Indeed any map X → p nonzero on projection to s_p is onto on
H⁰ by Nakayama's lemma. It is a deflation in C, hence splits.
The composition test uses
D(X,s_p) = Hom_{H⁰Λ}(H⁰X,s_p) by the t-structure. Thus every
nonretraction factors through the fibre, and the fibre map
is monic in C since D(C,s_p[−1]) = 0. It is radical and minimal.
This proves b_p ≅ s_p, giving (1) in all negative degrees.

Restrict the labelled connective presentations to the projective
summands on each side. These are models of the basic projective
dg algebras. Indeed the projectives have no positive maps to
one another. The sums of one of each generate the perfect
categories since they contain the free modules up to finite
sums and summands. Dg Yoneda on them gives derived equivalences,
by the tensor-Hom adjunction and generation by the free modules.
For any object X of the window, RHom from these projectives
into X has no positive cohomology either. Therefore the modules
given by the projective rows of G already compute the whole
images of X under these equivalences. This holds naturally on
all maps in H⁰. A labelled dg quasi-equivalence transports
these modules over the identified projective dg algebras, by
the representable comparisons. The zigzag thus induces the
prescribed functor on the windows, proving the assertion.
Projective evaluation also detects the cohomological bounds, so
the equivalence is t-exact on the corresponding derived categories.

## Canonical implications

The full completed mesh models all nonpositive Hom in an
extension-closed finite category precisely under the projective
cone test. This includes the whole range from finite module
categories to enhanced triangulated categories. In finite
extended module categories the full pair data give the stated
lifting of equivalences to basic dg algebras.
