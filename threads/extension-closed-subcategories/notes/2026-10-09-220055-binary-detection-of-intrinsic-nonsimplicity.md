# Indecomposable endpoints detect intrinsic nonsimplicity

Date: 2026-10-09T22:00:55+09:00
Agent: Codex /root
Status: proved/agent. Constructing-agent proof, not independently audited
or owner-checked. No novelty claim.
Question: cuts-beyond-strings

## The general reduction

Let A be any Artin algebra and C⊆mod A a full additive, isomorphism-,
summand- and extension-closed subcategory, with inherited exact structure.
An intrinsic simple is a nonzero object admitting no short exact sequence
0→U→X→V→0 in C with both U and V nonzero.

**Theorem.** For an indecomposable X∈C, the following are equivalent:

1. X is not intrinsically simple in C.
2. There is a short exact sequence 0→U→X→V→0 with U,V nonzero
   indecomposable objects of C.

Representation finiteness, a string presentation, and restrictions on the
field are unnecessary. Only the fixed middle X is required to be
indecomposable. In particular, testing whether X occurs as a *summand*
of some decomposable middle would not be the same criterion.

## Proof with fixed middle

Write [Y,Z] for the length over the commutative Artin base of Hom(Y,Z).
For any nonsplit sequence 0→L→B→N→0 and any module W, the strict
endomorphism-length inequality from the binary-extension proof is

    [B⊕W,B⊕W] < [L⊕N⊕W,L⊕N⊕W].                          (1)

To recall why, applying Hom in either argument gives the weak Hom
inequalities for B versus L⊕N. The inequality with target L is strict
because a retraction B→L would split the injection. Thus, with Q=L⊕N,

    [B,B] ≤ [B,Q] < [Q,Q].

The two cross terms with W are weak inequalities, which proves (1).

Assume X is nonsimple. Among all nontrivial exact decompositions of
this fixed X with endpoints in C, choose one minimizing

    [U⊕V,U⊕V].

All these sequences are nonsplit, since X is indecomposable.
If U=U₁⊕U₂ with both summands nonzero, put X₁=X/U₂. Then

    0→U₁→X₁→V→0,       0→U₂→X→X₁→0.                     (2)

Extension closure puts X₁ in C. The first sequence cannot split:
otherwise the original extension has zero component in Ext¹(V,U₁),
and additivity of Ext gives X≅U₁⊕X₂ for an extension X₂ of V by U₂.
Both summands are nonzero, contrary to indecomposability. Applying
(1) to the first sequence with W=U₂ shows that the second sequence
in (2) has strictly smaller endpoint endomorphism length. Its two
endpoints are nonzero objects of C, contradicting minimality.
Therefore U is indecomposable.

If V=V₁⊕V₂, let X₁ be the inverse image of V₁. Now use

    0→U→X₁→V₁→0,       0→X₁→X→V₂→0.

Again X₁∈C. Splitting the first would give X≅V₁⊕X₂, impossible;
otherwise (1), now with W=V₂, contradicts the same minimum. Thus V
is indecomposable. This proves 1⇒2, and 2⇒1 is the definition. ∎

There is also a short deduction from claim 15. Its forward chain from
U⊕V to the indecomposable X must have a last effective step. That step
has no nonzero common direct-sum context, since its result is X.
Consequently it replaces two indecomposables by X itself. This explains
why the multiplicity-preserving statement is sufficient, whereas a bare
presentation of the Grothendieck monoid would not be.

## The special biserial test case

In claim 13's
[twelve-indecomposable example](2026-10-02-220233-local-extension-closure-for-finite-string-algebras.md#a-finite-special-biserial-obstruction-to-testing-only-strings),
the non-string projective-injective P₂ has simple top and essential
simple socle. Every nonzero submodule is therefore indecomposable:
two nonzero summands would each meet that same simple socle. Every
nonzero quotient is indecomposable because its top is simple. Thus
every proper nonzero exact decomposition of P₂ already has both
endpoints indecomposable. In particular

    0→rad P₂→P₂→S₂→0

is the required witness in mod A. The initially chosen example does
not obstruct the reduction; the theorem explains this without using
its special biserial presentation.

## The finite recognition table and its limit

For representation-finite A, precompute for each indecomposable X

    B_X = {(U,V)∈ind A×ind A : 0→U→X→V→0 exists}.

Endpoints are nonzero and repetitions are allowed. Then, for every
closed support S containing X,

    X∈simp(add S)  iff  B_X ∩ (S×S) is empty.                 (3)

This is a finite ambient table independent of S; its potential input
triples number at most n³ for n=|ind A|. This is a bound on table size,
not an efficient construction of that table. No bound on the number
of morphisms or extension classes is asserted.

Equation (3) extends the binary nature of the string cut test to all
Artin algebras, but does not provide a canonical arrow-cut substitute
or solve AR-only realization. Membership in B_X still asks for an
actual short exact sequence with exactly that middle. The Hom-order
implication table in claim 4 is a closure table, not an exact-triple
table, and is not justified as a substitute here.

## Canonical implications

Retire cuts-beyond-strings as answered for its indecomposable-endpoint
reduction. Add the theorem and its finite-table consequence to the
claim catalog. Leave the general AR construction of the required
triples open, as a new question arising from the proof. No independent
audit, computer calculation, or data output is part of this result.
