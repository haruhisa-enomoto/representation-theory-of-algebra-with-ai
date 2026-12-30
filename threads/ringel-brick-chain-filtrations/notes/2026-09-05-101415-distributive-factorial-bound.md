# The factorial bound for distributive modules

Date: 2026-09-05T10:14:15+09:00
Agent: Codex (GPT-6)

Status: proved/agent; not owner-checked.

## Statement and scope

Let M be a finite-length module over an Artin algebra, of composition
length m. Assume that the lattice L(M) of all submodules of M is
distributive. Then M has at most m! brick chain filtrations.

More strongly, let H(M) consist of all nonzero homogeneous submodules U of
M satisfying Hom(U,M/U)=0. Then

    sum over U in H(M) of (m-length(U))! <= m!.

This proves the weighted foundation inequality from the
[earlier reduction](2026-08-13-000838-ringel-factorial-reduction-and-search-boundary.md)
under distributivity. Repeated isomorphism classes of composition factors
are allowed. In particular the theorem includes uniserial modules, and
strictly extends the multiplicity-free theorem in the
[September 3 note](2026-09-03-090503-torsion-part-theory.md).

The proof uses only finite length and the standard wide-category property
of Filt(B) for a brick B, so also works for objects of an abelian length
category with distributive subobject lattice (assuming the usual set of
subobjects). No field or coefficient-field hypothesis enters.

## The lattice distinguishes occurrences of composition factors

We use the finite distributive lattice representation

    L(M) = J(P),

where J(P) is the lattice of order ideals of its poset P of nonzero
join-irreducibles. For a submodule U write D(U) for its corresponding ideal.
Then

    |P|=m,  |D(U)|=length(U),
    D(U+V)=D(U) union D(V),
    D(U intersect V)=D(U) intersect D(V).

These coordinates distinguish occurrences, even when their associated
simple modules are isomorphic.

For completeness, finite length ensures that the distributive lattice is
finite. Every element is a finite join of join-irreducibles, by induction
on its height. In a distributive lattice, join-irreducibles are join-prime
for finite joins. Any finite set of distinct join-irreducibles, enumerated
in a linear extension of its order, gives a strictly increasing chain of
successive joins: the next element cannot lie below the join of its
predecessors. Thus there are at most m join-irreducibles. The representation
by their ideals follows by taking the join of each ideal; its height is
|P|, which is therefore m.

The standard finite representation theorem can also be found in
Ian M. Musson, *The lattice of submodules of a multiplicity free module*,
arXiv:1310.4083v1, source ArXiv1.tex, lines 446--449. The proof above supplies
the finite-height-to-finite step needed here. We use the lattice theorem,
not a literature assertion of the new filtration bound.

## Homogeneous solid submodules of the same type coincide

If U,V are in H(M) and both lie in E(B)=Filt(B), then U=V.

Indeed, a nonzero U in E(B) has an epimorphism onto B. Since
Hom(U,M/U)=0, this forces Hom(B,M/U)=0. Extension closure in the first
variable gives Hom(V,M/U)=0, so V is contained in U. Interchanging U and V
gives equality.

We also use that E(B) is wide and hence closed under direct summands, and
that the homogeneous type of a nonzero module is unique. Ringel,
*Brick chain filtrations*, arXiv:2411.18427v4, Lemma 9.7 (source bricks5.tex,
lines 1446--1462), records the latter property.

## A prefix-free code for the first homogeneous term

Fix a total order on P. For each nonzero submodule U, define a word w(U)
by listing

    D(U) minus D(rad U),
    D(rad U) minus D(rad^2 U),
    ...

in that order, sorting the elements in each displayed set by the fixed
total order. Thus w(U) has length length(U), and each member of D(U)
appears exactly once.

We claim that the words w(U), for U in H(M), are prefix-free.

Suppose w(U) is a prefix of w(V). Then D(U) is contained in D(V), so
U is contained in V. Put a=length(V/rad V).

If length(U)>=a, the word w(U) contains the entire first layer of w(V).
Consequently D(U) union D(rad V)=D(V), so U+rad V=V. The radical of a
finite-length module is superfluous: any proper U is contained in a
maximal submodule, which also contains rad V. Hence U=V.

If length(U)<a, then D(U) is contained in D(V) minus D(rad V), whence
U intersects rad V trivially. The map U -> V/rad V is injective and its
image is a direct summand of the semisimple module V/rad V. Composing
V -> V/rad V with a retraction onto that image gives a retraction V -> U.
Thus U is a nonzero direct summand of V.

Write V in E(B). Since E(B) is closed under summands, U also lies in E(B).
The preceding same-type argument gives U=V, which contradicts
length(U)<a<=length(V). Thus the proper-prefix case is impossible.

## Counting and induction

There are m! permutations of P. A word w(U) occurs as a prefix of exactly
(m-length(U))! of these permutations. Prefix-freeness makes these sets of
permutations disjoint. This proves the asserted weighted inequality.

Let f(M) denote the number of brick chain filtrations, with f(0)=1.
The first nonzero term of any such filtration lies in H(M), because
the forward Hom vanishings give Hom(U,M/U)=0. After removing that term
one obtains a brick chain filtration of M/U. Therefore

    f(M) <= sum over U in H(M) of f(M/U).

Every quotient M/U again has distributive submodule lattice, because its
lattice is the interval [U,M] in L(M). Induction on m and the weighted
inequality yield f(M)<=m!.

The same argument gives an explicit injection into permutations: write
w(U) for the first term, then recursively encode the quotient using the
remaining coordinates P minus D(U). The interval [U,M] is the ideal
lattice of the induced poset on those coordinates. Prefix-freeness
recovers the first term, and induction recovers the rest.

A multiplicity-free module has a distributive submodule lattice: its
submodules are determined by their sets of simple composition factors,
and sum and intersection correspond to union and intersection. Thus the
old claim 40 is subsumed, not a separate prerequisite.

## Multiplicities of indecomposable summands do not change the filtration theory

There is a second, independent structural reduction. If add(M)=add(N),
then M and N have the same ordered brick types of brick chain filtrations.
Type uniqueness therefore gives a bijection of their filtrations.
Their filtration counts and minimum filtration lengths are equal.

Here add(M) consists of direct summands of finite direct sums of M.
Choose positive integers r,s with N a summand of M^r and M a summand
of N^s. A filtration of M of type (B_1,...,B_t) is given by torsion parts
for T_i=T(B_1,...,B_i). On M^r these give the direct powers of its terms.
Restriction to N gives a filtration whose factors belong to E(B_i),
possibly with zero factors. None is zero: if
t_{T_i}(N)=t_{T_{i-1}}(N), additivity and restriction to the summand M of
N^s would imply the same equality on M, a contradiction. This constructs
the same type on N. Reverse the roles for the converse.

The input is Ringel's uniqueness by type (Section 2.2) and direct-summand
restriction (Section 10.4, lines 1539--1582), together with additivity of
torsion radicals. This is an elementary consequence, not a claim of a new
literature-independent mechanism.

In particular, if the basic module obtained from M by keeping one copy of
each indecomposable summand is distributive and has length b, then M has at
most b! brick chain filtrations, regardless of the summand multiplicities.

## Remaining boundary

Distributivity provides labels for individual composition-factor
occurrences that simultaneously respect sums, intersections, and radicals.
The general case lacks this common labeling. This proof does not establish
the universal factorial conjecture, nor the weighted inequality for all
modules. It identifies a precise sufficient structure and allows repeated
composition factors within it.

## Canonical implications

Strengthen claim 40 to the distributive-module weighted foundation and
factorial theorem. Retain its old multiplicity-free proof as historical
evidence. The general Artin-algebra factorial conjecture remains open.
