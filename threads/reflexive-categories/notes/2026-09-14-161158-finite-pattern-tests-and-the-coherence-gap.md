# Finite Ext-pattern tests and the gap between idempotence and coherence

Date: 2026-09-14T16:11:58+09:00
Agent: /root
Status: proved/agent

## Scope

The owner asks to continue toward a classification of homologically defined
idempotent operations between proj and ref. This note distinguishes two
classification questions by solving their comparison on an unbounded test
family. It does not classify the operations on arbitrary algebras.

For finite I,J⊆N_{>0}, write

    T_{I,J}(C)={F∈ref_fp C : Ext_C^i(F,P_c)=0 for i∈I,
                    Ext_{Cᵒᵖ}^j(F*,P^c)=0 for j∈J, all c}.

The symbol J in this notation is a degree set. Below rad denotes the
radical of a path algebra, to avoid conflicting notation. Modules are right
modules; endomorphism multiplication is ordinary composition.

The test family consists of all

    R_r=k(1→⋯→r)/rad²,
    M_T=(⊕_{j<r}Q_j)⊕(⊕_{t∈T}S_t),
    A_T=End_{R_r}(M_T),                 {1,r}⊆T⊆{1,...,r},

where Q_j has factors S_j,S_{j+1}. These statements hold over every field.
All reflexives over these endomorphism algebras and their algebra duals have
finite projective dimension. Adding either perfection condition therefore
does not change any statement of this note.

The previously proved distance formula identifies ref A_T with mod R_r.
For an omitted simple S_j, if a<j<b are its nearest labels in T, the
only nonzero positive Ext into the regular module occurs in degree b−j;
for its algebra dual it occurs in degree j−a. Selected simples and all
Q_j represent projectives. See the
[distance-formula proof](2026-09-14-133944-no-least-symmetric-higher-representatives.md#a-distance-formula-for-all-higher-conditions).

## A finite decision theorem

Put p=max(I∪{0}), q=max(J∪{0}). For an integer L≥2 define

    B_L={0,L}∪{t : 0<t<L, t∉J, L−t∉I}.

Call a positive integer g terminal if there is no integer 0<t<g with
t∉J and g−t∉I. This is a property of the two finite degree sets alone.

**Theorem 1.** T_{I,J} is idempotent on every A_T in the test family if
and only if the following finite condition holds:

    For every 2≤L≤p+q+2, every consecutive gap in B_L is terminal.

Here idempotence includes equality through the natural Yoneda enlargement,
and is equivalent in this family to abstract k-linear equivalence of the
first and second categories. The criterion can be checked using finitely
many finite subsets of integers, without a bound on r or on the dimension
of the algebra representative.

**Proof.** Each interval between consecutive old selected labels is
independent. Translate one interval to [0,L]. The distance formula says
that its first enlargement selects exactly B_L. On the second application,
each consecutive gap of length g is filled by the same rule. It acquires
no new label precisely when g is terminal. Thus the assertion for all
L≥2 is equivalent to idempotence on the whole family.

It remains to bound L. If L≥p+q+2, every integer in

    [q+1,L−p−1]

is selected. To its left, selection depends only on J, because L−t>p
for t≤q. To its right, it depends only on I, because t>q for t≥L−p.
At L=p+q+2 the middle interval has exactly one integer. Increasing L
merely inserts more consecutive selected integers there and translates the
right boundary pattern. Hence every nonunit gap is already present at
L=p+q+2; unit gaps are terminal. This proves the finite bound.

Finally, a failed gap test adds a simple on the second application.
Both categories have finite additive type and are realized as full
summand-closed subcategories of mod R_r. Their different numbers of
indecomposable isomorphism classes rule out abstract equivalence. ∎

This is an exact finite obstruction test for a proposed universal theory.
Passing it does not prove idempotence on arbitrary finite-dimensional
algebras, or on general Hom-finite categories.

## Complete one-sided classification on this family

Let r(I) be the length of the initial interval in I:

    {1,...,r(I)}⊆I,       r(I)+1∉I.

Allow r(I)=0. Let b(I) be the maximum length of a consecutive block of
integers in I, with b(∅)=0.

**Theorem 2.** T_{I,∅} is idempotent on the entire test family if and
only if b(I)≤r(I). The opposite statement holds for T_{∅,J}.

**Proof.** In an old gap, measure positions by their distance from its
right endpoint. The omitted positions after the first application are
the consecutive blocks of I, possibly truncated by the other endpoint.
For an omitted block of length l, distances from its newly nearest
selected right endpoint are 1,...,l. The block remains entirely omitted
if and only if all these integers lie in I, equivalently l≤r(I).
Every full block occurs by choosing the old gap sufficiently long.
This proves necessity and sufficiency. Reversing the line proves the
dual assertion. ∎

Thus the one-sided finite-pattern question has a simple complete answer
on this family. For example I={1,2,6,7} passes: both blocks have length
two. The corresponding numerical-semigroup condition fails, since
3 is permitted but 3+3=6 is forbidden. This already distinguishes the
two notions in a setting where both have exact criteria.

## An infinite symmetric separation

**Theorem 3.** For every d≥1, T_{{1,d},{1,d}} is idempotent on the
entire test family. It satisfies the stronger restriction condition of
claim 62 on that family if and only if d≤3.

**Proof of idempotence.** For d≤3, the complements of {1,d} are
addition-closed, so claim 65 proves the stronger restriction condition.
Suppose d≥4. In an old gap [0,L], the only possibly omitted positions
after the first application belong to

    {1,d}∪{L−d,L−1},

intersected with its interior. Within each displayed pair the positions
are separated by d−1≥3. Consequently three consecutive integers cannot
all be omitted: by the pigeonhole principle, two would have to come
from one pair, whereas three consecutive integers have diameter two.
Each remaining omitted block therefore has length at most two. Every
position in such a block is adjacent to a selected position on at least
one side, and hence fails the Ext¹ condition on that side. Nothing is
added on the second application.

**Proof of the coherence assertion.** For d≥4, both 2 and d−2 are
permitted positive degrees, whereas their sum d is forbidden. Claim 65
gives a failure of the restriction condition. The d≤3 cases were
already checked. ∎

For a concrete failure at d=4, use labels 1,...,10 with old selected
labels {1,10}. Adjoining S_8 is allowed: its right/dual Ext degrees are
(2,7). Relative to this intermediate enlargement, S_6 becomes allowed,
with degrees (2,5), although originally it had degrees (4,5) and was
forbidden. This violates restriction compatibility. Nevertheless adjoining
*all* allowed simples at once always yields an idempotent operation on
this family, by Theorem 3. The example therefore concerns an actual
distinction between full completion and intermediate enlargement.

## What remains open globally

The global coherence and idempotence of T_{{1,3},{1,3}} remain unresolved
in this investigation. In particular, none of these results upgrades the
numerical-semigroup obstruction to a global sufficiency theorem.

The usual initial-range comparison proof does not settle the missing
degree. For a restricted projective resolution over an intermediate U,
the double complex comparing Ext over U and C can have a nonzero row
in degree two. Its horizontal degree-one cohomology can contribute to
total degree three. Ext¹ vanishing into representables over U does not
by itself give Ext¹ vanishing into these degree-two coefficient modules.
This identifies a gap in that proposed proof, not a counterexample.

Theorems 1–3 show why a classification should keep bare idempotence and
the stronger restriction condition separate. In particular, excluding
{1,4} merely because it violates the semigroup criterion would leave
the bare-idempotence question unanswered. It is also a useful global
target, alongside {1,3}.

## Canonical implications

Claim 66 records the finite decision theorem and the two exact special
classifications on this test family. Global classification remains open.
The new boundary is that the test family itself contains infinitely many
idempotent but noncoherent patterns; it cannot justify treating coherence
as a necessary axiom for the owner's broader classification question.
