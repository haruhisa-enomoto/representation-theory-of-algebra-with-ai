# Unpointed functor recognition

Date: 2026-09-13T20:14:44+09:00
Agent: /root
Status: proved/agent for the statements below

The owner finds the recognition theorem using a distinguished object G
artificial and asks for a condition on C or mod C alone. The earlier
theorem remains valid, but does not fulfill that stronger structural
request. This note removes the distinguished object from a necessary
condition, proves sufficiency in finite additive type, and gives a
counterexample to sufficiency in general.

Assume C is essentially small, Hom-finite, idempotent complete, additive
and k-linear. All functors and natural transformations are k-linear.

## A condition on the functor categories

Write Mod C for all contravariant additive functors C→Vect_k, and
mod C for its finitely presented objects. Put h_X=C(−,X). A functor
F is finitely presented if it has a presentation

    h_{X₁} → h_{X₀} → F → 0

in Mod C. Define its covariant conjugate by

    F∨(X)=Nat(F,h_X).

For a covariant functor E, define the conjugate in the other direction by

    E∨(X)=Nat(E,C(X,−)).

These constructions have a canonical evaluation map δ_F:F→F∨∨.
Consider the property

(R) If F∈mod C, F∨∈mod(Cᵒᵖ), and δ_F is an isomorphism, then
F is representable.

Representable means a functor h_X with X∈C. Since C is additive and
idempotent complete, these are exactly the finitely generated projective
objects of Mod C. No distinguished object of C enters (R).

One must retain the finite-presentation hypothesis on F∨: mod C and
mod(Cᵒᵖ) need not be abelian. If C and Cᵒᵖ both have weak kernels,
their finitely presented functor categories are abelian, and F∨ is
automatically finitely presented, since a presentation of F expresses
F∨ as a kernel of two covariant representables. In that setting (R)
says that every reflexive finitely presented functor is projective.

The conjugacy construction is classical. Checked source: Tom Avery and
Tom Leinster, *Isbell conjugacy and the reflexive completion*,
arXiv:2102.08290v2, local source
`references/items/arxiv/2102.08290v2/source/icrc6_bis.tex`, lines 290–375
and 954–1016, where enriched conjugacy and its fixed objects are defined.
This note takes Vect_k enrichment and imposes finite presentation on
both sides. The later general recognition results in that paper switch
to unenriched categories at lines 1423–1428; they are not invoked here.
The propositions below have direct proofs, and no novelty assertion is made.

## Equivalent splitting condition entirely inside C

Consider a four-term complex

    X₁ --a→ X₀ --b→ Y₀ --c→ Y₁.                         (1)

Require that for every T∈C both sequences

    C(T,X₁) → C(T,X₀) → C(T,Y₀) → C(T,Y₁),
    C(Y₁,T) → C(Y₀,T) → C(X₀,T) → C(X₁,T)

are exact at the two middle terms, with no endpoint requirements.
Condition (S) says that for every such complex the middle map has an
inner inverse: there exists u:Y₀→X₀ with b u b=b.

Equivalently, b factors as a split epimorphism followed by a split
monomorphism. This follows by splitting the idempotents ub and bu.
The tests range over every object T of C, not over a chosen add G.

**Proposition 1.** Conditions (R) and (S) are equivalent.

**Proof.** Given (1), let F=coker(h_a). The first exactness sequence
identifies F with im(h_b)=ker(h_c). Taking conjugates of its
presentation identifies F∨ with ker(C(a,−)). The second exactness
sequence identifies this kernel with im(C(b,−)) and gives a finite
presentation

    C(Y₁,−) → C(Y₀,−) → F∨ → 0.

Conjugating this presentation gives F∨∨=ker(h_c)=F; the
identification is the evaluation map. Thus (R) makes F=h_Z for some Z.
Its quotient map from h_{X₀} is induced by a split epimorphism X₀→Z,
since it is objectwise surjective. Its inclusion into h_{Y₀} is induced
by Z→Y₀. The surjection C(Y₀,−)→F∨=C(Z,−) makes this map a split
monomorphism. Therefore b has an inner inverse, proving (S).

Conversely, for F as in (R), choose finite presentations of F and F∨.
Using δ_F, conjugation of the latter yields a copresentation
0→F→h_{Y₀}→h_{Y₁}. Splice it with the presentation of F.
Yoneda gives (1), and the two presentation arguments above show that
both Hom sequences are exact at their middle terms. By (S), b factors
through an object Z by a split epimorphism and split monomorphism.
Then F=im(h_b)=h_Z, proving representability. ∎

## Every reflexive category has this property

**Proposition 2.** If C≃ref A for a finite-dimensional k-algebra A,
then C satisfies (R) and (S).

**Proof.** Work in C=ref A and take a complex (1) satisfying the Hom
conditions. Let

    M=A⊕X₁⊕X₀⊕Y₀⊕Y₁,       Γ=End_A(M).

The unrestricted enlargement equivalence C≃ref Γ carries its four
terms to projective Γ-modules. Testing the Hom sequences on M makes
the projective complex and its Γ-dual exact at both middle positions.
By the four-projective lemma in the
[recognition note](2026-09-13-200238-four-term-recognition-and-the-intrinsic-minimum.md#four-projectives-detect-precisely-reflexive-images),
the middle image is reflexive and hence corresponds to an object Z in C.
It gives the categorical kernel–cokernel factorization of b.

Now use the Hom tests on Z itself. Exactness of C(Z,−) makes the
epimorphism X₀→Z split, and exactness of C(−,Z) makes the
monomorphism Z→Y₀ split. Therefore b has an inner inverse. ∎

Although an enlargement object is used in this proof, the assertion
itself is about C and its functor categories alone.

## Complete recognition in finite additive type

**Theorem.** Suppose C has finitely many indecomposable isomorphism
classes. Then the following are equivalent:

1. C≃ref A for some finite-dimensional k-algebra A.
2. C satisfies (R).
3. C satisfies (S).

**Proof.** The forward implication and equivalence of (R),(S) were
proved above. For the converse choose an additive generator T for
C and put Γ=End_C(T). Then C≃proj Γ and mod C≃mod Γ.
Under this equivalence the conjugacy functors are ordinary Γ-duals,
so (R) gives ref Γ=proj Γ. Hence C≃ref Γ.

Equivalently, (S) applied to the four-projective presentation of any
reflexive Γ-module splits its middle image, making it projective. ∎

Finiteness of the set of indecomposables is intrinsic. No particular
object appears in the statement; T is only used to prove sufficiency.

## Why this is not yet recognition in general

Every additive category C with all kernels satisfies (R). Indeed a
finite presentation of F∨ gives F∨∨ as the kernel of a map between
representables. If C has the corresponding kernel, this functor is
representable. The dual argument applies when C has all cokernels.
Thus (R) is a relatively weak condition outside finite additive type.

For an explicit obstruction, let N be the category of finite-dimensional
nilpotent k[t]-modules. This is an essentially small Hom-finite abelian
category with one simple isomorphism class. It satisfies (R) and (S),
but it is not ref A for any finite-dimensional A.

To prove this, suppose such an equivalence existed and let G∈N
correspond to the regular module A. Every reflexive A-module embeds
in a finite sum of A, so every X∈N would admit a categorical
monomorphism X→G^m. Since N is abelian this is an ordinary injection.
There is an n with t^nG=0, while k[t]/(t^{n+1}) cannot embed into
any finite sum of G. This is a contradiction.

In particular (R) is insufficient even with only one simple object and
with abelian finitely presented functor categories on both sides.
An intrinsic finiteness or representability condition selecting the
finite-dimensional algebra realizations remains to be found.

## Canonical implications

The previous pointed recognition criterion remains valid but is not the
owner's desired structural answer. Conditions (R) and (S) are unpointed,
hold for every reflexive category, and give a complete recognition
theorem in finite additive type. They do not characterize general
finite-dimensional-algebra reflexive categories. The remaining problem
is to find an appropriate intrinsic additional condition on C or its
functor categories, without replacing the old distinguished object by
another name for the same realization data.
