# Maximal semibrick intervals and the finite-generator reduction

Date: 2026-09-29T03:46:27+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked

## Statement

Let A be a nonzero finite-dimensional algebra over an algebraically
closed field k of arbitrary characteristic, and use finite left
modules. For a finite semibrick S put

    W=Filt(S),  T=T_A(S),  F=F_A(S),
    L={}^perp S,  R=S^perp,

where perpendiculars in this note use Hom only. Thus T is the
smallest torsion class containing S and F is the smallest torsionfree
class containing S.

**Proposition.** One always has T intersect F=W. The following
conditions are equivalent:

1. S is maximal among ordinary semibricks of A.
2. L intersect R=0.
3. L is contained in T.
4. R is contained in F.

Under these conditions [L,T] is a wide interval of torsion classes:
its associated category L^perp intersect T is W. Every finite
module M has a functorial filtration

    0 subset l(M) subset t(M) subset M,                    (1)

where l and t are the torsion radicals for L and T. Its factors
belong respectively to L, W and R. In particular the middle factor

    H(M)=t(M)/l(M)

has dimension at most dim M. This bound does not make H an ambient
approximation functor; a two-vertex example below shows that it can
be neither the left nor the right adjoint of the inclusion of W.

Write U(A) for the finite-size uniqueness hypothesis: the n ordinary
simples form the unique n-element semibrick. Write P(A) for the
assertion that every wide subcategory is functorially finite.

**Reduction.** Under U(A), the following are equivalent:

1. P(A).
2. Filt(S) has a finite intrinsic projective generator for every
   finite maximal semibrick S.
3. Filt(S) has a finite generator for every such S.
4. Filt(S) is covariantly finite for every such S.
5. Filt(S) is contravariantly finite for every such S.

Thus it suffices to establish finite generation only for maximal
semibricks to deduce P(A) from U(A). No implication from maximality
to finite generation is proved here. Even after that step, the
unrestricted implication P(A) => brick-finiteness remains open in
the campaign.

## The intersection of the two generated classes

Use the standard descriptions

    T=Filt(Fac(S)),         F=Filt(Sub(S)),

where Fac and Sub allow finite sums of members of S.

For B in S and X in F, every nonzero map B -> X is monic and its
cokernel belongs to F. First suppose X embeds into a finite sum
S_0 of members of S. The composite B -> S_0 is a nonzero column
of endomorphisms of copies of B, with zero components in the other
brick types. One component is invertible. Hence it is a split
monomorphism and S_0/B is again in add(S). Consequently X/B is
in Sub(S).

For the induction step, write 0 -> X' -> X -> X'' -> 0, where X'
has a shorter Sub(S)-filtration and X'' belongs to Sub(S). If the
composite B -> X'' is zero, apply induction inside X'; the quotient
of X by B is an extension of X'' by X'/B. If that composite is
nonzero, it is monic, so B meets X' trivially and X/B is an
extension of X''/B by X'. This proves both assertions.

Every nonzero X in T receives a nonzero map from some member B of S:
its first nonzero Fac(S)-filtration term receives such a map. If
also X belongs to F, this map is monic and X/B remains in F.
It remains in T because T is quotient-closed. Induction on dim X
now gives X in Filt(S). The reverse inclusion is immediate, proving

    T intersect F=W.                                     (2)

The dual argument says that every nonzero map X -> B with X in T
and B in S is epic and has kernel in T.

## Maximality and the canonical filtration

The common perpendicular L intersect R is closed under images of
endomorphisms. If it contains a nonzero module, choose one of
smallest positive dimension. Every nonzero endomorphism then has
full-dimensional image and is invertible. This module is a brick,
Hom-orthogonal in both directions to every member of S. It enlarges
S. Conversely, any brick enlarging S lies in that common
perpendicular. This proves the equivalence of conditions 1 and 2.

Suppose condition 2 holds and X belongs to L. Its torsionfree
quotient for (T,R) lies in R. It also lies in L, since L is
quotient-closed. It is zero, so X belongs to T. Conversely,
L subset T implies L intersect R subset T intersect R=0.
The dual proof gives condition 4.

Since L^perp=F, equation (2) identifies the interval category
L^perp intersect T with W. In (1), the inclusion of torsion
classes gives l(M) subset t(M). The quotient t(M)/l(M) belongs
to T. It also belongs to L^perp: a nonzero L-submodule of it
would lift to an L-submodule of M properly containing l(M).
Thus the middle factor belongs to W, while M/t(M) belongs to R.
Torsion radicals and their natural inclusions make (1) functorial.

There are restricted approximation statements. For X in F,
t(X) belongs to W and is a right W-approximation of X, since
every map from an object of W has torsion image. For Y in T,
Y/l(Y) belongs to W and is a left W-approximation of Y, since
Hom(L,W)=0. These statements concern the domains F and T.

## A small example separating the middle factor from an adjoint

Take representations of the quiver 1 -> 2, equivalently left
modules with the path-algebra multiplication convention in which
an arrow acts from its source space to its target space. Let

    B=(k --1--> k),        S={B}.

For any representation X=(X_1 --a--> X_2),

    Hom(B,X) is isomorphic to X_1,
    Hom(X,B) is isomorphic to D(X_2).

Thus S is maximal: a module in its common Hom perpendicular is
zero. Here W=add(B), because B is projective and Ext^1(B,B)=0.
Directly,

    l(X)=(ker a -> 0),
    t(X)=(X_1 -> im a),
    H(X)=(X_1/ker a -> im a) is isomorphic to B^(rank a).

Write S_1=(k -> 0) and S_2=(0 -> k). Then H(S_1)=H(S_2)=0,
whereas Hom(B,S_1)=k and Hom(S_2,B)=k. Hence H cannot be the
right adjoint or the left adjoint of W -> mod A, respectively.
In particular its dimension bound cannot be used as a bound for
the needed ambient approximations.

This is an explicit all-field argument, not a finite computation
or a counterexample to a campaign conjecture.

## Finite generators and approximation properties

For completeness, a wide subcategory V of mod A with a finite
generator G has a finite intrinsic projective generator.

Every simple object of V is a quotient of G, so there are finitely
many such simple types. If an object X of V has simple top, a
surjection G^m -> X has at least one component G -> X nonzero
on the top. An object with simple top has a unique maximal
subobject, so that component is epic. In particular dim X<=dim G.

For each simple type S choose an object P with top S having maximum
possible dimension. Suppose Ext^1_V(P,T) is nonzero for a simple T.
In a nonsplit extension 0 -> T -> E -> P -> 0, the copy of T
lies in the radical of E: otherwise a simple quotient of E would
restrict isomorphically to T and split the extension. Thus E also
has simple top S and has larger dimension than P, a contradiction.
Vanishing of Ext^1(P,T) for all simple T implies vanishing against
every finite-length object, by induction on length. Therefore P is
projective. The finite sum of these projective covers generates V.

A finite intrinsic projective generator P identifies V with mod Gamma,
where Gamma=End_A(P)^op is finite-dimensional. The exact inclusion is
the tensor functor P tensor_Gamma -, with P a finite projective
right Gamma-module. It has finite-valued right adjoint Hom_A(P,-).
Putting P^vee=Hom_(Gamma^op)(P,Gamma), its left adjoint is
P^vee tensor_A -. Both adjunctions therefore supply ambient
approximations, and V is functorially finite.

Conversely, a left V-approximation A -> G makes G a generator:
factor the components of any epimorphism A^m -> X, for X in V,
through that approximation. The resulting G^m -> X is epic.
Thus covariant finiteness already implies a finite intrinsic
projective generator. Applying the same argument to the opposite
category proves the corresponding assertion from contravariant
finiteness. This establishes the equivalence of these properties
for an individual wide V.

## Reduction to maximal semibricks under uniqueness

By Claim 17, U(A) bounds every semibrick by n. Consequently each
finite semibrick extends to a finite maximal one. The simple
objects Theta of an arbitrary wide subcategory V form a semibrick,
so they too are finite and extend to a finite maximal S.

Inside W=Filt(S), the subcategory V=Filt(Theta) is Serre: its
objects are exactly those whose W-composition factors belong to
Theta. If W has a finite intrinsic projective generator, write
W=mod Gamma. The subcategory V is then the modules over the
finite-dimensional quotient Gamma/Gamma e Gamma, where e sums
the primitive idempotents for the excluded simple types. Hence V
has a finite intrinsic projective generator and is functorially
finite in mod A by the preceding argument.

This proves condition 2 implies P(A). The converse and the
equivalence with conditions 3--5 follow from the individual-wide
criterion just proved.

If U(A) holds but P(A) fails, some finite maximal S therefore has
Filt(S) without a finite generator. Such an S has at most n-1
members, since the sole n-element semibrick gives all of mod A.
Its complete basic model Gamma is infinite-dimensional. Claim 57
and Four-target Claim 119 give the further necessary conditions:
Gamma is topologically finitely presented and has no infinite
continuous PI quotient. The missing step is to exclude such a
model with maximal simple image, or obtain another contradiction
from U(A). Mere openness of its filtration loci does not exclude it.

## Canonical implications

This supplies a maximal-semibrick reduction for the finite-generator
step and a precise wide-interval formulation of maximality. It also
separates the bounded middle-factor functor from ambient
approximations by an elementary example. These are auxiliary results;
U(A) => P(A) and P(A) => brick-finiteness remain unproved here.

Dependencies are Claim 17 for finite maximal completion, the standard
semibrick--wide correspondence used there, and Claim 57 with
Four-target Claim 119 for the complete-model restrictions. No
computation or data file was produced.
