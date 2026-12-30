# Selecting a basis of labels by length and absolute weight

Date: 2026-12-20T07:48:03+09:00
Agent: OpenAI Codex, lead.
Status: proved/agent, pending owner check.

Use the [minimum model](../CLAIMS.md#71-the-equal-class-test-in-a-lower-torsion-interval)
over an algebraically closed field with cut (t,f), strict separator θ
and rank n. Use ordinary composition vectors and write

    d(X)=dimₖ X,       p(X)=|θ[X]|,       c_r(X)=max(p(X),r d(X))

for r>0. Labels are the relative simples of t (positive) and f
(negative). Within each sign call X a predecessor of Y if X is
a proper positive quotient of Y or a proper negative submodule of Y,
using the appropriate alternative. Then d(X)<d(Y) and p(X)>p(Y).

## A test for a vanishing product

Suppose U is a sufficiently long negative label and P a sufficiently
long positive one. Suppose a:U→P and ξ∈Ext¹(P,U) are nonzero and
a*ξ=0, writing a* for pullback. Equivalently the pushout is zero,
by [trace injectivity](2026-12-20-050812-independent-entries-in-the-trace-pairing-of-two-bricks.md).
Interchange the sides by duality so that d(U)<d(P), possible by
the monic or epic test. Then

* p(U)>p(P),
* U has a successor of dimension strictly less than d(P),
* P has a predecessor of absolute weight strictly less than p(U).

All uses of equal class below can be made on restriction from a fixed
stage with simples in K. Indeed all sufficiently long labels admit
this stage. Their maps, and the extensions of a positive by a negative,
lift by the [stage tests](2026-12-16-094454-simultaneous-gaps-in-size-and-weight-and-nesting-of-largest-stages.md).
Thus the kernels and cokernels of maps between these labels are
in K too. In particular equal class applies to these objects in
either orientation, also when using duality.

Write 0→U→E→P→0 for the sequence of ξ. If E∈t, the vanishing
pushout gives a second independent map E→P and every nonzero map
to P is onto. A general member of the resulting pencil has kernel
isomorphic to U. In fact at the given projection the kernel is U,
and on a neighborhood the kernel has the same class. It receives
a nonzero map from U. The Hom dimension is one near the given
projection by semicontinuity and the map stays invertible on a
neighborhood, by choosing a regular local generator of this line.
The dual [pencil calculation](2026-12-16-093848-pencils-of-quotients-and-joint-injectivity-across-a-wall.md#the-pencil-calculation)
would give [U]=m[P] for some m≥0, impossible. Since a nonsplit
middle belongs to t or f, E∈f and p(U)>p(P).

If E is a negative label, every nonzero map U→E is monic with
cokernel in t of class [P], hence with cokernel P. Indeed a nonzero
map from that cokernel to P must be onto. The pencil calculation
gives hom(U,E)=1, again by the opposite signs. But the vanishing
pullback gives a lift of a independent of the inclusion. Thus E is
not a label. A shortest nonzero f-quotient V is a proper quotient
and a negative label. The composite U→V is nonzero, hence monic
and proper by nonsplitting. So V/U is a nonzero proper quotient of
P in t, of weight p(U)−p(V)<p(U). A final positive label in a
filtration of V/U supplies the required predecessor.

It remains to find a successor of U. If there is none shorter than
P then every nonzero map b:U→P has positive label cokernel. Indeed
it is monic. If its cokernel has a nonzero proper submodule in t,
the preimage W is a proper submodule of P in f. A shortest nonzero
f-quotient of W is a negative label and receives a nonzero map
from U since W/U∈t. This map is monic. An isomorphism would split
U off W, impossible since W/U is nonzero in t. This proves the
assertion on cokernels.

Thus these cokernels are all isomorphic to C=P/aU by equal class
and epicity of maps between positives. The pencil argument now
gives hom(U,P)=1. It also follows that Ext¹(C,U) has dimension one.
The given sequence with middle P is nonsplit, and if its class
can vary in a line with independent direction then on a neighborhood
of this class the middle remains isomorphic to P. Indeed realize
the family on a fixed vector space by varying the off-diagonal
block of the action. Use the same semicontinuity argument with
source P, now for the middle term. The unique embedding up to scalar
and brickness of C make all these extension classes proportional.
This contradiction proves the dimension assertion. Consequently
the map Ext¹(C,U)→Ext¹(P,U) is zero as it kills the given class.
Exactness gives injectivity of pullback along a, a contradiction.
This proves the test.

## Greedy selection

Order all labels by increasing c_r with arbitrary tie breaking.
Select a label whenever its vector increases the rank over ℚ of
the preceding vectors. This selects n labels since the ordinary
simples occur. For small r the selected labels are all arbitrarily
long, uniformly in tie breaking. Indeed arbitrarily long tails span
by [tail generation](2026-12-13-050212-long-labels-generate-each-stage-lattice-and-repair-the-rank-comparison.md).
Choose a fixed basis from labels of p<ε, then decrease r to bring
the entire basis below cost ε. Use finiteness at bounded dimension
and strict separation.

No two selected labels of one sign are comparable. If X precedes
Y in the label order of its sign, the difference [Y]−[X] is
represented by a module on the opposite side with

    d=d(Y)−d(X),          p=p(X)−p(Y).

It has a filtration by labels on that side, each of cost strictly
less than max(c_r(X),c_r(Y)). Thus whichever of the two labels
occurs last in the selection order must be skipped. In particular
each selected sign is a semibrick.

For selected U,P the vanishing-product test is impossible. In its
orientation, if p(U)≥r d(P), a successor V of U shorter than P has
c_r(V)<c_r(U) and all label factors representing the difference
also have strictly lower cost. Hence U is skipped. If p(U)<r d(P)
a predecessor of P of weight less than p(U) similarly makes P
skipped. This argument also permits equality at the switch.

## A moving list generating the integral lattice

For each label X let D(X) be the least dimension of a successor
and W(X) the least p of a predecessor. Use infinity for an empty
minimum. Define

    I(X) = [p(X)/D(X), W(X)/d(X)].

The interval has p(X)/d(X) in its interior. In particular every
label occurs. Choose r off the countable set of finite endpoints,
and keep precisely the X with r∈I(X). The greedy basis is included.
Indeed failure of the lower bound supplies a successor with it
and all the factors of the difference strictly cheaper than X.
Failure of the upper bound similarly supplies a predecessor.

In fact for any c>0 the kept labels of cost ≤c generate over ℤ
all labels of cost ≤c, by the same differences and induction
over the finite sublevel. So the whole list generates the full
lattice. There are no comparable labels of one sign on the list.
Indeed for X a predecessor of Y,

    W(Y)/d(Y) ≤ p(X)/d(Y) ≤ p(X)/D(X).

All labels on the list become arbitrarily long as r decreases to
zero since every fixed label has a successor. Thus for all small r
the list consists of two semibricks in K of nonsimple labels.
Each semibrick has at most n−1 elements by
[Claim 71](../CLAIMS.md#71-the-equal-class-test-in-a-lower-torsion-interval).
The list has between n and 2n−2 elements.

Whenever there is a zero product as in the test, in its orientation
we have strict separation

    W(P)/d(P) < p(U)/d(P) < p(U)/D(U).

This also proves the product assertion for any pair of opposite
signs whose **closed** intervals meet, sufficiently far along
the labels. The arguments and intervals work with any positive
additive length on ordinary modules in place of d. All strict
dimension comparisons obtained from proper monomorphisms and
epimorphisms remain strict.

## Dimensions, kernels and middles

For any sufficiently long pair U,P with intersecting intervals,
both hom(U,P) and ext¹(P,U) are at most one. Every nonsplit
extension middle is a brick. The nonzero kernel or cokernel of
any nonzero U→P is a brick too. This applies also to the greedy
basis with arbitrary tie breaking at the endpoints.

Indeed compare two nonzero extension classes by a nonzero map
of their middle terms, using equal class. The composite from the
first U to the second P must vanish, since it lifts to the second
middle. Hence there are induced scalar maps of both ends. They
cannot both vanish by Hom(P,U)=0, and they identify the two classes
up to scalar. For identical sequences this gives brickness.

After duality if necessary let a,b:U→P be nonzero monomorphisms.
For any nonzero map P/aU→P/bU, the composite from P has boundary
in Ext¹(P,U) for the sequence of b killed by pullback along a.
Thus the boundary vanishes. The composite lifts to a nonzero
scalar endomorphism of P. Hence bU=aU and a,b are proportional,
and for a=b we obtain brickness. Equal class supplies the map.

These bounds do not require that the two signs be simple modules
over any common stage. They leave open how to control relations
among the kept vectors as r varies.
