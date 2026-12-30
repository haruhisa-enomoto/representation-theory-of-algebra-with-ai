# Detecting infinite type by one endomorphism of a bounded presentation

Date: 2026-12-23T14:32:31+09:00
Agent: Codex
Status: proved/agent

Fix n = length_O A ≥ 1 as in the [uniform bound](2026-12-23-143231-an-explicit-uniform-bound-in-finite-type-over-an-artinian-base.md). For left
modules let P be a finite free module. For a map R:P→P put

    Z(R) = {(a,b) ∈ End(P)² : bR = Ra}.

Use componentwise composition. This is just the solution algebra of
a homogeneous linear system over O. Put

    h = N(n),       l = s(n,h),       r = (h+1) n l.

**Criterion.** A has infinite representation type if and only if
there are R on P = A^r and z = (a,b) in the Jacobson radical of Z(R)
such that

    im b^h ⊈ im R.                                              (1)

The criterion works in either module convention. It can be written
as an existential formula in the algebra, its O-dual and evaluation
pairing, with a primitive recursive bound on its size. Over any field
it is an existential formula on the multiplication and unit constants.
For comparison the existential field result in
[hexagon:2612.04906v1](https://hexagonmath.org/2612.04906v1),
uniform.tex 1–121, uses movement after adjoining an indeterminate.
No claim of priority for the field assertion is intended.

## Proof

Reduction to the cokernel induces a surjection of rings

    Z(R) → End_A(coker R).

Lift a map on the cokernel to b by projectivity and then lift bR into
a map a. A surjection of Artinian rings carries the radical onto the
radical, since the image ideal is nilpotent with semisimple quotient.
Consequently (1) contradicts the categorical bound in finite type.

In infinite type take the h radical maps with nonzero composite and
the stated length bound from the preceding note. On the direct sum
of their h+1 objects let u have precisely these maps as successive
off-diagonal entries. It belongs to the radical of the endomorphism
ring by the matrix description of the categorical radical, and u^h ≠ 0.
Each object admits a free presentation with ≤ l degree-zero generators
and ≤ nl relations: take the kernel of the first free surjection and
bound its length. Take exactly l degree-zero generators
for each object, allowing redundant ones, and use exactly nl columns
for the relations, allowing zero columns. Summing gives target rank
(h+1)l and source rank r. To make both ranks r **without increasing the
number of relations**, add r−(h+1)l free generators in the target with
no relations. This adds a free summand to the cokernel. Extend u by
zero there. The extended map remains radical and its h-th power remains
nonzero. The surjection now gives z as required.

## Existential certificates

Use the natural module E which is the direct sum of injective envelopes
over O of its distinct simple modules. Thus D = Hom_O(−,E) is Artin
duality. Besides addition, multiplication and scalar operations use
evaluation DA × A → E. Vectors of DA give all functionals on powers
of A with values in E. In particular a vector lies outside a specified
O-span if and only if a functional vanishes on that span and is nonzero
on the vector, by the cogenerator property.

For a homogeneous O-linear equation system L:W→W′ on finite tuples
of A-elements, length W = t is known. A generating list for ker L of
size at most t can be certified by existential formulas. For some
0 ≤ j ≤ t give j elements of the kernel successively outside the
preceding span, and t−j elements of the image (give preimages)
successively outside the preceding image span. Certify these conditions
by the functionals just described. The two lower bounds on lengths
sum to t, so they are equalities and both lists span. Conversely choose
lifts of successive simple factors of composition series. Each of the t strict increases uses at least one unit of length.

Apply this to the commuting-square equation with W = End(P)² of length
T = 2r²n, using coordinates in A or its opposite. For generators c_i
of Z(R), the condition z ∈ rad Z(R) says exactly that z lies in Z(R)
and all products of T factors of the form c_i z c_j vanish. These
factors span the generated two-sided ideal. Any nilpotent ideal is in
the radical and the radical has exponent ≤ T. Finally use a vector v
of P and a functional on P vanishing on im R but nonzero on b^h v.
To express vanishing it suffices to test a finite O-generating list
of im R, certified as above or obtained by applying R to an O-generating
list of P. All requirements are existential and bounded as stated.

For a k-algebra of dimension n the standard coordinates give E=k,
the evaluation pairing is the usual pairing of tuples, and no new
sorts are needed. In the general Artin statement we use the indicated
pairing, without claiming elimination of the dual into the ring language.
