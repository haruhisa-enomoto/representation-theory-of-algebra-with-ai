# A square-zero, a cubic and a quintic variable

Date: 2027-01-01T05:43:30+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Over any field k put Tₘ=k[x]/xᵐ and R=T₂⊗T₃⊗T₅. Then

    c.gldim R = gen.dim R = rep.dim R = 4.

The [complete-intersection lower bound](2026-12-05-000334-syzygy-resolutions-and-dimension-bounds.md)
is four. As in the [quartic case](2027-01-01-053820-a-square-zero-a-cubic-and-a-quartic-variable.md),
apply the [three-cosyzygy criterion](2027-01-01-053310-three-cosyzygies-in-the-stable-auslander-tensor-product.md)
to B₃⊗B₅, with Bₘ the stable Auslander algebra of Tₘ.
Here B₃ is the radical-square-zero two-cycle and S=B₅ is
the preprojective algebra of type A₄, of finite representation
type by [the two-term flag argument](2027-01-01-045437-resolving-by-transposes-over-stable-auslander-algebras.md#the-exponents-four-and-five).
By [the four-shift criterion](2027-01-01-054213-four-shifts-and-an-invariant-generator.md)
and the nested generators in the quartic case, it remains to
give a generator V over the stable Auslander algebra C of S,
invariant up to additive closure under the automorphism σ
coming from Ω_S⁻¹, with gl.dim End_C(V)≤3.

We give details of the translation quiver and its relations
to obtain this generator uniformly over k. These calculations
only use ordinary Auslander–Reiten theory. In particular they
do not require an assumption of standardness over an algebraic
closure.

## Translation

We use right modules. Let τ be the stable Auslander–Reiten
translation over S. On indecomposable nonprojectives we have

    τ = Ω_S⁻¹,         Ω_S³ = reflection,          τ⁶ = 1.          (1)

In fact S is the endomorphism algebra of the sum of the four
nonprojective indecomposables in the stable category of T₅.
The syzygy there acts by reflection of the line, interchanging
inclusions and projections by [the coordinate calculation](2027-01-01-053310-three-cosyzygies-in-the-stable-auslander-tensor-product.md#the-coordinate-twists).
Call this functor ρ. It is the stable Serre functor since
T₅ is symmetric. Write Y for the representable functors on
this stable category, identified with projective S-modules.
Serre duality gives the Nakayama functor on the projectives
by Y(X)↦Y(ρX), hence on all modules by the associated twist.
The third syzygy over S acts by the same twist up to projectives.
Indeed present a module by Y(X₁)→Y(X₀) and complete X₁→X₀ to
a triangle with third term Z. The projective resolution given
by the long exact sequence continues to the left by

    Y(ρX₁) → Y(ρX₀) → Y(ρZ) → Y(X₁) → Y(X₀).

The cokernel of the first displayed map is the third syzygy.
Now use τ=Ω_S²ν_S, with ν_S the Nakayama functor, to get (1).

## The orbit graph

Let s₁,…,s₄ be the four simple S-modules in line order,
and Pᵢ their projectives. All four socles are simple, with
soc Pᵢ=s_{5−i} by reflection. The projectives at the ends are
uniserial of length four, and P₂ has layers

    2,     1⊕3,     2⊕4,     3.

These follow directly from the inclusion and projection maps
of the cyclic modules over T₅, or from paths with the mesh
relations. Thus Ω_S s₁ has top 2, and Ω_S s₂ has top 1⊕3.
The second syzygies of s₁,s₂ have socles respectively 3 and
4⊕2: these are the full socles of the projective covers of the
first syzygies, since the covering maps into the nonprojective
indecomposables kill the socles. This last assertion uses
injectivity of the projectives and essentiality of their
simple socles.

It follows that the orbits of s₁ and s₂ under τ both have
length six and are disjoint. For example the possible shorter
periods 1,2,3 are ruled out by the socles just computed and
reflection, and the only simples in the first orbit are s₁
and s₄, since its first and second syzygies have length three.
Write a,b for these two orbits. On any orbit i represented by
Xᵢ put

    hᵢ = ∑_{t=0}⁵ (dimₖ Hom(s₁,τᵗ Xᵢ), dimₖ Hom(s₂,τᵗ Xᵢ)),

using stable Hom throughout. For these tests stable and ordinary
Hom agree because maps from a simple through projectives to
nonprojective indecomposables vanish. The socles give

    hₐ=(2,1),                h_b=(1,3).                           (2)

Let aᵢⱼ be the total multiplicity from orbit j in the middle
of the stable almost split triangle ending at Xᵢ. These numbers
are independent of the representative. Their support is
symmetric by the translation property. If nᵢ is the orbit
length and dᵢ is the k-dimension of the residue division algebra
of Xᵢ, then

    nᵢ aᵢⱼ dⱼ = nⱼ aⱼᵢ dᵢ.                                     (3)

Indeed the left side counts the k-dimensions of the spaces
of irreducibles into orbit i from orbit j. For each middle
summand, the multiplicity counts irreducibles over the
residue division algebra of that summand, both for the right
almost split map and for the left one. The corresponding
irreducibles out of the translates therefore give the right
side, equivalently by counting outgoing multiplicities over
all vertices of orbit i for those same meshes.

Applying Hom from either simple to the translated triangles
gives

    2hᵢ − ∑ⱼ aᵢⱼ hⱼ = 2(δ_{ia},δ_{ib}).                           (4)

In detail, with a fixed indecomposable test M the defects at
the two ends of the three-term Hom sequence for a triangle
ending at X are each dimₖ End(M)/rad when M is respectively
Ω_S X or X, and zero otherwise. This follows from the right
almost split property and its shift. Sum over all six translates
and use the periods of the tests. Every hᵢ has a nonzero
coordinate by the socle and reflection. Each orbit is connected
to a or b, since nonzero stable maps between indecomposables
are sums of paths in irreducibles and identities: the category
is of finite type so the radical is nilpotent. Also a and b
are connected by (2). Thus both coordinates of every hᵢ are
positive by (4).

These equations determine the orbit graph. From a the
neighbor vectors with multiplicity must sum to (2,2). Two
copies of (1,1), even from distinct vertices, are impossible:
at such a neighbor the returning contribution (2,1) leaves
a vector (0,1), impossible by positivity. Hence the next
vector is (2,2). At any successive vertex with vector (2,j)
and predecessor (2,j−1), j≥2, the return multiplicity must
be one since two copies leave (0,2). The remaining sum is
(2,j+1), so the chain continues or there are two contributions
with first coordinate one. Any such neighbor can have only
the present vertex as neighbor, with multiplicity one, by its
own first-coordinate equation. Its second coordinate must then
be j/2, except for b where it must be j/2+1. Thus precisely
one contribution must be from b, and by (2) we have j=4.
Since the chain cannot continue indefinitely this gives D₆:

    a — c — d — e — b
                |
                f

with e the trivalent vertex and all edge multiplicities one.
Here the vertical edge is e—f. By (3), nᵢ/dᵢ is constant
and equals six. As nᵢ≤6, all orbit lengths are six and all
residue division algebras are k.

## Homogeneous relations

Choose a bipartite orientation of D₆ and lift one copy of it
to the translation quiver: fix a first vertex, then choose the
adjacent vertices along the desired arrows. The lift exists
since the graph is a tree and both incident multiplicities are
one. All arrows are translates of these or their companions
τY→X for X→Y in this lift. Give the chosen sources height 0
and sinks height 1, and translation by τ height change −2
modulo 12. Thus the height increases by one on every arrow
and distinguishes all six vertices in any orbit.

Write D for the ordinary adjacency matrix of D₆. Use matrices

    H₀=1,     H₁=D,       Hₘ=D Hₘ₋₁−Hₘ₋₂   for m≥2.

Through index eight all are entrywise nonnegative, H₈=1 and
H₉=0. For direct verification the rows in order a,c,d,e,b,f
for indices two through four are

    2    001000 010100 101011 010200 001001 001010
    3    000100 001011 010200 102011 010100 010100
    4    000011 000200 002011 020200 101010 101001

and H₈₋ₘ=Hₘ for 0≤m≤4 by the recurrence. In particular

    (2−D) ∑_{m=0}⁸ Hₘ = 2.

Fix a starting vertex M in orbit j. Let rₘ be the column of
dimensions of radical layer m of stable Hom from M, summed
over the target vertices in each orbit. Then

    r₀ = eⱼ,    r₁ = D eⱼ,    rₘ ≥ D rₘ₋₁ − rₘ₋₂     (2≤m≤9).    (5)

For the inequality take the actual almost split triangle

    τX → E → X → Ω_S⁻¹ τX.

Composition with the second map induces a surjection from
layer m−1 of Hom(M,E) to layer m of Hom(M,X): the components
give bases of the irreducibles ending at X and generate the
radical, also on all powers by composition. For a relation
in this layer adjust its representatives by radical power m
so that the composite to X is exactly zero, using the same
surjection on powers. The adjusted relation comes from a map
M→τX. If the height of X differs from that of M by m modulo
12, every such map lies in radical power m−2 because all paths
have the required height change. Otherwise the layer of
Hom(M,E) in question is zero. Hence the kernel is spanned
by the preceding triangle map applied to layer m−2 at τX.
This gives (5), including the description of its relations.

Through index eight we get rₘ≥Hₘ eⱼ. Indeed with
uₘ=rₘ−D rₘ₋₁+rₘ₋₂ the difference is
∑_{t=2}^m Hₘ₋ₜ uₜ, entrywise nonnegative. On the other hand
summing over all radical layers gives precisely

    ∑_{m≥0} rₘ = 2(2−D)⁻¹ eⱼ.

This follows from the proof of (4) with test M, since now
every orbit has length six and all division algebras are k.
Thus equality holds through index eight and all higher layers
vanish. In particular the ninth radical power is zero.

Choose representatives of all irreducible arrows. Each arrow
space between its two vertices is exactly one-dimensional as
a Hom space, by height and the radical bound. The stable
category on these vertices is presented by the quiver and
the mesh relations, with a nonzero scalar on every length-two
term of each mesh. Indeed the actual triangle maps have their
components scalar multiples of our representatives, so those
relations hold. Conversely the kernel description in (5)
proves by induction on m≤9 that every homogeneous relation
is generated by the meshes: remove the relations at the last
vertex, multiplied by paths to the translate, then use the
relations of the shorter prefixes. Here the radical layers
are the actual Hom spaces at their prescribed heights, again
by height and the radical bound. All paths of length nine
are therefore killed by these relations, which covers longer
paths too. Different lengths below nine never have common
endpoints. This proves the presentation.

## The invariant generator

The subquiver of the chosen orientation and all its translates
is the disjoint union of six Dynkin quivers. Let H be its path
algebra, taking opposites if needed for the endomorphism ring
convention. Every mesh relation contains exactly one arrow
outside this subquiver in each term. Hence C is the tensor
algebra over H of the H-bimodule of paths with exactly one
such arrow modulo the bimodule of mesh relations. Moreover
σ preserves H: it acts on the vertices by τ by (1), and
takes arrows to scalar multiples of the translated arrows by
the one-dimensional Hom spaces. For this description choose
the isomorphism used in defining σ summand by summand.

Now H has finite representation type over every field by
Dynkin finite type. One can also pass to an algebraic closure:
distinct indecomposables cannot acquire a common summand
there, since finite sums of composites through one of them
lie in the nilpotent endomorphism radical of the other, and
the Hom spaces extend by scalars. Induce its additive
generator to C. By
[the tensor algebra argument](2027-01-01-052248-a-square-zero-variable-with-two-other-powers-one-at-most-five.md#a-tensor-algebra-observation)
this is a generator V of endomorphism global dimension at
most three. Its additive closure is invariant under σ because
σ preserves both algebras and twisting commutes with induction.
This proves the remaining hypothesis and the formula.
