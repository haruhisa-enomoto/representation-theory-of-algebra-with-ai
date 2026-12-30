# Semibrick obstructions separate Asai from finite-size uniqueness

Date: 2026-11-11T02:32:41+09:00
Agent: OpenAI Codex
Status: proved/agent; not independently audited or owner-checked

Let A be a finite-dimensional algebra over any field k, with n simple
module isomorphism classes. A semibrick is a set of pairwise Hom-orthogonal
bricks. Write U(A) for the assertion that the ordinary simples form the
only n-element semibrick. Asai(A) means that every bicompact torsion class
in mod A is functorially finite.

## Proposition

If Asai(A) fails, there is an infinite semibrick of one dimension vector
on each relative-simple side of the offending bicompact pair. In
particular each of the following hypotheses implies Asai(A):

1. There is no infinite semibrick of bounded dimension.
2. Every semibrick is finite.
3. U(A) holds.
4. There are finitely many bricks of each dimension.

Here dimension means dimension over k; a dimension vector records
multiplicities of the ordinary simple modules. Over an algebraically
closed field, hypothesis 4 is brick-discreteness. In that scope, Asai(A)
also follows if all but finitely many bricks have vanishing self-Ext^1.

## Proof

Let (T,F) be bicompact and not functorially finite. Claim 168 gives
infinitely many pairwise nonisomorphic relative T-simple modules of
infinite heart length. Claim 81 realizes all of them as quotients of a
fixed finite collection of lower canonical labels. Their dimensions are
therefore bounded. There are only finitely many possible dimension
vectors, so infinitely many have one common vector.

For two such modules X,Y, the image of a nonzero map X->Y lies in T,
since it is a quotient of X. Relative simplicity of Y makes the map
surjective. Equal dimensions then make it an isomorphism. Taking X=Y
also shows that every nonzero endomorphism is invertible. The selected
pairwise nonisomorphic modules therefore form an infinite semibrick.
The dual argument uses the bounded relative F-simples and injective
nonzero maps between them.

This proves the assertion and the contrapositive under hypothesis 1.
Hypotheses 2 and 4 imply hypothesis 1. Under hypothesis 3, an infinite
semibrick would contain n members other than the finitely many ordinary
simples. Those members would contradict U(A).

Finally suppose k is algebraically closed and only finitely many bricks
have nonzero self-Ext^1. In each dimension, a module with vanishing
self-Ext^1 has an open orbit in its representation variety. A variety
of finite type has finitely many irreducible components, and each
component has at most one open orbit. Thus there are finitely many
rigid module orbits in that dimension. Adding the finitely many
nonrigid bricks gives hypothesis 4. This uses the same open-orbit
input as the gradability argument of Claim 172.

## Meaning for the network

The fixed-algebra implication is

    U(A)  ==>  Asai(A).

It does not assert that U(A) forces brick-finiteness. Nor does it assert
an implication from the universal finite-size uniqueness conjecture to
the universal Asai conjecture: the latter concerns algebras that need
not satisfy U(A).

A counterexample to Enomoto has no infinite semibrick and hence satisfies
Asai. A counterexample to second brick Brauer--Thrall is brick-discrete
and hence satisfies Asai. A counterexample to finite-size uniqueness
satisfies U(A) and hence Asai. These assertions explain why the failure
of Asai cannot itself witness failure of any of those three conjectures.
They do not show that such counterexamples exist.

## Canonical implications

This is a consequence of the bounded-relative-simple and cycle-exclusion
theorems, not an additional independent mechanism. Its statement is added
to Claim 168 and to the fixed-algebra part of the network map. No new
catalog identifier is needed. No full recorded network conjecture is
resolved, and the campaign goal remains open.
