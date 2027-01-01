# One marked vertex for every hereditary algebra of type D

Date: 2026-12-31T22:06:33+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Use finite right modules over C. For any orientation of D_n
and any source or sink i, the wides whose semibrick uses i
without including S_i have a symmetric Boolean decomposition
(SBD) about n/2. Consequently the attachment of
[Claim 54](2026-12-22-233601-attaching-a-type-a-path-at-a-sink-or-source.md)
works with D as well as A.

## The two forbidden intervals

In the Weyl group use absolute order, defined by additivity of
reflection length. Write NC(c) for [1,c] with c a Coxeter element.
For any reflection t put

    P(c,t) = NC(c) ∖ ([1,tc] ∪ [t,c]).

These intervals are disjoint. Indeed if t ≤ tc then tc = t u
with u of length n−2, impossible.

Here is the translation, also useful for E. Use Ingalls–Thomas
[arXiv:math/0612219v4](https://arxiv.org/abs/math/0612219v4),
rep23comp.tex, the map cox in the subsection beginning at
line 2053 and the lattice proof at the start of Section 4.
In Dynkin type this is the isomorphism from wide ordered by
inclusion to NC(c), sending a wide to the reflection product
of its simples in exceptional order. The rank is the number
of these simples. By duality if necessary, arrange that the
simple reflection t at i comes first in the product for the
whole category. Indeed i is extremal in the precedence order.
Then wide subcategories supported away from i are precisely
[1,tc]. Those containing S_i are [t,c]. A wide containing
S_i has it in its simple list, and conversely. This proves
the translation. At a source or sink, a nonsimple member of
a semibrick using i excludes S_i by a nonzero Hom.


## Coordinates and interval facts

Realize type D by even signed permutations on n letters. Take
m=n−1, c=[1,…,m][n]. A square bracket is a negative cycle,
returning at the last step to the negative of the first label.
Round brackets are ordinary cycles on signed labels, accompanied
by their antipodal cycles. Use rightmost factor first. This
choice entails no restriction. All Coxeter elements on the
tree are conjugate by source-to-sink moves. Indeed one can
inductively realize moves on the tree with a leaf removed,
flipping the leaf when needed to enable its neighbor, and
finally adjust the leaf. A product along the long chain
followed by the two fork reflections gives the displayed c.

For clarity, applying Mühle's decomposition will require the
following absolute order tests.

* Reflection length is codimension of the fixed space F.
  Each positive cycle contributes a fixed line, each negative
  cycle none. This gives the lower bound by rank subadditivity,
  attained by factoring each unsigned or signed positive cycle
  of length b into b−1 reflections and pairing up the residual
  sign changes, two reflections per pair.
* If u ≤ v then F(v) ⊆ F(u), by equality in the dimension
  bound for the intersection F(u) ∩ F(u⁻¹v) ⊆ F(v).
  In NC(c) the converse holds. Since c−1 as a linear
  difference is invertible, for u ≤ c we have
  F(u⁻¹c) = (c−1)⁻¹ F(u)⊥ by inclusion and dimension.
  Thus when F(v) ⊆ F(u), u and v agree both on F(v)
  and on F(u⁻¹c). These spaces intersect trivially since c
  has no fixed vector other than zero. The length formula
  gives u ≤ v.
* Every reflection t is below c by parity and the length
  formula. Conjugating by powers of c and, if necessary,
  changing the sign of label n (an automorphism fixing c),
  we can take t=(1,k) with 2 ≤ k ≤ n. For two labels on
  the large cycle, start at the one from which the other
  is reached in fewer than m steps.


In particular t ≤ w tests whether F(w) forces x₁=x_k.
And w ≤ tc tests whether w fixes h spanning F(tc), where

    h = (1,…,1,0,…,0)   with k−1 ones, if k ≤ m,
    h = (1,…,1,−1)      if k=n.

These formulas follow by applying tc. They show also that
[1,tc] is a product of ordinary noncrossing lattices on
k−1 labels and type D on the remaining labels for k ≤ m,
and is ordinary on n labels for k=n. Indeed a reduced
factorization of an element fixing h uses only reflections
fixing h, by moving any factor to the front unchanged.
These generate the indicated direct product, with labels
adjusted by signs in the last case. On the factors tc acts
by (1,…,k−1) and [k,…,m][n], or by (1,…,m,−n).
The same product description applies to [t,c] by left
translation. All these products admit SBDs.

We use Mühle [arXiv:1509.06942v2](https://arxiv.org/abs/1509.06942v2),
decompositions_r2.tex, the ordinary and G(d,d,n) SBDs and
the specific interval decompositions at lines 699–750 and
990–1075 with d=2. Write R_j for the part where w(1)=j,
using a negative index for color 1. We show by induction that
P(c,t) admits an SBD at center n/2. Include D₂ (a square
with empty marked part) and D₃ in the convention.

## The positive indices up to m

The union R₁ ∪ R₂ is the product of a two-element chain
with NC(c′), c′=[2,…,m][n]. Its columns are

    w′,  (1,2)w′,      w′ fixing label 1.

For k=2 these are exactly the forbidden intervals. For k>2
put t′=(2,k). Both column entries fix h iff w′ fixes h
restricted to the smaller labels, the test for w′ ≤ t′c′.

The lower fixed space leaves x₁ free. The upper one simply
adds x₁=x₂, by length additivity. Hence t is below the
upper entry iff t′ ≤ w′. This leaves

* the product of the chain with P(c′,t′),
* the lower copy of [t′,c′].

Both have SBDs centered at n/2. For the second product test
above applied to [t′,c′], the endpoint ranks are 1 and n−1.

For 3 ≤ j ≤ m the part R_j is the interval with endpoints

    (1,j),   [1,j,…,m][n](2,…,j−1).

Translating on the left by (1,j) gives the ordinary factor
on 2,…,j−1 and the D factor with Coxeter element
c″=[j,…,m][n], shifted up one rank on translating back.
As above the product follows from the top fixed line after
translation, or directly from Mühle's third part. When j=k
the whole interval is forbidden. When j>k the whole interval
survives, since 1 maps out of the ones in h and the top fixed
space allows x_k≠x₁. When j<k the ordinary factor fixes its
part of h, and (1,j) fixes h. Moreover on translating back
the fixed space acquires exactly the equation x₁=x_j.
Thus the two tests just select P(c″,(j,k)) in the D factor.
Induction and products give the result in all these intervals,
whose endpoint ranks are 1 and n−1.

## Remaining indices

For 3 ≤ j ≤ m the part R_{−j} has top

    (1,−j,…,−m)[2,…,j−1][n].

Its fixed line permits x₁≠x_k for every k. Also 1 maps to
−j, precluding preservation of h. These parts all survive
and have centered SBDs by the fourth part of Mühle's
decomposition (ordinary times D, shifted up one rank).


The other tops are

    R_{−1}      [1][n](2,…,m)
    R_{−2}      (1,−2,…,−m)
    R_{±n}      (1,±n,−2,…,−m).

For k<n every one of these tops allows x₁≠x_k and
all four images of 1 preclude fixing h. Use the centered
ordinary piece R_n and Mühle's regrouping for the other
three parts. In that regrouping R_{−1} joins

    E₁ = [(1,−n), (1,−n)(2,…,m)] ⊂ R_{−n}

to make a centered product of a chain of size two and an
ordinary noncrossing lattice. R_{−2} joins a disjoint
subinterval E₂ of R_{−n} in the same way. The remainder
D of R_{−n} has a centered partition into products of
ordinary noncrossing lattices. The remainder is empty
for n=3.

Finally take k=n. R_n and R_{−1} are forbidden since t
lies below their minima (1,n) and [1][n]. R_{−2} still
survives in full. In R_{−n} the top allows x₁≠x_n. The
elements fixing h are **exactly E₁**. Indeed on the signed
labels 1,−n,−2,…,−m the interval is in an ordinary
noncrossing lattice by its top. Fixing h separates the first
two labels from all the others, while the lower bound forces
them into one block. This is exactly the displayed interval.
Thus the only piece lost from the regrouped three parts is
the whole centered product R_{−1} ∪ E₁. The other pieces
are available unchanged. This completes the induction.


## Attachments

In Section 1 of Claim 54 only finite type, the marked SBD
and the SBD on deleting the marked vertex are needed from
the hereditary side. Finite type holds by Gabriel's theorem,
and deletion here gives A and D components, so ordinary and
type D SBDs apply. This gives both transfers of that claim.

In particular for an oriented forest with radical square zero,
group the arrows by the equivalence relation generated by
sharing a head or sharing a tail. If every group is A or D,
the wide lattice admits an SBD. Apply Section 4 of Claim 54
unchanged to the tree of groups, since on deleting vertices
all subdiagrams are again products of those types. This
includes forests of arbitrarily large order with vertices of
indegree and outdegree three when their groups have the
stated shapes.
