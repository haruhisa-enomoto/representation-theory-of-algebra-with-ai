# An exact complex on all wide subintervals of an arbitrary torsion interval

Date: 2026-12-22T13:50:30+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be E-finite over any field. Fix J=[a,b] in tors A and
H=b∩a^⊥. Fix a wide subcategory W contained in H, allowing
W=0. For X wide with W Serre in X and X⊆H, let C_J(X)
be the space of wide intervals **contained in J** of category X,
with membership topology on their upper endpoints. It is just

    {x∈J : S_X⊆P(x)},

where S_X are the simples of X and P(x) the positive simple
list in the small tilted heart. Indeed the lower endpoint is
x∩{}^⊥X, which contains a since X⊆H. Conversely the category
of any wide subinterval of J belongs to H. All the indicated
C_J(X) are nonempty, for instance at a∨tors S_X by
[Claim 212](2026-12-22-050922-pair-filtrations-and-forcing-in-every-torsion-interval.md).
They are compact with a clopen basis by
[Claim 187](2026-12-22-031924-completion-lattices-and-a-brauer-thrall-test-for-mixed-semibrick-pairs.md).

## The theorem

Give R=ℤ or a coefficient field the discrete topology. Take
the complex

    L_Jᵖ(W) = ⨁_X C(C_J(X),R),         p=r(X)−r(W),

with the signed pullbacks by nesting of
[Claim 308](2026-12-22-132328-continuous-cochains-on-completions-and-the-complex-at-infinity.md). Thus on X<Y of successive
ranks, restrict a function by composing each occurrence of
Y with the signed degree-one occurrences X→Y in tors Y,
and add the results. As before all X in the formula have
W Serre in X, including X=W. Then the complex

    0 → R → L_J⁰(W) → L_J¹(W) → ⋯

is exact, with constant augmentation. It remains exact on
using **any common length bound** m≥max length of S_W
(take zero for the empty list), as follows. Use only X whose
simple types meet the bound. On the summand of X use functions
depending only on which bricks of H of length ≤m belong to x.
Lengths are ordinary module lengths.

More precisely a basis at X consists of f_T(x)=[T⊆x] for

    T a semibrick of H,     S_X⊆T,

and in the bounded version just restrict T to members of
length ≤m. Consequently the rank in degree p for the bounded
version is

    Σ_{T⊇S_W} binom(|T∖S_W|,p),

with all T in the bound. None of these assertions requires
H to be wide or the two endpoints to be functorially finite.

## The basis and relative compactness

For x∈C_J(X) let

    x_m = a ∨ tors{B∈x∩H a brick of length ≤m}.

These are compact in J and below x. Every object in x of
length ≤m belongs to x_m. Remove its a-radical and filter
the quotient by bricks in x∩a^⊥ using
[the interval filtration theorem](2026-12-22-050922-pair-filtrations-and-forcing-in-every-torsion-interval.md#consequences-for-building-bricks).
For m large enough to include S_X, each such simple remains
in P(x_m). Indeed a has no maps to it and any nonzero map
from a short generating brick is epic with kernel in x of
smaller length, hence in x_m. The positive simple test
extends from the generators to their torsion class as in
[the full basis calculation](2026-12-22-125533-top-homology-of-wide-subcategories-as-functions-on-the-completion-lattice.md#a-basis-of-functions).

By [the relative compactness criterion](2026-12-22-134159-the-two-canonical-semibrick-complexes-of-a-torsion-interval.md),
x_m=a∨tors T with T=P(x_m)∩H. Each member of T is a quotient
of a short generating brick, since there is a nonzero map
from some generator and a has no such map. Thus T satisfies
the bound and contains S_X. Conversely a∨tors T with these
properties is fixed by the operation and has exactly this
relative list. The possible x_m therefore form a finite
poset indexed by those T. The principal upper-set indicators
are a basis by triangularity and pull back to the f_T.
All continuous functions on C_J(X) occur this way, since
membership of bricks in H distinguishes points and these
tests give the topology by compactness.

This also proves that the compact elements of C_J(X) are
precisely its members compact in J. Indeed the x_m increase
to x in that lattice. In the opposite interval one uses
lower endpoints instead of upper via the order-reversing
homeomorphism x↦D((x∩{}^⊥X)^⊥), where D is finite duality.
See Claim 187 for the endpoint translation.

## Differential and exactness

Restriction from the full completion space commutes with the
maps since nesting stays inside J. One extends functions on
each closed subspace by clopens and uses finite support of
the differential in Claim 308. On a two-step interval with
target Y⊆H every intermediate subcategory is contained in
H, and W is Serre in it since W is Serre in Y. Thus the
maps still square to zero.

For the filtration by T in Claim 308 use increasing length
and arbitrary ties on individual bricks, and the largest
differing brick on semibricks. As in that proof the leading
terms add any one member of T∖S_X to S_X with coefficient
±1, leaving the test f_T unchanged. We spell out why all
other terms still move down in the new basis.

For a component towards Y, take M⁻ the {}^⊥S_Y-torsion
radical of M∈T. Whenever a point y∈C_J(Y) contains T,
one has M⁻∈y and M/M⁻∈Y by the radical calculation in
Claim 308. The component is zero or the signed indicator
of these y, since the checks on M/M⁻ inside Y do not
depend on y. For a nonzero component the least such point
is now

    y_* = a ∨ tors(S_Y, M⁻ for M∈T).

It belongs to C_J(Y) by the positive simple test, and
contains T by the short exact sequences. Its relative
list T′=P(y_*)∩H generates it over a by compactness.
Each new member of T′ either belongs to S_Y or is a
quotient of some M⁻, since a cannot map to it. Thus the
indicator is f_{T′}. The length comparison in Claim 308
applies without change: on a refinement each new simple
of Y comes from a lost nonsimple member of S_X. On an
adjunction outside T a surviving signed difference requires
the new simple in some M/M⁻, so M has a simple Y-quotient
different from M and is lost. In either case a new quotient
type of M⁻ outside S_Y comes from a longer lost M, using
the quotient in S_Y if M⁻ is proper and the new quotient
itself otherwise. Orthogonality inside T′ forces all these
losses. Thus each new type is a strictly shorter section of
a lost type. On any refinement at least one old simple is
lost. This proves strict decrease and preservation of the
common bound.

At fixed T the layer consequently has one generator per
subset S_W⊆S_X⊆T. Every subset occurs since H is
extension-closed. This is the shifted augmented cochain
complex of a simplex by the sign argument of Claim 308.
The only exception T=S_W gives the constants in degree
zero. This proves exactness for each finite bound and hence
in the union.
