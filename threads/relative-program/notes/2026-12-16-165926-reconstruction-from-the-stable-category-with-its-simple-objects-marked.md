# Reconstruction from the stable category with its simple objects marked

Date: 2026-12-16T16:59:26+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. The equivalence criterion

Let k be a field and d ≥ 1. Work with proper nonpositive
d-self-injective dg algebras Λ, i.e. add Λ = add Λ*[d−1] in
the derived category, with * denoting k-duality. Assume the
Frobenius window

    C = D_fd(Λ)^{[1−d,0]},          D = C / [add Λ]

has finite type and the residue division rings of D are
separable over k. For d = 1 omit semisimple direct factors.
We will use the basic projective dg algebra, the connective
derived endomorphism algebra of one copy of each indecomposable
projective of C. Write Σ for suspension in D and Ω for its
inverse. Record in D the set S of ordinary simple H⁰Λ-modules,
viewed as objects in degree zero.

**Reconstruction theorem.** For two such algebras over k and
the same d, a given k-linear additive equivalence of their
stable categories lifts to a zigzag of quasi-isomorphisms of
their basic projective dg algebras iff

* it sends S bijectively to S′ up to isomorphism,
* on the isolated vertices it intertwines the suspension
  functors up to natural isomorphism.

The lift induces the given functor up to natural isomorphism.
There is no assumption on its maps between indecomposables
other than the two conditions. In particular for d = 1 it
lifts to a **Morita equivalence** of the original algebras.
The second condition on a split semisimple component is just
a permutation condition. For general division rings it includes
transport on the rings. Here an isolate has no incident
irreducible, including no loop.

Equivalently the basic algebras up to quasi-isomorphism are
classified by the following data up to k-linear additive
equivalence respecting the markings and the suspension on
isolates:

1. the additive category underlying a finite k-linear triangulated
   category D with separable residue division rings, with the
   suspension on the semisimple isolated part,
2. a (−d)-Calabi–Yau configuration S in the convention of
   [the count theorem](2026-12-16-141706-the-size-and-periodicity-of-negative-calabi-yau-configurations.md#1-the-count-and-the-periodicity-test).

In particular all equivalence classes of algebras over a fixed
such stable input are the orbits of its configurations under
these additive autoequivalences. The tests for the configurations
use the valued mesh and the shift on labels alone. The stable
input in 1 keeps actual composition. For an enhanced triangulation
the realization also identifies its given triangles. No claim is
made that the original triangles of a possibly unenhanced input
are recovered.

For d = 1 any omitted semisimple factors have to be recorded
separately up to Morita equivalence. For d ≥ 2 no simple can be
a projective of C. In the zero case take the empty basic category.

### Precedents

* [Jin](https://arxiv.org/abs/1812.03737v3),
  lines 192–262 and 1446–1456
  gives the Frobenius and simple-minded system results and
  realizes configurations on the indicated Dynkin orbits.
  [Fushimi](https://arxiv.org/abs/2609.10396v1),
  lines 39–56, 565–569 and 739–749
  gives dg realization from a simple-minded system with a
  supplied enhancement in the higher setting.
* For d = 1 over algebraically closed fields compare
  [Chan–Koenig–Liu](https://arxiv.org/abs/1305.2576v1),
  lines 201–251 and 796–840,
  on the simple-image problem and classification by orbits.
  For lifting **individual** functors see Asashiba and the
  correction and extension by [Li–Liu](https://arxiv.org/abs/2107.09393v2),
  lines 94–100, 164–192, 404, 632 and 906.
  In particular their discussion of Asashiba's Proposition 3.3
  distinguishes compatibility with translation in Loewy length
  two from the problem of choosing lifts of all stable arrows
  which satisfy the full mesh relations.

Here we solve the latter lifting problem by relative rotation,
including arbitrary higher terms, without a case classification.
Our criterion concerns a lift identifying the projectives, not
an arbitrary derived equivalence. All the dg assertions use the
separability hypothesis above. We include the details of the
simple labels and the residue actions for those fields.

## 2. Reading the incoming arrows

The cohomology of Λ is supported in [1−d,0] by self-injectivity.
The projectives of C are add Λ and the injectives add Λ*[d−1],
as in [the window calculation](2026-12-16-150517-classifying-hulls-by-maps-between-the-boundaries.md#2-the-hulls-in-an-extended-module-category).
The quotient D is triangulated and enhanced by its singularity
model, see [the quotient proof](2026-12-16-155513-one-stable-triangulation-for-all-configuration-realizations.md#3-passing-from-the-window-to-singularities).
For each indecomposable projective p let s_p be the simple top
of H⁰p. These give the ordinary simples without repetition.
For d > 1 every indecomposable projective has nonzero bottom
cohomology in degree 1−d by the dual description, so is not a
simple in degree zero. For d = 1 we are dealing with ordinary
selfinjective algebras up to quasi-isomorphism. A projective
simple is injective and gives a separate semisimple factor,
which was excluded.

The s_p stay nonzero in D. Their endomorphism rings are still
division rings and there are no maps between distinct simples.
These division rings are also the residue division rings of the
p. Indeed H⁰ on the projectives gives an equivalence to the
ordinary projectives over H⁰Λ and reduction to the top gives
their residue endomorphisms. In particular **all** the residue
division rings of C are separable, since passage to D also
preserves them on the nonprojective indecomposables.

In D the objects Σⁱs_p for 0 ≤ i < d are represented by s_p[i]
in C, using the triangles with zero middle. Thus

    D(s_p,Ωⁱs_q) = D(Σⁱs_p,s_q) = 0        for 0 < i < d

by the t-structure upstairs. The s_p[i] generate every window
object by extensions, via its cohomology truncations and the
composition series in the heart. These triangles give triangles
in D. Therefore every nonzero object receives a nonzero map
from at least one Σⁱs_p in the indicated range, since otherwise
its endomorphisms vanish by exactness. This proves that S is
a configuration. So is

    A = ΩS.

For each p take the triangle

    a_p → p → s_p → a_p[1]                                            (1)

of [the cone test](2026-12-16-165629-which-negative-hom-spaces-are-forced-by-an-extriangulated-mesh.md#5-windows). Its first map is the
minimal sink to p, monic in C, and is an inflation. The stable
label of a_p is Ωs_p, an indecomposable. No projective summand
can occur in a_p. Indeed its inclusion followed by the inflation
would be an inflation from an injective into p, hence split,
contrary to radicality of the sink. Thus a_p itself is an
indecomposable, and the different p give distinct a_p.

The only incoming arrow at p is consequently from a_p, with
rank one over D_{a_p} on the right. Here D_x denotes the residue
division ring at x. It has rank one on the left too since

    D_{a_p} ≅ End_D(Ωs_p) ≅ End_D(s_p) ≅ D_p.

This gives an invertible bimodule. Mesh rotation forces the
arrow p → σa_p, with σ inverse AR translation on the stable
vertices. It accounts for every arrow out of p. Indeed an
arrow into another projective is excluded by its sink, and
every arrow into a nonprojective has its mate entering p.
The two-arrow tensor through p identifies the relation bimodule
with the product of the two invertible bimodules.

The AR triangles of D are the projections of the full AR
conflations at nonprojective ends. Indeed the radical maps
still have the factorization properties and the extension
between the surviving endpoints remains nonzero. On irreducibles
there is no change between surviving vertices, since passages
through projectives were in radical square. This also identifies
the projected mesh tensors. For clarity, even if the resulting
middle is empty, the generator bimodule is the one specified
by suspension in D. In the AR conflation a → M → y the
correspondence between the two division rings is defined by
morphisms of its extension, as in
[the species proof](2026-12-16-130743-simultaneous-reflection-of-defects-over-the-residue-division-rings.md#2-reflection-with-bimodules).
If M becomes zero in D, that extension is represented by the
isomorphism y → Σa of the AR triangle. The resulting actions
on the relation generator a → y are exactly those on
D(a,Ωy), using the inverse of the shifted isomorphism.
Equivalently if endomorphisms u of a and v of y correspond,
and r : a → Ωy is that inverse, then (Ωv)r = ru. This covers
both a newly empty mesh and one empty already in C.

## 3. Lifting the entire given equivalence

Take completed presentations of the two windows by
[the cone test](2026-12-16-165629-which-negative-hom-spaces-are-forced-by-an-extriangulated-mesh.md). By §2 these are insertions
on the periodic vertices with marks A and A′. Projecting
onto the stable labels gives ordinary categories D and D′.
Indeed on H⁰ this is just factoring out the ideal of the
deleted projectives, by [the deletion argument](2026-12-16-162630-vertex-deletion-and-the-singularities-of-the-complementary-corner.md#2-the-simple-test).
On ordinary maps the projected equivalence we want to lift is
the given one.

It transports A to A′. On isolates this follows by the
suspension hypothesis. Elsewhere even the action of Ω on
labels follows from the additive category, by
[the first sign change](2026-12-16-153921-the-reversible-roots-and-the-largest-triangulated-subcategory.md) in the triangulated
case, or use [lifting in the enhanced case](2026-12-16-161818-a-triangulation-from-a-deformed-mesh-and-lifting-a-prescribed-equivalence.md).
The nonempty stable mesh data follow on taking the radical
grading of the equivalence. On isolates we have exactly the
generator matching just explained. Thus
[relative rotation, §§3–4](2026-12-16-165234-lifting-an-isomorphism-of-the-periodic-mesh-through-its-boundary.md#3-starting-only-with-an-ordinary-equivalence)
lifts it to an isomorphism of the full completed dg meshes.
This step allows choices of the higher terms on both sides
without modifying the equivalence on stable maps.

Together with the cone test we have a zigzag of labelled dg
quasi-equivalences on the connective models, matching the
projectives. Restrict to the projective rows as in
[§5 there](2026-12-16-165629-which-negative-hom-spaces-are-forced-by-an-extriangulated-mesh.md#5-windows). This gives the requested
zigzag of basic dg algebras, inducing the prescribed stable
equivalence. Conversely any such identification of basic dg
algebras preserves the projectives and gives a t-exact
equivalence, hence preserves ordinary simples and induces a
triangle equivalence on the stable categories. This gives both
necessary conditions.

For d = 1 passage to H⁰ gives an isomorphism of the basic
ordinary algebras. The restriction of the induced equivalence
to their module categories is exact and gives the asserted
Morita equivalence, including for the original algebras upon
undoing basic reduction.

## 4. Realization, and what is seen by counting

Conversely take the data of §1 and insert vertices at A = ΩS.
The [configuration construction](2026-12-16-162630-vertex-deletion-and-the-singularities-of-the-complementary-corner.md#4-application-to-a-configuration-on-the-original-category)
gives a proper d-self-injective algebra realizing precisely D
additively and with the assigned suspension on the isolated part.
Its simple labels are ΣA = S. The enhanced assertion follows
from the same theorem. The numerical recognition of configurations
and independence of unrecorded choices of suspension on labels
are given by [the count theorem](2026-12-16-141706-the-size-and-periodicity-of-negative-calabi-yau-configurations.md) and
[the first sign change](2026-12-16-153921-the-reversible-roots-and-the-largest-triangulated-subcategory.md).

In the [equidistribution decomposition](2026-12-16-160042-fixing-the-projective-injectives-reduces-to-one-quotient.md) fix which
projective-injectives are omitted. Under their identification
with simple labels, write R ⊆ S for the omitted ones. The
projectives of the smaller problem in D are exactly

    σ Ω R,

and the injectives are ΩR. The set of added projectives can
also be written as S_D⁻¹ R, for the Serre equivalence S_D of D,
since τ = Ω S_D. In particular the first test on a stable
object x for deflation generation by a set X is simply

    D(x,R) → ∏_{u∈X, f:u→x} D(u,R),     g ↦ (gf)_f,                 (2)

being injective, by Serre duality applied to the projective
test. Here using the sum of R as target is sufficient, and
one may use only a basis of each Hom. The corresponding
inflation test is injectivity of

    D(ΩR,x) → ∏_{u∈X, f:x→u} D(ΩR,u).

Thus the two sets of closures and the sorting bijection can
be considered directly on this marked stable category. By the
mesh theorem the numerical sorting problem needs less data
than the algebra reconstruction.

## Canonical implications

For finite d-self-injective windows over the stated fields the
stable additive category with the ordinary simples marked and
the suspension on isolates classifies the basic dg algebra.
Relative path rotation lifts each eligible prescribed equivalence.
Omitting a set of projectives in the counting problem corresponds
to testing maps to the associated simple labels on the stable side.
