# One Dynkin recurrence for image-closed supports and pretorsion pairs

Date: 2026-12-31T17:54:11+09:00
Agent: Codex (constructing agent)
Status: proved/agent, not independently audited or owner-checked

This addresses enumeration O5 for all orientations of D and E.
The transfer uses a set of positive roots in each direction and, for
pretorsion, one bit per vertex. Its output polynomial counts either
image-closed supports by size or pretorsion pairs by middle size.
It needs no list of lattice elements or tests on morphism matrices.
No polynomial running time in the rank is claimed.

## Two seeds in the same counting problem

Use an ordinary Dynkin path algebra over any field and identify additive
summand-closed subcategories with indecomposable supports. For a
quotient-closed T put M=sp(T), the set of splitting projectives. We
also write a set for the sum of its representatives. For any seed B
form the family

    Z = T ∩ S,   S submodule-closed,   B ⊆ S,                    (1)

counting **distinct** Z. Sum the polynomial in q^|Z| over T.

* B=M gives R_I. Indeed Z is image-closed and Gen Z=T as M generates
  T. Conversely an image-closed Z determines T=Gen Z, must contain
  M by splitting, and is T ∩ Sub Z.
* B=τM (discard zero translates) gives the pretorsion polynomial.
  By [pretorsion-partner:37](../../pretorsion-partner/notes/2026-07-20-195318-seeded-ar-partners-and-fixed-half-irreducibles.md)
  each partner contains B and is determined by its middle. Conversely
  S in (1) gives the partner {X : t_T(X) in S}, with this same middle,
  by the seeded formula applied to S.

The latter S need not itself be a partner. Counting all choices of S
would introduce multiplicities on both sides.

## The recurrence

Read any adapted projective-first AR linear extension, writing the
orbit label i of each module as a simple reflection s_i. By
[image-closed:56, §§3–6](../../image-closed/notes/2026-07-20-195957-two-sorting-antimatroid-join-and-frontier.md)
the missing positions of T are left-sorted, and missing positions of S
are right-sorted. The finite-field identification extends to any field
by [op-invariance:32](../../op-invariance/notes/2026-09-12-224139-finite-ar-reconstruction-and-enomoto-question-audit.md)
as in Claim 26. The preceding occurrence of a label is the translate
of the current object, with absence meaning projective.

At each cut keep two subsets L,R of positive roots. L runs left to
right from ∅ and R right to left from ∅. For either incoming subset U
the omission flag x=1 is allowed only if α_i is absent from U. Keeping
(x=0) is always legal before applying the constraints below. The outgoing
set is

    g_i(U,x) = {α_i} ∪ (s_i U if x=1, else U).

Indeed on the left U consists of the simple root from every earlier
position reflected successively in the omitted subsequent positions.
When proposing a new omission, all earlier position tests stay reduced
iff none of those positive roots becomes negative, i.e. none equals
α_i. This is exactly the all-position criterion (28) and the bridge
test (23) of the cited note. Reversal gives the other direction.
In particular a kept left position where omission was legal represents
a summand of M, because this same test uses only the earlier positions
even in the final word.

Use x for the left omission, y for the right omission, and u for the
indicator that x=0 and left omission was legal. Set the seed flag b
at the position as follows.

* Image mode uses b=u.
* Pretorsion mode uses u at the next occurrence of i, default zero.
  This needs a vector of n bits running right to left from zero.
  Read bit i for b and replace it by the current u. The final bits
  on the far left have no constraint.

If b=1 require y=0. If b=0 and x=1 take y=1 whenever right omission
is legal, and y=0 otherwise. If b=0 and x=0 take either legal choice.
Give the step weight q when x=y=0 and 1 otherwise.

Explicitly, index vectors by cut states (L,R,bits), omitting bits in
image mode. Start with value 1 on every state with L=∅ and zero
elsewhere. At letter i add the previous value times the step weight
from state A to state C for each allowed flag pair, using L_A and R_C
as the incoming sets. Require L_C=g_i(L_A,x), R_A=g_i(R_C,y) and
the indicated update from bits_C to bits_A. Sum the final values
with R=∅ and incoming bits zero. These are local matrices depending
only on the diagram, letter and mode. Thus in type D, for example,
one can use successive copies of the projective slice in reverse
topological order, retaining just the existing levels of each orbit
given by Claim 26.

## Why each middle has weight one before grading

Given (1), the largest feasible right deletion avoiding B ∪ Z is the
complement of Sub(B ∪ Z). It contains every required deletion in T
since Sub(B ∪ Z) ⊆ S. The reverse greedy scan of the cited sorting
theorem obtains this largest deletion. At positions of T its choices
are exactly prescribed by Z. Outside T it does precisely what the
recurrence requires. Conversely every walk gives a pair T,S satisfying
(1), and by induction in reverse order it uses the greedy choices for
its Z. Given the flags, both root sets and all bits are uniquely
determined from their respective incoming boundaries. Thus neither
the projection to Z nor the two directions multiply the weight.
This proves the recurrence, including its specializations at q=1.
