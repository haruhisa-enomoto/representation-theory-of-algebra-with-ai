# Transport of infinite bricks across a maximal wide interval

Date: 2026-12-22T02:04:26+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be E-finite of rank n over any field k. Use the
[description of simples and open sets](2026-12-22-015934-simple-objects-represent-all-classes-of-the-injective-spectrum.md),
with h_t and H_t the small and large HRS hearts at a torsion
class t of finite modules. An infinite almost torsion module at
t is a brick H of infinite k-dimension with H[1] simple in H_t.
Its finite annihilator is s_H={}^⊥H∩mod A.

## A global parametrization by wide intervals

Order the wide intervals by containment, allowing both endpoints
to move. For I=[u,s] the wide category is W_I=s∩u^⊥. A coatom
is a maximal proper wide interval. Put

    d(I) = n − number of simple types of W_I.

There is a bijection

    coatoms I with d(I)≥2   ↔   finite annihilators occurring
                                 at any torsion pair,

given by the upper endpoint s. For each such I the set of pairs
where s occurs is **exactly the interval I**. In particular the
set of non-functorially finite torsion classes is the union of
these intervals. At each t the finite annihilators occurring
there are the upper endpoints of the specified coatoms through
t. If p is the number of simple types of h_t then

    n = p + Σ d(I),                                            (1)

over these coatoms through t.

Indeed each nonsingleton topological class of the injective
spectrum at t can be removed on its own leaving an open set.
This follows from the order in the simple lifting theorem.
That open corresponds to a maximal proper wide interval through
t, automatically maximal among all proper wide intervals. Its
upper endpoint is the finite annihilator of the class by the
[endpoint theorem](2026-12-22-015310-the-finite-annihilator-of-every-infinite-almost-torsion-brick.md).
It has d(I)≥2 by the
[cover test](2026-12-22-013421-isolation-after-every-finite-type-localization-of-a-tilted-heart.md).
Conversely any coatom with d(I)≥2 gives just such a class at
**each** of its points t. Its upper endpoint is therefore an
annihilator at each. Two such coatoms with the same upper
endpoint s agree, since at t=s the annihilator determines
the topological class and the interval is the largest avoiding
its envelopes. This proves the bijection and (1) by the rank
valuation. The union assertion uses the
[existence theorem](2026-12-22-005414-infinite-simple-objects-at-every-non-functorially-finite-pair.md).

At t=s there is exactly one group of infinite almost torsion
modules, by incomparability of the annihilators since each
contains s. The small Serre subcategory S_I(s)=W_I consists
precisely of the finite length objects of h_s. In fact the
open for it contains all isolated points, and it is a length
category. In particular h_s has no simple of shifted form.
Dually in the sense of the interval, S_I(u)=W_I[1] accounts
for all finitely presented simples at u, and u also has just
one group of infinite almost torsion modules. Here use that
S_I(u) is length and its open again misses a single topological
class. The same interval is thus characterized at either
endpoint by the finite length subcategory.

## The modules at intermediate pairs

Fix one such I=[u,s], put W=W_I and let G run through the
infinite almost torsion modules at s. Write

    R_t = {}^⊥(W∩t^⊥)∩mod A,       u⊆t⊆s,
    H_t(G) = (Gen R_t)-radical of G,
    D_G = G / H_u(G) ∈ Ind W.

Subscripts on H with an argument denote modules, without an
argument the hearts. Each H_s(G) is G. The module D_G has at
most countable dimension. Write τ_t for the Gen t radical in
Mod A. Then

    H_t(G) / H_u(G) = τ_t D_G,                                 (2)
    G / H_t(G) = D_G / τ_t D_G.

At t the H_t(G) are a complete list without repetitions of
the infinite almost torsion bricks with annihilator s. The
finite submodule types are the **same for all G and all t**
in this display. Indeed equality of annihilators implies equality
of finite submodule types even at different pairs. In the
[embedding argument](2026-12-22-011906-finite-hom-tests-and-pure-extensions-between-infinite-simples.md) enlarge a finite nonzero
submodule B of the source so that quotienting by any nonzero
submodule of B gives a module in the source torsion class,
which is contained in the common annihilator.

For the list and the first expression for H_t(G), use the
lifting formula (2) of the simple lifting theorem. The quotient
H_t→Q_I identifies exactly the indicated simple types, since
the complement of the open for I is the one nonsingleton
class. In the module quotient G/H_t(G) we have vanishing of
Hom from t and membership in Ind W by the same formula.
As R_u⊆R_t this proves τ_t D_G⊆H_t(G)/H_u(G). For equality
any map from a member of R_t to D_G lands in τ_t D_G.
Factor it into a finite W-submodule and use the t-decomposition
there, whose free quotient is in W∩t^⊥ by restriction of the
pair. This proves (2) by generation.

There are κ=|k|^{ℵ₀} isomorphism classes G with D_G=0, even
with endomorphism dimensions dividing the least common multiple
of those of the ordinary simples. Indeed take the modules at u
supplied by the endpoint theorem, remaining almost torsion at s.
In the quotient by I their shifts at the two endpoints agree,
by taking the filtered colimit of the shifts of their finite
submodules in s^⊥. Hence they occur unchanged in the list.
Equivalently they have no maps to W by membership in the core
at u, forcing the Ind W quotient to vanish since the algebra
model of W has a finite injective cogenerator.

## The full subcategory for one annihilator

We have natural isomorphisms

    Hom_A(G,Y) ≅ Hom_A(D_G,Y)               for Y∈Ind W,
    Ext¹_A(Y,H_t(G)) ≅ Hom_A(Y,D_G/τ_t D_G) for Y∈Ind W.        (3)

The first assertion uses Hom_A(H_u(G),Y)=0 by generation and
finite presentation. The second uses

    Hom_A(Y,G)=0=Ext¹_A(Y,G)   for every Y∈Ind W.

Indeed Y∈Gen s. A nonsplit extension of Y by G would have
middle term in Gen s. Otherwise the s-free quotient of that
term receives a nonzero map from G, necessarily monic with
s-free cokernel by almost torsion. The cokernel is also a
quotient of Y, so vanishes and the extension splits. But a
middle term in Gen s would lie in Ind W by u^⊥, forcing
G∈Ind W by kernel closure, impossible. The long exact
sequence for H_t(G)⊆G now proves (3).

Take one representative of each type G. For t,r∈I,

    Hom_A(H_t(G),H_r(G′)) =
        End_A(G)    if G=G′ and τ_t D_G ⊆ τ_r D_G,
        0           otherwise,                                (4)

where the identification in the first line is by restriction.
Indeed composing a map with H_r(G′)⊆G′ gives a unique extension
to G→G′ by the two vanishings above. Distinct upper bricks
are Hom-orthogonal. Each nonzero endomorphism of G is an
automorphism preserving every H_t(G) by functoriality, so it
restricts as required exactly under the inclusion in (4).
Composition is multiplication in the same division ring.
Consequently two versions of one brick agree up to isomorphism
exactly when the indicated radicals in D_G agree, and every
nonzero map in (4) is monic. For example, the pairs at which
one fixed version occurs always have a largest member. If
L=τ_t D_G for that version it is

    s ∩ {}^⊥(D_G/L) ∩ mod A.

It contains t, so its radical in D_G contains L, and the
perpendicular condition forces equality. It follows as well
that the set of pairs giving that version is order convex.

## Extensions across different groups

Fix t and a target H=H_t(G) of annihilator s. If K is infinite
almost torsion at t with another annihilator, then K∈Ind W.
Indeed its envelope belongs to the open corresponding to I,
so use the [open test (3)](2026-12-22-013421-isolation-after-every-finite-type-localization-of-a-tilted-heart.md).
Thus (3) gives the ordinary extension space:

    Ext¹_A(K,H) ≅ Hom_A(K,D_G/τ_t D_G).                         (5)

All these extensions are between shifts in the same heart
as well. **The sum of the k-dimensions in (5) over all such
source types K is at most countable.** To see this put
Z=D_G/τ_t D_G. Then Z∈t^⊥. The maps from K[1] to Z[1] in the
heart give a direct sum of copies of these simple objects in
Z[1], taking bases over their respective endomorphism rings.
On ordinary cohomology this gives an injection of the underlying
sum of modules into Z. Since Z has at most countable k-dimension,
the total number of copies is at most countable. Each division
ring has countable dimension at most, by restriction to a fixed
nonzero vector since every nonzero endomorphism is invertible.
This proves the bound. For the κ targets with D_G=0 all the
cross terms vanish. We do not infer vanishing of (5) for an
arbitrary G merely from the vanishing of pure extensions.

In particular the individual components of the quiver of pure
extensions can be recovered from **ordinary** Ext¹ alone. Two
infinite shifted simples at one pair belong to the same group
iff their ordinary first extension space in the specified
direction has uncountable k-dimension. Inside a group it has
dimension κ including on the diagonal, by the endpoint theorem.
