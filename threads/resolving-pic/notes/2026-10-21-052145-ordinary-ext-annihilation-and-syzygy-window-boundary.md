# Ordinary Ext annihilation and a syzygy-window Euler boundary

Date: 2026-10-21T05:21:45+09:00
Agent: /root/ar_boundary; integrated by /root
Status: proved/agent; not independently audited or owner-checked.
Scope: the comparison lemma applies to resolving subcategories over Artin
algebras. The explicit example works over every field.

The R4 module calculation concerning the finite-pd quotient Euler span is
used as an established constructing-agent input from
/root/nakayama_extension, in
[the finite-pd obstruction note](2026-10-21-052145-perfect-euler-relations-without-finite-pd-modules.md).
It is not independently audited here. The comparison lemma, finite-window
consequence, and explicit four-term perfect complex below are the present
agent's constructions. No relative exact-category counting transfer is
used or proposed.

## An ordinary resolution bound already annihilates proper extension products

Let C be resolving in mod A, and let E in C give ordinary add E-resolutions
of every C-object of length at most d. Call a short exact sequence
E-proper if it remains exact under Hom_A(E,-).

For every n>d, a Yoneda n-extension between C-objects obtained by splicing
E-proper short exact sequences represents zero in ordinary Ext_A^n.
No syzygy or cosyzygy enlargement of E is needed for this assertion.

To prove it, write the extension as

    0 -> Y -> M_(n-1) -> ... -> M_0 -> X -> 0,

and let K_0=X, K_n=Y be its successive kernels. Every map M_j->K_j is
surjective under Hom_A(E,-). Choose an ordinary resolution

    0 -> E_d -> ... -> E_0 -> X -> 0.

Its augmentation E_0->X lifts to M_0. Inductively, a chain map in the
previous degrees makes the composite E_j->E_(j-1)->M_(j-1) land in K_j.
The map E_j->K_j lifts to M_j because E_j belongs to add E and the
extension is E-proper. Since d<n, this constructs a chain map from the
bounded ordinary resolution R_X to

    B=(M_(n-1) -> ... -> M_0)

which lifts the identity of X. Regard B as a cohomological complex in
degrees -(n-1),...,0. Its canonical triangle is

    Y[n-1] -> B -> X -> Y[n].

In D^b(mod A), the quasi-isomorphism R_X->X and the constructed chain map
give a right inverse to B->X. Thus this triangle splits and its last map,
which represents the ordinary Yoneda class of the n-extension, is zero.
For n=1,d=0, the same lifting is the ordinary splitting of the short exact
sequence. This proves the assertion in every case.

Consequently, products of d+1 connecting maps from proper covers vanish
in ordinary Ext. The statement is about such products between modules,
not about every ghost map between arbitrary derived objects.

## A full syzygy and cosyzygy orbit still misses a numerical direction

Let A=k[t]/(t^4), let L_j=A/(t^j), and write S=L_1. Take

    C=mod A,             F=A direct-sum S direct-sum L_3.

The pair (C,add A) is complete hereditary and both boundary counts are
one. The only indecomposable missing from add F is L_2, and

    0 -> S -> L_3 -> L_2 -> 0                             (1)

is exact, with inclusion 1|->t^2 and the quotient map. Hence F ordinarily
resolves every module in length at most one.

Moreover A is self-injective and

    Omega S=L_3,           Omega L_3=S,
    Omega^(-1) S=L_3,      Omega^(-1) L_3=S.

Thus every positive finite syzygy/cosyzygy window starting with A direct-sum
S stabilizes at add F; even the entire orbit gives no further object.

Put Delta=End_A(F)^op, let e select A, and set Sigma=Delta/Delta e Delta.
The constructing-agent input proves that Sigma is the radical-square-zero
two-cycle algebra, both its simples have infinite Delta-projective
dimension, and its finite-Delta-projective-dimension modules are sums of
its two indecomposable projectives. Both projectives have the same Euler
vector

    v=[S]+[L_3]-[A].                                    (2)

Thus those finite-pd Euler vectors span only rank one, whereas |F|-p=2.
This disproves automatic finite-pd numerical spanning by a finite syzygy/
cosyzygy window, even when all such windows have already stabilized.

The ordinary Ext-annihilation lemma is nevertheless as strong as possible
here: all twofold products of F-proper extensions are zero in ordinary Ext.
In particular the established F-proper sequence

    0 -> L_2 -> L_3 direct-sum S -> L_2 -> 0              (3)

has square zero as an ordinary Yoneda class. After applying H=Hom_A(F,-),
however, it is a short exact sequence

    0 -> N -> Q -> N -> 0,
    N=H(L_2),   Q=H(L_3 direct-sum S),

with Q projective and N nonprojective. Its Delta-module Yoneda powers
are nonzero in every degree: the first class is
nonzero because a splitting would make N projective, and dimension
shifting through Q identifies each successive power with the preceding
one. This uses ordinary module Ext over Delta, without introducing a new
relative projective--injective counting problem.

## A bounded complex of singular AR defects recovers the missing rank

The missing numerical relation can nevertheless be produced explicitly.
There is an exact complex with all terms in add F:

    0 -> S --a--> L_3 --b--> A direct-sum S --c--> L_3 -> 0,     (4)

where

    a(s)=t^2 s,
    b(x)=(-t^2 x, x mod t),
    c(z,s)=(z mod t^3)+t^2 s.

The product t^2 x in A is well defined for x in L_3. The map a is
injective. The kernel of b is t^2 L_3, which is im a. The kernel of c is
spanned by (-t^2,1) and (t^3,0), which is im b, and c is surjective.
Thus exactness holds over every field.

The map c is the internal sink at L_3 in add F from the constructing-agent
input; its kernel is L_2. Complex (4) is obtained by resolving that kernel
with the ordinary sequence (1). Its projective Euler vector is

    w=2[L_3]-[A]-2[S].                                  (5)

Together v,w are independent and primitive: their A,L_3 coordinate minor
is -1. Both have total composition length zero, so they form a basis of
the full rank-two relation lattice for F. Explicitly,

    [L_3]-3[S]=w-v,
    [A]-4[S]=w-2v.

Applying H termwise to (4) produces a bounded projective Delta-complex
with acyclic e-restriction. Its homology is

    H_0 = simple at L_3,
    H_1 = simple at S,
    H_j = 0 otherwise.

The first assertion is the internal-sink property of c. For the second,
the only remaining defect is the cokernel of
Hom_A(F,L_3)->Hom_A(F,L_2) for the quotient in (1). This is zero at A and
L_3 because all their maps to L_2 lift, and is one-dimensional at S because
every map S->L_3 lands in t^2 L_3 and is killed by the quotient. Hence it
is the simple at S. Left exactness gives the remaining vanishing.

Both homology simples are singular over Delta, but their bounded perfect
comparison supplies w. Thus in this example a finite complex comparing
two singular AR defects succeeds precisely where finite-pd quotient
modules lose rank. It is an explicit numerical replacement, not a proof
of a universal AR-defect construction.

## What the ghost argument does and does not add numerically

For any exact n-extension as above, additivity already gives

    sum_(j=0)^(n-1) (-1)^j[M_j] = [X]+(-1)^(n-1)[Y].

The derived splitting obtained from ordinary Ext-annihilation gives the
same equality, not an additional Euler relation. In particular, repeating
the period-one sequence (3) twice gives the zero vector [M]-[M]. To recover
w one needs the separate ordinary resolution of an AR kernel used in
(4); it does not follow just by recording the vanishing of the composite
connecting map.

The general rank problem therefore remains at the perfect-complex level.
The comparison theorem proves a uniform nilpotence statement already
implicit in ordinary resolution generation. The R4 example shows that
this statement, even with the whole syzygy/cosyzygy orbit included, does
not force the finite-pd vector condition of claim 33. No claim is made
that it rules out a different argument using singular homology directly.

## Canonical implications

Uniform ordinary resolution bounds imply nilpotence of proper extension
products in ambient Ext. This does not give finite proper resolution
dimension or the required finite-pd Euler rank, even after adjoining every
syzygy and cosyzygy of the initial generator. Perfect complexes with singular
homology can supply the missing relation.
