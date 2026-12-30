# The reversible roots detect the largest triangulated subcategory

Date: 2026-12-16T15:39:21+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. A first sign change

Let C be idempotent complete, Hom-finite as an additive category
over a commutative Artinian R, extriangulated and of finite type.
Write V = ind C, P and I for the projectives and injectives,
N = V ∖ P, τ : N → V ∖ I for AR translation and σ for its
inverse. As in [equidistribution](2026-12-16-105839-a-categorical-proof-by-passing-to-the-costable-category.md), put

    Q₀ = {x : C(P,x) = 0},          S₀ = {y : C(y,I) = 0}.

These are the objects forced by zero in the two problems. There
is an equivalence Ω : Q₀ → S₀ given by extriangles Ωx → 0 → x.
Use T for the subcategory on the **cycles** of this partial
permutation of V.

For x in N write v_x = (0,e_x) for the simple root at the sink
in the [separated slice](2026-12-16-132814-a-noncrossing-partition-recovers-a-category-of-defects.md). Use source coordinates
first. With K = 1 − zM + z²U in the symmetric normalization
and U e_x = e_{τx} on N, recall the [partial shift](2026-12-16-143638-the-grothendieck-group-along-the-integer-lift.md)

    B(p,q) = (q,Mq − Up).

The inputs are supported on N, extended by zero to V. A step is
allowed if the output is again supported on N. A vector is
reversible if arbitrarily many forward steps are allowed. By the
monodromy theorem the reversible space has positive definite
symmetrized Euler form and the shift there has finite order.

**Theorem.**

1. A label x is in Q₀ if and only if, starting at v_x, one can
   take steps up to and including the first change of sign. For a
   projective there is no such root. The return is

       B^{n_x} v_x = −v_{Ωx},         n_x = 1 + LL C(−,x),            (1)

   with the convention below if Ωx is projective. The positive
   roots before the change are the consecutive radical layers
   of C(−,x), including both ends.
2. T is the largest full summand-closed triangulated subcategory
   of C with the inherited extriangles. A sink simple v_x is
   reversible precisely for x in T. The positive real roots in
   the reversible space are, without repetitions,

       B^j v_x,             x in ind T,       0 ≤ j < n_x.            (2)

3. There is a partially defined derived reflection on the hereditary
   slice. Objects admitting arbitrarily many steps form a thick
   subcategory. Its intersection with the heart is a wide hereditary
   category of Dynkin type. Its indecomposable representations have
   precisely the root lines (2), one each. The functor on its derived
   category is an equivalence and (1) lifts to a shift by [1].

In part 1 permit the **last** step to land on a negative sink
simple of the larger diagram on V, including a projective.
All earlier steps must stay on N. This exception is indispensable
when the zero-middle extriangle starts at a projective. In part 2
and in the definition of reversibility there is no exception.

The theorem distinguishes the actual roots from the whole
reversible vector space. It does not presuppose that the space is
spanned by them. It includes the case of a triangulated C itself,
with no assumption of algebraicity or standardness.

## 2. The objects at zero

The [boundary test](2026-12-16-105839-a-categorical-proof-by-passing-to-the-costable-category.md#1-three-facts-about-the-boundary)
gives exactly the two vanishing conditions in §1. A zero-middle
extriangle y → 0 → x represents both functors

    C(y,−) ≅ E(x,−),                  C(−,x) ≅ E(−,y).

The isomorphisms are given by its extension class. In particular
its endpoints are unique up to isomorphism given either one, and
for two such extriangles a map on either end determines the
corresponding map on the other by equality of pushout and pullback.
This proves the equivalence Ω, including on indecomposables.

Being on a cycle is equivalent to admitting arbitrarily many
backward shifts Ω, by finiteness and injectivity of the partial
permutation. The subcategory T is extension closed. Here are details
of the rotation argument, without assuming an ambient triangulation.
For an extriangle a → b → c and b in Q₀, apply (ET4)ᵒᵖ to the
deflations 0 → b → c. It gives c in Q₀ and an extriangle

    Ωb → Ωc → a.

Now assume a,c in T. First b is in Q₀, by exactness on
projectives. Rotate as above three times, using in order b, Ωc
and Ωa as the middles. The second rotation gives Ω²c → Ωa → Ωb.
The third gives Ω²a → Ω²b → Ω²c, including existence of Ω²b.
Repeat to see b in T. The shift inverse to Ω on T represents
its extensions by the zero-middle extriangles. Thus T is
triangulated by [Nakaoka–Palu](https://arxiv.org/abs/1605.05607v4),
lines 547 and 2094–2133.
Conversely any such triangulated subcategory gives zero-middle
extriangles through all shifts, proving maximality.

## 3. What a zero-middle extriangle does to Hom layers

Let c_u be the length of the residue division ring D_u over R.
The entry M_{uv} is the length of Irr(u,v) divided by √(c_u c_v).
For indecomposable x in Q₀ write y = Ωx and

    h_j(u) = length_R (rad^j C(u,x)/rad^{j+1} C(u,x)) / √(c_u c_x),
    h(z) = Σ_j h_j z^j.

These vectors vanish at P. We prove

    K(z) h(z) = e_x + z^{n_x} e_y.                                   (3)

First use integral coordinates for the AR relations, with negative
actual middle multiplicities and unit endpoints. Temporarily use
layer multiplicities in place of h, dividing lengths by c_u.
The constant term of the product is e_x and **all its positive
degree coefficients are nonnegative**. This is the
[radical-layer inequality, §5](2026-12-15-233015-equidistribution-in-finite-exact-categories.md#5-failure-of-closure-gives-a-finite-column)
with no labels removed. The argument only uses meshes ending at
the successive tops, all nonprojective here, and their weak kernel
property. In particular it does not need good boundary sinks.
Explicitly the next top is the middle of the AR mesh on the present
top with a summand of the translate of the preceding top removed.
For zero middles the weak kernel argument is unchanged.

At z = 1 the product is exactly e_x + e_y. This is
[defect reduction, formula (6)](2026-12-16-110522-the-new-meshes-are-radical-layers-of-induced-defects.md#5-recovering-the-middle)
on y → 0 → x whose contravariant defect is C(−,x). Therefore in
positive degree there is only one coefficient, a unit at y. The
highest term of the product is z²U times the last layer, of
degree n_x. Consequently that last layer is one simple at σy.

For the normalization, an end v of an empty ambient mesh cannot
map nontrivially to x unless v = x. Indeed

    C(v,x) ≅ E(v,y) ≅ C(τv,y)

and every radical map out of τv factors through zero. Thus y = τv
and x = v in the nonvanishing case. When x itself ends an empty
mesh, (3) holds directly. Otherwise all contributing columns have
nonempty middle, with equal end residue lengths across each mesh.
Diagonal scaling now gives (3) with possibly a factor √(c_y/c_x)
on its last term. The shift preserves the Euler form
[b on two layers](2026-12-16-143638-the-grothendieck-group-along-the-integer-lift.md#2-the-two-arrows).
Up to the last step the successive pairs are

    B^j v_x = (h_{j−1},h_j)           for 0 ≤ j < n_x,                (4)

using h_{−1} = 0, by the recurrence. In particular the last
positive pair is supported at just one source. Its Euler square
is one, so its coefficient is one and the possible factor is one.
This proves (3) in all cases, with the stated extended last step.

## 4. Reflection as a partially defined functor

Use finite right spaces over the residue division rings and write
V(u,v) = Irr_C(u,v), a left D_v, right D_u bimodule. The hereditary
slice H has two copies of N, sources and sinks. A representation has
maps p_v ⊗_{D_v} V(u,v) → q_u. Work in bounded derived categories.
Write H̃ for the analogous category on two copies of V. Extension
by zero embeds the derived category of H fully faithfully, since
Hom and Ext¹ agree and the categories are hereditary.
Define a fully faithful functor

    B̃ : Dᵇ(H) → Dᵇ(H̃)

by putting missing spaces equal to zero, then setting

    M(q)_u = ⨁_v q_v ⊗_{D_v} V(u,v),
    p′ = q,                q′_u = cone(p_{σu} → M(q)_u).              (5)

An absent σ gives zero input. The arrow maps come from the cone
inclusions. The map in (5) is adjoint to the original arrows out
of the source σu by the [AR pairing](2026-12-16-130743-simultaneous-reflection-of-defects-over-the-residue-division-rings.md#2-reflection-with-bimodules).
Use complexes to take cones. This is the same formula as in the
[completely paired case](2026-12-16-145454-from-the-coxeter-cut-to-a-selfinjective-dg-algebra.md#2-the-reflection-with-some-coordinates-forgotten).

Indeed first allow all old sinks, keeping just N as sources.
Reflect at all sources and relabel them by τ. The new sinks are
the noninjectives. This is an equivalence with inverse given by
the fibres of the total incoming maps. The cone and fibre
identifications are natural on complexes up to quasi-isomorphism.
Finally put the injective sinks back freely, with their incoming
map the identity on the displayed sum. This is the exact fully
faithful left adjoint to forgetting them. These three operations
prove the assertion. For an empty mesh the source reflected there
is isolated, and one transports across the division-ring isomorphism
even if it does not respect R.

The partial equivalence B is defined on the thick subcategory where
B̃ lands back in Dᵇ(H). It takes indecomposables to indecomposables
and reflects isomorphisms. In particular an indecomposable stays
inside just when the vector step is allowed. Here use the class
with coordinates given by lengths divided by √c_u at the vertex,
and if necessary normalize by the square root of the R-length
of the endomorphism ring of the indecomposable. Nonempty rotations
preserve R. Isolated sources reflected across empty meshes give
the corresponding signed unit vectors. In this normalization the
action on indecomposables is exactly the extended formula in §1.
Vanishing of a coordinate on the class detects vanishing there
because an indecomposable in a hereditary derived category is a
shift of a module. In fact truncation triangles split by vanishing
of Ext in degrees at least two.

The formula also preserves real roots when a step is allowed.
Add the missing old sinks, reflect in all sources, permute the
vertices by rotation, and insert the remaining sinks by reflecting
at them after extending by zero. This is the same calculation on
the geometric root representations. The last operation has the
required plus sign because those coordinates are initially zero.
A root supported on a standard parabolic is a root there.
See [the root argument](2026-12-16-135807-all-radical-ideals-select-subwords-of-one-exceptional-sequence.md#3-reality-and-triangularity).
In particular (4) consists of positive real roots.

## 5. Why a first sign change forces an object at zero

Start from v_x and suppose the first negative step is at n,
allowing all vertices for its output only. In (5) the first
coordinate of the output is the preceding second coordinate.
Thus immediately before the change we have a positive vector
supported just on sources, necessarily a simple. The output is
a negative sink simple. On objects this is an actual shift by
[1]. All previous steps give ordinary modules. In fact in (5)
a nonzero second block at the input leaves a nonzero source space
in degree zero, which forces the whole indecomposable to be in
degree zero.

Here is why this tests the original category even if it has
further relations. Use all paths on the residue species modulo
the mesh relations **only**, and let R_j(u) be the length-j paths
from u to x in this quotient. Put R_{−1} = 0. Path composition gives
maps as in §4 on consecutive layers. We have

    R₀ = the space at x,
    R_{j+1}(u) = coker( R_{j−1}(σu) → M(R_j)_u ).                    (6)

Indeed after taking the first arrow off a path, the relations
further along are already imposed. The remaining relations are
those starting at u, and their map is exactly the adjoint in (5)
by the mesh tensor. For empty meshes the summand maps by zero.
This calculation only concerns degree zero cohomology and does
not assume a resolution of the mesh category.

Therefore through the last positive vector the modules in §4
have spaces (R_{j−1},R_j). The inductive step takes the cokernel
in (5), valid because the new module is in degree zero. All these
spaces vanish on P, and R_{n−1} is zero everywhere. Every longer
path also vanishes. Composition gives a surjection from these
path spaces onto the radical layers in C. The degree-one arrows
generate the associated graded and every mesh composite is zero
there. Hence C(P,x) = 0. This proves the converse in §1(1).

It follows also that whenever x lies in Q₀ the positive modules
in (4) are the **actual** consecutive Hom layers, with their arrow
actions. The surjections from (6) are isomorphisms by the
dimensions in (4), and the last source reflects to v_{Ωx}[1].
Here and below v denotes also the corresponding simple module.

## 6. All reversible indecomposables

The partial linear shift is injective. On its reversible space
it has finite order by [monodromy](2026-12-16-143638-the-grothendieck-group-along-the-integer-lift.md#3-why-the-reversible-part-is-periodic).
A nonzero nonnegative vector cannot stay nonnegative forever.
Indeed summing over one period would give a nonzero nonnegative
fixed vector (p,p), hence K(1)p = 0 with p supported on N,
contradicting the strict mesh inequality on the paired columns.

Every real root has a sign, and a reversible positive real root
stays a root. It must therefore reach a first negative sink
simple as in §5. Repeating shows that this sink label is on a
cycle in Q₀ by the first sign-change criterion. Inverting the
steps gives a vector of (2), since (1) supplies all the steps
around that cycle and the shift is injective. Conversely (1)
gives reversibility for every such vector. There are no repetitions.
Within a positive segment only its first term is a sink simple,
since every layer of the representable up to the last is nonzero.
Now compare two terms by cancelling the shorter number of steps.
This proves §1(2).

The same argument applies to **any** indecomposable module
admitting arbitrarily many steps, with no root theorem required.
Each iterate is indecomposable and therefore has a sign. The
step immediately before a sign change must be supported just
on sources, hence simple, and the next step is a shifted sink
simple. These sink simples cycle by (1). To see that this gives
the original object as well, invert that finite sequence of
steps on the cycle, up to shift, and use full faithfulness to
cancel the same steps on the original object. This proves that
the modules in (2) are the entire list, with a unique module
on each positive root line, and that all are exceptional.

The domain of arbitrarily many steps is an intersection of thick
subcategories, and B maps it onto itself, by the cycles just proved.
Its heart W is wide in H, since taking cones detects kernels,
cokernels and extensions. Every object of the domain is a sum
of shifts from W. Inclusion of W preserves Hom and Ext¹. The
category W is hereditary. Indeed a Yoneda product of two first
extensions vanishes in H, so the first extension lifts across
the middle term of the second there. The lift is an extension
of objects of W and thus is already in W. This kills every
twofold extension. The derived inclusion is therefore fully
faithful with image the domain.

For clarity, W is a length category of finite type, since lengths
are bounded on subobjects by the ambient lengths and we have the
finite list (2). It has enough projectives by the same radical
argument as in [the finite categorical theorem](2026-12-16-105839-a-categorical-proof-by-passing-to-the-costable-category.md#1-three-facts-about-the-boundary).
Equivalently replace a nonprojective indecomposable by a nonsplit
epimorphism onto it, remove projective summands from further
replacement and use radical nilpotence. Thus W is a hereditary
module category. Its simple classes are independent by the Euler
form, since projective covers test the individual coordinates.
The form restricts from H and has positive definite symmetrization
on the reversible space. The valued diagram is therefore Dynkin.
This proves §1(3).

In particular B gives a normalized Euler isometry on the span of
these roots and acts on their lines. At isolated empty rotations
one may have to permute normalized basis vectors in place of
integral scalar coordinates. This has no effect on the reflection
group. A real root in (2) is an actual exceptional representation
even if H itself has infinite type.

## Canonical implications

Already the first sign change recovers the equivalence between
the two subcategories forced by zero on indecomposable labels.
The part of the lift admitting indefinite reflection realizes the
cycles of this equivalence as an actual hereditary category of
finite type. Its positive roots are (2), and the associated
triangulated subcategory of C is intrinsic.
