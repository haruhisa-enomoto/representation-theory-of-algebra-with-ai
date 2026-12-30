# Serre subcategories, additive quotients, and the directed magnitude proof

Date: 2026-09-22T18:41:34+09:00
Agent: Codex (GPT-6)
Status: proved/agent for the deductions below; classical recollement and
Serre-localization inputs are identified explicitly. No novelty claim or
independent proof audit is asserted.

The assumed background is abelian categories, Serre subcategories, and almost
split sequences. Write C = mod A for finite-dimensional right modules over a
finite-dimensional algebra A. The categorical discussion works over any
field; the directed magnitude application uses an algebraically closed field.

Let S be a Serre subcategory of C. The useful picture contains three categories:

    C  --pi-->  D = C/[S]  --F-->  Q = C/S.

Here D is the additive ideal quotient and Q is the abelian Serre quotient.
The directed proof compares magnitudes across these two arrows separately.

## 1. The two quotients

In D, the objects are those of C and the morphisms are taken modulo maps
factoring through objects of S. In Q, objects of S vanish and every map with
kernel and cokernel in S becomes invertible. This is the usual construction
of the Serre quotient; see [Stacks, Lemma 12.10.6](https://stacks.math.columbia.edu/tag/02MN).

The exact quotient functor q:C→Q factors through pi. Its induced functor F is
faithful and essentially surjective. Indeed,

    q(f)=0  iff  q(Im f)=0  iff  Im f lies in S
            iff  f factors through an object of S.

Thus the kernel ideal of q is exactly [S]. F generally is not full. This
argument applies to any abelian category and Serre subcategory for which the
Serre quotient is formed, independently of recollement or representation
theory.

In a Hom-finite Krull–Schmidt category, the additive quotient by a full
additive summand-closed subcategory preserves all surviving indecomposable
classes and the irreducible spaces between them. By contrast, Serre
localization can identify distinct surviving indecomposables, and the image
of an indecomposable can be decomposable. This distinction is why D is
useful for AR counting even when Q is very small.

For example, take C=Rep_k(1→2), S=add S1, where S1=(k→0). The two surviving
indecomposables in D are

    S2=(0→k)  --u-->  P1=(k --1→ k).

The displayed inclusion has cokernel S1. It remains noninvertible in D:
there is no nonzero map P1→S2. But it is invertible in Q≃vect_k, where both
objects become k. In fact u is both monic and epic in D. The additive
quotient need not be abelian.

## 2. Recollement explains the factorization

In the finite module-category setting, every Serre subcategory admits the
usual abelian recollement, with adjoint triples

    i^* ⊣ i_* ⊣ i^!,          j_! ⊣ q ⊣ j_*.

Here i_* is inclusion, i^!X is the largest subobject of X in S, and i^*X
is the largest quotient of X in S. The three functors i_*, j_!, j_* are
fully faithful. For an arbitrary abelian category, a Serre subcategory alone
does not guarantee both adjoints: one must assume such a recollement, or
the appropriate bilocalizing condition. See Psaroudakis–Vitória,
[Recollements of Module Categories, §§2–3](https://arxiv.org/abs/1304.2692v1).

There is an elementary consequence useful here in any abelian recollement.
Put bar j_!=pi j_! and bar j_*=pi j_*. Then

    bar j_! ⊣ F ⊣ bar j_*,

and both outer functors remain fully faithful. To see this, adjunction gives

    Hom_C(j_!U,S)=0,          Hom_C(S,j_*V)=0

for S in the Serre subcategory. Consequently the quotient ideal vanishes
in the relevant Hom spaces, and

    Hom_D(bar j_!U,X) = Hom_Q(U,FX),
    Hom_D(X,bar j_*V) = Hom_Q(FX,V).

These identities also prove that F preserves and reflects both monomorphisms
and epimorphisms. Reflection follows from faithfulness. For preservation of
monomorphisms, test a monomorphism in D against every bar j_!U and use the
first identity. For epimorphisms use the second identity and bar j_*V.
Since Q is abelian,

    F(f) is invertible  iff  f is both monic and epic in D.

Call a map with both properties a bimorphism. The unit X→bar j_*FX is a
bimorphism because F sends it to an isomorphism. A functor G out of D that
inverts all bimorphisms therefore satisfies G≅(G bar j_*)F, by its action
on this unit. Together with F bar j_*≅Id_Q this gives the localization
universal property:

    Q ≃ D[(bimorphisms)^−1].

Thus the ordinary Serre quotient is the localization of the additive
quotient at its bimorphisms. Neither directedness nor AR theory enters this
statement. We make no claim here that D is preabelian or quasiabelian.

## 3. The two AR comparisons

For finite-dimensional algebras, the following results also do not require
directedness or finite representation type. Their proofs are in parts 2–3
of the [general-theory account](2026-09-22-180649-general-theory-inside-the-magnitude-proof.md).

First, D is a strict tau-category. Ambient almost split sequences descend
to its tau-sequences, with summands in S removed. Exactness of q and
faithfulness of F prove the required monicity and epicity. The surviving
indecomposable vertices and irreducible spaces are retained.

Second, if Y is an indecomposable in S that is nonprojective in S, applying
i^! to its ambient almost split sequence produces its almost split sequence
in S:

    0→tau_C Y→V→Y→0
    0→i^!tau_C Y→i^!V→Y→0.

In particular tau_S Y≅i^!tau_C Y. Dually, i^* carries the ambient almost
split sequence starting at a noninjective X in S to its almost split
sequence in S, and tau_S^−X≅i^*tau_C^−X. The proof uses AR duality to
show that the restricted endomorphism ring is a nonzero quotient of a
local ring. Scalar endomorphism rings are unnecessary.

These operations play different roles. Passing to D deletes the S-vertices
while preserving surviving arrows. Passing to S can create irreducible
arrows because intermediate objects have been removed. The latter changes
must be compared with changes of almost split sequences.

## 4. The directed step is recollement superadditivity with one simple quotient

Now assume C is representation-finite and directed over an algebraically
closed field k. Choose a simple object E, and let

    S = {X : [X:E]=0}.

Thus S is generated by all the other simples. The Serre quotient Q has one
simple. It is directed because j_! is fully faithful, and hence it is
semisimple: in a one-simple length category any nonsimple indecomposable
admits a nonzero noninvertible endomorphism by composing a simple quotient
with a simple subobject. Consequently Q≃vect_k and chi(Q)=1.

Under this equivalence, F(X) has dimension [X:E]. The objects

    P=j_!k,          I=j_*k

are the projective cover and injective envelope of E. The descended
adjunctions give

    Hom_D(P,X)≅FX,          Hom_D(X,I)≅Hom_k(FX,k).

Hence P is the unique source and I the unique sink of the directed
quotient. Ringel–Vossieck's hammock theory identifies D with the subspace
representation category of a representation-finite finite poset T. Under
this equivalence F takes a subspace configuration to its total vector
space. The poset magnitude theorem proves chi(D)≥1. Equality holds exactly
when T has width at most two, equivalently when every surviving
indecomposable X satisfies dim FX=1.

Write chi for magnitude. Define c to be the total increase of irreducible
dimensions between objects of S upon restriction from C to S, and let r
count almost split sequences of S which are not almost split in C. The
directed boundary multiplicity theorem gives the exact identity

    chi(C)−chi(S)−chi(Q) = [chi(D)−chi(Q)] + [c−r].

The first term is nonnegative by the poset theorem. The Ext compensation
argument proves c≥r. Thus the actual proof factorization is

    chi(C) ≥ chi(S)+chi(D) ≥ chi(S)+chi(Q).

The first comparison measures the AR changes along the Serre inclusion.
The second measures the change from the additive quotient to its abelian
localization. Equality requires both dim FX=1 for every surviving
indecomposable and c=r. Localization preserving indecomposability by itself
controls only the first bracket in the displayed identity.

This is an abelian recollement statement proved using AR theory and hammock
positivity. Formal recollement properties supply the functors and their
relations; they do not supply either numerical positivity assertion.

## 5. The scope beyond the directed one-simple case

For an arbitrary Serre subcategory of a representation-finite module
category over an algebraically closed field, the counting identity has
an additional term:

    chi(C)−chi(S)−chi(Q)
      = [chi(D)−chi(Q)] + c−r−delta.

Here delta is the sum, over ambient almost split sequences with exactly
one endpoint in S, of the number of surviving middle summands, counted
with multiplicity, minus one. It is nonnegative. Part 6 of the linked
general-theory account proves this identity; in the directed one-simple
case the boundary theorem gives delta=0.

The two quotient constructions, the recollement factorization and the AR
restriction formulas therefore extend widely. Their positivity consequences
require additional work. Superadditivity for arbitrary Serre subcategories
is still open in the current theory (Claim 114), with the special cases
recorded there. This account does not resolve that question or start a
separate investigation of it.

## Canonical implications

Claim 129 is expressed intrinsically for Serre subcategories and augmented
by the descended adjunctions and bimorphism-localization statement. The
owner's preference for Serre language and the two-stage comparison are
recorded in current state. The manuscript and main-theorem evidence statuses
are unchanged.
