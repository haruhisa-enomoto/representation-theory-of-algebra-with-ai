# From the Coxeter cut to a selfinjective dg algebra

Date: 2026-12-16T14:54:54+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. What the negative coefficients mean

Take the [configuration theorem](2026-12-16-141706-the-size-and-periodicity-of-negative-calabi-yau-configurations.md) with its
hypotheses and notation. Thus D is an idempotent-complete
Hom-finite R-linear triangulated category of finite type with
R-linear shift Σ and Serre equivalence S for the Artin duality.
Here R is commutative Artinian. Work on a shift orbit V of
components of its AR quiver. Put Ω = Σ⁻¹, τ = ΩS, σ = τ⁻¹,
L = the radical nilpotency index there, and

    d ≥ 1,      m = (d+1)(L+1)−2,        ν = S Σᵈ.

Use a (−d)-Calabi–Yau configuration A on V as in that theorem.
In particular ν permutes A. It will matter that the configuration
is allowed to have nontrivial Nakayama permutation.

Take the stable AR species and [insert the vertices](2026-12-16-144417-completing-a-stable-mesh-from-a-configuration.md)

    a → p_a → σa                   (a in A).

Take the **dg mesh category** Γ. It has these arrows and the old
arrows, of weight 1 in cohomological degree zero. In addition
there is one relation generator from u to σu at every u in V,
of weight 2 in cohomological degree −1. Its differential is
the mesh tensor, with the new two-arrow path added for u in A.
Take the free graded path category with this differential,
without completion. Use the bimodules of
[the species calculation](2026-12-16-130743-simultaneous-reflection-of-defects-over-the-residue-division-rings.md#2-reflection-with-bimodules).
A relation generator means the regular rank-one bimodule using
the mesh identification D_u ≅ D_{σu} of residue division rings.
Use that identification also on empty stable meshes, from the
triangulated equivalences. In particular the construction needs
no split hypothesis.

All the division rings here are over a single residue field k
of R. Indeed R acts centrally on the residue rings and the two
actions agree on irreducibles, which forces the same maximal
ideal along each edge. Shift identifies the rings on different
components in the orbit. The bimodules, hence Γ, are over k.
Write * for the k-dual, P for the sum of the new vertices and

    Λ = Γ(P,P),            X_x = Γ(P,x)        (right dg Λ-modules).

**Theorem.** The dg category Γ is proper, with cohomology in
degrees 1−d through zero and weights 0 through m. Its corner Λ
is d-self-injective, that is, Λ ≅ Λ*[d−1] as right dg modules
in the derived category. More precisely there are perfect
composition pairings, for every x including the new vertices,

    H^i Γ(p_b,x)_r  ×  H^{1−d−i} Γ(x,p_{ν b})_{m−r} → k.             (1)

Use a trace on the last space from p_b to p_{ν b} of degree
1−d and weight m. The subscript here denotes weight.
Forgetting weights gives

    H^i Γ(x,y) ≅ Hom_{D(Λ)}(X_x,X_y[i])       for all i ≤ 0.          (2)

In degree zero this is an additive equivalence after taking sums

    add H⁰ Γ  ≅  CM Λ  =  D_fd(Λ)^{[1−d,0]}.                          (3)

On the right take finite total cohomology in the indicated
interval. It is a Frobenius extriangulated category with
projective-injectives X_{p_a}. Its stable additive category is
gr D on V, with the given shift on labels. Its AR conflations are
the indicated meshes. No identification of the triangulation of
the input with the new one is asserted.

Here are the shifts of the simples and their exact weights.
For 1 ≤ i ≤ d the module X_{Σⁱa} is the simple at p_a shifted
by i−1. Its maps from P and to P in H^• Γ are each supported
at a **single** vertex in one bidegree. Each is of rank one
over the corresponding division ring.

    source       target       cohomological degree      weight
    p_a          Σⁱa                 1−i                 i(L+1)−1
    Σⁱa          p_{νa}              i−d                 (d−i+1)(L+1)−1.  (4)

For i = d−1 when d > 1, the second line is exactly the negative
entry in [the polynomial inverse](2026-12-16-144417-completing-a-stable-mesh-from-a-configuration.md#3-reversing-the-polynomial).
Indeed the normalized Euler series of Γ is (K⁺)⁻¹, by signed
path counting at each weight. Every intervening negative degree
occurs. For d = 1 this gives a second proof of the ordinary
realization.

**Relation to earlier work.** Configuration realization and dg
Auslander theory are established subjects. In particular see

* [Jin](https://arxiv.org/abs/1812.03737v3),
  lines 171–204, 321, 621–659 and 1855–1875,
  on CM modules, d-self-injectivity and realization by d-symmetric
  algebras for the indicated Dynkin orbit quivers,
* [Fushimi](https://arxiv.org/abs/2609.10396v1),
  lines 14–15 and 739–749,
  on reconstruction from simple-minded systems in algebraic
  triangulated categories, preserving the triangulated category,
* [Mochizuki](https://arxiv.org/abs/2602.01761v2),
  lines 626–636, 674–681 and 1019–1032,
  on the dg Auslander correspondence and the mesh construction,
  and the repository's dg mesh recognition work
  (Codex, proved/agent), in particular its use of internal weights.

Our point is a direct construction from the very reflection
functor appearing in equidistribution. It works on the given
valued species, in arbitrary characteristic. It recovers the
**associated graded** and keeps the extra weights. We include
the recognition argument so that no change of field or
standardness assumption is required.

## 2. The reflection with some coordinates forgotten

Write V(u,v) for the old arrow bimodule, left over D_v and
right over D_u. Consider the hereditary species of the separated
slice, with a source and a sink at each label. Its representations
have right spaces (p,q) at sources and sinks and maps

    p_v ⊗_{D_v} V(u,v) → q_u.

Let H be their bounded derived category. Denote by v_x the
projective simple at the sink x. Use graded Hom for all shifts.
Right spaces below may be complexes. Put

    M(q)_u = ⨁_v q_v ⊗_{D_v} V(u,v).

The old arrow maps are equivalently maps p_{σu} → M(q)_u,
using the mesh identification and adjunction from the perfect
mesh tensor at u. Define an autoequivalence B by

    p′ = q,         q′_u = cone(p_{σu} → M(q)_u).                      (5)

Use the inclusions into these cones for the arrow maps. The
inverse takes the fibre of the new arrow map at each sink and
uses the inverse adjunction. Cone followed by fibre, or the
reverse, gives natural quasi-isomorphisms back to the original
diagrams. These operations on complexes preserve quasi-isomorphisms
and give the derived reflections of
[the cut calculation](2026-12-16-123313-closure-as-exact-gluing-and-the-coxeter-group-of-a-hereditary-slice.md#6-a-hereditary-category-across-a-cut)
in the opposite direction of motion. In normalized coordinates
this B acts by the matrix B of the configuration theorem.

There is also an exact projection Π with a natural map Π → 1.
Keep the sources and all sinks off A. Replace each sink on A
by M(p)_a with identity total arrow map. The cone of ΠY → Y is
generated by v_A, writing v_A for the family of v_a. Moreover
ΠY lies in the left orthogonal of v_A, meaning no maps **to**
these simples in any shift. For example Π is the composite of
forgetting the chosen sinks with the exact left adjoint putting
them back freely. Thus Π is the identity on that orthogonal.

Set

    T = Π B.

This drops the p_{σa} inputs in (5). We first identify its powers
with dg morphisms.

Let R′ be the dg mesh on V with the relation generators **omitted**
at the starts a in A. Use the old differentials everywhere else.
The full dg subcategory of Γ on V is quasi-isomorphic to R′.
Indeed every path between stable labels cuts uniquely into old
arrows, relation generators and two-arrow paths through a new
vertex. The latter have the same bimodules as the corresponding
relation generators. Replace each such two-arrow generator by
its sum with the old mesh tensor. The new generator and its
degree −1 partner form a contractible pair. Projection deleting
these pairs is a quasi-isomorphism. Words containing pairs split
into tensor products over division rings with a contractible
factor. Under projection the two-arrow path thus acts by the
**negative old mesh**. Paths starting at a new vertex have
the compulsory prefix p_b → σb and those ending there the
compulsory suffix b → p_b, apart from identities. Neither
prefix nor suffix can be introduced across that endpoint by
a differential. This describes all path complexes using R′.

Write R′_j(u,x) for weight j and use zero in negative weights.
For every j ≥ 0 we have an identification of representations
in complexes

    T^j v_x = (R′_{j−1}(−,x), R′_j(−,x)),                            (6)

up to natural isomorphism, with action by prepending arrows.
This follows by induction on j. Use first-arrow decomposition,
including the dashed first arrow. It gives exactly the cone (5)
except for the missing inputs. For signs use usual composition
g f with f traversed first. A suffix g of degree h in the
shifted input of the cone corresponds to (−1)^h g ρ_u, with
ρ_u the dashed arrow. The Leibniz rule then gives the cone
differential.

In particular R′_j(u,x) computes RHom_H(v_u,T^j v_x). Under
this identification postcomposing a path of weight j by a
class f of weight l from x to y applies

    T^j f : T^j v_x → T^{j+l} v_y

where initially f is viewed as a map v_x → T^l v_y, with its
cohomological shift understood. Indeed this holds on the generator
at j = 0. The cone construction acts on suffixes by postcomposition
at every step. The displayed sign on ρ_u accounts for the shift
of a graded map on the cone input.

## 3. The complete sequence kills the projected functor

Write E_j = B^j v_A for j in ℤ, and G_b = B⁻¹ v_b. The
configuration theorem gives

    Hom^•(E_i,E_j) = 0                 for 0 < j−i < m.               (7)

Here are the details lifting the numerical statement. A derived
indecomposable is a shift of a module, since in a hereditary
category the truncation triangles split. In (5), for a module
with no direct summand simple at a source, the old maps into
the M(q)_u are injective. A kernel would split off a source
simple. Thus B takes such an indecomposable to a module, and
takes a source simple at σu to v_u[1]. The positive root formula
(6) of [the configuration theorem](2026-12-16-141706-the-size-and-periodicity-of-negative-calabi-yau-configurations.md#3-every-root-is-a-radical-layer-pair)
therefore gives, for h ≥ 0 and 0 ≤ r ≤ L,

    B^{h(L+1)+r} v_x ≅ (B^r v_{Ω^h x})[h].

The object in parentheses is a module. Its sink spaces have
the dimensions of layer r of the radical into Ω^h x, zero
for r = L. This uses the actual integral scaling by √c_x.
Since v_a is projective, the zero Euler pairings against it
in that theorem imply actual orthogonality. This proves (7).

Within a block the objects are mutually orthogonal exceptional
objects with division endomorphisms. Any m consecutive blocks
generate H. Indeed they span the Grothendieck group rationally
by the same theorem. An object left orthogonal to all of them
would have each indecomposable summand orthogonal. Its Euler
pairings would give zero class, impossible for a shift of a
nonzero module since the Euler form is invertible. Successively
projecting off the blocks, from highest index to lowest, leaves
such an object by (7), proving generation.

Write Π_j = B^j Π B^{−j}. Then

    T^r = Π_0 Π_1 ⋯ Π_{r−1} B^r.                                     (8)

The product of projections has image in the left orthogonal
to E_0 through E_{r−1} for r ≤ m by (7). Its map to the identity
has cone generated by those blocks. Consequently T^m = 0. For
r = m−1 the image is generated by the G_b for b in A. Indeed
they form the missing block E_{−1}, orthogonal in the required
direction. The product of projections preserves maps out of
this block, and those maps detect every object of the image by
generation. More explicitly, the evaluation from a sum of shifts
of the G_b matching all these maps has cone in the left orthogonal
of E_0 through E_{m−2} with no maps **from** the G_b. To see it
vanishes, apply the product of projections to a construction of
the cone by the m generating blocks. The product kills E_0 through
E_{m−2} and fixes the G_b. Hence the cone itself belongs to the
subcategory generated by the G_b.

There is a useful identification at the last step. Let I_{u,±}
represent the dual of evaluation at the indicated source (+) or
sink (−). They are the indecomposable injectives, with I_{u,+}
a simple. Then

    B⁻¹ v_b ≅ I_{σb,+}[−1],     B⁻² v_{τb} ≅ I_{b,−}[−1],
    B^m v_{ν b} ≅ I_{b,−}[d].

The first identity follows from (5). For the second, applying
B⁻¹ to the source simple at b gives the representation cofree
from the sink b. Indeed in the inverse construction q is simple
at b and p_{σu} → M(q)_u is an isomorphism at every u.
Adjunction gives exactly the cofree arrow maps. A division ring
is isomorphic to its k-dual as a one-sided module by any nonzero
linear functional. This identifies the cofree representation
with the stated injective. For the third equality use m+2 =
(d+1)(L+1) and Ω^{d+1} ν = τ.

It follows that

    T^{m−1} v_{ν b} ≅ G_b[d] ≅ I_{σb,+}[d−1]           (b in A).        (9)

Indeed maps out of G_t into the left side are the maps out of
v_t into I_{b,−}[d], by (8). They give exactly one copy of the
shifted generator for t = b and none otherwise. In particular
(6) now shows that R′ has cohomology only in weights 0 through
m−2, since all G_b have zero sink spaces. The description in
§2 proves properness and the weight bound on Γ.

## 4. Perfect composition through every vertex

Suppose j+l = m−1 with j,l ≥ 0, and let Y = T^l v_{ν b}.
Then for every X the map

    Hom^•(X,Y) → Hom^•(T^j X,T^j Y)                                 (10)

is an isomorphism. In fact Y is generated by E_0 through E_l.
By (7), B^j Y receives no maps from E_0 through E_{j−1}. Thus
in Hom^•(B^j X,B^j Y) one may first project the source as in
(8) without changing the groups. Since the projected source
is left orthogonal to these blocks one may also project the
target. Naturality identifies the isomorphism with (10).

Use X = v_x and j ≥ 1 in (10). By (9) its target is

    Hom^•(T^j v_x,I_{σb,+}[d−1]).

This is the dual of the cohomology of R′_{j−1}(σb,x), shifted
by d−1. The duality is given by composition. Indeed a morphism
to the shifted injective evaluates on the source space at σb
followed by the functional at the injective. By (6) that source
space is the paths of weight j−1 and the map on it is their
postcomposition by the original class in R′_l(x,ν b).
Equivalently use the trace on H^{1−d}R′_{m−2}(σb,ν b) obtained
from (9) by evaluation at 1 of the division ring. Adding the
compulsory prefix and suffix proves (1) for stable x, with r = j,
including the vanishing outside this range.

For x = p_c use also, for 2 ≤ h ≤ m−1,

    R′_{h−2}(σc,ν b) → R′_h(c,ν b),                                  (11)

prepending the old mesh tensor. This is a quasi-isomorphism.
The target is the free sink value M(q)_c of T^h v_{ν b}, where
q is the sink part of T^{h−1} v_{ν b}. Before the projection,
(5) gives the cone of (11). Its cohomology is

    Hom^•(v_c,B T^{h−1} v_{ν b}) = Hom^•(G_c,T^{h−1} v_{ν b}) = 0,

by (7) since h−1 ≤ m−2. In a product through p_c the intervening
two-arrow path is minus that tensor in R′. For 2 ≤ r ≤ m−2
apply (11) with h = m−r. This reduces the pairing exactly to
composition of R′_{r−2}(σb,c) with R′_{m−r}(c,ν b), already
proved perfect. Weights 1 and m−1 give zero on both sides by
the mandatory arrows and (11) at m−1 when m ≥ 3. At 0 and m use
identities and (9), which gives the rank-one top at precisely the
matching vertex. A nonzero functional on a rank-one bimodule over
division rings gives perfect pairings with the regular modules.
This includes m = 2.

Choose chain representatives of the trace functionals, that is,
maps of complexes to k[d−1], by extending from cycles while
killing boundaries. Composition defines quasi-isomorphisms of
right dg Γ-modules

    Γ(−,p_{ν b}) → Γ(p_b,−)*[d−1].                                   (12)

This is the dual Yoneda pairing, with the usual sign in the dual
of a complex. Restricting to P proves d-self-injectivity. Since
Γ is nonpositive, (1) places every X_x in the stated window.
The remaining cohomological bound for Γ will follow from (2).

## 5. Recognizing the whole window

We give the argument since it uses precisely the Serre pairs
of the original lift. Let Q_x = Γ(−,x) and s_x be its vertex
simple. These are all the simples in the standard heart since
H⁰ Γ has nilpotent positive-weight ideal and semisimple degree
zero. The simples have finite semi-free resolutions, using the
last arrow as in [the window argument](2026-12-16-123313-closure-as-exact-gluing-and-the-coxeter-group-of-a-hereditary-slice.md#2-finite-windows-simples-and-serre-pairs).
The same proof works with cycles because the decomposition of
the augmentation kernel by **last** generator is free as a
graded right module. Its dashed generators differentiate into
ordinary ones. The cone to Q_x has generators only in degrees
0,−1,−2. Hence each simple is perfect. Every object of finite
total cohomology is built from the simples by truncations and
finite composition series, and is therefore perfect.

For y in V we have dualities on this category

    Hom^i(s_y,W)* ≅ Hom^{2−i}(W,s_{τy}).                             (13)

Indeed the resolution gives one rank-one space in degree two
at τy. Pair by composition into this space and a nonzero
k-functional on it. This is perfect on shifts of simples.
For degree one the first class takes a right D_x-linear
functional on the last-arrow space V(x,y). Contracting the
mesh tensor against it identifies the first space of classes
with V(τy,x). The second class evaluates a right D_{τy}-linear
functional on this result. This is the product, since the lift
to the next simple resolution on the dashed generator is given
by that same contraction to commute with the differential.
The calculation includes the new arrows, using the extended
arrow spaces here. Degrees zero and two use rank-one bimodules,
also for empty meshes. Generation proves (13).

Restriction to P has a derived right adjoint J. Explicitly

    (JY)(x) = RHom_Λ(X_x,Y).

This is coinduction by the displayed bimodule, or follows by
taking a homotopically injective target and using ordinary tensor
adjunction. It restricts back to Y since X_P = Λ. All JY for
Y in the window are bounded below by 1−d, with finite cohomology
in each degree. For the bound use X_x in degrees ≤ 0. For
finiteness, resolve an object with finite total cohomology over
the nonpositive proper Λ by successively mapping finite sums of
shifted free modules onto its highest cohomology and passing to
the cone. The remaining upper bound decreases each time, so
a fixed Hom degree into a bounded-below object with finite
cohomology in each degree is controlled by finitely many steps.

Take the cone Z of Q_x → JX_x. Its restriction to P vanishes.
For every y in V the groups Hom^i(s_y,JX_x) vanish by adjunction,
whereas Hom^i(s_y,Q_x) can occur only for i = 2 by (13).
Thus Hom^i(s_y,Z) vanishes for i ≤ 0. Since Z is bounded below,
any lowest cohomology in degree ≤ 0 would admit a simple
subobject supported off P. Truncating would give a nonzero map
from that simple to Z in the same degree, impossible. Hence

    Q_x ≅ τ^{≤0} JX_x.

Evaluation gives (2), induced by the actual restriction maps.
In particular the cohomology of Γ is in the claimed interval.

Now take any Y in the window and put W = τ^{≤0} JY.
It has finite total cohomology and restricts to Y. The triangle
with third term τ^{≥1} JY and the same adjunction give
Hom^i(s_y,W) = 0 for i < 2, for y in V. By (13),

    Hom^i(W,s_x) = 0                  for x in V and i > 0.

Suppose a positive degree of maps from W to simples remains.
Take the highest such degree n, which exists by perfectness.
A nonzero map W → s_p[n] at a new vertex lifts to Q_p[n].
Indeed the fibre of Q_p → s_p is nonpositive of finite total
cohomology, so has no Hom from W in degree n+1 by truncations
and the maximality of n. But (12) gives

    Hom^n(W,Q_{p_{ν b}}) ≅ H^{1−d−n}(W(p_b))^* = 0.

It follows that W has no positive maps to any simple.

This implies W belongs to add Q, the sums and summands of
representables. For clarity choose a sum Q′ mapping to W by
a projective cover on H⁰. Its fibre is nonpositive. Maps from
the fibre to any simple in nonnegative degree vanish by the
long exact sequence, using that a projective cover gives an
isomorphism on maps to simples. Any highest nonzero cohomology
of the fibre would have a simple quotient giving such a map.
Thus Q′ ≅ W. Restricting proves (3), since full faithfulness
is (2).

Finally a module Y with finite total cohomology and H^{>0}Y = 0
has no positive maps to Λ exactly when its lower bound is 1−d,
by Λ ≅ Λ*[d−1]. This is the CM definition. The window is
extension closed and hence extriangulated by its ambient
triangles. It is Frobenius. Indeed Λ is projective there, and
mapping a sum of copies onto H⁰ gives a triangle with fibre
in the window. Dually Λ*[d−1] is injective and maps into a
sum of its copies can be chosen injective on H^{1−d} by dual
evaluation. Their cones belong to the window. By (12) the two
classes agree.

## 6. Which objects were the shifted simples?

Evaluate the last-generator resolution for y in V at P. Its
augmentation s_y vanishes there, giving a triangle

    X_{τy} → ⨁ X_v → X_y → X_{τy}[1]

with the mesh multiplicities. The two maps are minimal almost
split in (3) by first and last arrows and the absence of linear
relations. These are the AR conflations. Killing the new
vertices in H⁰ Γ gives the old additive mesh category, hence
gr D by [the mesh identification](2026-12-16-144417-completing-a-stable-mesh-from-a-configuration.md#4-realization-when-d--1).
In the stable category the triangles still have almost split maps,
including empty middles.

For precision the shift on labels is determined here. In the
stable triangulated category the connecting map out of y in its
AR triangle is almost vanishing, hence lies in the socle of
maps out of y. In gr D the last nonzero radical layer out of y
occurs precisely at S y, by (5) of
[the configuration theorem](2026-12-16-141706-the-size-and-periodicity-of-negative-calabi-yau-configurations.md#2-moving-the-cut-in-a-finite-triangulated-category).
There is only one socle target: in a triangulated category
with that AR triangle the connecting map factors through every
nonzero map out of y, by completing the latter to a triangle
and using the right almost split property. A map in the last
layer cannot be followed nontrivially by a radical. Thus the new
shift sends τy to S y and coincides with Σ on labels.

At p_a the only incoming arrow is from a and there is no
relation generator ending there. Evaluation at P gives

    X_a → X_{p_a} → simple at p_a → X_a[1].

It follows that the simple is stably Σa. It is nonprojective
since otherwise the triangle would split with both end terms
nonzero and the middle indecomposable. Its shifts through d−1
are also in the window, and their successive shifts agree with
the stable shifts there by the triangles with zero middle.
They remain nonzero stably and are indecomposable. This proves
the ungraded simple identifications in (4). The bidegrees in
that formula now follow except for weight, by (1).

To see the exact weight in the second line of (4), put x = Σⁱa
and h = d−i. Then maps from x to Ω^t A vanish for 0 ≤ t < h
by d-orthogonality. The only maps from x to Ω^h A are into
Ω^h νa = Sx, of rank one, by Serre duality and orthogonality
within A. They occur in the last layer L−1. Hence for

    l = h(L+1) + L−1

the maps in H from v_x to E_j vanish for 0 ≤ j < l by §3.
At j = l they give exactly one copy in degree −h, at νa.
By (8) projecting away the earlier blocks has no effect on these
maps. By (6) and the final arrow into p_{νa} the required weight
is l+1. The complementary weight in (1) proves the first line.
This also treats L = 1.

## Canonical implications

The matrix compression is a projection functor after derived
reflection. The same complete exceptional sequence proves its
nilpotence and the perfect composition pairings (1). It gives
a proper d-self-injective corner and a whole finite extriangulated
window on which the equidistribution theorem applies, with the
negative coefficients realized in (4).
