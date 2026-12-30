# Finite Hom conditions on bricks and completion of semibricks

Date: 2026-12-22T03:08:24+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional E-finite algebra over a field k.
Put κ=|k|^{ℵ₀} and n=rank A. A brick may have arbitrary
dimension and has division endomorphism ring. In a semibrick
the distinct members are Hom-orthogonal in both directions.

## A Brauer–Thrall criterion with prescribed Hom vanishings

Prescribe two sets 𝒳,𝒴 of finite modules, possibly infinite
sets. Say that M satisfies the tests if

    Hom_A(X,M)=0=Hom_A(M,Y)     for all X∈𝒳, Y∈𝒴,               (1)

with the two lists imposed separately. The following conditions
are equivalent.

1. There is a sequence of bricks of strictly increasing finite
   dimensions satisfying each test in (1) eventually.
2. For every finite sublist on each side there are arbitrarily
   large finite bricks satisfying those sublists.
3. There exists a nonzero module satisfying (1) without nonzero
   finite-rank endomorphisms.
4. Some infinite brick satisfies (1).
5. There is a semibrick of κ countably infinite modules
   satisfying (1), with pure first extension dimension κ at
   **every** ordered pair, including the diagonal.
6. There is a maximal interval I=[u,s] avoiding functorially
   finite torsion classes with 𝒳⊆s and 𝒴⊆u^⊥.

In 5 all the modules can
be taken almost torsion simultaneously at every point of I
from 6. If the conditions fail, **finite sublists and one
integer d suffice** so that every nonzero module of arbitrary
dimension satisfying those sublists has a nonzero endomorphism
of rank at most d, with brick image.

For **finite lists** condition 1 is just infinitude of the
finite brick types satisfying (1). This also holds for arbitrary
**symmetric lists** 𝒳=𝒴. For arbitrary separate lists one
must retain the order of the quantifiers in 1. Indeed, taking
𝒳=s and 𝒴=u^⊥ in 6 gives no nonzero finite module at all.

## A compactness argument using finite bricks

There are only countably many finite brick types, and only
finitely many in each bounded dimension, by
[Claims 9–10](../CLAIMS.md#9-the-fixed-algebra-equivalences-and-equal-class-extraction).
Clearly 1 ⇒ 2. To pass back, reduce the constraints as follows.
On the source side replace each X by
a brick filtration with factors in tors X. Such a filtration
is obtained by dividing nonbricks using the image and cokernel
of a nonzero noninvertible endomorphism, both quotients.
Vanishing from X is equivalent to vanishing from all of these
factors by extension and quotient closure. Dually on the
target side use factors in the torsion-free class generated
by Y. Thus there are **countable** equivalent lists of brick
tests with 2 unchanged. Each finite list of replacements is
implied by finitely many of the originals.

Choose finite bricks C_i of dimensions tending to infinity,
satisfying increasingly long initial lists on both sides.
Take a subsequence such that vanishing in either direction
against each finite brick is eventually constant. This is a
diagonal argument. Define

    b = {X finite : Hom(X,C_i)=0 eventually},
    f = {Y finite : Hom(C_i,Y)=0 eventually}.

These are torsion and torsion-free respectively, and 𝒳⊆b,
𝒴⊆f. Put a={}^⊥f in mod A, so f=a^⊥. We claim a⊆b.

Otherwise take a shortest nonzero Q∈a∩b^⊥, using a b-free
quotient to see this intersection is nonzero. Q is a brick
by considering images of endomorphisms. Every proper quotient
of Q lies in b since otherwise its b-free quotient contradicts
minimality. Dually all proper submodules belong to f. Both
Hom(Q,C_i) and Hom(C_i,Q) are nonzero for all large i, since
Q∉b and Q∉f and the brick tests have stabilized.

Every nonzero map Q→C_i for large i is monic. Indeed all the
proper quotients have filtrations by bricks in b of dimension
at most dimₖ Q. These types form one **finite** list, so all
maps from those proper quotients vanish uniformly. Dually the
nonzero maps C_i→Q are epic for large i. Composing through Q
gives a nonzero endomorphism of C_i of bounded rank, impossible.
This proves the claim. The same argument works for any
sequence having minimum nonzero endomorphism rank tending to
infinity.

No functorially finite class lies in [a,b]. A finite generator
and finite free-side cogenerator of such a pair would force C_i
to vanish for large i. Enlarge [a,b] to a maximal interval
by the [interpolation theorem](2026-12-22-025235-interpolation-of-torsion-classes-by-functorially-finite-ones.md). This proves 2 ⇒ 6.

For 6 ⇒ 1 take one of the sequences in the interpolation
theorem and pass to strictly increasing dimensions. For
symmetric lists all tests belong to W_I=s∩u^⊥. It suffices
to ensure orthogonality to the finitely many simple types of
W_I by filtrations. Thus in this case a whole tail satisfies
all the original constraints at once.

For 6 ⇒ 5 apply the simultaneous construction in interpolation.
The implications 5 ⇒ 4 ⇒ 3 are clear. Finally let M witness 3.
The interval of its exact core tests

    [tors{finite quotients of M}, {}^⊥M∩mod A]

is nonempty, since a map from a finite quotient back to M would
give a finite-rank endomorphism. It has no functorially finite
point and is contained in a maximal such interval. This proves
6 as in the [wide support argument](2026-12-22-025837-minimal-wide-supports-of-cores-and-restriction-to-wide-subcategories.md#wide-supports-of-arbitrary-semibricks).

If 2 fails, fix the witnessing finite sublists and the bound d
on dimensions of their brick solutions. Any nonzero module
satisfying these sublists has a nonzero finite-rank endomorphism,
by 3 ⇒ 2 for the finite sublists. Take one of least positive rank.
Its image is a brick, since a noninvertible nonzero endomorphism
of the image would give a strictly smaller positive rank by
composition. The image is both a quotient and a submodule of a
solution, hence is a solution. Its dimension is at most d.

## Completing a finite semibrick

Let S be a semibrick of finite modules. In addition to
conditions 1–6 with 𝒳=𝒴=S the following are equivalent.

* There are infinitely many ways of adding one finite brick to S.
* There is one way of adding an infinite brick to S.
* Infinitely many finite semibricks contain S.
* There is a non-functorially finite t for which every member
  of S is a simple in degree zero in the small HRS heart h_t.
* At some such t all the members of S are shifted simples
  after shifting by one, in the corresponding dual version
  where t may be different.

The first two assertions follow directly from the test theorem.
The third follows since finitely many possible individual partners
give only finitely many subsets. For the last two, under 6 we
have S⊆W_I. In the interval I take t corresponding to the
torsion class of W_I generated by S. Its members are simple in
the tilt of W_I by the [semibrick argument](2026-12-22-013133-serre-subcategories-at-a-tilt-and-wide-intervals-through-a-torsion-class.md#consequences-for-e-finite-a).
They are simple also in h_t. Indeed any subobject of such a
module in h_t belongs to the Serre subcategory with cohomologies
in W_I. That subobject is itself in degree zero by the cohomology
sequence, and its inclusion in the heart has ordinary kernel
and cokernel in W_I. Hence it is already a subobject in the
tilt of W_I. Use the dual argument with the torsion-free
class generated by S for shifted simples. Conversely, for either
condition at t, take any maximal interval I through t. The
open it defines contains every isolated point, so S⊆W_I by
the [simple lifting and open descriptions](2026-12-22-015934-simple-objects-represent-all-classes-of-the-injective-spectrum.md).
This gives 6.

There is also an explicit approximation of the unshifted
condition by functorially finite pairs. Let t_m be generated
by all objects of t of dimension at most m. They are generated
by a finite list of bricks, hence functorially finite. If B is
a degree-zero simple in h_t then every nonzero map T→B with
T∈t is surjective with kernel in t, by the heart epimorphism
criterion. For T∈t_m such a map has kernel in t_m. Filter T
by members of t of dimension at most m and take the first step
on which the map is nonzero. The corresponding factor maps
onto B with kernel in t of dimension at most m, and the other
factors remain in the kernel filtration. Thus for large m,
B is simple in h_{t_m}. This works simultaneously for all
members of S. The t_m increase to t and give infinitely many
different functorially finite points if t is not functorially
finite.

## A three-rank cost for infinite bricks

Every maximal interval I in 6 has corank at least **three**.
Indeed take S to be the simple semibrick of W_I. If |S|≥n−2,
the common annihilator of its composition classes among real
weights has dimension at most two, since they are independent.
Each finite partner of S is stable at some weight there by
[joint stability of finite semibricks](2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md#2-the-finite-module-consequences).
This is a rational subspace. By [finite coverage in dimension
two](2026-12-07-013612-bilateral-mediant-descent-covers-every-rational-plane-in-every-rank.md)
it meets only finitely many relative interiors of faces of
silting cones. Indeed it is covered by finitely many such
closed cones and one uses their faces. In each relative
interior the stable bricks form a fixed finite set, the
simples of the corresponding wide category. This contradicts
the infinitely many partners just proved. For the zero subspace
the stable bricks are simply the ordinary simples.

Hence **every semibrick containing an infinite member has at
most n−3 finite members**. In particular no such semibrick
exists for n<3. More generally, for p finite simple types
in the small tilted heart and m groups of infinite shifted
simples in the large one,

    p + 3m ≤ n

by the [sum of the coranks](2026-12-22-020426-transport-of-infinite-bricks-across-a-maximal-wide-interval.md).
For any family of r distinct maximal intervals with a common
point, a finite semibrick orthogonal to one nonzero common-core
module of each has size at most n−3r. Indeed it lies in the
intersection of their W_I by the [two-sided tests](2026-12-22-025519-two-sided-tests-and-orthogonality-in-common-cores.md).
The rank of that intersection is n minus the sum of their
coranks, by the valuation on opens and removal of distinct
topological classes at the common point.

## The largest finite part

Suppose there is at least one infinite brick, and let m be the
largest size of a finite semibrick with infinitely many partners.
Then m is the largest rank of W_I among the above intervals.
For any such S of size m, every interval as in 6 has

    W_I = Filt S.

Indeed S is then full-size in W_I, where the ordinary simples
are the unique semibrick of that size. Moreover any nonzero
M perpendicular to S with no nonzero finite-rank endomorphism
lies in **one and only one** common core D(I) with W_I=Filt S.
In the interval [a,b] of its exact core tests, 6 was proved
by extending to I=[u,s]. We have S⊆b∩a^⊥, hence W_I⊆b∩a^⊥
by extension closure. Thus b=s since b contains u and W_I,
and a=u since a⊆s∩{}^⊥W_I=u. Uniqueness now follows from
endpoint recovery. For a whole semibrick of infinite partners
the same I works by taking the direct sum.

In particular the common finite Hom-perpendicular to **any
one** nonzero member of D(I) is exactly W_I, even on finite
nonbricks. For arbitrary infinite bricks the perpendicular
can be smaller. The maximal-size assertion above gives a
case of equality without first prescribing a core.

## A topological form

Give the finite semibricks the membership topology, as subsets
of the countable set of finite brick types. This is compact
metrizable. Indeed pairwise orthogonality defines a closed
subset of the product of two-point spaces and every semibrick
of finite bricks is finite here. A semibrick S is nonisolated
iff it has infinitely many finite partners, by requiring
membership of S and excluding any finite list of other bricks.
Thus the first Cantor–Bendixson derivative is exactly

    ⋃_I {semibricks in W_I},

over the maximal intervals in 6. In particular the derivative
has no semibricks of size above n−3. Each subsequent derivative
decreases a nonempty maximum size by at least one since all
subsets of maximum size are isolated.

There is an exact version of the heart criterion above. S is
in this first derivative iff it is the **whole** list of degree
zero simple types of h_t for some non-functorially finite t.
Indeed take the indicated t in I determined by the torsion
class generated by S inside W_I. Every small heart simple
belongs to the Serre subcategory for I by isolation. A simple
in degree zero must therefore be a simple in the restricted
heart. The degree-zero simples in the restricted heart are
exactly S. To see exhaustion, any nonzero object in the
torsion class receives a nonzero map from a member of S, by
filtering by quotients of sums of S and taking the first
nonzero factor. Between simples this map is an isomorphism.
Use the dual argument for the negative list.

For a finite semibrick S **every** point t with the given
degree-zero list is a limit of functorially finite t_i with
their degree-zero lists converging to S. Use the t_m above.
Each fixed brick not in S eventually ceases to be a degree-zero
simple. If outside t this is immediate. Otherwise a witness
T→B of failure of the epimorphism and kernel property in t
is still a witness for large m. This criterion thus also
describes the first derivative by limits of ordinary finite
tilts.
