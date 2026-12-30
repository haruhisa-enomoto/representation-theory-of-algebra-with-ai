# A proper type-A exact subcategory separates anti-exchange from binary middles

Date: 2026-10-10T06:46:30+09:00
Agent: Codex /root
Status: proved/agent. Not independently audited or owner-checked.
Question: relative-anti-exchange

## Question and literature boundary

The question was whether anti-exchange forces every nonsplit extension
with indecomposable endpoints to have indecomposable middle inside a proper
inherited exact subcategory over an algebraically closed field. Success
would extend the whole-module theorem; failure would identify the missing
ambient objects that make that proof work. The answer is negative.

A local catalog lookup and focused web check found Mazorchuk,
*On the number of extension closed additive subcategories for uniformly
oriented A_n quivers*, [arXiv:2607.00651v1](https://arxiv.org/abs/2607.00651v1).
Its `source/paper.tex`, lines 439–482, gives the interval extension rule
and extension-closure criterion over C. This is the familiar input behind
the example, not a claimed source for the relative anti-exchange conclusion.
General convex-geometry search results concern abstract closure systems;
no exact-category version of the proposed converse was located. The proof
below is self-contained, over any field, and makes no novelty claim.

## Four indecomposables and one nonzero extension group

Use representations of 1→2→3, and let

    U=I[1,2],  V=I[2,3],  R=I[1,3],  S=S₂,
    E=add{U,V,R,S}.

Intervals here use inclusive endpoints. Equivalently E consists of
representations M₁→M₂→M₃ for which the first map is injective and the
second is surjective. The six ambient indecomposables are the intervals;
these conditions exclude exactly S₁ and S₃. Both conditions are preserved
by extensions and direct summands, proving that E is a proper closed
subcategory with its inherited exact structure.

Write P₁=R, P₂=V and P₃=S₃. The only nonprojective objects in the
displayed indecomposable list are U and S, with resolutions

    0→P₃→P₁→U→0,       0→P₃→P₂→S→0.

For any representation Y, Hom(P_i,Y)=Y_i, so

    Ext¹(U,Y)=coker(Y₁→Y₃),
    Ext¹(S,Y)=coker(Y₂→Y₃).

In E the second cokernel always vanishes. The first is nonzero only for
Y=V among the four indecomposables, where it is k. Thus the only nonzero
ordered Ext¹ group on ind E is Ext¹(U,V)=k.

Its nonsplit middle is R⊕S. Explicitly, inject V into R⊕S at vertex 2
by v↦(v,v), and at vertex 3 by the identity; the quotient is U. These
maps commute with both arrows and are exact vertexwise. The sequence

    0→V→R⊕S→U→0

does not split, since the indecomposable multisets of R⊕S and V⊕U differ.
All nonzero classes have this middle: the one-dimensional Ext space has
one orbit of nonzero elements under scalar endpoint automorphisms.

## The entire relative closure

By binary detection (claim 4), the complete closure basis on ind E is

    {U,V} → {R,S}.

There are thirteen closed supports: all sixteen subsets except {U,V},
{U,V,R} and {U,V,S}. For a closed background C and distinct x,y outside
C, if y enters after adjoining x, then x is one of U,V, its partner is
already in C, and y is R or S. Adjoining y cannot generate x, because
neither R nor S occurs in any premise. Hence closure is anti-exchange.

Every cover has singleton difference as well. A nonsingleton cover could
only result from adjoining the missing member of {U,V} while R or S is
missing. Adding that missing output first gives a proper intermediate
closed support, a contradiction. Thus the exact test requested by the
question is met: a binary decomposable middle coexists with singleton
cover differences.

All four objects are intrinsically simple in E. They each have
one-dimensional vertex-2 space, whereas a direct sum of two nonzero
objects of E has vertex-2 dimension at least two. This also gives unique
length via dim M₂. Anti-exchange does not imply that an intrinsic simple
generating family needs no completion: U,V generate R and S as well.

The same one-rule closure occurs for any four intervals
[a,c), [b,d), [a,d), [b,c) with a<b<c<d and valid outer interval in a
linear Nakayama algebra, by the interval extension formula. The A₃
instance already suffices for the refutation, with no computation needed.

## What disappears on passing to E

In the whole module category take the closed support {S₁,S₃,U,R}.
Adjoining S forces V via 0→S₃→V→S→0, and adjoining V forces S via
the displayed crossing sequence. This is the ambient anti-exchange failure.
Inside E the missing S₁ and S₃ remove this background and its return
extension. Merely retaining the decomposable-middle sequence does not
retain mutual forcing.

## Canonical implications

Retire relative-anti-exchange as refuted and record the example as claim 31.
The whole-module classification in claim 30 keeps its exact scope.
The new observation raises a structural recognition question: which
configurations of intervals restore mutual forcing in a proper closed
subcategory? A crossing rectangle alone is insufficient; the missing
return extensions must be part of any obstruction criterion.
