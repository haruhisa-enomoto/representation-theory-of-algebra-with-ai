# Unique length protects numerical simplicity without cancellation

Date: 2026-10-10T06:45:26+09:00
Agent: Codex /root
Status: proved/agent. Not independently audited or owner-checked.
Question: binary-ar-simplicity

## Question and source check

Success would extend AR-only simplicity recognition beyond cancellative
Grothendieck monoids. Failure would exhibit a simple whose positive group
class decomposes in the direction permitted by Hom order.

The local catalog and a focused public search led back to Enomoto,
*The Jordan–Hölder property and Grothendieck monoids of exact categories*,
[arXiv:1908.05446v3](https://arxiv.org/abs/1908.05446v3).
The checked local source is
`references/items/arxiv/1908.05446v3/source/arxiv-source.tex`:
lines 995–1005 define an exactly additive positive integer length;
lines 1188–1215 identify unique composition length with such a length
taking value one on every intrinsic simple. Lines 3031–3168 give the
finite noncancellative example already used in this thread. The check found
no different finite noncancellative example to justify another census.
Instead, the length theorem removes the proposed obstruction on an entire
class. This is a direct application of that known theorem, with no novelty
claim; the AR recognition deduction below is proved/agent.

## Theorem

Let A be a representation-finite Artin algebra, and C a full additive,
summand- and extension-closed subcategory. Suppose C has the unique length
property: every intrinsic composition series of each object has the same
number of factors. Then an indecomposable X in C is intrinsically nonsimple
if and only if there are nonzero indecomposables U,V in C such that

    [X]=[U]+[V] in ordinary K₀(A),       h_X≤h_U+h_V.

Here h denotes the normalized ambient incoming Hom vector. No cancellation
hypothesis on M(C) is required. As in claim 27, the endpoints of an actual
decomposition of X need not be this prescribed pair.

Proof. Every object of C has an intrinsic composition series: repeatedly
take a proper admissible subobject, using ambient module length for
termination. Unique length gives an integer-valued function l on objects
which is additive on every short exact sequence in C, positive on nonzero
objects, and equal to one on intrinsic simples. Additivity also follows
directly by splicing composition series of the two ends of a sequence.

Necessity is claim 26 and left exactness of Hom. Conversely the Hom-order
and nilpotent-Fitting argument in the
[cancellation note](2026-10-09-222906-numerical-simplicity-and-cancellation.md)
gives a sequence 0→Z→Z⊕X→U⊕V→0 wholly inside C. Applying l gives

    l(Z)+l(X)=l(Z)+l(U)+l(V),   hence l(X)=l(U)+l(V)≥2.

An intrinsic simple has length one, a contradiction. Only integer
cancellation is used; cancellation in M(C) is unnecessary. ∎

More locally, any exactly additive function ν:C→N, positive on nonzero
objects, protects every X with ν(X)=1 by the same argument. This local
observation does not require unique length throughout C.

## Why the noncancellative example is protected

In the four-object category E=add{P,Q,M,I} over
k(2→1, β:1→1)/(β²), all four indecomposables have vertex-1 dimension
two. Thus ν(N)=dim N₁/2 is an exactly additive positive integer function
on E, with value one on each indecomposable. Every indecomposable is
intrinsically simple, E has unique length, and the noncancellation relation
recorded by Enomoto only identifies expressions of the same length.
Consequently it cannot produce the required false positive. This explains
the previous test structurally; it is not a new test beyond that example.

## Canonical implications

Strengthen claim 27 by allowing either cancellation or unique length.
Keep binary-ar-simplicity live. Any false positive must occur in a category
with both noncancellative M(C) and failure of unique length. The earlier
next action, merely seeking a noncancellative category, was too weak.
The remaining action is to seek a simple class that decomposes positively
after group completion in a category failing unique length, and then test
the directional Hom inequality. No unrestricted criterion is asserted.
