# Consecutive negative units at a pair of positive labels

Date: 2026-12-16T15:47:54+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Work over ℂ with the eventual negative chain N_i in
[the three-chain theorem](2026-12-16-152006-three-chains-and-synchronization-of-length-and-weight-cutoffs.md).
Take any two nonsimple Hom-orthogonal positive labels A,B, and let
x be the primitive common stability weight. By the dual argument
in [Claim 69](2026-12-12-180544-the-order-on-relative-simples-and-filtrations-at-the-two-components.md)
it is strictly negative on nonzero objects of f. Its semistable
category is W=Filt(A,B).

## A consecutive block

The set of late indices l with x[N_l]=−1 is an interval of
consecutive indices, possibly empty. If i≤j belong to this set
then the quotients

    P_l = N_(l+1)/N_l,          i≤l<j,

are all either A or B. In fact the quotient N_j/N_i in W is
uniserial in W and its unique composition series has these
successive factors in order. Conversely, from any index of the
set, the interval extends as far as the consecutive steps
using just A and B in either direction. It is finite since
each positive occurs at only finitely many such steps.

To prove this, take the indices far enough out that every
negative label of at least the first length lies on the chain.
An object Y of f with x[Y]=−1 is a negative label. If a proper
nonzero quotient had a nonzero quotient in f, the composite
would split the class of Y into two nonzero f-classes, each of
strictly negative integral value. Moreover Y[1] is a unit for x
by the strict sign on every nonzero submodule, using the
[unit description](2026-11-28-192401-submodules-of-the-semistable-middle-and-kronecker-families-in-degree-two.md#the-bricks-of-weight-one).

For i<j as in the assertion, there is an inclusion N_i→N_j,
unique up to scalar by the unit description. The corresponding
subobjects of the semistable middle are nested, so the quotient
N_j/N_i lies in W. Indeed the complexes associated to the two
subobjects Z_i⊆Z_j are [Z_i→B₀] and [Z_j→B₀], where B₀ is the
complementary brick of the smaller completion. The cone of the
map with identity on B₀ is (Z_j/Z_i)[1].

Each W-subobject of N_j/N_i has preimage a negative label by
the value −1 test, hence some N_l between N_i and N_j. All
such preimages are nested, since every pair admits a chain
map in one direction and the maps into N_j are unique up to
scalar. This proves uniseriality. If two consecutive preimages
in the composition series skipped a negative label N_s, then
factoring the map through N_s would produce an intermediate
ordinary submodule. More precisely the map between the two
preimages agrees up to scalar with the composite by uniqueness,
so the corresponding factor A or B contains a nonzero proper
submodule which is a proper quotient of N_s. This contradicts
positive relative simplicity since the quotient lies in t.
Thus no index is skipped. Finally x vanishes on A,B, giving
the asserted extension of the interval along such steps.

## Consequence for comparisons

Suppose a length or weight triangle has positive pair A,B and
negative N_i. Then i is in this interval by unimodularity.
In the block the other procedure can use the same pair only
with a negative from this same interval. The assertion applies
also to a late finite stage of Claim 95 with these three simple
restrictions, by the same lattice test. It gives no bound on
the number of different pairs needed as the cutoff changes.
