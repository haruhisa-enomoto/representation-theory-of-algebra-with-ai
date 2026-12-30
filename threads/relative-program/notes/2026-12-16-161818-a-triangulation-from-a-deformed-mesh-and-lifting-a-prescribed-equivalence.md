# A triangulation from a deformed mesh and lifting a prescribed equivalence

Date: 2026-12-16T16:18:18+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. The result

Work over a field k. By a finite category we mean an idempotent
complete k-linear additive category with finite-dimensional Hom
and finitely many indecomposables up to isomorphism. Suspensions
and equivalences here are k-linear. By a dg enhancement we mean a
k-linear one.

Take a perfectly paired species as in the [deformation theorem](2026-12-16-161242-higher-terms-in-mesh-relations-preserve-every-cohomology-layer.md)
with ordinary arrows of weight one and meshes of weight two.
Require **every** vertex to be paired both as start and as end,
so the translation τ is a permutation, σ = τ⁻¹. Give empty meshes
their rank-one bimodules too. Suppose the ordinary mesh category
is finite dimensional. Denote the dg mesh by Γ and let A be its
weight completion with arbitrary terms of length at least three
added to the mesh differentials as in that theorem. Write E for
add H⁰A. In per A, the perfect category of right modules, let fd
denote the subcategory of finite total k-cohomology.

**Theorem.**

1. Inclusion of the representables Q_x = A(−,x) induces an additive
   equivalence

       E ≃ per A / fd.                                                 (1)

   The quotient supplies E with an algebraic triangulation, including
   the empty meshes as AR triangles. Moreover the quotient map is an
   isomorphism on maps between these representables in all degrees
   ≤ 0. The inverse suspension on objects comes from the first sign
   change on the separated hereditary slice.
2. Suppose the vertex division rings are separable over k. Given
   **any** additive equivalence E → D to a finite dg-enhanced
   triangulated category, it lifts to a triangle equivalence, provided
   it intertwines the suspensions on the isolated part up to natural
   isomorphism. There is a dg bimodule giving the lift out of per A.
   More precisely A is a model of the connective truncation of the
   enhancement on the indicated representatives, inducing the given
   maps in degree zero.
3. For a finite category C with separable residue division rings,
   the following conditions are equivalent.
   * C admits a triangulation.
   * Its radical grading, on indecomposables, is the ordinary mesh
     of such a fully paired species.
   * C admits a dg-enhanced triangulation.

   In the middle condition isolated vertices may be paired with
   themselves. In constructing an enhancement one can prescribe
   any k-linear suspension equivalence on this semisimple part.
   In particular **any prescribed additive equivalence between two
   such dg-enhanced triangulated categories lifts**, subject only
   to the condition on that part.

In the second and third assertions an isolated vertex means one
with no incident irreducible, including loops. Nothing is asserted
about preserving a given **unenhanced** triangulation, nor about a
prescribed shift comparison on the other components.

### Precedents

For the existence and uniqueness questions compare

* [Hanihara, *Auslander correspondence for triangulated categories*](https://arxiv.org/abs/1805.07585v2),
  lines 89–105, 243–253 and 316–330,
  on twisted 3-periodicity and the standard case,
* [Muro, *Enhanced finite triangulated categories*](https://arxiv.org/abs/1810.10068v4),
  lines 203–220, 258–268,
  on existence and Morita uniqueness over a perfect field, including
  the distinction just made,
* [Keller, *A remark on a theorem by Claire Amiot*, p. 985](https://doi.org/10.1016/j.crma.2018.09.003),
  for lifting a given equivalence in the standard setting, and
* [Hanihara, *Truncation of dg categories and connective resolutions*](https://arxiv.org/abs/2610.08218v1),
  lines 427–439, 1976–1989 and 2043–2045,
  for localization from a truncation and computations by derived
  meshes in the Dynkin and orbit settings.

The purpose here is a construction on the same valued meshes as
equidistribution, allowing arbitrary higher terms and retaining
the specified functor. We use neither a classification by orbit
types nor an abstract uniqueness result.

## 2. The first sign change without an input triangulation

Form the separated hereditary species H with representations given
by right source and sink spaces p,q and maps

    p_v ⊗_{D_v} Irr(u,v) → q_u.

Here D_v is the vertex division ring and Irr(u,v) is the ordinary
arrow bimodule. On Dᵇ(H) let B be the change of cut

    p′ = q,   q′_u = cone(p_{σu} → ⨁_v q_v ⊗_{D_v} Irr(u,v)),

using the adjunction from the mesh tensor, transporting division
rings in the input. This is an equivalence by taking fibres
in reverse. Write v_x for the projective simple at sink x.
By [the path calculation](2026-12-16-155346-the-integer-lift-as-a-hereditary-derived-category-and-a-dg-orbit.md#2-the-positive-powers-compute-complexes-of-paths),

    H^i Γ_j(z,x) = Hom(v_z,B^j v_x[i])             (j ≥ 0).            (2)

This calculation only uses the species and the perfect mesh tensors.
Products are orbit composition, applying the first height shift to
the second map.

A module indecomposable moves to another module unless it is a
source simple. Indeed a kernel on a source would split off such a
simple. A source simple at σu goes to v_u[1]. The sink spaces
while moving from v_x are the degree-zero path spaces by (2).
Since the ordinary mesh is finite dimensional, these eventually
vanish. Thus for a least n_x > 0 we have

    B^{n_x} v_x ≅ v_{Ωx}[1].                                          (3)

In fact n_x is one more than the Loewy length of the radical-filtered
representable into x. Its penultimate position is the source simple.
All earlier positions after the initial one have nonzero sources.
Therefore Ω is injective. If two endpoints in (3) agreed, applying
a common inverse power would give a return to a sink before the
first shift, or equality already at the two starts. Hence Ω is a
permutation.

In the additive orbit with graded maps ⊕_{j∈ℤ} Hom(X,B^j Y[i])
the isomorphisms (3) are invertible classes from v_{Ωx}[1] to
v_x of height n_x. For i ≤ 0 only heights j ≥ 0 contribute to
maps between sink simples. Negative powers on v_y are negative
shifts of modules by (3), and v_z is projective. For each i ≤ 0
only finitely many heights contribute, by the successive segments
of (3). Thus (2) identifies all nonpositive morphisms between
sink simples with H^{≤0}Γ, with composition. No triangulation of
the orbit is needed for this argument.

By [flatness](2026-12-16-161242-higher-terms-in-mesh-relations-preserve-every-cohomology-layer.md), H^i A is finite dimensional in each
degree and has this same associated grading. Lift (3) to

    α_x : Q_{Ωx}[1] → Q_x.

Both postcomposition and precomposition give isomorphisms in the
following sense, for i ≤ 0,

    H^i A(z,Ωx) → H^{i−1} A(z,x),       H^i A(x,z) → H^{i−1} A(Ωx,z). (4)

They are filtered with a shift of n_x, and on the associated
grading they are the orbit isomorphisms just described. The
filtrations in each degree are finite and separated.

## 3. Why the quotient already consists of the vertices

The vertex simples s_y are perfect, by splitting series by their
last generator, as in [the flatness proof](2026-12-16-161242-higher-terms-in-mesh-relations-preserve-every-cohomology-layer.md#3-cohomology-on-a-finite-interval).
There are only finitely many possible last generators. They give
the same finite resolution for the completion, splitting the full
differential of each dashed arrow by its last ordinary arrow.
Consequently all objects of finite total cohomology are perfect
by truncations and composition series.

By the first isomorphism of (4), the cone of α_x is the ordinary
projective H⁰Q_x in degree zero, in fd. Write q for passage to
the quotient. As in [the orbit proof](2026-12-16-155346-the-integer-lift-as-a-hereditary-derived-category-and-a-dg-orbit.md#5-recovering-the-orbit-from-the-ordinary-dg-mesh),
denominators into Q_x can be replaced by composites
Q_{Ω^r x}[r] → Q_x. They lift through every denominator for r
large because its cone has finite total cohomology. Applying the
same vanishing to a further denominator proves the colimit
formula for maps. By the second isomorphism in (4) the transitions
for maps to Q_z[i], i ≤ 0, are already isomorphisms from the start.
This proves full faithfulness on E, the claim in nonpositive
degrees and stability of the image under shifts.

The resolution of s_y gives a triangle in the quotient

    qQ_a → qQ_M → qQ_y → qQ_a[1],          a = τy.                     (5)

Indeed the ordinary last-arrow generators give the middle term.
The remaining generator maps into it by the coefficients of the
full relation split by last arrows. The cone of the resulting
map from the cone of this first map to Q_y is the simple.
The two maps in (5) are a minimal source and a minimal sink among
the qQ's, since their leading terms give the paired bases and
the radical is nilpotent. For the empty mesh both are zero.

Let Y be any object of the quotient. The functor
F(x) = Hom(qQ_x,Y) is a finite right E-module. Finiteness holds
on shifts of the generators and passes to their thick closure.
For each vertex a let t^a be the covariant simple. A projective
presentation through the first relations is

    E(y,−) → E(M,−) → E(a,−) → t^a → 0.

Indeed (5) gives exactness at E(M,−), and the source generates
the radical. The empty case uses just E(a,−). Tensoring with F
gives exactness at F(M), again by (5). Thus Tor₁(F,t^a)=0 for
every a. A projective cover has zero kernel by Nakayama's lemma,
so F is representable. The representing map from a sum of qQ's
to Y is an isomorphism, since the qQ's are shift-stable and
generate. This proves (1), and (5) is now an AR triangle.
On the isolated vertices the suspension on division rings is
specified by the bimodules of the closed generators, by (4) or
directly by (5).

## 4. From an actual category to a presentation

For finite C, suppose its radical grading is the stated mesh
category, and its residue division rings are separable. Lift the
vertex rings into the endomorphism rings and the irreducible
bimodules into the radical. For the first assertion one can lift
one radical power at a time. For a square-zero kernel I the
multiplication error e(a,b) = s(a)s(b)−s(ab) of a unital linear
section is a Hochschild 2-cocycle. With separability element
∑ u_j ⊗ v_j the map b ↦ ∑ u_j e(v_j,b) has coboundary e by
the cocycle equation. Subtract it. The second assertion follows
by semisimplicity of the tensor products of the separable vertex
rings and their opposites.

The chosen arrows generate the radical by nilpotence. Evaluating
a quadratic mesh now gives an element in its third power. Cancel
it by a finite sum of longer paths, bimodule linearly by the same
semisimplicity. The resulting A maps in degree zero to C, since
series evaluate by finite truncation. It induces the given
isomorphism of radical gradings by (2) of the
[deformation theorem](2026-12-16-161242-higher-terms-in-mesh-relations-preserve-every-cohomology-layer.md). Hence E ≃ C.

Conversely a finite triangulated category has such a radical
grading. For completeness it has Serre duality. The functor
category of finite right modules on C has projective-injective
representables. Apply Hom to triangles presenting a module to see
injectivity: completing a presentation to a triangle gives a
projective resolution by the rotated triangles and evaluation
into any representable is exact in positive degrees. Finiteness
then accounts for all indecomposable injectives. Representing
the k-duals of covariant representables gives the Serre
equivalence. The resulting AR triangles give the paired tensors
and the ordinary mesh grading by
[Iyama, §§9.2–9.2.2](https://doi.org/10.1007/s10468-005-0968-5)
(lines 1742–1800),
as also in [the cut proof](2026-12-16-141706-the-size-and-periodicity-of-negative-calabi-yau-configurations.md#2-moving-the-cut-in-a-finite-triangulated-category).
An empty AR middle occurs precisely at the isolated vertices
by the pairing. There we insert the bimodule of inverse shift,
equivalently the maps of degree −1 from τy to y. This proves
assertion 3 concerning existence, using (1). The Verdier quotient
in (1) is algebraic, for example by the [dg quotient](https://arxiv.org/abs/math/0210114v7) of a dg model
of perfect modules by its full subcategory on fd. See Drinfeld,
lines 1080–1117.
By (1) the quotient is already idempotent complete.

## 5. Lifting to an enhancement before completion

Fix the equivalence in assertion 2. We may arrange that all
differentials have only finitely many terms. In fact for large
N every ordinary path of weight ≥ N is zero in H⁰A, by (2)
of the [deformation theorem](2026-12-16-161242-higher-terms-in-mesh-relations-preserve-every-cohomology-layer.md) and separatedness.
Truncate the relations before weight N, with N > 2. The omitted
tails are actual boundaries in A with primitives of weight ≥ N,
by successive elimination in the same theorem. Choose primitives
bimodule linearly using separability. Thus sending each dashed
arrow of the truncated presentation to itself minus the primitive
gives a map of completed dg categories fixing the ordinary arrows.
Its associated grading is the identity, so it is an isomorphism.
Use these finite differentials on the **uncompleted** free dg
category U, with completion i : U → A. No finiteness or equality
is assumed for H⁰U.

Regard the target D as per T for a small dg model T, and choose
representative homotopically projective right T-modules Z_x for
the images. The indicated actions of D_x on Z_x in the derived
category can be made strict after replacement. Here are details
to handle nonsplit division rings. For D₀ = D_x, the free
D₀-object D₀ ⊗ Z_x has the action map to Z_x and a D₀-linear
section in the derived category of T, given by
z ↦ ∑ u_j ⊗ v_j z in the separability notation. Their composite
on the free object is an idempotent commuting with D₀. It lifts
uniquely as a derived endomorphism of that free object in the
category of strict D₀-actions. Indeed maps out of the free object
there are just maps out of Z_x after forgetting, by adjunction,
so they correspond exactly to commuting maps in the ordinary
derived category of T. It is still idempotent. Split it in the
derived module category with D₀-action, which has coproducts
and is idempotent complete. A semi-free resolution there is
homotopically projective over T as well, by freeness over k.
Its underlying object with action in per T is the desired one.

Choose closed lifts of the images of the ordinary arrows, then
choose nullhomotopies for their mesh expressions. These choices
are bimodule linear since the vertex rings are separable. At an
empty mesh choose a degree −1 representative of the specified
shift isomorphism, equivalently an isomorphism in cohomology
between the generator bimodule and the maps of degree −1 there.
We obtain a U–T bimodule Z by freeness.

Extension by this bimodule sends the last-generator resolution
of each U-simple **to zero**. To verify this, write a = τy.
The second map g : Z_M → Z_y is a minimal right almost split
map by the prescribed equivalence. Its homotopy fibre is isomorphic
to Z_a, with radical projection p to Z_M. Indeed this is the AR
triangle with sink g. The first object for a nonempty mesh is
determined by the minimal weak kernel of g, preserved under the
additive equivalence by (5). The empty case uses the shift
hypothesis.

The chosen homotopy gives a map α from Z_a to that fibre whose
projection is the image of the first map of (5). For a nonempty
mesh pα is nonzero modulo radical square. A nonisomorphism α
between the two isomorphic indecomposables would contradict this.
For an empty mesh α is an isomorphism by choice. The total
three-term object is therefore zero. This is the
irreducible-component argument
of Codex (proved/agent), here applied to perturbed differentials.

## 6. Why the action extends through completion

It is important that a nilpotent action on cohomology need not
be nilpotent on chains. We do not evaluate series of the chosen
chain maps.

For any left U-module W whose cohomology in every degree is a
finite successive extension of the designated vertex simples,
the unit

    W → i* (A ⊗^L_U W)                                                 (6)

is an isomorphism in the derived category. Indeed it is so on each
simple. Splitting by **first** generators gives a finite free
resolution, and its extension to A is exactly the resolution of
the same simple. The assertion follows for bounded cohomology by
truncations. For a bounded-above W truncate below at successively
lower degrees. The discarded terms stay below that bound after
extension since A and U are nonpositive. This follows also by
taking a semi-free resolution with generators bounded above by
that same bound, resolving highest cohomology first. Hence the
bounded case proves (6) in each degree. Finally arbitrary W is
the homotopy colimit of its upper truncations. Both functors
preserve this colimit, proving (6).

Apply (6) to Z evaluated at each object of T. All the cohomology
spaces are finite dimensional in each degree, and the action of
H⁰U factors through the prescribed H⁰A, with nilpotent radical.
Thus the extended bimodule

    Z′ = A ⊗^L_U Z

restricts to Z up to quasi-isomorphism. Derived base change can
be computed within bimodules, since over k a semi-free bimodule
replacement computes the tensor pointwise. The resulting exact
functor per A → per T sends Q_x to Z_x and induces the prescribed
equivalence on H⁰. Indeed the ordinary arrows generate H⁰A over
the vertex rings, and (6) respects both. The right simple
resolutions for A come by extension from U, so are killed by
§5 and (6). Hence it factors through (1), giving a triangle
equivalence with the specified underlying additive functor.

Finally take a semi-free bimodule model of Z′. The action map

    A → Hom_T^•(Z′,Z′)^{≤0}

on the indicated family is a quasi-isomorphism on each pair.
Indeed it induces the quotient comparison of §3 followed by the
triangle equivalence just proved, in every nonpositive degree.
Here the truncation uses cycles in degree zero. This proves
assertion 2. Applying it after §4 to two supplied enhancements
proves the lifting statement of assertion 3.

## Canonical implications

The dg mesh with higher terms realizes a triangulation on the
original filtered additive category under the separability
hypothesis. For an enhanced input it recovers the supplied
triangles up to equivalence inducing the specified additive
identification. Formal completion of the path presentation is
compatible with this comparison by (6).
