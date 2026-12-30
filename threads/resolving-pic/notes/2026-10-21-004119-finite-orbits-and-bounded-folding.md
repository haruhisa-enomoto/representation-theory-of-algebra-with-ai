# Finite quiver orbits and the obstruction to bounded folding

Date: 2026-10-21T00:41:19+09:00
Agent: /root/tensor_goodness; integrated by /root

Status: proved/agent; no independent audit or owner check. These are
obstructions to two specific constructions, not to goodness ascent itself.

## A finite group orbit cannot turn an acyclic quiver into a cyclic one

Let a finite group G act on a finite acyclic quiver Q. Its orbit
quiver Q/G is acyclic.

Indeed, suppose an oriented cycle existed in Q/G. Successively
translate arrow representatives so that their sources match the
preceding targets. This lifts the cycle to a directed path

    p : v -> g v

for some g in G. Concatenating
p, g p, ..., g^{ord(g)-1}p produces a nonempty directed cycle in Q,
a contradiction.

Thus finite cyclic orbit descent from the acyclic-quiver construction
cannot produce the radical-square-zero oriented two-cycle auxiliary.
The [equivariant completeness theorem](2026-10-21-004119-equivariant-ascent-and-parity.md) is valid, but this
particular orbit strategy cannot supply the required cyclic quiver.
An infinite translation orbit has no such combinatorial obstruction;
it also lacks the finite averaging and uniform support bound.

Ordinary monicity cannot simply be imposed after adding the
square-zero relations, either. If both differentials in a
two-periodic complex are monic and their composites are zero, both
components are zero. Relation-aware monomorphism conditions instead
lead to exact-complex conditions; the previously recorded failure
of the acyclic lift remains relevant there.

## Bounded folding can lose right approximations

Let k be any field, A=k[epsilon]/(epsilon^2), and Z_2(A) the category
of finite two-periodic A-complexes. Let G_0 be the class of folds of
bounded complexes of finite free A-modules, and let G=add G_0.

Then G is not contravariantly finite in Z_2(A).
More specifically, the stalk complex S_0(k) has no right
G-approximation.

For N>=1 let F_N be the bounded complex

    A --epsilon--> A --epsilon--> ... --epsilon--> A

in degrees -N through zero. Its fold lies in G_0. Let

    q_N : fold(F_N) -> S_0(k)

be reduction modulo epsilon on its final degree-zero summand and
zero on all other summands. This is a chain map, because every
differential has image in epsilon times the target.

Suppose f:E->S_0(k) were a right G-approximation. We may replace E
by a bounded fold containing E as a summand and compose its
projection with f. Finite sums of bounded folds are themselves
bounded folds. Consequently it suffices to consider E=fold(F)
for one bounded complex F of finite free A-modules.

Cancel the contractible disk summands of F using invertible entries
in its differentials. This gives a bounded minimal free complex
F_min plus a finite sum of disks. The differentials of F_min have
all entries in epsilon A, so write

    d = epsilon J.

After reduction of coefficients to k, J is an endomorphism of the
finite total k-vector space of F_min. It raises the original
integer degree by one, and therefore is nilpotent. Choose N with
J^N=0.

Likewise the coefficient operator J_N of F_N is a single string:
if e_0 denotes its initial basis vector and e_N its final one,
then e_N=J_N^N e_0. For any chain map

    a : fold(F_N) -> fold(F_min),

the equation d a=a d, reduced after dividing the entries by
epsilon, says

    J bar(a) = bar(a) J_N.

Here bars denote reduction modulo epsilon; this follows directly
from epsilon times a matrix being zero exactly when its reduction
modulo epsilon is zero. Hence

    bar(a)(e_N)=J^N bar(a)(e_0)=0.

Any A-linear map from the degree-zero part of fold(F_min) to k
kills epsilon times that component. Thus every composite through
fold(F_min) is zero on the final basis vector e_N modulo epsilon.

The disk summands also contribute zero on e_N. The final summand
of F_N consists of cycles. A chain map sends it to cycles, while
every chain map from a contractible disk to a stalk kills its
cycles, since those cycles are boundaries.

It follows that f a is zero on e_N for every a:fold(F_N)->E.
But q_N(e_N)=1. Thus q_N does not factor through f, contradicting
the approximation property.

This proof works over finite fields and in characteristic two.
It uses neither a parameter family nor an independent computation.

## Meaning of the folding obstruction

The obstruction already occurs in the additive image of the bounded
orbit construction. It does not require proving that this image is
extension-closed or replacing it by a triangulated hull.
Allowing an arbitrarily long bounded source produces approximation
tests that defeat every one fixed finite folded target.

In this example T=A is good and T tensor Lambda is the regular
module of A tensor Lambda, hence is good through the projective
cotorsion pair. Therefore the result is a failure of this particular
bounded-folding construction, not evidence against goodness ascent.
Passing to another realization of the core or adjoining non-gradable
objects might change the situation; the argument does not rule
those out.

## Canonical implications

The [fixed-extension reduction](2026-10-20-232729-fixed-frobenius-extension-counting.md)
still requires a finite complete pair over the two-cycle auxiliary. Finite
orbits of acyclic quivers cannot produce this auxiliary, and the additive
bounded-folding construction can lose even right approximations. These
results leave open a different realization with the same prescribed core.
