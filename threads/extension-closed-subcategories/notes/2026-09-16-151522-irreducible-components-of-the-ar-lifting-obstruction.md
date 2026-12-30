# Irreducible components of the AR lifting obstruction

Date: 2026-09-16T15:15:22+09:00
Agent: /root
Status: proved/agent for the equivalences below; these are reductions,
not a solution of the general AR-only realization problem.

## Setting

Let A be a representation-finite finite-dimensional algebra over an
algebraically closed field k. Fix an almost split sequence

```text
0→T --i→ B --b→ V→0,       T=τV,
```

and an actual descended extension

```text
η: 0→U→M --q→ B→0,         M≅E⊕T.
```

Write F=coker Hom(−,q) for its contravariant defect and
δ′(X)=dim F(X). The earlier [descent note](2026-09-16-095741-ar-descent-and-the-extension-lifting-obstruction.md)
proves that E is a nonsplit middle for (U,V) exactly when some extension
with middle M lies in im b*. Here we examine the entire Aut(B)-orbit
of one such η. Pullback by an automorphism preserves its middle.

## A linear subspace and its units

Define

```text
R=End(B),
Kη={a∈R : (a i)*η=0}.
```

Then the Aut(B)-orbit of η meets im b* if and only if Kη contains a
unit. Indeed i*(a*η)=(a i)*η and im b*=ker i*.

Moreover

```text
codim_R Kη = δ′(T).                                      (1)
```

To prove this, first note that T is not a summand of B. A summand T
would give an irreducible endomorphism of T, whereas every nonzero
noninvertible endomorphism of a finite-length indecomposable factors
through its proper image with neither factor split. Thus every map
T→B is a nonsection and factors through the left almost split map i.
Consequently R→Hom(T,B), a↦a i, is surjective. The connecting map
Hom(T,B)→Ext¹(T,U) for η has image F(T), proving (1).

Equation (1) alone does not test for units. For example, the two
one-dimensional subspaces k(1,1) and k(1,0) of k×k have equal
dimension, but only the first contains a unit. This is a linear-algebra
warning, not an asserted pair of module-category realizations.

## Passage to irreducible morphisms

Write rad for the categorical radical, rad² for its square, and
Irr(X,Y)=rad(X,Y)/rad²(X,Y). There is a natural vector-space
isomorphism

```text
R/rad R → Irr(T,B),        a↦a i mod rad²(T,B).             (2)
```

Indeed rad R·i=rad²(T,B). One inclusion follows by composing two
radical maps. For the other, write a map in rad² as a sum of
composites T→X→B with both factors radical. The first factor goes
through i, and composing its factorization with the second gives an
element of rad R. Finally, ai=0 implies a factors through b. The
module V is not a summand of B, by the same absence of irreducible
endomorphisms. Hence every such a is radical. Together with
surjectivity this proves (2).

Since T is not a summand of B, all maps T→B are radical. Define

```text
Dη = image[Hom(T,M) --q∘−→ Hom(T,B) → Irr(T,B)].             (3)
```

Under (2), Dη is exactly the image of Kη in R/rad R. In fact
(ai)*η=0 precisely when ai lifts through q. An endomorphism of B
is invertible precisely when its residue modulo rad R is invertible.
Thus the unit test loses no information by passing to (3).

If B=⊕_j B_j^{m_j}, with the B_j pairwise nonisomorphic, then

```text
R/rad R ≅ ∏_j M_(m_j)(k).
```

Using (2) to give Irr(T,B) these matrix-block coordinates, the exact
criterion is:

```text
The Aut(B)-orbit of η lifts
  iff Dη contains a tuple invertible in every block.        (4)
```

Over an infinite field it suffices to check the blocks separately:
for every j, the projection of Dη to M_(m_j)(k) must contain an
invertible matrix. Each nonvanishing determinant defines a nonempty
open subset of the vector space Dη; their finite intersection is
nonempty. If B is multiplicity-free, (4) says simply that none of
the scalar coordinate projections of Dη is zero.

This reduction requires no mesh equivalence or standardness.

## Only the irreducible part of q is needed

For clarity one can remove all split identity summands of q, writing

```text
M=M₀⊕S,       B=B₀⊕S,       q=q₀⊕1_S,
```

with q₀ radical. This follows by cancelling invertible matrix entries
between isomorphic indecomposable summands until none remain. Since
T is not a summand of B, it is not a summand of S. Write
M₀=T^r⊕N, where T is not a summand of N; necessarily
r=[M:T]=[E:T]+1.

Modulo rad², the maps T→N contribute nothing to q₀Hom(T,M₀),
as both factors are radical. Radical components of maps T→T^r also
contribute nothing. Consequently the B₀-component of Dη is spanned
by the r irreducible classes of the restrictions of q₀ to these T
summands. The S-component is all of Irr(T,S), independently.

More explicitly, if S contains s_j copies of B_j, the restricted
classes give r tuples of matrices of size (m_j−s_j) by m_j.
Criterion (4) asks for a linear combination having full row rank
in every nonempty block. The free S rows can then complete each
block to an invertible square matrix. The coefficients in this
linear combination are shared across the blocks; over an infinite
field the separate full-row-rank conditions are nevertheless
sufficient by the same open-subset argument.

There is also a useful interpretation for nonsplit η. If a unit a
belongs to Kη and ai=qg, then g:T→M must be a section. Otherwise
g=h i by left almost splitness, so (a−qh)i=0. As above a−qh is
radical, hence qh is invertible and q is a split epimorphism, a
contradiction. Thus a successful lift identifies an actual summand
T of M whose map to B is the AR injection up to an automorphism of B.

## What remains undetermined

The AR quiver determines the multiplicities m_j, the Hom dimensions,
δ′(T), and the ambient irreducible spaces and their dimensions. The
argument does not reconstruct Dη from the object triple (U,M,B).
It uses the irreducible components of the particular epimorphism q.
Different q with the same kernel and middle have not been shown to
give the same answer, or to yield an AR-computable collection of
possible subspaces.

Thus the remaining existential problem is explicit: among sequences
with kernel U and middle E⊕T, does one of the subspaces (3) satisfy
the block-rank condition (4)? Formula (1) is not a substitute for
this condition. Ordinary dimension-vector data for the defect do
not, by this argument, supply its first radical-layer information.
No non-invariance counterexample is claimed either.

## Canonical implications

Retain claim 11 and its general realization question as open. Add
this evidence to its lifting mechanism: the incidence obstruction
can be reduced exactly to irreducible components and a unit test in
the semisimple endomorphism quotient. The next missing mathematical
input is an AR-only construction of the attainable subspaces Dη,
not a general-purpose solver for determinant or weight conditions.
The proof is internal; its only categorical inputs are those already
used in the descent note.
