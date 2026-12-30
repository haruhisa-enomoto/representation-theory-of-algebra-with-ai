# Least categorical representatives and algebra minima

Date: 2026-09-23T21:18:50+09:00
Agent: /root
Status: proved/agent

## Question and conventions

The owner asks whether a general Hom-finite Krull–Schmidt reflexive-equivalence
class has a minimum, or whether minima require an algebra representative.
This note makes the positive algebra statement valid among all categorical
representatives and distinguishes it from necessity of a finite representative.
There is no claim of literature novelty or independent review.

Categories are essentially small, Hom-finite, additive, idempotent complete
and k-linear. Write Ψ(C)=ref_fp C: both F and its conjugate
F*=Hom_C(F,C) must be finitely presented, and evaluation F→F** must
be invertible. Equivalence of representatives means Ψ(C)≃Ψ(B).
An algebra A represents the category proj A, not mod A.

For a fixed completion E, embed each representative C into E by its
Yoneda embedding followed by a chosen equivalence Ψ(C)≃E. Leastness
means containment of full replete additive summand-closed images in E,
compatible with these completion identifications. An arbitrary fully
faithful embedding whose induced completion map is not an equivalence
is not a reduction in this order. All assertions below are invariant
under changing the identification of E.

## A compulsory subcategory in every representative

For indecomposable U∈E let

    S_U=E(−,U)/rad_E(−,U),
    S^U=E(U,−)/rad_E(U,−).

Put P_Y=E(−,Y) and P^Y=E(Y,−). Let Σ(E) be the indecomposable labels U
for which, for some Y∈E and j∈{0,1},

    Ext^j_Mod E(S_U,P_Y)≠0
    or Ext^j_Mod(Eᵒᵖ)(S^U,P^Y)≠0.                    (1)

Ext is taken in the large abelian module categories. The simple functors
need not be finitely presented. No injective-support finiteness is assumed.

**Lemma.** For every representative C embedded into E as above,

    add Σ(E) ⊆ C.                                    (2)

**Proof.** Restricted Yoneda H:E→Mod C, Y↦E(−,Y)|C, is fully
faithful: under E≃Ψ(C), it is precisely the inclusion of the reflexive
functors into Mod C. The covariant restricted Yoneda is fully faithful
as well, using conjugate duality Ψ(C)ᵒᵖ≃Ψ(Cᵒᵖ).

Let j:C→E be the inclusion. Restriction j*:Mod E→Mod C is exact and
has right adjoint

    R(F)(X)=Hom_C(E(−,X)|C,F).

The counit j*R→Id is invertible by Yoneda on C. Full faithfulness of H
identifies P_Y with R(HY) for every Y∈E. If T restricts to zero on C,
then Hom_E(T,R F)=0 by adjunction, and Ext¹_E(T,R F)=0 as well.
Indeed an extension 0→R F→Z→T→0 restricts to an isomorphism
F→j*Z. Its inverse, by adjunction, defines a retraction Z→R F.
Thus the extension splits.

If U is omitted from C, then S_U|C=0. For every X∈C, all maps X→U
are radical, since no indecomposable summand of X is isomorphic to U.
The preceding vanishings therefore imply
Hom_E(S_U,P_Y)=Ext¹_E(S_U,P_Y)=0 for all Y. Applying the same argument
on the opposite side gives the other vanishings in (1). Consequently
every U∈Σ(E) must lie in C, which proves (2). ∎

This lemma gives compulsory labels, not a general existence theorem:
add Σ(E) need not itself have completion E. If it does, (2) makes it
the canonical least representative. This sufficient condition does not
assert that every least representative must have this form.

## An algebra minimum is least among all categorical representatives

**Theorem.** Suppose E≃ref A for a finite-dimensional algebra A. Let D
be the canonical basic minimum algebra in its reflexive-equivalence class.
Then proj D is the canonical least representative of E among all the
Hom-finite categories in the stated domain, including those with infinitely
many indecomposables.

**Proof.** Identify E with ref D. The finite-injective-support theorem,
including its simple-Ext formulation, identifies Σ(E) precisely with the
indecomposable projective D-modules. The lemma forces proj D⊆C for every
representative C inside E. On the other hand Ψ(proj D)≃ref D=E, so proj D
is itself a representative and is least. Since (1) is intrinsic, every
equivalence of completions preserves this least subcategory. ∎

The load-bearing support identification is proved in
[the finite-support note](2026-09-13-203841-finite-injective-support-and-realization.md#the-support-is-the-canonical-minimum)
and recorded in claim 34. The original minimum theorem alone quantified
over finite-dimensional algebra representatives; the compulsory-label
argument supplies the unrestricted categorical leastness assertion.

Consequently a class contains a representative of finite additive type
if and only if it has a least representative of finite additive type.
The forward implication is the theorem, because a Hom-finite category
of finite additive type is proj A for a finite-dimensional A. The reverse
implication is immediate from that same fact. Finiteness of the completed
category E is unnecessary: E can have infinitely many indecomposables.

## Infinite least representatives also exist

Let E be the category of finitely supported families (V_i)_{i∈N} of
finite-dimensional k-vector spaces, with componentwise maps. Its
indecomposables U_i are pairwise orthogonal and have End(U_i)=k.
Every finitely presented E-module is finitely supported and representable,
so Ψ(E)≃E. Moreover P_{U_i}=S_{U_i}, and its identity is a nonzero
degree-zero test in (1). Hence Σ(E) consists of all U_i.

By (2), every representative embedded into E must equal E. Thus E itself
is the canonical least (and greatest) representative. No class member has
finite additive type, so the class has no finite-dimensional algebra
representative.

An infinite proper subset of the U_i may define an abstractly equivalent
semisimple category by reindexing. Its inclusion into E does not preserve
completion through restriction: the omitted representable restricts to
zero. This does not contradict leastness in the compatible order defined
above. If one wants to exclude such reindexing even for arbitrary abstract
full-subcategory reductions, take k=F_p and replace the i-th component by
finite-dimensional F_{p^i}-vector spaces, i≥1. The same proof applies,
and the distinct k-dimensions of End(U_i) force every equivalence to
retain every label.

## Classes without even a minimal representative

The existing nilpotent-module counterexample remains the negative case.
Let E be finite-dimensional nilpotent k[t]-modules and M_n=k[t]/(t^n).
Its representatives are exactly add{M_s:s∈S} for unbounded subsets
S⊆N_{>0}. Removing any one length retains an unbounded set and the same
completion, through the compatible restriction equivalence. Therefore
every representative admits a proper reduction and none is minimal.

See the complete proof and classification in
[the categorical enlargement note](2026-09-13-222231-categorical-enlargements-and-failure-of-minima.md#classification-of-representatives-and-failure-of-a-minimum),
claim 41. This is stronger than failure of a unique least representative.

## Canonical implications

Claim 81 records the compulsory-support lemma, categorical leastness of
the algebra minimum, and existence of infinite least representatives
without an algebra representative. Claim 41 already records failure of
minima in general. Thus finite algebra representability guarantees a
finite least representative but is not necessary for existence of a least
representative. A general characterization of classes admitting a least
representative remains unestablished.
