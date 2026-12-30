# Numerical simplicity: a cancellation criterion and the seven-object test

Date: 2026-10-09T22:29:06+09:00
Agent: Codex /root
Status: proved/agent for the conditional theorem and explicit example.
The unrestricted criterion is open. Not independently audited or owner-checked.
Question: binary-ar-simplicity

## Why this question

Claim 26 detects nonsimplicity using actual exact triples with indecomposable
endpoints and middle. The Hom-order table in claim 4 is AR-computable but
only certifies closure implications. Success here would remove the need to
realize individual extensions; failure would identify a false-positive
mechanism. The selected first test was the seven-object gentle example.

## Conditional theorem

Let A be a representation-finite Artin algebra and C⊆mod A a full additive,
isomorphism-, summand- and extension-closed subcategory. Write h_X for its
ambient normalized incoming Hom vector. Let M(C) denote the commutative
monoid on objects modulo direct-sum and short-exact-sequence relations.
Assume M(C) is cancellative. Then an indecomposable X∈C is nonsimple
if and only if there are nonzero indecomposables U,V∈C with

    [X]=[U]+[V] in ordinary K₀(A),       h_X≤h_U+h_V.          (1)

No orientation of a prescribed extension between U and V is asserted.
The conclusion is existence of some nontrivial exact decomposition of X
inside C, whose endpoints may be different.

The forward direction follows from claim 26 and left exactness of Hom.
For the converse put N=U⊕V. The finite-type Artin Hom-order theorem gives

    0→Z→Z⊕X→N→0.                                           (2)

The nilpotent-Fitting argument in the
[mesh-weight proof, section 2](../../enomoto-questions/notes/2026-09-14-083527-eno011-extension-closure-mesh-weights.md#2-why-summand-closure-permits-reversing-a-degeneration)
puts Z in C, not merely X: iterated extensions of N contain Z as a direct
summand after the endomorphism on Z becomes nilpotent. Thus (2) is a
sequence in C, giving

    [Z]+[X]=[Z]+[U]+[V] in M(C).

Cancellation gives [X]=[U]+[V]. An intrinsic simple cannot satisfy this
last equality. Indeed, present M(C) on indecomposable isomorphism classes
using the short-exact relations. Starting at the single generator X,
there is no nontrivial first replacement if X is intrinsically simple:
it cannot be the middle of a proper exact decomposition, nor the direct
sum of two nonzero endpoints. Hence its monoid class cannot equal a sum
of two nonzero object classes. This contradiction proves the theorem.

More precisely, a false positive to (1) would require an intrinsic simple
whose image in the largest cancellative quotient of M(C) is the sum of
the images of two nonzero indecomposables. Noncancellation by itself is
not enough: identifying two simple classes after cancellation does not
produce such a false positive. Conversely, such a positive group relation
alone does not imply the directional Hom inequality in (1).

This is a conditional recognition theorem, not an intrinsic general test
for proposed simple families. It does not resume the shelved local-overlap
monoid-presentation route.

## Complete symbolic test in the gentle example

Over any field k take α:2→1, a loop β at 1, and β²=0. Use
R=k[β]/(β²), u=β, v=1, and the seven indecomposables

    S₁=(k,0), S₂=(0,k), T=(k,k; α=id, β=0),
    P=(R,0), Q=(R,k; α(1)=v), M=(R,k; α(1)=u),
    I=(R,k²; α an isomorphism).

The classification and Hom columns are in the
[previous note](2026-10-09-220055-hom-cones-and-exact-additivity.md).
Their dimension vectors are respectively (1,0),(0,1),(1,1),(2,0),
(2,1),(2,1),(2,2). The entire list of unordered pairs of nonzero
indecomposables with sum vector equal to an indecomposable middle is:

| Middle | Possible endpoint pairs |
| --- | --- |
| P | S₁,S₁ |
| T | S₁,S₂ |
| Q | S₁,T; P,S₂ |
| M | S₁,T; P,S₂ |
| I | Q,S₂; M,S₂; T,T |

Each pair gives an actual exact sequence, in at least one orientation:

- P has submodule ku≅S₁ and quotient S₁.
- T has vertex-1 submodule S₁ and quotient S₂.
- Q has submodule (ku,0)≅S₁ and quotient T; its full vertex-1
  submodule P has quotient S₂.
- M has submodule (ku,k)≅T and quotient S₁; its full vertex-1
  submodule P has quotient S₂.
- In I, keep the full vertex-1 R and restrict vertex 2 to the line
  mapping to kv or ku. This gives Q or M with quotient S₂.
  Restrict instead to (ku,α⁻¹(ku)) to get T with quotient T.

This exhausts the possibilities by the displayed dimension vectors.
Consequently (1) has no false positives in this algebra, for **any**
extension- and summand-closed subcategory, over **every** field. In fact
the Hom inequalities can be omitted in this particular example: equality
of dimension vectors already supplies the required exact sequence.
No software census is used or claimed.

## Canonical implications and next action

Keep binary-ar-simplicity live, replacing its completed seven-object test
with the cancellation obstruction above. Add the conditional theorem as
claim 27. The next discriminating action is to test a known noncancellative
finite-type exact subcategory for an intrinsic simple satisfying (1),
or prove that its simple classes survive cancellation as indecomposable
positive classes. The small gentle example is no longer a useful test.
