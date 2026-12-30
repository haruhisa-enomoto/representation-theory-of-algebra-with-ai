# A negative two-head A∞ algebra with no positive grading in any coordinates

Date: 2026-11-19T14:37:09+09:00
Agent: /root/transport
Status: proved/agent, not independently audited or owner-checked.

Work over Q unless otherwise specified. This is a proper connective minimal
A∞ source. It is not asserted to be the endpoint return of an inclusion
of two-stage models with directed base and simple factors; the extremal
endpoint theorem in [the directed endpoint construction](2026-11-19-143306-two-higher-return-blocks-and-an-extremal-endpoint.md) excludes such a
realization here because all four blocks receive operations.

## Multiplication and four-argument operation

Use two vertices. At either vertex put one degree-two loop of type 0
and four degree-two arrows of types 1,2,3,4 to the opposite vertex.
Give each vertex and its ordinary unit degree zero. Include every pure
word (one repeated type) of lengths 1 through 5, in degree twice its
length. Their ordinary product is concatenation when the types agree
and total length is at most five. Add two independent degree-four
socle classes at vertex 2, as the values of the words (3,1) and (4,1)
starting at that vertex. All other mixed ordinary products vanish.
This is associative: a word of three positive letters that uses one
of the two extra values is zero however it is parenthesized. Add also
three independent degree-ten socle classes from each vertex to the
other, denoted P_1,P_2,P_3 with the starting vertex understood.

Let m_4 be reduced, vanish unless all arguments have degree two, and
have degree two. For each type i, on the four distinct remaining types
in increasing order give it the value of the pure length-five path
of type i at that starting vertex. This is composable: there are
four swap types in total, so the parity of swaps in the four inputs
equals that of the omitted type. Extend the prescription for the four
swap types as follows, identifying their four-dimensional spaces at
both vertices using the common ordered type labels:

    m_4(x,y,z,w) = (det[x,y,z,w]+(x·z)(y·w)) · (type 0)^5.

This agrees on the increasing quadruple 1,2,3,4. On each of the three
additional type tuples (1,0,2,3), (1,0,2,4), (1,0,3,4) take values
P_1,P_2,P_3 respectively. All other primitive tuples not prescribed
have zero value. Higher operations except m_4 vanish. All outputs
of m_4 lie in the socle. Inserting a positive ordinary product into
it gives zero by input degree. Inserting it into itself gives zero
for the same reason. These observations and ordinary associativity
verify the Stasheff identities with strictly adjoined units.

The three positive types of classes (primitive arrows, their nonzero
ordinary products and the six extra socle outputs) exhaust the basis.
There are no unused primitive generators. Each row of the pure-word
model contributes the unit, five nonconstant loop words, two even-length
words from each swap type on the diagonal, and three odd-length words
from each swap type off the diagonal. The corrections add two to the
second diagonal and three to each cross block. Every class has even
homological degree; thus the Euler matrix and its determinant are

    [[14,15],[15,16]],    det=−1.

The total dimension of the model is sixty.

## Why no positive grading is possible

Consider any compatible positive auxiliary grading, allowing arbitrary
minimal A∞ coordinates fixing the two residue idempotents. It supplies
a multiplicative one-parameter action in the A∞ isomorphism class.
The linear part of that action is an ordinary graded-algebra automorphism.
Each of the five primitive type lines at a fixed starting vertex is
stable under it. For swap arrows this follows intrinsically by multiplying
a tangent vector into the entire degree-eight part at its terminal
vertex. The rank of the resulting linear map equals the number of
nonzero type coordinates: distinct live products are the independent
fifth powers. Thus the rank-one locus is the union of the four lines.
A connected grading torus fixes each of this finite set. The loop at
each vertex is already its whole degree-two Peirce space. The finitely
many possible vertex or type permutations under a coordinate isomorphism
cause no change in the argument.

For the increasing quadruple omitting i, its m_4-component in the
pure i-th fifth power is intrinsic under an A∞ automorphism, up to the
linear changes on its arguments and result. Indeed f_2 is identically
zero on positive even inputs since its homological degree is one and
there is no odd homology. The arity-four change formula consequently
has only the Hochschild coboundary of f_3 in addition to the linear
terms. All three adjacent products in this quadruple are zero: the
extra mixed products are descending. Its two outside f_3 terms
multiply a primitive letter of a type different from i by a degree-
eight class. Neither can have a component along the i-th fifth power.
This proves the asserted invariance, including the case i=0 of the
determinantal four-swap formula.

Write w_i(v) for the weight of the primitive of type i from vertex v.
For each of the five omitted types and each of the two starting
vertices, the sum of the four input weights therefore equals the sum
along the five-letter pure output. Sum the ten equalities. At any
fixed input position and fixed omitted type, the two possible starts
run over both vertices in that position. Each type occurs exactly
once in four of the five input tuples. Thus every w_i(v) appears
four times on the input side. On the output side each appears five
times. Their total sum is zero. This is impossible when all weights
are positive, even after changing coordinates. In particular m_4
cannot be removed, and the positive weight floor(n/2) of the earlier
examples fails already on its primitive degree-ten outputs.

## Fixed rational pairs and a uniform survivor

For nonzero rational swap-arrow vectors x,y in opposite orientations,
m_4(x,y,x,y) has coefficient (x·x)(y·y)>0. The determinant term is
zero on the repeated inputs. Thus the displayed minimal model has no
fixed rational pair whose repeated alternating word survives all its
faces through arity four.

For variable words, fix the reverse arrow b of type 2 and let U be
the three-dimensional forward space on types 1,3,4. The ordinary
products U b and b U both vanish, including the added descending
products, which begin at vertex 2 with type 3 or 4. On any alternating
word with forward letters x_1,…,x_t in U and reverse letters b, all
possible quartic faces are the two ordered forms m_4(x_j,b,x_{j+1},b)
and m_4(b,x_j,b,x_{j+1}). For the displayed model both coefficients
are x_j·x_{j+1}. Thus taking each x_j from the three type vectors
with consecutive choices distinct gives 3·2^(t−1) cycles. Their
classes in Tor_{6t}(S_1,S_1) are independent: projection of the
minimal bar onto words of pure degree-two generators annihilates
every boundary, since every reduced operation outputs degree at
least four. In Q(i) the same proof gives a fixed-pair cycle by taking
x to have coordinates 1,i on types 1,3.

More generally allow arbitrary m_4 values on all four-swap tuples,
keeping this ordinary algebra, the same degree support and no further
operations. Each of the two faces above has values in a single scalar
line since the degree-ten diagonal at each head is one-dimensional.
For a fixed nonzero preceding x the two conditions on the successor
y∈U are linear, hence have a common solution space of dimension at
least one. Choose nonzero successors recursively. This produces a
nonboundary pure word at every length 2t, over any field. Thus changing
these quartic structure constants alone cannot give finite Tor; this
last conclusion does not require the grading obstruction to persist
under an arbitrary modification.

## Strict source if needed

The augmented relative bar-cobar strictification gives a connective
dg algebra quasi-isomorphic to this A∞ algebra. Its positive graded
pieces are locally finite since every primitive has homological degree
at least two and the augmentation ideal is finite-dimensional. The
standard quotient truncation killing terms above degree ten and their
boundaries in degree ten is a finite-dimensional dg algebra with the
same homology, since the source has vanishing homology above ten.
The concrete formulas above specify the smaller minimal source and
the full obstruction. Infinite Tor precludes a finite-global-dimension
counterexample.

In fact this last Tor obstruction covers every minimal A∞ structure
with the specified ordinary product and underlying graded vector space.
Odd-arity operations vanish by parity, arity at least six exceeds the
top degree, and any m_4 with a nonprimitive positive input likewise
exceeds that degree. Hence m_4 on four primitives is the entire available
freedom.
