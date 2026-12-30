# Two approximation operations and their finite orbits

Date: 2026-12-30T15:15:54+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. One rule for going from quotients to subobjects

Take a finite additive family A of finite-dimensional modules over
a finite-dimensional algebra over a field. Finite here means
finitely many indecomposable types up to isomorphism. Families
include summands and isomorphic objects.

Look at short exact sequences

    0 → k ─i→ a ─f→ b → 0,            a,b in A.

Keep a sequence for testing if **every map k→A₀ with A₀ in A
extends across i**. This just says that i is a left A-approximation.

Among submodules X of objects of A keep those for which **every
map X→b lifts along f** in every test sequence. Call the resulting
additive family s(A).

**Start with a quotient-closed family of size n. Repeat s, with
exactly the same rule each time. Every list has size n. By the
n-th step the list is stationary and is the desired submodule-closed
partner.** The inverse uses the opposite rule q. It takes quotients
and exchanges extension of maps with lifting of maps.

There is no changing category in the rule. It involves ordinary
maps and exact sequences, and it works in infinite representation
type. For a general extriangulated category replace short exact
sequences by conflations, submodules by inflation sources and
quotients by deflation targets. We give precise hypotheses below.

## 2. A common parameter in C

Let C be essentially small, idempotent complete and extriangulated,
Hom-finite over a commutative Artinian ring with bilinear extensions.
Write Sub and Q for the two closures under inflation sources and
deflation targets. Use the same rule as §1. In full notation

    s(A) = {x in Sub A |
       C(x,a) → C(x,b) is onto for every conflation k→a→b
       with a,b in A and k→a a left A-approximation},

    q(A) = {y in Q A |
       C(b,y) → C(a,y) is onto for every conflation a→b→c
       with a,b in A and b→c a right A-approximation}.

The definitions make sense for arbitrary additive families. They
give additive, summand-closed families. All closures include the
objects forced by zero. The two operations exchange on taking
opposites.

The fixed points of s are exactly the inflation-closed families.
Indeed for such an A the first term k of any test is in A,
so the test splits. Conversely even A⊆s(A) forces all tests to
split by lifting the identity of b. Thus s(A)=Sub A in that
case. The fixed points of q are dually the deflation-closed
families.

Consider a **nonempty collection of finite additive families**
with the following properties.

1. Both operations stay in the collection.
2. One can get from any member to any other by these operations.
3. Starting at any member, repeated application of s alone
   eventually stops changing the family, and so does repeated
   application of q alone.

No distinguished member or grading is supplied. No cardinality
is prescribed, even for the collection.

**Theorem.** In every such collection there is a unique q-fixed
family T and a unique s-fixed family U. All members have the same
size n. From any member qⁿ gives T and sⁿ gives U. There are at
most 2ⁿ members in the collection.

Taking the q-fixed member gives a bijection onto the finite
deflation-closed families whose biclosed hull has enough projectives.
The inverse takes all words in s,q applied to the given family.
Taking opposites immediately gives the corresponding bijection
for inflation-closed families whose hull has enough injectives.
The matching is the same as for [the canonical
ideals](2026-12-29-195200-closed-subcategories-from-one-ideal-of-the-ambient-category.md#1-read-one-ideal-in-two-directions).

In module categories the hull hypotheses are automatic. For
a basic sum M of the input the hull is the module category
over the quotient algebra by its annihilator, since the regular
module of that quotient embeds in a finite sum of M. The hypotheses
are also automatic at all finite sizes in the [one finite count
setting above the minimum](2026-12-29-093306-one-finite-count-without-ambient-ar-serre-duality.md).

The theorem yields equidistribution by proving just one
parametrization, since its defining three conditions are symmetric.
We will use the structural inputs on hulls and AR duality below.
The proof of the theorem does not use a previous bijection or a
construction of an ideal.

## 3. A symmetry of the tests

For a finite A consider the following conditions.

* In a conflation x→a→z with a in A, if x→a is a left
  A-approximation, then z belongs to A.
* In a conflation x→a→z with a in A, if a→z is a right
  A-approximation, then x belongs to A.

**Lemma.** The two conditions are equivalent.

Suppose the second holds and take a conflation as in the first.
Append a right A-approximation to a→z to obtain a deflation
b→z with b in A, now a right A-approximation. Such approximations
exist by Hom-finiteness and finiteness of A. The first term y
of this new conflation belongs to A. The inclusion a→b and the
identity of z give a morphism of conflations

    x → a → z
    ↓   ↓   ║
    y → b → z.

The first vertical map extends over a since y is in A. Thus
pushing forward the upper extension along it gives zero. This
is the lower extension, so z is a summand of b. Duality proves
the other implication. ∎

Both conditions hold for any family closed in either direction.
We shall use them only on the families appearing in the proof,
and refer to them as the approximation conditions.

For a biclosed hull B the tests on a family A contained in B
are identical in C and B. Indeed all the conflations used have
middle term in B. The same holds for Sub A and Q A. This
observation applies even to intermediate families with neither
ordinary closure property.

## 4. The four identities

Take a hull B with enough projectives P and injectives N of
finite type, with AR–Serre duality. Write

    L,R : B → V,           L=π⁺,       R=τπ⁻.

Here L is projection modulo N and R is projection modulo P
followed by AR translation. Use the relative
structures
on the two quotients, which [AR translation
identifies](2026-12-29-151858-categorical-equidistribution-by-exact-ar-translation.md#the-exact-equivalence-and-its-hypotheses).
This last exactness input is He–Pan, Theorem 4.2 and Corollary
4.5, with the hypotheses checked in the linked notes. Both
projections are full and dense. For L keep the conflations
lifting maps from N, and for R those extending maps to P.
In each case the objects removed are projective-injective for
the retained conflations and every quotient conflation lifts
up to isomorphism.

For a finite family A in V satisfying the approximation conditions,
both full inverse images satisfy them, and

    s(R⁻¹ A) = R⁻¹ s(A),          q(L⁻¹ A) = L⁻¹ q(A),           (1)
    s(L⁻¹ A) = R⁻¹ A,             q(R⁻¹ A) = L⁻¹ A.              (2)

In each pair it suffices to prove the first equality.

**Passing the tests through a projection.** Put E=R⁻¹A.
A conflation x→a→b with a in E and x→a a left E-approximation
automatically extends maps to P. It descends, and the approximation
condition descends by fullness. Conversely a lift of a conflation
of this kind downstairs satisfies the approximation condition
upstairs. Lift a factorization modulo [P]. The error factors
through P and extends across the first map. Thus the first
condition of §3 passes between A and E in both directions.
The argument for L uses the second condition. In particular
an inverse image satisfies the approximation conditions exactly
when A does.

In these tests, lifting a given map through a→b can be checked
after R. The error through P lifts by projectivity. Finally

    Sub E = R⁻¹ Sub A.

For an arbitrary inflation into E append a left P-approximation
to make it relative without leaving E. Conversely lift a
relative conflation with prescribed first term, noting that
the middle term lies in E whenever its image belongs to A.
This gives (1). In fact (1) holds without the approximation
conditions on A.

**Exchanging the projections.** Put D₀=L⁻¹A. Every y in B
admits an inflation y→a into D₀ which is a left D₀-approximation.
Indeed D₀ contains N and is finite, so append an approximation
to an inflation into N. Its third term belongs to D₀ by §3.

Write 𝔼⁰(x,y) for those B-extensions killed by pushing forward
along every map from y to D₀. The defining test for s(D₀) gives

    x ∈ s(D₀)    ⇔    𝔼⁰(x,−)=0.

In fact every test extension has this vanishing under pushforward.
Conversely a class in 𝔼⁰(x,y) is killed by the preceding
approximation y→a. Hence it is a pullback of that test extension
by some map x→b to its third term. Lifting that map kills the
class. The subobject condition on x is automatic since N⊆D₀.

Now AR duality is the natural pairing

    D𝔼_B(x,y) ≅ V(Ly,Rx).

The dual of 𝔼⁰(x,y) is V(Ly,Rx) modulo maps through A, since
L is full and D₀ is the full inverse image. Vanishing for all
y is equivalent to Rx belonging to A, by testing the identity
of Rx. This proves (2). ∎

## 5. The proof by binary strings

Start with a finite deflation-closed T of size n with B=H(T)
having enough projectives. We prove the following stronger
description. All words in s,q applied to T are finite families
of size n, inside B, with the approximation conditions. There is
a surjection onto this collection from the binary strings of a
fixed length d≤n, with

    all zeros  ↦  T,
    s           changes the first 0 to 1,
    q           changes the first 1 to 0.

Scan from the left. If the indicated digit is absent do nothing.
Some strings can give the same family.

Here are the structural inputs for the induction. The [hull
theorem](2026-12-29-093306-recovering-ar-serre-duality-inside-a-hull-from-deflations.md)
gives all hypotheses of §4. We have N⊆T since B=Sub T.
The [relative basis
calculation](2026-12-29-113619-relative-ar-translation-on-a-finite-subcategory-and-its-kernel.md)
gives equal boundary sizes r=|ind P|=|ind N|. Finally T′=LT
is deflation-closed in V, has size n−r and has a hull with
enough projectives by [restriction of
defects](2026-12-29-113619-recursion-by-restriction-of-the-defect-category.md#1-restricting-defects).
The last input handles infinite type. It uses only the quotient
of a generator of the defect class by the trace from N.

If r=0 then B is forced by zero on either side. T=B is fixed
by both operations and we take the empty string. If r>0, use
the inductive collection for T′. For each of its families A
use both full inverse images

    0w  ↦  L⁻¹ A,               1w  ↦  R⁻¹ A,

where w labels A. They have size n and satisfy the approximation
conditions by §4. The tests in the smaller hull are exactly the
tests in V by §3. Equations (1) and (2) now give precisely the
two string operations. The all-zero string gives T.

Any string can be reached from any other. Prescribe the last
digit first, by repeating one operation d times to make the
string constant. Then set the first d−1 digits by induction.
In this second part omit instructions acting trivially on the
prefix, so the prescribed last digit is never touched. This also
proves that every indicated inverse image is reached from T.
The length bound follows by induction since r≥1 at each step.

It follows that the whole collection satisfies §2, with sⁿ
constant at the all-one family and qⁿ constant at T. These
are the unique fixed points of the respective maps. The
all-one family is the usual partner by the rule of lifting back
through R after projecting by L.

Conversely let a collection satisfy the three conditions of §2.
It contains a q-fixed T and an s-fixed U by stationarity. Hulls
can only decrease along either operation, so mutual reachability
gives a common hull B. We have

    B = Sub T = Q U.

Thus B has enough projectives and injectives by the [finite
generator argument](2026-12-29-093306-recovering-ar-serre-duality-inside-a-hull-from-deflations.md#1-defects-and-projectives).
The collection is precisely the orbit of T by mutual reachability
and stability. The preceding proof applies, giving all the
assertions. ∎

## 6. Exactly which strings coincide

One can shorten the strings in §5. Stop at the first depth d at
which the current deflation-closed family is its entire hull.
That family is fixed by both operations. Write Bᵢ for the hulls,
Vᵢ for the reductions of Bᵢ and Lᵢ,Rᵢ for the projections.
At each depth i<d the next hull Bᵢ₊₁ lies in Vᵢ.

Cut the string into blocks, ending a block just after the i-th
choice when Bᵢ₊₁ is a **proper** subcategory of Vᵢ, with choices
numbered from zero. The last choice always ends a block. Indeed
if its next hull were all of Vᵢ then the current family, being
the complete Lᵢ-preimage of that full next family, would be
all of Bᵢ already.

**Theorem.** Two strings give the same additive family exactly
when each block has the same number of ones in them. In
particular if the block lengths are m₁,…,mᵣ, the collection
identifies with the product

    {0,…,m₁} × ⋯ × {0,…,mᵣ}.                                    (3)

The empty product is a singleton. The rule s increases the
first coordinate below its maximum by one. The rule q decreases
the first positive coordinate by one. The two closed families
are the two opposite extremes. In particular the collection has
exactly ∏(mᵢ+1) members. The product description does not
assert that s and q give all edges in a product of chains.

**Proof.** When Bᵢ₊₁=Vᵢ the two successive projections satisfy

    Rᵢ₊₁ Lᵢ ≅ Lᵢ₊₁ Rᵢ.

Indeed the relative boundary
calculation
identifies the projectives of Vᵢ with Lᵢ Pᵢ, its injectives with
Rᵢ Nᵢ and its translation with the equivalence induced by the
one for Bᵢ. Thus both composites are induced by that equivalence
modulo both old boundaries. Swapping 01 with 10 inside a block
leaves the inverse image unchanged.

Sort every block with ones first. Two equal families with
different sorted strings would still be equal after cancelling
the common initial choices by density. Say at the first difference
one string has 1 and the other 0. The first family at this depth
contains all projectives, since it is a full R-preimage. The
other string has only zeros to the end of this block. Its
successive L-images therefore contain all projectives of each
next reduction, since L takes the projectives onto those of the
reduction and the intervening hulls are full. At the end the
proper next hull would contain every projective of that reduction.
This is impossible since there are enough projectives and the
hull is closed under deflation targets. Thus the sorted strings
coincide. The action on the counts follows immediately. ∎

Here is a useful intrinsic consequence. Two families in a given
collection with coordinates differing by one in any single block
have a common description by a change of a single letter, even
away from the edges traversed by s or q. Sorting the block
explains why changes at different places within it are redundant.

## 7. A square of ordinary families

In representations of 1→2→3→4 use interval notation. The following
table gives the generators of four additive families of size six.

    word   indecomposables                  s       q
     00    1,12,13,14, 2,23                10      00
     10    4,34,24,14, 1,12                11      00
     01    1,12,13,14, 3,23                11      00
     11    4,34,24,14, 2,12                11      01

Here is the calculation. Deleting injectives leaves the intervals
supported on 2→3→4, with their usual structure. Maps from
injectives to these intervals vanish. Thus their Hom spaces
survive, and their usual extensions are all relative and
supported there. For the family at 00 the remaining objects are
2,23. Their hull is the representation category on 2→3. They
are its injectives, with partner 3,23. The next hull is zero
inside the nonzero reduction of that category, so both cuts
are proper. L-preimages restore all intervals starting at 1.
R-preimages shift the surviving intervals back one place and
restore all intervals ending at 4. Indeed for [a,b] with b<4
the almost split sequence starts at [a+1,b+1], with middle
[a,b+1] ⊕ [a+1,b] omitting an empty interval. This follows
by factoring non-retractions using the interval Hom formula.

The family at 10 is neither closed under subobjects nor under
quotients. For instance 12 has subobject 2, and 14 has quotient
13. Starting there, q stops at 00 and s stops at 11. Starting
at 01 gives exactly the same two answers.

For a block of length two instead take all intervals except 3
on 1→2→3. The reduced family 2,23 has full hull on 2→3.
The last cut is proper. The strings 10 and 01 both omit just
2, so the collection has three members, omitting 3, 2 or 1.

## Canonical implications

Two fixed operations on additive families give the matching
in either direction in at most the number of indecomposable
types of the input. The common parameter can be taken to be
an entire collection in §2, before choosing any member.
The product formula (3) determines its shape and cardinality.
All tests defining the parameter take place in C. The proof
uses the hull theorem, relative deletion and AR duality.
