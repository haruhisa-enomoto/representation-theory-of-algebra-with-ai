# Bounded-rank maps and semibricks modulo a finite module

Date: 2026-09-28T23:05:35+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked

## Statement and scope

Let A be a finite-dimensional algebra and let mod A denote its category
of finite-dimensional left modules. A brick has a division endomorphism
ring. A semibrick is a set of pairwise nonisomorphic bricks with both
cross Hom spaces zero. Dimensions and ranks below are over the ground
field.

Fix a finite module C, put r=dim C, and write `[add C](X,Y)` for the
linear subspace of Hom_A(X,Y) consisting of maps factoring through a
finite direct sum of copies of C. Passing to a direct summand of such
a sum gives the same ideal.

**Theorem.** Assume the field is algebraically closed, of arbitrary
characteristic. If an infinite family F of pairwise nonisomorphic
ordinary bricks satisfies

    Hom_A(B,B')=[add C](B,B')  for all distinct B,B' in F,

then A has an infinite semibrick.

There are two possible sources of the conclusion. If there are
infinitely many bricks of dimension at most r, A has an infinite
semibrick of one fixed dimension at most r. Otherwise, after removing
the finitely many members of F of dimension at most r, F is a union
of finitely many ordinary semibricks, one of which is infinite. In the
second case the conclusion is a subset of F.

More generally the conclusion holds if, for one integer r>=0, every
nonzero cross Hom space between distinct members of F contains a
nonzero map of rank at most r. This hypothesis does not require every
map in the Hom space to have small rank.

The theorem does not supply such a family F from brick infinitude.
It is a transfer criterion toward Enomoto's conjecture and the
finite-size semibrick target, not a resolution of either.

## Minimum images and finite quotient profiles

The following part works over any field.

**Lemma 1.** If Hom_A(X,Y) is nonzero, the image of a nonzero morphism
of minimum positive rank is a brick.

**Proof.** Factor such a morphism as X ->> I -> Y. If I had a nonzero
noninvertible endomorphism h, composing it with the surjection and
inclusion would give a nonzero map X -> Y of strictly smaller rank.
Every nonzero endomorphism of I is therefore invertible. QED.

Fix a finite set S of brick isomorphism classes. For a brick B not
in S define its quotient profile

    q_S(B)={I in S : there is an epimorphism B ->> I}.

There are at most 2^|S| such profiles.

**Lemma 2.** If distinct bricks B,B' outside S have the same quotient
profile, then no minimum-rank nonzero morphism B -> B' has image
isomorphic to a member of S.

**Proof.** Suppose its image is I in S. Then I is a quotient of B,
so the identical profile makes it a quotient of B' as well. But I
also embeds in B'. The composite B' ->> I -> B' is a nonzero
endomorphism, hence invertible. It follows that B' is isomorphic to
I, contradicting B' not in S. QED.

Suppose the set S_r of all brick classes of dimension at most r is
finite. Lemmas 1 and 2 imply that, inside each quotient-profile
class of bricks outside S_r, every nonzero cross morphism has rank
strictly greater than r. Indeed, any map of rank at most r would
force the minimum positive rank to be at most r, and hence its brick
image to belong to S_r.

Consequently, if each nonzero cross Hom space in a family F contains
some map of rank at most r, then F minus S_r is a union of at most
2^|S_r| ordinary semibricks. This is a finite statement; F need not
be infinite.

The same conclusion holds with any finite S containing S_r, using
2^|S| profiles and discarding F intersect S. Including the ordinary
simples will be useful below.

## Maps through a fixed finite module

Suppose `Hom_A(B,B')=[add C](B,B')` and choose a nonzero cross morphism.
Write it as a composition through C^m, and decompose that composition
using the m summands:

    f = sum_(j=1)^m v_j u_j,   u_j:B -> C,  v_j:C -> B'.

At least one summand v_j u_j is nonzero, and its rank is at most
dim C=r. Thus each nonzero cross Hom space contains a map of rank
at most r, as required above.

The original map f can have rank greater than r. The argument uses a
nonzero summand, not a rank bound on every map through C^m.

If S_r is finite, the profile partition now proves the theorem.
If S_r is infinite and r>0, one of the finitely many dimensions
1,...,r has infinitely many brick classes. The fixed-dimension
Mousavand--Paquette theorem gives an infinite semibrick in that
dimension. If r=0, all cross Hom spaces already vanish.

The literature input is Kaveh Mousavand and Charles Paquette,
*Hom-orthogonal modules and brick-Brauer-Thrall conjectures*,
[arXiv:2407.20877v2](https://arxiv.org/abs/2407.20877v2),
local source
`references/items/arxiv/2407.20877v2/source/arxiv-source.tex`,
lines 580--607. Those lines state and prove the equivalence between
infinitely many bricks of dimension d and an infinite semibrick in
dimension d, over an algebraically closed field without a
characteristic restriction. The section uses basic connected
algebras. For arbitrary A, first restrict to one block and one
composition-multiplicity vector supporting infinitely many of the
bricks. Morita equivalence transports that vector to the basic algebra,
and the cited proof constructs the semibrick within one representation
component with that vector. Transporting back preserves the original
dimension. The finite-profile argument
above itself uses neither basicness nor connectedness.

## Quantitative consequence of finite-size uniqueness

Let A be nonzero over an algebraically closed field, let n be its
number of ordinary simple classes, and assume U(A): those simples
form the unique n-element semibrick. By
[Claim 17](../CLAIMS.md#17-finite-size-semibrick-uniqueness-descends-to-quotients-and-corners),
there are finitely many bricks in every bounded dimension, and any
semibrick containing a nonsimple brick has at most n-1 members.

Let S consist of all brick classes of dimension at most r, together
with all ordinary simples, and put s=|S|. For any set F of pairwise
nonisomorphic ordinary bricks satisfying the theorem's bounded-rank
condition, one has

    |F| <= s+(n-1) 2^s.

In fact, at most s members belong to S. Each of the at most 2^s
profile classes in F minus S is a semibrick consisting of nonsimple
bricks, hence has size at most n-1. In particular, the bound applies
to every family orthogonal modulo maps through add C for a fixed C.

This is a bound for the families satisfying the cross-morphism
hypothesis. It is not a bound on all bricks of A.

Equivalently, for every fixed finite C and every larger family of
ordinary bricks under U(A), at least one cross Hom space is nonzero
in mod A/[add C]. No existence of an infinite family orthogonal in
that quotient is asserted.

## Why passage to stable categories does not finish the target

For C=A the theorem applies to ordinary bricks whose images are
pairwise Hom-orthogonal in the stable category. Its ordinary-brick
hypothesis cannot be replaced in this proof by the assertion that
the stable endomorphism rings are division rings: the composite
B' ->> I -> B' in Lemma 2 could then be a nonzero endomorphism that
factors through C, rather than an automorphism.

The campaign's inverse-Auslander--Reiten-translate construction
provides modules with division stable endomorphism rings, but
ordinary brick structure can be lost; see
[Four-target Claim 84](../../brick-semibrick-bicompact/CLAIMS.md#84-faithful-bricks-have-inverse-translates-with-uniformly-nilpotent-endomorphism-radical).
Thus it does not supply the missing family for this theorem.

Here “stable category” means quotienting by projective-factor maps.
It is different from King stability, which is the stability used
for the ordinary stable bricks in the September 28 paper audit.

The remaining step is to obtain enough ordinary bricks with the
required quotient orthogonality, or another uniform bound on the
minimum ranks of their nonzero cross morphisms. Neither the
existing quotient-size estimates nor the extension-fibre
identities establish this. A family in which the minimum nonzero
cross ranks grow without bound survives the present argument.

## Canonical implications

Record the bounded-rank partition and finite-module transfer as
brick-conjectures:55, and link its cardinality consequence from the
active finite-size campaign state. The full criterion, Enomoto's
conjecture, and brick BT remain open. This checkpoint contains no
computation, data/ output, or manuscript edit.
