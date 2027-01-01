# Maximality of a rigid semibrick of simples is undecidable

Date: 2027-01-01T09:13:41+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

## Statements

Use finite left modules. A rigid semibrick is a set of bricks
with zero Hom in both directions between distinct members
and zero first extensions between every ordered pair, including
self-extensions. Maximality is by inclusion among rigid
semibricks.

**Theorem.** It is undecidable whether a specified rigid
semibrick of simples is maximal, in each of the following
two settings.

* Two simples, one at a source and the other at a sink,
  in a connected directed algebra with **five simples,
  global dimension two and radical fourth power zero**.
* A **single exceptional simple** in a connected algebra
  with four simples, global dimension at most four and
  radical fifth power zero.

Both reductions work on integral tables over **every field
simultaneously**. Already on one computable family maximality
is Π⁰₁-complete in the input program. There each input
semibrick has at most one possible new member. There is
no computable size bound for that member on the nonmaximal
inputs. Over characteristic zero even the dimensions of
the algebras can be fixed, with an integer coefficient
parameter.

There is also a computable family on which each specified
semibrick has a unique maximal rigid semibrick containing
it. Its finiteness is Σ⁰₂-complete in the family index.
The new members are scalar bricks, all belonging to a
single fixed dimension vector ray. In particular the
existence of an infinite rigid semibrick containing the
specified simples is undecidable.

For a general form of the construction take any finitely
presented unital algebra H. Write S for the sum of the
specified simples. In either size above the full subcategory

    {X : Hom(S,X)=Hom(X,S)=Ext¹(S,X)=Ext¹(X,S)=0}                 (1)

is exactly equivalent to the finite-dimensional H-modules.
It is wide in the ambient module category, and the equivalence
is exact. Thus this construction controls the whole set of
possibilities for extending the given semibrick. No promise
on H is needed for the realization.

This concerns the extension of a *prescribed* rigid semibrick.
For comparison the [three-vertex example](../../brick-conjectures/notes/2026-09-06-112707-infinite-ext-orthogonal-rigid-semibrick.md)
gives an infinite rigid semibrick in global dimension two.
The mechanism below is to arrange that the only possible
extensions of the specified simples occur in a prescribed
category.

## Three middle vertices and the rank conditions

We refine the [three-vertex presentation](2027-01-01-080339-prescribing-classical-generation-admissibility-and-smoothness-over-a-fixed-algebra.md#3-turning-a-presentation-into-two-or-three-modules)
and the [two-weight construction](2027-01-01-091341-undecidable-intersections-of-two-tau-perpendicular-wide-subcategories.md). We need a
monomorphism test and an epimorphism test with one extra
orthogonality between their representing modules.

Write H by finitely many letters and relations of degree
at most two, adding letters for intermediate products.
Adjoin u,v with

    u v = v u = 1,                 v²=v.

Thus both are forced equal to 1. For each old equation
g=0 introduce fresh letters p,q, different for each
equation, and impose

    g+p q=0,                 p u=0,                 q u=0.

This padding preserves the presented algebra. Put x₀=1
and label all letters x_i. Define A on vertices 0,1,2
with arrows

    a_i : 0→1,                b_i : 1→2

for all letters and the unit. Impose b₀ a_i=b_i a₀
for i≠0 in order of composition. Impose the presentation
equations from 0 to 2, replacing x_i x_j by b_i a_j,
a linear term by b_i a₀ and a constant by b₀ a₀.
This algebra is directed of global dimension two.
The relations have independent unit pivots at b₀ a_i
for i≠0 and the paths corresponding to

    uv, vu, vv, pq, pu, qu.

Consequently all paths b₀ a_i=b_i a₀ including

    w=b₀ a₀

are independent, and

    z=b_u a_u

is independent of all of these. Subscripts u mean the
index of this particular new letter.

Put P_i=A e_i and Q_i=e_i A and take left and right
modules E and F given by

    0 → P₂⊕P₂ → P₀⊕P₁ → E → 0          by w and b₀ diagonally,
    0 → Q₀ → Q₂ → F → 0                 by z.

These are exact by the path calculation. We have

    Tor¹_A(F,E)=0,                                                  (2)

since the maps from F e₂=k by w and by b₀ into F e₀
and F e₁, respectively, are both injective. The first
uses independence modulo z.

For an A-module X,

    Hom_A(E,X)=0=F⊗_A X                                            (3)

means exactly that w and b₀ act injectively and z acts
surjectively. Indeed apply Hom or tensor to the displayed
presentations. Since X is finite, injectivity of w and
surjectivity of z make the dimensions at 0 and 2 equal,
so w acts invertibly. This makes b₀ surjective, hence
invertible as well, and a₀ acts invertibly. Identifying
the three spaces by a₀ and b₀ now gives precisely an
H-module. Conversely on such a module z acts invertibly
as u=1. This identifies (3) with the finite-dimensional
H-modules, also on morphisms. It is wide and extension
closed by the characterization by invertible a₀,b₀.
The dimension vector of a module of dimension n over H
is (n,n,n).

## Adding a source and a sink

Introduce a source s and a sink t. Place E in the column
from s to the A-block, and F in the row from the A-block
to t. Make all composites from s to t zero. This defines
the triangular matrix algebra

             k    0    0
    B =      E    A    0
             0    F    k

with diagonal k at s and t. It is connected split basic.
The radical has fourth power zero by the radical bound
on A and the zero composites. The two new simples have
no maps or first extensions between them in either order
and no first self-extensions. A module orthogonal for Hom
in both directions to them is supported on A. Indeed
the dual of the space at s and the space at t are detected
by maps to the source simple and from the sink simple,
respectively. For such a module X,

    Ext¹_B(S_s,X)=Hom_A(E,X),
    Ext¹_B(X,S_t)=Hom_A(X,D_k F)=D_k(F⊗_A X).

These follow by taking the radical of the s-projective
and the quotient of the t-injective by its socle. The other
two first extensions vanish by injectivity and projectivity.
This gives (1).

For the dimension assertion first omit s, leaving B′ with
the sink. For any projective left A-module P, the induced
B′-projective has entries P,F⊗_A P at the old vertices and
the sink. The natural projective presentation of E over A
therefore induces an exact sequence of these projectives
ending in the induced E, by (2). For E inflated with zero at
t, the kernel of the induced projective cover is still
projective. It is the direct sum of the induced first syzygy
and the projective at t tensored with F⊗_A E, by choosing
a vector space complement at t. Thus the inflated E has
projective dimension at most one, giving projective dimension
at most two for S_s over B.

All the other simples have projective dimension at most
two already over B′. Indeed for a simple X over A take its
two-step projective resolution, induce and map it onto X
inflated with zero at t. The induced complex has homology at
the sink given by Tor_i^A(F,X), zero for i≥2. A direct
argument for the dimension bound is as follows. The kernel
of the induced projective cover mapping onto X has old
entries Ω_A X and a vector space at t. Map the induced
projective cover of Ω_A X to this kernel, adding copies of
the t-projective to make it epic. The next kernel has old
entries Ω_A² X, which is projective. The structure map
from F⊗_A Ω_A² X into the sink entry of this kernel is
injective since its composite to the preceding projective
is injective by Tor₂^A(F,X)=0. Thus that kernel is
projective by splitting at the sink. The t-simple itself
is projective and adding the source leaves these projectives
unchanged. Finally restriction of resolutions of old simples
to A preserves projectives when the resolutions avoid s,
so the bound two is attained.


## One exceptional simple instead

Add just one vertex p to A, using p also for its idempotent
and writing e for the sum of the old idempotents. Use blocks

    eΓe=A,        eΓp=E,       pΓe=F,        pΓp=k⊕(F⊗_A E).

Use the tensor map F×E→F⊗_A E as multiplication, set
E F=0 and make F⊗_A E square zero, acting trivially on E
and F. This gives an associative algebra by the balancing
in the tensor product and the zero products through p.
The radical has fifth power zero since a nonzero product
can use at most two old radical factors and at most one
passage out of p and one into it. It is connected split
basic and has one new simple S.

If Hom(X,S)=0 then pX=F(eX) since the action of F⊗_A E
also lands there. But E kills this space, so if also
Hom(S,X)=0 it is zero. Conversely these Hom vanishings
hold on the old modules. The radical of Γp is

    Γe ⊗_A E

by the multiplication defining the tensor block, and the
right radical of pΓ is F⊗_A eΓ. Thus the same two first
extension calculations as before apply for modules X
supported on A, giving (1).

The projective presentation of E induces an exact sequence
with two projective terms ending at this radical, by (2).
Thus S has projective dimension at most two, and the
positive terms of its projective resolution are all
summands of sums of Γe. It follows that S is exceptional.

Finally take an old simple X and map its induced derived
complex Γe⊗ᴸ_A X onto X. This complex has a projective
representative in degrees −2,−1,0. The fiber of the map
to X has cohomology supported at p in degrees 0 and −1,
with spaces F⊗_A X and Tor¹_A(F,X) respectively. Indeed
restriction to the old vertices is an isomorphism in
the derived category and pd F≤1. Modules supported at
p are sums of S since F⊗_A E acts through the old vertices.
By truncation the fiber is built by extensions of sums of
S and S[1]. Its Hom into a module shifted by degree >3
vanishes by pd S≤2. The triangle now gives pd_Γ X≤4,
as asserted.

## Effective inputs

All constructions are effective over the indicated integral
data and polynomial parameters. In particular (2) is an
injection on free tables with free cokernel by the independent
path entries, so F⊗_A E in the last construction also uses
a free table with the asserted base change property.

Use the [halting presentations](2027-01-01-091341-undecidable-intersections-of-two-tau-perpendicular-wide-subcategories.md#a-presentation-whose-finite-modules-record-halting-computations).
There the finite modules form the semisimple category on a
prescribed computably enumerable set of inputs. Its simples
are scalar and their dimensions are at least the input plus
one. In the single fixed-start version there is just one
simple if the given program halts and none otherwise, and
the dimension in the former case is at least the number
of visited clock degrees. In characteristic zero the
[integer parameter version](2027-01-01-091341-undecidable-intersections-of-two-tau-perpendicular-wide-subcategories.md#one-integer-parameter-in-characteristic-zero)
works too. These uses have the same proved/agent status.

Because (1) is full and extension closed, its simples in
these cases are pairwise Hom-orthogonal scalar bricks with
all first extensions vanishing even in the ambient category.
The other nonzero objects of (1) are not bricks. Consequently
**every** enlargement of the specified rigid semibrick
uses only a subset of those simple objects, and **every**
such subset is possible.

The fixed-start halting test therefore proves the maximality
assertion, including the lower bound for the size of a next
member since a computable bound would bound the stopping
time. In the free-input version the unique maximal extension
is finite exactly when the given computably enumerable set
is finite. This gives the stated second-level complexity.
