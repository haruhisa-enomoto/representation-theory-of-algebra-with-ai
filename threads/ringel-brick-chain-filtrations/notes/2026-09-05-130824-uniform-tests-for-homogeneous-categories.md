# Uniform ambient filtration tests for homogeneous categories

Date: 2026-09-05T13:08:24+09:00
Agent: Codex (GPT-6)

Status: proved/agent for the equivalence and test-depth statements below.
Ringel's Kronecker classification and complete-chain theorem are identified
literature inputs. The general uniform-finiteness question is open here;
no assertion that every homogeneous category satisfies it is made.

## A category-wide finiteness criterion

Let A be finite-dimensional over an algebraically closed field, and use
finite-dimensional right modules. Let C be a full subcategory containing
zero and closed under finite direct sums. Write B(X) for the bricks in
the ambient brick chain filtration types of X, and put

    B(C) = union over X in C of B(X).

The case of interest is C=E(B)=Filt(B), a rank-one wide category. Its
objects are intrinsically homogeneous, but their ambient filtrations may
use other bricks. Finiteness of each B(X) does not itself prove B(C) finite.

For an ambient torsion class T, t_T|C denotes the subfunctor of the
inclusion C->mod A given by its torsion radical. Its values need not
belong to C. Equality means equality of actual submodules t_T(X)<=X
for all X in C; naturality then gives equality on morphisms too.

**Theorem.** The following are equivalent:

1. B(C) is finite.
2. Only finitely many different subfunctors t_T|C occur.
3. There is G in C such that, for every T,T',

       t_T(G)=t_T'(G) iff t_T(X)=t_T'(X) for every X in C.        (1)

Every G satisfying (1) has B(G)=B(C). Two complete brick chains induce
the same filtration on all objects of C if and only if they induce the
same filtration on G. Consequently the distinct functorial filtrations
of C induced by complete brick chains are in bijection with the finitely
many brick chain filtrations of G.

**Proof.** If B(C) is finite, membership of its bricks in T determines
t_T(X) for every X in C by claim 51. There are at most 2^|B(C)| patterns,
proving (1)->(2).

Under (2), choose an object distinguishing each pair of distinct
restricted radicals and take their finite direct sum G. Torsion radicals
commute with finite direct sums, so G detects all distinctions. If there
is only one restriction take G=0. This proves (2)->(3).

Under (3), take D in B(C) and X in C with D in B(X). Claim 51 supplies
a torsion-class cover labelled D on which the torsion part of X changes.
Condition (1) forces a change on G at that same cover. Claim 51 then
gives D in B(G). Thus B(C)<=B(G), and the reverse inclusion follows
from G in C. Pointwise finiteness proves (3)->(1).

For the filtration assertion, each complete torsion chain has finitely
many distinct values on G. Two torsion classes with the same value on G
have the same restricted radical by (1). Thus each ordered submodule of
G determines the corresponding radical subfunctor on C, and steps
invisible on G are invisible on all of C. The filtration on G therefore
determines the filtration on every X, after deleting repetitions.
Conversely equality on C includes equality on G. Every brick chain
filtration of G extends to a complete brick chain; Ringel's uniqueness
identifies the induced filtration on G with the original one. QED.

This describes ambient filtration functors, not an equivalence with a
category having finitely many modules. These functors need not be exact.
The equality B(G)=B(C) alone is not asserted to imply (1): the proof
constructs G using distinguishing objects, not merely witnesses for labels.

## An infinite homogeneous category detected by its simple

Let A be the Kronecker algebra, B a regular simple, and C=E(B) its
homogeneous tube. Ringel's classification gives exactly two ambient
types for every nonzero X in C:

    (B),          (S_sink,S_source).

Hence B(C)={B,S_sink,S_source}, although C has infinitely many
indecomposables and infinite intrinsic Loewy length. In fact G=B
satisfies (1), and there are exactly three restricted radicals: zero,
the full sink-space submodule, and identity.

Indeed, t_T(B)=B implies all of C is torsion by extension closure.
The equality t_T(B)=0 implies all of C is torsion-free. Otherwise
t_T(B)=S_sink, so S_sink belongs to T and S_source does not (if both
belonged to T, B would too). Every X then has torsion part equal to its
full sink-space submodule, whose quotient is a sum of S_source. This
proves the asserted universal detecting property directly.

## Test depth can be arbitrarily large with four labels

Use A_d, d>=2, from
[the delayed-refinement construction](2026-09-05-102609-arbitrarily-delayed-homogeneous-refinement.md).
It has four bricks S_1,S_2,B,C and

    E(B)={X(V,T):T^(d+1)=0} equivalent to mod k[t]/(t^(d+1)).

The module X has V at both vertices, with a=1, b=T^d and x=y=T.
For K=ker T^d and I=im T^d, consider the ambient torsion classes

    L=T(S_2),                  H=T(S_2,C).

Their radicals on X are

    t_L(X)=(0,K),              t_H(X)=(I,V).              (2)

For L, this is the largest submodule supported at vertex 2. For H,
the linked construction shows that (I,V) is filtered by S_2 and C,
while the quotient is filtered by S_1. Since both S_2 and C have zero
Hom to S_1, this is the H-torsion sequence, proving (2).

These radicals agree on every object of intrinsic Loewy length at most
d, where T^d=0. They differ on X_(d+1), the module corresponding to a
Jordan block of size d+1. Thus no test object of intrinsic Loewy length
at most d can satisfy (1). Conversely, the sum of all intrinsic
indecomposables X_1,...,X_(d+1) does satisfy (1). Its Loewy length is
d+1. The minimum possible test Loewy length is therefore exactly d+1.

Throughout this family |B(E(B))|=4 and dim Ext^1_A(B,B)=1. The latter
follows from the exact wide equivalence with the stated local algebra.
Thus neither the number of ambient labels nor self-extension dimension
bounds the required depth. This gives a role for Ringel's Loewy number;
the Kronecker case shows that infinite Loewy number does not force
failure of a finite test.

## Sources and scope

Claus Michael Ringel, *The brick chain complexity of an artin algebra*,
arXiv:2606.27879v1, `source/complexity.tex`, lines 125--164, distinguishes
the ambient brick set, minimum length, Loewy number and self-extension
dimension, and proposes studying the full category E(B). Section 5.2,
lines 546--560, gives the regular-Kronecker classification used above.

Ringel, *Brick chain filtrations*, arXiv:2411.18427v4,
`source/bricks5.tex`, lines 1607--1655, gives completion and uniqueness
relative to a complete brick chain. Current public version histories agree
with these versions. Claim 51 supplies finite detection and the cover-label
characterization used in the theorem.

The remaining structural question is which embeddings E(B)->mod A satisfy
the equivalent conditions. Positive cases include representation-finite
E(B), brick-finite ambient algebras, and homogeneous Kronecker tubes.
No universal affirmative statement has been proved here.

## Canonical implications

Claim 55 records the criterion and its functorial-filtration consequence.
It connects pointwise finiteness to Ringel's homogeneous-category program.
It does not prove an exactness theorem or resolve the factorial conjecture.
