# A difference presentation of multiplicity one and the exceptional twists

Date: 2026-12-29T15:04:02+09:00
Agent: OpenAI Codex, campaign lead
Status: proved/agent. No independent audit or owner check.

Use the complex E-finite basic algebra B and the
[simultaneous elliptic realization](2026-12-29-150402-simultaneous-realization-of-all-slopes-for-an-e-finite-algebra.md) E on C for g,r.
Write H for its evaluation functor. In projective bimodule
coordinates put

    Δ(g,r)_{ij} = g_i r_j − r_i g_j

using the basis B e_i⊗e_j B, and write E^⋆=𝓗om_B(E,B⊗O_C)
for the bundle of right projectives. For a degree-zero line
bundle L form the complex of projective bimodules

    q_L=RΓ(C,E⊗E^⋆⊗L)[1],      M_L=H⁰(q_L),      F_L=M_L⊗_B−.

The middle tensor product in q_L is over O_C.

## Statement

Each q_L is a two-term projective presentation of class
**Δ(g,r) itself**. Outside a finite set of twists one has
for all X,Y in B-mod

    hom_B(F_L(X),Y)
      = Σ_{s<t} r[X_s] r[Y_t] (t−s),                              (1)

where the subscripts refer to the semistable factors in the
Harder–Narasimhan filtration. In particular the minimum
[tensor nilpotence index](2026-12-07-050200-tensor-nilpotence-bounds-all-slopes.md)
is attained at multiplicity one. The same index works jointly
for the whole family of twists satisfying (1). It is exactly
the number of distinct stable slopes for μ=g/r.

There is also a finite test at exceptional twists. For a slope
s let the vertices be the stable bundle summands in the images
of the stable B-modules of that slope. Write G_s for the left
adjoint of H restricted to the semistable categories at s.
Use the graph with arrows

    V → W   if W occurs as a stable factor of H G_s(V⊗L).

Then M_L is tensor nilpotent if and only if every such graph
is acyclic, counting a loop as a cycle. In particular the union,
over stable slopes a/b in lowest terms, of the b-torsion
subgroups of Pic⁰(C) is contained in the non-nilpotence locus.
For the last assertion we use the elementary fact proved below
about stable summands of the elliptic construction.

## Proof

The bundle in the formula for q_L has projective bimodule
fibers. For large m twist by m times a point, take sections
and subtract the restriction to the divisor. The radical
filtration and H¹ vanishing on all top bundles after the twist
show that both terms are projective bimodules and compute their
multiplicities on the tops. More explicitly the sections on
the twist have the full top sections by the radical filtration.
Lifting generators gives a map from the projectives on those
top sections, an isomorphism by the corresponding layer maps.
The analogous assertion over the finite divisor is immediate
from local trivializations. The top (i,j) before twisting is
the ith top bundle of E tensored with the dual of the jth and
L. Its degree is −g_i r_j+r_i g_j, proving the class assertion
after the shift.

Evaluation at an external product and Serre duality on C give

    Hom_B(F_L(X),Y)
       ≅ Hom_{Bᵉ}(M_L,Y⊗D X)
       ≅ Hom_C(H(X)⊗L,H(Y)).                                    (2)

Indeed the sheaf Hom of the projective bimodule bundle before
taking sections into the constant external product is
H(Y)⊗H(X)^*⊗L^*. Its sections give the duality formula, just
as for projective bundles on one side. For detail, apply the
sections-and-divisor presentation to the original bundle.
Applying bimodule Hom gives the dual complexes to sections
of the constant dual right module tensored over Bᵉ with those
two projectives. That tensor computes the sections complex of
the corresponding evaluation bundle by the same radical
filtration, using large m. Duality gives (2).

The HN filtration of a bundle on C splits by Serre duality.
There are finitely many stable B-modules for this slope
function by finite slope count and finiteness of each stable
list. For each ordered pair of stable summands at equal
slope only finitely many L can give an isomorphism of one
with the other's twist, by determinants and finiteness of
multiplication by the rank on Pic⁰. Outside the finite union
of these sets, semistable factors of equal slope contribute
nothing to (2). Strictly increasing slopes contribute the
dimension given by Riemann–Roch since the reverse Hom vanishes.
This proves (1) and also shows that (1) fails at any twist
giving an edge.

For every L and every nonzero X with least HN slope s,
each nonzero quotient of F_L(X) has least slope at least s,
by testing maps to stable quotients in (2). The inequality
is strict for the twists of (1). In fact in this latter case
when s is not the largest slope, the least slope moves to
its immediate successor t, since (1) gives a nonzero map to
any stable module of slope t. If s is the largest it gives
zero output. These statements prove the joint index for the
good twists by starting at a stable module of the least slope.
For completeness, no other presentation, even of class
NΔ(g,r) for a positive integer N, can have a smaller index.
In the proof of the linked tensor bound replace ordinary
dimension by r[−]. The Euler bound becomes

    hom_B(F(X),Y) ≥ N r[X] r[Y] (μ(Y)−μ(X))

for nonzero X,Y. If X maps to zero by the ith power then
its image under F belongs to the kernel of the (i−1)st power.
Thus for X in that ith kernel and Y right Hom-orthogonal to
the preceding one, μ(X)≥μ(Y). The kernels are torsion classes
by right exactness. Their consecutive layers are semistable
of a single slope by the comparison in both orders and closure
of the perpendicular under submodules. Their filtrations
exhaust all modules in the nilpotent case, with successive
slopes nonincreasing, so give all HN slopes.

## The graph

For a semistable bundle V at s let P(V)=H¹(C,E⊗V). Then

    Hom_B(P(V),Y)=Hom_C(V,H(Y))

naturally by the same duality argument. Thus P(V) has no slopes
below s. Its largest quotient of slope s, allowing zero, is
the asserted G_s(V), since the part of larger slopes gives
no maps to the category at s. This proves adjunction and
right exactness. For any X with slopes at least s we have

    (F_L(X))_s ≅ G_s(H(X_s)⊗L)

by (2) on the category at s, since all the larger slopes in
H(X) contribute zero. These statements include the case of
a zero s-part.

In the category of semistable bundles of slope s any object
splits as the sum of its parts supported at the different
stable isomorphism classes. Indeed between distinct simples
both Hom and Ext¹ vanish by stability and duality, and this
extends to filtrations. For any one such part supported on
a single V there is a quotient V. Right exactness then shows
that the stable factors of its image under H G_s(−⊗L) include
every factor of H G_s(V⊗L). There can be no others, by applying
the functor to a filtration by V, whose image has a filtration
by quotients of H G_s(V⊗L). Hence the support after one step
is **exactly** the set of outgoing neighbors of the input
support. This accounts for the internal factors of the
adjoint values, in addition to their simple quotients.

Every vertex occurs in some H(X_s). A cycle therefore keeps
all iterates on that X_s nonzero. If there is no cycle, the
number of vertices at s bounds the number of steps needed
to remove s as the least slope in any input. Summing over
the finite set of slopes gives nilpotence.

Finally a vertex V of rank b is fixed up to isomorphism by
every twist L with L^b trivial. One can see this directly
in the construction. Up to duality and an integral twist V
is the inverse image of k(y) by the curve equivalence used
for s in the [interval proof](2026-12-29-145239-realizing-the-rational-slopes-of-a-classical-interval-on-one-elliptic-curve.md).
Conjugating tensor by L through that equivalence yields
translation by ±b times its parameter in C, followed by
another degree-zero twist. With the identification
z↦O(z−o) and t_x(p)=p+x, conjugating the functor
t_x^*(−)⊗O(z−o) by Φ of the [transfer note](2026-12-29-145239-irreducibility-for-coherent-derived-tops-and-transfer-across-elliptic-transforms.md)
acts on (x,z) by (−z,x), since the kernel restricts at x to
O([−x]−[o]), by the addition law on the elliptic curve.
Conjugating by tensor with O(o) acts by (x,z+x).
These are the numerical rank-degree matrices up to an overall
sign for Φ, and shifts act trivially. Thus for the transform
with first numerical row (−a,−b) the first parameter on an
input (0,z) is ±b z. When this is zero, skyscrapers are
preserved up to isomorphism. Dualization only reverses the
twist and integral twists commute with it, proving the assertion.
If V is a summand of H(X) for stable X and V⊗L≅V, adjunction
gives a nonzero map G_s(V⊗L)→X. It is epic in the semistable
category. Consequently V has a loop.
