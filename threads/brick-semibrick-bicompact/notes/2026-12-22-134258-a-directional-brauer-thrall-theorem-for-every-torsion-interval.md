# A directional Brauer–Thrall theorem for every torsion interval

Date: 2026-12-22T13:42:58+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional E-finite over an arbitrary field k.
Take **any** interval J=[a,b] of tors A, using finite left
modules, and put H=b∩a^⊥. No wideness or approximation
assumption on either endpoint is needed. Write lim H for
its closure under filtered colimits in all modules, so

    lim H = (Gen b) ∩ a^⊥.                                      (1)

Indeed the conditions on the right persist under filtered
colimits. Every object on the right is the union of the
images of finite sums of objects of b and these images
are in H. For the opposite algebra the corresponding finite
category is DH for ordinary finite-module duality D.

## The two directions

The following conditions are equivalent.

1. J has an infinite strictly descending chain.
2. Some nonzero object of lim H has no nonzero endomorphism
   of finite rank.
3. There is an infinite brick in lim H.
4. There is a semibrick of |k|^ℵ₀ countably infinite bricks
   in lim H, all unions of one sequence of finite bricks of
   H along monomorphisms. Every ordered pair, including a
   self-pair, has pure and ordinary first extension spaces
   both of k-dimension |k|^ℵ₀.
5. For some finite field extension L/k there is a fully
   faithful k-linear exact embedding of Mod L⟨x,y⟩ in Mod A
   taking values in lim H, preserving colimits and taking
   exact sequences to pure exact sequences.

For **ascending** chains replace lim H by lim(DH) in right
modules. Thus H has infinitely many finite brick types
iff at least one of these two conclusions holds. In
particular if lim H and lim(DH) both have no infinite brick
then H has just finitely many brick types, even for
intervals with non-functorially finite endpoints.

Here is a version with prescribed tests in (2)–(4), with
arbitrary lists 𝒳,𝒴 of finite modules. Require the witnesses
M to satisfy

    Hom(𝒳,M)=0=Hom(M,𝒴).                                        (2)

These three assertions remain equivalent, with the precise
replacement for (1) in the numbered list as follows:

    there is a maximal interval I=[u,s] avoiding functorially
    finite classes, meeting J, with b∉I, 𝒳⊆s, 𝒴⊆u^⊥.              (3)

Here meeting J means just a⊆s and u⊆b, so b∉I then means
b⊈s. Every object in the image of (5) can be made to satisfy
(2) as well when (3) holds. With the same tests imposed on its image,
(5) is also equivalent to (3) of the numbered list under
those tests. One may choose the common sequence
of (4) to pass each individual test eventually, with dimensions
growing as fast as prescribed. In particular (3) identifies
exactly **which** infinite labels can supply witnesses from
their whole common core.

## The chain criterion

Use the [relative semibricks](2026-12-22-134159-the-two-canonical-semibrick-complexes-of-a-torsion-interval.md) and
F(x)={I:x∈I}. The failure of the descending chain condition
in a complete lattice is equivalent to a noncocompact point.
Indeed under the chain condition each nonempty filtered
family has a least member, and conversely a strictly
descending sequence witnesses noncocompactness of its meet.
Thus (1) in the list means some F(x) for x∈J is not
contained in F(b), exactly (3) with no tests.

The interval J is finite iff H has finitely many brick
types. Every finite brick of H labels an edge by
[Claim 212](2026-12-22-050922-pair-filtrations-and-forcing-in-every-torsion-interval.md).
Conversely the brick membership vector inside H distinguishes
the points of J: remove the a-radical from a distinguishing
object, then use brick filtrations inside the interval up
to the point containing it. Finally if both chain conditions
hold all points in J are isolated by the relative compactness
test, giving finiteness by compactness.

## One finite source for any module without finite-rank maps to itself

Here is a useful compactness fact. For a nonzero arbitrary
module M with no nonzero finite-rank endomorphism set

    l = tors{finite quotients of M},       r={}^⊥M∩mod A.

Then for **any** finite-module torsion class b,

    M∈Gen b   ⇔   l⊆c⊆b for some functorially finite c.           (4)

In particular M then has a single finite generator from b
in the sense that copies of that object surject onto M.
The same assertion simultaneously covers any semibrick
of infinite modules in Gen b, by taking its direct sum.
All finite-rank endomorphisms of that sum have zero components.

In fact l⊆r by the endomorphism hypothesis, since a nonzero
map from a finite quotient back to M gives such an endomorphism.
The class l^⊥ consists precisely of the finite Y with Hom(M,Y)=0.
If c exists then Hom(M,c^⊥)=0, so M∈Gen c by cogeneration for
this functorially finite torsion pair, as in
[interpolation](2026-12-22-025235-interpolation-of-torsion-classes-by-functorially-finite-ones.md).
Conversely M∈Gen b implies l⊆b. If [l,b] contains no such c,
interpolation puts it in a maximal I=[u,s] avoiding them.
But M∈(Gen s)∩u^⊥=Ind W_I, with W_I=s∩u^⊥, by the
[wide interval theorem](2026-12-22-013133-serre-subcategories-at-a-tilt-and-wide-intervals-through-a-torsion-class.md).
Thus all its finite quotients belong to tors W_I, since M
is generated by W_I. This yields

    u⊆l⊆tors W_I⊆s,

impossible since tors W_I is functorially finite by
[the finite algebra model](2026-12-22-025837-minimal-wide-supports-of-cores-and-restriction-to-wide-subcategories.md#two-facts-on-finite-wide-categories)
and E-finiteness. This proves (4).

## Why a witness must see a varying label

Use l,r from (4) for a witness M with the tests (2).
The interval [l,r] avoids every functorially finite point
since M is in the core at each point of that interval.
Take any maximal I=[u,s] containing it. Since a⊆r and
l⊆b it meets J. The intervening c of (4) rules out b⊆s,
as u⊆l⊆c⊆b. Also 𝒳⊆r and 𝒴⊆l^⊥, giving (3).

## An entire common core in the interval

Assume (3). Then the category

    D(I)={M∈Mod A : Hom(s,M)=0=Hom(M,u^⊥)}

is contained in lim H and satisfies (2). Indeed there is a
functorially finite class c between u and b. Otherwise
[interpolation](2026-12-22-025235-interpolation-of-torsion-classes-by-functorially-finite-ones.md)
puts [u,b] inside a maximal interval avoiding such points.
The only one through u is I by
[Claim 192](2026-12-22-033932-hasse-components-of-all-torsion-classes-and-links-of-infinite-semibricks.md),
contradicting b∉I. Now Hom(M,c^⊥)=0 implies M∈Gen c
by cogeneration for this functorially finite torsion pair
as in the proof of interpolation. This proves the assertion.
Conversely the tests in (3) on 𝒳,𝒴 and a, and u⊆b,
are necessary even for one nonzero member of D(I), by
[Claim 180](2026-12-22-025519-two-sided-tests-and-orthogonality-in-common-cores.md)
and (1). If b⊆s membership in Gen b is impossible.

## One sequence of finite bricks inside H

Choose arbitrarily long simultaneous negative labels C at I.
They belong to s^⊥, have all proper quotients in u, and are
Hom-orthogonal in both directions to W_I=s∩u^⊥, by
[Claim 227](2026-12-22-063236-relative-simples-at-both-ends-of-a-wide-coatom.md).
For each Y∈u^⊥ all maps C→Y vanish as soon as dim C>dim Y.
The incoming s-tests always vanish. In particular all
sufficiently long C belong to c⊆b. Otherwise their c-free
quotients are nonzero, giving maps to a fixed finite
cogenerator of c^⊥⊆u^⊥. Thus C∈H.

For each fixed finite X∉s, dim Hom(X,C) is at least a
positive multiple of dim C on this tail by
[the finite estimates](2026-12-22-025235-interpolation-of-torsion-classes-by-functorially-finite-ones.md#finite-estimates).
Hence we can choose an embedding chain C_i with arbitrary
lower dimension bounds: maps from C_i to later terms are
monic when nonzero, and the required Hom spaces are
eventually large. Its common left annihilator on finite
modules is s. Apply [the alternating chain construction](2026-12-22-004535-alternating-chains-and-infinite-semibricks-over-arbitrary-fields.md#one-chain-and-two-torsion-pairs)
of Claim 157 with t=u. Its only requirements on the
initial chain are the negative-label property at t and
the positive lower limits of the indicated Hom ratios,
both just checked. Its auxiliary stages lie between
subsequences of this chain, and the resulting unions
are unions along the common C-subsequence. They lie in
D(u) and still receive no maps from s, so lie in D(I).
The construction gives exactly the cardinalities and
extension dimensions in (4) of the list.

The implications (4)⇒(3)⇒(2) in the numbered list are
immediate. The embedding of
[Claim 158](2026-12-22-004706-exact-embeddings-from-pure-extensions-with-division-endomorphisms.md)
using two such bricks has image in D(I) by closure under
sums and extensions. Conversely on the L-vector space L(t)
let x be multiplication by t
and let y be zero. Its ring of L-linear endomorphisms commuting
with x is exactly L(t), as commuting with all nonzero polynomial
multiplications implies commuting with their inverses.
Its image is therefore a brick with infinite-dimensional
endomorphism algebra, proving (5)⇒(3), including with the
tests if imposed on the image.
