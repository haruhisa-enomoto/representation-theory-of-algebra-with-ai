# Arbitrary multiplicity patterns inside unions of individual negatives

Date: 2026-12-22T19:02:38+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Use the [one-vector theorem](2026-12-22-185831-one-vector-and-all-negative-traces-in-an-infinite-simple.md)
for a split E-finite finite-dimensional algebra A over k,
a maximal interval I=[u,s] avoiding functorially finite
classes, and the negatives N at s. For an infinite simple
of this group at u, written as an ordinary module G, let
m_B(x,G) be the number of copies of B needed in G to
contain a vector x, allowing ∞. For a nonzero x the function
on N is intrinsic to G modulo changing finitely many values.

**Theorem.** Given **any** sequence of negative labels at s
of unbounded dimensions, and any sequence of positive integers
r_i, there is a subsequence B_i of strictly increasing dimensions
with the following property. For every choice

    d_i ∈ {1,…,r_i} ∪ {∞}

there are |k|^ℵ₀ pairwise Hom-orthogonal countably infinite
bricks G with a marked nonzero vector x such that

    m_{B_i}(x,G) = d_i               for all i.                  (1)

All G are unions of individual simultaneous negative labels
orthogonal to W=s∩u^⊥, hence have w(G)=1. They are almost
torsion throughout I with finite left Hom annihilator s,
Hom- and Ext¹-orthogonal to W in both directions, and have
endomorphism ring k. One may require any prescribed countable
list of coherent tests vanishing on 𝓜_I to vanish on all G.
For any nonzero finite part of any such G the multiplicities
are then d_i off a finite set.

The same sequence of simultaneous negatives U_i for the
unions can be used throughout, interleaved in dimension
with the B_i. In particular the freedom in (1) exists even
with the isomorphism types of all these stages fixed.

## A reference union and the rank of one test

Include the Hom and Ext¹ tests on W as in the
[construction of powers](2026-12-22-184912-the-minimum-number-of-copies-needed-around-finite-parts-of-an-infinite-simple.md).
Take a reference union J of simultaneous negatives killing
the list, as in the [finite detection argument](2026-12-22-184725-passing-to-a-new-negative-label-with-all-the-lower-bounds-intact.md).
Arrange that there are also arbitrarily late members of
the prescribed sequence in this chain. Indeed after each
test-killing step embed into a sufficiently long member
of that sequence before embedding into the next simultaneous
negative. The fixed-label linear bound allows both choices.
The simultaneous stages are cofinal, so J is an infinite
almost torsion module throughout I. We regard all reference
stages as submodules of J. The final chain maps will be new.

For a reference stage V, D∈N and x∈V consider the map

    Hom(V,J) → J/Tr_D(J),          a ↦ ax mod Tr_D(J).          (2)

Whenever nonzero this map has infinite rank. Indeed its
vanishing is equivalent to x∈Tr_D(P_s(V)) by the
[pointed module test](2026-12-22-184544-preserving-the-number-of-copies-of-a-negative-label-around-a-finite-submodule.md) on the cyclic
submodule. Thus nonvanishing holds with **every** infinite
almost torsion module of this group at s in place of J.
The image is a coherent functor of the target. The trace
is given by evaluation on a basis of D, and the displayed
map is natural. If this functor vanished on 𝓜_I then one
could choose a simultaneous infinite simple killing it
by [Claim 246](2026-12-22-080301-realizing-module-categories-with-countably-many-equations-at-one-infinite-label.md),
a contradiction. Now apply [Claim 245](2026-12-22-080217-the-least-definable-category-with-the-finite-submodules-of-an-infinite-brick.md)
to J. In particular nonvanishing holds if x∉Tr_D(J)
under the reference inclusion.

For fixed V and **all sufficiently long** D, (2) is
nonzero for every 0≠x∈V. Indeed take an embedding
b:V→F into the lower operator algebra. Such an embedding
exists by [Claim 262](2026-12-22-091138-one-infinite-brick-determines-a-ring-epimorphism-and-two-semibricks.md)
applied to F⊗_A V. The latter is finitely presented over F.
There is a nonzero map V→J, so there is one into F by the
common kernel statement, and it embeds by negativity at u
if V is simultaneous. For a possibly nonsimultaneous V
one can also use F∈s^⊥, since its s-submodules are F-stable
by the stage test and it has no nonzero finite left ideal.
Only simultaneous V is needed for this assertion below.

Choose a stage containing b(V) and a nonzero idempotent e
in the least nonzero ideal K of F. By (2) of the
[avoidance theorem](2026-12-22-185721-flat-simples-avoiding-a-family-of-right-ideals-at-infinity.md)
a fixed larger stage L satisfies e∈L b(x) L for every
0≠x∈V. For all long D, Tr_D(J) is L-stable, and cannot
contain eJ. This last assertion is the W-quotient argument
of the one-vector theorem, taking L so that e acts nontrivially
on all its large simples. If (2) were zero then b(x)J
would be contained in this trace by the maps V→F→J
given by right evaluation. This is impossible.

## Uniformity at finite stages

Fix V,D, a positive integer M and finitely many tests on
the given list. For every sufficiently late reference stage
T and each x for which (2) is nonzero, the space of maps
V→T inducing zero on these tests has rank at least M
in (2) after inclusion into J. In fact these spaces of
maps increase inside Hom(V,J) and exhaust it. Use finite
presentation of V and finite-dimensionality of the test
values on V. The locus in V where a given such space
has evaluation rank ≥M is open by minors. The increasing
union of these opens covers the required set by the infinite
rank assertion. It stabilizes by Noetherianity, also on
k-points. The dimension of the map spaces themselves tends
to infinity by the fixed negative embedding bound on J.

In particular for a finite list of nonzero tests (2) we
can simultaneously keep all the indicated values nonzero,
even after specifying a translate in each target and
excluding a subspace of prescribed bounded dimension in
the space of maps. Over infinite k this follows by avoiding
finitely many proper affine subspaces. Over finite k each
failure has proportion at most |k|^{-M}, choosing the
dimension of the map space sufficiently large as well.
Choose M according to the number of requirements. These
choices are uniform in x and in the translates, also for
different x in different tests.

## Choosing the transitions

Start with any nonzero x₁ in a simultaneous reference stage
U₁. At step i suppose x_i∈U_i is nonzero and, under the
reference inclusion, outside Tr_D(J) for all earlier labels
D=B_j where d_j=∞. Call this finite set of earlier labels
the list to preserve. We choose a map U_i→U_{i+1}
killing the first i tests and write x_{i+1} for its
value on x_i.

Choose B_i next in the prescribed reference subsequence,
far enough for the preceding nonvanishing assertion on
all nonzero vectors of U_i and the uniform finite-stage
choices for all earlier D. If d_i=∞ take U_{i+1} a
sufficiently late simultaneous reference stage and choose
a map keeping (2) nonzero at x_i for every label on
the list to preserve and for B_i as well. Thus the new
vector is again outside all required traces in J.

For 1≤d=d_i≤r_i, take independent maps a₁,…,a_d:U_i→B_i
killing the first i tests. Take a₁ so that a₁ x_i is
outside the earlier required traces in J. This works
by uniformity at B_i and the unbounded dimension of the
space of maps. In a sufficiently late simultaneous U_{i+1}
use as transition

    Σ_{l=1}^d g_l a_l,               g_l:B_i→U_{i+1}.          (3)

Choose the g_l independent, first fixing g₂,…,g_d and
then varying g₁. Use uniformity for V=B_i, D on the list,
and a₁ x_i in place of x, with the fixed terms in (3)
as translates. This keeps x_{i+1} outside the required
traces. Independence of the a_l makes their values on x_i
independent by joint evaluation for U_i. Thus (3) is nonzero
and the new vector has multiplicity precisely d at B_i.
That multiplicity stays d under **every** further embedding
into s^⊥. Indeed the independent g_l stay independent,
giving the tensor rank d by joint evaluation for B_i.

Both choices are monomorphisms by negativity. In the ∞
case a later failure would be witnessed by finitely many
maps B_i into one stage, hence also by composition with
its reference inclusion in J, impossible. This proves (1).

## Branching

All thresholds at each step are uniform for the finitely
many possible lists and d, independently of the actual
marked vectors. For a fixed prescription, choose different
transitions up to scalar for all new branches at that
level. For finite k there are only finitely many binary
histories at each step. Increase the above bounds to exclude
all earlier choices at that step. In (3) varying g₁ gives
an injective affine parametrization of the maps, since
a₁≠0 and any nonzero difference of the g₁ is monic.
Thus excluding a fixed line in the space of transitions
excludes at most an affine subspace of dimension one.
Over infinite k we can choose |k| branches at a time,
also across all histories, by avoiding fewer than |k|
proper affine subspaces at any one choice. As usual use
the univariate root bound and induction.

The morphism calculation for towers of powers in the
case of one copy proves the asserted orthogonality and
endomorphism statement. The simultaneous simplicity and
test conditions follow from the same construction there.
The last assertion on arbitrary finite parts follows from
the one-vector theorem.
